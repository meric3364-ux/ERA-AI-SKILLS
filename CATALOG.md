# ERA AI Skills Catalog

Instruction drafts, not certified or live integrations.

## banking-finance

- [iso20022-validator](skills/banking-finance/iso20022-validator/SKILL.md) — Validate XML against the supplied official message XSD; distinguish schema errors from business-rule errors; report paths and codes.
- [swift-message-analyzer](skills/banking-finance/swift-message-analyzer/SKILL.md) — Identify message type and field structure; redact account identifiers; check supplied bank rules; never infer settlement from a message.
- [payment-reconciliation](skills/banking-finance/payment-reconciliation/SKILL.md) — Match ledger and bank records using currency, amount, reference and date; flag duplicates and unmatched items.
- [pacs008-review](skills/banking-finance/pacs008-review/SKILL.md) — Check supplied customer credit transfer XML against the applicable schema and bank implementation guide.
- [pacs009-review](skills/banking-finance/pacs009-review/SKILL.md) — Review financial institution transfer fields, settlement method and correspondent references.
- [uetr-tracking](skills/banking-finance/uetr-tracking/SKILL.md) — Validate UUID format and reconcile authorized tracking responses; never fabricate payment status.
- [ebics-integration](skills/banking-finance/ebics-integration/SKILL.md) — Plan authorized EBICS client onboarding, certificate exchange and test order types.
- [bank-statement-parser](skills/banking-finance/bank-statement-parser/SKILL.md) — Map supplied camt or CSV statement fields to normalized ledger entries.
- [remittance-compliance](skills/banking-finance/remittance-compliance/SKILL.md) — Document corridor, licensing, sanctions and reporting requirements using dated official sources.
- [liquidity-monitor](skills/banking-finance/liquidity-monitor/SKILL.md) — Summarize available balances by currency and forecast shortfalls from authorized records.
- [loan-underwriting](skills/banking-finance/loan-underwriting/SKILL.md) — Document affordability, repayment assumptions and fair-lending review without automated final decisions.
- [insurance-review](skills/banking-finance/insurance-review/SKILL.md) — Compare policy exclusions, limits, premiums and claims conditions.
- [treasury-reporting](skills/banking-finance/treasury-reporting/SKILL.md) — Aggregate cash positions, maturities and currency exposures with source reconciliation.

## blockchain-crypto

- [crypto-exchange-integration](skills/blockchain-crypto/crypto-exchange-integration/SKILL.md) — Design sandbox integration with official exchange APIs, least privilege, idempotency and withdrawal approval.
- [wallet-validator](skills/blockchain-crypto/wallet-validator/SKILL.md) — Check network-specific address encoding using trusted libraries; distinguish syntax from ownership; never request seed phrases.
- [fx-conversion](skills/blockchain-crypto/fx-conversion/SKILL.md) — Calculate indicative conversion from timestamped rates, fees and spread; distinguish quotes from execution.
- [tron-usdt-integration](skills/blockchain-crypto/tron-usdt-integration/SKILL.md) — Verify token contract and network from official sources; design sandbox deposit and withdrawal reconciliation.
- [kraken-api-planner](skills/blockchain-crypto/kraken-api-planner/SKILL.md) — Map official account and trading endpoints, scoped credentials and sandbox or mock tests.
- [binance-api-planner](skills/blockchain-crypto/binance-api-planner/SKILL.md) — Map official exchange endpoints, regional eligibility and API permission controls.
- [xrpl-integration](skills/blockchain-crypto/xrpl-integration/SKILL.md) — Plan testnet payments, destination tags, reserve handling and transaction verification.
- [blockchain-reconciliation](skills/blockchain-crypto/blockchain-reconciliation/SKILL.md) — Match confirmed on-chain transactions to ledger records and account for fees and reorgs.
- [crypto-risk-review](skills/blockchain-crypto/crypto-risk-review/SKILL.md) — Assess custody, counterparty, network and operational risks; distinguish evidence from speculation.

