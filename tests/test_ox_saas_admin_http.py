import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import ox_saas_admin_http as api

class AdminHTTPTests(unittest.TestCase):
    def setUp(self):
        self.token="test-"+"x"*48
        self.client=api.create_app(self.token).test_client()
        self.headers={"Authorization":"Bearer "+self.token}
    def test_missing_token(self):
        self.assertEqual(self.client.get("/v1/admin/health").status_code,401)
    def test_wrong_token(self):
        self.assertEqual(self.client.get("/v1/admin/health",headers={"Authorization":"Bearer wrong"}).status_code,401)
    def test_all_allowed_actions(self):
        with patch.object(api,"dispatch",return_value={"status":"ok"}) as call:
            for action in api.ACTIONS:
                result=self.client.get("/v1/admin/"+action,headers=self.headers)
                self.assertEqual(result.status_code,200)
                self.assertEqual(result.json,{"status":"ok"})
                self.assertEqual(result.headers["Cache-Control"],"no-store")
                call.assert_called_with(action)
    def test_unknown_action_denied(self):
        with patch.object(api,"dispatch") as call:
            self.assertEqual(self.client.get("/v1/admin/shell",headers=self.headers).status_code,404)
            call.assert_not_called()
    def test_write_denied(self):
        with patch.object(api,"dispatch") as call:
            self.assertEqual(self.client.post("/v1/admin/health",headers=self.headers).status_code,405)
            call.assert_not_called()
    def test_query_denied(self):
        with patch.object(api,"dispatch") as call:
            self.assertEqual(self.client.get("/v1/admin/health?command=id",headers=self.headers).status_code,400)
            call.assert_not_called()
    def test_diagnostic_error_sanitized(self):
        with patch.object(api,"dispatch",side_effect=RuntimeError("private-detail")):
            response=self.client.get("/v1/admin/health",headers=self.headers)
            self.assertEqual(response.status_code,503)
            self.assertEqual(response.json,{"error":"diagnostic_failed"})
    def test_short_token_denied(self):
        with self.assertRaises(ValueError):
            api.create_app("short")
    def test_root_denied(self):
        with patch.object(api.os,"geteuid",return_value=0):
            with self.assertRaises(RuntimeError):
                api.application()

if __name__=="__main__": unittest.main()
