---
name: agent-harness-evaluation
description: "Compare agent harnesses for routine coding, documentation and UI testing. Use for Harness2, Harness² CLI, OpenCode, Pi, goose, Pydantic AI Harness or a request to tune agent instructions, skills and tools."
---

# Agent harness evaluation

Read the [agent harness collection](../../../catalog/AGENT-HARNESSES.md) to select a runner, an evaluation framework or a control surface for the job.

1. Choose representative, authorized tasks with objective checks. Use isolated worktrees or disposable fixtures with scoped tools and synthetic inputs. Save the baseline instructions, model, settings, tool permissions and task revisions.
2. Record baseline completion, test results, latency, spend and manual interventions. Separate tuning examples from held-out tasks. Use repeated runs when model outputs vary.
3. Change one harness component at a time, such as repository instructions, a skill or tool availability. Keep the model and conditions fixed. Review suggested changes to instructions, hooks and permissions before testing them.
4. Re-run the same scoring checks and compare the results with the baseline. Include errors and timeouts. Keep a change only if it improves the target metric without breaking a required check.
5. Report the task revisions, baseline and candidate settings, evidence, trade-offs and how to restore the prior configuration. If a runner is unavailable, report the evaluation as planned.
