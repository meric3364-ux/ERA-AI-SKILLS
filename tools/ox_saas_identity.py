"""Local Flask identity and tenant-isolation prototype; not production-ready."""
import secrets
import hashlib
import sqlite3
from functools import wraps
from flask import Flask, g, jsonify, request, session
from werkzeug.security import generate_password_hash, check_password_hash

def create_app(db_path, secret_key, secure_cookie=True, connection_factory=None, tenant_mapping=None):
    if not isinstance(secret_key,str) or len(secret_key)<32:
        raise ValueError("Secret key must contain at least 32 characters")
    app=Flask(__name__)
    app.config.update(SECRET_KEY=secret_key,SESSION_COOKIE_HTTPONLY=True,
                      SESSION_COOKIE_SECURE=secure_cookie,SESSION_COOKIE_SAMESITE="Strict",
                      MAX_CONTENT_LENGTH=16384)
    dummy_hash=generate_password_hash(secrets.token_urlsafe(32))
    def db():
        if "db" not in g:
            g.db=sqlite3.connect(db_path)
            g.db.row_factory=sqlite3.Row
            g.db.execute("PRAGMA foreign_keys=ON")
        return g.db
    @app.teardown_appcontext
    def close(error):
        conn=g.pop("db",None)
        if conn is not None:
            conn.close()
    with app.app_context():
        db().executescript("""
        CREATE TABLE IF NOT EXISTS tenants(id INTEGER PRIMARY KEY,name TEXT UNIQUE NOT NULL);
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,email TEXT UNIQUE NOT NULL,
          password_hash TEXT NOT NULL,tenant_id INTEGER NOT NULL REFERENCES tenants(id),
          role TEXT NOT NULL CHECK(role IN ('admin','viewer')));
        CREATE TABLE IF NOT EXISTS records(id INTEGER PRIMARY KEY,tenant_id INTEGER NOT NULL REFERENCES tenants(id),name TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY,user_id INTEGER NOT NULL REFERENCES users(id),csrf TEXT NOT NULL,expires INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS login_limits(key TEXT PRIMARY KEY, attempts INTEGER NOT NULL, expires INTEGER NOT NULL);
        """)
        db().commit()
    def current():
        return db().execute("""SELECT u.id,u.tenant_id,u.role,s.csrf FROM sessions s JOIN users u ON u.id=s.user_id
          WHERE s.token=? AND s.expires>unixepoch()""",(session.get("token",""),)).fetchone()
    def protected(write=False):
        def decorate(fn):
            @wraps(fn)
            def inner(*args,**kwargs):
                user=current()
                if not user:
                    return jsonify(error="authentication required"),401
                if write and user["role"]!="admin":
                    return jsonify(error="forbidden"),403
                if request.method not in ("GET","HEAD","OPTIONS"):
                    token=request.headers.get("X-CSRF-Token","")
                    if not secrets.compare_digest(token.encode(),user["csrf"].encode()):
                        return jsonify(error="invalid CSRF token"),403
                return fn(user,*args,**kwargs)
            return inner
        return decorate
    @app.post("/login")
    def login():
        if not request.is_json:
            return jsonify(error="JSON required"),415
        data=request.get_json(silent=True)
        if not isinstance(data,dict):
            return jsonify(error="invalid credentials"),401
        email,password=data.get("email"),data.get("password")
        if not isinstance(email,str) or not isinstance(password,str) or len(email)>254 or len(password)>256:
            return jsonify(error="invalid credentials"),401
        # Fixed-window limits per direct peer and account; no trust in forwarded headers.
        keys=["peer:"+hashlib.sha256((request.remote_addr or "unknown").encode()).hexdigest(), "account:"+hashlib.sha256(email.strip().lower().encode()).hexdigest()]
        conn=db()
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("DELETE FROM login_limits WHERE expires<=unixepoch()")
        for key,limit in zip(keys,(30,5)):
            prior=conn.execute("SELECT attempts FROM login_limits WHERE key=?",(key,)).fetchone()
            if prior and prior[0]>=limit:
                conn.commit()
                return jsonify(error="too many attempts"),429,{"Retry-After":"900"}
        for key in keys:
            conn.execute("INSERT INTO login_limits VALUES (?,1,unixepoch()+900) ON CONFLICT(key) DO UPDATE SET attempts=attempts+1",(key,))
        conn.commit()
        row=conn.execute("SELECT id,password_hash FROM users WHERE email=?",(email.strip().lower(),)).fetchone()
        valid=check_password_hash(row["password_hash"] if row else dummy_hash,password)
        if not row or not valid:
            return jsonify(error="invalid credentials"),401
        token,csrf=secrets.token_urlsafe(32),secrets.token_urlsafe(32)
        db().execute("DELETE FROM sessions WHERE token=? OR expires<=unixepoch()",(session.get("token",""),))
        db().execute("INSERT INTO sessions VALUES (?,?,?,unixepoch()+3600)",(token,row["id"],csrf))
        db().commit()
        session.clear()
        session["token"]=token
        return jsonify(csrf=csrf)
    @app.post("/logout")
    @protected()
    def logout(user):
        db().execute("DELETE FROM sessions WHERE token=?",(session["token"],))
        db().commit()
        session.clear()
        return jsonify(status="logged out")
    if connection_factory is not None and not callable(tenant_mapping):
        raise ValueError("Explicit trusted tenant mapping required")
    def pg_tenant(user):
        tid=tenant_mapping(user["tenant_id"])
        if type(tid) is not int or tid<=0:
            raise ValueError("Invalid trusted tenant mapping")
        return tid
    @app.get("/api/records")
    @protected()
    def records(user):
        if connection_factory is not None:
            import ox_saas_postgres as pg
            with connection_factory() as conn:
                return jsonify([{"id":r[0],"name":r[1]} for r in pg.list_records(conn,pg_tenant(user))])
        rows=db().execute("SELECT id,name FROM records WHERE tenant_id=? ORDER BY id",(user["tenant_id"],))
        return jsonify([dict(r) for r in rows])
    @app.post("/api/records")
    @protected(write=True)
    def add(user):
        data=request.get_json(silent=True)
        if not isinstance(data,dict) or set(data)!={"name"} or not isinstance(data["name"],str) or not 1<=len(data["name"].strip())<=120:
            return jsonify(error="invalid record"),400
        if connection_factory is not None:
            import ox_saas_postgres as pg
            with connection_factory() as conn:
                return jsonify(id=pg.add_record(conn,pg_tenant(user),data["name"])),201
        cur=db().execute("INSERT INTO records(tenant_id,name) VALUES (?,?)",(user["tenant_id"],data["name"].strip()))
        db().commit()
        return jsonify(id=cur.lastrowid),201
    @app.get("/api/records/<int:record_id>")
    @protected()
    def get(user,record_id):
        if connection_factory is not None:
            import ox_saas_postgres as pg
            with connection_factory() as conn, pg.tenant_transaction(conn,pg_tenant(user)) as cur:
                cur.execute("SELECT id,name FROM ox_saas.records WHERE id=%s",(record_id,))
                row=cur.fetchone()
                return (jsonify(id=row[0],name=row[1]),200) if row else (jsonify(error="not found"),404)
        row=db().execute("SELECT id,name FROM records WHERE id=? AND tenant_id=?",(record_id,user["tenant_id"])).fetchone()
        return (jsonify(dict(row)),200) if row else (jsonify(error="not found"),404)
    return app

