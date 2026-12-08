# OX SaaS planning adapter

Run from repository root with Python 3.9+:

```sh
python tools/ox_saas_adapter.py --kind crm --stack python
python -m unittest discover -s tests -p test_ox_saas_adapter.py -v
```

Supported kinds: crm, website, subscription, enterprise. Supported stacks: python, dotnet, existing. Output is JSON and contains verified skill references, proposed stages, acceptance criteria and approval requirements. This is a read-only planning engine, not a scaffold runner or deployment system. No external actions are performed.

## Local verification

Five unittest methods passed, including all 12 kind/stack subcases, duplicate rejection, missing skill rejection, unverified skill rejection and invalid kind rejection. A CRM Python CLI smoke test emitted a plan. The local catalog fixture contains the 22 retrieved upstream names, status fields, hashes and pinned URLs; it is not a full checkout. No upstream software was run. Hosted MCP synchronization remains unverified.
