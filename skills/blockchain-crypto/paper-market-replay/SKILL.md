---
name: paper-market-replay
description: "Evaluate closed-candle chart signals and Hummingbot-style market making with historical or paper trading."
---

# Paper market replay

1. Load licensed, timestamped OHLCV or order book data. Evaluate Smart Money Concepts or AI Agent Lens packets on closed candles. Apply confirmation and signal delay exactly when they become observable. Record indicator and configuration versions.
2. Separate signal generation from fills. Apply fees, latency, slippage and liquidity assumptions. Where intrabar order is unknown, use a conservative fill convention or higher-resolution data.
3. Consult JaneStreetETC22 as a market-making example and Hummingbot as a paper sandbox engine. Keep the connection limited to public data or a dedicated paper environment. Keep broker, transfer and live-order actions outside this workflow.
4. Report every simulated fill with timestamp, price, size and fee. Show net P&L, drawdown, turnover, inventory and unfilled orders. Record sensitivity to fees and delay. Forecasts and historical performance carry their uncertainty and period.

## Prompt

> Replay {{symbol}} closed bars for {{date_range}} using {{signal_rules}}. Specify costs and fill assumptions before computing simulated results. Show fills, risk, baseline comparison and failure cases. Keep outputs in paper mode.
