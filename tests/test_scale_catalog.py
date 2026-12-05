import importlib.util,json,sqlite3,tempfile,unittest
from contextlib import closing
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("scale_catalog",ROOT/"tools/scale_catalog.py")
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
class CatalogTests(unittest.TestCase):
    def test_all_phase_counts_and_unique_names(self):
        for phase,target in module.TARGETS.items():
            names={r["name"] for r in module.records(phase)}
            self.assertEqual(len(names),target)
    def test_sqlite_small(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"catalog.db"
            module.build(4,path)
            with closing(sqlite3.connect(path)) as db:
                self.assertEqual(db.execute("select count(*) from skills").fetchone()[0],1000)
                self.assertEqual(db.execute("select count(*) from skills where status='generated-candidate'").fetchone()[0],500)
            with self.assertRaises(FileExistsError): module.build(4,path)
    def test_preserve_base(self):
        base,_=module.inputs()
        self.assertEqual(list(module.records(4))[:500],base)
if __name__=="__main__": unittest.main()
