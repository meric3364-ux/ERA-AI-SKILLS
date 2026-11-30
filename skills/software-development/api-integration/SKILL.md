---
name: api-integration
description: "Read official API contract, configure secrets externally, handle retries, rate limits, pagination and tests."
---

# api-integration

## Activation
Use when the user requests the task described above.

## Procedure
1. Identify requested deliverable and authorized inputs; record missing prerequisites.
2. Read official API contract, configure secrets externally, handle retries, rate limits, pagination and tests.
3. Verify outputs against supplied evidence and relevant official documentation.
4. Report results, assumptions, errors and remaining checks. Do not claim successful execution without evidence.

## Safety
Do not embed secrets or private data. Obtain approval for consequential external actions. Use sandbox data for tests.

## Acceptance checks
- Clear input and output scope.
- Evidence or explicit uncertainty for material claims.
- Test missing or invalid inputs without guessing.
- No claim of live integration unless independently verified.
