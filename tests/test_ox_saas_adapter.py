import importlib.util
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("adapter", ROOT / "tools" / "ox_saas_adapter.py")
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)
class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / "catalog" / "SAAS-BUILDERS.json").read_text())
    def test_all_routes(self):
        for kind in adapter.ROUTES:
            for stack in adapter.STACKS:
                with self.subTest(kind=kind, stack=stack):
                    p = adapter.plan(kind, stack, self.catalog)
                    self.assertEqual(p["status"], "plan-only")
                    self.assertEqual(p["external_actions"], [])
                    self.assertEqual(len(p["skills"]), len({s["name"] for s in p["skills"]}))
    def test_unknown_kind(self):
        with self.assertRaises(ValueError):
            adapter.plan("unknown", "existing", self.catalog)
    def test_missing_skill(self):
        self.catalog["skills"] = []
        with self.assertRaises(ValueError):
            adapter.plan("crm", "existing", self.catalog)
    def test_unverified_skill(self):
        for s in self.catalog["skills"]:
            s["status"] = "draft"
        with self.assertRaises(ValueError):
            adapter.plan("crm", "existing", self.catalog)
    def test_duplicate(self):
        self.catalog["skills"].append(self.catalog["skills"][0])
        with self.assertRaises(ValueError):
            adapter.plan("crm", "existing", self.catalog)
if __name__ == "__main__":
    unittest.main()
