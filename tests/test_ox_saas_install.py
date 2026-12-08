import tempfile
import unittest
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import ox_saas_install as i

class InstallerTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.dest=Path(t.name)
    def test_install_verify(self):
        r=i.install(ROOT,self.dest,"1.0.0")
        target=Path(r["directory"])
        self.assertEqual(i.verify(target)["status"],"verified")
        self.assertTrue((target/"tools/ox_saas_gateway.py").is_file())
        self.assertTrue((target/"tools/ox_saas_mcp.py").is_file())
    def test_versions_preserved(self):
        i.install(ROOT,self.dest,"1.0.0")
        i.install(ROOT,self.dest,"1.0.1")
        with self.assertRaises(FileExistsError):
            i.install(ROOT,self.dest,"1.0.0")
        self.assertEqual(i.verify(self.dest/"ox-saas-1.0.0")["status"],"verified")
    def test_invalid_version(self):
        with self.assertRaises(ValueError):
            i.install(ROOT,self.dest,"../bad")
    def test_tampered_file(self):
        r=i.install(ROOT,self.dest,"1.0.0")
        target=Path(r["directory"])
        (target/"tools/ox_saas_gateway.py").write_text("tampered")
        with self.assertRaises(ValueError):
            i.verify(target)
    def test_source_tampering(self):
        src=self.dest/"source"
        src.mkdir()
        for name,data in i.collect(ROOT).items():
            p=src/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)
        (src/"tools/ox_saas_gateway.py").write_text("tampered")
        with self.assertRaises(ValueError):
            i.install(src,self.dest,"1.0.0")
        self.assertFalse((self.dest/"ox-saas-1.0.0").exists())
if __name__=="__main__": unittest.main()
