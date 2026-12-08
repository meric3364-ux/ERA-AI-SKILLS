import json
import tempfile
import unittest
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import ox_saas_jobs as jobs

class JobsTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.path=self.root/"jobs.sqlite3"
        self.workspace=self.root/"workspace"
        self.workspace.mkdir()
        self.catalog=json.loads((ROOT/"catalog/SAAS-BUILDERS.json").read_text())
        self.headers={"Authorization":"Bearer "+"x"*32}
        self.client=jobs.create_app(self.path,self.catalog,"x"*32).test_client()
        self.req={"schema_version":1,"operation":"python-scaffold","name":"demo","kind":"crm"}
    def submit(self):
        r=self.client.post("/v1/jobs",json=self.req,headers=self.headers)
        self.assertEqual(r.status_code,202)
        return r.json
    def test_unauthorized(self):
        self.assertEqual(self.client.post("/v1/jobs",json=self.req).status_code,401)
        self.assertEqual(self.client.get("/v1/jobs/missing",headers={"Authorization":"Bearer wrong"}).status_code,401)
    def test_submission_does_not_execute(self):
        j=self.submit()
        self.assertEqual(j["state"],"pending")
        self.assertEqual(list(self.workspace.iterdir()),[])
        self.assertEqual(self.client.post("/v1/jobs/"+j["id"]+"/approve",headers=self.headers).status_code,404)
    def test_local_approval_and_result(self):
        j=self.submit()
        proposal=jobs.inspect_local(self.path,j["id"])
        self.assertEqual(proposal["proposal_sha256"],j["proposal_sha256"])
        with self.assertRaises(ValueError):
            jobs.approve_and_run_local(self.path,j["id"],"wrong",self.workspace,self.catalog)
        self.assertEqual(jobs.approve_and_run_local(self.path,j["id"],j["proposal_sha256"],self.workspace,self.catalog)["state"],"completed")
        self.assertTrue((self.workspace/"demo/app.py").exists())
        self.assertEqual(self.client.get("/v1/jobs/"+j["id"],headers=self.headers).json["state"],"completed")
        with self.assertRaises(ValueError):
            jobs.approve_and_run_local(self.path,j["id"],j["proposal_sha256"],self.workspace,self.catalog)
    def test_invalid_operation(self):
        self.assertEqual(self.client.post("/v1/jobs",json=dict(self.req,operation="shell"),headers=self.headers).status_code,400)
    def test_changed_catalog(self):
        j=self.submit()
        revised=json.loads(json.dumps(self.catalog))
        for s in revised["skills"]:
            if s["name"]=="martin-saas-builder/saas-router":
                s["blob_sha"]="changed"
        with self.assertRaises(ValueError):
            jobs.approve_and_run_local(self.path,j["id"],j["proposal_sha256"],self.workspace,revised)
        self.assertEqual(list(self.workspace.iterdir()),[])
if __name__=="__main__": unittest.main()
