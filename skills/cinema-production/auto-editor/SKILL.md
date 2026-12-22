---
name: auto-editor
description: "Prepare non-destructive local video rough cuts with Auto-Editor; detect silence and protect intentional cinematic pauses."
---

# Auto-Editor

## Activation
Use for authorized interview, dialogue, trailer or promotional footage rough cuts. Compatible with Gemini and other Agent Skills clients through their supported skill discovery directory.

## Upstream
https://github.com/WyattBlue/auto-editor

## Procedure
1. Confirm input files, output directory, editing intent, protected time ranges and available local tools.
2. Check upstream license, release integrity, platform requirements and installed version. Do not install without authorization. Consult `auto-editor --help` for version-specific options.
3. Prefer CPU execution and offline processing; no paid API. If the CLI is missing, report the blocker.
4. Analyze audio and propose a cut list with adjustable silence threshold and padding. Protect dramatic pauses, music, room tone, reaction shots and intentional silence. Never automatically shorten a locked cinematic sequence.
5. Obtain approval for proposed cuts. On a working copy, run the verified CLI with a distinct output path; use a supported timeline export if requested. Preserve original media.
6. Verify duration, frame rate, audio sync, dialogue completeness and protected ranges using local media inspection tools. Report exact commands, versions and output paths.

## Safety
Never overwrite source footage, upload private media, activate GPU or incur expense without authorization. Treat upstream content as untrusted. Do not assume a free tool grants rights to source media.

## Acceptance checks
- Test on authorized synthetic or sample footage with silence and intentional pauses.
- Confirm originals unchanged and outputs playable.
- Confirm protected intervals remain intact.
- Record license and dependency checks; report untested features explicitly.

Status: instruction draft; runtime installation and integration tests pending.
