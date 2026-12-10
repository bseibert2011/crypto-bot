# Deep check: does the edge last since 2020?

Run 2026-12-10T03:20:10Z (code f6b0adc). The finalists (strategies whose entry beat random entries with the same exit in the 2-year check) replayed year by year on 15-minute Coinbase prices since 2020-01-10, starting fresh each year, next to random entries with the same exit. Coins: AAVE/USD, ADA/USD, AVAX/USD, BCH/USD, BTC/USD, DOGE/USD, DOT/USD, ETH/USD, LINK/USD, LTC/USD, SOL/USD, UNI/USD, XRP/USD, XTZ/USD (a strategy with its own coin list uses only those; coins join the year they were listed; coins that died are missing, which flatters old years a little). A year with fewer than 5 trades counts as sat out. Lasts = made money in all active years but one and beat random entries in all but one. Two years can be one kind of market; this is the test for that.

Bitcoin each year: 2020: +270.0%, 2021: +60.4%, 2022: -64.3%, 2023: +156.1%, 2024: +119.7%, 2025: -6.4%, 2026: -44.2%

| Strategy | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Verdict |
|---|---|---|---|---|---|---|---|---|
| G5@4h. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | +0.0% (0) · — vs +1.45% | +0.0% (0) · — vs -0.98% | +0.0% (0) · — vs -2.30% | +0.0% (0) · — vs +1.49% | +0.0% (0) · — vs +1.01% | +0.0% (0) · — vs +1.93% | +0.0% (0) · — vs -0.56% | too few years with trades to judge |
| UC4~exit. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | -20.6% (62) · -1.53% vs -1.08% | -31.8% (89) · -1.95% vs -0.56% | -16.2% (124) · -0.62% vs +0.15% | -6.6% (48) · -0.61% vs -1.83% | -21.7% (138) · -0.79% vs -0.45% | +22.1% (113) · +0.99% vs -0.19% | +17.9% (112) · +0.74% vs +0.10% | doesn't last: made money in only 2 of 7 years, beat random entries in 3; made money in 0 of 4 years Bitcoin rose and 2 of 3 years it fell |

Each cell: the year's return (trades) · per trade vs random entries with the same exit, after costs.

## Bull, bear and sideways markets

Per trade after costs (trades), by the market's state the day the trade was opened (bot/lab/regime.py; the first 200 days of history have no state).

| Strategy | Bull / Bear / Sideways | Note |
|---|---|---|
| G5@4h. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | — / — / — | too few trades per market state |
| UC4~exit. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | -0.52% (246) / -0.67% (230) / -0.03% (210) | loses in every market state |
