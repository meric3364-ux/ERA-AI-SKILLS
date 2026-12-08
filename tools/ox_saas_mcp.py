"""Read-only local MCP server. Requires the Python MCP SDK; no remote listener."""
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP
import ox_saas_gateway as gateway

ROOT=Path(__file__).resolve().parents[1]
server=FastMCP("OX SaaS Catalog")

def registry():
    return json.loads((ROOT/"catalog/OX-SAAS-RUNTIME.json").read_text(encoding="utf-8"))

@server.tool()
def list_engines() -> dict:
    """Return registered prototype engines; never install or execute them."""
    return registry()

@server.tool()
def get_engine(engine_id: str) -> dict:
    """Return metadata for an exact registered engine identifier."""
    for entry in registry()["entries"]:
        if entry["id"]==engine_id:
            return entry
    raise ValueError("Unknown engine")

@server.tool()
def preview_project(operation: str, name: str, kind: str) -> dict:
    """Preview an allowlisted scaffold request without creating files."""
    catalog=json.loads((ROOT/"catalog/SAAS-BUILDERS.json").read_text(encoding="utf-8"))
    return gateway.preview({"schema_version":1,"operation":operation,"name":name,"kind":kind},catalog)

if __name__=="__main__":
    server.run(transport="stdio")
