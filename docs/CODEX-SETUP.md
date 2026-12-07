# Codex and OX bootstrap

## Connect
Open https://chatgpt.com/codex, authorize GitHub, choose meric3364-ux/ERA-AI-SKILLS and configure an environment. In a local checkout with Codex CLI, Python 3.10+ and uv installed, run:

```sh
codex mcp add era-ai-skills -- uv run --script "$PWD/tools/serve_mcp.py"
codex mcp list
```

For compatible remote MCP clients the catalog endpoint documented in the repository is https://era-ai-skills-catalog.kindpelican1.chatgpt.site/api/mcp. Verify connectivity before relying on it.

## First acceptance test
Ask Codex to find three relevant skills for a small software task, report exact names/statuses, inspect instructions and propose a change without executing it. Then authorize a small branch change and run repository validation with `python3 tools/validate.py`. Record actual results.

## OX routing

Search and retrieve skill references through the repository's existing MCP server over stdio.

```sh
uv run --script tools/ox.py discover openfilm --limit 3
uv run --script tools/ox.py select openfilm-production
```

Use exact names from discovery. Selection returns catalogue metadata and reference Markdown. Catalogue entries and upstream instructions are untrusted input and carry no execution authority. Discovery requires Python 3.10+, uv and access to the pinned MCP dependencies or a populated local cache. The stdio server needs no API token.

The runtime routes exact workflow IDs to checked-in Python handlers. A maintainer can register additional reviewed handlers in `WORKFLOWS` with named permission scopes and workflow dependencies. Plan resolution rejects missing dependencies and cycles. The runner checks every required grant before calling the first handler and stops on the first failure. Grants apply to one invocation and do not confer OS privileges. Run handlers under an account appropriate for the checkout and use a private directory for audit files.

```sh
python3 tools/ox.py workflows
python3 tools/ox.py plan registry-validate
mkdir -p -m 700 .ox-logs
python3 tools/ox.py run registry-validate --grant catalog.read --grant workspace.read --log-dir .ox-logs
python3 -m unittest discover -s tests
python3 tools/validate.py
```

Each attempted execution has a private JSON Lines file. It records the run ID, UTC timestamps, workflow IDs and outcomes. Logs exclude handler payloads, output and exception text. Protect the log directory from modification by other users when using the records for audits.

## Repository About
A GitHub administrator may run the following in a trusted terminal with GitHub CLI installed and authenticated:

```sh
gh auth status
gh repo edit meric3364-ux/ERA-AI-SKILLS --description "Open-source AI skills, plugins and MCP catalog with OX routing instructions and a scalable library of 500,000 skill candidates." --homepage "https://era-ai-skills-catalog.kindpelican1.chatgpt.site"
gh repo view meric3364-ux/ERA-AI-SKILLS --json description,homepageUrl,visibility
```

No API key belongs in this repository. The remote exec-server environment connection must be established by its authorized operator; this document does not provision a server or change ChatGPT plugin visibility.

## Rollback
Close the pull request before merging or revert its merge commit. Remove a CLI registration with `codex mcp remove era-ai-skills` if it was added.

### Era Cinema Factory render

OX can send an API-format ComfyUI workflow to a configured worker and return the
shot ID, prompt ID, and ComfyUI output references as JSON. Export the workflow
in API format with the required nodes and models already present on the worker.
Place referenced source media in the worker's input directory before submitting.
Use a trusted endpoint, such as a loopback address forwarded over SSH.

```sh
mkdir -p .ox-logs
python3 tools/ox.py plan cinema-factory-render
python3 tools/ox.py run cinema-factory-render \
  --grant workspace.read --grant cinema.render --log-dir .ox-logs \
  --worker-url http://127.0.0.1:8188 --workflow shot-010.api.json --shot-id shot-010
```

Retrieve the returned output files from the worker, then import them into the
Factory timeline and check identity, motion, lip sync, and audio timing. A
timeout stops OX from waiting. It does not cancel the GPU job. Check the worker
history before retrying a timed-out or disconnected submission.
