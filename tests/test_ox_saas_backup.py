import sqlite3
import tempfile
import unittest
import sys
from contextlib import closing
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import ox_saas_backup as backup

class BackupTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.db=self.root/"source.sqlite3"
        self.encrypted=self.root/"backup.enc"
        self.restored=self.root/"restored.sqlite3"
        self.key=Fernet.generate_key()
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("CREATE TABLE records(name TEXT)")
            db.execute("INSERT INTO records VALUES ('synthetic record')")
            db.execute("CREATE TABLE sessions(token TEXT)")
            db.execute("INSERT INTO sessions VALUES ('expired-on-restore')")
    def test_roundtrip(self):
        backup.backup(self.db,self.encrypted,self.key)
        self.assertNotIn(b"synthetic record",self.encrypted.read_bytes())
        backup.restore(self.encrypted,self.restored,self.key)
        with closing(sqlite3.connect(self.restored)) as db:
            self.assertEqual(db.execute("SELECT name FROM records").fetchall(),[("synthetic record",)])
            self.assertEqual(db.execute("SELECT token FROM sessions").fetchall(),[])
        with closing(sqlite3.connect(self.db)) as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM sessions").fetchone()[0],1)
    def test_wrong_key(self):
        backup.backup(self.db,self.encrypted,self.key)
        with self.assertRaises(InvalidToken):
            backup.restore(self.encrypted,self.restored,Fernet.generate_key())
        self.assertFalse(self.restored.exists())
    def test_tampered_snapshot(self):
        backup.backup(self.db,self.encrypted,self.key)
        payload=bytearray(self.encrypted.read_bytes())
        payload[len(payload)//2]^=1
        self.encrypted.write_bytes(payload)
        with self.assertRaises(InvalidToken):
            backup.restore(self.encrypted,self.restored,self.key)
        self.assertFalse(self.restored.exists())
    def test_no_overwrite(self):
        backup.backup(self.db,self.encrypted,self.key)
        before=self.encrypted.read_bytes()
        with self.assertRaises(FileExistsError):
            backup.backup(self.db,self.encrypted,self.key)
        self.assertEqual(before,self.encrypted.read_bytes())
        self.restored.write_bytes(b"preserve")
        with self.assertRaises(FileExistsError):
            backup.restore(self.encrypted,self.restored,self.key)
        self.assertEqual(self.restored.read_bytes(),b"preserve")
    def test_invalid_database(self):
        self.db.write_bytes(b"not a database")
        with self.assertRaises(sqlite3.DatabaseError):
            backup.backup(self.db,self.encrypted,self.key)
        self.assertFalse(self.encrypted.exists())
if __name__=="__main__": unittest.main()
