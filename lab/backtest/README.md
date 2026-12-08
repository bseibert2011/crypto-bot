# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 44 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $558.47 | +11.7% | 46 | 0.51 | 39.1% | 1.22 | -17.0% | -6.39% | 19.32% | — | — | — / — / — | active |
| 2 | PF1. Volume spike (5x), futures fees | 5 min | $544.34 | +8.9% | 87 | 0.97 | 39.1% | 1.16 | -10.0% | 12.34% | -3.09% | 40.7% | 38.4% | 51.7% / 26.4% / 14.9% | active |
| 3 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $535.40 | +7.1% | 109 | 1.21 | 34.9% | 1.08 | -18.5% | 6.9% | 0.17% | 42.2% | 42.2% | 51.8% / 37.3% / 3.6% | active |
| 4 | SA. Short: contest rules upside down | 15 min | $523.55 | +4.7% | 183 | 2.03 | 52.5% | 1.05 | -20.2% | -12.34% | 19.45% | — | — | — / — / — | active |
| 5 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $522.35 | +4.5% | 81 | 0.9 | 37.0% | 1.08 | -16.6% | 12.78% | -7.37% | 48.8% | 36.2% | 44.4% / 19.8% / 27.2% | active |
| 6 | S120815. Short: Momentum +2.6% in 4 candles · 5m | 5 min | $520.65 | +4.1% | 144 | 1.6 | 50.7% | 1.05 | -20.4% | -13.57% | 20.49% | — | — | — / — / — | new idea (not added) |
| 7 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $510.30 | +2.1% | 109 | 1.21 | 35.8% | 1.02 | -19.8% | 2.04% | 0.02% | 44.0% | 43.1% | 53.6% / 35.5% / 5.5% | active |
| 8 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $509.63 | +1.9% | 87 | 0.97 | 39.1% | 1.03 | -14.2% | 9.45% | -6.88% | 43.0% | 39.5% | 46.0% / 27.6% / 20.7% | active |
| 9 | S120823. Bounce after a 7% drop · 5m | 5 min | $509.07 | +1.8% | 31 | 0.34 | 48.4% | 1.06 | -17.4% | 17.0% | -12.98% | 35.5% | 12.9% | 35.5% / 16.1% / 29.0% | active |
| 10 | S120813. Momentum +3.9% in 2 candles, limit buys · 5m | 5 min | $508.55 | +1.7% | 69 | 0.77 | 43.5% | 1.03 | -20.9% | 17.96% | -13.78% | 41.2% | 32.4% | 33.3% / 14.5% / 33.3% | new idea (not added) |
| 11 | S120808. Volume spike +4.6% on 3.0x volume, Bitcoin-up only · 5m | 5 min | $506.07 | +1.2% | 16 | 0.18 | 43.8% | 1.06 | -11.0% | 1.11% | 0.1% | 31.2% | 56.2% | 50.0% / 50.0% / 0.0% | new idea (not added) |
| 12 | S120803. Short: Volume spike +2.5% on 3.6x volume, Bitcoin-up only · 15m | 15 min | $497.41 | -0.5% | 58 | 0.64 | 50.0% | 0.98 | -14.6% | -7.28% | 7.29% | — | — | — / — / — | new idea (not added) |
| 13 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $494.62 | -1.1% | 87 | 0.97 | 39.1% | 0.98 | -15.0% | 6.27% | -6.91% | 40.7% | 38.4% | 51.7% / 26.4% / 14.9% | active |
| 14 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $488.77 | -2.2% | 49 | 0.54 | 38.8% | 0.95 | -17.5% | 2.68% | -4.8% | 26.5% | 51.0% | 42.9% / 38.8% / 10.2% | active |
| 15 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $482.14 | -3.6% | 43 | 0.48 | 46.5% | 0.89 | -14.6% | 2.91% | -6.3% | 53.5% | 39.5% | 58.1% / 20.9% / 16.3% | active |
| 16 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | 40.7% / 35.6% / 18.6% | active |
| 17 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $480.35 | -3.9% | 109 | 1.21 | 33.9% | 0.95 | -23.5% | -1.23% | -2.73% | 42.2% | 42.2% | 51.8% / 37.3% / 3.6% | active |
| 18 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $477.78 | -4.4% | 43 | 0.48 | 37.2% | 0.86 | -14.0% | -6.83% | 2.56% | 41.9% | 34.9% | 51.2% / 20.9% / 18.6% | active |
| 19 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $477.26 | -4.5% | 71 | 0.79 | 36.6% | 0.91 | -17.5% | 6.16% | -10.08% | 40.6% | 39.1% | 45.1% / 25.4% / 21.1% | active |
| 20 | S120819. Short: Moving-average cross, Bitcoin-up only · 5m | 5 min | $476.28 | -4.7% | 140 | 1.56 | 12.9% | 0.91 | -20.6% | -6.61% | 2.0% | — | — | — / — / — | new idea (not added) |
| 21 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $471.31 | -5.7% | 59 | 0.66 | 42.4% | 0.87 | -14.8% | 2.0% | -7.58% | 47.5% | 42.4% | 40.7% / 33.9% / 20.3% | active |
| 22 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $467.61 | -6.5% | 65 | 0.72 | 38.5% | 0.93 | -26.0% | 11.16% | -15.87% | 30.8% | 44.6% | 22.7% / 0.0% / 31.8% | active |
| 23 | S120811. Bounce after a 9% drop · 15m | 15 min | $465.24 | -7.0% | 39 | 0.43 | 46.2% | 0.79 | -15.3% | -4.61% | -2.45% | 35.9% | 23.1% | 43.6% / 30.8% / 10.3% | new idea (not added) |
| 24 | S120814. Volume spike +5.7% on 3.0x volume · 5m | 5 min | $465.16 | -7.0% | 19 | 0.21 | 21.1% | 0.66 | -11.1% | -5.86% | -1.18% | 36.8% | 57.9% | 52.6% / 47.4% / 0.0% | new idea (not added) |
| 25 | SR. Short: random entries (control) | 5 min | $464.83 | -7.0% | 335 | 3.72 | 50.4% | 0.93 | -33.6% | -23.42% | 21.4% | — | — | — / — / — | active |
| 26 | S120802. Breakout 14-candle high, 3.2x volume, Bitcoin-up only · 15m | 15 min | $462.24 | -7.5% | 80 | 0.89 | 35.0% | 0.89 | -28.1% | 12.43% | -17.77% | 23.8% | 42.5% | 23.8% / 10.0% / 30.0% | new idea (not added) |
| 27 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $458.12 | -8.4% | 102 | 1.13 | 33.3% | 0.89 | -21.2% | -1.58% | -6.9% | 40.2% | 45.1% | 50.5% / 35.0% / 6.8% | active |
| 28 | S120830. Bounce after a 8% drop · 15m | 15 min | $455.06 | -9.0% | 46 | 0.51 | 26.1% | 0.79 | -18.9% | -6.42% | -2.74% | 45.7% | 28.3% | 45.7% / 28.3% / 19.6% | new idea (not added) |
| 29 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $454.76 | -9.1% | 118 | 1.31 | 38.1% | 0.92 | -27.4% | -1.41% | -7.75% | 37.6% | 38.5% | 46.2% / 31.1% / 13.4% | active |
| 30 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $449.88 | -10.0% | 65 | 0.72 | 33.8% | 0.8 | -24.0% | 0.44% | -10.42% | 43.8% | 39.1% | 54.5% / 24.2% / 12.1% | active |
| 31 | S120804. Short: Moving-average cross, Bitcoin-up only · 15m | 15 min | $448.84 | -10.2% | 238 | 2.64 | 42.4% | 0.84 | -16.5% | -10.57% | 0.38% | — | — | — / — / — | new idea (not added) |
| 32 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $430.38 | -13.9% | 105 | 1.17 | 30.5% | 0.82 | -23.4% | -8.37% | -6.06% | 41.0% | 44.8% | 51.9% / 31.1% / 10.4% | active |
| 33 | SC. Short: volume dump | 5 min | $410.07 | -18.0% | 177 | 1.97 | 46.9% | 0.79 | -27.0% | -24.03% | 7.95% | — | — | — / — / — | active |
| 34 | U. Bounce after a drop | 5 min | $382.84 | -23.4% | 196 | 2.18 | 41.3% | 0.77 | -28.5% | -10.72% | -14.24% | 45.6% | 34.4% | 43.9% / 21.9% / 24.0% | active |
| 35 | A. Current bot | 15 min | $379.30 | -24.1% | 118 | 1.31 | 42.4% | 0.69 | -30.1% | -24.14% | 0.0% | 34.7% | 38.1% | 27.1% / 11.0% / 28.8% | active |
| 36 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.9% | 38.8% | 48.5% / 46.5% / 4.0% | active |
| 37 | M. Big breakouts | 5 min | $362.59 | -27.5% | 55 | 0.61 | 23.6% | 0.53 | -36.0% | -13.97% | -15.7% | 18.2% | 43.6% | 27.3% / 9.1% / 29.1% | active |
| 38 | SD. Short: falling momentum | 5 min | $359.79 | -28.0% | 315 | 3.5 | 43.2% | 0.77 | -37.7% | -29.34% | 1.84% | — | — | — / — / — | active |
| 39 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $359.17 | -28.2% | 321 | 3.57 | 44.9% | 0.74 | -39.6% | -32.71% | 6.76% | — | — | — / — / — | active |
| 40 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 54.6% | 34.3% | 46.8% / 46.8% / 3.7% | active |
| 41 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $350.39 | -29.9% | 174 | 1.93 | 36.8% | 0.72 | -44.0% | -12.65% | -19.77% | 36.6% | 36.6% | 29.7% / 4.0% / 30.9% | active |
| 42 | K. Current entries, wide exits | 15 min | $346.79 | -30.6% | 142 | 1.58 | 32.4% | 0.7 | -42.9% | -4.48% | -27.39% | 29.6% | 44.4% | 29.2% / 4.2% / 29.9% | active |
| 43 | L. Current bot, only when Bitcoin is trending up | 15 min | $335.36 | -32.9% | 85 | 0.94 | 32.9% | 0.52 | -39.6% | -20.06% | -16.09% | 25.9% | 38.8% | 23.5% / 8.2% / 29.4% | active |
| 44 | PF3. Contest rules, futures fees | 15 min | $331.63 | -33.7% | 196 | 2.18 | 38.3% | 0.68 | -42.8% | -11.27% | -25.25% | 29.9% | 39.7% | 25.8% / 7.6% / 26.8% | active |
| 45 | B. Current bot, looks every 5 min | 5 min | $320.24 | -36.0% | 204 | 2.27 | 31.9% | 0.69 | -45.8% | -10.36% | -28.55% | 34.7% | 38.6% | 26.7% / 7.3% / 28.2% | active |
| 46 | SE. Short: fade a spike | 5 min | $314.07 | -37.2% | 176 | 1.96 | 40.3% | 0.57 | -40.7% | -30.71% | -9.35% | — | — | — / — / — | active |
| 47 | D. Looser breakout | 15 min | $285.38 | -42.9% | 209 | 2.32 | 32.5% | 0.61 | -45.0% | -23.28% | -25.6% | 33.3% | 42.0% | 28.9% / 7.1% / 32.7% | active |
| 48 | LA. Contest bot rules, limit buys | 15 min | $277.78 | -44.4% | 196 | 2.18 | 35.2% | 0.59 | -48.1% | -20.0% | -30.55% | 33.0% | 38.7% | 25.8% / 6.1% / 29.3% | active |
| 49 | X. Moving-average cross, any trend | 5 min | $269.71 | -46.1% | 299 | 3.32 | 35.5% | 0.6 | -46.9% | -27.13% | -25.97% | 35.8% | 34.1% | 21.7% / 2.3% / 26.1% | active |
| 50 | L7. Random entries, limit buys (control) | 5 min | $265.94 | -46.8% | 327 | 3.63 | 36.4% | 0.59 | -47.7% | -21.32% | -32.4% | 31.2% | 34.6% | 21.1% / 1.2% / 31.2% | active |
| 51 | E. Looser breakout, every 5 min | 5 min | $259.21 | -48.2% | 212 | 2.36 | 30.7% | 0.57 | -49.3% | -23.58% | -32.16% | 33.0% | 39.6% | 26.9% / 7.1% / 28.3% | active |
| 52 | W. Buy the dip, any trend | 5 min | $252.92 | -49.4% | 299 | 3.32 | 37.5% | 0.56 | -49.9% | -31.75% | -25.89% | 25.8% | 38.1% | 21.1% / 0.0% / 28.4% | active |
| 53 | Q. Momentum burst | 5 min | $251.12 | -49.8% | 271 | 3.01 | 37.6% | 0.55 | -50.0% | -41.87% | -13.6% | 36.5% | 41.7% | 36.5% / 5.2% / 32.8% | active |
| 54 | H. Moving-average cross | 15 min | $247.39 | -50.5% | 177 | 1.97 | 35.0% | 0.47 | -50.7% | -34.12% | -24.9% | 32.0% | 34.3% | 25.7% / 3.9% / 21.8% | active |
| 55 | G. Buy the dip | 15 min | $243.96 | -51.2% | 169 | 1.88 | 30.2% | 0.47 | -51.4% | -30.62% | -29.67% | 30.7% | 36.7% | 20.7% / 0.0% / 27.2% | active |
| 56 | F. Breakout, no filters | 15 min | $242.20 | -51.6% | 220 | 2.44 | 35.5% | 0.52 | -55.4% | -26.86% | -33.77% | 32.1% | 36.7% | 24.0% / 6.8% / 25.8% | active |
| 57 | Y. Random entries (control) | 5 min | $240.91 | -51.8% | 312 | 3.47 | 37.5% | 0.53 | -52.5% | -29.97% | -31.2% | 30.8% | 30.8% | 18.6% / 1.0% / 27.6% | active |
| 58 | J. Current entries, tight exits | 15 min | $237.96 | -52.4% | 301 | 3.34 | 31.9% | 0.51 | -53.1% | -43.29% | -16.08% | 35.5% | 34.9% | 26.9% / 6.3% / 28.6% | active |
| 59 | Z. Random entries, quick exits (control) | 5 min | $212.88 | -57.4% | 587 | 6.52 | 27.3% | 0.44 | -57.9% | -57.42% | 0.0% | 33.7% | 30.2% | 20.3% / 0.3% / 20.3% | active |
| 60 | P. Fast breakout, no filters, every 5 min | 5 min | $199.62 | -60.1% | 478 | 5.31 | 30.5% | 0.4 | -60.1% | -60.08% | 0.0% | 39.5% | 30.8% | 28.0% / 3.6% / 24.3% | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.
