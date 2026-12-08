# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 45 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | H120801. Short: Momentum +2.9% in 5 candles · 15m · Asia, US morning only | 15 min | $612.74 | +22.6% | 39 | 0.43 | 43.6% | 1.51 | -9.4% | 11.23% | 10.17% | — | — | — / — / — | 83.5% (-12%) | retired |
| 2 | S120815. Bounce after a 8% drop · 5m | 5 min | $570.34 | +14.1% | 72 | 0.8 | 27.8% | 1.27 | -14.3% | 4.56% | 9.09% | 35.2% | 22.5% | 47.2% / 13.9% / 16.7% | 75.7% (-17%) | new idea (not added) |
| 3 | S120804. Short: Breakout 27-candle high, 2.0x volume, Bitcoin-up only · 5m | 5 min | $562.37 | +12.5% | 68 | 0.76 | 42.6% | 1.27 | -13.0% | -6.03% | 19.69% | — | — | — / — / — | 81.2% (-13%) | new idea (not added) |
| 4 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $558.50 | +11.7% | 46 | 0.51 | 39.1% | 1.22 | -17.0% | -6.29% | 19.2% | — | — | — / — / — | 71.8% (-20%) | active |
| 5 | SA. Short: contest rules upside down | 15 min | $557.41 | +11.5% | 181 | 2.01 | 53.0% | 1.13 | -19.8% | -6.4% | 19.1% | — | — | — / — / — | 81.6% (-14%) | active |
| 6 | PF1. Volume spike (5x), futures fees | 5 min | $544.34 | +8.9% | 87 | 0.97 | 39.1% | 1.16 | -10.0% | 12.34% | -3.09% | 40.7% | 38.4% | 51.7% / 26.4% / 14.9% | 62.4% (-20%) | active |
| 7 | S120837. Short: Buy the dip, RSI under 35 · 15m | 15 min | $541.75 | +8.3% | 117 | 1.3 | 42.7% | 1.12 | -20.7% | -2.61% | 11.26% | — | — | — / — / — | 73.8% (-17%) | new idea (not added) |
| 8 | H120803. Volume spike (5x), futures fees · Asia, London, US morning, US afternoon only | 5 min | $537.15 | +7.4% | 84 | 0.93 | 38.1% | 1.14 | -10.5% | 11.44% | -3.6% | 39.8% | 41.0% | 52.4% / 27.4% / 15.5% | 59.7% (-21%) | retired |
| 9 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $536.13 | +7.2% | 109 | 1.21 | 34.9% | 1.08 | -18.5% | 6.9% | 0.31% | 42.2% | 42.2% | 51.8% / 37.3% / 3.6% | 64.0% (-27%) | active |
| 10 | H120802. Short: contest rules upside down · London only | 15 min | $535.79 | +7.2% | 127 | 1.41 | 53.5% | 1.11 | -24.1% | -12.8% | 22.89% | — | — | — / — / — | 74.9% (-17%) | retired |
| 11 | S120811. Short: Breakout 14-candle high, 2.3x volume · 15m | 15 min | $526.35 | +5.3% | 189 | 2.1 | 49.2% | 1.05 | -21.0% | -7.54% | 13.85% | — | — | — / — / — | 68.4% (-24%) | new idea (not added) |
| 12 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $522.35 | +4.5% | 81 | 0.9 | 37.0% | 1.08 | -16.6% | 12.78% | -7.37% | 48.8% | 36.2% | 44.4% / 19.8% / 27.2% | 51.6% (-24%) | active |
| 13 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $511.00 | +2.2% | 109 | 1.21 | 35.8% | 1.02 | -19.8% | 2.04% | 0.16% | 44.0% | 43.1% | 53.6% / 35.5% / 5.5% | 51.9% (-29%) | active |
| 14 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $509.63 | +1.9% | 87 | 0.97 | 39.1% | 1.03 | -14.2% | 9.45% | -6.88% | 43.0% | 39.5% | 46.0% / 27.6% / 20.7% | 44.4% (-27%) | active |
| 15 | S120823. Bounce after a 7% drop · 5m | 5 min | $509.07 | +1.8% | 31 | 0.34 | 48.4% | 1.06 | -17.4% | 17.0% | -12.98% | 35.5% | 12.9% | 35.5% / 16.1% / 29.0% | 47.1% (-24%) | active |
| 16 | S120813. Short: Breakout 28-candle high, 2.6x volume, Bitcoin-up only · 15m | 15 min | $503.38 | +0.7% | 245 | 2.72 | 46.1% | 1.0 | -27.1% | -15.33% | 18.91% | — | — | — / — / — | 60.6% (-21%) | new idea (not added) |
| 17 | S120821. Short: Moving-average cross · 5m | 5 min | $496.67 | -0.7% | 85 | 0.94 | 36.5% | 1.0 | -27.0% | -12.44% | 13.45% | — | — | — / — / — | 51.3% (-30%) | new idea (not added) |
| 18 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $494.62 | -1.1% | 87 | 0.97 | 39.1% | 0.98 | -15.0% | 6.27% | -6.91% | 40.7% | 38.4% | 51.7% / 26.4% / 14.9% | 38.2% (-29%) | active |
| 19 | S120832. Bounce after a 9% drop, Bitcoin-up only, limit buys · 15m | 15 min | $491.96 | -1.6% | 3 | 0.03 | 33.3% | 0.74 | -6.0% | 4.57% | -5.91% | 33.3% | 66.7% | 66.7% / 33.3% / 0.0% | — | new idea (not added) |
| 20 | S120801. Short: Momentum +2.8% in 2 candles · 15m · US evening only | 15 min | $491.83 | -1.6% | 18 | 0.2 | 50.0% | 0.91 | -14.6% | -0.67% | -0.97% | — | — | — / — / — | — | new idea (not added) |
| 21 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $488.77 | -2.2% | 49 | 0.54 | 38.8% | 0.95 | -17.5% | 2.68% | -4.8% | 26.5% | 51.0% | 42.9% / 38.8% / 10.2% | 39.4% (-27%) | active |
| 22 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $482.14 | -3.6% | 43 | 0.48 | 46.5% | 0.89 | -14.6% | 2.91% | -6.3% | 53.5% | 39.5% | 58.1% / 20.9% / 16.3% | 33.4% (-25%) | active |
| 23 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $481.00 | -3.8% | 109 | 1.21 | 33.9% | 0.95 | -23.5% | -1.23% | -2.6% | 42.2% | 42.2% | 51.8% / 37.3% / 3.6% | 40.2% (-36%) | active |
| 24 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | 40.7% / 35.6% / 18.6% | 33.9% (-27%) | active |
| 25 | S120803. Short: Volume spike +2.5% on 3.6x volume, Bitcoin-up only · 15m · Asia, US morning, US evening only | 15 min | $478.56 | -4.3% | 52 | 0.58 | 48.1% | 0.85 | -12.1% | -3.78% | -0.53% | — | — | — / — / — | 32.0% (-21%) | new idea (not added) |
| 26 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $477.78 | -4.4% | 43 | 0.48 | 37.2% | 0.86 | -14.0% | -6.83% | 2.56% | 41.9% | 34.9% | 51.2% / 20.9% / 18.6% | 34.7% (-20%) | active |
| 27 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $477.26 | -4.5% | 71 | 0.79 | 36.6% | 0.91 | -17.5% | 6.16% | -10.08% | 40.6% | 39.1% | 45.1% / 25.4% / 21.1% | 32.3% (-29%) | active |
| 28 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $471.31 | -5.7% | 59 | 0.66 | 42.4% | 0.87 | -14.8% | 2.0% | -7.58% | 47.5% | 42.4% | 40.7% / 33.9% / 20.3% | 28.9% (-29%) | active |
| 29 | S120824. Short: Volume spike +3.0% on 4.5x volume · 15m | 15 min | $471.23 | -5.8% | 56 | 0.62 | 51.8% | 0.84 | -16.6% | -11.64% | 6.67% | — | — | — / — / — | 32.4% (-22%) | new idea (not added) |
| 30 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $468.06 | -6.4% | 65 | 0.72 | 38.5% | 0.93 | -26.0% | 11.49% | -16.04% | 30.8% | 44.6% | 22.7% / 0.0% / 31.8% | 30.4% (-44%) | active |
| 31 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $458.77 | -8.2% | 102 | 1.13 | 33.3% | 0.89 | -21.2% | -1.58% | -6.77% | 40.2% | 45.1% | 50.5% / 35.0% / 6.8% | 32.4% (-38%) | active |
| 32 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $454.81 | -9.0% | 119 | 1.32 | 37.8% | 0.92 | -27.4% | -1.41% | -7.74% | 37.6% | 38.5% | 46.2% / 31.1% / 13.4% | 24.8% (-56%) | active |
| 33 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $450.58 | -9.9% | 65 | 0.72 | 33.8% | 0.8 | -24.0% | 0.44% | -10.28% | 43.8% | 39.1% | 54.5% / 24.2% / 12.1% | 19.4% (-31%) | active |
| 34 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $430.99 | -13.8% | 105 | 1.17 | 30.5% | 0.82 | -23.4% | -8.37% | -5.93% | 41.0% | 44.8% | 51.9% / 31.1% / 10.4% | 19.4% (-43%) | active |
| 35 | SR. Short: random entries (control) | 5 min | $422.54 | -15.5% | 334 | 3.71 | 49.7% | 0.84 | -35.2% | -31.2% | 22.83% | — | — | — / — / — | 40.2% (-35%) | active |
| 36 | SC. Short: volume dump | 5 min | $410.07 | -18.0% | 177 | 1.97 | 46.9% | 0.79 | -27.0% | -23.87% | 7.73% | — | — | — / — / — | 18.8% (-40%) | active |
| 37 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $396.28 | -20.7% | 320 | 3.56 | 45.6% | 0.81 | -37.5% | -25.36% | 6.18% | — | — | — / — / — | 19.0% (-46%) | active |
| 38 | U. Bounce after a drop | 5 min | $382.84 | -23.4% | 196 | 2.18 | 41.3% | 0.77 | -28.5% | -10.59% | -14.36% | 45.6% | 34.4% | 43.9% / 21.9% / 24.0% | 7.5% (-53%) | active |
| 39 | A. Current bot | 15 min | $380.73 | -23.9% | 124 | 1.38 | 41.9% | 0.7 | -31.1% | -23.16% | -0.9% | 31.5% | 40.3% | 27.4% / 9.7% / 26.6% | 3.0% (-48%) | active |
| 40 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.9% | 38.8% | 48.5% / 46.5% / 4.0% | 4.6% (-54%) | active |
| 41 | M. Big breakouts | 5 min | $362.59 | -27.5% | 55 | 0.61 | 23.6% | 0.53 | -36.0% | -13.97% | -15.7% | 18.2% | 43.6% | 27.3% / 9.1% / 29.1% | 1.4% (-47%) | active |
| 42 | SD. Short: falling momentum | 5 min | $359.47 | -28.1% | 315 | 3.5 | 43.2% | 0.77 | -37.7% | -29.23% | 1.59% | — | — | — / — / — | 9.4% (-56%) | active |
| 43 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 54.6% | 34.3% | 46.8% / 46.8% / 3.7% | 1.1% (-52%) | active |
| 44 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $349.15 | -30.2% | 174 | 1.93 | 36.8% | 0.72 | -44.1% | -12.79% | -19.93% | 36.6% | 36.6% | 30.3% / 4.0% / 30.3% | 0.6% (-65%) | active |
| 45 | K. Current entries, wide exits | 15 min | $348.48 | -30.3% | 141 | 1.57 | 31.9% | 0.71 | -43.0% | -4.14% | -27.29% | 29.1% | 44.7% | 29.4% / 3.5% / 29.4% | 0.7% (-65%) | active |
| 46 | L. Current bot, only when Bitcoin is trending up | 15 min | $335.36 | -32.9% | 85 | 0.94 | 32.9% | 0.52 | -39.6% | -20.06% | -16.09% | 25.9% | 38.8% | 23.5% / 8.2% / 29.4% | 0.2% (-53%) | active |
| 47 | PF3. Contest rules, futures fees | 15 min | $334.90 | -33.0% | 194 | 2.16 | 38.1% | 0.69 | -43.0% | -10.33% | -25.31% | 29.2% | 40.6% | 26.0% / 7.1% / 26.0% | 0.1% (-64%) | active |
| 48 | B. Current bot, looks every 5 min | 5 min | $323.10 | -35.4% | 202 | 2.24 | 31.7% | 0.7 | -46.0% | -9.45% | -28.63% | 34.5% | 38.5% | 27.0% / 7.4% / 27.0% | 0.3% (-72%) | active |
| 49 | SE. Short: fade a spike | 5 min | $314.07 | -37.2% | 176 | 1.96 | 40.3% | 0.57 | -40.7% | -30.71% | -9.35% | — | — | — / — / — | 0.1% (-58%) | active |
| 50 | D. Looser breakout | 15 min | $283.30 | -43.3% | 208 | 2.31 | 32.2% | 0.61 | -45.2% | -23.85% | -25.6% | 33.0% | 42.7% | 29.0% / 7.1% / 31.9% | 0.2% (-74%) | active |
| 51 | LA. Contest bot rules, limit buys | 15 min | $280.82 | -43.8% | 194 | 2.16 | 35.1% | 0.59 | -48.4% | -18.98% | -30.68% | 32.3% | 39.6% | 26.0% / 5.6% / 28.6% | 0.0% (-73%) | active |
| 52 | X. Moving-average cross, any trend | 5 min | $269.73 | -46.0% | 299 | 3.32 | 35.5% | 0.6 | -46.9% | -27.1% | -26.0% | 36.1% | 33.8% | 21.7% / 2.3% / 25.8% | 0.0% (-75%) | active |
| 53 | L7. Random entries, limit buys (control) | 5 min | $267.05 | -46.6% | 323 | 3.59 | 36.8% | 0.59 | -47.2% | -22.25% | -31.3% | 31.9% | 34.4% | 20.7% / 1.2% / 31.3% | 0.0% (-75%) | active |
| 54 | E. Looser breakout, every 5 min | 5 min | $262.64 | -47.5% | 214 | 2.38 | 31.3% | 0.58 | -48.3% | -22.32% | -32.38% | 33.0% | 38.7% | 26.4% / 7.4% / 27.8% | 0.0% (-78%) | active |
| 55 | W. Buy the dip, any trend | 5 min | $252.91 | -49.4% | 299 | 3.32 | 37.5% | 0.56 | -49.8% | -31.76% | -25.88% | 25.8% | 38.1% | 21.1% / 0.0% / 28.8% | 0.0% (-76%) | active |
| 56 | Q. Momentum burst | 5 min | $251.12 | -49.8% | 271 | 3.01 | 37.6% | 0.55 | -50.0% | -41.8% | -13.7% | 36.5% | 41.7% | 36.5% / 5.2% / 32.8% | 0.0% (-76%) | active |
| 57 | H. Moving-average cross | 15 min | $247.57 | -50.5% | 177 | 1.97 | 35.0% | 0.47 | -50.7% | -33.98% | -25.01% | 32.0% | 34.3% | 25.7% / 3.9% / 21.8% | 0.0% (-70%) | active |
| 58 | G. Buy the dip | 15 min | $243.53 | -51.3% | 169 | 1.88 | 30.2% | 0.46 | -51.6% | -30.98% | -29.43% | 30.7% | 36.7% | 20.7% / 0.0% / 27.2% | 0.0% (-73%) | active |
| 59 | Y. Random entries (control) | 5 min | $241.31 | -51.7% | 305 | 3.39 | 37.7% | 0.52 | -52.5% | -30.75% | -30.31% | 31.5% | 31.5% | 18.7% / 1.0% / 28.2% | 0.0% (-75%) | active |
| 60 | F. Breakout, no filters | 15 min | $239.04 | -52.2% | 219 | 2.43 | 34.7% | 0.52 | -56.2% | -25.94% | -35.45% | 31.8% | 37.3% | 23.6% / 6.4% / 25.9% | 0.0% (-78%) | active |
| 61 | J. Current entries, tight exits | 15 min | $229.70 | -54.1% | 301 | 3.34 | 31.6% | 0.49 | -54.1% | -45.64% | -15.49% | 35.5% | 34.6% | 26.6% / 6.6% / 28.2% | 0.0% (-78%) | active |
| 62 | Z. Random entries, quick exits (control) | 5 min | $213.69 | -57.3% | 576 | 6.4 | 28.0% | 0.44 | -57.6% | -57.26% | 0.0% | 34.2% | 30.0% | 20.8% / 0.3% / 21.0% | 0.0% (-75%) | active |
| 63 | P. Fast breakout, no filters, every 5 min | 5 min | $199.81 | -60.0% | 478 | 5.31 | 30.5% | 0.4 | -60.3% | -60.04% | 0.0% | 39.3% | 31.0% | 28.0% / 3.6% / 24.3% | 0.0% (-76%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Trading-hours tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120801 | S120820 | Asia (7 PM-2 AM ET), US morning (8 AM-12 PM ET) | $+35.11 / $+51.82 | no |
| H120802 | SA | London (2-8 AM ET) | $+69.53 / $+90.50 | no |
| H120803 | PF1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $-32.65 / $-23.71 | no |
| H120804 | PF2 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US afternoon (12-4 PM ET) | $+41.87 / $+20.15 | yes |
| H120805 | L2 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $-27.71 / $-39.59 | yes |
