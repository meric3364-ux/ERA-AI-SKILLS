"""Discover public software metadata. Never downloads or executes project code.
Python 3.9+, standard library. Network access required.
"""
import argparse, json, os, time, urllib.parse, urllib.request
from pathlib import Path

def fetch(url, token=None):
    headers={"User-Agent":"ERA-NEXUS-catalog/1.0","Accept":"application/json"}
    if token: headers["Authorization"]="Bearer "+token
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=30) as r:
        return json.load(r)

def github(query,pages):
    for page in range(1,pages+1):
        url="https://api.github.com/search/repositories?"+urllib.parse.urlencode({"q":query,"per_page":100,"page":page})
        data=fetch(url,os.getenv("GITHUB_TOKEN"))
        items=data.get("items",[])
        for x in items:
            yield {"source":"github","name":x["full_name"],"url":x["html_url"],"description":x.get("description"),"license":(x.get("license") or {}).get("spdx_id"),"archived":x.get("archived"),"revision":None,"status":"discovered-not-reviewed"}
        if len(items)<100: break
        time.sleep(2)

def pypi(name):
    data=fetch("https://pypi.org/pypi/"+urllib.parse.quote(name,safe="")+"/json")["info"]
    return {"source":"pypi","name":data["name"],"version":data["version"],"url":data.get("package_url"),"license":data.get("license_expression") or data.get("license"),"status":"discovered-not-reviewed"}

def mcp(pages):
    cursor=None
    for _ in range(pages):
        params={"limit":100}
        if cursor: params["cursor"]=cursor
        data=fetch("https://registry.modelcontextprotocol.io/v0.1/servers?"+urllib.parse.urlencode(params))
        for row in data.get("servers",[]):
            server=row.get("server",{})
            if server.get("name"):
                yield {"source":"mcp-registry","name":server["name"],"version":server.get("version"),"metadata":server,"status":"discovered-not-reviewed"}
        cursor=data.get("metadata",{}).get("nextCursor")
        if not cursor: break
        time.sleep(1)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--github",action="append",default=[])
    p.add_argument("--pypi",action="append",default=[])
    p.add_argument("--mcp",action="store_true")
    p.add_argument("--pages",type=int,default=1,choices=range(1,11))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    if not (a.github or a.pypi or a.mcp): p.error("Select at least one source")
    found={}; failures=[]
    def collect(label,items):
        try:
            for x in items: found[(x["source"],x["name"].lower())]=x
        except Exception as exc:
            failures.append({"source":label,"error_type":type(exc).__name__})
    for query in a.github: collect(query,github(query,a.pages))
    for name in a.pypi: collect(name,(pypi(n) for n in [name]))
    if a.mcp: collect("mcp",mcp(a.pages))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open("x",encoding="utf-8") as f:
        json.dump({"entries":list(found.values()),"failures":failures},f,indent=2,ensure_ascii=False)
    print(f"{len(found)} candidates; {len(failures)} source errors")
    return int(bool(failures))
if __name__=="__main__": raise SystemExit(main())
