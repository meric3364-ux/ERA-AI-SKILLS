import sqlite3
import tempfile
import unittest
import sys
from pathlib import Path
from contextlib import closing
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import ox_saas_jobs as jobs
import ox_saas_operations as ops

class OperationsTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.db=Path(t.name)/"jobs.sqlite3"
        jobs.initialize(self.db)
        self.id="a"*32
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("INSERT INTO jobs(id,request_json,proposal_json,proposal_sha,state,approved_at) VALUES (?,?,?,?,?,datetime('now','-1 hour'))",(self.id,"{}","{}","b"*64,"running"))
    def test_readonly_health(self):
        before=self.db.read_bytes()
        result=ops.health(self.db)
        self.assertEqual(result["counts"]["running"],1)
        self.assertEqual(result["stale_running"],1)
        self.assertEqual(result["status"],"review-required")
        self.assertEqual(before,self.db.read_bytes())
    def test_recovery_and_audit(self):
        result=ops.mark_interrupted(self.db,self.id,"operator-test",workers_stopped=True)
        self.assertFalse(result["automatic_retry"])
        self.assertEqual(ops.health(self.db)["counts"]["failed"],1)
        with closing(sqlite3.connect(self.db)) as db:
            self.assertEqual(db.execute("SELECT event,operator FROM operations_audit").fetchall(),[("interrupted-marked-failed","operator-test")])
        with self.assertRaises(ValueError):
            ops.mark_interrupted(self.db,self.id,"operator-test",workers_stopped=True)
    def test_refuse_without_confirmation(self):
        with self.assertRaises(ValueError):
            ops.mark_interrupted(self.db,self.id,"operator-test")
        self.assertEqual(ops.health(self.db)["counts"]["running"],1)
    def test_invalid_input(self):
        with self.assertRaises(ValueError): ops.health(self.db,1)
        with self.assertRaises(ValueError): ops.health(self.db.parent/"missing.sqlite3")
        with self.assertRaises(ValueError): ops.mark_interrupted(self.db,"invalid","operator-test",True)
if __name__=="__main__": unittest.main()
