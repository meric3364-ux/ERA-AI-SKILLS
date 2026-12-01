"""Generate deterministic candidate records, not implemented skills.
Python 3.9+, standard library. Existing registry remains authoritative.
"""
import argparse, itertools, json, sqlite3, hashlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
TARGETS={4:1000,5:3000,6:10000,7:50000,8:100000,9:500000}

def inputs():
    registry=json.loads((ROOT/"registry.json").read_text(encoding="utf-8"))
    base=[record for record in registry if record.get("catalog_seed", True)]
    axes=json.loads((ROOT/"catalog/axes.json").read_text(encoding="utf-8"))
    if len(base)!=500 or len({r["name"] for r in base})!=500:
        raise ValueError("Expected 500 unique curated starter records; revise catalog version before changing base")
    return base,axes

def records(phase):
    base,axes=inputs()
    yield from base
    limit=TARGETS[phase]-len(base)
    # Context-major order distributes early milestones across base capabilities.
    for context,activity,seed in itertools.islice(itertools.product(axes["contexts"],axes["activities"],base),limit):
        name=json.dumps([seed["name"],activity,context],separators=(",",":"))
        digest=hashlib.sha256(name.encode()).hexdigest()[:32]
        yield {"name":f"candidate-{digest}","category":seed["category"],
               "description":f"{activity.replace('-',' ')} for {seed['name']} in {context.replace('-',' ')} context",
               "base_skill":seed["name"],"base_path":seed["path"],
               "activity":activity,"context":context,"status":"generated-candidate"}

def build(phase,output):
    if output.exists(): raise FileExistsError(output)
    output.parent.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(output)
    try:
        db.execute("CREATE TABLE skills (name TEXT PRIMARY KEY, category TEXT NOT NULL, status TEXT NOT NULL, description TEXT NOT NULL, record TEXT NOT NULL)")
        db.executemany("INSERT INTO skills VALUES (?,?,?,?,?)",((r["name"],r["category"],r["status"],r["description"],json.dumps(r,ensure_ascii=False)) for r in records(phase)))
        db.execute("CREATE INDEX category_status ON skills(category,status)")
        count=db.execute("SELECT COUNT(*) FROM skills").fetchone()[0]
        if count!=TARGETS[phase]: raise ValueError(f"Expected {TARGETS[phase]}, got {count}")
        db.commit()
        print(f"{count} records; {count-500} generated candidates; 500 starter instruction drafts")
    except BaseException:
        db.close()
        output.unlink(missing_ok=True)
        raise
    finally:
        db.close()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--phase",type=int,choices=TARGETS,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    build(a.phase,a.output)
if __name__=="__main__": main()
