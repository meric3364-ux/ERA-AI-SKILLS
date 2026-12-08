"""Encrypted local SQLite backup and restore prototype.
Requires cryptography. Keys supplied by an authorized local operator.
No cloud uploads, automatic deletion, or overwrite of existing databases.
"""
import os
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path
from cryptography.fernet import Fernet

MAX_BYTES=64*1024*1024

def checked_input(path):
    path=Path(path)
    if path.is_symlink() or not path.is_file():
        raise ValueError("Expected regular input file")
    if path.stat().st_size>MAX_BYTES:
        raise ValueError("Input exceeds prototype size limit")
    return path.resolve(strict=True)

def write_exclusive(path,data):
    path=Path(path)
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    try:
        with os.fdopen(fd,"wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
    except Exception:
        path.unlink()
        raise

def check_database(path):
    with closing(sqlite3.connect(path.as_uri()+"?mode=ro",uri=True)) as db:
        if db.execute("PRAGMA integrity_check").fetchall()!=[("ok",)]:
            raise ValueError("SQLite integrity check failed")

def backup(source,destination,key):
    source=checked_input(source)
    cipher=Fernet(key)
    with tempfile.TemporaryDirectory() as temp:
        snapshot=Path(temp)/"snapshot.sqlite3"
        with closing(sqlite3.connect(source.as_uri()+"?mode=ro",uri=True)) as original, closing(sqlite3.connect(snapshot)) as target:
            original.backup(target)
        check_database(snapshot)
        snapshot=checked_input(snapshot)
        payload=cipher.encrypt(snapshot.read_bytes())
        if len(payload)>MAX_BYTES:
            raise ValueError("Encrypted snapshot exceeds prototype size limit")
        write_exclusive(destination,payload)
    return {"status":"encrypted-backup-created","external_actions":[]}

def restore(source,destination,key):
    source=checked_input(source)
    payload=Fernet(key).decrypt(source.read_bytes())
    with tempfile.TemporaryDirectory() as temp:
        snapshot=Path(temp)/"restore.sqlite3"
        write_exclusive(snapshot,payload)
        check_database(snapshot)
        # Restored identity databases must never reactivate old sessions.
        with closing(sqlite3.connect(snapshot)) as db, db:
            if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='sessions'").fetchone():
                db.execute("DELETE FROM sessions")
        check_database(snapshot)
        write_exclusive(destination,snapshot.read_bytes())
    return {"status":"restored-to-new-file","external_actions":[],"session_invalidation":True}
