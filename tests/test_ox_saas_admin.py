import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import ox_saas_admin as admin

class AdminTests(unittest.TestCase):
    def test_unknown_actions_denied(self):
        for action in ("shell","restart","backup","health; id","../health"):
            with self.assertRaises(ValueError):
                admin.dispatch(action)
    def test_fixed_database_path(self):
        with patch.object(admin,"health",return_value={"status":"ok"}) as h:
            self.assertEqual(admin.dispatch("health"),{"status":"ok"})
            h.assert_called_once_with(admin.BASE/"state/jobs.sqlite3")
    def test_gateway_authentication(self):
        with patch.object(admin.urllib.request,"build_opener") as opener:
            opener.return_value.open.side_effect=HTTPError("http://127.0.0.1:18765",401,"Unauthorized",{},io.BytesIO(b'{"error":"unauthorized"}'))
            self.assertEqual(admin.dispatch("gateway-health"),{"status":"ok","http_status":401})
    def test_wrong_service_rejected(self):
        with patch.object(admin.urllib.request,"build_opener") as opener:
            opener.return_value.open.side_effect=HTTPError("http://127.0.0.1:18765",404,"Not found",{},io.BytesIO(b'{}'))
            self.assertEqual(admin.dispatch("gateway-health")["status"],"review-required")
    def test_fixed_supervisor_arguments(self):
        with patch.object(admin.subprocess,"run") as run:
            run.return_value.returncode=0
            run.return_value.stdout="ox-gateway RUNNING pid 123"
            self.assertTrue(admin.dispatch("gateway-status")["gateway_running"])
            self.assertEqual(run.call_args.args[0][-2:],["status","ox-gateway"])
            self.assertNotIn("shell",run.call_args.kwargs)
    def test_root_refused(self):
        with patch.object(admin.os,"geteuid",return_value=0):
            with self.assertRaises(SystemExit):
                admin.main()

if __name__=="__main__": unittest.main()
