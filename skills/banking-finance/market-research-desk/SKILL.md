---
name: market-research-desk
description: "Evaluate OpenBB, Textual, TimesFM, Kronos, charting libraries and independent research roles for market data and forecast validation."
---

# Market research desk

1. Confirm instruments, exchange, timeframe, source entitlements and as-of timestamp. Use OpenBB where an authorized provider is configured. Carry source, timestamp, currency, timezone and delay status in every quote. Flag missing rows and stale values.
2. Use Textual for a terminal dashboard or Lightweight Charts for an original browser dashboard. Preserve provider attribution. Keep news, macro and market price timestamps distinct. Use only closed bars to derive signals.
3. Compare TimesFM and Kronos with a naive baseline across chronological train and test windows. Fit or calibrate each window using past data only. Publish forecast distributions with error, interval coverage and period. Compare against the same market, sampling interval and availability cutoff.
4. Use independent research roles for thesis, countercase, data verification and risk review. Cite primary sources for current claims. Keep disagreements and abstain on stale or incomplete evidence.
5. Use the [provider index](../../../catalog/OX-INTEGRATIONS.md) to inspect licenses, model weights and upstream setup before enabling an adapter.

## Prompt

> Build a dated research dashboard for {{symbols}} at {{as_of}}. Show sourced quotes, macro and news, then compare walk-forward time-series models to a baseline. Provide coverage, uncertainty, data rights and missing facts. Keep outputs in research mode.
