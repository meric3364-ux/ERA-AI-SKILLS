# ERA AI Skills Catalog

Instruction drafts, not certified or live integrations.

[Browse the ECC skill collection](catalog/ECC.md) for upstream skill references.

[Browse the plugin and skill collection](catalog/UPSTREAM.md) for setup links and project details.

## ai-agents

- [agent-cost-monitor](skills/ai-agents/agent-cost-monitor/SKILL.md) — Estimate and measure usage costs with dated rates
- [agent-evaluation](skills/ai-agents/agent-evaluation/SKILL.md) — Create representative and adversarial test cases with observable pass criteria.
- [agent-fallback-design](skills/ai-agents/agent-fallback-design/SKILL.md) — Define tool failure, ambiguity and human escalation paths
- [agent-handoff-design](skills/ai-agents/agent-handoff-design/SKILL.md) — Preserve necessary context while minimizing personal data
- [agent-knowledge-refresh](skills/ai-agents/agent-knowledge-refresh/SKILL.md) — Define source freshness and approval procedures
- [agent-observability](skills/ai-agents/agent-observability/SKILL.md) — Define trace identifiers, error metrics and redacted logs
- [agent-prompt-injection-review](skills/ai-agents/agent-prompt-injection-review/SKILL.md) — Test untrusted input handling and instruction boundaries
- [agent-regression-suite](skills/ai-agents/agent-regression-suite/SKILL.md) — Create repeatable conversation and tool-call test cases
- [agent-tool-contract](skills/ai-agents/agent-tool-contract/SKILL.md) — Define input and output schema, permissions and error handling
- [ai-sales-agent](skills/ai-agents/ai-sales-agent/SKILL.md) — Qualify customer needs, retrieve approved product data, propose options and hand off uncertain claims.
- [appointment-booking](skills/ai-agents/appointment-booking/SKILL.md) — Check calendar availability and confirm only after booking succeeds.
- [appointment-reminder-design](skills/ai-agents/appointment-reminder-design/SKILL.md) — Plan opt-in reminders and cancellation handling
- [call-recording-policy](skills/ai-agents/call-recording-policy/SKILL.md) — Review applicable consent and retention requirements
- [claude-hud-session-monitor](skills/ai-agents/claude-hud-session-monitor/SKILL.md) — Configure or diagnose Claude HUD status information in Claude Code.
- [customer-receptionist](skills/ai-agents/customer-receptionist/SKILL.md) — Identify caller intent, obtain consent where required, route requests and confirm appointments only after tool success.
- [customer-support-triage](skills/ai-agents/customer-support-triage/SKILL.md) — Classify issues by urgency and route to authorized support channels.
- [delivery-scheduling-agent](skills/ai-agents/delivery-scheduling-agent/SKILL.md) — Check authorized delivery availability before confirmation
- [elevenlabs-agent-plan](skills/ai-agents/elevenlabs-agent-plan/SKILL.md) — Design voice agent behavior, tools and evaluation cases
- [inbound-call-routing](skills/ai-agents/inbound-call-routing/SKILL.md) — Map caller intents to approved queues and escalation paths
- [knowledge-base-builder](skills/ai-agents/knowledge-base-builder/SKILL.md) — Organize approved sources, freshness and retrieval tests.
- [lead-qualification](skills/ai-agents/lead-qualification/SKILL.md) — Collect approved qualification fields and uncertainty indicators
- [ollama-local-model-host](skills/ai-agents/ollama-local-model-host/SKILL.md) — Run an approved local model in Ollama and check endpoint and resource behavior.
- [order-status-agent](skills/ai-agents/order-status-agent/SKILL.md) — Retrieve authorized order data and avoid unverified status claims
- [outbound-call-policy](skills/ai-agents/outbound-call-policy/SKILL.md) — Design consent-aware calling workflows and opt-out handling
- [product-recommendation-agent](skills/ai-agents/product-recommendation-agent/SKILL.md) — Recommend from verified catalog and stock records
- [quotation-generator](skills/ai-agents/quotation-generator/SKILL.md) — Calculate line items, taxes and delivery using supplied prices; flag missing data; require approval before sending.
- [refund-support-agent](skills/ai-agents/refund-support-agent/SKILL.md) — Explain approved refund policy and escalate exceptions
- [retell-integration-plan](skills/ai-agents/retell-integration-plan/SKILL.md) — Map official voice platform interfaces and test dependencies
- [sip-trunk-review](skills/ai-agents/sip-trunk-review/SKILL.md) — Document authorized SIP configuration and interoperability checks
- [twilio-voice-plan](skills/ai-agents/twilio-voice-plan/SKILL.md) — Map approved telephony routing, consent and test calls
- [voice-agent-design](skills/ai-agents/voice-agent-design/SKILL.md) — Define greeting, intent routing, escalation and test conversations.
- [voice-agent-latency](skills/ai-agents/voice-agent-latency/SKILL.md) — Identify latency measurement points and optimization tradeoffs
- [voice-agent-multilingual](skills/ai-agents/voice-agent-multilingual/SKILL.md) — Define language detection, switching and fallback behavior
- [voice-agent-transcript-review](skills/ai-agents/voice-agent-transcript-review/SKILL.md) — Evaluate authorized transcripts against behavior criteria
- [voice-prompt-review](skills/ai-agents/voice-prompt-review/SKILL.md) — Check agent prompts for clarity, grounding and safe fallbacks
- [whatsapp-agent](skills/ai-agents/whatsapp-agent/SKILL.md) — Design consent-aware messaging, templates and handoff rules.

## automation

- [automation-cost-review](skills/automation/automation-cost-review/SKILL.md) — Estimate execution and API usage from documented assumptions
- [calendar-workflow-design](skills/automation/calendar-workflow-design/SKILL.md) — Check availability and confirmation states
- [claude-in-chrome-assistant](skills/automation/claude-in-chrome-assistant/SKILL.md) — Use Claude in Chrome for browser tasks on an authorized site and session.
- [data-pipeline-planner](skills/automation/data-pipeline-planner/SKILL.md) — Define input schema, transformations, quality checks and lineage.
- [document-generation](skills/automation/document-generation/SKILL.md) — Map approved structured inputs to templates and review
- [document-processing](skills/automation/document-processing/SKILL.md) — Extract structured fields with provenance and human review for uncertain values.
- [email-workflow-design](skills/automation/email-workflow-design/SKILL.md) — Plan consent, draft review and delivery error handling
- [etl-reconciliation](skills/automation/etl-reconciliation/SKILL.md) — Compare source and target counts and control totals
- [event-driven-workflow](skills/automation/event-driven-workflow/SKILL.md) — Define event schema, delivery guarantees and replay behavior
- [file-ingestion-pipeline](skills/automation/file-ingestion-pipeline/SKILL.md) — Check file metadata, deduplication and integrity
- [git-branch-policy](skills/automation/git-branch-policy/SKILL.md) — Define review requirements and safe merge practices
- [github-actions-security](skills/automation/github-actions-security/SKILL.md) — Review workflow permissions and untrusted input handling
- [github-ci-builder](skills/automation/github-ci-builder/SKILL.md) — Design least-privilege CI with pinned dependencies and test stages.
- [github-release-workflow](skills/automation/github-release-workflow/SKILL.md) — Plan versioning, checksums and release artifacts
- [google-drive-archivist](skills/automation/google-drive-archivist/SKILL.md) — Find, organize and update Google Drive files through a connected Drive integration.
- [mcp-authentication-review](skills/automation/mcp-authentication-review/SKILL.md) — Review supported authentication and scope handling
- [mcp-prompt-design](skills/automation/mcp-prompt-design/SKILL.md) — Create reusable prompts with explicit input contracts
- [mcp-resource-design](skills/automation/mcp-resource-design/SKILL.md) — Define read-only resource identifiers and access checks
- [mcp-server-builder](skills/automation/mcp-server-builder/SKILL.md) — Define typed tools, permissions, input validation, safe errors and integration tests; keep secrets outside code.
- [mcp-server-test-plan](skills/automation/mcp-server-test-plan/SKILL.md) — Test tool schemas, failures and permission boundaries
- [mcp-tool-discovery](skills/automation/mcp-tool-discovery/SKILL.md) — Inventory available tools and document permission requirements
- [n8n-approval-workflow](skills/automation/n8n-approval-workflow/SKILL.md) — Insert human review before consequential external actions
- [n8n-credential-plan](skills/automation/n8n-credential-plan/SKILL.md) — Map credential types and least-privilege scopes
- [n8n-error-handler](skills/automation/n8n-error-handler/SKILL.md) — Design error workflows, retries and redacted notifications
- [n8n-schedule-workflow](skills/automation/n8n-schedule-workflow/SKILL.md) — Plan time zones, cadence and duplicate execution protection
- [n8n-subworkflow-design](skills/automation/n8n-subworkflow-design/SKILL.md) — Define reusable workflow inputs, outputs and error contracts
- [n8n-webhook-workflow](skills/automation/n8n-webhook-workflow/SKILL.md) — Design authenticated triggers and idempotent processing
- [n8n-workflow-builder](skills/automation/n8n-workflow-builder/SKILL.md) — Map trigger, nodes, credentials, retries and error handling; test with mock data before activation.
- [ocr-review](skills/automation/ocr-review/SKILL.md) — Flag uncertain extracted fields for human verification
- [pdf-processing-plan](skills/automation/pdf-processing-plan/SKILL.md) — Design extraction and page verification with provenance
- [spreadsheet-automation](skills/automation/spreadsheet-automation/SKILL.md) — Define range boundaries, validation and formula preservation
- [webhook-validator](skills/automation/webhook-validator/SKILL.md) — Check signatures, replay protection, payload schema and idempotency.
- [workflow-monitoring](skills/automation/workflow-monitoring/SKILL.md) — Define execution metrics, retry limits, dead-letter handling and alert thresholds.
- [workflow-version-control](skills/automation/workflow-version-control/SKILL.md) — Track exports, versions and regression tests
- [zapier-integrations-lead](skills/automation/zapier-integrations-lead/SKILL.md) — Design, test or invoke approved Zapier workflows and supported app actions.

## automotive-engineering

