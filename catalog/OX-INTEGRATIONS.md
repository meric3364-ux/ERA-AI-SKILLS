# OX integrations

| Shortcut | ERA skill | Task and actions |
| --- | --- | --- |
| `OX whatsapp` | [whatsapp-agent](../skills/ai-agents/whatsapp-agent/SKILL.md) | Define FAQs and lead intake, check booking availability, draft support handoffs. Import the [manual n8n rehearsal](../workflows/n8n/whatsapp-assistant-dry-run.json) with synthetic data. |
| `OX access` | [mcp-access-operations](../skills/automation/mcp-access-operations/SKILL.md) | Inventory servers, inspect tool effects and run the local doctor. |
| `OX markets` | [market-research-desk](../skills/banking-finance/market-research-desk/SKILL.md) | Prepare quotes, macro and news research, validate forecasts and design an original dashboard. |
| `OX papertrade` | [paper-market-replay](../skills/blockchain-crypto/paper-market-replay/SKILL.md) | Test closed-bar signals and replay simulated fills with explicit fees and assumptions. |

Start with `npm run doctor` in the repository. For a local stdio client, see the [Codex and OX bootstrap](../docs/CODEX-SETUP.md). Use a dedicated Meta test number and the [n8n WhatsApp credential guide](https://docs.n8n.io/integrations/builtin/credentials/whatsapp/) for integration testing. The rehearsal requires no credentials.

## Upstream references

Checked repository revisions are linked below. Entries are discovery references. Review applicable terms for a selected engine revision, model weights and data feeds before installation. Claude Code is an external product. n8n uses source-available terms. The finance workflows use research and paper mode.

| Repository | Repository terms | Use |
| --- | --- | --- |
| [openbq-org/OpenBB](https://github.com/openbq-org/OpenBB/tree/97d575ea360144bafb71e986040f27f9df5d6cef) | Apache-2.0 | Quotes, macro and news via configured providers |
| [Textualize/textual](https://github.com/Textualize/textual/tree/5e5b7ef58b8c5572c13a3ff9027d756623661495) | MIT | Terminal dashboard framework |
| [51bodila/Gemini-TradingAgents](https://github.com/51bodila/Gemini-TradingAgents/tree/63e28ef906c538c1cabde4e9fad2c2c5f6c0b3bf) | MIT | Independent research roles and evidence review |
| [google-research/timesfm](https://github.com/google-research/timesfm/tree/918df02c9d366b2145bc5876135fa2131d3ed2a6) | Apache-2.0 | Time-series forecast benchmark |
| [joshyattridge/smart-money-concepts](https://github.com/joshyattridge/smart-money-concepts/tree/1b62fd6c41e1f508e7ed76831a039fa4c82d42f6) | MIT | Historical indicator calculations |
| [tradingview/lightweight-charts](https://github.com/tradingview/lightweight-charts/tree/a7beaab2bb758e247b3298e98e2d89d8b0004453) | Apache-2.0 | Browser charts with upstream attribution |
| [anthropics/claude-code](https://github.com/anthropics/claude-code/tree/ce0c995554f96f4fd51aff66778db7c720d946e3) | Publisher terms | Optional external coding assistant |
| [EnriqueKhai/JaneStreetETC22](https://github.com/EnriqueKhai/JaneStreetETC22/tree/35143714fb18506b7b4677c6cd47bc28b670307e) | BSD-3-Clause | Historical competition code for reviewing market making |
| [hummingbot/hummingbot](https://github.com/hummingbot/hummingbot/tree/3351adad0a09f6a57a202219d3e52fe794672421) | Apache-2.0 | Paper market-making engine |
| [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos/tree/67b630e67f6a18c9e9be918d9b4337c960db1e9a) | MIT | Candlestick forecast benchmark |
| [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill/tree/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd) | MIT | Upstream skill prompts for research and historical replay |
| [roan-maverick/tradingview-indicator-for-ai-agents](https://github.com/roan-maverick/tradingview-indicator-for-ai-agents/tree/f1aa6ce185f943f1e825f638c10b1201ef0e1e0a) | MIT | Closed-candle packet format and indicator reference |
| [n8n-io/n8n](https://github.com/n8n-io/n8n/tree/317af5e30e32326f317ae58022e70a0fea4dda97) | Sustainable Use License / Enterprise terms | WhatsApp workflow orchestration |
| [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk/tree/bb3111ff469c167e4ca1c770e9699714ce2dd6c1) | MIT / Apache-2.0 transition | Optional MCP client and server SDK |
