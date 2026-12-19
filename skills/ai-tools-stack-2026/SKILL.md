---
name: ai-tools-stack-2026
description: Candidate catalog for agent harnesses, documentation MCP, local inference, design, video and GEO.
---
# AI Tools Stack 2026
Status: REGISTERED CANDIDATES — not installed or certified.
| Tool | Candidate source | Admission |
|---|---|---|
| Jason Harness | https://get.jasonharness.ai/install | Inspect installer; verify publisher and license |
| Stickman Video Director | @kobaHUB | Resolve exact repository |
| Context7 | https://github.com/upstash/context7 | Verify package and pin version |
| Design DNA | https://github.com/zanwei/design-dna | Verify repository and license |
| Agentic Awesome Skills | Name supplied by user | Resolve canonical repository; audit individual skills |
| OMP² | Name supplied by user | Resolve exact project; evaluate only |
| Strata | https://github.com/Niko1221/strata | Verify hardware support and license |
| Qwen4-35B-A3B-GGUF | https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF | Verify existence, license, modality, quantization and RAM/disk |
| Notra | Name supplied by user | Verify source and free/local availability |
| Open Interpreter | https://github.com/OpenInterpreter/open-interpreter | Verify implementation and installation instructions; do not assume Rust |
## Controlled installation
OX verifies canonical upstream, license, pinned release, dependencies, integrity, disk and RAM budget. UZZA stages approved downloads in private storage, deduplicates by SHA-256, installs in isolated environment, runs smoke tests and records exact versions and results. XENUS approves activation only after checks. No paid APIs, new expenditure, GPU jobs, SSH changes or automatic external publication. Never pipe unreviewed remote scripts into a shell. No secrets or private assets in public GitHub.
Context7 candidate command after package review and approval: `codex mcp add context7 -- npx -y @upstash/context7-mcp@<verified-version>`. Do not alter existing runtime configuration without checking compatibility. Prefer existing local tools and free licenses; noncommercial use does not override license terms.
Record each tool separately: source, license, version, SHA-256, download path, installation target, test result, blocker and rollback. Do not report downloaded or installed without evidence.
