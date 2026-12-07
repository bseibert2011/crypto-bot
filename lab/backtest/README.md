# Strategy lab: past-price test

Replayed 90.0 days of real Alpaca prices (2026-09-08 to 2026-12-07) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 30 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | S120726. Volume spike +4.6% on 2.5x volume, Bitcoin-up only · 5m | 5 min | $488.26 | -2.4% | 10 | 0.11 | 50.0% | 0.82 | -11.3% | 2.76% | -4.97% | new idea (not added) |
| 2 | S120712. Volume spike +4.8% on 4.4x volume, Bitcoin-up only · 15m | 15 min | $471.81 | -5.6% | 8 | 0.09 | 37.5% | 0.32 | -6.2% | -3.06% | -2.66% | new idea (not added) |
| 3 | S120704. Volume spike +3.5% on 4.6x volume, Bitcoin-up only · 15m | 15 min | $467.17 | -6.6% | 11 | 0.12 | 27.3% | 0.49 | -9.3% | -1.68% | -4.97% | new idea (not added) |
| 4 | S120727. Volume spike +4.6% on 3.7x volume, Bitcoin-up only · 5m | 5 min | $457.84 | -8.4% | 9 | 0.1 | 33.3% | 0.41 | -12.8% | -1.52% | -7.02% | new idea (not added) |
| 5 | S120721. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $440.80 | -11.8% | 62 | 0.69 | 38.7% | 0.81 | -28.0% | -6.74% | -5.47% | new idea (not added) |
| 6 | S120717. Breakout 32-candle high, 3.6x volume · 5m | 5 min | $432.58 | -13.5% | 156 | 1.73 | 30.8% | 0.85 | -33.5% | 6.36% | -18.66% | new idea (not added) |
| 7 | S120729. Breakout 24-candle high, 3.3x volume, Bitcoin-up only · 15m | 15 min | $426.63 | -14.7% | 64 | 0.71 | 35.9% | 0.7 | -25.7% | -3.14% | -11.9% | new idea (not added) |
| 8 | S120715. Volume spike +5.3% on 3.8x volume · 5m | 5 min | $422.67 | -15.5% | 9 | 0.1 | 33.3% | 0.4 | -21.1% | 0.6% | -15.97% | new idea (not added) |
| 9 | S120716. Volume spike +5.5% on 3.3x volume · 5m | 5 min | $414.59 | -17.1% | 9 | 0.1 | 33.3% | 0.31 | -22.6% | 0.94% | -17.86% | new idea (not added) |
| 10 | S120730. Breakout 41-candle high, 3.2x volume, Bitcoin-up only · 5m | 5 min | $410.01 | -18.0% | 88 | 0.98 | 29.5% | 0.71 | -29.0% | -6.63% | -12.18% | new idea (not added) |
| 11 | I. Volume spike | 5 min | $409.86 | -18.0% | 44 | 0.49 | 43.2% | 0.64 | -25.5% | -3.37% | -15.16% | active |
| 12 | N. Volume spike, tight exits | 5 min | $400.56 | -19.9% | 45 | 0.5 | 44.4% | 0.57 | -24.1% | -5.39% | -15.32% | active |
| 13 | E. Looser breakout, every 5 min | 5 min | $388.26 | -22.4% | 121 | 1.34 | 35.5% | 0.72 | -33.0% | -16.3% | -7.22% | active |
| 14 | M. Big breakouts | 5 min | $379.97 | -24.0% | 49 | 0.54 | 30.6% | 0.53 | -31.2% | -8.28% | -17.15% | active |
| 15 | B. Current bot, looks every 5 min | 5 min | $379.11 | -24.2% | 113 | 1.26 | 35.4% | 0.69 | -32.2% | -19.37% | -5.96% | active |
| 16 | F. Breakout, no filters | 15 min | $378.93 | -24.2% | 128 | 1.42 | 39.1% | 0.68 | -31.9% | -16.02% | -9.75% | active |
| 17 | K. Current entries, wide exits | 15 min | $376.63 | -24.7% | 93 | 1.03 | 34.4% | 0.68 | -31.7% | -10.04% | -16.27% | active |
| 18 | J. Current entries, tight exits | 15 min | $354.28 | -29.1% | 145 | 1.61 | 35.2% | 0.59 | -29.3% | -29.14% | 0.0% | active |
| 19 | A. Current bot | 15 min | $354.23 | -29.1% | 111 | 1.23 | 36.9% | 0.6 | -32.4% | -22.31% | -8.81% | active |
| 20 | D. Looser breakout | 15 min | $348.40 | -30.3% | 109 | 1.21 | 32.1% | 0.57 | -31.1% | -27.84% | -3.43% | active |
| 21 | G. Buy the dip | 15 min | $337.69 | -32.5% | 83 | 0.92 | 31.3% | 0.52 | -36.1% | -32.46% | 0.0% | active |
| 22 | H. Moving-average cross | 15 min | $322.47 | -35.5% | 90 | 1.0 | 37.8% | 0.48 | -35.5% | -35.51% | 0.0% | active |
| 23 | L. Current bot, only when Bitcoin is trending up | 15 min | $314.16 | -37.2% | 74 | 0.82 | 27.0% | 0.35 | -37.2% | -27.86% | -12.9% | active |

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.
