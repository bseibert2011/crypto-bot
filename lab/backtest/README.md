# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 46 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | H120802. Short: Momentum +2.9% in 5 candles · 15m · Asia, US morning only | 15 min | $606.62 | +21.3% | 39 | 0.43 | 43.6% | 1.51 | -9.5% | 11.83% | 8.49% | — | — | — / — / — | 83.5% (-12%) | retired |
| 2 | S120815. Bounce after a 8% drop · 5m | 5 min | $570.34 | +14.1% | 72 | 0.8 | 27.8% | 1.27 | -14.3% | 4.56% | 9.09% | 35.2% | 22.5% | 47.2% / 13.9% / 16.7% | 75.7% (-17%) | new idea (not added) |
| 3 | S120804. Short: Breakout 27-candle high, 2.0x volume, Bitcoin-up only · 5m | 5 min | $553.35 | +10.7% | 71 | 0.79 | 42.3% | 1.21 | -15.2% | -6.13% | 17.9% | — | — | — / — / — | 76.2% (-15%) | new idea (not added) |
| 4 | PF1. Volume spike (5x), futures fees | 5 min | $551.98 | +10.4% | 86 | 0.96 | 39.5% | 1.19 | -10.0% | 13.91% | -3.09% | 40.0% | 38.8% | 52.3% / 25.6% / 15.1% | 71.0% (-16%) | active |
| 5 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $551.02 | +10.2% | 46 | 0.51 | 39.1% | 1.21 | -17.1% | -6.15% | 17.43% | — | — | — / — / — | 71.4% (-20%) | active |
| 6 | H120801. Volume spike (5x), futures fees · Asia, London, US morning, US afternoon only | 5 min | $544.68 | +8.9% | 83 | 0.92 | 38.6% | 1.17 | -10.5% | 13.0% | -3.6% | 39.0% | 41.5% | 53.0% / 26.5% / 15.7% | 67.7% (-18%) | retired |
| 7 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $537.55 | +7.5% | 109 | 1.21 | 34.9% | 1.08 | -18.5% | 6.9% | 0.57% | 42.2% | 42.2% | 51.8% / 37.3% / 3.6% | 64.0% (-27%) | active |
| 8 | SA. Short: contest rules upside down | 15 min | $537.40 | +7.5% | 181 | 2.01 | 53.0% | 1.09 | -20.1% | -8.74% | 17.77% | — | — | — / — / — | 78.0% (-16%) | active |
| 9 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $530.19 | +6.0% | 80 | 0.89 | 37.5% | 1.11 | -16.6% | 14.47% | -7.37% | 48.1% | 36.7% | 43.8% / 20.0% / 27.5% | 51.6% (-22%) | active |
| 10 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $517.28 | +3.5% | 86 | 0.96 | 39.5% | 1.06 | -14.2% | 11.1% | -6.88% | 42.4% | 40.0% | 46.5% / 26.7% / 20.9% | 52.6% (-22%) | active |
| 11 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $512.34 | +2.5% | 109 | 1.21 | 35.8% | 1.02 | -19.8% | 2.04% | 0.42% | 44.0% | 43.1% | 53.6% / 35.5% / 5.5% | 51.9% (-29%) | active |
| 12 | S120837. Short: Buy the dip, RSI under 35 · 15m | 15 min | $510.49 | +2.1% | 117 | 1.3 | 41.9% | 1.03 | -21.8% | -7.09% | 9.89% | — | — | — / — / — | 62.1% (-22%) | new idea (not added) |
| 13 | S120811. Short: Breakout 14-candle high, 2.3x volume · 15m | 15 min | $509.28 | +1.9% | 189 | 2.1 | 48.7% | 1.01 | -20.6% | -10.74% | 14.11% | — | — | — / — / — | 62.7% (-26%) | new idea (not added) |
| 14 | S120823. Bounce after a 7% drop · 5m | 5 min | $509.07 | +1.8% | 31 | 0.34 | 48.4% | 1.06 | -17.4% | 17.0% | -12.98% | 35.5% | 12.9% | 35.5% / 16.1% / 29.0% | 47.1% (-24%) | active |
| 15 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $502.20 | +0.4% | 86 | 0.96 | 39.5% | 1.01 | -15.0% | 7.9% | -6.91% | 40.0% | 38.8% | 52.3% / 25.6% / 15.1% | 45.1% (-25%) | active |
| 16 | S120821. Short: Moving-average cross · 5m | 5 min | $492.49 | -1.5% | 87 | 0.97 | 35.6% | 1.0 | -27.1% | -10.12% | 9.59% | — | — | — / — / — | 51.1% (-32%) | new idea (not added) |
| 17 | S120832. Bounce after a 9% drop, Bitcoin-up only, limit buys · 15m | 15 min | $491.96 | -1.6% | 3 | 0.03 | 33.3% | 0.74 | -6.0% | 4.57% | -5.91% | 33.3% | 66.7% | 66.7% / 33.3% / 0.0% | — | new idea (not added) |
| 18 | S120801. Short: Momentum +2.8% in 2 candles · 15m · US evening only | 15 min | $491.83 | -1.6% | 18 | 0.2 | 50.0% | 0.91 | -14.6% | 1.5% | -3.09% | — | — | — / — / — | — | new idea (not added) |
| 19 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $488.77 | -2.2% | 49 | 0.54 | 38.8% | 0.95 | -17.5% | 2.68% | -4.8% | 26.5% | 51.0% | 42.9% / 38.8% / 10.2% | 39.4% (-27%) | active |
| 20 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $484.43 | -3.1% | 70 | 0.78 | 37.1% | 0.94 | -17.5% | 7.75% | -10.08% | 39.7% | 39.7% | 45.7% / 24.3% / 21.4% | 35.8% (-28%) | active |
| 21 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $482.26 | -3.5% | 109 | 1.21 | 33.9% | 0.95 | -23.5% | -1.23% | -2.34% | 42.2% | 42.2% | 51.8% / 37.3% / 3.6% | 40.2% (-36%) | active |
| 22 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $482.14 | -3.6% | 43 | 0.48 | 46.5% | 0.89 | -14.6% | 2.91% | -6.3% | 53.5% | 39.5% | 58.1% / 20.9% / 16.3% | 33.4% (-25%) | active |
| 23 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | 40.7% / 35.6% / 18.6% | 33.9% (-27%) | active |
| 24 | S120803. Short: Volume spike +2.5% on 3.6x volume, Bitcoin-up only · 15m · Asia, US morning, US evening only | 15 min | $478.56 | -4.3% | 52 | 0.58 | 48.1% | 0.85 | -12.1% | -3.35% | -0.97% | — | — | — / — / — | 32.0% (-21%) | new idea (not added) |
| 25 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $477.78 | -4.4% | 43 | 0.48 | 37.2% | 0.86 | -14.0% | -6.83% | 2.56% | 41.9% | 34.9% | 51.2% / 20.9% / 18.6% | 34.7% (-20%) | active |
| 26 | S120813. Short: Breakout 28-candle high, 2.6x volume, Bitcoin-up only · 15m | 15 min | $472.90 | -5.4% | 246 | 2.73 | 45.5% | 0.93 | -27.9% | -18.68% | 16.3% | — | — | — / — / — | 49.3% (-26%) | new idea (not added) |
| 27 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $471.31 | -5.7% | 59 | 0.66 | 42.4% | 0.87 | -14.8% | 2.0% | -7.58% | 47.5% | 42.4% | 40.7% / 33.9% / 20.3% | 28.9% (-29%) | active |
| 28 | S120824. Short: Volume spike +3.0% on 4.5x volume · 15m | 15 min | $471.23 | -5.8% | 56 | 0.62 | 51.8% | 0.84 | -16.6% | -11.18% | 6.1% | — | — | — / — / — | 32.4% (-22%) | new idea (not added) |
| 29 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $464.88 | -7.0% | 66 | 0.73 | 37.9% | 0.92 | -25.9% | 8.67% | -14.44% | 30.3% | 42.4% | 23.9% / 0.0% / 31.3% | 30.1% (-47%) | active |
| 30 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $460.04 | -8.0% | 102 | 1.13 | 33.3% | 0.89 | -21.2% | -1.58% | -6.51% | 40.2% | 45.1% | 50.5% / 35.0% / 6.8% | 32.4% (-38%) | active |
| 31 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $454.59 | -9.1% | 119 | 1.32 | 37.8% | 0.92 | -27.4% | -1.41% | -7.78% | 37.6% | 38.5% | 46.2% / 31.1% / 13.4% | 24.8% (-56%) | active |
| 32 | SR. Short: random entries (control) | 5 min | $449.43 | -10.1% | 331 | 3.68 | 49.2% | 0.9 | -35.1% | -25.5% | 20.65% | — | — | — / — / — | 50.6% (-32%) | active |
| 33 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $447.31 | -10.5% | 65 | 0.72 | 33.8% | 0.79 | -24.0% | -0.59% | -10.0% | 42.2% | 39.1% | 53.0% / 24.2% / 13.6% | 18.1% (-32%) | active |
| 34 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $432.18 | -13.6% | 105 | 1.17 | 30.5% | 0.82 | -23.4% | -8.37% | -5.67% | 41.0% | 44.8% | 51.9% / 31.1% / 10.4% | 19.4% (-43%) | active |
| 35 | SC. Short: volume dump | 5 min | $410.07 | -18.0% | 177 | 1.97 | 46.9% | 0.79 | -27.0% | -22.85% | 6.31% | — | — | — / — / — | 18.8% (-40%) | active |
| 36 | U. Bounce after a drop | 5 min | $382.84 | -23.4% | 196 | 2.18 | 41.3% | 0.77 | -28.5% | -10.86% | -14.11% | 45.6% | 34.4% | 43.9% / 21.9% / 24.0% | 7.5% (-53%) | active |
| 37 | A. Current bot | 15 min | $382.09 | -23.6% | 116 | 1.29 | 42.2% | 0.69 | -30.2% | -23.58% | 0.0% | 34.5% | 38.8% | 28.4% / 10.3% / 28.4% | 3.2% (-47%) | active |
| 38 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.5% | 38.4% | 48.5% / 46.5% / 4.0% | 4.6% (-54%) | active |
| 39 | M. Big breakouts | 5 min | $358.41 | -28.3% | 55 | 0.61 | 23.6% | 0.52 | -36.0% | -14.96% | -15.7% | 18.2% | 41.8% | 25.5% / 10.9% / 29.1% | 1.2% (-48%) | active |
| 40 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $354.14 | -29.2% | 321 | 3.57 | 44.9% | 0.73 | -39.3% | -32.1% | 4.31% | — | — | — / — / — | 8.5% (-50%) | active |
| 41 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 54.6% | 34.3% | 46.8% / 46.8% / 3.7% | 1.1% (-52%) | active |
| 42 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $353.22 | -29.4% | 173 | 1.92 | 36.4% | 0.72 | -44.3% | -12.21% | -19.53% | 36.3% | 36.8% | 30.5% / 3.4% / 30.5% | 0.4% (-65%) | active |
| 43 | SD. Short: falling momentum | 5 min | $349.55 | -30.1% | 317 | 3.52 | 42.6% | 0.75 | -37.2% | -30.35% | 0.37% | — | — | — / — / — | 7.0% (-58%) | active |
| 44 | K. Current entries, wide exits | 15 min | $348.74 | -30.2% | 142 | 1.58 | 31.7% | 0.7 | -43.0% | -4.14% | -27.24% | 29.8% | 44.7% | 30.1% / 3.5% / 30.1% | 0.9% (-65%) | active |
| 45 | PF3. Contest rules, futures fees | 15 min | $335.86 | -32.8% | 194 | 2.16 | 38.1% | 0.68 | -43.0% | -10.81% | -24.68% | 29.5% | 39.9% | 26.5% / 7.1% / 26.5% | 0.1% (-65%) | active |
| 46 | L. Current bot, only when Bitcoin is trending up | 15 min | $334.67 | -33.1% | 85 | 0.94 | 32.9% | 0.51 | -39.6% | -20.23% | -16.09% | 27.1% | 38.8% | 23.5% / 9.4% / 30.6% | 0.2% (-53%) | active |
| 47 | B. Current bot, looks every 5 min | 5 min | $320.29 | -35.9% | 202 | 2.24 | 31.7% | 0.69 | -46.0% | -10.86% | -28.14% | 34.8% | 38.3% | 27.5% / 7.4% / 27.5% | 0.3% (-72%) | active |
| 48 | SE. Short: fade a spike | 5 min | $314.07 | -37.2% | 176 | 1.96 | 40.3% | 0.57 | -40.7% | -30.71% | -9.35% | — | — | — / — / — | 0.1% (-58%) | active |
| 49 | D. Looser breakout | 15 min | $283.29 | -43.3% | 208 | 2.31 | 32.2% | 0.6 | -45.2% | -24.35% | -25.11% | 33.5% | 41.7% | 29.5% / 7.1% / 32.4% | 0.2% (-74%) | active |
| 50 | LA. Contest bot rules, limit buys | 15 min | $281.24 | -43.8% | 194 | 2.16 | 35.1% | 0.59 | -48.4% | -19.48% | -30.14% | 32.6% | 38.9% | 26.5% / 5.6% / 29.1% | 0.0% (-73%) | active |
| 51 | L7. Random entries, limit buys (control) | 5 min | $259.65 | -48.1% | 316 | 3.51 | 36.1% | 0.57 | -48.3% | -25.19% | -30.59% | 32.9% | 34.2% | 20.9% / 1.3% / 32.6% | 0.0% (-76%) | active |
| 52 | Q. Momentum burst | 5 min | $259.00 | -48.2% | 269 | 2.99 | 37.9% | 0.57 | -48.2% | -40.12% | -13.5% | 37.2% | 40.9% | 36.4% / 5.6% / 32.3% | 0.0% (-75%) | active |
| 53 | W. Buy the dip, any trend | 5 min | $258.07 | -48.4% | 303 | 3.37 | 37.6% | 0.57 | -48.9% | -30.85% | -25.35% | 26.4% | 36.0% | 20.5% / 0.0% / 29.4% | 0.0% (-75%) | active |
| 54 | X. Moving-average cross, any trend | 5 min | $256.36 | -48.7% | 295 | 3.28 | 35.3% | 0.56 | -49.6% | -32.48% | -24.06% | 34.6% | 35.3% | 21.0% / 2.7% / 25.8% | 0.0% (-75%) | active |
| 55 | E. Looser breakout, every 5 min | 5 min | $256.08 | -48.8% | 211 | 2.34 | 30.3% | 0.56 | -48.9% | -23.68% | -32.89% | 33.6% | 38.9% | 27.5% / 7.1% / 28.0% | 0.0% (-78%) | active |
| 56 | G. Buy the dip | 15 min | $251.18 | -49.8% | 168 | 1.87 | 30.4% | 0.48 | -50.8% | -30.05% | -28.18% | 30.1% | 36.1% | 20.6% / 0.0% / 26.5% | 0.0% (-72%) | active |
| 57 | Y. Random entries (control) | 5 min | $250.57 | -49.9% | 310 | 3.44 | 37.4% | 0.55 | -50.0% | -28.98% | -29.44% | 31.0% | 31.3% | 17.7% / 1.0% / 30.6% | 0.0% (-75%) | active |
| 58 | H. Moving-average cross | 15 min | $249.43 | -50.1% | 177 | 1.97 | 35.0% | 0.46 | -50.8% | -34.77% | -23.52% | 32.2% | 34.5% | 25.7% / 3.9% / 22.9% | 0.0% (-70%) | active |
| 59 | F. Breakout, no filters | 15 min | $236.01 | -52.8% | 220 | 2.44 | 34.5% | 0.51 | -56.0% | -27.01% | -35.33% | 32.7% | 36.4% | 25.0% / 6.4% / 25.9% | 0.0% (-79%) | active |
| 60 | J. Current entries, tight exits | 15 min | $235.94 | -52.8% | 300 | 3.33 | 31.7% | 0.51 | -53.5% | -43.45% | -16.55% | 35.3% | 35.0% | 27.0% / 6.3% / 28.3% | 0.0% (-78%) | active |
| 61 | Z. Random entries, quick exits (control) | 5 min | $213.14 | -57.4% | 584 | 6.49 | 27.2% | 0.44 | -57.5% | -57.37% | 0.0% | 34.1% | 29.6% | 20.2% / 0.3% / 20.7% | 0.0% (-76%) | active |
| 62 | P. Fast breakout, no filters, every 5 min | 5 min | $202.46 | -59.5% | 480 | 5.33 | 30.2% | 0.41 | -59.6% | -59.51% | 0.0% | 39.2% | 30.2% | 27.9% / 3.8% / 24.0% | 0.0% (-77%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Trading-hours tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120801 | PF1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $-33.11 / $-24.05 | no |
| H120802 | S120820 | Asia (7 PM-2 AM ET), US morning (8 AM-12 PM ET) | $+35.11 / $+51.72 | no |
| H120803 | PF2 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US afternoon (12-4 PM ET) | $+41.87 / $+20.15 | yes |
| H120804 | SA | London (2-8 AM ET), US morning (8 AM-12 PM ET) | $+95.88 / $+88.98 | yes |
| H120805 | L2 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $-28.12 / $-40.19 | yes |
