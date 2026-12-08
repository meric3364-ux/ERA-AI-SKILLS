"""Offline, versioned installer for the OX SaaS prototype source package.
Copies only explicitly listed files. No dependency installation or service startup.
"""
import argparse
import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
EXTRAS=("catalog/OX-SAAS-RUNTIME.json","catalog/SAAS-BUILDERS.json",
        "tools/ox_saas_mcp.py","engines/ox-saas/postgres/001_init.sql",
        "skills/software-development/ox-saas-builder-360/SKILL.md")
def git_blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def sha256(data):
    return hashlib.sha256(data).hexdigest()
def collect(source):
    source=Path(source).resolve(strict=True)
    registry=json.loads((source/EXTRAS[0]).read_text(encoding="utf-8"))
    if registry.get("schema_version")!=1:
        raise ValueError("Unsupported runtime registry")
    files={}
    def read(name):
        if not isinstance(name,str) or not re.fullmatch(r"(?:tools|catalog|engines|skills)/[A-Za-z0-9_./-]+",name):
            raise ValueError("Invalid source path")
        rel=Path(name)
        if ".." in rel.parts or rel.is_absolute():
            raise ValueError("Unsafe source path")
        path=source/rel
        if any(p.is_symlink() for p in [path,*path.parents] if p!=source and source in p.parents):
            raise ValueError("Symbolic link in source path")
        if not path.is_file() or not path.resolve().is_relative_to(source):
            raise ValueError("Missing or unsafe source")
        return path.read_bytes()
    for entry in registry["entries"]:
        name=entry["path"]
        if name in files:
            raise ValueError("Duplicate registry path")
        data=read(name)
        if git_blob(data)!=entry["blob_sha"]:
            raise ValueError("Source blob mismatch: "+name)
        files[name]=data
    for name in EXTRAS:
        files.setdefault(name,read(name))
    return files
def install(source,destination,version):
    if not isinstance(version,str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+",version):
        raise ValueError("Use numeric semantic version")
    destination=Path(destination).resolve(strict=True)
    if not destination.is_dir():
        raise ValueError("Destination must be an existing directory")
    target=destination/("ox-saas-"+version)
    if target.exists() or target.is_symlink():
        raise FileExistsError("Version already installed")
    files=collect(source)
    manifest={"version":version,"files":{p:sha256(v) for p,v in sorted(files.items())},
              "dependencies_installed":False,"services_started":False}
    # Create target exclusively; retain failed partial directories for manual inspection.
    target.mkdir(mode=0o700,exist_ok=False)
    for name,data in files.items():
        path=target/name
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open("xb") as f:
            f.write(data)
    (target/"INSTALL-MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    return {"status":"installed-source-only","directory":str(target),"file_count":len(files)}
def verify(target):
    target=Path(target).resolve(strict=True)
    manifest=json.loads((target/"INSTALL-MANIFEST.json").read_text(encoding="utf-8"))
    for name,expected in manifest["files"].items():
        rel=Path(name)
        path=target/rel
        if rel.is_absolute() or ".." in rel.parts or not path.resolve().is_relative_to(target) or path.is_symlink() or sha256(path.read_bytes())!=expected:
            raise ValueError("Installed file mismatch: "+name)
    return {"status":"verified","version":manifest["version"],"file_count":len(manifest["files"])}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    a=sub.add_parser("install")
    a.add_argument("--destination",type=Path,required=True)
    a.add_argument("--version",required=True)
    b=sub.add_parser("verify")
    b.add_argument("--directory",type=Path,required=True)
    args=p.parse_args()
    try:
        out=install(ROOT,args.destination,args.version) if args.command=="install" else verify(args.directory)
        print(json.dumps(out,indent=2))
    except (ValueError,OSError,KeyError,TypeError) as e:
        p.error(str(e))
if __name__=="__main__":
    main()
