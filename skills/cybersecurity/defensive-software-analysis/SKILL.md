---
name: defensive-software-analysis
description: "Document how software you maintain works using source, build metadata and existing tests."
---

# Defensive software analysis

Use this workflow to understand behavior in an owned codebase, plan a migration or document a poorly understood feature.

1. Identify the behavior in question, the exact version and the available evidence. Start with documentation, source and existing tests.
2. Trace the normal entry point through the relevant modules. Identify inputs, outputs, error handling and persisted state. Record file and symbol references for each supported observation.
3. Compare the expected behavior with existing test results and ordinary synthetic inputs through the public interface. Distinguish confirmed behavior, inference and gaps.
4. Produce a short behavior specification with a module or data-flow diagram where useful. Suggest maintenance changes or regression tests tied to the evidence. Redact personal data and secrets before sharing the report.

Use only evidence available within the owned project and its documented interfaces.
