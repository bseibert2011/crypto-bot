# Strategy lab: past-price test

Replayed 90.0 days of real Alpaca prices (2026-09-08 to 2026-12-07) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.

| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | I. Volume spike | 5 min | $409.86 | -18.0% | 44 | 0.49 | 43.2% | 0.64 | -25.5% | -3.37% | -15.16% |
| 2 | E. Looser breakout, every 5 min | 5 min | $388.26 | -22.4% | 121 | 1.34 | 35.5% | 0.72 | -33.0% | -16.36% | -7.16% |
| 3 | B. Current bot, looks every 5 min | 5 min | $379.11 | -24.2% | 113 | 1.26 | 35.4% | 0.69 | -32.2% | -19.42% | -5.9% |
| 4 | F. Breakout, no filters | 15 min | $378.93 | -24.2% | 128 | 1.42 | 39.1% | 0.68 | -31.9% | -16.16% | -9.61% |
| 5 | K. Current entries, wide exits | 15 min | $377.45 | -24.5% | 94 | 1.04 | 34.0% | 0.68 | -31.7% | -9.95% | -16.17% |
| 6 | J. Current entries, tight exits | 15 min | $360.20 | -28.0% | 148 | 1.64 | 35.8% | 0.61 | -28.8% | -27.96% | 0.0% |
| 7 | A. Current bot | 15 min | $350.29 | -29.9% | 110 | 1.22 | 36.4% | 0.58 | -32.6% | -23.04% | -8.96% |
| 8 | D. Looser breakout | 15 min | $348.40 | -30.3% | 109 | 1.21 | 32.1% | 0.57 | -31.1% | -27.89% | -3.37% |
| 9 | H. Moving-average cross | 15 min | $328.48 | -34.3% | 89 | 0.99 | 38.2% | 0.49 | -34.8% | -34.3% | 0.0% |
| 10 | G. Buy the dip | 15 min | $317.29 | -36.5% | 72 | 0.8 | 29.2% | 0.42 | -36.6% | -36.54% | 0.0% |

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.