- [automotive-quality-plan](skills/automotive-engineering/automotive-quality-plan/SKILL.md) — Define inspection checkpoints and traceability requirements
- [battery-pack-concept](skills/automotive-engineering/battery-pack-concept/SKILL.md) — Review capacity, thermal and safety requirements at concept level
- [electric-powertrain-concept](skills/automotive-engineering/electric-powertrain-concept/SKILL.md) — Compare motor, inverter and battery packaging assumptions
- [hybrid-powertrain-concept](skills/automotive-engineering/hybrid-powertrain-concept/SKILL.md) — Compare architecture tradeoffs and engineering validation needs
- [maglev-cryogenic-concept](skills/automotive-engineering/maglev-cryogenic-concept/SKILL.md) — Review cooling requirements and specialist safety dependencies
- [maglev-power-budget](skills/automotive-engineering/maglev-power-budget/SKILL.md) — Model indicative loads and energy assumptions with units
- [maglev-simulation](skills/automotive-engineering/maglev-simulation/SKILL.md) — Define physical assumptions, units and boundary conditions; check numerical stability and validate against reference data.
- [maglev-track-concept](skills/automotive-engineering/maglev-track-concept/SKILL.md) — Map alignment, guideway and engineering validation needs
- [motorsport-team-budget](skills/automotive-engineering/motorsport-team-budget/SKILL.md) — Model staffing, equipment, travel and contingency assumptions
- [race-track-concept](skills/automotive-engineering/race-track-concept/SKILL.md) — Draft conceptual layout and safety review requirements; do not claim homologation.
- [race-vehicle-telemetry](skills/automotive-engineering/race-vehicle-telemetry/SKILL.md) — Define sensor data, units and analysis checks
- [supercar-designer](skills/automotive-engineering/supercar-designer/SKILL.md) — Define requirements and packaging constraints; produce concept tradeoffs; flag unvalidated engineering claims.
- [vehicle-aerodynamics](skills/automotive-engineering/vehicle-aerodynamics/SKILL.md) — Define drag and downforce hypotheses and simulation checks
- [vehicle-braking-concept](skills/automotive-engineering/vehicle-braking-concept/SKILL.md) — Document braking performance targets and safety validation
- [vehicle-exterior-design](skills/automotive-engineering/vehicle-exterior-design/SKILL.md) — Develop concept proportions and consistent visual references
- [vehicle-homologation-research](skills/automotive-engineering/vehicle-homologation-research/SKILL.md) — Summarize current official approval requirements
- [vehicle-interior-design](skills/automotive-engineering/vehicle-interior-design/SKILL.md) — Review ergonomics, controls and realistic component placement
- [vehicle-manufacturing-plan](skills/automotive-engineering/vehicle-manufacturing-plan/SKILL.md) — Map prototype and production process dependencies
- [vehicle-materials-review](skills/automotive-engineering/vehicle-materials-review/SKILL.md) — Compare material properties, manufacturing and cost assumptions
- [vehicle-packaging](skills/automotive-engineering/vehicle-packaging/SKILL.md) — Document component envelopes, ergonomics and clearance constraints.
- [vehicle-simulation-review](skills/automotive-engineering/vehicle-simulation-review/SKILL.md) — Review model assumptions, boundary conditions and validation
- [vehicle-supplier-research](skills/automotive-engineering/vehicle-supplier-research/SKILL.md) — Compare verified supplier capabilities and qualification needs
- [vehicle-suspension-concept](skills/automotive-engineering/vehicle-suspension-concept/SKILL.md) — Compare geometry objectives and test requirements
- [vehicle-thermal-management](skills/automotive-engineering/vehicle-thermal-management/SKILL.md) — Map cooling loads and validation requirements

## banking-finance

- [ach-reconciliation](skills/banking-finance/ach-reconciliation/SKILL.md) — Match authorized ACH batches, returns and ledger entries
- [aml-case-summary](skills/banking-finance/aml-case-summary/SKILL.md) — Summarize supplied alerts and evidence for qualified human review
- [bank-api-webhooks](skills/banking-finance/bank-api-webhooks/SKILL.md) — Validate signature, replay protection and payment event mapping
- [bank-license-research](skills/banking-finance/bank-license-research/SKILL.md) — Compare dated licensing requirements from official authorities
- [bank-statement-parser](skills/banking-finance/bank-statement-parser/SKILL.md) — Map supplied camt or CSV statement fields to normalized ledger entries.
- [banking-sandbox-plan](skills/banking-finance/banking-sandbox-plan/SKILL.md) — Design synthetic transactions and isolated test credentials
- [beneficial-ownership-review](skills/banking-finance/beneficial-ownership-review/SKILL.md) — Map verified corporate ownership and unresolved evidence
- [bic-checker](skills/banking-finance/bic-checker/SKILL.md) — Check BIC syntax and verify directory entries from authorized sources
- [camt029-review](skills/banking-finance/camt029-review/SKILL.md) — Interpret investigation resolution and outstanding actions
- [camt052-parser](skills/banking-finance/camt052-parser/SKILL.md) — Normalize intraday account reports and balance types
- [camt053-parser](skills/banking-finance/camt053-parser/SKILL.md) — Normalize booked statement entries with references and balances
- [camt054-parser](skills/banking-finance/camt054-parser/SKILL.md) — Match debit and credit notifications to ledger records
- [camt056-review](skills/banking-finance/camt056-review/SKILL.md) — Review cancellation request references and reason codes
- [card-chargeback-review](skills/banking-finance/card-chargeback-review/SKILL.md) — Organize dispute evidence against scheme deadlines
- [cash-flow-forecast](skills/banking-finance/cash-flow-forecast/SKILL.md) — Forecast liquidity with dated assumptions and scenario ranges
- [chaps-integration](skills/banking-finance/chaps-integration/SKILL.md) — Document applicable service rules, cutoffs and testing prerequisites
- [correspondent-bank-review](skills/banking-finance/correspondent-bank-review/SKILL.md) — Map approved correspondent relationships and fees using verified records
- [credit-risk-model-review](skills/banking-finance/credit-risk-model-review/SKILL.md) — Document model assumptions, fairness and validation limitations
- [cross-border-fee-review](skills/banking-finance/cross-border-fee-review/SKILL.md) — Compare disclosed transfer fees and FX spreads
- [debt-collection-workflow](skills/banking-finance/debt-collection-workflow/SKILL.md) — Design lawful notices, dispute handling and authorized escalation
- [ebics-integration](skills/banking-finance/ebics-integration/SKILL.md) — Plan authorized EBICS client onboarding, certificate exchange and test order types.
- [escrow-account-review](skills/banking-finance/escrow-account-review/SKILL.md) — Map contractual release conditions and independent approvals
- [fedwire-review](skills/banking-finance/fedwire-review/SKILL.md) — Review authorized wire data against current operator guidance
- [iban-checker](skills/banking-finance/iban-checker/SKILL.md) — Validate IBAN checksum and country length without inferring ownership
- [insurance-review](skills/banking-finance/insurance-review/SKILL.md) — Compare policy exclusions, limits, premiums and claims conditions.
- [iso20022-validator](skills/banking-finance/iso20022-validator/SKILL.md) — Validate XML against the supplied official message XSD; distinguish schema errors from business-rule errors; report paths and codes.
- [iso20022-version-map](skills/banking-finance/iso20022-version-map/SKILL.md) — Compare supplied message versions and schema differences
- [kyc-document-review](skills/banking-finance/kyc-document-review/SKILL.md) — Check completeness of authorized customer documents without deciding identity solely from AI
- [liquidity-monitor](skills/banking-finance/liquidity-monitor/SKILL.md) — Summarize available balances by currency and forecast shortfalls from authorized records.
- [loan-underwriting](skills/banking-finance/loan-underwriting/SKILL.md) — Document affordability, repayment assumptions and fair-lending review without automated final decisions.
- [merchant-settlement](skills/banking-finance/merchant-settlement/SKILL.md) — Reconcile card settlement batches and processing fees
- [nostro-reconciliation](skills/banking-finance/nostro-reconciliation/SKILL.md) — Reconcile correspondent balances and outstanding postings
- [open-banking-planner](skills/banking-finance/open-banking-planner/SKILL.md) — Design consent-based account information integration
- [pacs002-review](skills/banking-finance/pacs002-review/SKILL.md) — Interpret supplied payment status codes and rejection reasons
- [pacs004-review](skills/banking-finance/pacs004-review/SKILL.md) — Review payment return references and amount consistency
- [pacs008-review](skills/banking-finance/pacs008-review/SKILL.md) — Check supplied customer credit transfer XML against the applicable schema and bank implementation guide.
- [pacs009-review](skills/banking-finance/pacs009-review/SKILL.md) — Review financial institution transfer fields, settlement method and correspondent references.
- [pacs028-review](skills/banking-finance/pacs028-review/SKILL.md) — Review payment status request identifiers and scope
- [pain001-review](skills/banking-finance/pain001-review/SKILL.md) — Validate customer payment initiation structure and batch totals
- [pain002-review](skills/banking-finance/pain002-review/SKILL.md) — Interpret payment initiation status and transaction exceptions
- [pain008-review](skills/banking-finance/pain008-review/SKILL.md) — Review direct debit mandate references and collection dates
- [payment-audit-trail](skills/banking-finance/payment-audit-trail/SKILL.md) — Design immutable event records and independent review controls
- [payment-gateway-review](skills/banking-finance/payment-gateway-review/SKILL.md) — Compare official onboarding, settlement and chargeback rules
- [payment-idempotency](skills/banking-finance/payment-idempotency/SKILL.md) — Design duplicate prevention using stable payment identifiers
- [payment-investigation](skills/banking-finance/payment-investigation/SKILL.md) — Collect trace identifiers and reconcile authorized bank responses
- [payment-reconciliation](skills/banking-finance/payment-reconciliation/SKILL.md) — Match ledger and bank records using currency, amount, reference and date; flag duplicates and unmatched items.
- [remittance-compliance](skills/banking-finance/remittance-compliance/SKILL.md) — Document corridor, licensing, sanctions and reporting requirements using dated official sources.
- [sanctions-screening-design](skills/banking-finance/sanctions-screening-design/SKILL.md) — Design compliant screening and human escalation without bypasses
- [sepa-credit-transfer](skills/banking-finance/sepa-credit-transfer/SKILL.md) — Review applicable scheme rules and test payment data
- [sepa-direct-debit](skills/banking-finance/sepa-direct-debit/SKILL.md) — Review mandate handling and collection return procedures
- [swift-message-analyzer](skills/banking-finance/swift-message-analyzer/SKILL.md) — Identify message type and field structure; redact account identifiers; check supplied bank rules; never infer settlement from a message.
- [swift-mt103](skills/banking-finance/swift-mt103/SKILL.md) — Review customer transfer fields against the supplied message guide
- [swift-mt199](skills/banking-finance/swift-mt199/SKILL.md) — Classify free-format messages and flag ambiguous requests
- [swift-mt202](skills/banking-finance/swift-mt202/SKILL.md) — Review financial institution transfer fields and cover-payment context
- [swift-mt299](skills/banking-finance/swift-mt299/SKILL.md) — Review bank-to-bank free-format messages without treating them as proof of settlement
- [swift-mt940](skills/banking-finance/swift-mt940/SKILL.md) — Normalize statement balances and transactions from authorized extracts
- [swift-mt942](skills/banking-finance/swift-mt942/SKILL.md) — Reconcile interim transaction reports against booking records
- [transaction-monitoring](skills/banking-finance/transaction-monitoring/SKILL.md) — Design risk indicators and alert review using synthetic data
- [treasury-reporting](skills/banking-finance/treasury-reporting/SKILL.md) — Aggregate cash positions, maturities and currency exposures with source reconciliation.
- [uetr-tracking](skills/banking-finance/uetr-tracking/SKILL.md) — Validate UUID format and reconcile authorized tracking responses; never fabricate payment status.
- [uk-faster-payments](skills/banking-finance/uk-faster-payments/SKILL.md) — Map authorized provider onboarding and payment status handling
- [vostro-reconciliation](skills/banking-finance/vostro-reconciliation/SKILL.md) — Review reciprocal account postings and reconcile exceptions
- [working-capital-review](skills/banking-finance/working-capital-review/SKILL.md) — Analyze receivables, inventory and payables using reconciled balances

