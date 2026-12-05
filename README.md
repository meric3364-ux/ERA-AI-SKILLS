# ERA-AI-SKILLS

<img src="assets/era-ai-skills-icon.svg" alt="ERA AI Skills logo" width="120" height="120">

546 public instruction-based skills. See [catalog](CATALOG.md) and [registry](registry.json).

The [Promptifex workflow collection](PROMPTIFEX.md) covers 42 roles across Build, Design & Animate, Grow, Make and Run.

The [ECC skill collection](catalog/ECC.md) adds 331 upstream references from Everything Claude Code.

The [plugin and skill collection](catalog/UPSTREAM.md) covers OpenFilm, Blotato ContentSkills, VoiceStudio, HyperFrames, Matt Pocock Skills, Laya, Paper Shaders, Diagram Design and a defensive software analysis workflow.

Install selected Claude Code plugins through the [ERA Claude Code marketplace](catalog/UPSTREAM.md#claude-code-marketplace).

## Discover and run with OX

OX searches the ERA registry and upstream indexes, then routes supported text workflows to Codex. Run it from the checkout or install a reviewed revision with the [cross-platform installation guide](docs/INSTALL.md).

```sh
python3 tools/ox.py discover --local license
python3 tools/ox.py route "Write a frontend test plan"
python3 tools/ox.py doctor
python3 tools/ox.py run "Write a frontend test plan for a fictional profile screen."
```

See the [component and dependency audit](docs/AUDIT.md) for implementation status, reviewed execution routes, generated catalogs and upstream prerequisites.

## Discover and install individual skills

Python 3.9 or newer. No third-party dependencies.

```sh
python3 tools/search_skills.py payment
python3 tools/search_skills.py --category cinema-production
python3 tools/search_skills.py --category ecc
python3 tools/search_skills.py --category upstream blotato
python3 tools/install_skill.py character-continuity --destination ~/.claude/skills
# Review dry run; add --apply to copy.
```

Choose the discovery directory supported by your agent. See https://agentskills.io.

## Connect an MCP client

The [hosted catalog](https://era-ai-skills-catalog.kindpelican1.chatgpt.site) exposes a public, read-only [Streamable HTTP MCP endpoint](https://era-ai-skills-catalog.kindpelican1.chatgpt.site/api/mcp). Use `https://era-ai-skills-catalog.kindpelican1.chatgpt.site/api/mcp` in compatible clients that support remote MCP. The hosted catalog displays its source revision in the category response.

The read-only ERA AI Skills Catalog server searches the registry in your local checkout and returns links to GitHub. It needs Python 3.10+ and [uv](https://docs.astral.sh/uv/getting-started/installation/). Catalog reads use local files and require no API key.

Clone this repository if you need a local checkout. From its root, register the stdio server with the Codex CLI.

```sh
codex mcp add era-ai-skills -- uv run --script "$PWD/tools/serve_mcp.py"
codex mcp list
```

For other stdio MCP clients, set the command to `uv` and the arguments to `["run", "--script", "/absolute/path/to/ERA-AI-SKILLS/tools/serve_mcp.py"]`. If MCP Python SDK 1.29.0 is already installed in a Python environment, you can use that interpreter as the command and pass the absolute script path as its only argument.

| Tool | Result |
| --- | --- |
| `list_categories` | Category counts and catalog links |
| `search_skills` | Paginated matches by keyword and optional category |
| `get_skill` | ERA instructions or an upstream source link for an exact skill name |

Update the checkout and restart the client to refresh the registry. The server reads the main registry, its Markdown files, and the upstream reference indexes. Request references with the exact name returned by search, such as `ecc/api-design` or `hyperframes/hyperframes-cli`. The generated Phase 9 archive collection remains available from its release page.

## Skill Factory

```sh
python3 tools/new_skill.py category example-skill "Describe the task"
# Complete TODOs in SKILL.md and change registry status to instruction-draft.
python3 tools/rebuild_catalog.py
python3 tools/validate.py
```

GitHub Actions runs limited structural validation. Instruction drafts are not behavior-tested or certified integrations. Marketplace entries fetch third-party plugins from their upstream sources. Live financial operations are outside the scope of the catalog. Never commit credentials or confidential data.

## Scalable catalog — phases 4–9

See [catalog generation](catalog/README.md) for deterministic candidate catalogs up to 500,000 entries. Candidates are not implemented skills.

## Bulk skill drafts

See [bulk generation](catalog/BULK-GENERATION.md) to render all catalog candidates into standalone SKILL.md files with sharded archives, a manifest and integrity checks.

## Download all 500,000 skill files

The [Phase 9 release](https://github.com/meric3364-ux/ERA-AI-SKILLS/releases/tag/skills-phase-9)
packages the 500 starter skills and 499,500 generated instruction drafts in 100 ZIP archives.
Download the manifest to find the archive for a particular skill.

The [original Skill Factory starter](archive/starter-skills/skill-factory/SKILL.md) is available in the starter archive.
