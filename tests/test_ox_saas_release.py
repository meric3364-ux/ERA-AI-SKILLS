import tempfile
import unittest
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import ox_saas_release as release
class ReleaseTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.dest=Path(t.name)
    def test_reproducibility(self):
        other=self.dest/"other"
        other.mkdir()
        a=release.build(ROOT,self.dest,"1.0.0")
        b=release.build(ROOT,other,"1.0.0")
        self.assertEqual(a["sha256"],b["sha256"])
        self.assertEqual(release.verify(a["path"],a["sha256"])["status"],"verified")
        self.assertFalse(a["production_ready"])
    def test_tamper(self):
        a=release.build(ROOT,self.dest,"1.0.0")
        p=Path(a["path"])
        p.write_bytes(p.read_bytes()+b"tampered")
        with self.assertRaises(ValueError):
            release.verify(p,a["sha256"])
    def test_overwrite(self):
        release.build(ROOT,self.dest,"1.0.0")
        with self.assertRaises(FileExistsError):
            release.build(ROOT,self.dest,"1.0.0")
    def test_invalid_version(self):
        with self.assertRaises(ValueError):
            release.build(ROOT,self.dest,"../bad")
if __name__=="__main__": unittest.main()
