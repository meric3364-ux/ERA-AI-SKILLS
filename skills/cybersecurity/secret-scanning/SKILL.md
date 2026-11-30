---
name: secret-scanning
description: "Identify likely exposed credentials without reproducing their values; recommend rotation."
---

# secret-scanning

## Inputs
Request the relevant source records, intended output, constraints and authorized access. Identify missing prerequisites.

## Procedure
1. Establish the scope and applicable version of source specifications.
2. Identify likely exposed credentials without reproducing their values; recommend rotation.
3. Record evidence, assumptions, exceptions and unresolved dependencies.
4. Review the deliverable against the source and report what was actually tested.

## Output
Return a structured result, supporting evidence, exceptions and next actions.

## Acceptance
Reject missing or malformed inputs clearly. Never invent tool results, expose secrets or execute consequential external actions without approval.
