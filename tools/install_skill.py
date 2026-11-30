"""Copy selected local skills to an explicitly chosen agent directory."""
import argparse
import json
import shutil
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("names",nargs="+")
    p.add_argument("--destination",required=True,type=Path)
    p.add_argument("--apply",action="store_true",help="Copy files; default is dry run")
    a=p.parse_args()
    records=json.loads((ROOT/"registry.json").read_text(encoding="utf-8"))
    index={r["name"]:r for r in records}
    dest=a.destination.expanduser().resolve()
    tasks=[]
    for n in dict.fromkeys(a.names):
        if n not in index:
            p.error(f"Unknown skill: {n}")
        r=index[n]
        source=(ROOT/r["path"]).resolve().parent
        target=dest/n
        if not source.is_relative_to(ROOT/"skills") or not (source/"SKILL.md").is_file():
            p.error(f"Invalid source: {n}")
        if target.exists() or target.is_symlink():
            p.error(f"Destination already exists: {target}")
        if any(x.is_symlink() for x in source.rglob("*")):
            p.error(f"Symlinks not supported: {n}")
        tasks.append((source,target))
    for source,target in tasks:
        print(f"{source.name} -> {target}")
    if a.apply:
        dest.mkdir(parents=True,exist_ok=True)
        for source,target in tasks:
            shutil.copytree(source,target)
    else:
        print("Dry run only; use --apply after review.")
if __name__=="__main__":
    main()
