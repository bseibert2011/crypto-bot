# Strategy lab: past-price test

Replayed 90.0 days of real Alpaca prices (2026-09-08 to 2026-12-07) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 33 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | S120706. Volume spike +5.3% on 2.2x volume, Bitcoin-up only · 5m | 5 min | $507.84 | +1.6% | 8 | 0.09 | 50.0% | 1.16 | -7.9% | 4.32% | -2.64% | 25.0% | 62.5% | new idea (not added) |
| 2 | S120705. Volume spike +4.3% on 3.2x volume, Bitcoin-up only · 15m | 15 min | $485.93 | -2.8% | 9 | 0.1 | 22.2% | 0.66 | -6.8% | -0.36% | -2.46% | 55.6% | 44.4% | new idea (not added) |
| 3 | S120729. Volume spike +4.7% on 5.0x volume · 15m | 15 min | $444.60 | -11.1% | 13 | 0.14 | 53.8% | 0.54 | -15.9% | -1.15% | -10.05% | 38.5% | 61.5% | new idea (not added) |
| 4 | S120713. Volume spike +3.3% on 3.3x volume · 5m | 5 min | $443.19 | -11.4% | 30 | 0.33 | 36.7% | 0.78 | -26.3% | 8.99% | -18.67% | 46.7% | 30.0% | new idea (not added) |
| 5 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $430.32 | -13.9% | 62 | 0.69 | 38.7% | 0.81 | -32.1% | -7.68% | -6.77% | 51.7% | 23.3% | active |
| 6 | S120721. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $430.32 | -13.9% | 62 | 0.69 | 38.7% | 0.81 | -32.1% | -7.68% | -6.77% | 51.7% | 23.3% | active |
| 7 | S120707. Breakout 35-candle high, 3.0x volume, Bitcoin-up only · 5m | 5 min | $421.15 | -15.8% | 62 | 0.69 | 25.8% | 0.57 | -24.2% | -6.14% | -10.26% | 32.3% | 43.5% | new idea (not added) |
| 8 | I. Volume spike | 5 min | $409.86 | -18.0% | 44 | 0.49 | 43.2% | 0.64 | -25.5% | -3.37% | -15.16% | 45.5% | 43.2% | active |
| 9 | N. Volume spike, tight exits | 5 min | $400.56 | -19.9% | 45 | 0.5 | 44.4% | 0.57 | -24.1% | -5.39% | -15.32% | 51.1% | 40.0% | active |
| 10 | S120730. Buy the dip, RSI under 35, Bitcoin-up only · 15m | 15 min | $383.77 | -23.2% | 53 | 0.59 | 32.1% | 0.51 | -27.5% | -18.09% | -6.3% | 28.3% | 34.0% | new idea (not added) |
| 11 | M. Big breakouts | 5 min | $379.97 | -24.0% | 49 | 0.54 | 30.6% | 0.53 | -31.2% | -8.28% | -17.15% | 28.6% | 36.7% | active |
| 12 | S120711. Breakout 13-candle high, 3.1x volume, Bitcoin-up only · 5m | 5 min | $363.63 | -27.3% | 43 | 0.48 | 9.3% | 0.34 | -30.7% | -19.48% | -9.68% | 23.3% | 34.9% | new idea (not added) |
| 13 | S120726. Buy the dip, RSI under 24, Bitcoin-up only · 5m | 5 min | $362.01 | -27.6% | 99 | 1.1 | 31.3% | 0.48 | -32.6% | -15.39% | -14.43% | 29.3% | 32.3% | new idea (not added) |
| 14 | S120702. Breakout 44-candle high, 4.0x volume · 15m | 15 min | $356.48 | -28.7% | 158 | 1.76 | 34.2% | 0.69 | -42.8% | -3.71% | -25.96% | 31.2% | 33.8% | new idea (not added) |
| 15 | A. Current bot | 15 min | $354.23 | -29.1% | 111 | 1.23 | 36.9% | 0.6 | -32.4% | -22.36% | -8.75% | 33.3% | 37.8% | active |
| 16 | S120717. Moving-average cross, Bitcoin-up only · 5m | 5 min | $352.95 | -29.4% | 65 | 0.72 | 27.7% | 0.58 | -41.7% | -0.95% | -28.73% | 33.8% | 30.8% | new idea (not added) |
| 17 | K. Current entries, wide exits | 15 min | $325.69 | -34.9% | 112 | 1.24 | 34.8% | 0.62 | -41.1% | -10.1% | -27.55% | 34.2% | 36.0% | active |
| 18 | L. Current bot, only when Bitcoin is trending up | 15 min | $314.16 | -37.2% | 74 | 0.82 | 27.0% | 0.35 | -37.2% | -27.86% | -12.9% | 25.7% | 44.6% | active |
| 19 | F. Breakout, no filters | 15 min | $301.08 | -39.8% | 180 | 2.0 | 34.4% | 0.6 | -46.9% | -16.13% | -28.2% | 33.7% | 32.6% | active |
| 20 | B. Current bot, looks every 5 min | 5 min | $284.37 | -43.1% | 162 | 1.8 | 32.1% | 0.58 | -50.6% | -19.42% | -29.42% | 32.5% | 38.8% | active |
| 21 | E. Looser breakout, every 5 min | 5 min | $280.10 | -44.0% | 171 | 1.9 | 29.2% | 0.58 | -51.8% | -16.35% | -33.03% | 33.1% | 34.9% | active |
| 22 | D. Looser breakout | 15 min | $241.88 | -51.6% | 165 | 1.83 | 29.7% | 0.47 | -52.4% | -27.89% | -32.91% | 34.0% | 35.8% | active |
| 23 | J. Current entries, tight exits | 15 min | $227.08 | -54.6% | 270 | 3.0 | 31.1% | 0.48 | -54.6% | -35.53% | -29.56% | 33.3% | 33.3% | active |
| 24 | G. Buy the dip | 15 min | $206.09 | -58.8% | 170 | 1.89 | 31.2% | 0.43 | -59.4% | -37.04% | -34.53% | 33.5% | 31.8% | active |
| 25 | H. Moving-average cross | 15 min | $197.93 | -60.4% | 153 | 1.7 | 34.0% | 0.39 | -60.5% | -39.58% | -34.48% | 33.3% | 37.9% | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.