## blockchain-crypto

- [binance-api-planner](skills/blockchain-crypto/binance-api-planner/SKILL.md) — Map official exchange endpoints, regional eligibility and API permission controls.
- [bitcoin-address-check](skills/blockchain-crypto/bitcoin-address-check/SKILL.md) — Check address encoding and network using established libraries
- [blockchain-reconciliation](skills/blockchain-crypto/blockchain-reconciliation/SKILL.md) — Match confirmed on-chain transactions to ledger records and account for fees and reorgs.
- [crypto-deposit-reconciliation](skills/blockchain-crypto/crypto-deposit-reconciliation/SKILL.md) — Match deposits by transaction ID, confirmations and amount
- [crypto-exchange-integration](skills/blockchain-crypto/crypto-exchange-integration/SKILL.md) — Design sandbox integration with official exchange APIs, least privilege, idempotency and withdrawal approval.
- [crypto-incident-response](skills/blockchain-crypto/crypto-incident-response/SKILL.md) — Plan authorized containment, reporting and evidence preservation
- [crypto-liquidity-review](skills/blockchain-crypto/crypto-liquidity-review/SKILL.md) — Compare market depth and slippage using dated evidence
- [crypto-portfolio-report](skills/blockchain-crypto/crypto-portfolio-report/SKILL.md) — Calculate holdings, valuations and exposures from authorized data
- [crypto-risk-review](skills/blockchain-crypto/crypto-risk-review/SKILL.md) — Assess custody, counterparty, network and operational risks; distinguish evidence from speculation.
- [crypto-tax-records](skills/blockchain-crypto/crypto-tax-records/SKILL.md) — Normalize transaction history for professional tax review
- [crypto-withdrawal-review](skills/blockchain-crypto/crypto-withdrawal-review/SKILL.md) — Review destination network and approval prerequisites in a sandbox
- [custody-provider-review](skills/blockchain-crypto/custody-provider-review/SKILL.md) — Compare custody controls, licensing evidence and recovery procedures
- [defi-protocol-review](skills/blockchain-crypto/defi-protocol-review/SKILL.md) — Review documented protocol risks and audit evidence without promising returns
- [ethereum-address-check](skills/blockchain-crypto/ethereum-address-check/SKILL.md) — Check address format and checksum without asserting ownership
- [evm-event-indexer](skills/blockchain-crypto/evm-event-indexer/SKILL.md) — Design event ingestion with reorg handling and deduplication
- [exchange-order-reconciliation](skills/blockchain-crypto/exchange-order-reconciliation/SKILL.md) — Match orders, fills, fees and ledger movements
- [exchange-rate-limit-plan](skills/blockchain-crypto/exchange-rate-limit-plan/SKILL.md) — Design retries and request quotas using official endpoint limits
- [exchange-webhook-review](skills/blockchain-crypto/exchange-webhook-review/SKILL.md) — Verify webhook authentication and duplicate event handling
- [fiat-offramp-review](skills/blockchain-crypto/fiat-offramp-review/SKILL.md) — Review redemption, banking routes and fee disclosures
- [fiat-onramp-review](skills/blockchain-crypto/fiat-onramp-review/SKILL.md) — Compare licensed providers, onboarding and settlement conditions
- [fx-conversion](skills/blockchain-crypto/fx-conversion/SKILL.md) — Calculate indicative conversion from timestamped rates, fees and spread; distinguish quotes from execution.
- [hardware-wallet-policy](skills/blockchain-crypto/hardware-wallet-policy/SKILL.md) — Document custody setup, backup and independent authorization without requesting seeds
- [kraken-api-planner](skills/blockchain-crypto/kraken-api-planner/SKILL.md) — Map official account and trading endpoints, scoped credentials and sandbox or mock tests.
- [multisig-governance](skills/blockchain-crypto/multisig-governance/SKILL.md) — Design signer separation and documented approval policies
- [onchain-proof-review](skills/blockchain-crypto/onchain-proof-review/SKILL.md) — Distinguish public transaction inclusion from legal ownership or settlement
- [smart-contract-review](skills/blockchain-crypto/smart-contract-review/SKILL.md) — Review supplied contracts for access controls and testing gaps
- [smart-contract-test-plan](skills/blockchain-crypto/smart-contract-test-plan/SKILL.md) — Specify local or testnet unit and invariant tests
- [solana-address-check](skills/blockchain-crypto/solana-address-check/SKILL.md) — Check public key encoding and distinguish token accounts
- [stablecoin-risk-review](skills/blockchain-crypto/stablecoin-risk-review/SKILL.md) — Review issuer disclosures, redemption conditions and network risk
- [token-contract-verification](skills/blockchain-crypto/token-contract-verification/SKILL.md) — Compare published contract addresses with verified issuer sources
- [travel-rule-review](skills/blockchain-crypto/travel-rule-review/SKILL.md) — Document applicable transfer information requirements from official sources
- [tron-address-check](skills/blockchain-crypto/tron-address-check/SKILL.md) — Validate address encoding and network using trusted libraries
- [tron-fee-estimator](skills/blockchain-crypto/tron-fee-estimator/SKILL.md) — Estimate energy and bandwidth costs from dated network data
- [tron-usdt-integration](skills/blockchain-crypto/tron-usdt-integration/SKILL.md) — Verify token contract and network from official sources; design sandbox deposit and withdrawal reconciliation.
- [wallet-risk-policy](skills/blockchain-crypto/wallet-risk-policy/SKILL.md) — Design address allowlists, limits and independent approvals
- [wallet-validator](skills/blockchain-crypto/wallet-validator/SKILL.md) — Check network-specific address encoding using trusted libraries; distinguish syntax from ownership; never request seed phrases.
- [xrpl-integration](skills/blockchain-crypto/xrpl-integration/SKILL.md) — Plan testnet payments, destination tags, reserve handling and transaction verification.
- [xrpl-payment-review](skills/blockchain-crypto/xrpl-payment-review/SKILL.md) — Review destination tags, transaction result and ledger confirmation
- [xrpl-trustline-review](skills/blockchain-crypto/xrpl-trustline-review/SKILL.md) — Review issuer and trustline configuration in testnet

## business-management

