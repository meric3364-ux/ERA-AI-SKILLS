import importlib.util
import tempfile
import unittest
import json
import py_compile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("scaffold", ROOT / "tools/ox_saas_scaffold.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
class ScaffoldTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.parent = Path(self.tmp.name)
        self.plan = {"schema_version":1,"status":"plan-only","stack":"python","external_actions":[]}
    def test_files_and_syntax(self):
        result = mod.scaffold("demo", self.plan, self.parent)
        self.assertEqual(result["external_actions"], [])
        target = self.parent / "demo"
        self.assertEqual(set(result["files"]), {"app.py","static/index.html","test_app.py","requirements.txt",".gitignore","plan.json","README.md"})
        self.assertEqual(json.loads((target/"plan.json").read_text()), self.plan)
        for p in ("app.py","test_app.py"):
            py_compile.compile(str(target/p), doraise=True)
    def test_no_overwrite(self):
        mod.scaffold("demo", self.plan, self.parent)
        with self.assertRaises(FileExistsError):
            mod.scaffold("demo", self.plan, self.parent)
    def test_bad_names(self):
        for name in ("../escape","/tmp/escape","A","", "a/b"):
            with self.assertRaises(ValueError):
                mod.scaffold(name, self.plan, self.parent)
    def test_bad_plan(self):
        for patch in ({"stack":"dotnet"},{"external_actions":["deploy"]},{"status":"approved"},{"schema_version":2}):
            with self.assertRaises(ValueError):
                mod.scaffold("demo", dict(self.plan, **patch), self.parent)
        self.assertFalse((self.parent/"demo").exists())
if __name__ == "__main__":
    unittest.main()