## cinema-production

- [film-production-director](skills/cinema-production/film-production-director/SKILL.md) — Break script into scenes, shots, production dependencies and continuity checks; track budget assumptions.
- [screenplay-generator](skills/cinema-production/screenplay-generator/SKILL.md) — Develop beat sheet, scene objectives, dialogue and revision log; check character arcs and runtime assumptions.
- [character-continuity](skills/cinema-production/character-continuity/SKILL.md) — Use authorized references; preserve face, body, wardrobe and anatomy; check object placement and scene continuity.
- [storyboard-planner](skills/cinema-production/storyboard-planner/SKILL.md) — Convert scenes into numbered shots with framing, action and continuity notes.
- [shot-list-generator](skills/cinema-production/shot-list-generator/SKILL.md) — Specify coverage, lens intent, movement and scene dependencies.
- [casting-planner](skills/cinema-production/casting-planner/SKILL.md) — Create fictional role briefs and compare casting suitability without claiming availability.
- [film-budget](skills/cinema-production/film-budget/SKILL.md) — Build line-item production estimates with contingency and assumptions.
- [production-scheduler](skills/cinema-production/production-scheduler/SKILL.md) — Group scenes by location, cast and equipment constraints.
- [visual-effects-planner](skills/cinema-production/visual-effects-planner/SKILL.md) — Specify VFX plates, tracking, compositing and review checkpoints.
- [sound-design](skills/cinema-production/sound-design/SKILL.md) — Map ambience, Foley, dialogue and effects to scene timecodes.
- [color-grading](skills/cinema-production/color-grading/SKILL.md) — Define reference looks, shot matching and delivery color space.
- [subtitle-localization](skills/cinema-production/subtitle-localization/SKILL.md) — Prepare timestamped subtitles and translation QC.
- [film-delivery-qc](skills/cinema-production/film-delivery-qc/SKILL.md) — Check frame rate, resolution, audio layout, captions and delivery requirements.

## music-production

- [album-art-director](skills/music-production/album-art-director/SKILL.md) — Use track metadata and authorized artist references; match genre and typography; verify names and visual continuity.
- [dj-promotion](skills/music-production/dj-promotion/SKILL.md) — Draft personalized outreach using verified contacts and artist materials; do not invent performance credits.
- [music-video-production](skills/music-production/music-video-production/SKILL.md) — Map track sections to shots, timing, transitions and delivery specs; verify rights and sync.
- [music-mastering-review](skills/music-production/music-mastering-review/SKILL.md) — Inspect supplied audio levels, clipping, dynamics and delivery format.
- [playlist-curator](skills/music-production/playlist-curator/SKILL.md) — Sequence tracks by verified tempo, key and energy; flag unknown metadata.
- [artist-press-kit](skills/music-production/artist-press-kit/SKILL.md) — Compile approved biography, media, links and verified credits.
- [radio-outreach](skills/music-production/radio-outreach/SKILL.md) — Research verified submission channels and prepare personalized pitches.
- [music-rights-audit](skills/music-production/music-rights-audit/SKILL.md) — Track ownership, licenses, splits and unresolved clearances.
- [audio-editing](skills/music-production/audio-editing/SKILL.md) — Plan non-destructive cuts, fades and output checks.

## ai-agents

- [ai-sales-agent](skills/ai-agents/ai-sales-agent/SKILL.md) — Qualify customer needs, retrieve approved product data, propose options and hand off uncertain claims.
- [quotation-generator](skills/ai-agents/quotation-generator/SKILL.md) — Calculate line items, taxes and delivery using supplied prices; flag missing data; require approval before sending.
- [customer-receptionist](skills/ai-agents/customer-receptionist/SKILL.md) — Identify caller intent, obtain consent where required, route requests and confirm appointments only after tool success.
- [voice-agent-design](skills/ai-agents/voice-agent-design/SKILL.md) — Define greeting, intent routing, escalation and test conversations.
- [agent-evaluation](skills/ai-agents/agent-evaluation/SKILL.md) — Create representative and adversarial test cases with observable pass criteria.
- [knowledge-base-builder](skills/ai-agents/knowledge-base-builder/SKILL.md) — Organize approved sources, freshness and retrieval tests.
- [appointment-booking](skills/ai-agents/appointment-booking/SKILL.md) — Check calendar availability and confirm only after booking succeeds.
- [whatsapp-agent](skills/ai-agents/whatsapp-agent/SKILL.md) — Design consent-aware messaging, templates and handoff rules.
- [customer-support-triage](skills/ai-agents/customer-support-triage/SKILL.md) — Classify issues by urgency and route to authorized support channels.

