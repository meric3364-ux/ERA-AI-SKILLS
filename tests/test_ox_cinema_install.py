import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "ox.py"


class CinemaInstallTest(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def test_install_is_grant_gated_and_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            dst = Path(temp) / "skills"
            common = ("run", "cinema-skills-install", "--log-dir", temp, "--destination", dst,
                      "--grant", "catalog.read", "--grant", "workspace.read")
            result = self.invoke(*common)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Missing grants: workspace.write", result.stderr)
            self.assertFalse(dst.exists())
            result = self.invoke(*common, "--grant", "workspace.write")
            self.assertEqual(result.returncode, 0, result.stderr)
            actual = sorted(dst.glob("*/SKILL.md"))
            self.assertEqual(len(actual), 4)
            for f in actual:
                self.assertEqual(f.read_bytes(), (ROOT / "skills/cinema-production" / f.parent.name / "SKILL.md").read_bytes())
            self.assertNotEqual(self.invoke(*common, "--grant", "workspace.write").returncode, 0)
            self.assertEqual(actual, sorted(dst.glob("*/SKILL.md")))

    def test_plan_discloses_dependencies_and_write_permission(self):
        result = self.invoke("plan", "cinema-skills-install")
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual([row["workflow"] for row in plan],
                         ["registry-summary", "registry-validate", "cinema-skills-install"])
        self.assertEqual(plan[-1]["permissions"], ["workspace.write"])


if __name__ == "__main__":
    unittest.main()
