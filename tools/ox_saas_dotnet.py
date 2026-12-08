"""Generate an independent local ASP.NET Core demo. No upstream code or external actions."""
import argparse
import json
import re
from pathlib import Path

FILES={
"OxDemo.csproj": """<Project Sdk="Microsoft.NET.Sdk.Web"><PropertyGroup><TargetFramework>net10.0</TargetFramework><Nullable>enable</Nullable><ImplicitUsings>enable</ImplicitUsings></PropertyGroup></Project>""",
"Program.cs": """using System.Collections.Concurrent;
var builder = WebApplication.CreateBuilder(args);
builder.WebHost.UseUrls("http://127.0.0.1:5080");
var app = builder.Build();
var records = new ConcurrentDictionary<int, Record>();
int sequence = 0;
app.MapGet("/health", () => Results.Ok(new { status = "ok", mode = "synthetic-local-demo" }));
app.MapGet("/api/records", () => Results.Ok(records.Values.OrderBy(x => x.Id)));
app.MapPost("/api/records", (NewRecord input) => {
    if (string.IsNullOrWhiteSpace(input.Name) || input.Name.Trim().Length > 120)
        return Results.BadRequest(new { error = "invalid name" });
    int id = Interlocked.Increment(ref sequence);
    var record = new Record(id, input.Name.Trim());
    records[id] = record;
    return Results.Created($"/api/records/{id}", record);
});
app.MapGet("/api/records/{id:int}", (int id) => records.TryGetValue(id, out var record) ? Results.Ok(record) : Results.NotFound());
app.Run();
record NewRecord(string? Name);
record Record(int Id, string Name);
""",
".gitignore":"bin/\nobj/\n",
"README.md":"# OX .NET demo\nRequires .NET 10 SDK. Run dotnet build then dotnet run. Local synthetic data only; records are in memory and lost on restart. No authentication, database, tenant isolation or production readiness. Independent implementation; SaaStack remains a reference subject to license review.\n"
}
def generate(name,plan,parent):
    if not isinstance(name,str) or not re.fullmatch(r"[a-z][a-z0-9-]{0,47}",name):
        raise ValueError("Invalid project name")
    if not isinstance(plan,dict) or plan.get("schema_version")!=1 or plan.get("stack")!="dotnet" or plan.get("status")!="plan-only" or plan.get("external_actions")!=[]:
        raise ValueError("Expected .NET plan-only input")
    target=Path(parent).resolve(strict=True)/name
    target.mkdir(exist_ok=False)
    for path,content in FILES.items():
        (target/path).write_text(content,encoding="utf-8")
    (target/"plan.json").write_text(json.dumps(plan,indent=2),encoding="utf-8")
    return {"status":"scaffold-created","path":str(target),"files":sorted([*FILES,"plan.json"]),"external_actions":[]}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--name",required=True)
    p.add_argument("--plan",type=Path,required=True)
    p.add_argument("--parent",type=Path,required=True)
    a=p.parse_args()
    try: print(json.dumps(generate(a.name,json.loads(a.plan.read_text()),a.parent),indent=2))
    except (ValueError,OSError,TypeError) as e: p.error(str(e))
if __name__=="__main__": main()
