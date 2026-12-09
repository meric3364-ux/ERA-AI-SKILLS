import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from ox import RouteError, Workflow, plan, run


class RoutingTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.logs = Path(temp.name)
        self.calls = []
        self.workflows = {
            "preflight": self.workflow("preflight"),
            "left": self.workflow("left", ("preflight",)),
            "right": self.workflow("right", ("preflight",)),
            "target": self.workflow("target", ("left", "right"), {"workspace.read"}),
        }

    def workflow(self, name, dependencies=(), permissions=()):
        return Workflow(name, lambda: self.calls.append(name), frozenset(permissions), dependencies)

    def events(self):
        log, = self.logs.glob("ox-*.jsonl")
        return [json.loads(line)["event"] for line in log.read_text().splitlines()]

    def test_dependencies_run_once_before_target(self):
        run("target", {"workspace.read"}, self.logs, self.workflows)
        self.assertEqual(self.calls, ["preflight", "left", "right", "target"])
        self.assertEqual(
            self.events(),
            ["run_started"] + ["workflow_started", "workflow_succeeded"] * 4 + ["run_succeeded"],
        )

    def test_missing_grant_denies_entire_plan(self):
        with self.assertRaisesRegex(RouteError, "Missing grants"):
            run("target", set(), self.logs, self.workflows)
        self.assertEqual(self.calls, [])
        self.assertEqual(self.events(), ["run_started", "run_denied"])

    def test_unknown_dependency(self):
        del self.workflows["preflight"]
        with self.assertRaisesRegex(RouteError, "Unknown workflow"):
            plan("target", self.workflows)

    def test_cycle(self):
        self.workflows["preflight"] = self.workflow("preflight", ("target",))
        with self.assertRaisesRegex(RouteError, "cycle"):
            plan("target", self.workflows)

    def test_failure_stops_remaining_steps(self):
        def fail():
            raise RuntimeError("private payload")

        self.workflows["preflight"] = Workflow("failure", fail, frozenset())
        with self.assertRaisesRegex(RuntimeError, "private payload"):
            run("target", {"workspace.read"}, self.logs, self.workflows)
        self.assertEqual(self.calls, [])
        self.assertEqual(
            self.events(), ["run_started", "workflow_started", "workflow_failed", "run_failed"]
        )
        log, = self.logs.glob("ox-*.jsonl")
        self.assertNotIn("private payload", log.read_text())

    def test_unavailable_log_prevents_execution(self):
        with self.assertRaises(FileNotFoundError):
            run("target", {"workspace.read"}, self.logs / "absent", self.workflows)
        self.assertEqual(self.calls, [])


class GenjutsuCatalogTests(unittest.TestCase):
    def test_catalog_and_marketplace_agree_on_pin(self):
        from search_skills import ROOT, load_records, match_skills

        repo = "AThevon/genjutsu"
        pin = "a22540b623590505879d6489dd03d7f3072bce05"
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        plugin, = (p for p in marketplace["plugins"] if p["name"] == "genjutsu")
        self.assertEqual(plugin["source"]["sha"], pin)
        self.assertEqual(plugin["source"]["url"], f"https://github.com/{repo}.git")
        records = match_skills(load_records(), "genjutsu", category="upstream")
        names = {r["name"] for r in records}
        self.assertEqual(len(records), 21)
        self.assertEqual(len(names), len(records))
        self.assertTrue({"genjutsu/cast", "genjutsu/paint", "genjutsu/bunshin",
                         "genjutsu/ui-ux-pro-max", "genjutsu/bundle-router"} <= names)
        for record in records:
            self.assertEqual(record["status"], "external-reference")
            self.assertTrue(record["url"].startswith(f"https://github.com/{repo}/blob/{pin}/"))
        wrapper, = [r for r in load_records() if r["name"] == "genjutsu-production-router"]
        self.assertTrue((ROOT / wrapper["path"]).is_file())
        self.assertEqual(wrapper["status"], "instruction-draft")
