# ERA-AI-SKILLS

100 public instruction-based starter skills. See [catalog](CATALOG.md) and [registry](registry.json).

## Skill Factory

Python 3; no third-party dependencies.

```sh
python3 tools/new_skill.py category example-skill "Describe the task"
# Complete TODOs in SKILL.md and change registry status to instruction-draft.
python3 tools/rebuild_catalog.py
python3 tools/validate.py
```

Copy individual leaf skill folders to the discovery directory supported by your agent. See https://agentskills.io. GitHub Actions runs limited structural validation. No behavioral certification, live API integrations or third-party plugin imports are included. Never commit credentials or confidential data.
