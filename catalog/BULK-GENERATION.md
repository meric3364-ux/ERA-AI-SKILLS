# Bulk skill materialization

Generate standalone SKILL.md files for the existing 500 skills and all 499,500 candidate combinations in phase 9. Each specialization combines the existing base instructions with a distinct activity procedure and context constraints. These are generated instruction drafts, not independent verified integrations.

Run locally:

```sh
python3 -m unittest discover -s tests -p test_bulk_materialize.py
python3 tools/bulk_materialize.py --phase 9 --output catalogs/generated
```

The output directory must not already exist. By default it contains 100 ZIP shards of 5,000 skill files each, a JSONL manifest containing each path and SHA-256, and a report with archive checksums. Do not install all skills into a single agent. Select, review and test the relevant subset. The workflow is manually dispatchable under GitHub Actions; artifact storage and runtime limits apply. No automatic publishing, third-party API access or financial transactions are performed.