## software-development

- [website-builder](skills/software-development/website-builder/SKILL.md) — Translate requirements into accessible responsive pages; implement and test navigation, forms and error states.
- [bug-repair](skills/software-development/bug-repair/SKILL.md) — Reproduce failure, isolate cause, write minimal fix and regression test; preserve unrelated behavior.
- [api-integration](skills/software-development/api-integration/SKILL.md) — Read official API contract, configure secrets externally, handle retries, rate limits, pagination and tests.
- [typescript-review](skills/software-development/typescript-review/SKILL.md) — Check types, null handling, boundaries and test coverage.
- [python-review](skills/software-development/python-review/SKILL.md) — Check correctness, exceptions, dependencies and reproducible tests.
- [database-design](skills/software-development/database-design/SKILL.md) — Model entities, constraints, indexes and migrations.
- [supabase-integration](skills/software-development/supabase-integration/SKILL.md) — Plan authentication, row-level security and storage policies.
- [woocommerce-integration](skills/software-development/woocommerce-integration/SKILL.md) — Map catalog, orders and webhook verification using official APIs.
- [stripe-integration](skills/software-development/stripe-integration/SKILL.md) — Design test-mode payments, signed webhooks and idempotency.
- [accessibility-audit](skills/software-development/accessibility-audit/SKILL.md) — Check keyboard access, semantics, contrast and accessible names.
- [deployment-planner](skills/software-development/deployment-planner/SKILL.md) — Define environments, rollback, monitoring and secret management.

## automotive-engineering

- [supercar-designer](skills/automotive-engineering/supercar-designer/SKILL.md) — Define requirements and packaging constraints; produce concept tradeoffs; flag unvalidated engineering claims.
- [maglev-simulation](skills/automotive-engineering/maglev-simulation/SKILL.md) — Define physical assumptions, units and boundary conditions; check numerical stability and validate against reference data.
- [vehicle-packaging](skills/automotive-engineering/vehicle-packaging/SKILL.md) — Document component envelopes, ergonomics and clearance constraints.
- [race-track-concept](skills/automotive-engineering/race-track-concept/SKILL.md) — Draft conceptual layout and safety review requirements; do not claim homologation.

## cybersecurity

- [certificate-validator](skills/cybersecurity/certificate-validator/SKILL.md) — Inspect certificate chain, hostname, expiration and trust using standard tools; never expose private keys.
- [secure-api-auditor](skills/cybersecurity/secure-api-auditor/SKILL.md) — Review authorized API authentication, access controls, input validation and logging; report remediation without accessing unauthorized systems.
- [ssh-hardening](skills/cybersecurity/ssh-hardening/SKILL.md) — Review authorized SSH settings, key management and access logging.
- [secret-scanning](skills/cybersecurity/secret-scanning/SKILL.md) — Identify likely exposed credentials without reproducing their values; recommend rotation.
- [dependency-audit](skills/cybersecurity/dependency-audit/SKILL.md) — Review lockfiles, advisories and upgrade impact.
- [encryption-review](skills/cybersecurity/encryption-review/SKILL.md) — Assess standard cryptographic choices and key lifecycle without custom crypto.
- [incident-response](skills/cybersecurity/incident-response/SKILL.md) — Document containment, evidence preservation and recovery steps for authorized systems.

