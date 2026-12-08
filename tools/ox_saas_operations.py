"""Local operational monitoring and operator-only interrupted-job recovery."""
import argparse
import json
import re
import sqlite3
from contextlib import closing
from pathlib import Path

def checked_path(path):
    p=Path(path)
    if p.is_symlink() or not p.is_file():
        raise ValueError("Expected existing job database")
    return p.resolve(strict=True)

def health(path, stale_seconds=900):
    if type(stale_seconds) is not int or stale_seconds<60:
        raise ValueError("Minimum stale threshold is 60 seconds")
    p=checked_path(path)
    with closing(sqlite3.connect(p.as_uri()+"?mode=ro",uri=True)) as db:
        db.execute("BEGIN")
        counts=dict(db.execute("SELECT state,COUNT(*) FROM jobs GROUP BY state"))
        stale=db.execute("SELECT COUNT(*) FROM jobs WHERE state='running' AND (approved_at IS NULL OR unixepoch(approved_at)<=unixepoch()-?)",(stale_seconds,)).fetchone()[0]
        oldest=db.execute("SELECT MAX(unixepoch()-unixepoch(created_at)) FROM jobs WHERE state='pending'").fetchone()[0]
        healthy=db.execute("PRAGMA quick_check").fetchall()==[("ok",)]
    return {"status":"review-required" if stale or not healthy or counts.get("pending",0)+counts.get("running",0)>=100 else "ok",
            "counts":{s:counts.get(s,0) for s in ("pending","running","completed","failed")},
            "stale_running":stale,"oldest_pending_seconds":oldest,"database_integrity":healthy,
            "stale_threshold_seconds":stale_seconds,"external_actions":[]}

def mark_interrupted(path,job_id,operator,workers_stopped=False):
    """Operator must independently stop workers and inspect outputs first.
    The assertion is not proof of termination. Never expose via HTTP.
    """
    if workers_stopped is not True:
        raise ValueError("Confirm workers are stopped before recovery")
    if not isinstance(job_id,str) or not re.fullmatch(r"[0-9a-f]{32}",job_id):
        raise ValueError("Invalid job identifier")
    if not isinstance(operator,str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}",operator):
        raise ValueError("Operator identifier required")
    with closing(sqlite3.connect(checked_path(path))) as db, db:
        db.execute("BEGIN IMMEDIATE")
        row=db.execute("SELECT state FROM jobs WHERE id=?",(job_id,)).fetchone()
        if row is None or row[0]!="running":
            raise ValueError("Only interrupted running jobs may be recovered")
        db.execute("""CREATE TABLE IF NOT EXISTS operations_audit(
            id INTEGER PRIMARY KEY,job_id TEXT NOT NULL,event TEXT NOT NULL,
            operator TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")
        result=json.dumps({"error":"interrupted job; inspect partial outputs before new submission","automatic_retry":False})
        db.execute("UPDATE jobs SET state='failed',result_json=?,finished_at=CURRENT_TIMESTAMP WHERE id=?",(result,job_id))
        db.execute("INSERT INTO operations_audit(job_id,event,operator) VALUES (?,'interrupted-marked-failed',?)",(job_id,operator))
    return {"state":"failed","automatic_retry":False,"external_actions":[]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--database",type=Path,required=True)
    p.add_argument("--stale-seconds",type=int,default=900)
    a=p.parse_args()
    try: print(json.dumps(health(a.database,a.stale_seconds),indent=2))
    except (ValueError,OSError,sqlite3.Error) as e: p.error(str(e))
if __name__=="__main__": main()
