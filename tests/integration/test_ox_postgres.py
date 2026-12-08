"""Integration tests; use only a disposable PostgreSQL CI database."""
import os
import unittest
import sys
from pathlib import Path
import psycopg
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from ox_saas_postgres import add_record,list_records,tenant_transaction

class PostgresTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dsn=os.environ.get("OX_TEST_POSTGRES_DSN")
        if not dsn:
            raise unittest.SkipTest("Disposable test DSN required")
        cls.owner=psycopg.connect(dsn,autocommit=True)
        cls.addClassCleanup(cls.owner.close)
        cls.owner.execute((ROOT/"engines/ox-saas/postgres/001_init.sql").read_text())
        cls.a=cls.owner.execute("INSERT INTO ox_saas.tenants(name) VALUES ('A') RETURNING id").fetchone()[0]
        cls.b=cls.owner.execute("INSERT INTO ox_saas.tenants(name) VALUES ('B') RETURNING id").fetchone()[0]
        cls.runtime=psycopg.connect(dsn,autocommit=True)
        cls.addClassCleanup(cls.runtime.close)
        cls.runtime.execute("SET ROLE ox_saas_runtime")
    def test_isolation(self):
        rid=add_record(self.runtime,self.a,"A only")
        self.assertIn((rid,"A only"),list_records(self.runtime,self.a))
        self.assertNotIn((rid,"A only"),list_records(self.runtime,self.b))
        self.assertEqual(self.runtime.execute("SELECT id FROM ox_saas.records").fetchall(),[])
    def test_cross_tenant_insert_rejected(self):
        with self.assertRaises(psycopg.errors.InsufficientPrivilege):
            with tenant_transaction(self.runtime,self.a) as cur:
                cur.execute("INSERT INTO ox_saas.records(tenant_id,name) VALUES (%s,'bad')",(self.b,))
    def test_no_tenant_table_access(self):
        with self.assertRaises(psycopg.errors.InsufficientPrivilege):
            self.runtime.execute("SELECT * FROM ox_saas.tenants")
    def test_invalid_context(self):
        for value in (None,0,-1,True,"1"):
            with self.assertRaises(ValueError):
                list_records(self.runtime,value)

if __name__=="__main__":
    unittest.main()
