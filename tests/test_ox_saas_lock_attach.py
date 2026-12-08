import hashlib
import json
import tempfile
import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import ox_saas_lock_attach as lock

class LockAttachTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        self.project=self.root/"app"
        self.project.mkdir()
        (self.project/"frontend").mkdir()
        (self.project/"plan.json").write_text(json.dumps({"schema_version":1,"stack":"python","status":"plan-only","external_actions":[]}))
        self.package={"dependencies":{"react":"^19.0.0"}}
        (self.project/"frontend/package.json").write_text(json.dumps(self.package))
        self.snapshot=self.root/"snapshot"
        self.snapshot.mkdir()
        (self.snapshot/"requirements.lock").write_text("Flask==3.1.0 --hash=sha256:"+"a"*64+"\n")
        self.npm={"lockfileVersion":3,"packages":{"":self.package,"node_modules/react":{"version":"19.0.0","resolved":"https://registry.npmjs.org/react/-/react-19.0.0.tgz","integrity":"sha512-YWJjZA=="}}}
        self.write_npm()
    def write_npm(self):
        (self.snapshot/"npm-package-lock.json").write_text(json.dumps(self.npm))
    def apply(self,python_hash=None):
        return lock.attach(self.project,self.snapshot,python_hash or lock.digest((self.snapshot/"requirements.lock").read_bytes()),lock.digest((self.snapshot/"npm-package-lock.json").read_bytes()),"linux-ci-test")
    def test_attach(self):
        result=self.apply()
        self.assertFalse(result["production_ready"])
        self.assertEqual(result["external_actions"],[])
        self.assertEqual((self.project/"requirements.lock").read_bytes(),(self.snapshot/"requirements.lock").read_bytes())
        self.assertEqual((self.project/"frontend/package-lock.json").read_bytes(),(self.snapshot/"npm-package-lock.json").read_bytes())
    def test_digest_mismatch(self):
        with self.assertRaises(ValueError): self.apply("b"*64)
        self.assertFalse((self.project/"requirements.lock").exists())
    def test_overwrite(self):
        self.apply()
        with self.assertRaises(FileExistsError): self.apply()
    def test_manifest_mismatch(self):
        self.npm["packages"][""]={"dependencies":{"react":"18.0.0"}}
        self.write_npm()
        with self.assertRaises(ValueError): self.apply()
    def test_external_registry(self):
        self.npm["packages"]["node_modules/react"]["resolved"]="https://example.test/react.tgz"
        self.write_npm()
        with self.assertRaises(ValueError): self.apply()
    def test_unpinned_python(self):
        (self.snapshot/"requirements.lock").write_text("Flask>=3.1\n")
        with self.assertRaises(ValueError): self.apply()
    def test_duplicate_python(self):
        p=self.snapshot/"requirements.lock"
        p.write_text(p.read_text()+p.read_text())
        with self.assertRaises(ValueError): self.apply()
if __name__=="__main__": unittest.main()
