# ERA AI Skills Catalog

Public starter instructions; no live integrations or certifications.

## banking-finance

- [iso20022-validator](skills/banking-finance/iso20022-validator/SKILL.md) — Validate XML against the supplied official message XSD; distinguish schema errors from business-rule errors; report paths and codes.
- [swift-message-analyzer](skills/banking-finance/swift-message-analyzer/SKILL.md) — Identify message type and field structure; redact account identifiers; check supplied bank rules; never infer settlement from a message.
- [payment-reconciliation](skills/banking-finance/payment-reconciliation/SKILL.md) — Match ledger and bank records using currency, amount, reference and date; flag duplicates and unmatched items.
## blockchain-crypto

- [crypto-exchange-integration](skills/blockchain-crypto/crypto-exchange-integration/SKILL.md) — Design sandbox integration with official exchange APIs, least privilege, idempotency and withdrawal approval.
- [wallet-validator](skills/blockchain-crypto/wallet-validator/SKILL.md) — Check network-specific address encoding using trusted libraries; distinguish syntax from ownership; never request seed phrases.
- [fx-conversion](skills/blockchain-crypto/fx-conversion/SKILL.md) — Calculate indicative conversion from timestamped rates, fees and spread; distinguish quotes from execution.
## cinema-production

- [film-production-director](skills/cinema-production/film-production-director/SKILL.md) — Break script into scenes, shots, production dependencies and continuity checks; track budget assumptions.
- [screenplay-generator](skills/cinema-production/screenplay-generator/SKILL.md) — Develop beat sheet, scene objectives, dialogue and revision log; check character arcs and runtime assumptions.
- [character-continuity](skills/cinema-production/character-continuity/SKILL.md) — Use authorized references; preserve face, body, wardrobe and anatomy; check object placement and scene continuity.
## music-production

- [album-art-director](skills/music-production/album-art-director/SKILL.md) — Use track metadata and authorized artist references; match genre and typography; verify names and visual continuity.
- [dj-promotion](skills/music-production/dj-promotion/SKILL.md) — Draft personalized outreach using verified contacts and artist materials; do not invent performance credits.
- [music-video-production](skills/music-production/music-video-production/SKILL.md) — Map track sections to shots, timing, transitions and delivery specs; verify rights and sync.
## ai-agents

- [ai-sales-agent](skills/ai-agents/ai-sales-agent/SKILL.md) — Qualify customer needs, retrieve approved product data, propose options and hand off uncertain claims.
- [quotation-generator](skills/ai-agents/quotation-generator/SKILL.md) — Calculate line items, taxes and delivery using supplied prices; flag missing data; require approval before sending.
- [customer-receptionist](skills/ai-agents/customer-receptionist/SKILL.md) — Identify caller intent, obtain consent where required, route requests and confirm appointments only after tool success.
## software-development

- [website-builder](skills/software-development/website-builder/SKILL.md) — Translate requirements into accessible responsive pages; implement and test navigation, forms and error states.
- [bug-repair](skills/software-development/bug-repair/SKILL.md) — Reproduce failure, isolate cause, write minimal fix and regression test; preserve unrelated behavior.
- [api-integration](skills/software-development/api-integration/SKILL.md) — Read official API contract, configure secrets externally, handle retries, rate limits, pagination and tests.
## automotive-engineering

- [supercar-designer](skills/automotive-engineering/supercar-designer/SKILL.md) — Define requirements and packaging constraints; produce concept tradeoffs; flag unvalidated engineering claims.
- [maglev-simulation](skills/automotive-engineering/maglev-simulation/SKILL.md) — Define physical assumptions, units and boundary conditions; check numerical stability and validate against reference data.
## cybersecurity

- [certificate-validator](skills/cybersecurity/certificate-validator/SKILL.md) — Inspect certificate chain, hostname, expiration and trust using standard tools; never expose private keys.
- [secure-api-auditor](skills/cybersecurity/secure-api-auditor/SKILL.md) — Review authorized API authentication, access controls, input validation and logging; report remediation without accessing unauthorized systems.
## marketing-seo

- [seo-aeo-geo-optimizer](skills/marketing-seo/seo-aeo-geo-optimizer/SKILL.md) — Audit crawlability, structured data, content accuracy and accessibility; avoid promising rankings.
- [multilingual-content](skills/marketing-seo/multilingual-content/SKILL.md) — Translate approved content with terminology consistency, locale formatting and human-review flags.
## automation

- [n8n-workflow-builder](skills/automation/n8n-workflow-builder/SKILL.md) — Map trigger, nodes, credentials, retries and error handling; test with mock data before activation.
- [mcp-server-builder](skills/automation/mcp-server-builder/SKILL.md) — Define typed tools, permissions, input validation, safe errors and integration tests; keep secrets outside code.
## business-management

- [project-manager](skills/business-management/project-manager/SKILL.md) — Track deliverables, owners, dependencies, risks and decisions; distinguish confirmed facts from assumptions.
- [supplier-research](skills/business-management/supplier-research/SKILL.md) — Compare verified suppliers, capabilities, pricing dates and sources; mark unknowns.
- [financial-reporting](skills/business-management/financial-reporting/SKILL.md) — Reconcile source totals, document assumptions, distinguish actuals from projections and require review.
## humanitarian

- [foundation-transparency](skills/humanitarian/foundation-transparency/SKILL.md) — Track verified project evidence, funding and publication approvals; never fabricate beneficiary testimonials.
## skill-factory

- [custom-skill-generator](skills/skill-factory/custom-skill-generator/SKILL.md) — Create a SKILL.md with precise activation, inputs, steps, outputs and tests; validate name and frontmatter; reject embedded secrets.
## quality-assurance

- [skill-validator](skills/quality-assurance/skill-validator/SKILL.md) — Check skill folder naming, frontmatter, references, activation clarity and negative test cases; distinguish structural from behavioral tests.
