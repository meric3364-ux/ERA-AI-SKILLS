import json
import tempfile
import unittest
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import ox_saas_gateway as g

class GatewayTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.workspace=Path(tmp.name)
        self.catalog=json.loads((ROOT/"catalog/SAAS-BUILDERS.json").read_text())
        self.req={"schema_version":1,"operation":"python-scaffold","name":"demo","kind":"crm"}
    def test_preview_has_no_side_effect(self):
        p=g.preview(self.req,self.catalog)
        self.assertEqual(p["status"],"awaiting-local-approval")
        self.assertEqual(list(self.workspace.iterdir()),[])
    def test_all_operations(self):
        for i,op in enumerate(sorted(g.OPERATIONS)):
            req=dict(self.req,operation=op,name=f"demo-{i}")
            p=g.preview(req,self.catalog)
            result=g.execute(req,self.workspace,self.catalog,p["request_sha256"])
            self.assertEqual(result["external_actions"],[])
            self.assertEqual(result["runtime_tests"],"not-run")
            self.assertTrue(result["files"])
            for f in result["files"]:
                import hashlib
                self.assertEqual(hashlib.sha256((self.workspace/req["name"]/f["path"]).read_bytes()).hexdigest(),f["sha256"])
            with self.assertRaises(FileExistsError):
                g.execute(req,self.workspace,self.catalog,p["request_sha256"])
    def test_changed_request(self):
        p=g.preview(self.req,self.catalog)
        with self.assertRaises(ValueError):
            g.execute(dict(self.req,name="changed"),self.workspace,self.catalog,p["request_sha256"])
        self.assertEqual(list(self.workspace.iterdir()),[])
    def test_reject_unsafe_requests(self):
        for patch in ({"operation":"shell"},{"operation":"deploy"},{"name":"../escape"},{"command":"ls"},{"schema_version":True}):
            with self.assertRaises(ValueError):
                g.preview(dict(self.req,**patch),self.catalog)
    def test_symlink_target(self):
        (self.workspace/"demo").symlink_to(self.workspace/"missing")
        with self.assertRaises(FileExistsError):
            g.execute(self.req,self.workspace,self.catalog,g.digest(self.req))
if __name__=="__main__": unittest.main()