- [accounts-payable-review](skills/business-management/accounts-payable-review/SKILL.md) — Match invoices, purchase orders and receipts
- [accounts-receivable-review](skills/business-management/accounts-receivable-review/SKILL.md) — Analyze outstanding invoices, aging and disputes
- [budget-variance-analysis](skills/business-management/budget-variance-analysis/SKILL.md) — Compare actuals against approved budget and explain exceptions
- [business-continuity](skills/business-management/business-continuity/SKILL.md) — Define critical processes and recovery dependencies
- [business-plan-review](skills/business-management/business-plan-review/SKILL.md) — Review assumptions, market evidence and operating model
- [cash-management-policy](skills/business-management/cash-management-policy/SKILL.md) — Define cash controls, approval thresholds and reconciliations
- [company-formation-research](skills/business-management/company-formation-research/SKILL.md) — Compare official registration requirements and costs
- [contract-review-summary](skills/business-management/contract-review-summary/SKILL.md) — Summarize supplied terms and flag issues for legal review
- [crm-data-quality](skills/business-management/crm-data-quality/SKILL.md) — Review duplicate contacts and data completeness
- [crm-workflow](skills/business-management/crm-workflow/SKILL.md) — Define lead stages, deduplication, consent and handoff.
- [customer-feedback-review](skills/business-management/customer-feedback-review/SKILL.md) — Summarize genuine feedback and unresolved issues
- [customer-segmentation](skills/business-management/customer-segmentation/SKILL.md) — Group authorized business data using transparent criteria
- [delivery-route-planning](skills/business-management/delivery-route-planning/SKILL.md) — Plan routes using verified constraints and travel data
- [executive-dashboard](skills/business-management/executive-dashboard/SKILL.md) — Define metrics, sources and update cadence
- [expense-policy-review](skills/business-management/expense-policy-review/SKILL.md) — Review approval, documentation and reimbursement rules
- [financial-model-review](skills/business-management/financial-model-review/SKILL.md) — Check formulas, scenarios and source consistency
- [financial-reporting](skills/business-management/financial-reporting/SKILL.md) — Reconcile source totals, document assumptions, distinguish actuals from projections and require review.
- [google-calendar-diary-keeper](skills/business-management/google-calendar-diary-keeper/SKILL.md) — Check availability and manage Google Calendar events using the specified calendar and time zone.
- [granola-note-taker](skills/business-management/granola-note-taker/SKILL.md) — Turn accessible Granola meeting notes into an evidence-based brief and action list.
- [hotel-procurement](skills/business-management/hotel-procurement/SKILL.md) — Compare verified group accommodation terms
- [insurance-claims-review](skills/business-management/insurance-claims-review/SKILL.md) — Organize genuine claim records and policy requirements
- [inventory-management](skills/business-management/inventory-management/SKILL.md) — Reconcile stock movements, reorder levels and discrepancies.
- [investment-scenario-review](skills/business-management/investment-scenario-review/SKILL.md) — Model illustrative return scenarios and disclose uncertainty
- [invoice-validation](skills/business-management/invoice-validation/SKILL.md) — Check invoice fields, tax assumptions and duplicate risks
- [market-entry-review](skills/business-management/market-entry-review/SKILL.md) — Compare jurisdictions using dated market and regulatory evidence
- [meeting-minutes](skills/business-management/meeting-minutes/SKILL.md) — Summarize supplied notes, decisions and assigned actions
- [notion-chief-of-staff](skills/business-management/notion-chief-of-staff/SKILL.md) — Prepare and maintain Notion briefs, project pages and workspace databases.
- [procurement-review](skills/business-management/procurement-review/SKILL.md) — Compare supplier quotes with scope, terms and delivery risk.
- [project-delivery-plan](skills/business-management/project-delivery-plan/SKILL.md) — Map milestones, dependencies and acceptance criteria
- [project-manager](skills/business-management/project-manager/SKILL.md) — Track deliverables, owners, dependencies, risks and decisions; distinguish confirmed facts from assumptions.
- [project-risk-register](skills/business-management/project-risk-register/SKILL.md) — Record risks, owners, mitigation and review dates
- [rfp-generator](skills/business-management/rfp-generator/SKILL.md) — Draft evaluation criteria and supplier response requirements
- [sales-pipeline-review](skills/business-management/sales-pipeline-review/SKILL.md) — Analyze opportunity stages and evidenced forecasts
- [supplier-onboarding](skills/business-management/supplier-onboarding/SKILL.md) — Collect authorized supplier evidence and compliance prerequisites
- [supplier-research](skills/business-management/supplier-research/SKILL.md) — Compare verified suppliers, capabilities, pricing dates and sources; mark unknowns.
- [tax-planning-research](skills/business-management/tax-planning-research/SKILL.md) — Summarize official rules for qualified adviser review
- [travel-expense-review](skills/business-management/travel-expense-review/SKILL.md) — Check documented expenses against policy
- [travel-planner](skills/business-management/travel-planner/SKILL.md) — Build itineraries from verified schedules, requirements and budget constraints.
- [vendor-risk-review](skills/business-management/vendor-risk-review/SKILL.md) — Assess supplier dependency, security and continuity evidence
- [warehouse-operations](skills/business-management/warehouse-operations/SKILL.md) — Map stock receiving, picking and reconciliation procedures

## cinema-production

- [action-sequence-planner](skills/cinema-production/action-sequence-planner/SKILL.md) — Plan fictional action coverage with professional stunt safety review
- [adr-planning](skills/cinema-production/adr-planning/SKILL.md) — Identify replacement dialogue cues and recording requirements
- [animatic-planner](skills/cinema-production/animatic-planner/SKILL.md) — Organize storyboard timing, temporary audio and transitions
- [camera-blocking](skills/cinema-production/camera-blocking/SKILL.md) — Plan actor positions, camera coverage and continuity
- [casting-continuity](skills/cinema-production/casting-continuity/SKILL.md) — Track approved role appearance and casting decisions
- [casting-planner](skills/cinema-production/casting-planner/SKILL.md) — Create fictional role briefs and compare casting suitability without claiming availability.
- [character-biography](skills/cinema-production/character-biography/SKILL.md) — Develop fictional character history and motivations
- [character-continuity](skills/cinema-production/character-continuity/SKILL.md) — Use authorized references; preserve face, body, wardrobe and anatomy; check object placement and scene continuity.
- [color-grading](skills/cinema-production/color-grading/SKILL.md) — Define reference looks, shot matching and delivery color space.
- [costume-continuity](skills/cinema-production/costume-continuity/SKILL.md) — Track costume states across scenes and story chronology
- [creature-design](skills/cinema-production/creature-design/SKILL.md) — Create fictional creature briefs and visual consistency checks
- [crowd-scene-planner](skills/cinema-production/crowd-scene-planner/SKILL.md) — Plan extras, blocking and continuity logistics
- [daily-production-report](skills/cinema-production/daily-production-report/SKILL.md) — Summarize completed scenes, delays and production risks
- [dcp-delivery-plan](skills/cinema-production/dcp-delivery-plan/SKILL.md) — Review applicable cinema delivery requirements with specialist verification
- [dialogue-editing](skills/cinema-production/dialogue-editing/SKILL.md) — Plan dialogue cleanup and synchronization review
- [dialogue-polish](skills/cinema-production/dialogue-polish/SKILL.md) — Improve voice, subtext and pacing while preserving plot intent
- [editorial-continuity](skills/cinema-production/editorial-continuity/SKILL.md) — Check screen direction, eyelines and time continuity
- [elevenlabs-voice-artist](skills/cinema-production/elevenlabs-voice-artist/SKILL.md) — Generate and quality-check a voiceover with ElevenLabs.
- [feature-film-outline](skills/cinema-production/feature-film-outline/SKILL.md) — Develop act structure and turning points for a feature screenplay
- [festival-submission](skills/cinema-production/festival-submission/SKILL.md) — Track verified eligibility, deadlines and submission materials
- [ffmpeg-video-editor](skills/cinema-production/ffmpeg-video-editor/SKILL.md) — Trim, join and transcode media with FFmpeg and verify the exported streams.
- [film-budget](skills/cinema-production/film-budget/SKILL.md) — Build line-item production estimates with contingency and assumptions.
- [film-delivery-qc](skills/cinema-production/film-delivery-qc/SKILL.md) — Check frame rate, resolution, audio layout, captions and delivery requirements.
- [film-financing-model](skills/cinema-production/film-financing-model/SKILL.md) — Model funding sources, costs and recoupment assumptions
- [film-marketing-plan](skills/cinema-production/film-marketing-plan/SKILL.md) — Plan audience positioning and approved promotional assets
- [film-music-supervision](skills/cinema-production/film-music-supervision/SKILL.md) — Track score cues, temp music and rights clearance
- [film-poster-direction](skills/cinema-production/film-poster-direction/SKILL.md) — Develop poster hierarchy and approved artwork references
- [film-production-director](skills/cinema-production/film-production-director/SKILL.md) — Break script into scenes, shots, production dependencies and continuity checks; track budget assumptions.
- [film-rights-clearance](skills/cinema-production/film-rights-clearance/SKILL.md) — Track music, footage, talent and location permission requirements
- [foley-planning](skills/cinema-production/foley-planning/SKILL.md) — Create scene-specific Foley cue lists
- [gemini-video-analyst](skills/cinema-production/gemini-video-analyst/SKILL.md) — Analyze video with Gemini and report timestamped evidence.
- [higgsfield-b-roll-director](skills/cinema-production/higgsfield-b-roll-director/SKILL.md) — Generate B-roll shots with Higgsfield using a shot brief and approved references.
- [hyperframes-motion-builder](skills/cinema-production/hyperframes-motion-builder/SKILL.md) — Build and render HTML motion graphics with HyperFrames.
- [lighting-plan](skills/cinema-production/lighting-plan/SKILL.md) — Develop scene lighting intent and equipment assumptions
- [location-scouting](skills/cinema-production/location-scouting/SKILL.md) — Compare location requirements and verified production restrictions
- [previsualization](skills/cinema-production/previsualization/SKILL.md) — Translate scene action into timed rough visual coverage
- [production-design](skills/cinema-production/production-design/SKILL.md) — Define visual world, materials and period consistency
- [production-scheduler](skills/cinema-production/production-scheduler/SKILL.md) — Group scenes by location, cast and equipment constraints.
- [prop-continuity](skills/cinema-production/prop-continuity/SKILL.md) — Track prop placement, ownership and scene changes
- [remotion-video-engineer](skills/cinema-production/remotion-video-engineer/SKILL.md) — Build and render reproducible React video compositions with Remotion.
- [scene-rewrite](skills/cinema-production/scene-rewrite/SKILL.md) — Revise a scene against specified story objectives and constraints
- [score-brief](skills/cinema-production/score-brief/SKILL.md) — Specify emotional arc, instrumentation and timing for original score
- [screenplay-generator](skills/cinema-production/screenplay-generator/SKILL.md) — Develop beat sheet, scene objectives, dialogue and revision log; check character arcs and runtime assumptions.
- [script-breakdown](skills/cinema-production/script-breakdown/SKILL.md) — Tag cast, props, costumes, locations and special requirements
- [script-coverage](skills/cinema-production/script-coverage/SKILL.md) — Summarize screenplay strengths, risks and revision priorities
- [season-story-arc](skills/cinema-production/season-story-arc/SKILL.md) — Track seasonal character changes and unresolved storylines
- [series-bible](skills/cinema-production/series-bible/SKILL.md) — Organize premise, character rules, settings and continuity
- [shot-list-generator](skills/cinema-production/shot-list-generator/SKILL.md) — Specify coverage, lens intent, movement and scene dependencies.
- [sound-design](skills/cinema-production/sound-design/SKILL.md) — Map ambience, Foley, dialogue and effects to scene timecodes.
- [storyboard-planner](skills/cinema-production/storyboard-planner/SKILL.md) — Convert scenes into numbered shots with framing, action and continuity notes.
- [streaming-delivery-plan](skills/cinema-production/streaming-delivery-plan/SKILL.md) — Map platform-specific technical requirements from current official guidance
- [stunt-safety-review](skills/cinema-production/stunt-safety-review/SKILL.md) — Identify production safety dependencies and qualified supervision
- [subtitle-localization](skills/cinema-production/subtitle-localization/SKILL.md) — Prepare timestamped subtitles and translation QC.
- [teaser-edit-plan](skills/cinema-production/teaser-edit-plan/SKILL.md) — Design concise teaser pacing without revealing major plot points
- [trailer-edit-plan](skills/cinema-production/trailer-edit-plan/SKILL.md) — Build trailer structure with timed beats and approved footage
- [tv-episode-outline](skills/cinema-production/tv-episode-outline/SKILL.md) — Develop episode beats, A and B stories and ending hooks
- [virtual-production](skills/cinema-production/virtual-production/SKILL.md) — Plan LED stage assets, tracking and color calibration
- [visual-effects-planner](skills/cinema-production/visual-effects-planner/SKILL.md) — Specify VFX plates, tracking, compositing and review checkpoints.
- [whisper-transcriber](skills/cinema-production/whisper-transcriber/SKILL.md) — Transcribe recordings with Whisper and deliver usable text or subtitles.
- [writers-room-review](skills/cinema-production/writers-room-review/SKILL.md) — Compare episode outlines, continuity and open decisions

