# Promptifex workflow collection

42 roles adapted from the five-department @promptifex list. Each link opens an ERA workflow with setup requirements, a procedure and verification steps.
Provider access, software installation and account permissions depend on the selected agent and environment.

Use the repository installer to copy any selected workflow to your agent's discovery directory.

```sh
python3 tools/install_skill.py playwright-test-pilot ffmpeg-video-editor --destination ~/.claude/skills
```

Review the dry run and add `--apply` to copy the selected instruction files.

## BUILD

| # | Workflow | Upstream |
| --- | --- | --- |
| 01 | [Superpowers](skills/software-development/superpowers-lead-planner/SKILL.md) | [Source](https://github.com/obra/superpowers) |
| 02 | [gstack](skills/software-development/gstack-dev-lead/SKILL.md) | [Source](https://github.com/garrytan/gstack) |
| 03 | [Graphify](skills/software-development/graphify-code-cartographer/SKILL.md) | [Source](https://github.com/Graphify-Labs/graphify) |
| 04 | [GitHub CLI](skills/software-development/github-cli-release-manager/SKILL.md) | [Source](https://cli.github.com/manual/) |
| 05 | [Vercel](skills/software-development/vercel-deployment/SKILL.md) | [Source](https://vercel.com/docs/cli) |
| 06 | [Playwright](skills/quality-assurance/playwright-test-pilot/SKILL.md) | [Source](https://github.com/microsoft/playwright) |
| 07 | [Codex](skills/software-development/codex-second-reviewer/SKILL.md) | [Source](https://developers.openai.com/codex/) |
| 08 | [Claude HUD](skills/ai-agents/claude-hud-session-monitor/SKILL.md) | [Source](https://github.com/jarrodwatts/claude-hud) |

## DESIGN & ANIMATE

| # | Workflow | Upstream |
| --- | --- | --- |
| 09 | [Figma](skills/software-development/figma-design-partner/SKILL.md) | [Source](https://developers.figma.com/docs/figma-mcp-server/) |
| 10 | [UI UX Pro Max](skills/software-development/ui-ux-pro-max-lead/SKILL.md) | [Source](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| 11 | [Impeccable](skills/software-development/impeccable-style-guardian/SKILL.md) | [Source](https://github.com/pbakaus/impeccable) |
| 12 | [taste-skill](skills/software-development/taste-skill-art-direction/SKILL.md) | [Source](https://github.com/Leonxlnx/taste-skill) |
| 13 | [emil-design-eng](skills/software-development/emil-design-eng-details/SKILL.md) | [Source](https://github.com/emilkowalski/skills) |
| 14 | [HyperFrames](skills/cinema-production/hyperframes-motion-builder/SKILL.md) | [Source](https://github.com/heygen-com/hyperframes) |
| 15 | [Remotion](skills/cinema-production/remotion-video-engineer/SKILL.md) | [Source](https://www.remotion.dev/docs/) |
| 16 | [FFmpeg](skills/cinema-production/ffmpeg-video-editor/SKILL.md) | [Source](https://ffmpeg.org/documentation.html) |
| 17 | [Higgsfield](skills/cinema-production/higgsfield-b-roll-director/SKILL.md) | [Source](https://higgsfield.ai/) |

## GROW

| # | Workflow | Upstream |
| --- | --- | --- |
| 18 | [Perplexity](skills/marketing-seo/perplexity-fact-finder/SKILL.md) | [Source](https://docs.perplexity.ai/) |
| 19 | [Claude in Chrome](skills/automation/claude-in-chrome-assistant/SKILL.md) | [Source](https://code.claude.com/docs/en/chrome) |
| 20 | [Firecrawl](skills/marketing-seo/firecrawl-site-reader/SKILL.md) | [Source](https://docs.firecrawl.dev/) |
| 21 | [Apify](skills/data-analytics/apify-data-scraper/SKILL.md) | [Source](https://docs.apify.com/) |
| 22 | [last30days](skills/marketing-seo/last30days-trend-spotter/SKILL.md) | [Source](https://github.com/mvanhorn/last30days-skill) |
| 23 | [Gemini](skills/cinema-production/gemini-video-analyst/SKILL.md) | [Source](https://ai.google.dev/gemini-api/docs/video-understanding) |
| 24 | [humanizer](skills/marketing-seo/humanizer-copy-editor/SKILL.md) | [Source](https://github.com/blader/humanizer) |
| 25 | [Metricool](skills/marketing-seo/metricool-post-scheduler/SKILL.md) | [Source](https://help.metricool.com/) |

## MAKE

| # | Workflow | Upstream |
| --- | --- | --- |
| 26 | [GPT Image](skills/marketing-seo/gpt-image-maker/SKILL.md) | [Source](https://developers.openai.com/api/docs/guides/image-generation) |
| 27 | [Nano Banana](skills/marketing-seo/nano-banana-photo-retoucher/SKILL.md) | [Source](https://ai.google.dev/gemini-api/docs/image-generation) |
| 28 | [ElevenLabs](skills/cinema-production/elevenlabs-voice-artist/SKILL.md) | [Source](https://elevenlabs.io/docs/) |
| 29 | [Puppeteer](skills/software-development/puppeteer-graphics-renderer/SKILL.md) | [Source](https://github.com/puppeteer/puppeteer) |
| 30 | [Google Drive](skills/automation/google-drive-archivist/SKILL.md) | [Source](https://developers.google.com/drive/api/guides/about-sdk) |
| 31 | [Granola](skills/business-management/granola-note-taker/SKILL.md) | [Source](https://docs.granola.ai/) |
| 32 | [Whisper](skills/cinema-production/whisper-transcriber/SKILL.md) | [Source](https://github.com/openai/whisper) |
| 33 | [Python](skills/data-analytics/python-data-analyst/SKILL.md) | [Source](https://docs.python.org/3/) |

## RUN

| # | Workflow | Upstream |
| --- | --- | --- |
| 34 | [Notion](skills/business-management/notion-chief-of-staff/SKILL.md) | [Source](https://developers.notion.com/) |
| 35 | [Gmail](skills/communications/gmail-inbox-manager/SKILL.md) | [Source](https://developers.google.com/workspace/gmail/api/guides) |
| 36 | [Google Calendar](skills/business-management/google-calendar-diary-keeper/SKILL.md) | [Source](https://developers.google.com/workspace/calendar/api/guides/overview) |
| 37 | [Slack](skills/communications/slack-team-messenger/SKILL.md) | [Source](https://api.slack.com/) |
| 38 | [Zapier](skills/automation/zapier-integrations-lead/SKILL.md) | [Source](https://docs.zapier.com/) |
| 39 | [caveman](skills/communications/caveman-concise-mode/SKILL.md) | [Source](https://github.com/JuliusBrussee/caveman) |
| 40 | [find-skills](skills/skill-factory/find-skills-talent-scout/SKILL.md) | [Source](https://github.com/vercel-labs/skills) |
| 41 | [Node.js](skills/software-development/nodejs-script-runner/SKILL.md) | [Source](https://nodejs.org/docs/latest/api/) |
| 42 | [Ollama](skills/ai-agents/ollama-local-model-host/SKILL.md) | [Source](https://docs.ollama.com/) |
