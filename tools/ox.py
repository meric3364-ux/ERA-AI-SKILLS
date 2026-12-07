# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp==1.29.0"]
# ///
"""Discover ERA skills and run explicitly authorized repository workflows."""

import argparse
import asyncio
import json
import os
from collections import deque
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile
from uuid import uuid4

from ox_access import load_access, permitted
from search_skills import ROOT, load_records
from validate import main as validate_registry


@dataclass(frozen=True)
class Workflow:
    description: str
    action: Callable[[], None]
    permissions: frozenset[str]
    dependencies: tuple[str, ...] = ()


def registry_summary():
    print(f"{len(load_records())} searchable catalog entries")


def check_registry():
    if validate_registry():
        raise RuntimeError("Repository validation failed")


WORKFLOWS = {
    "registry-summary": Workflow(
        "Count searchable catalog entries.", registry_summary, frozenset({"catalog.read"})
    ),
    "registry-validate": Workflow(
        "Validate registered skill documents.",
        check_registry,
        frozenset({"workspace.read"}),
        ("registry-summary",),
    ),
}


class RouteError(ValueError):
    """An invalid or unauthorized route."""


def plan(target: str, workflows: Mapping[str, Workflow]) -> tuple[str, ...]:
    """Resolve the reachable dependency graph before any workflow runs."""
    graph = {}
    pending = deque([target])
    while pending:
        name = pending.popleft()
        if name in graph:
            continue
        if name not in workflows:
            raise RouteError(f"Unknown workflow: {name}")
        dependencies = workflows[name].dependencies
        graph[name] = dependencies
        pending.extend(dependencies)
    try:
        return tuple(TopologicalSorter(graph).static_order())
    except CycleError as exc:
        raise RouteError("Workflow dependencies contain a cycle") from exc


def run(target, grants, log_dir, workflows=WORKFLOWS):
    """Preflight the entire route, then execute it with a per-run audit log."""
    run_id = uuid4().hex
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", prefix=f"ox-{run_id}-", suffix=".jsonl",
        dir=log_dir, delete=False,
    ) as audit:
        print(f"OX audit log: {audit.name}", file=sys.stderr)

        def record(event, **fields):
            json.dump(
                {
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "run_id": run_id,
                    "event": event,
                    **fields,
                },
                audit,
            )
            audit.write("\n")
            audit.flush()
            os.fsync(audit.fileno())

        try:
            order = plan(target, workflows)
        except RouteError:
            record("run_denied", reason="invalid_plan")
            raise
        record("run_started", target=target, order=order)
        required = frozenset().union(*(workflows[name].permissions for name in order))
        missing = required - grants
        if missing:
            record("run_denied", reason="missing_grants", missing=sorted(missing))
            raise RouteError(f"Missing grants: {', '.join(sorted(missing))}")

        for name in order:
            record("workflow_started", workflow=name)
            try:
                workflows[name].action()
            except BaseException:
                record("workflow_failed", workflow=name)
                record("run_failed")
                raise
            record("workflow_succeeded", workflow=name)
        record("run_succeeded")


def doctor():
    check_registry()
    access = load_access()
    rules = access["era-ai-skills"]
    expected = {"list_categories", "search_skills", "get_skill"}
    if set(rules["read"]) != expected or rules["change"] or rules["allow_changes"] is not False:
        raise RouteError("FAIL: catalog access must be restricted to its three read tools")
    if permitted(access, "unregistered", "get_skill"):
        raise RouteError("FAIL: unknown servers must be denied")
    print("PASS: catalog access policy")
    workflow = ROOT / "workflows/n8n/whatsapp-assistant-dry-run.json"
    blueprint = json.loads(workflow.read_text(encoding="utf-8"))
    if blueprint.get("active") is not False:
        raise RouteError("FAIL: WhatsApp rehearsal must be inactive")
    if {node["type"] for node in blueprint["nodes"]} != {
        "n8n-nodes-base.manualTrigger", "n8n-nodes-base.code"
    }:
        raise RouteError("FAIL: WhatsApp rehearsal nodes must run locally")
    print("PASS: WhatsApp rehearsal structure")


async def read_catalog(tool, arguments):
    """Call the repository's existing MCP server over local stdio."""
    if not permitted(load_access(), "era-ai-skills", tool):
        raise RouteError(f"Catalog tool not permitted: {tool}")
    from anyio import fail_after
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    server = StdioServerParameters(
        command=sys.executable,
        args=[str(ROOT / "tools" / "serve_mcp.py")],
    )
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            try:
                with fail_after(10):
                    await session.initialize()
                    result = await session.call_tool(tool, arguments)
            except TimeoutError:
                result = None
    if result is None:
        raise RouteError("Catalogue request timed out")
    if result.isError or result.structuredContent is None:
        raise RouteError(f"Catalogue request failed: {tool}")
    return result.structuredContent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    discover = commands.add_parser("discover", help="Search the read-only MCP catalogue")
    discover.add_argument("query")
    discover.add_argument("--category")
    discover.add_argument("--limit", type=int, choices=range(1, 51), default=5, metavar="1-50")
    discover.add_argument("--offset", type=int, default=0)
    select = commands.add_parser("select", help="Retrieve a skill by its exact catalogue name")
    select.add_argument("name")

    commands.add_parser("doctor", help="Check local catalog, access policy and workflow assets")
    commands.add_parser("workflows", help="List executable workflows")
    planning = commands.add_parser("plan", help="Resolve a workflow and its dependencies")
    planning.add_argument("target", choices=WORKFLOWS)
    execute = commands.add_parser("run", help="Run an explicitly permitted workflow")
    execute.add_argument("target", choices=WORKFLOWS)
    permissions = sorted(set().union(*(workflow.permissions for workflow in WORKFLOWS.values())))
    execute.add_argument("--grant", action="append", choices=permissions, default=[])
    execute.add_argument("--log-dir", type=Path, required=True)

    args = parser.parse_args()
    try:
        if args.command == "discover":
            if args.offset < 0:
                discover.error("--offset must be nonnegative")
            result = asyncio.run(read_catalog("search_skills", {
                "query": args.query, "category": args.category,
                "limit": args.limit, "offset": args.offset,
            }))
        elif args.command == "select":
            result = asyncio.run(read_catalog("get_skill", {"name": args.name}))
        elif args.command == "doctor":
            doctor()
            return 0
        elif args.command == "workflows":
            result = {name: workflow.description for name, workflow in WORKFLOWS.items()}
        elif args.command == "plan":
            result = [
                {"workflow": name, "permissions": sorted(WORKFLOWS[name].permissions)}
                for name in plan(args.target, WORKFLOWS)
            ]
        else:
            run(args.target, set(args.grant), args.log_dir)
            return 0
    except (RouteError, OSError, RuntimeError, ImportError) as exc:
        print(f"OX: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
