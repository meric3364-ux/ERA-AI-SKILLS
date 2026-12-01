---
name: ollama-local-model-host
description: "Run an approved local model in Ollama and check endpoint and resource behavior."
---

# Ollama

## Access

Use a running Ollama service on the target machine with enough resources for the selected model. Check the current upstream instructions before setup. If a prerequisite is unavailable, report it and complete the parts that can be verified with the available tools.

## Workflow

1. Check the local runtime, available memory, approved model and its license. Use a local endpoint and verify the exact model and tag before pulling or running it.
2. Run a small representative inference and record the response, latency and resource limits. Verify endpoint access before wiring it into a local client.

[Upstream documentation](https://docs.ollama.com/)
