# ERA-AI-SKILLS

541 public instruction-based skills. See [catalog](CATALOG.md) and [registry](registry.json).

The [Promptifex workflow collection](PROMPTIFEX.md) covers 42 roles across Build, Design & Animate, Grow, Make and Run.

## Discover and install

Python 3.9 or newer. No third-party dependencies.

```sh
python3 tools/search_skills.py payment
python3 tools/search_skills.py --category cinema-production
python3 tools/install_skill.py character-continuity --destination ~/.claude/skills
# Review dry run; add --apply to copy.
```

Choose the discovery directory supported by your agent. See https://agentskills.io.

## Skill Factory

```sh
python3 tools/new_skill.py category example-skill "Describe the task"
# Complete TODOs in SKILL.md and change registry status to instruction-draft.
python3 tools/rebuild_catalog.py
python3 tools/validate.py
```

GitHub Actions runs limited structural validation. Instruction drafts are not behavior-tested or certified integrations. No third-party plugin imports or live financial operations are included. Never commit credentials or confidential data.

## Scalable catalog — phases 4–9

See [catalog generation](catalog/README.md) for deterministic candidate catalogs up to 500,000 entries. Candidates are not implemented skills.

## Bulk skill drafts

See [bulk generation](catalog/BULK-GENERATION.md) to render all catalog candidates into standalone SKILL.md files with sharded archives, a manifest and integrity checks.

## Download all 500,000 skill files

The [Phase 9 release](https://github.com/meric3364-ux/ERA-AI-SKILLS/releases/tag/skills-phase-9)
packages the 500 starter skills and 499,500 generated instruction drafts in 100 ZIP archives.
Download the manifest to find the archive for a particular skill.

The [original Skill Factory starter](archive/starter-skills/skill-factory/SKILL.md) is available in the starter archive.
