"""Create a review-required candidate draft outside the authoritative registry."""
import argparse,json,re,sqlite3
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("database",type=Path)
    p.add_argument("name")
    p.add_argument("--destination",type=Path,required=True)
    a=p.parse_args()
    if not re.fullmatch(r"candidate-[a-f0-9]{16}",a.name): p.error("Invalid candidate identifier")
    if not a.database.is_file(): p.error("Database not found")
    with sqlite3.connect(a.database.resolve().as_uri()+"?mode=ro",uri=True) as db:
        row=db.execute("SELECT record FROM skills WHERE name=? AND status='generated-candidate'",(a.name,)).fetchone()
    if not row: p.error("Candidate not found")
    r=json.loads(row[0])
    base=next((s for s in json.loads((ROOT/"registry.json").read_text(encoding="utf-8")) if s["name"]==r["base_skill"]),None)
    if not base: p.error("Base skill not found")
    source=(ROOT/base["path"]).resolve()
    if not source.is_relative_to(ROOT/"skills"): p.error("Invalid base path")
    original=source.read_text(encoding="utf-8")
    body=original.split("\n---\n",1)[1]
    target=a.destination.expanduser()/a.name
    target.mkdir(parents=True,exist_ok=False)
    (target/"SKILL.md").write_text("---\nname: "+a.name+"\ndescription: "+json.dumps(r["description"])+"\n---\n\n# Candidate draft — review required\n\nActivity: "+r["activity"]+"\n\nContext: "+r["context"]+"\n\nAdapt the base procedure to these constraints. Do not assume compatibility, authorization or successful execution. Complete task-specific instructions, negative tests and human review before installation.\n\n## Base reference\n"+body,encoding="utf-8")
    print(target)
if __name__=="__main__": main()
