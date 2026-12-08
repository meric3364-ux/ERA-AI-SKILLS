import json
import tempfile
import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from ox_saas_dotnet import generate,FILES

class DotnetGeneratorTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.parent=Path(tmp.name)
        self.plan={"schema_version":1,"stack":"dotnet","status":"plan-only","external_actions":[]}
    def test_generation(self):
        r=generate("ox-demo",self.plan,self.parent)
        self.assertEqual(r["external_actions"],[])
        self.assertEqual(set(r["files"]),set(FILES)|{"plan.json"})
        self.assertEqual(json.loads((self.parent/"ox-demo/plan.json").read_text()),self.plan)
        self.assertIn("net10.0",(self.parent/"ox-demo/OxDemo.csproj").read_text())
    def test_existing(self):
        generate("ox-demo",self.plan,self.parent)
        with self.assertRaises(FileExistsError): generate("ox-demo",self.plan,self.parent)
    def test_bad_name(self):
        for name in ("../escape","/escape","A","a/b",""):
            with self.assertRaises(ValueError): generate(name,self.plan,self.parent)
    def test_bad_plan(self):
        for patch in ({"stack":"python"},{"external_actions":["deploy"]},{"status":"active"},{"schema_version":2}):
            with self.assertRaises(ValueError): generate("ox-demo",dict(self.plan,**patch),self.parent)
        self.assertFalse((self.parent/"ox-demo").exists())
if __name__=="__main__": unittest.main()