## communications

- [caveman-concise-mode](skills/communications/caveman-concise-mode/SKILL.md) — Apply concise response mode while retaining required information and exact commands.
- [customer-consent-register](skills/communications/customer-consent-register/SKILL.md) — Track communication consent, source, scope and withdrawal events.
- [email-template-builder](skills/communications/email-template-builder/SKILL.md) — Draft approved email templates with accessible markup and explicit variable mappings.
- [gmail-inbox-manager](skills/communications/gmail-inbox-manager/SKILL.md) — Triage Gmail threads and draft or send authorized replies.
- [multichannel-notification-router](skills/communications/multichannel-notification-router/SKILL.md) — Select authorized channels based on preferences, urgency and delivery status.
- [slack-team-messenger](skills/communications/slack-team-messenger/SKILL.md) — Draft or post authorized team updates in Slack.
- [sms-notification-design](skills/communications/sms-notification-design/SKILL.md) — Plan opt-in messaging, provider limits and delivery receipts.
- [support-ticket-integration](skills/communications/support-ticket-integration/SKILL.md) — Map approved ticket APIs, status transitions and escalation rules.
- [translation-quality-review](skills/communications/translation-quality-review/SKILL.md) — Compare source and target texts for terminology, omissions and numerical accuracy.

## cybersecurity

- [access-review](skills/cybersecurity/access-review/SKILL.md) — Review authorized account permissions and separation of duties
- [api-key-rotation](skills/cybersecurity/api-key-rotation/SKILL.md) — Design scoped credential rotation and rollback without exposing secrets
- [backup-security](skills/cybersecurity/backup-security/SKILL.md) — Review encryption, access, immutability and restore verification
- [certificate-validator](skills/cybersecurity/certificate-validator/SKILL.md) — Inspect certificate chain, hostname, expiration and trust using standard tools; never expose private keys.
- [cloud-security-review](skills/cybersecurity/cloud-security-review/SKILL.md) — Review resource exposure, identity and logging using approved access
- [container-security](skills/cybersecurity/container-security/SKILL.md) — Review image provenance, privileges and vulnerability reports
- [data-classification](skills/cybersecurity/data-classification/SKILL.md) — Define sensitivity labels and handling rules
- [data-retention-policy](skills/cybersecurity/data-retention-policy/SKILL.md) — Review purpose, retention and deletion requirements
- [defensive-software-analysis](skills/cybersecurity/defensive-software-analysis/SKILL.md) — Document how software you maintain works using source, build metadata and existing tests.
- [dependency-audit](skills/cybersecurity/dependency-audit/SKILL.md) — Review lockfiles, advisories and upgrade impact.
- [encryption-review](skills/cybersecurity/encryption-review/SKILL.md) — Assess standard cryptographic choices and key lifecycle without custom crypto.
- [firewall-rule-review](skills/cybersecurity/firewall-rule-review/SKILL.md) — Review approved rules for excessive exposure and change control
- [incident-response](skills/cybersecurity/incident-response/SKILL.md) — Document containment, evidence preservation and recovery steps for authorized systems.
- [mfa-rollout](skills/cybersecurity/mfa-rollout/SKILL.md) — Plan enrollment, recovery and phishing-resistant options
- [network-segmentation](skills/cybersecurity/network-segmentation/SKILL.md) — Plan authorized network boundaries and least-privilege connectivity
- [password-policy-review](skills/cybersecurity/password-policy-review/SKILL.md) — Compare authentication controls with current official guidance
- [penetration-test-scope](skills/cybersecurity/penetration-test-scope/SKILL.md) — Define written authorization, scope and safe testing boundaries
- [phishing-awareness](skills/cybersecurity/phishing-awareness/SKILL.md) — Create defensive training and reporting procedures
- [pki-lifecycle](skills/cybersecurity/pki-lifecycle/SKILL.md) — Plan issuance, renewal, revocation and key custody
- [privacy-impact-review](skills/cybersecurity/privacy-impact-review/SKILL.md) — Document data processing risks and mitigation for professional review
- [ransomware-preparedness](skills/cybersecurity/ransomware-preparedness/SKILL.md) — Plan defensive isolation, backups and incident communications
- [sbom-review](skills/cybersecurity/sbom-review/SKILL.md) — Review software bill of materials completeness and component risks
- [secret-scanning](skills/cybersecurity/secret-scanning/SKILL.md) — Identify likely exposed credentials without reproducing their values; recommend rotation.
- [secure-api-auditor](skills/cybersecurity/secure-api-auditor/SKILL.md) — Review authorized API authentication, access controls, input validation and logging; report remediation without accessing unauthorized systems.
- [secure-code-review](skills/cybersecurity/secure-code-review/SKILL.md) — Identify authorized code vulnerabilities and remediation tests
- [security-log-review](skills/cybersecurity/security-log-review/SKILL.md) — Summarize authorized security logs and evidence gaps
- [security-policy-review](skills/cybersecurity/security-policy-review/SKILL.md) — Compare organizational security controls with stated requirements
- [ssh-hardening](skills/cybersecurity/ssh-hardening/SKILL.md) — Review authorized SSH settings, key management and access logging.
- [supply-chain-security](skills/cybersecurity/supply-chain-security/SKILL.md) — Check dependency provenance, lockfiles and release controls
- [threat-modeling](skills/cybersecurity/threat-modeling/SKILL.md) — Map assets, trust boundaries and abuse cases
- [tls-configuration-review](skills/cybersecurity/tls-configuration-review/SKILL.md) — Assess protocol versions, certificate lifecycle and hostname verification
- [vulnerability-triage](skills/cybersecurity/vulnerability-triage/SKILL.md) — Prioritize authorized findings by exposure and remediation evidence
- [webhook-security](skills/cybersecurity/webhook-security/SKILL.md) — Review signature validation, replay defense and request bounds

## data-analytics

- [apify-data-scraper](skills/data-analytics/apify-data-scraper/SKILL.md) — Collect public or authorized web data with Apify and validate the dataset.
- [csv-normalization](skills/data-analytics/csv-normalization/SKILL.md) — Normalize encodings, columns, dates and decimal formats while preserving source records.
- [dashboard-quality-review](skills/data-analytics/dashboard-quality-review/SKILL.md) — Verify metric definitions, source totals, filters and freshness.
- [data-quality-audit](skills/data-analytics/data-quality-audit/SKILL.md) — Measure missing values, duplicate records and schema consistency.
- [entity-deduplication](skills/data-analytics/entity-deduplication/SKILL.md) — Propose transparent record matches and flag ambiguous merges for review.
- [forecast-model-validation](skills/data-analytics/forecast-model-validation/SKILL.md) — Compare forecasts with holdout data and baseline error metrics.
- [laya-text-classification](skills/data-analytics/laya-text-classification/SKILL.md) — Evaluate and use Laya for local text classification, scoring and routing with typed decisions.
- [python-data-analyst](skills/data-analytics/python-data-analyst/SKILL.md) — Analyze data with Python and deliver reproducible tables, charts or PDF reports.
- [statistical-analysis-review](skills/data-analytics/statistical-analysis-review/SKILL.md) — Check sampling, uncertainty, assumptions and interpretation.

## humanitarian

- [aid-procurement-review](skills/humanitarian/aid-procurement-review/SKILL.md) — Review supplier selection, value and conflict-of-interest controls
- [aid-project-budget](skills/humanitarian/aid-project-budget/SKILL.md) — Map approved expenditure categories and reporting controls
- [beneficiary-privacy-review](skills/humanitarian/beneficiary-privacy-review/SKILL.md) — Minimize personal data and obtain appropriate publication permissions
- [country-program-profile](skills/humanitarian/country-program-profile/SKILL.md) — Document verified local needs, partners, outcomes and publication approvals.
- [donation-reconciliation](skills/humanitarian/donation-reconciliation/SKILL.md) — Reconcile authorized donor records and project allocations
- [donor-communication](skills/humanitarian/donor-communication/SKILL.md) — Draft accurate updates without invented testimonials
- [donor-reporting](skills/humanitarian/donor-reporting/SKILL.md) — Reconcile verified donations and expenditures and protect beneficiary privacy.
- [foundation-annual-report](skills/humanitarian/foundation-annual-report/SKILL.md) — Compile verified activities, finances and governance records
- [foundation-country-page](skills/humanitarian/foundation-country-page/SKILL.md) — Draft country profiles using verified program information
- [foundation-transparency](skills/humanitarian/foundation-transparency/SKILL.md) — Track verified project evidence, funding and publication approvals; never fabricate beneficiary testimonials.
- [humanitarian-content-review](skills/humanitarian/humanitarian-content-review/SKILL.md) — Check factual accuracy and consent for published stories
- [humanitarian-grant-review](skills/humanitarian/humanitarian-grant-review/SKILL.md) — Track funding eligibility and application requirements
- [humanitarian-needs-assessment](skills/humanitarian/humanitarian-needs-assessment/SKILL.md) — Organize verified local needs and evidence limitations
- [impact-measurement](skills/humanitarian/impact-measurement/SKILL.md) — Define measurable outcomes and evidence collection
- [ngo-partner-review](skills/humanitarian/ngo-partner-review/SKILL.md) — Check verified partner registration and program evidence
- [project-evidence-register](skills/humanitarian/project-evidence-register/SKILL.md) — Index verified sources, dates and publication approvals
- [safeguarding-policy-review](skills/humanitarian/safeguarding-policy-review/SKILL.md) — Document reporting channels and professional review needs
- [volunteer-onboarding](skills/humanitarian/volunteer-onboarding/SKILL.md) — Define role requirements, safeguarding and approved access

## insurance

