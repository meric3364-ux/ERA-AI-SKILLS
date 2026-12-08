"""Integration tests; use only a disposable PostgreSQL CI database."""
import os
import tempfile
import secrets
import unittest
import sys
from pathlib import Path
import psycopg
ROOT=Path(__file__).resolve().parents[2]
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
    def test_authenticated_session_postgres_integration(self):
        from ox_saas_identity import create_app, provision_user
        with tempfile.TemporaryDirectory() as tmp:
            db=Path(tmp)/"identity.sqlite3"
            def connection():
                conn=psycopg.connect(os.environ["OX_TEST_POSTGRES_DSN"],autocommit=True)
                conn.execute("SET ROLE ox_saas_runtime")
                return conn
            mapping={1:self.a,2:self.b}
            app=create_app(db,secrets.token_hex(32),connection_factory=connection,tenant_mapping=mapping.__getitem__)
            password=secrets.token_urlsafe(24)
            provision_user(db,"admin-a@example.test",password,"Tenant A","admin")
            provision_user(db,"admin-b@example.test",password,"Tenant B","admin")
            provision_user(db,"viewer-a@example.test",password,"Tenant A","viewer")
            a,b,v=app.test_client(),app.test_client(),app.test_client()
            base="https://localhost"
            def login(client,email):
                response=client.post("/login",json={"email":email,"password":password},base_url=base)
                self.assertEqual(response.status_code,200)
                return {"X-CSRF-Token":response.json["csrf"]}
            ha=login(a,"admin-a@example.test")
            hb=login(b,"admin-b@example.test")
            hv=login(v,"viewer-a@example.test")
            self.assertEqual(a.post("/api/records",json={"name":"missing csrf"},base_url=base).status_code,403)
            self.assertEqual(a.post("/api/records",json={"name":"forged","tenant_id":self.b},headers=ha,base_url=base).status_code,400)
            self.assertEqual(v.post("/api/records",json={"name":"denied"},headers=hv,base_url=base).status_code,403)
            response=a.post("/api/records",json={"name":"session integration"},headers=ha,base_url=base)
            self.assertEqual(response.status_code,201)
            rid=response.json["id"]
            self.assertEqual(a.get(f"/api/records/{rid}",base_url=base).status_code,200)
            self.assertEqual(v.get(f"/api/records/{rid}",base_url=base).status_code,200)
            self.assertEqual(b.get(f"/api/records/{rid}",base_url=base).status_code,404)
            self.assertNotIn(rid,[row["id"] for row in b.get("/api/records",base_url=base).json])
            self.assertEqual(a.post("/logout",headers=ha,base_url=base).status_code,200)
            self.assertEqual(a.get("/api/records",base_url=base).status_code,401)
            self.assertEqual(app.test_client().get("/api/records",base_url=base).status_code,401)
    def test_invalid_context(self):
        for value in (None,0,-1,True,"1"):
            with self.assertRaises(ValueError):
                list_records(self.runtime,value)

if __name__=="__main__":
    unittest.main()