def provision_user(db_path,email,password,tenant,role):
    """Explicit local provisioning only; no public registration endpoint."""
    if role not in ("admin","viewer") or not isinstance(password,str) or not 12<=len(password)<=256:
        raise ValueError("Invalid role or password length")
    with sqlite3.connect(db_path) as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("INSERT OR IGNORE INTO tenants(name) VALUES (?)",(tenant,))
        tid=db.execute("SELECT id FROM tenants WHERE name=?",(tenant,)).fetchone()[0]
        db.execute("INSERT INTO users(email,password_hash,tenant_id,role) VALUES (?,?,?,?)",
                   (email.strip().lower(),generate_password_hash(password),tid,role))

def reset_password_local(db_path,email,new_password):
    """Local operator recovery after independent identity verification.
    No HTTP route, email delivery or self-service recovery.
    """
    if not isinstance(email,str) or not email.strip() or len(email)>254:
        raise ValueError("Invalid account")
    if not isinstance(new_password,str) or not 12<=len(new_password)<=256:
        raise ValueError("Invalid password length")
    hashed=generate_password_hash(new_password)
    from contextlib import closing
    with closing(sqlite3.connect(db_path)) as conn, conn:
        conn.execute("BEGIN IMMEDIATE")
        row=conn.execute("SELECT id FROM users WHERE email=?",(email.strip().lower(),)).fetchone()
        if row is None:
            raise ValueError("Unknown account")
        conn.execute("UPDATE users SET password_hash=? WHERE id=?",(hashed,row[0]))
        conn.execute("DELETE FROM sessions WHERE user_id=?",(row[0],))
    return {"status":"password-reset","sessions_revoked":True}
