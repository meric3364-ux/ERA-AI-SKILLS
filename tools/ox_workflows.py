"""Run reviewed repository handlers with dependency checks and audit records."""

import json
import os
import sys
from collections import deque
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from graphlib import CycleError, TopologicalSorter
from tempfile import NamedTemporaryFile
from uuid import uuid4

from search_skills import load_records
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
