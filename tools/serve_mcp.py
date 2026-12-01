# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp==1.29.0"]
# ///
"""Expose the ERA-AI-SKILLS registry and its Markdown files over MCP stdio."""

import json
from collections import Counter
from pathlib import Path
from typing import Annotated

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import Field
from typing_extensions import TypedDict

from search_skills import ROOT, load_ecc_records, match_skills

REPO_URL = "https://github.com/meric3364-ux/ERA-AI-SKILLS/blob/main"
CATALOG_URL = f"{REPO_URL}/CATALOG.md"
SKILLS_ROOT = ROOT / "skills"
RECORDS = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
RECORDS.extend(load_ecc_records())
RECORDS_BY_NAME = {record["name"]: record for record in RECORDS}

server = FastMCP(
    "ERA AI Skills Catalog",
    instructions=(
        "Search the registered ERA-AI-SKILLS workflows and read ERA instructions or find upstream ECC references. "
        "The tools return reference text and do not execute or install skills."
    ),
)
READ_ONLY = ToolAnnotations(
    readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False
)


class SkillMetadata(TypedDict):
    name: str
    category: str
    description: str
    status: str
    url: str


class SkillDocument(SkillMetadata):
    markdown: str


class SkillSearch(TypedDict):
    total: int
    next_offset: int | None
    skills: list[SkillMetadata]


class Category(TypedDict):
    category: str
    count: int
    url: str


class CatalogOverview(TypedDict):
    catalog_url: str
    total_skills: int
    categories: list[Category]


def skill_metadata(record: dict[str, str]) -> SkillMetadata:
    return {
        "name": record["name"],
        "category": record["category"],
        "description": record["description"],
        "status": record["status"],
        "url": record["url"] if "url" in record else f"{REPO_URL}/{record['path']}",
    }


@server.tool(annotations=READ_ONLY)
def list_categories() -> CatalogOverview:
    """List catalog categories, skill counts, and links to the GitHub catalog."""
    counts = Counter(record["category"] for record in RECORDS)
    return {
        "catalog_url": CATALOG_URL,
        "total_skills": len(RECORDS),
        "categories": [
            {"category": category, "count": count, "url": f"{REPO_URL}/catalog/ECC.md" if category == "ecc" else f"{CATALOG_URL}#{category}"}
            for category, count in sorted(counts.items())
        ],
    }


@server.tool(annotations=READ_ONLY)
def search_skills(
    query: Annotated[str, Field(description="Search terms, such as 'payment reconciliation'.")] = "",
    category: Annotated[str | None, Field(description="Exact category from list_categories.")] = None,
    limit: Annotated[int, Field(ge=1, le=50)] = 20,
    offset: Annotated[int, Field(ge=0)] = 0,
) -> SkillSearch:
    """Search registered skills by keyword and optional category. Paginate with next_offset."""
    matches = sorted(
        match_skills(RECORDS, query, category),
        key=lambda record: record["name"],
    )
    end = offset + limit
    return {
        "total": len(matches),
        "next_offset": end if end < len(matches) else None,
        "skills": [skill_metadata(record) for record in matches[offset:end]],
    }


@server.tool(annotations=READ_ONLY)
def get_skill(name: str) -> SkillDocument:
    """Read ERA instructions or look up an ECC source link by exact skill name."""
    record = RECORDS_BY_NAME.get(name)
    if record is None:
        raise ValueError("Unknown skill name. Use search_skills to find the registered name.")

    if record["status"] == "external-reference":
        metadata = skill_metadata(record)
        return {**metadata, "markdown": f"[View the upstream ECC skill]({metadata['url']})."}

    expected = Path("skills") / record["category"] / name / "SKILL.md"
    path = (ROOT / expected).resolve()
    if record["path"] != expected.as_posix() or not path.is_relative_to(SKILLS_ROOT):
        raise ValueError("The registered skill path is invalid.")
    try:
        markdown = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise ValueError("The registered skill document could not be read.") from exc
    return {**skill_metadata(record), "markdown": markdown}


if __name__ == "__main__":
    server.run(transport="stdio")
