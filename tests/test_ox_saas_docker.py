import json
import tempfile
import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import ox_saas_docker as d
class DockerTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project=Path(tmp.name)
        self.plan={"schema_version":1,"stack":"python","status":"plan-only","external_actions":[]}
        (self.project/"plan.json").write_text(json.dumps(self.plan))
        for name in ("app.py","requirements.txt","frontend/package.json","frontend/src/main.tsx"):
            p=self.project/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text("fixture")
    def test_generate(self):
        r=d.generate(self.project)
        self.assertEqual(set(r["files"]),set(d.FILES))
        self.assertEqual(r["external_actions"],[])
        self.assertIn("USER 10001:10001",(self.project/"Dockerfile").read_text())
        self.assertIn("127.0.0.1:8000:8000",(self.project/"compose.yaml").read_text())
    def test_no_overwrite(self):
        d.generate(self.project)
        with self.assertRaises(FileExistsError): d.generate(self.project)
    def test_bad_plan(self):
        self.plan["external_actions"]=["deploy"]
        (self.project/"plan.json").write_text(json.dumps(self.plan))
        with self.assertRaises(ValueError): d.generate(self.project)
        self.assertFalse((self.project/"Dockerfile").exists())
    def test_missing_frontend(self):
        (self.project/"frontend/src/main.tsx").unlink()
        with self.assertRaises(ValueError): d.generate(self.project)
if __name__=="__main__": unittest.main()