- [claims-document-check](skills/insurance/claims-document-check/SKILL.md) — Check supplied claim documents for completeness and inconsistencies.
- [insurance-compliance-research](skills/insurance/insurance-compliance-research/SKILL.md) — Identify jurisdiction-specific official requirements for qualified review.
- [insurance-policy-comparison](skills/insurance/insurance-policy-comparison/SKILL.md) — Compare supplied coverage terms, premiums, deductibles and exclusions.
- [insurance-quote-workflow](skills/insurance/insurance-quote-workflow/SKILL.md) — Collect necessary authorized inputs and distinguish indicative quotes from binding offers.
- [insurance-renewal-tracker](skills/insurance/insurance-renewal-tracker/SKILL.md) — Track authorized renewal dates, coverage changes and review actions.
- [reinsurance-research](skills/insurance/reinsurance-research/SKILL.md) — Summarize documented treaty structures and risk transfer assumptions.

## marketing-seo

- [aeo-content-review](skills/marketing-seo/aeo-content-review/SKILL.md) — Improve direct answers, citations and factual structure
- [analytics-event-plan](skills/marketing-seo/analytics-event-plan/SKILL.md) — Define meaningful event taxonomy and privacy controls
- [brand-voice-guide](skills/marketing-seo/brand-voice-guide/SKILL.md) — Define tone and examples from approved brand materials
- [campaign-reporting](skills/marketing-seo/campaign-reporting/SKILL.md) — Summarize campaign metrics, attribution limitations and next tests.
- [content-audit](skills/marketing-seo/content-audit/SKILL.md) — Review existing pages for accuracy, duplication and gaps
- [content-strategy](skills/marketing-seo/content-strategy/SKILL.md) — Map verified audience needs to content briefs and measurement goals.
- [conversion-funnel-review](skills/marketing-seo/conversion-funnel-review/SKILL.md) — Analyze observed funnel data and attribution limitations
- [ecommerce-seo](skills/marketing-seo/ecommerce-seo/SKILL.md) — Review catalog indexability, product markup and duplicate pages
- [editorial-calendar](skills/marketing-seo/editorial-calendar/SKILL.md) — Schedule approved content with owners and review dates
- [email-campaign-plan](skills/marketing-seo/email-campaign-plan/SKILL.md) — Design consent-aware email sequences and measurement
- [firecrawl-site-reader](skills/marketing-seo/firecrawl-site-reader/SKILL.md) — Extract structured page content using Firecrawl from public or authorized websites.
- [geo-content-review](skills/marketing-seo/geo-content-review/SKILL.md) — Improve clear entity descriptions and verifiable evidence
- [gpt-image-maker](skills/marketing-seo/gpt-image-maker/SKILL.md) — Create production images and coherent variants with GPT Image.
- [humanizer-copy-editor](skills/marketing-seo/humanizer-copy-editor/SKILL.md) — Edit copy for a natural voice while preserving claims and deliberate style.
- [image-seo](skills/marketing-seo/image-seo/SKILL.md) — Review alt text, dimensions and delivery performance
- [international-seo](skills/marketing-seo/international-seo/SKILL.md) — Review locale URLs, hreflang and translation coverage
- [keyword-research](skills/marketing-seo/keyword-research/SKILL.md) — Map verified query evidence to content priorities
- [landing-page-review](skills/marketing-seo/landing-page-review/SKILL.md) — Evaluate message clarity, accessibility and conversion friction
- [last30days-trend-spotter](skills/marketing-seo/last30days-trend-spotter/SKILL.md) — Summarize recent trends with last30days using a rolling 30-day window.
- [local-seo-review](skills/marketing-seo/local-seo-review/SKILL.md) — Check business listings and consistent authorized information
- [marketing-localization](skills/marketing-seo/marketing-localization/SKILL.md) — Adapt approved messaging to language and locale constraints
- [metricool-post-scheduler](skills/marketing-seo/metricool-post-scheduler/SKILL.md) — Prepare or schedule cross-channel posts through Metricool.
- [multilingual-content](skills/marketing-seo/multilingual-content/SKILL.md) — Translate approved content with terminology consistency, locale formatting and human-review flags.
- [nano-banana-photo-retoucher](skills/marketing-seo/nano-banana-photo-retoucher/SKILL.md) — Retouch selected parts of a photo with Gemini image editing while preserving the subject.
- [paid-search-review](skills/marketing-seo/paid-search-review/SKILL.md) — Review campaign structure and measured performance
- [perplexity-fact-finder](skills/marketing-seo/perplexity-fact-finder/SKILL.md) — Research current questions with Perplexity and verify citations against original sources.
- [reputation-monitoring-plan](skills/marketing-seo/reputation-monitoring-plan/SKILL.md) — Define lawful monitoring of public brand references
- [seo-aeo-geo-optimizer](skills/marketing-seo/seo-aeo-geo-optimizer/SKILL.md) — Audit crawlability, structured data, content accuracy and accessibility; avoid promising rankings.
- [seo-migration-plan](skills/marketing-seo/seo-migration-plan/SKILL.md) — Map old URLs, redirects and monitoring checks
- [social-content-plan](skills/marketing-seo/social-content-plan/SKILL.md) — Build platform-specific approved content calendar
- [structured-data-review](skills/marketing-seo/structured-data-review/SKILL.md) — Check supported schema types and validate factual markup.
- [technical-seo-audit](skills/marketing-seo/technical-seo-audit/SKILL.md) — Review indexing directives, canonical links, sitemaps and crawl errors.
- [video-seo](skills/marketing-seo/video-seo/SKILL.md) — Review video metadata, captions and discoverability

## music-production

- [album-art-consistency](skills/music-production/album-art-consistency/SKILL.md) — Track artist appearance, typography and artwork series consistency
- [album-art-director](skills/music-production/album-art-director/SKILL.md) — Use track metadata and authorized artist references; match genre and typography; verify names and visual continuity.
- [album-sequencing](skills/music-production/album-sequencing/SKILL.md) — Arrange tracks by intended energy and thematic progression
- [artist-biography](skills/music-production/artist-biography/SKILL.md) — Write a fact-checked artist biography from supplied materials
- [artist-press-kit](skills/music-production/artist-press-kit/SKILL.md) — Compile approved biography, media, links and verified credits.
- [artist-website-review](skills/music-production/artist-website-review/SKILL.md) — Check media playback, downloads, mobile layout and accessibility
- [audio-editing](skills/music-production/audio-editing/SKILL.md) — Plan non-destructive cuts, fades and output checks.
- [audio-format-review](skills/music-production/audio-format-review/SKILL.md) — Check sample rate, bit depth and delivery codec requirements
- [audio-loudness-review](skills/music-production/audio-loudness-review/SKILL.md) — Compare measured loudness and peak values against delivery targets
- [concert-promotion](skills/music-production/concert-promotion/SKILL.md) — Plan event assets, audience channels and approved calls to action
- [distribution-metadata](skills/music-production/distribution-metadata/SKILL.md) — Review distributor metadata and identifier requirements
- [dj-booking-workflow](skills/music-production/dj-booking-workflow/SKILL.md) — Collect event requirements and prepare booking terms
- [dj-promotion](skills/music-production/dj-promotion/SKILL.md) — Draft personalized outreach using verified contacts and artist materials; do not invent performance credits.
- [dj-set-planner](skills/music-production/dj-set-planner/SKILL.md) — Build a set sequence from verified tempo and harmonic metadata
- [dj-technical-rider](skills/music-production/dj-technical-rider/SKILL.md) — Specify sound system, booth, inputs and monitoring requirements
- [ep-release-plan](skills/music-production/ep-release-plan/SKILL.md) — Build release timeline and asset checklist for an EP
- [isrc-recordkeeping](skills/music-production/isrc-recordkeeping/SKILL.md) — Track assigned recording identifiers without fabricating codes
- [label-outreach](skills/music-production/label-outreach/SKILL.md) — Draft tailored pitches to verified label contacts
- [lyric-video-plan](skills/music-production/lyric-video-plan/SKILL.md) — Map authorized lyric text to timed visual elements
- [mix-feedback](skills/music-production/mix-feedback/SKILL.md) — Organize measured and subjective mix observations without inventing listening results
- [music-licensing-brief](skills/music-production/music-licensing-brief/SKILL.md) — Document intended use, territory, term and rights prerequisites
- [music-mastering-review](skills/music-production/music-mastering-review/SKILL.md) — Inspect supplied audio levels, clipping, dynamics and delivery format.
- [music-publishing-review](skills/music-production/music-publishing-review/SKILL.md) — Track composition credits, splits and registration evidence
- [music-rights-audit](skills/music-production/music-rights-audit/SKILL.md) — Track ownership, licenses, splits and unresolved clearances.
- [music-royalty-reconciliation](skills/music-production/music-royalty-reconciliation/SKILL.md) — Reconcile authorized statements and recording-level royalties
- [music-video-production](skills/music-production/music-video-production/SKILL.md) — Map track sections to shots, timing, transitions and delivery specs; verify rights and sync.
- [music-video-shotlist](skills/music-production/music-video-shotlist/SKILL.md) — Create shots aligned to track sections and performance cues
- [playlist-curator](skills/music-production/playlist-curator/SKILL.md) — Sequence tracks by verified tempo, key and energy; flag unknown metadata.
- [playlist-pitch](skills/music-production/playlist-pitch/SKILL.md) — Prepare accurate track descriptions and genre positioning
- [radio-outreach](skills/music-production/radio-outreach/SKILL.md) — Research verified submission channels and prepare personalized pitches.
- [radio-submission-tracker](skills/music-production/radio-submission-tracker/SKILL.md) — Track verified station submissions and responses
- [single-release-plan](skills/music-production/single-release-plan/SKILL.md) — Plan distribution, artwork, credits and promotion for a single
- [stem-delivery-review](skills/music-production/stem-delivery-review/SKILL.md) — Check stem naming, alignment and completeness
- [track-metadata-review](skills/music-production/track-metadata-review/SKILL.md) — Verify title, contributors, release metadata and version naming

## quality-assurance

