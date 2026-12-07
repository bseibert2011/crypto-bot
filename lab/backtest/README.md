# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-08 to 2026-12-07) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 39 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $494.62 | -1.1% | 87 | 0.97 | 39.1% | 0.98 | -15.0% | 6.27% | -6.91% | 40.7% | 38.4% | active |
| 2 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $480.96 | -3.8% | 109 | 1.21 | 33.9% | 0.95 | -23.5% | -1.23% | -2.61% | 42.2% | 42.2% | active |
| 3 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | active |
| 4 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $451.48 | -9.7% | 119 | 1.32 | 37.8% | 0.92 | -27.4% | -2.41% | -7.48% | 37.6% | 39.3% | active |
| 5 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $450.54 | -9.9% | 65 | 0.72 | 33.8% | 0.8 | -24.0% | 0.44% | -10.28% | 42.2% | 40.6% | active |
| 6 | S120703. Volume spike +4.7% on 2.4x volume · 5m | 5 min | $445.18 | -11.0% | 28 | 0.31 | 35.7% | 0.75 | -17.6% | -11.99% | 1.17% | 39.3% | 32.1% | new idea (not added) |
| 7 | S120725. Bounce after a 9% drop · 15m | 15 min | $444.24 | -11.2% | 34 | 0.38 | 35.3% | 0.78 | -21.7% | 0.47% | -11.57% | 32.4% | 29.4% | new idea (not added) |
| 8 | S120707. Volume spike +4.9% on 2.7x volume · 15m | 15 min | $440.33 | -11.9% | 23 | 0.26 | 34.8% | 0.58 | -14.3% | -9.31% | -2.89% | 43.5% | 39.1% | new idea (not added) |
| 9 | S120718. Bounce after a 5% drop · 5m | 5 min | $430.90 | -13.8% | 59 | 0.66 | 35.6% | 0.72 | -20.3% | 2.19% | -15.67% | 37.3% | 32.2% | new idea (not added) |
| 10 | S120716. Breakout 11-candle high, 3.3x volume, Bitcoin-up only · 15m | 15 min | $430.86 | -13.8% | 31 | 0.34 | 22.6% | 0.68 | -22.5% | -0.61% | -13.29% | 19.4% | 48.4% | new idea (not added) |
| 11 | S120724. Volume spike +1.8% on 1.7x volume · 5m | 5 min | $426.99 | -14.6% | 194 | 2.16 | 39.2% | 0.88 | -31.8% | 6.14% | -19.54% | 39.1% | 38.0% | new idea (not added) |
| 12 | S120710. Bounce after a 8% drop · 5m | 5 min | $422.94 | -15.4% | 33 | 0.37 | 27.3% | 0.68 | -22.7% | -5.66% | -10.34% | 60.6% | 24.2% | new idea (not added) |
| 13 | S120735. Breakout 34-candle high, 2.3x volume, Bitcoin-up only · 15m | 15 min | $422.55 | -15.5% | 63 | 0.7 | 31.7% | 0.72 | -35.2% | -4.55% | -11.46% | 33.3% | 31.7% | new idea (not added) |
| 14 | S120711. Volume spike +5.0% on 2.2x volume, Bitcoin-up only · 5m | 5 min | $415.66 | -16.9% | 18 | 0.2 | 22.2% | 0.44 | -16.9% | -8.72% | -8.93% | 50.0% | 38.9% | new idea (not added) |
| 15 | S120723. Momentum +4.2% in 5 candles, Bitcoin-up only · 5m | 5 min | $413.00 | -17.4% | 84 | 0.93 | 33.3% | 0.73 | -27.1% | -11.14% | -7.04% | 45.2% | 44.0% | new idea (not added) |
| 16 | U. Bounce after a drop | 5 min | $382.84 | -23.4% | 196 | 2.18 | 41.3% | 0.77 | -28.5% | -10.33% | -14.61% | 45.6% | 34.4% | active |
| 17 | A. Current bot | 15 min | $382.38 | -23.5% | 117 | 1.3 | 42.7% | 0.69 | -29.5% | -23.52% | 0.0% | 35.0% | 37.6% | active |
| 18 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.9% | 38.8% | active |
| 19 | M. Big breakouts | 5 min | $362.59 | -27.5% | 55 | 0.61 | 23.6% | 0.53 | -36.0% | -13.97% | -15.7% | 18.2% | 43.6% | active |
| 20 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 54.6% | 34.3% | active |
| 21 | K. Current entries, wide exits | 15 min | $344.55 | -31.1% | 143 | 1.59 | 32.2% | 0.7 | -42.7% | -5.08% | -27.4% | 29.4% | 44.1% | active |
| 22 | L. Current bot, only when Bitcoin is trending up | 15 min | $335.36 | -32.9% | 85 | 0.94 | 32.9% | 0.52 | -39.6% | -20.06% | -16.09% | 25.9% | 38.8% | active |
| 23 | B. Current bot, looks every 5 min | 5 min | $320.98 | -35.8% | 204 | 2.27 | 31.9% | 0.69 | -45.6% | -10.29% | -28.44% | 34.7% | 38.6% | active |
| 24 | D. Looser breakout | 15 min | $291.66 | -41.7% | 209 | 2.32 | 32.5% | 0.63 | -44.8% | -21.66% | -25.54% | 33.3% | 42.0% | active |
| 25 | E. Looser breakout, every 5 min | 5 min | $261.17 | -47.8% | 213 | 2.37 | 30.5% | 0.58 | -49.6% | -22.38% | -32.71% | 33.3% | 39.4% | active |
| 26 | W. Buy the dip, any trend | 5 min | $258.66 | -48.3% | 301 | 3.34 | 37.5% | 0.57 | -49.5% | -30.7% | -25.35% | 26.2% | 37.2% | active |
| 27 | X. Moving-average cross, any trend | 5 min | $257.85 | -48.4% | 297 | 3.3 | 35.0% | 0.57 | -49.0% | -30.69% | -25.6% | 35.4% | 33.7% | active |
| 28 | Q. Momentum burst | 5 min | $255.10 | -49.0% | 272 | 3.02 | 37.9% | 0.56 | -49.6% | -40.84% | -13.76% | 37.1% | 41.2% | active |
| 29 | G. Buy the dip | 15 min | $251.49 | -49.7% | 169 | 1.88 | 30.8% | 0.49 | -50.3% | -29.06% | -29.09% | 30.5% | 36.5% | active |
| 30 | Y. Random entries (control) | 5 min | $251.30 | -49.7% | 309 | 3.43 | 38.2% | 0.55 | -50.6% | -28.18% | -30.02% | 31.7% | 32.4% | active |
| 31 | H. Moving-average cross | 15 min | $247.54 | -50.5% | 177 | 1.97 | 35.0% | 0.46 | -50.7% | -34.38% | -24.56% | 32.0% | 33.7% | active |
| 32 | F. Breakout, no filters | 15 min | $238.38 | -52.3% | 220 | 2.44 | 34.5% | 0.52 | -55.1% | -27.44% | -34.3% | 32.1% | 37.2% | active |
| 33 | J. Current entries, tight exits | 15 min | $228.52 | -54.3% | 300 | 3.33 | 31.7% | 0.49 | -54.3% | -46.67% | -14.3% | 35.7% | 34.3% | active |
| 34 | Z. Random entries, quick exits (control) | 5 min | $219.26 | -56.1% | 588 | 6.53 | 27.9% | 0.46 | -56.4% | -56.15% | 0.0% | 33.8% | 30.4% | active |
| 35 | P. Fast breakout, no filters, every 5 min | 5 min | $198.61 | -60.3% | 480 | 5.33 | 30.4% | 0.4 | -60.3% | -60.28% | 0.0% | 39.4% | 30.8% | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.
