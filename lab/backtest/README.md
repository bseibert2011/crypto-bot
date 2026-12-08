# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 44 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $522.35 | +4.5% | 81 | 0.9 | 37.0% | 1.08 | -16.6% | 12.78% | -7.37% | 48.8% | 36.2% | 44.4% / 19.8% / 27.2% | active |
| 2 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $509.63 | +1.9% | 87 | 0.97 | 39.1% | 1.03 | -14.2% | 9.45% | -6.88% | 43.0% | 39.5% | 46.0% / 27.6% / 20.7% | active |
| 3 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $509.60 | +1.9% | 109 | 1.21 | 35.8% | 1.02 | -19.8% | 2.04% | -0.12% | 44.0% | 43.1% | 53.6% / 35.5% / 5.5% | active |
| 4 | S120823. Bounce after a 7% drop · 5m | 5 min | $509.07 | +1.8% | 31 | 0.34 | 48.4% | 1.06 | -17.4% | 17.0% | -12.98% | 35.5% | 12.9% | 35.5% / 16.1% / 29.0% | active |
| 5 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $494.62 | -1.1% | 87 | 0.97 | 39.1% | 0.98 | -15.0% | 6.27% | -6.91% | 40.7% | 38.4% | 51.7% / 26.4% / 14.9% | active |
| 6 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $488.77 | -2.2% | 49 | 0.54 | 38.8% | 0.95 | -17.5% | 2.68% | -4.8% | 26.5% | 51.0% | 42.9% / 38.8% / 10.2% | active |
| 7 | S120840. Momentum +4.1% in 1 candles, Bitcoin-up only · 15m | 15 min | $482.87 | -3.4% | 13 | 0.14 | 30.8% | 0.72 | -8.3% | -0.68% | -2.76% | 23.1% | 30.8% | 53.8% / 38.5% / 7.7% | new idea (not added) |
| 8 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $482.14 | -3.6% | 43 | 0.48 | 46.5% | 0.89 | -14.6% | 2.91% | -6.3% | 53.5% | 39.5% | 58.1% / 20.9% / 16.3% | active |
| 9 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | 40.7% / 35.6% / 18.6% | active |
| 10 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $479.69 | -4.1% | 109 | 1.21 | 33.9% | 0.95 | -23.5% | -1.23% | -2.86% | 42.2% | 42.2% | 51.8% / 37.3% / 3.6% | active |
| 11 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $477.78 | -4.4% | 43 | 0.48 | 37.2% | 0.86 | -14.0% | -6.83% | 2.56% | 41.9% | 34.9% | 51.2% / 20.9% / 18.6% | active |
| 12 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $477.26 | -4.5% | 71 | 0.79 | 36.6% | 0.91 | -17.5% | 6.16% | -10.08% | 40.6% | 39.1% | 45.1% / 25.4% / 21.1% | active |
| 13 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $471.31 | -5.7% | 59 | 0.66 | 42.4% | 0.87 | -14.8% | 2.0% | -7.58% | 47.5% | 42.4% | 40.7% / 33.9% / 20.3% | active |
| 14 | S120827. Bounce after a 8% drop, limit buys · 15m | 15 min | $468.69 | -6.3% | 15 | 0.17 | 33.3% | 0.73 | -15.5% | 6.8% | -12.23% | 40.0% | 46.7% | 40.0% / 40.0% / 20.0% | new idea (not added) |
| 15 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $468.33 | -6.3% | 65 | 0.72 | 38.5% | 0.93 | -26.0% | 11.29% | -15.84% | 30.8% | 44.6% | 22.7% / 0.0% / 31.8% | active |
| 16 | S120809. Volume spike +5.8% on 3.6x volume, Bitcoin-up only · 15m | 15 min | $468.09 | -6.4% | 8 | 0.09 | 25.0% | 0.66 | -13.9% | 2.19% | -8.39% | 0.0% | 50.0% | 62.5% / 37.5% / 0.0% | new idea (not added) |
| 17 | S120812. Buy the dip, RSI under 27, Bitcoin-up only, limit buys · 5m | 5 min | $462.79 | -7.4% | 33 | 0.37 | 42.4% | 0.62 | -13.4% | -7.8% | 0.39% | 42.4% | 33.3% | 33.3% / 0.0% / 30.3% | new idea (not added) |
| 18 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $457.46 | -8.5% | 102 | 1.13 | 33.3% | 0.89 | -21.2% | -1.58% | -7.04% | 40.2% | 45.1% | 50.5% / 35.0% / 6.8% | active |
| 19 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $454.93 | -9.0% | 118 | 1.31 | 38.1% | 0.92 | -27.4% | -1.41% | -7.71% | 37.6% | 38.5% | 46.2% / 31.1% / 13.4% | active |
| 20 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $449.17 | -10.2% | 65 | 0.72 | 33.8% | 0.8 | -24.0% | 0.44% | -10.56% | 43.8% | 39.1% | 54.5% / 24.2% / 12.1% | active |
| 21 | S120831. Volume spike +4.9% on 3.0x volume · 5m | 5 min | $435.14 | -13.0% | 28 | 0.31 | 17.9% | 0.59 | -17.0% | -7.52% | -5.9% | 46.4% | 50.0% | 60.7% / 39.3% / 0.0% | new idea (not added) |
| 22 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $429.76 | -14.1% | 105 | 1.17 | 30.5% | 0.82 | -23.4% | -8.37% | -6.2% | 41.0% | 44.8% | 51.9% / 31.1% / 10.4% | active |
| 23 | S120829. Breakout 26-candle high, 2.8x volume, limit buys · 15m | 15 min | $424.22 | -15.2% | 97 | 1.08 | 29.9% | 0.83 | -34.6% | 12.44% | -24.54% | 32.0% | 46.4% | 32.3% / 7.1% / 25.3% | new idea (not added) |
| 24 | S120801. Momentum +2.8% in 2 candles · 15m | 15 min | $424.13 | -15.2% | 116 | 1.29 | 34.5% | 0.86 | -42.2% | 5.57% | -19.65% | 45.2% | 38.3% | 46.2% / 38.5% / 9.4% | new idea (not added) |
| 25 | S120824. Momentum +3.6% in 5 candles, limit buys · 15m | 15 min | $422.09 | -15.6% | 37 | 0.41 | 27.0% | 0.54 | -24.8% | -11.37% | -4.76% | 32.4% | 40.5% | 28.9% / 7.9% / 44.7% | new idea (not added) |
| 26 | S120805. Volume spike +5.4% on 2.3x volume · 5m | 5 min | $409.79 | -18.0% | 21 | 0.23 | 19.0% | 0.44 | -18.0% | -12.17% | -6.68% | 42.9% | 38.1% | 42.9% / 57.1% / 0.0% | new idea (not added) |
| 27 | S120839. Breakout 47-candle high, 3.1x volume, Bitcoin-up only · 5m | 5 min | $407.12 | -18.6% | 88 | 0.98 | 30.7% | 0.71 | -32.8% | -9.29% | -10.24% | 22.7% | 35.2% | 25.0% / 3.4% / 22.7% | new idea (not added) |
| 28 | U. Bounce after a drop | 5 min | $382.84 | -23.4% | 196 | 2.18 | 41.3% | 0.77 | -28.5% | -10.46% | -14.49% | 45.6% | 34.4% | 43.9% / 21.9% / 24.0% | active |
| 29 | A. Current bot | 15 min | $379.30 | -24.1% | 118 | 1.31 | 42.4% | 0.69 | -30.1% | -24.04% | -0.13% | 34.7% | 38.1% | 27.1% / 11.0% / 28.8% | active |
| 30 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.9% | 38.8% | 48.5% / 46.5% / 4.0% | active |
| 31 | M. Big breakouts | 5 min | $362.59 | -27.5% | 55 | 0.61 | 23.6% | 0.53 | -36.0% | -13.97% | -15.7% | 18.2% | 43.6% | 27.3% / 9.1% / 29.1% | active |
| 32 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 54.6% | 34.3% | 46.8% / 46.8% / 3.7% | active |
| 33 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $350.34 | -29.9% | 174 | 1.93 | 36.8% | 0.72 | -44.0% | -12.65% | -19.78% | 36.6% | 36.6% | 29.7% / 4.0% / 30.9% | active |
| 34 | K. Current entries, wide exits | 15 min | $346.78 | -30.6% | 142 | 1.58 | 32.4% | 0.7 | -42.9% | -4.36% | -27.48% | 29.6% | 44.4% | 29.2% / 4.2% / 29.9% | active |
| 35 | L. Current bot, only when Bitcoin is trending up | 15 min | $335.36 | -32.9% | 85 | 0.94 | 32.9% | 0.52 | -39.6% | -20.06% | -16.09% | 25.9% | 38.8% | 23.5% / 8.2% / 29.4% | active |
| 36 | B. Current bot, looks every 5 min | 5 min | $320.62 | -35.9% | 204 | 2.27 | 31.9% | 0.69 | -45.7% | -10.22% | -28.57% | 34.7% | 38.6% | 26.7% / 7.3% / 28.2% | active |
| 37 | D. Looser breakout | 15 min | $285.83 | -42.8% | 209 | 2.32 | 32.5% | 0.61 | -45.0% | -23.19% | -25.58% | 33.3% | 42.0% | 28.9% / 7.1% / 32.7% | active |
| 38 | LA. Contest bot rules, limit buys | 15 min | $278.15 | -44.4% | 196 | 2.18 | 35.2% | 0.59 | -48.1% | -20.0% | -30.46% | 33.0% | 38.7% | 25.8% / 6.1% / 29.3% | active |
| 39 | X. Moving-average cross, any trend | 5 min | $265.74 | -46.9% | 299 | 3.32 | 35.8% | 0.59 | -47.5% | -28.15% | -26.03% | 36.1% | 33.8% | 21.7% / 2.3% / 24.7% | active |
| 40 | L7. Random entries, limit buys (control) | 5 min | $265.64 | -46.9% | 323 | 3.59 | 36.8% | 0.59 | -47.4% | -22.35% | -31.58% | 31.6% | 34.7% | 21.4% / 1.2% / 31.3% | active |
| 41 | E. Looser breakout, every 5 min | 5 min | $259.21 | -48.2% | 212 | 2.36 | 30.7% | 0.57 | -49.3% | -23.46% | -32.27% | 33.0% | 39.6% | 26.9% / 7.1% / 28.3% | active |
| 42 | Q. Momentum burst | 5 min | $255.14 | -49.0% | 272 | 3.02 | 37.9% | 0.56 | -49.6% | -40.9% | -13.66% | 37.1% | 41.2% | 36.4% / 5.5% / 32.7% | active |
| 43 | W. Buy the dip, any trend | 5 min | $252.92 | -49.4% | 299 | 3.32 | 37.5% | 0.56 | -49.9% | -31.8% | -25.83% | 25.8% | 38.1% | 21.1% / 0.0% / 28.4% | active |
| 44 | H. Moving-average cross | 15 min | $247.32 | -50.5% | 177 | 1.97 | 35.0% | 0.47 | -50.7% | -34.06% | -24.98% | 32.0% | 34.3% | 25.7% / 3.9% / 21.8% | active |
| 45 | G. Buy the dip | 15 min | $243.91 | -51.2% | 169 | 1.88 | 30.2% | 0.46 | -51.5% | -31.01% | -29.29% | 30.7% | 36.7% | 20.7% / 0.0% / 26.6% | active |
| 46 | F. Breakout, no filters | 15 min | $241.98 | -51.6% | 220 | 2.44 | 35.5% | 0.52 | -55.4% | -26.86% | -33.83% | 32.1% | 36.7% | 24.0% / 6.8% / 25.8% | active |
| 47 | Y. Random entries (control) | 5 min | $240.91 | -51.8% | 309 | 3.43 | 36.9% | 0.52 | -52.2% | -29.68% | -31.48% | 31.4% | 31.4% | 18.1% / 1.0% / 28.5% | active |
| 48 | J. Current entries, tight exits | 15 min | $237.96 | -52.4% | 301 | 3.34 | 31.9% | 0.51 | -53.1% | -43.29% | -16.08% | 35.5% | 34.9% | 26.9% / 6.3% / 28.6% | active |
| 49 | Z. Random entries, quick exits (control) | 5 min | $215.43 | -56.9% | 586 | 6.51 | 27.5% | 0.45 | -57.0% | -56.91% | 0.0% | 33.8% | 30.2% | 20.6% / 0.3% / 20.5% | active |
| 50 | P. Fast breakout, no filters, every 5 min | 5 min | $205.46 | -58.9% | 483 | 5.37 | 30.6% | 0.42 | -58.9% | -58.91% | 0.0% | 38.9% | 30.6% | 28.4% / 3.5% / 24.0% | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.
