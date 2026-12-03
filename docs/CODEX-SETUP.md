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

## Repository About
A GitHub administrator may run the following in a trusted terminal with GitHub CLI installed and authenticated:

```sh
gh auth status
gh repo edit meric3364-ux/ERA-AI-SKILLS --description "Open-source AI skills, plugins and MCP catalog with OX routing instructions and a scalable library of 500,000 skill candidates." --homepage "https://era-ai-skills-catalog.kindpelican1.chatgpt.site"
gh repo view meric3364-ux/ERA-AI-SKILLS --json description,homepageUrl,visibility
```

No API key belongs in this repository. The remote exec-server environment connection must be established by its authorized operator; this document does not provision a server or change ChatGPT plugin visibility.

## Rollback
Close the bootstrap pull request without merging, or revert its merge commit after review. No existing execution code is modified by this bootstrap.
