# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp==1.29.0"]
# ///
"""Discover ERA skills and run explicitly authorized repository workflows."""

import argparse
import asyncio
import json
import os
import shutil
from collections import deque
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile
from uuid import uuid4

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


CINEMA_SKILLS = (
    "era-cinema-screenplay-revision",
    "era-cinema-cinematography-previz",
    "era-cinema-local-actor-test",
    "era-cinema-script-to-animatic",
)


def install_cinema_skills(destination: Path) -> None:
    """Copy only first-party instruction files; never run or activate them."""
    sources = {}
    for name in CINEMA_SKILLS:
        source = ROOT / "skills" / "cinema-production" / name / "SKILL.md"
        if not source.is_file() or source.resolve() != source:
            raise RuntimeError(f"Missing or symlinked first-party skill: {name}")
        sources[name] = source.read_bytes()
    # Reserve a fresh destination. Never overwrite an existing install.
    destination.mkdir(mode=0o700, exist_ok=False)
    try:
        for name, expected in sources.items():
            folder = destination / name
            folder.mkdir()
            target = folder / "SKILL.md"
            with target.open("xb") as stream:
                stream.write(expected)
            if target.read_bytes() != expected:
                raise RuntimeError(f"Installed file verification failed: {name}")
    except BaseException:
        shutil.rmtree(destination)
        raise
    print(f"Installed and verified {len(sources)} first-party Cinema skills")


def configured_workflows(destination=None):
    def install():
        if destination is None:
            raise RouteError("cinema-skills-install requires --destination")
        install_cinema_skills(destination)

    return {
        **WORKFLOWS,
        "cinema-skills-install": Workflow(
            "Install four checked-in Cinema skill files to a fresh local directory.",
            install,
            frozenset({"workspace.write"}),
            ("registry-validate",),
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


async def read_catalog(tool, arguments):
    """Call the repository's existing MCP server over local stdio."""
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

    commands.add_parser("workflows", help="List executable workflows")
    planning = commands.add_parser("plan", help="Resolve a workflow and its dependencies")
    planning.add_argument("target", choices=configured_workflows())
    execute = commands.add_parser("run", help="Run an explicitly permitted workflow")
    execute.add_argument("target", choices=configured_workflows())
    permissions = sorted(set().union(*(workflow.permissions for workflow in configured_workflows().values())))
    execute.add_argument("--grant", action="append", choices=permissions, default=[])
    execute.add_argument("--log-dir", type=Path, required=True)

    execute.add_argument(
        "--destination", type=Path, help="Fresh directory for the Cinema skill install."
    )

    args = parser.parse_args()
    routes = configured_workflows(getattr(args, "destination", None))
    if args.command == "run":
        if args.target == "cinema-skills-install" and args.destination is None:
            execute.error("cinema-skills-install requires --destination")
        if args.target != "cinema-skills-install" and args.destination is not None:
            execute.error("--destination is only supported by cinema-skills-install")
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
        elif args.command == "workflows":
            result = {name: workflow.description for name, workflow in routes.items()}
        elif args.command == "plan":
            result = [
                {"workflow": name, "permissions": sorted(routes[name].permissions)}
                for name in plan(args.target, routes)
            ]
        else:
            run(args.target, set(args.grant), args.log_dir, routes)
            return 0
    except (RouteError, OSError, RuntimeError, ImportError) as exc:
        print(f"OX: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
