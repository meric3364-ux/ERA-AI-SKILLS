import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import era_release
import ox


class RouterTests(unittest.TestCase):
    def setUp(self):
        self.routes = ox.load_routes(ox.load_records())

    def test_exact_and_phrase_routes(self):
        self.assertEqual(ox.select_route("Frontend-test-plan", self.routes), "frontend-test-plan")
        self.assertEqual(ox.select_route("Write a UI test plan for a profile", self.routes), "frontend-test-plan")

    def test_ambiguous_and_unreviewed_tasks_do_not_route(self):
        self.assertIsNone(ox.select_route("UI test plan plus skill license review", self.routes))
        self.assertIsNone(ox.select_route("moli-os installer", self.routes))

    def test_changed_instruction_fails_closed(self):
        records = [{"name": "demo", "category": "docs", "status": "instruction-draft",
                    "path": "skills/docs/demo/SKILL.md"}]
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / records[0]["path"]
            path.parent.mkdir(parents=True)
            path.write_bytes(b"changed")
            manifest = {"schema": 1, "engine": "codex", "routes": {"demo": {
                "aliases": ["demo"], "sha256": hashlib.sha256(b"reviewed").hexdigest()}}}
            (root / "catalog").mkdir()
            (root / "catalog/ox-runtime.json").write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Review changed instructions"):
                ox.load_routes(records, root)

    @patch("ox.codex_binary", return_value="/trusted/codex")
    @patch("ox.subprocess.run")
    def test_codex_args_and_prompt(self, run, _binary):
        run.return_value = subprocess.CompletedProcess([], 0, stdout="result", stderr="hidden")
        self.assertEqual(ox.execute("Reviewed instructions", "User-supplied text"), "result")
        args, kwargs = run.call_args
        self.assertIn("read-only", args[0])
        self.assertIn("shell_tool", args[0])
        self.assertIn("apps", args[0])
        self.assertIn("--ignore-user-config", args[0])
        self.assertNotIn("User-supplied text", args[0])
        self.assertIn("User-supplied text", kwargs["input"])

    @patch("ox.codex_binary", return_value="/trusted/codex")
    @patch("ox.subprocess.run")
    def test_codex_error_does_not_expose_stderr(self, run, _binary):
        run.return_value = subprocess.CompletedProcess([], 2, stdout="", stderr="hidden")
        with self.assertRaisesRegex(ValueError, "status 2") as error:
            ox.execute("Workflow", "Task")
        self.assertNotIn("hidden", str(error.exception))

    @patch("ox.codex_binary", return_value="/trusted/codex")
    @patch("ox.subprocess.run")
    def test_codex_reports_runtime_and_login_failures_without_raw_stderr(self, run, _binary):
        cases = (
            ("Your access token could not be refreshed", "session expired"),
            ("Failed to initialize app server: Read-only file system", "writable runtime directory"),
        )
        for diagnostic, expected in cases:
            with self.subTest(diagnostic=diagnostic):
                run.return_value = subprocess.CompletedProcess(
                    [], 1, stdout="", stderr=f"{diagnostic}\nprivate CLI output"
                )
                with self.assertRaisesRegex(ValueError, expected) as error:
                    ox.execute("Workflow", "Task")
                self.assertNotIn("private CLI output", str(error.exception))


class ReleaseTests(unittest.TestCase):
    def test_archive_rejects_traversal_and_symlinks(self):
        symlink = zipfile.ZipInfo("skill")
        symlink.create_system = 3
        symlink.external_attr = 0o120777 << 16
        for item in ("../escape", symlink):
            with self.subTest(item=item), tempfile.TemporaryDirectory() as folder:
                data = io.BytesIO()
                with zipfile.ZipFile(data, "w") as archive:
                    archive.writestr(item, "outside")
                with self.assertRaises(ValueError):
                    era_release.extract_snapshot(data.getvalue(), Path(folder))

    @patch("era_release.check_release", side_effect=subprocess.CalledProcessError(1, ["validate"]))
    @patch("era_release.git")
    def test_failed_install_preserves_active_version(self, git, _check):
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w") as archive:
            archive.writestr("README.md", "new release")
        git.return_value = data.getvalue()
        with tempfile.TemporaryDirectory() as folder:
            prefix = Path(folder)
            era_release.activate(prefix, "a" * 40)
            with self.assertRaises(subprocess.CalledProcessError):
                era_release.install(prefix, "b" * 40)
            self.assertEqual((prefix / "active").read_text().strip(), "a" * 40)
            self.assertFalse(era_release.release_path(prefix, "b" * 40).exists())


if __name__ == "__main__":
    unittest.main()