## marketing-seo

- [seo-aeo-geo-optimizer](skills/marketing-seo/seo-aeo-geo-optimizer/SKILL.md) — Audit crawlability, structured data, content accuracy and accessibility; avoid promising rankings.
- [multilingual-content](skills/marketing-seo/multilingual-content/SKILL.md) — Translate approved content with terminology consistency, locale formatting and human-review flags.
- [technical-seo-audit](skills/marketing-seo/technical-seo-audit/SKILL.md) — Review indexing directives, canonical links, sitemaps and crawl errors.
- [content-strategy](skills/marketing-seo/content-strategy/SKILL.md) — Map verified audience needs to content briefs and measurement goals.
- [structured-data-review](skills/marketing-seo/structured-data-review/SKILL.md) — Check supported schema types and validate factual markup.
- [campaign-reporting](skills/marketing-seo/campaign-reporting/SKILL.md) — Summarize campaign metrics, attribution limitations and next tests.

## automation

- [n8n-workflow-builder](skills/automation/n8n-workflow-builder/SKILL.md) — Map trigger, nodes, credentials, retries and error handling; test with mock data before activation.
- [mcp-server-builder](skills/automation/mcp-server-builder/SKILL.md) — Define typed tools, permissions, input validation, safe errors and integration tests; keep secrets outside code.
- [workflow-monitoring](skills/automation/workflow-monitoring/SKILL.md) — Define execution metrics, retry limits, dead-letter handling and alert thresholds.
- [webhook-validator](skills/automation/webhook-validator/SKILL.md) — Check signatures, replay protection, payload schema and idempotency.
- [github-ci-builder](skills/automation/github-ci-builder/SKILL.md) — Design least-privilege CI with pinned dependencies and test stages.
- [data-pipeline-planner](skills/automation/data-pipeline-planner/SKILL.md) — Define input schema, transformations, quality checks and lineage.
- [document-processing](skills/automation/document-processing/SKILL.md) — Extract structured fields with provenance and human review for uncertain values.

## business-management

- [project-manager](skills/business-management/project-manager/SKILL.md) — Track deliverables, owners, dependencies, risks and decisions; distinguish confirmed facts from assumptions.
- [supplier-research](skills/business-management/supplier-research/SKILL.md) — Compare verified suppliers, capabilities, pricing dates and sources; mark unknowns.
- [financial-reporting](skills/business-management/financial-reporting/SKILL.md) — Reconcile source totals, document assumptions, distinguish actuals from projections and require review.
- [crm-workflow](skills/business-management/crm-workflow/SKILL.md) — Define lead stages, deduplication, consent and handoff.
- [procurement-review](skills/business-management/procurement-review/SKILL.md) — Compare supplier quotes with scope, terms and delivery risk.
- [travel-planner](skills/business-management/travel-planner/SKILL.md) — Build itineraries from verified schedules, requirements and budget constraints.
- [inventory-management](skills/business-management/inventory-management/SKILL.md) — Reconcile stock movements, reorder levels and discrepancies.

## humanitarian

- [foundation-transparency](skills/humanitarian/foundation-transparency/SKILL.md) — Track verified project evidence, funding and publication approvals; never fabricate beneficiary testimonials.
- [donor-reporting](skills/humanitarian/donor-reporting/SKILL.md) — Reconcile verified donations and expenditures and protect beneficiary privacy.
- [country-program-profile](skills/humanitarian/country-program-profile/SKILL.md) — Document verified local needs, partners, outcomes and publication approvals.

## skill-factory

- [custom-skill-generator](skills/skill-factory/custom-skill-generator/SKILL.md) — Create a SKILL.md with precise activation, inputs, steps, outputs and tests; validate name and frontmatter; reject embedded secrets.

## quality-assurance

- [skill-validator](skills/quality-assurance/skill-validator/SKILL.md) — Check skill folder naming, frontmatter, references, activation clarity and negative test cases; distinguish structural from behavioral tests.
