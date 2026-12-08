"""Local allowlisted scaffold gateway. No shell, network, install, or deployment."""
import argparse
import hashlib
import json
import re
from pathlib import Path
import ox_saas_adapter as planner
import ox_saas_scaffold as python_engine
import ox_saas_react as react_engine
import ox_saas_docker as docker_engine
import ox_saas_dotnet as dotnet_engine

ROOT=Path(__file__).resolve().parents[1]
OPERATIONS={"python-scaffold","python-react","python-docker","dotnet-scaffold"}
def validate(request):
    if not isinstance(request,dict) or set(request)!={"schema_version","operation","name","kind"}:
        raise ValueError("Unexpected request fields")
    if type(request["schema_version"]) is not int or request["schema_version"]!=1:
        raise ValueError("Unsupported schema")
    if not isinstance(request["operation"],str) or request["operation"] not in OPERATIONS:
        raise ValueError("Operation not allowed")
    if not isinstance(request["name"],str) or not re.fullmatch(r"[a-z][a-z0-9-]{0,47}",request["name"]):
        raise ValueError("Invalid project name")
    if not isinstance(request["kind"],str) or request["kind"] not in planner.ROUTES:
        raise ValueError("Unsupported project kind")
def digest(request):
    return hashlib.sha256(json.dumps(request,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def preview(request,catalog):
    validate(request)
    stack="dotnet" if request["operation"]=="dotnet-scaffold" else "python"
    return {"status":"awaiting-local-approval","request_sha256":digest(request),"plan":planner.plan(request["kind"],stack,catalog),"external_actions":[]}
def execute(request,workspace,catalog,approved_digest):
    proposal=preview(request,catalog)
    if approved_digest!=proposal["request_sha256"]:
        raise ValueError("Local operator approval digest does not match request")
    workspace=Path(workspace).resolve(strict=True)
    if not workspace.is_dir():
        raise ValueError("Workspace must be an existing directory")
    target=workspace/request["name"]
    if target.exists() or target.is_symlink():
        raise FileExistsError("Project already exists")
    op=request["operation"]
    plan=proposal["plan"]
    if op=="dotnet-scaffold":
        dotnet_engine.generate(request["name"],plan,workspace)
    else:
        python_engine.scaffold(request["name"],plan,workspace)
        if op in ("python-react","python-docker"):
            react_engine.generate(target)
        if op=="python-docker":
            docker_engine.generate(target)
    files=[]
    for path in sorted(target.rglob("*")):
        if path.is_file():
            files.append({"path":str(path.relative_to(target)),"sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
    return {"status":"scaffold-generated","request_sha256":proposal["request_sha256"],"project":request["name"],"files":files,"external_actions":[],"runtime_tests":"not-run"}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--workspace",type=Path)
    p.add_argument("--approve-digest")
    a=p.parse_args()
    try:
        req=json.loads(a.request.read_text(encoding="utf-8"))
        cat=json.loads((ROOT/"catalog/SAAS-BUILDERS.json").read_text(encoding="utf-8"))
        if a.approve_digest is None:
            out=preview(req,cat)
        else:
            if a.workspace is None: raise ValueError("Local workspace required")
            out=execute(req,a.workspace,cat,a.approve_digest)
        print(json.dumps(out,indent=2))
    except (ValueError,OSError,TypeError,KeyError) as e: p.error(str(e))
if __name__=="__main__": main()
