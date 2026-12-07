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


class MCPAccessTests(unittest.TestCase):
    def test_unknown_servers_and_tools_are_denied(self):
        from ox_access import load_access, permitted
        policy = load_access()
        self.assertTrue(permitted(policy, "era-ai-skills", "get_skill"))
        self.assertFalse(permitted(policy, "unregistered", "get_skill"))
        self.assertFalse(permitted(policy, "era-ai-skills", "delete_skill", change_authorized=True))

    def test_change_requires_both_server_and_action_authorization(self):
        from ox_access import permitted
        rules = {"read": [], "change": ["create"], "allow_changes": False}
        policy = {"service": rules}
        self.assertFalse(permitted(policy, "service", "create", change_authorized=True))
        rules["allow_changes"] = True
        self.assertFalse(permitted(policy, "service", "create"))
        self.assertTrue(permitted(policy, "service", "create", change_authorized=True))
