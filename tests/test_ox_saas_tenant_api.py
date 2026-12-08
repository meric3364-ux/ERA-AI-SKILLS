import sys
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import ox_saas_tenant_api as api
class TenantTests(unittest.TestCase):
    def setUp(self):
        self.identity={"tenant_id":7,"role":"admin"}
        self.conn=MagicMock()
        self.app=api.create_app(lambda:self.identity,lambda:self.conn).test_client()
    @patch("ox_saas_tenant_api.records.list_records",return_value=[(1,"test")])
    def test_server_tenant(self,fn):
        self.assertEqual(self.app.get("/api/records?tenant_id=99").status_code,200)
        self.assertEqual(fn.call_args.args[1],7)
    @patch("ox_saas_tenant_api.records.add_record")
    def test_injection_rejected(self,fn):
        self.assertEqual(self.app.post("/api/records",json={"name":"x","tenant_id":99}).status_code,400)
        fn.assert_not_called()
    def test_no_identity(self):
        self.identity=None
        self.assertEqual(self.app.get("/api/records").status_code,401)
    def test_viewer_write_denied(self):
        self.identity["role"]="viewer"
        self.assertEqual(self.app.post("/api/records",json={"name":"x"}).status_code,403)
    @patch("ox_saas_tenant_api.records.add_record",return_value=3)
    def test_admin_write(self,fn):
        self.assertEqual(self.app.post("/api/records",json={"name":"x"}).status_code,201)
        self.assertEqual(fn.call_args.args[1],7)
if __name__=="__main__": unittest.main()
