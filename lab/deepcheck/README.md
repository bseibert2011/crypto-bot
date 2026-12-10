# Deep check: does the edge last since 2020?

Run 2026-12-10T12:39:50Z (code b490e7a). The finalists (strategies of the 2-year check that hold up, were rescued, or whose entry beat random entries with the same exit) replayed year by year on 15-minute Coinbase prices since 2020-01-10, starting fresh each year, next to random entries with the same exit. Coins: AAVE/USD, ADA/USD, AVAX/USD, BCH/USD, BTC/USD, DOGE/USD, DOT/USD, ETH/USD, LINK/USD, LTC/USD, SOL/USD, UNI/USD, XRP/USD, XTZ/USD (a strategy with its own coin list uses only those; coins join the year they were listed; coins that died are missing, which flatters old years a little). A year with fewer than 5 trades counts as sat out. Lasts = made money in all active years but one and beat random entries in all but one. Two years can be one kind of market; this is the test for that.

Bitcoin each year: 2020: +270.0%, 2021: +60.4%, 2022: -64.3%, 2023: +156.1%, 2024: +119.7%, 2025: -6.4%, 2026: -44.9%

| Strategy | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Verdict |
|---|---|---|---|---|---|---|---|---|
| G5@4h. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | -3.5% (15) · -0.26% vs +1.63% | -2.4% (23) · -0.40% vs -1.08% | -30.4% (56) · -2.58% vs -2.43% | +14.3% (9) · +6.87% vs +1.43% | +25.0% (18) · +6.65% vs +0.91% | +16.1% (18) · +4.07% vs +1.80% | +4.0% (15) · +1.48% vs -0.65% | fits some markets only: made money in 4 of 7 years, beat random entries in 5; made money in 2 of 4 years Bitcoin rose and 2 of 3 years it fell |
| UC4~exit. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | -20.5% (58) · -1.71% vs -1.05% | -36.7% (83) · -2.62% vs -0.23% | -16.5% (105) · -0.73% vs +0.05% | -8.2% (47) · -0.79% vs -1.71% | -19.3% (132) · -0.75% vs -0.45% | +20.0% (105) · +1.00% vs -0.06% | +27.9% (110) · +1.20% vs +0.13% | doesn't last: made money in only 2 of 7 years, beat random entries in 3; made money in 0 of 4 years Bitcoin rose and 2 of 3 years it fell |
| BE1@4h~market. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | +11.3% (18) · +2.44% vs -2.72% | +2.2% (15) · -0.57% vs -12.64% | +3.7% (20) · +0.74% vs -0.81% | +5.7% (26) · +0.87% vs -0.63% | -3.9% (21) · -0.65% vs +0.72% | -3.9% (39) · -0.25% vs -1.52% | -5.4% (32) · -0.70% vs -4.24% | fits some markets only: made money in 4 of 7 years, beat random entries in 6; made money in 3 of 4 years Bitcoin rose and 1 of 3 years it fell |
| W120903@4h~no-spx_day. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | -37.6% (109) · -1.85% vs -2.60% | -52.3% (104) · -2.82% vs -1.23% | +32.0% (180) · +0.98% vs +0.07% | -49.4% (193) · -1.44% vs -1.22% | -34.6% (203) · -1.11% vs -1.43% | -18.3% (189) · -0.32% vs -0.57% | +3.5% (181) · +0.22% vs +0.15% | doesn't last: made money in only 2 of 7 years, beat random entries in 5; made money in 0 of 4 years Bitcoin rose and 2 of 3 years it fell |

Each cell: the year's return (trades) · per trade vs random entries with the same exit, after costs.

## Bull, bear and sideways markets

Per trade after costs (trades), by the market's state the day the trade was opened (bot/lab/regime.py; the first 200 days of history have no state).

| Strategy | Bull / Bear / Sideways | Note |
|---|---|---|
| G5@4h. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | +6.20% (20) / -1.44% (96) / +3.52% (38) | only makes money in bull and sideways markets |
| UC4~exit. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | -0.70% (232) / -0.63% (210) / +0.01% (198) | only makes money in sideways markets |
| BE1@4h~market. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | -1.16% (35) / +2.77% (33) / -0.23% (103) | only makes money in bear markets |
| W120903@4h~no-spx_day. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | -1.52% (441) / -0.17% (339) / -0.30% (379) | loses in every market state |

Can't be deep-checked (not failed): W120903@4h (needs spx_day history (funding only from 2023, stock market 2 years, open interest none)).

Finalists from the 2-year check run of 2026-12-10T03:19:23Z (code f6b0adc2690d). Market context: daily trends and Fear & Greed rebuilt since 2019 (no funding, stock market or open interest).
