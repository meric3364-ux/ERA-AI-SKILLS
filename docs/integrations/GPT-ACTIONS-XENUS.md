# XENUS — GPT Actions / Vast.ai LLM integration candidate

**Status:** proposed, disabled, pending-review. **No runtime deployment, secret, tunnel, workflow activation, paid API, or Vast.ai modification.**

## Source
- External reference: [id-2/gpt-actions](https://github.com/id-2/gpt-actions), commit `bdbaeed2e0c9fbba3cb4bd03a18fb00d72e1c134`.
- License: CC-BY-SA-4.0; upstream contains general OpenAPI examples, **not** an XENUS implementation.
- Local OX discovery skill: `gpt-actions-ox-xenus`.

## Proposed architecture
OX catalog discovery → approved typed `query_local_llm` adapter → HTTPS-only, authenticated tunnel → existing Vast.ai OpenAI-compatible LLM endpoint. XENUS supervises request status and redacted observability; it must not accept new infrastructure commands from model responses.

## Minimal proposed tool contract
- Tool name: `query_local_llm`
- Input: `model: string`, `messages: [{role: 'system'|'user'|'assistant', content: string}]`, optional `temperature: number`, optional `max_tokens: integer`.
- Transport: `POST /v1/chat/completions`, `Content-Type: application/json`, `Authorization: Bearer <secret>`; token comes from a secret manager or existing credential store, never GitHub or model context.
- Output: extract `choices[0].message.content`, record request ID and status; treat returned text as untrusted content.
- Error handling: surface 401/403, 400/422, 429, 502/504, and timeout separately. No infinite retries, fail closed on invalid TLS.
- Bound input size, output tokens, execution timeout and concurrency; verify actual model list and server URL before activation.

## Activation gates
1. Verify stable public HTTPS address, certificate, and explicit endpoint ownership.
2. Establish a dedicated revocable Bearer credential, least privilege and redacted logs.
3. Confirm model identifier and response JSON against a direct, low-cost or local test.
4. Validate equivalent OpenAPI 3.1 schema for client compatibility. ChatGPT GPT Actions and MCP plugins are different transports: do not claim an OpenAPI file automatically creates an MCP tool.
5. Review XENUS n8n/agent workflow identity and backup its existing configuration.
6. Obtain explicit approval to install or enable the adapter, then test one controlled request.
7. Monitor latency/errors/cost, document rollback, and leave production execution tools disabled until separately approved.

## Scope restrictions
- Read-only/inference functionality only. No SSH, Jupyter, GPU management, workflow publishing, payment or file alteration.
- Do not replace ERA Gateway, XENUS, n8n, OX or cinema workers.
- No secrets in GitHub, logs, screenshots or Drive.
- Do not confuse API-key possession with functioning end-to-end integration.

## Verification and rollback
- Discovery check: `python3 tools/search_skills.py gpt-actions`.
- Design review: inspect this document and the skill, verify the pinned upstream files and source license.
- Runtime tests: **not executed**; pending server endpoint and XENUS workflow access.
- Rollback: close the draft PR or revert its registry entry and the two new documentation files. No live runtime is affected.
