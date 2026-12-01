---
name: gemini-video-analyst
description: "Analyze video with Gemini and report timestamped evidence."
---

# Gemini

## Access

Use Gemini video input through an available connector or API that supports the clip. Check the current upstream instructions before setup. If a prerequisite is unavailable, report it and complete the parts that can be verified with the available tools.

## Workflow

1. Confirm clip duration and supported input. Ask for bounded observations and an explicit timestamp format, then inspect the corresponding portions for key claims.
2. Return an ordered shot or event table and flag uncertain speech, text, identities and timing where relevant.

[Upstream documentation](https://ai.google.dev/gemini-api/docs/video-understanding)
