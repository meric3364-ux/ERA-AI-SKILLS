"""Enforce explicit MCP tool permissions for OX dispatch."""
import json

from search_skills import ROOT

ACCESS_PATH = ROOT / "catalog" / "ox-mcp-access.json"


def load_access():
    return json.loads(ACCESS_PATH.read_text(encoding="utf-8"))


def permitted(policy, server, tool, *, change_authorized=False):
    rules = policy.get(server, {})
    if tool in rules.get("change", ()):
        return rules.get("allow_changes") is True and change_authorized is True
    return tool in rules.get("read", ())
