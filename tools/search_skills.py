"""Search the skill registry by name, description, category or status."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_ecc_records():
    collection = json.loads((ROOT / "catalog" / "ecc.json").read_text(encoding="utf-8"))
    source = f"https://github.com/{collection['repository']}/blob/{collection['revision']}"
    return [
        {
            "name": f"ecc/{skill['name']}",
            "category": "ecc",
            "description": f"Upstream ECC skill reference for {skill['name'].replace('-', ' ')}.",
            "status": "external-reference",
            "url": f"{source}/{skill['paths'][0]}",
        }
        for skill in collection["skills"]
    ]


def load_upstream_records():
    collections = json.loads((ROOT / "catalog" / "upstream.json").read_text(encoding="utf-8"))
    return [
        {
            "name": f"{collection['slug']}/{skill['name']}",
            "category": "upstream",
            "description": skill["description"],
            "status": "external-reference",
            "url": f"https://github.com/{collection['repository']}/blob/{collection['revision']}/{skill['path']}",
        }
        for collection in collections
        for skill in collection["skills"]
    ]


def load_records():
    registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    return registry + load_ecc_records() + load_upstream_records()


def match_skills(records, query="", category=None, status=None):
    terms = query.casefold().replace("-", " ").split()
    matches = []
    for record in records:
        if category and record["category"] != category:
            continue
        if status and record["status"] != status:
            continue
        text = " ".join(
            str(record.get(key, "")).replace("-", " ")
            for key in ("name", "description", "category", "status")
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
    matches=match_skills(load_records(), a.query, a.category, a.status)
    if a.json:
        print(json.dumps(matches,indent=2,ensure_ascii=False))
    else:
        for r in matches:
            print(f"{r['name']} [{r['category']}] — {r['description']}")
            if "url" in r:
                print(f"  {r['url']}")
        print(f"{len(matches)} matches")
if __name__=="__main__":
    main()
