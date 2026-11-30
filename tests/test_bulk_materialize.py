import sys,tempfile,unittest,json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import bulk_materialize as bulk
class BulkTests(unittest.TestCase):
    def test_phase4(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"out"
            bulk.build(4,out,300)
            report=json.loads((out/"report.json").read_text())
            self.assertEqual(report["total"],1000)
            self.assertEqual(report["generated_instruction_drafts"],500)
            self.assertEqual(len(report["archives"]),4)
            rows=[json.loads(line) for line in (out/"manifest.jsonl").read_text().splitlines()]
            self.assertEqual(len({r["name"] for r in rows}),1000)
            for r in (rows[0],rows[500],rows[-1]):
                with zipfile.ZipFile(out/r["archive"]) as z:
                    content=z.read(r["path"])
                    self.assertEqual(bulk.sha(content),r["sha256"])
                    self.assertIn(("name: "+r["name"]).encode(),content)
            with self.assertRaises(FileExistsError): bulk.build(4,out)
if __name__=="__main__": unittest.main()
