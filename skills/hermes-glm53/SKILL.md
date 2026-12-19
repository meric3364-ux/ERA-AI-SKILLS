---
name: hermes-glm53
description: Governed autonomous agent integration using Hermes Agent and GLM-5.3.
---
# Hermes GLM-5.3
Status: REGISTERED CANDIDATE; runtime not certified.
Upstream: https://github.com/NousResearch/hermes-agent
Model: https://huggingface.co/zai-org/GLM-5.3

## Admission
Verify upstream revision, license terms, dependency integrity, storage and RAM/VRAM capacity before downloading model weights. Do not assume open weights imply unrestricted use. Install in isolated environment only after checks. No paid API, new expense, SSH changes or public asset publication. Keep secrets and private configuration outside this repository.

## Routing
Use an approved local OpenAI-compatible inference endpoint with exact model ID returned by its catalog. No automatic cloud fallback. Existing approved local models may be used if available, with explicit fallback reporting. Route through existing orchestration and governance controls; do not grant unrestricted shell or tool access.

## Acceptance
Test basic inference, structured tool calls, scoped memory, permission denial, timeout, fallback and rollback. Record actual versions, hashes, resource use and test evidence. Enable production routing only after acceptance. Never report installation from registry entry alone.
