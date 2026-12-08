"""End-to-end synthetic fixture: MCP preview, authenticated job, local approval, generated source.
Only run in a disposable CI workspace. No external deployment.
"""
import asyncio
import hashlib
import json
import secrets
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"tools"))
import ox_saas_jobs as jobs
import ox_saas_gateway as gateway

async def preview():
    params=StdioServerParameters(command=sys.executable,args=[str(ROOT/"tools/ox_saas_mcp.py")])
    async with stdio_client(params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            result=await session.call_tool("preview_project",{"operation":"python-docker","name":"ox-e2e","kind":"crm"})
            if result.isError or "awaiting-local-approval" not in str(result.content):
                raise AssertionError("MCP preview failed")
def main(workspace):
    workspace=Path(workspace).resolve(strict=True)
    catalog=json.loads((ROOT/"catalog/SAAS-BUILDERS.json").read_text())
    asyncio.run(preview())
    token=secrets.token_urlsafe(48)
    db=workspace/"e2e-jobs.sqlite3"
    if db.exists() or db.is_symlink():
        raise FileExistsError(db)
    client=jobs.create_app(db,catalog,token).test_client()
    headers={"Authorization":"Bearer "+token}
    req={"schema_version":1,"operation":"python-docker","name":"ox-e2e","kind":"crm"}
    assert client.post("/v1/jobs",json=req).status_code==401
    r=client.post("/v1/jobs",json=req,headers=headers)
    assert r.status_code==202
    job=r.json
    assert not (workspace/"ox-e2e").exists()
    local=jobs.inspect_local(db,job["id"])
    assert local["proposal"]==gateway.preview(req,catalog)
    assert local["proposal_sha256"]==job["proposal_sha256"]
    # Explicit synthetic fixture approval inside isolated CI only.
    result=jobs.approve_and_run_local(db,job["id"],local["proposal_sha256"],workspace,catalog)
    assert result["state"]=="completed", result
    target=workspace/"ox-e2e"
    files=result["result"]["files"]
    for entry in files:
        assert hashlib.sha256((target/entry["path"]).read_bytes()).hexdigest()==entry["sha256"]
    assert {"app.py","frontend/src/main.tsx","Dockerfile","compose.yaml"} <= {f["path"] for f in files}
    assert client.get("/v1/jobs/"+job["id"],headers=headers).json["state"]=="completed"
    print(json.dumps({"status":"scaffold-integrity-passed","files":len(files),"runtime_tests":"next CI steps","external_actions":[]}))
if __name__=="__main__":
    main(sys.argv[1])
