"""Limited structural checks; not a behavioral or security certification."""
import json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    records=json.loads((ROOT/"registry.json").read_text(encoding="utf-8"))
    errors=[]; names=set(); paths=set()
    for item in records:
        n=item["name"]; rel=item["path"]; d=item["description"]
        expected=f"skills/{item['category']}/{n}/SKILL.md"
        if n in names or rel in paths: errors.append(f"Duplicate: {n}")
        names.add(n);paths.add(rel)
        if rel!=expected or not re.fullmatch(r"skills/[a-z0-9]+(?:-[a-z0-9]+)*/[a-z0-9]+(?:-[a-z0-9]+)*/SKILL.md",rel) or len(n)>64:
            errors.append(f"Invalid path: {rel}");continue
        path=ROOT/rel
        if not path.is_file(): errors.append(f"Missing: {rel}");continue
        text=path.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "\n---\n" not in text[4:]:
            errors.append(f"Missing frontmatter: {rel}");continue
        front=text.split("\n---\n",1)[0]
        if f"\nname: {n}\n" not in front+"\n" or not re.search(r"^description: .+",front,re.M) or not 0<len(d)<=1024:
            errors.append(f"Invalid metadata: {rel}")
        if item.get("status")=="template" or re.search(r"^TODO$",text,re.M):
            errors.append(f"Unfinished template: {rel}")
    actual={p.relative_to(ROOT).as_posix() for p in (ROOT/"skills").rglob("SKILL.md")}
    for p in sorted(actual-paths): errors.append(f"Unregistered: {p}")
    for e in errors: print(e,file=sys.stderr)
    print(f"{len(records)} registered skills; {len(errors)} structural errors")
    return bool(errors)
if __name__=="__main__":sys.exit(main())
