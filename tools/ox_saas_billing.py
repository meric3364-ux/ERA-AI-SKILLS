"""Synthetic billing ledger. No payment provider, network calls or real funds."""
import hashlib
import hmac
import json
import sqlite3
import time
import re
from contextlib import closing

PLANS={"starter":("USD",1900),"professional":("USD",4900),"enterprise":("USD",14900)}
def initialize(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS subscriptions(id TEXT PRIMARY KEY,tenant TEXT NOT NULL,plan TEXT NOT NULL,
          state TEXT NOT NULL CHECK(state IN ('pending','active','past_due','canceled')),last_sequence INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS events(id TEXT PRIMARY KEY,digest TEXT NOT NULL,subscription TEXT NOT NULL,sequence INTEGER NOT NULL,
          UNIQUE(subscription,sequence));
        CREATE TABLE IF NOT EXISTS invoices(event_id TEXT PRIMARY KEY REFERENCES events(id),subscription TEXT NOT NULL,
          currency TEXT NOT NULL,amount_minor INTEGER NOT NULL);
        """)
def create_subscription(path,subscription,tenant,plan):
    if plan not in PLANS or not all(isinstance(x,str) and re.fullmatch(r"[A-Za-z0-9_-]{1,80}",x) for x in (subscription,tenant)):
        raise ValueError("invalid subscription")
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("INSERT INTO subscriptions(id,tenant,plan,state) VALUES (?,?,?,'pending')",(subscription,tenant,plan))
def signature(body,timestamp,secret):
    return hmac.new(secret,str(timestamp).encode()+b"."+body,hashlib.sha256).hexdigest()
def ingest(path,body,timestamp,provided,secret,now=None):
    if not isinstance(secret,bytes) or len(secret)<32:
        raise ValueError("test secret must be at least 32 bytes")
    if type(timestamp) is not int or abs((time.time() if now is None else now)-timestamp)>300:
        raise ValueError("expired signature")
    if not isinstance(body,bytes) or len(body)>16384 or not isinstance(provided,str) or not re.fullmatch(r"[0-9a-f]{64}",provided):
        raise ValueError("invalid request")
    if not hmac.compare_digest(signature(body,timestamp,secret),provided):
        raise ValueError("invalid signature")
    e=json.loads(body)
    keys={"id","subscription","sequence","type","amount_minor","currency","mode"}
    if not isinstance(e,dict) or set(e)!=keys or e["mode"]!="synthetic":
        raise ValueError("synthetic events only")
    if not all(isinstance(e[k],str) and re.fullmatch(r"[A-Za-z0-9_-]{1,80}",e[k]) for k in ("id","subscription")):
        raise ValueError("invalid identifier")
    if type(e["sequence"]) is not int or not 1<=e["sequence"]<=2**63-1 or type(e["amount_minor"]) is not int:
        raise ValueError("invalid event values")
    digest=hashlib.sha256(body).hexdigest()
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("BEGIN IMMEDIATE")
        prior=db.execute("SELECT digest FROM events WHERE id=?",(e["id"],)).fetchone()
        if prior:
            if prior[0]!=digest: raise ValueError("event ID collision")
            return "duplicate"
        row=db.execute("SELECT plan,state,last_sequence FROM subscriptions WHERE id=?",(e["subscription"],)).fetchone()
        if not row: raise ValueError("unknown subscription")
        plan,state,last=row
        currency,price=PLANS[plan]
        if e["sequence"]!=last+1 or state=="canceled" or e["currency"]!=currency:
            raise ValueError("invalid state, sequence or currency")
        if e["type"]=="payment_succeeded" and e["amount_minor"]==price:
            new_state="active"
        elif e["type"]=="payment_failed" and e["amount_minor"]==price:
            new_state="past_due"
        elif e["type"]=="subscription_canceled" and e["amount_minor"]==0:
            new_state="canceled"
        else: raise ValueError("invalid event type or amount")
        db.execute("INSERT INTO events VALUES (?,?,?,?)",(e["id"],digest,e["subscription"],e["sequence"]))
        if e["type"]=="payment_succeeded":
            db.execute("INSERT INTO invoices VALUES (?,?,?,?)",(e["id"],e["subscription"],currency,price))
        db.execute("UPDATE subscriptions SET state=?,last_sequence=? WHERE id=?",(new_state,e["sequence"],e["subscription"]))
        return new_state
def reconcile(path,tenant):
    with closing(sqlite3.connect(path)) as db:
        return db.execute("""SELECT i.currency,SUM(i.amount_minor),COUNT(*) FROM invoices i
          JOIN subscriptions s ON s.id=i.subscription WHERE s.tenant=? GROUP BY i.currency""",(tenant,)).fetchall()
