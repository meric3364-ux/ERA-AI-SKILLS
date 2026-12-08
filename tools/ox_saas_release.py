"""Build deterministic source-only OX SaaS ZIPs from a trusted checkout.
No publishing, signing, dependency installation or service startup.
"""
import argparse
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path
import ox_saas_install as installer

ROOT=Path(__file__).resolve().parents[1]
def build(source,destination,version):
    if not isinstance(version,str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+",version):
        raise ValueError("Invalid version")
    source=Path(source).resolve(strict=True)
    destination=Path(destination).resolve(strict=True)
    files=installer.collect(source)
    for name in ("tools/ox_saas_install.py","tools/ox_saas_release.py","docs/OX-SAAS-SECURITY.md","docs/OX-SAAS-V2-INTEGRATION.md","docs/OX-SAAS-V2-ACCEPTANCE.md","docs/OX-SAAS-COMPLETION.md"):
        p=source/name
        if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(source):
            raise ValueError("Unsafe release input")
        files[name]=p.read_bytes()
    manifest={"schema_version":1,"version":version,"production_ready":False,
        "signed":False,"files":{p:hashlib.sha256(v).hexdigest() for p,v in sorted(files.items())}}
    files["RELEASE-MANIFEST.json"]=(json.dumps(manifest,indent=2,sort_keys=True)+"\n").encode()
    buffer=io.BytesIO()
    with zipfile.ZipFile(buffer,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in sorted(files.items()):
            info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0))
            info.create_system=3
            info.external_attr=0o100644 << 16
            info.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    data=buffer.getvalue()
    output=destination/("ox-saas-source-"+version+".zip")
    with output.open("xb") as f: f.write(data)
    return {"status":"source-package-built","path":str(output),"sha256":hashlib.sha256(data).hexdigest(),
            "file_count":len(files),"production_ready":False}
def verify(path,expected_sha256):
    data=Path(path).read_bytes()
    actual=hashlib.sha256(data).hexdigest()
    if actual!=expected_sha256:
        raise ValueError("Archive digest mismatch")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):
            raise ValueError("Duplicate archive paths")
        for name in names:
            if not re.fullmatch(r"[A-Za-z0-9_./-]+",name) or name.startswith("/") or ".." in Path(name).parts:
                raise ValueError("Unsafe archive path")
        m=json.loads(z.read("RELEASE-MANIFEST.json"))
        if m.get("schema_version")!=1 or set(names)!=set(m["files"])|{"RELEASE-MANIFEST.json"}:
            raise ValueError("Manifest inventory mismatch")
        for name,digest in m["files"].items():
            if hashlib.sha256(z.read(name)).hexdigest()!=digest:
                raise ValueError("File digest mismatch: "+name)
    return {"status":"verified","sha256":actual,"version":m["version"],"signed":False}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    b=sub.add_parser("build")
    b.add_argument("--destination",type=Path,required=True)
    b.add_argument("--version",required=True)
    v=sub.add_parser("verify")
    v.add_argument("--archive",type=Path,required=True)
    v.add_argument("--sha256",required=True)
    a=p.parse_args()
    try:
        print(json.dumps(build(ROOT,a.destination,a.version) if a.command=="build" else verify(a.archive,a.sha256),indent=2))
    except (ValueError,OSError,KeyError,TypeError,zipfile.BadZipFile) as e: p.error(str(e))
if __name__=="__main__": main()
