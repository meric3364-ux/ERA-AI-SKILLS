import importlib.util
import tempfile
import unittest
import secrets
import sqlite3
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("identity",ROOT/"tools/ox_saas_identity.py")
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class IdentityTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db=Path(tmp.name)/"test.db"
        self.app=mod.create_app(self.db,secrets.token_hex(32))
        self.password="synthetic-test-password"
        for email,tenant,role in [("a@example.test","A","admin"),("v@example.test","A","viewer"),("b@example.test","B","admin")]:
            mod.provision_user(self.db,email,self.password,tenant,role)
    def login(self,email):
        client=self.app.test_client()
        r=client.post("/login",json={"email":email,"password":self.password})
        self.assertEqual(r.status_code,200)
        return client,{"X-CSRF-Token":r.json["csrf"]}
    def test_authentication(self):
        c=self.app.test_client()
        self.assertEqual(c.get("/api/records").status_code,401)
        self.assertEqual(c.post("/login",json={"email":"a@example.test","password":"wrong"}).status_code,401)
        with sqlite3.connect(self.db) as db:
            self.assertNotEqual(db.execute("SELECT password_hash FROM users LIMIT 1").fetchone()[0],self.password)
    def test_tenant_isolation(self):
        a,ha=self.login("a@example.test")
        b,hb=self.login("b@example.test")
        rid=a.post("/api/records",json={"name":"A only"},headers=ha).json["id"]
        self.assertEqual(b.get("/api/records").json,[])
        self.assertEqual(b.get(f"/api/records/{rid}").status_code,404)
        self.assertEqual(b.post("/api/records",json={"name":"bad","tenant_id":1},headers=hb).status_code,400)
        self.assertEqual(a.get(f"/api/records/{rid}").json["name"],"A only")
    def test_roles_and_csrf(self):
        a,ha=self.login("a@example.test")
        v,hv=self.login("v@example.test")
        self.assertEqual(a.post("/api/records",json={"name":"x"}).status_code,403)
        self.assertEqual(v.post("/api/records",json={"name":"x"},headers=hv).status_code,403)
        self.assertEqual(a.post("/api/records",json={"name":"x"},headers=ha).status_code,201)
        self.assertEqual(len(v.get("/api/records").json),1)
    def test_logout_revokes_session(self):
        a,ha=self.login("a@example.test")
        cookie=a.get_cookie("session").value
        self.assertEqual(a.post("/logout",headers=ha).status_code,200)
        a.set_cookie("session",cookie)
        self.assertEqual(a.get("/api/records").status_code,401)
    def test_expired_session(self):
        a,ha=self.login("a@example.test")
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE sessions SET expires=0")
        self.assertEqual(a.get("/api/records").status_code,401)
    def test_account_login_throttle(self):
        client=self.app.test_client()
        for _ in range(5):
            self.assertEqual(client.post("/login",json={"email":"a@example.test","password":"wrong"}).status_code,401)
        result=client.post("/login",json={"email":"a@example.test","password":self.password})
        self.assertEqual(result.status_code,429)
        self.assertEqual(result.headers["Retry-After"],"900")
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE login_limits SET expires=0")
        self.assertEqual(client.post("/login",json={"email":"a@example.test","password":self.password}).status_code,200)
    def test_peer_throttle_and_forwarded_header(self):
        c=self.app.test_client()
        with sqlite3.connect(self.db) as db:
            import hashlib
            key="peer:"+hashlib.sha256(b"127.0.0.1").hexdigest()
            db.execute("INSERT INTO login_limits VALUES (?,30,unixepoch()+900)",(key,))
        self.assertEqual(c.post("/login",json={"email":"b@example.test","password":self.password},headers={"X-Forwarded-For":"192.0.2.1"}).status_code,429)
    def test_operator_recovery_revokes_sessions(self):
        a,ha=self.login("a@example.test")
        other,headers=self.login("a@example.test")
        b,hb=self.login("b@example.test")
        result=mod.reset_password_local(self.db,"a@example.test","new-synthetic-password")
        self.assertTrue(result["sessions_revoked"])
        self.assertEqual(a.get("/api/records").status_code,401)
        self.assertEqual(other.get("/api/records").status_code,401)
        self.assertEqual(b.get("/api/records").status_code,200)
        c=self.app.test_client()
        self.assertEqual(c.post("/login",json={"email":"a@example.test","password":self.password}).status_code,401)
        self.assertEqual(c.post("/login",json={"email":"a@example.test","password":"new-synthetic-password"}).status_code,200)
    def test_invalid_recovery(self):
        with self.assertRaises(ValueError):
            mod.reset_password_local(self.db,"a@example.test","short")
        with self.assertRaises(ValueError):
            mod.reset_password_local(self.db,"missing@example.test","new-synthetic-password")
        self.login("a@example.test")
if __name__=="__main__":
    unittest.main()
