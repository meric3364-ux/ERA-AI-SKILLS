"""Create an instruction skill without overwriting existing files."""
import argparse, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def slug(value):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value) or len(value)>64:
        raise argparse.ArgumentTypeError("Use a lowercase hyphenated slug, max 64 characters")
    return value

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("category",type=slug)
    p.add_argument("name",type=slug)
    p.add_argument("description")
    a=p.parse_args()
    d=a.description.strip()
    if not d or len(d)>1024 or "\n" in d or "\r" in d:
        p.error("Description must be one line, 1–1024 characters")
    registry=ROOT/"registry.json"
    records=json.loads(registry.read_text(encoding="utf-8"))
    if any(x["name"]==a.name for x in records):
        p.error("Skill name already registered")
    path=ROOT/"skills"/a.category/a.name/"SKILL.md"
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("x",encoding="utf-8") as f:
        f.write(f"---\nname: {a.name}\ndescription: {json.dumps(d,ensure_ascii=False)}\n---\n\n# {a.name}\n\n## Inputs\nTODO\n\n## Procedure\nTODO\n\n## Output\nTODO\n\n## Acceptance\nTODO\n")
    records.append(dict(name=a.name,category=a.category,description=d,path=path.relative_to(ROOT).as_posix(),status="template"))
    registry.write_text(json.dumps(records,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(path.relative_to(ROOT))
    print("Complete TODOs and regenerate catalog before committing.")
if __name__=="__main__":
    main()
