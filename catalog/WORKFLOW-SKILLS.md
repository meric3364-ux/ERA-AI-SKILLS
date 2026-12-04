# ERA workflow skills

Choose the skill by the requested deliverable. The OX discovery flow can open a guide by its exact name. A follow-on is optional and runs when the request calls for that deliverable.

```sh
python3 tools/ox.py guides
python3 tools/ox.py guides era-music-release
```

| Guide | Use | Follow-ons |
| --- | --- | --- |
| [`era-music-release`](../skills/music-production/era-music-release/SKILL.md) | Use for artist releases, album or single updates, track credits, streaming metadata, artwork, and coordinated artist site changes. | `era-web-release`, `era-content-distribution`, `era-artist-outreach` |
| [`era-artist-outreach`](../skills/music-production/era-artist-outreach/SKILL.md) | Use for artist bookings, radio or playlist submissions, label pitches, promoter outreach, and reply tracking. | — |
| [`era-content-distribution`](../skills/marketing-seo/era-content-distribution/SKILL.md) | Use for YouTube campaigns, Shorts, cross-channel repurposing, on-brand posts, publishing calendars, and performance reviews. | — |
| [`era-writers-room`](../skills/cinema-production/era-writers-room/SKILL.md) | Use for episode reviews, season arcs, film outlines, writers’ notes, screenplay revisions, and continuity decisions. | `era-media-production` |
| [`era-media-production`](../skills/cinema-production/era-media-production/SKILL.md) | Use for film sequences, music videos, storyboards, album art, visual continuity, voice, lip sync, or rendered campaign media. | — |
| [`era-customer-operations`](../skills/ai-agents/era-customer-operations/SKILL.md) | Use for receptionist, voice, WhatsApp, CRM, bookings, catalog lookups, quotes, handoffs, and customer follow-ups. | `era-automation-operations` |
| [`era-web-release`](../skills/software-development/era-web-release/SKILL.md) | Use for site updates involving media, translations, metadata, accessibility, navigation, previews, deployment, and release verification. | — |
| [`era-automation-operations`](../skills/automation/era-automation-operations/SKILL.md) | Use for n8n, scheduled automations, webhooks, credentials, retries, alerting, handoffs, and import verification. | — |
| [`era-finance-diligence`](../skills/banking-finance/era-finance-diligence/SKILL.md) | Use for investment scenarios, acquisitions, licensing research, financing comparisons, and transaction diligence documentation. | — |
| [`era-foundation-programs`](../skills/humanitarian/era-foundation-programs/SKILL.md) | Use for foundation country pages, humanitarian programs, donor updates, translations, impact reports, and publication review. | `era-web-release` |

## Project profiles

Keep profiles in the authorized workspace for each project. Fill in only fields relevant to the task.

| Field | What to record |
| --- | --- |
| Identity | Project slug, brand or title, locales, and applicable time zone |
| Sources | Authoritative document, catalog, code, or media references with revision or date |
| Targets | Approved sites, accounts, channels, or delivery destinations |
| Constraints | Rights, accepted claims, continuity rules, and a relevant review owner |
| Intended action | Draft, validate, publish, send, schedule, or activate, within confirmed authorization |

Pass project identity, source revision, approved inputs and unresolved issues to any follow-on. Record the last verified state and the result reference when a tool performs an external action.
