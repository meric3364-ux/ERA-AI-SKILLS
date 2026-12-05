# Install ERA AI Skills

Use Python 3.10 or newer and Git on Linux, macOS or Windows. The ERA runtime has zero Python package dependencies. OX discovery works offline. Codex execution also requires a compatible native Codex CLI on PATH, a writable Codex runtime directory, access to a supported account and network connectivity. Windows execution expects `codex.exe`.

Review the [component audit](AUDIT.md) and the [Codex releases](https://github.com/openai/codex/releases) before installing a publisher binary. Use the CLI's built-in login flow for each account. Treat local authentication files as private.

Clone and check out the reviewed commit indicated in your release or deployment record. Substitute its full SHA for `<reviewed-sha>`.

```sh
git clone https://github.com/meric3364-ux/ERA-AI-SKILLS.git
cd ERA-AI-SKILLS
git checkout --detach <reviewed-sha>
```

On Linux and macOS run `sh scripts/install.sh <reviewed-sha>`. On Windows PowerShell run `.\scripts\install.ps1 -Revision <reviewed-sha>`. The scripts install into the current user's `~/.era-ai-skills`. When using the Python launcher directly, supply `--prefix <directory>` before the subcommand to choose a user-owned installation directory.

```text
python tools/era_release.py status
python tools/era_release.py ox doctor --catalog-only
python tools/era_release.py ox discover --local --category quality-assurance license
python tools/era_release.py ox route "Write a frontend test plan"
python tools/era_release.py ox doctor
python tools/era_release.py ox run "Write a frontend test plan for a fictional profile screen."
```

Use `python3` if your platform uses that executable name. `route` previews the match. Given task text, `run` selects a unique reviewed workflow and passes it to Codex. It handles text-only workflows and uses an isolated working directory, read-only sandbox settings, and disabled Codex shell and app features. A model call sends the supplied task text and workflow instructions to the account's Codex service. Supply public or synthetic text. Use `run -` for stdin input. Discovery includes local drafts and upstream references. The [OX manifest](../catalog/ox-runtime.json) lists the workflows available to Codex. For MCP discovery and exact workflow IDs that run local repository checks, see the [Codex and OX bootstrap guide](CODEX-SETUP.md).

`doctor` checks local sign-in state. The service can reject a stale session during execution. If OX reports an expired session, sign in again with `codex login`.

## Upgrade and roll back

Fetch the source and review the target revision, then use the install script with its SHA. Installation stages the Git snapshot, validates it and atomically switches the active pointer. Git is needed to install new revisions. To restore a previously installed revision, run `python tools/era_release.py rollback <previous-sha>`. The launcher can itself be run from any installed snapshot's `tools` directory. Keep your previous SHA with your deployment records. Installed files live in per-commit directories and should be treated as immutable. Use a private installation directory writable only by your account.

## Use another AI account or client

- **Codex CLI** can run OX with the installed runtime or use the repository's [read-only MCP configuration](../README.md#connect-an-mcp-client). Each user signs in to their own CLI account.
- **Clients supporting remote MCP** can connect to `https://era-ai-skills-catalog.kindpelican1.chatgpt.site/api/mcp` where their account and workspace allow it. Search capabilities with `search_skills`, fetch the selected entry with `get_skill` and use the entry as workflow reference material. Remote MCP serves discovery.
- **Clients supporting local Agent Skills** can use `python tools/install_skill.py <skill-name> --destination <client-skill-directory>`. Review the dry run before adding `--apply`. Codex supports `~/.agents/skills` for user skills. Claude Code supports `~/.claude/skills`. Restart the client as needed.
- **Claude Code plugins and external engines** need separate publisher installation after dependency, license, hook and permissions review. See the [plugin index](../catalog/UPSTREAM.md).
- **Chat-only accounts** can open the catalog and use a reviewed instruction file as context. Machine execution needs the installed runtime and compatible Codex CLI.

Do not copy API keys, session files, or private client configuration between accounts. Provision credentials through each client's supported login or secret store.