- [playwright-test-pilot](skills/quality-assurance/playwright-test-pilot/SKILL.md) — Test authorized app flows in a real browser with Playwright.
- [skill-behavior-test](skills/quality-assurance/skill-behavior-test/SKILL.md) — Design observable positive and negative activation tests
- [skill-dependency-review](skills/quality-assurance/skill-dependency-review/SKILL.md) — Verify required tools and documented compatibility
- [skill-duplicate-review](skills/quality-assurance/skill-duplicate-review/SKILL.md) — Compare overlapping instructions and propose consolidation
- [skill-license-review](skills/quality-assurance/skill-license-review/SKILL.md) — Track source licenses and redistribution conditions
- [skill-localization-review](skills/quality-assurance/skill-localization-review/SKILL.md) — Check translated instructions against original constraints
- [skill-output-review](skills/quality-assurance/skill-output-review/SKILL.md) — Compare expected and actual outputs against acceptance criteria
- [skill-reference-review](skills/quality-assurance/skill-reference-review/SKILL.md) — Check documentation links and source freshness
- [skill-regression-review](skills/quality-assurance/skill-regression-review/SKILL.md) — Track behavior changes across model or skill revisions
- [skill-release-review](skills/quality-assurance/skill-release-review/SKILL.md) — Check version, registry, tests and changelog consistency
- [skill-security-review](skills/quality-assurance/skill-security-review/SKILL.md) — Inspect instructions for secrets and unauthorized action risks
- [skill-validator](skills/quality-assurance/skill-validator/SKILL.md) — Check skill folder naming, frontmatter, references, activation clarity and negative test cases; distinguish structural from behavioral tests.

## retail-commerce

- [marketplace-integration](skills/retail-commerce/marketplace-integration/SKILL.md) — Map official marketplace APIs and synchronize authorized stock and orders.
- [point-of-sale-integration](skills/retail-commerce/point-of-sale-integration/SKILL.md) — Reconcile authorized POS transaction records with inventory and accounting.
- [product-feed-management](skills/retail-commerce/product-feed-management/SKILL.md) — Map product identifiers, variants, prices and inventory to channel feed schemas.
- [retail-demand-forecast](skills/retail-commerce/retail-demand-forecast/SKILL.md) — Estimate demand from historical data with uncertainty and seasonality.
- [retail-return-management](skills/retail-commerce/retail-return-management/SKILL.md) — Check order eligibility, authorized return status and refund exceptions.
- [shopping-cart-recovery](skills/retail-commerce/shopping-cart-recovery/SKILL.md) — Design consent-aware abandoned-cart communications and measure conversions.

## skill-factory

- [custom-skill-generator](skills/skill-factory/custom-skill-generator/SKILL.md) — Create a SKILL.md with precise activation, inputs, steps, outputs and tests; validate name and frontmatter; reject embedded secrets.
- [find-skills-talent-scout](skills/skill-factory/find-skills-talent-scout/SKILL.md) — Find a relevant maintained agent skill and check its setup and provenance.
- [skill-catalog-search](skills/skill-factory/skill-catalog-search/SKILL.md) — Design searchable metadata and category filters
- [skill-documentation](skills/skill-factory/skill-documentation/SKILL.md) — Write concise setup, usage and limitations for a skill
- [skill-evaluation-plan](skills/skill-factory/skill-evaluation-plan/SKILL.md) — Define measurable test cases and release gates
- [skill-import-review](skills/skill-factory/skill-import-review/SKILL.md) — Inspect external skills, provenance and licenses before installation
- [skill-packaging](skills/skill-factory/skill-packaging/SKILL.md) — Prepare portable skill folders and platform-specific installation notes
- [skill-registry-management](skills/skill-factory/skill-registry-management/SKILL.md) — Maintain unique names, paths, versions and status evidence
- [skill-requirements](skills/skill-factory/skill-requirements/SKILL.md) — Translate a requested capability into clear activation and output requirements
- [skill-script-design](skills/skill-factory/skill-script-design/SKILL.md) — Plan executable helpers with tests and least-privilege behavior
- [skill-template-design](skills/skill-factory/skill-template-design/SKILL.md) — Create a bounded template with required inputs and error states
- [skill-versioning](skills/skill-factory/skill-versioning/SKILL.md) — Record changes and compatibility notes without overwriting history

## software-development

- [accessibility-audit](skills/software-development/accessibility-audit/SKILL.md) — Check keyboard access, semantics, contrast and accessible names.
- [android-release-review](skills/software-development/android-release-review/SKILL.md) — Check build signing and current store submission requirements
- [api-contract-testing](skills/software-development/api-contract-testing/SKILL.md) — Verify documented request and response compatibility
- [api-integration](skills/software-development/api-integration/SKILL.md) — Read official API contract, configure secrets externally, handle retries, rate limits, pagination and tests.
- [backend-test-plan](skills/software-development/backend-test-plan/SKILL.md) — Define unit, contract, integration and failure-path tests
- [bug-repair](skills/software-development/bug-repair/SKILL.md) — Reproduce failure, isolate cause, write minimal fix and regression test; preserve unrelated behavior.
- [cloudflare-configuration](skills/software-development/cloudflare-configuration/SKILL.md) — Review DNS, caching and access controls
- [codex-second-reviewer](skills/software-development/codex-second-reviewer/SKILL.md) — Use Codex for an independent review of a change, patch or pull request.
- [data-export-design](skills/software-development/data-export-design/SKILL.md) — Define export formats, permissions and data minimization
- [database-backup-plan](skills/software-development/database-backup-plan/SKILL.md) — Define backup frequency, restore testing and recovery objectives
- [database-design](skills/software-development/database-design/SKILL.md) — Model entities, constraints, indexes and migrations.
- [deployment-planner](skills/software-development/deployment-planner/SKILL.md) — Define environments, rollback, monitoring and secret management.
- [disaster-recovery](skills/software-development/disaster-recovery/SKILL.md) — Document service dependencies and recovery exercises
- [django-architecture](skills/software-development/django-architecture/SKILL.md) — Plan models, views, permissions and migration tests
- [docker-container-review](skills/software-development/docker-container-review/SKILL.md) — Review base image, privileges, secrets and reproducibility
- [domain-dns-review](skills/software-development/domain-dns-review/SKILL.md) — Check DNS records, ownership verification and propagation
- [ecommerce-catalog-review](skills/software-development/ecommerce-catalog-review/SKILL.md) — Check product metadata, pricing and availability consistency
- [email-deliverability](skills/software-development/email-deliverability/SKILL.md) — Review SPF, DKIM, DMARC and authorized sending practices
- [emil-design-eng-details](skills/software-development/emil-design-eng-details/SKILL.md) — Refine interface motion, feedback and small interaction details with Emil Kowalski's design guidance.
- [fastapi-service-design](skills/software-development/fastapi-service-design/SKILL.md) — Define typed endpoints, validation and test requirements
- [feature-flag-plan](skills/software-development/feature-flag-plan/SKILL.md) — Define rollout rules, fallback and cleanup
- [figma-design-partner](skills/software-development/figma-design-partner/SKILL.md) — Inspect or edit a Figma file using a connected Figma integration.
- [file-upload-design](skills/software-development/file-upload-design/SKILL.md) — Plan type validation, size limits, malware scanning and storage
- [frontend-test-plan](skills/software-development/frontend-test-plan/SKILL.md) — Define component, integration and user journey tests
- [github-cli-release-manager](skills/software-development/github-cli-release-manager/SKILL.md) — Prepare GitHub pull requests and releases with GitHub CLI.
- [graphify-code-cartographer](skills/software-development/graphify-code-cartographer/SKILL.md) — Map a repository into a Graphify knowledge graph for architecture and dependency questions.
- [graphql-schema-review](skills/software-development/graphql-schema-review/SKILL.md) — Review schema boundaries, authorization and query complexity
- [gstack-dev-lead](skills/software-development/gstack-dev-lead/SKILL.md) — Guide a software change through gstack planning, review, QA and release readiness.
- [impeccable-style-guardian](skills/software-development/impeccable-style-guardian/SKILL.md) — Apply a consistent visual language to a frontend with Impeccable.
- [ios-release-review](skills/software-development/ios-release-review/SKILL.md) — Check signing, entitlements and current store submission requirements
- [jwt-validation](skills/software-development/jwt-validation/SKILL.md) — Check signature, expiry, issuer and audience using trusted libraries
- [kubernetes-deployment](skills/software-development/kubernetes-deployment/SKILL.md) — Design resource limits, probes, rollout and network policies
- [localization-architecture](skills/software-development/localization-architecture/SKILL.md) — Plan translation keys, pluralization and locale testing
- [logging-design](skills/software-development/logging-design/SKILL.md) — Design structured logs with privacy and retention controls
- [mobile-app-planning](skills/software-development/mobile-app-planning/SKILL.md) — Define user journeys, permissions and platform test coverage
- [multi-tenant-architecture](skills/software-development/multi-tenant-architecture/SKILL.md) — Define tenant isolation, quotas and authorization boundaries
- [nextjs-architecture](skills/software-development/nextjs-architecture/SKILL.md) — Plan app boundaries, rendering, routing and testing against official docs
- [nodejs-script-runner](skills/software-development/nodejs-script-runner/SKILL.md) — Run and verify project scripts with a compatible Node.js runtime.
- [nodejs-service-review](skills/software-development/nodejs-service-review/SKILL.md) — Check async handling, resource cleanup and input validation
- [oauth-integration](skills/software-development/oauth-integration/SKILL.md) — Map official authorization flows and token lifecycle
- [object-storage-design](skills/software-development/object-storage-design/SKILL.md) — Specify access policies, lifecycle and signed URL use
- [oidc-authentication](skills/software-development/oidc-authentication/SKILL.md) — Review identity claims, issuer and audience validation
- [paper-shaders-web-effects](skills/software-development/paper-shaders-web-effects/SKILL.md) — Build and verify Paper Shaders effects for websites, storefronts and product pages.
- [payment-checkout-ui](skills/software-development/payment-checkout-ui/SKILL.md) — Design accessible checkout and verified payment status display
- [postgresql-query-review](skills/software-development/postgresql-query-review/SKILL.md) — Review query plans, indexes and transaction correctness
- [puppeteer-graphics-renderer](skills/software-development/puppeteer-graphics-renderer/SKILL.md) — Render HTML into reproducible screenshots, graphics or PDFs with Puppeteer.
- [pwa-review](skills/software-development/pwa-review/SKILL.md) — Assess offline behavior, manifests and caching risks
- [python-review](skills/software-development/python-review/SKILL.md) — Check correctness, exceptions, dependencies and reproducible tests.
- [queue-worker-design](skills/software-development/queue-worker-design/SKILL.md) — Define retries, idempotency and dead-letter queues
- [react-component-review](skills/software-development/react-component-review/SKILL.md) — Check component state, accessibility and rendering behavior
- [redis-cache-design](skills/software-development/redis-cache-design/SKILL.md) — Specify key lifecycle, invalidation and failure behavior
- [release-checklist](skills/software-development/release-checklist/SKILL.md) — Create deployment verification and rollback checklist
- [rest-api-design](skills/software-development/rest-api-design/SKILL.md) — Specify resource contracts, status codes and authentication
- [role-based-access](skills/software-development/role-based-access/SKILL.md) — Design roles and permissions with deny-by-default tests
- [search-index-design](skills/software-development/search-index-design/SKILL.md) — Plan indexing, ranking and update consistency
- [sql-migration-review](skills/software-development/sql-migration-review/SKILL.md) — Plan safe schema migrations, rollback and data integrity tests
- [stripe-integration](skills/software-development/stripe-integration/SKILL.md) — Design test-mode payments, signed webhooks and idempotency.
- [supabase-integration](skills/software-development/supabase-integration/SKILL.md) — Plan authentication, row-level security and storage policies.
- [superpowers-lead-planner](skills/software-development/superpowers-lead-planner/SKILL.md) — Plan a software change with Superpowers and verify its acceptance criteria.
- [tailwind-design-system](skills/software-development/tailwind-design-system/SKILL.md) — Define reusable design tokens and responsive utility patterns
- [taste-skill-art-direction](skills/software-development/taste-skill-art-direction/SKILL.md) — Give a website distinct art direction using taste-skill.
- [terraform-review](skills/software-development/terraform-review/SKILL.md) — Review infrastructure changes, state security and plan output
- [typescript-review](skills/software-development/typescript-review/SKILL.md) — Check types, null handling, boundaries and test coverage.
- [ui-ux-pro-max-lead](skills/software-development/ui-ux-pro-max-lead/SKILL.md) — Design or review navigation, spacing, hierarchy and interaction states with UI UX Pro Max.
- [vercel-deployment](skills/software-development/vercel-deployment/SKILL.md) — Plan environment variables, previews and rollback using official docs
- [website-builder](skills/software-development/website-builder/SKILL.md) — Translate requirements into accessible responsive pages; implement and test navigation, forms and error states.
- [website-performance](skills/software-development/website-performance/SKILL.md) — Measure loading metrics and prioritize verified bottlenecks
- [websocket-service](skills/software-development/websocket-service/SKILL.md) — Design connection lifecycle, authentication and backpressure
- [woocommerce-integration](skills/software-development/woocommerce-integration/SKILL.md) — Map catalog, orders and webhook verification using official APIs.

