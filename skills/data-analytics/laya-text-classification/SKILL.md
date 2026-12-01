---
name: laya-text-classification
description: "Evaluate and use Laya for local text classification, scoring and routing with typed decisions."
---

# Laya text classification

Use this workflow for triaging text such as support tickets, email or feedback. Define the input fields, allowed labels, routing destination for each label, and a manual review outcome before connecting Laya.

1. Write short, mutually exclusive label definitions. Use separate questions when categories can overlap. For scores, describe the meaning of both ends of the scale.
2. Use the project's documented Python interface or optional MCP server. Record the installed package and model versions with the results.
3. Run a labeled sample that includes lookalike categories, ambiguous cases and each supported language in your workflow. Review per-label precision, recall and the fraction routed to manual review.
4. Set confidence thresholds on held-out examples using the measured cost of false positives. Route low-confidence results and input failures to manual review. Treat a model score as confidence in this classification and retain the original record for review.

Return the question schema, selected model, evaluation results and routing rules. Run in preview mode before any workflow changes messages or tickets.

[Official Laya documentation](https://github.com/NandhaKishorM/laya#readme)
