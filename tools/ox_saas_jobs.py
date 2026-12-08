"""Local job queue prototype. Remote-facing API can submit and inspect, never approve or run."""
import hashlib
import hmac
import json
import secrets
import sqlite3
from contextlib import closing
from flask import Flask, jsonify, request
import ox_saas_gateway as gateway

def initialize(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS jobs(
          id TEXT PRIMARY KEY, request_json TEXT NOT NULL, proposal_json TEXT NOT NULL,
          proposal_sha TEXT NOT NULL, state TEXT NOT NULL CHECK(state IN ('pending','running','completed','failed')),
          result_json TEXT, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
          approved_at TEXT, finished_at TEXT)""")
def encode(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"))
def hash_value(value):
    return hashlib.sha256(encode(value).encode()).hexdigest()
def create_app(path,catalog,token):
    if not isinstance(token,str) or len(token)<32:
        raise ValueError("Configure a strong submission token")
    initialize(path)
    app=Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"]=16384
    @app.before_request
    def authenticate():
        supplied=request.headers.get("Authorization","")
        if not hmac.compare_digest(supplied.encode(),("Bearer "+token).encode()):
            return jsonify(error="unauthorized"),401
    @app.post("/v1/jobs")
    def submit():
        payload=request.get_json(silent=True)
        try:
            proposal=gateway.preview(payload,catalog)
        except (ValueError,TypeError,KeyError):
            return jsonify(error="invalid job request"),400
        job_id=secrets.token_hex(16)
        fingerprint=hash_value(proposal)
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute("SELECT COUNT(*) FROM jobs WHERE state IN ('pending','running')").fetchone()[0]>=100:
                return jsonify(error="queue full"),429
            db.execute("INSERT INTO jobs(id,request_json,proposal_json,proposal_sha,state) VALUES (?,?,?,?,'pending')",
                       (job_id,encode(payload),encode(proposal),fingerprint))
        return jsonify(id=job_id,state="pending",proposal_sha256=fingerprint),202
    @app.get("/v1/jobs/<job_id>")
    def status(job_id):
        with closing(sqlite3.connect(path)) as db:
            row=db.execute("SELECT state,proposal_sha,result_json FROM jobs WHERE id=?",(job_id,)).fetchone()
        if not row: return jsonify(error="not found"),404
        return jsonify(id=job_id,state=row[0],proposal_sha256=row[1],result=json.loads(row[2]) if row[2] else None)
    return app

def inspect_local(path,job_id):
    with closing(sqlite3.connect(path)) as db:
        row=db.execute("SELECT state,proposal_json,proposal_sha FROM jobs WHERE id=?",(job_id,)).fetchone()
    if not row: raise ValueError("Unknown job")
    return {"state":row[0],"proposal":json.loads(row[1]),"proposal_sha256":row[2]}
def approve_and_run_local(path,job_id,approved_sha,workspace,catalog):
    # Local OS access is the authorization boundary. Never expose this as an HTTP endpoint.
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        row=db.execute("SELECT request_json,proposal_json,proposal_sha,state FROM jobs WHERE id=?",(job_id,)).fetchone()
        if not row or row[3]!="pending" or row[2]!=approved_sha:
            raise ValueError("Job not pending or approval mismatch")
        req=json.loads(row[0])
        proposal=gateway.preview(req,catalog)
        if hash_value(proposal)!=approved_sha or encode(proposal)!=row[1]:
            raise ValueError("Plan changed; submit a new job")
        db.execute("UPDATE jobs SET state='running',approved_at=CURRENT_TIMESTAMP WHERE id=?",(job_id,))
    try:
        result=gateway.execute(req,workspace,catalog,proposal["request_sha256"])
        state="completed"
    except Exception:
        result={"error":"generation failed; inspect local workspace before retry"}
        state="failed"
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("UPDATE jobs SET state=?,result_json=?,finished_at=CURRENT_TIMESTAMP WHERE id=?",(state,encode(result),job_id))
    return {"state":state,"result":result}
