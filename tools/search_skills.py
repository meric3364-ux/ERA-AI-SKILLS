"""Search the skill registry by name, description, category or status."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("query",nargs="?",default="")
    p.add_argument("--category")
    p.add_argument("--status")
    p.add_argument("--json",action="store_true")
    a=p.parse_args()
    terms=a.query.casefold().split()
    records=json.loads((ROOT/"registry.json").read_text(encoding="utf-8"))
    matches=[]
    for r in records:
        hay=" ".join(str(r.get(k,"")) for k in ("name","description","category","status")).casefold()
        if all(t in hay for t in terms) and (not a.category or a.category==r["category"]) and (not a.status or a.status==r["status"]):
            matches.append(r)
    if a.json:
        print(json.dumps(matches,indent=2,ensure_ascii=False))
    else:
        for r in matches:
            print(f"{r['name']} [{r['category']}] — {r['description']}")
        print(f"{len(matches)} matches")
if __name__=="__main__":
    main()
