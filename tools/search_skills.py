"""Search the skill registry by name, description, category or status."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def match_skills(records, query="", category=None, status=None):
    terms = query.casefold().split()
    matches = []
    for record in records:
        if category and record["category"] != category:
            continue
        if status and record["status"] != status:
            continue
        text = " ".join(
            str(record.get(key, "")) for key in ("name", "description", "category", "status")
        ).casefold()
        if all(term in text for term in terms):
            matches.append(record)
    return matches

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("query",nargs="?",default="")
    p.add_argument("--category")
    p.add_argument("--status")
    p.add_argument("--json",action="store_true")
    a=p.parse_args()
    records=json.loads((ROOT/"registry.json").read_text(encoding="utf-8"))
    matches=match_skills(records, a.query, a.category, a.status)
    if a.json:
        print(json.dumps(matches,indent=2,ensure_ascii=False))
    else:
        for r in matches:
            print(f"{r['name']} [{r['category']}] — {r['description']}")
        print(f"{len(matches)} matches")
if __name__=="__main__":
    main()
