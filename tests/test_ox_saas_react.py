import importlib.util
import tempfile
import unittest
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("react",ROOT/"tools/ox_saas_react.py")
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
class ReactTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project=Path(tmp.name)
        self.plan={"schema_version":1,"stack":"python","status":"plan-only","external_actions":[]}
        (self.project/"app.py").write_text("# fixture")
        (self.project/"plan.json").write_text(json.dumps(self.plan))
    def test_generation(self):
        result=mod.generate(self.project)
        self.assertEqual(result["external_actions"],[])
        self.assertEqual(set(result["files"]),set(mod.FILES))
        package=json.loads((self.project/"frontend/package.json").read_text())
        self.assertTrue(package["private"])
        self.assertIn("react",package["dependencies"])
        self.assertIn("tsc",package["scripts"]["build"])
        self.assertTrue((self.project/"frontend/src/main.tsx").is_file())
    def test_no_overwrite(self):
        mod.generate(self.project)
        with self.assertRaises(FileExistsError):
            mod.generate(self.project)
    def test_reject_external_action(self):
        self.plan["external_actions"]=["deploy"]
        (self.project/"plan.json").write_text(json.dumps(self.plan))
        with self.assertRaises(ValueError):
            mod.generate(self.project)
        self.assertFalse((self.project/"frontend").exists())
if __name__=="__main__":
    unittest.main()
