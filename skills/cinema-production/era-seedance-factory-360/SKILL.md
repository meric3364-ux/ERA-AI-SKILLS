---
name: era-seedance-factory-360
description: Plan cinematic multi-shot video, reference continuity and engine-neutral prompts using Seedance ecosystem references without requiring paid APIs.
---
# ERA Seedance Factory 360

Status: instruction-draft; upstream references supplied by user, not yet independently audited. No model weights or runtime installed.

## Upstream references
- https://github.com/Emily2040/seedance-2.0 — sequence planning
- https://github.com/dexhunter/seedance2-skill — prompt design
- https://github.com/ZeroLu/awesome-seedance — techniques
- https://github.com/YouMind-OpenLab/awesome-seedance-2-prompts — prompt references
- https://github.com/ai-models-lab/seedance-2.5 — CLI reference
- https://github.com/SamurAIGPT/Seedance-2.5-API — MCP/API reference
- https://github.com/SamurAIGPT/seedance-2-generator — UI reference
- https://github.com/opensource-works/seadanse — audio-video reference

## Workflow
1. Read approved screenplay and visual/audio bible. Preserve identity, wardrobe, props, geography, weather and dialogue.
2. Break sequence into shots with IDs, duration, framing, lens, camera motion, blocking, lighting, reference IDs, start/end states, dialogue and sound cues.
3. Produce engine-neutral prompts and translate into supported local Wan/ComfyUI controls. Do not assume feature parity with Seedance.
4. Validate continuity, anatomy, motion, lip sync and sound; reject inconsistent takes. Assemble using existing FFmpeg workflow.
5. Record engine, version, seed where supported, reference hashes, outputs and QC results.

## Governance
Local first. Seedance is treated as a proprietary remote model, not an installed open-weight engine. Remote API adapters disabled by default; no API calls, paid services, GPU activation, SSH changes, credential commits or external asset uploads. Before importing upstream code, verify repository existence, pinned revision, license, dependencies and security; retain attribution and license notices. Do not execute unreviewed installers. No private production material in public repositories. Register and structurally validate through the existing Skill Factory tooling before declaring catalog readiness. Never claim runtime certification without tests.