## travel-hospitality

- [flight-search-integration](skills/travel-hospitality/flight-search-integration/SKILL.md) — Compare official flight search APIs and fare freshness requirements.
- [hotel-booking-integration](skills/travel-hospitality/hotel-booking-integration/SKILL.md) — Map authorized booking APIs, cancellation terms and reservation confirmation states.
- [restaurant-reservation-integration](skills/travel-hospitality/restaurant-reservation-integration/SKILL.md) — Check actual availability before confirming reservations.
- [tour-operator-management](skills/travel-hospitality/tour-operator-management/SKILL.md) — Plan supplier inventory, itinerary costs and confirmed booking records.
- [travel-payment-reconciliation](skills/travel-hospitality/travel-payment-reconciliation/SKILL.md) — Match authorized booking payments, refunds and provider fees.
- [travel-visa-research](skills/travel-hospitality/travel-visa-research/SKILL.md) — Check official destination entry requirements for supplied traveler circumstances.

## upstream

- [blotato-contentskills/brand-brief](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/brand-brief/SKILL.md) — Define the audience, brand voice, content pillars, and messaging for a creator or brand.
- [blotato-contentskills/content-coach](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/content-coach/SKILL.md) — Select topics and formats and turn content goals into a practical plan.
- [blotato-contentskills/generate](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/generate/SKILL.md) — Generate optional AI footage for video projects using a connected generation service.
- [blotato-contentskills/make-video](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/make-video/SKILL.md) — Plan, storyboard, edit, and render original videos from scripts or source footage.
- [blotato-contentskills/personal-brand-os](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/personal-brand-os/SKILL.md) — Plan a weekly personal brand publishing schedule and produce branded carousels.
- [blotato-contentskills/post-grader](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/post-grader/SKILL.md) — Review a social post for its hook, clarity, platform fit, and call to action.
- [blotato-contentskills/post-scheduler](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/post-scheduler/SKILL.md) — Prepare and schedule social posts through the Blotato connection.
- [blotato-contentskills/post-writer](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/post-writer/SKILL.md) — Draft platform-specific posts using a brand brief and the requested format.
- [blotato-contentskills/quality-check](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/quality-check/SKILL.md) — Review a rendered video for caption, audio, timing, and visual defects.
- [blotato-contentskills/repurpose](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/repurpose/SKILL.md) — Adapt a long-form source into platform-specific posts and short video scripts.
- [blotato-contentskills/setup](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/setup/SKILL.md) — Set up the ContentSkills local video tools and dashboard.
- [blotato-contentskills/viral-hooks](https://github.com/blotato/contentskills/blob/c18c3c87e04099c1cd79c064a06a561798456e1b/skills/viral-hooks/SKILL.md) — Draft opening lines for social posts and short-form videos.
- [diagram-design/diagram-design](https://github.com/cathrynlavery/diagram-design/blob/528743494ac53dcbeef847597145b7d604601efb/skills/diagram-design/SKILL.md) — Create a branded diagram or redraw a supplied diagram as standalone HTML with SVG.
- [hyperframes/figma](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/figma/SKILL.md) — Turn Figma designs into motion-ready HyperFrames compositions.
- [hyperframes/hyperframes](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/hyperframes/SKILL.md) — Author HTML video compositions with captions, voiceovers and animation.
- [hyperframes/hyperframes-cli](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/hyperframes-cli/SKILL.md) — Manage HyperFrames projects with the rendering and validation CLI.
- [hyperframes/hyperframes-registry](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/hyperframes-registry/SKILL.md) — Find and use reusable HyperFrames components and patterns.
- [hyperframes/media-use](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/media-use/SKILL.md) — Prepare and transform source media for video production.
- [hyperframes/remotion-to-hyperframes](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/remotion-to-hyperframes/SKILL.md) — Port a Remotion project to HyperFrames.
- [hyperframes/reverse-any-video](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/reverse-any-video/SKILL.md) — Study the structure and motion of video footage you own or have permission to use.
- [hyperframes/slideshow](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/slideshow/SKILL.md) — Build HTML slide decks with presenter mode.
- [hyperframes/style-sampling](https://github.com/heygen-com/hyperframes/blob/afdc85d3a71e3b830ed5c36e92a751ca7d552920/skills/style-sampling/SKILL.md) — Explore distinct visual directions for a video series.
- [matt-pocock-skills/ask-matt](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/ask-matt/SKILL.md) — Apply engineering guidance to a concrete development decision.
- [matt-pocock-skills/code-review](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/code-review/SKILL.md) — Review changes for defects, regressions and test gaps.
- [matt-pocock-skills/codebase-design](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/codebase-design/SKILL.md) — Design a codebase around modules and their interfaces.
- [matt-pocock-skills/diagnosing-bugs](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/diagnosing-bugs/SKILL.md) — Investigate software bugs with evidence and reproducible tests.
- [matt-pocock-skills/domain-modeling](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/domain-modeling/SKILL.md) — Model domain concepts and their relationships.
- [matt-pocock-skills/grill-me](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/grill-me/SKILL.md) — Interview the user about a plan until the decisions are clear.
- [matt-pocock-skills/grill-with-docs](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/grill-with-docs/SKILL.md) — Resolve design questions against the codebase and its documentation.
- [matt-pocock-skills/grilling](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/grilling/SKILL.md) — Work through unresolved questions in a plan.
- [matt-pocock-skills/handoff](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/handoff/SKILL.md) — Capture context and next steps for a new session.
- [matt-pocock-skills/implement](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/implement/SKILL.md) — Carry out a scoped engineering task.
- [matt-pocock-skills/implement-spec](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/implement-spec/SKILL.md) — Implement a specification in the project.
- [matt-pocock-skills/improve-codebase-architecture](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/improve-codebase-architecture/SKILL.md) — Find architecture changes that improve module boundaries and testability.
- [matt-pocock-skills/pr](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/pr/SKILL.md) — Prepare a reviewable pull request.
- [matt-pocock-skills/prototype](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/prototype/SKILL.md) — Build a prototype that answers an engineering or product question.
- [matt-pocock-skills/research](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/research/SKILL.md) — Investigate a technical question and capture the evidence.
- [matt-pocock-skills/retro](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/retro/SKILL.md) — Review a completed work session and identify improvements.
- [matt-pocock-skills/setup-matt-pocock-skills](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/setup-matt-pocock-skills/SKILL.md) — Configure the engineering collection for a project.
- [matt-pocock-skills/tdd](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/tdd/SKILL.md) — Implement behavior incrementally with test-driven development.
- [matt-pocock-skills/teach](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/teach/SKILL.md) — Explain an idea through an interactive learning session.
- [matt-pocock-skills/to-questionnaire](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/to-questionnaire/SKILL.md) — Turn open questions into a questionnaire.
- [matt-pocock-skills/to-spec](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/to-spec/SKILL.md) — Turn clarified requirements into a specification.
- [matt-pocock-skills/to-tickets](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/to-tickets/SKILL.md) — Break a specification or proposal into tickets.
- [matt-pocock-skills/triage](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/triage/SKILL.md) — Review and classify project issues.
- [matt-pocock-skills/wait-what](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/wait-what/SKILL.md) — Explain unfamiliar concepts in the current context.
- [matt-pocock-skills/wayfinder](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/wayfinder/SKILL.md) — Orient an agent in a codebase and find relevant project context.
- [matt-pocock-skills/wizard](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/wizard/SKILL.md) — Guide a user through a series of project decisions.
- [matt-pocock-skills/writing-for-agents](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/writing-for-agents/SKILL.md) — Write project documentation an agent can navigate and use.
- [voicestudio/voicestudio](https://github.com/debpalash/VoiceStudio/blob/a28e421ab3374bb4bc6a0fcbebfcd132f8652d7d/skills/voicestudio/SKILL.md) — Generate, dub and transcribe audio using a local VoiceStudio installation.
- [voicestudio/voicestudio-maintainer](https://github.com/debpalash/VoiceStudio/blob/a28e421ab3374bb4bc6a0fcbebfcd132f8652d7d/skills/voicestudio-maintainer/SKILL.md) — Maintain and release the VoiceStudio desktop application and backend.
