"""Attach reviewed dependency snapshots to an existing generated demo.
No downloads, installations, shell commands or automatic approval.
Python locks are platform-specific; use only on the platform they were tested on.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()

def attach(project, snapshot, expected_python, expected_npm, platform):
    project=Path(project).resolve(strict=True)
    snapshot=Path(snapshot).resolve(strict=True)
    if not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}",platform):
        raise ValueError("Explicit reviewed platform identifier required")
    plan=json.loads((project/"plan.json").read_text())
    if plan.get("schema_version")!=1 or plan.get("stack")!="python" or plan.get("status")!="plan-only" or plan.get("external_actions")!=[]:
        raise ValueError("Expected generated local Python demo")
    files={}
    for name,expected in (("requirements.lock",expected_python),("npm-package-lock.json",expected_npm)):
        path=snapshot/name
        if path.is_symlink() or not path.is_file() or not re.fullmatch(r"[0-9a-f]{64}",expected):
            raise ValueError("Invalid reviewed snapshot input")
        data=path.read_bytes()
        if digest(data)!=expected:
            raise ValueError("Reviewed snapshot digest mismatch: "+name)
        files[name]=data
    lines=files["requirements.lock"].decode().splitlines()
    if not lines or any(not re.fullmatch(r"[A-Za-z0-9_.-]+==[A-Za-z0-9_.+!-]+(?: --hash=sha256:[0-9a-f]{64})+",line) for line in lines):
        raise ValueError("Expected exact hash-locked Python dependencies")
    if len({line.split("==")[0].lower().replace("_","-") for line in lines})!=len(lines):
        raise ValueError("Duplicate Python dependency")
    frontend=project/"frontend"
    if frontend.is_symlink() or not frontend.is_dir():
        raise ValueError("Expected generated frontend")
    package=json.loads((frontend/"package.json").read_text())
    lock=json.loads(files["npm-package-lock.json"])
    root=lock.get("packages",{}).get("",{})
    if lock.get("lockfileVersion")!=3 or any(root.get(k,{})!=package.get(k,{}) for k in ("dependencies","devDependencies")):
        raise ValueError("npm lock does not match generated package manifest")
    for name,record in lock["packages"].items():
        if not name: continue
        if record.get("link") or not str(record.get("resolved","")).startswith("https://registry.npmjs.org/") or not re.fullmatch(r"sha(?:256|384|512)-[A-Za-z0-9+/=]+",str(record.get("integrity",""))):
            raise ValueError("Unexpected npm package source or missing integrity")
    outputs={project/"requirements.lock":files["requirements.lock"],frontend/"package-lock.json":files["npm-package-lock.json"]}
    manifest={"schema_version":1,"platform":platform,"python_sha256":expected_python,"npm_sha256":expected_npm,"status":"operator-reviewed-input","production_ready":False,"external_actions":[]}
    outputs[project/"DEPENDENCY-REVIEW.json"]=(json.dumps(manifest,indent=2)+"\n").encode()
    if any(p.exists() or p.is_symlink() for p in outputs):
        raise FileExistsError("Existing dependency snapshot")
    created=[]
    try:
        for path,data in outputs.items():
            with path.open("xb") as handle:
                created.append(path)
                handle.write(data)
    except Exception:
        for path in created: path.unlink()
        raise
    return manifest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project",type=Path,required=True)
    p.add_argument("--snapshot",type=Path,required=True)
    p.add_argument("--python-sha256",required=True)
    p.add_argument("--npm-sha256",required=True)
    p.add_argument("--platform",required=True)
    a=p.parse_args()
    try:
        print(json.dumps(attach(a.project,a.snapshot,a.python_sha256,a.npm_sha256,a.platform),indent=2))
    except (ValueError,OSError,TypeError,KeyError) as e:
        p.error(str(e))
if __name__=="__main__":
    main()
