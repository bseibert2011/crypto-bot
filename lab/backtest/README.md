# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 45 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | MD2. Short: contest rules upside down, down market only | 15 min | $641.10 | +28.2% | 78 | 0.87 | 60.3% | 1.83 | -7.5% | 0.0% | 28.22% | — | — | — / — / — | 98.8% (+7%) | active |
| 2 | H120801. Short: contest rules upside down, down market only · London only | 15 min | $614.93 | +23.0% | 53 | 0.59 | 60.4% | 1.87 | -6.6% | 0.0% | 22.99% | — | — | — / — / — | 96.8% (+3%) | retired |
| 3 | H120803. Short: Momentum +2.9% in 5 candles · 15m · Asia, US morning only | 15 min | $605.68 | +21.1% | 39 | 0.43 | 43.6% | 1.51 | -9.6% | 11.24% | 8.89% | — | — | — / — / — | 83.5% (-12%) | retired |
| 4 | TD2. Short: daily downtrend, new 20-day low | 15 min | $596.12 | +19.2% | 46 | 0.51 | 50.0% | 1.57 | -13.6% | -2.36% | 22.1% | — | — | — / — / — | 91.8% (-4%) | active |
| 5 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $583.13 | +16.6% | 53 | 0.59 | 39.6% | 1.48 | -8.6% | 13.91% | 2.38% | 47.2% | 32.1% | 52.8% / 24.5% / 17.0% | 84.7% (-9%) | active |
| 6 | PF1. Volume spike (5x), futures fees | 5 min | $551.98 | +10.4% | 86 | 0.96 | 39.5% | 1.19 | -10.0% | 13.91% | -3.09% | 40.0% | 38.8% | 52.3% / 25.6% / 15.1% | 71.0% (-16%) | active |
| 7 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $550.17 | +10.0% | 46 | 0.51 | 39.1% | 1.21 | -17.1% | -6.65% | 17.87% | — | — | — / — / — | 71.4% (-20%) | active |
| 8 | R120803. Momentum (+4.8%/6 candles), futures fees · up/chop market only | 15 min | $547.47 | +9.5% | 80 | 0.89 | 35.0% | 1.15 | -13.7% | 6.46% | 2.84% | 47.5% | 38.8% | 51.2% / 42.5% / 3.8% | 68.5% (-22%) | retired |
| 9 | H120802. Volume spike (5x), futures fees · Asia, London, US morning, US afternoon only | 5 min | $544.68 | +8.9% | 83 | 0.92 | 38.6% | 1.17 | -10.5% | 13.0% | -3.6% | 39.0% | 41.5% | 53.0% / 26.5% / 15.7% | 67.7% (-18%) | retired |
| 10 | SA. Short: contest rules upside down | 15 min | $538.23 | +7.7% | 182 | 2.02 | 53.3% | 1.09 | -20.1% | -8.93% | 18.2% | — | — | — / — / — | 78.4% (-16%) | active |
| 11 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $534.70 | +6.9% | 109 | 1.21 | 34.9% | 1.08 | -18.5% | 6.46% | 0.45% | 42.2% | 42.2% | 50.9% / 38.2% / 3.6% | 63.3% (-27%) | active |
| 12 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $530.19 | +6.0% | 80 | 0.89 | 37.5% | 1.11 | -16.6% | 14.47% | -7.37% | 48.1% | 36.7% | 43.8% / 20.0% / 27.5% | 51.6% (-22%) | active |
| 13 | S120831. Short: Buy extreme fear (Fear & Greed under 24) · 5m · up/chop market | 5 min | $521.21 | +4.2% | 2 | 0.02 | 100.0% | — | -2.2% | 4.24% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 14 | S120806. Short: Breakout 10-candle high, 2.3x volume · 15m | 15 min | $520.34 | +4.1% | 208 | 2.31 | 28.8% | 1.04 | -30.3% | -15.99% | 23.88% | — | — | — / — / — | 69.5% (-22%) | new idea (not added) |
| 15 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $517.28 | +3.5% | 86 | 0.96 | 39.5% | 1.06 | -14.2% | 11.1% | -6.88% | 42.4% | 40.0% | 46.5% / 26.7% / 20.9% | 52.6% (-22%) | active |
| 16 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $516.54 | +3.3% | 61 | 0.68 | 37.7% | 1.05 | -23.1% | 20.88% | -14.54% | 29.5% | 42.6% | 24.2% / 0.0% / 25.8% | 44.9% (-40%) | active |
| 17 | S120817. Short: Momentum +3.4% in 1 candles · 5m | 5 min | $510.91 | +2.2% | 40 | 0.44 | 37.5% | 1.08 | -10.6% | 0.75% | 1.42% | — | — | — / — / — | 53.5% (-18%) | new idea (not added) |
| 18 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $509.63 | +1.9% | 109 | 1.21 | 35.8% | 1.02 | -19.8% | 1.63% | 0.3% | 44.0% | 43.1% | 52.7% / 36.4% / 5.5% | 51.0% (-30%) | active |
| 19 | S120823. Bounce after a 7% drop · 5m | 5 min | $509.07 | +1.8% | 31 | 0.34 | 48.4% | 1.06 | -17.4% | 17.0% | -12.98% | 35.5% | 12.9% | 35.5% / 16.1% / 29.0% | 47.1% (-24%) | active |
| 20 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $502.20 | +0.4% | 86 | 0.96 | 39.5% | 1.01 | -15.0% | 7.9% | -6.91% | 40.0% | 38.8% | 52.3% / 25.6% / 15.1% | 45.1% (-25%) | active |
| 21 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 22 | S120837. Volume spike +1.7% on 2.9x volume, Bitcoin-up only · 5m · up market | 5 min | $495.35 | -0.9% | 84 | 0.93 | 34.5% | 0.98 | -15.6% | -0.93% | 0.0% | 36.9% | 44.0% | 41.7% / 25.0% / 22.6% | 42.3% (-25%) | new idea (not added) |
| 23 | D120801. Short: early signs of a drop: Bitcoin's change over the last 4 hours under -0.4% and funding rate per hour (+  · 5m | 5 min | $491.76 | -1.6% | 85 | 0.94 | 50.6% | 0.96 | -14.3% | -0.6% | -1.06% | — | — | — / — / — | 45.1% (-19%) | new idea (not added) |
| 24 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $488.77 | -2.2% | 49 | 0.54 | 38.8% | 0.95 | -17.5% | 2.68% | -4.8% | 26.5% | 51.0% | 42.9% / 38.8% / 10.2% | 39.4% (-27%) | active |
| 25 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $484.43 | -3.1% | 70 | 0.78 | 37.1% | 0.94 | -17.5% | 7.75% | -10.08% | 39.7% | 39.7% | 45.7% / 24.3% / 21.4% | 35.8% (-28%) | active |
| 26 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $482.14 | -3.6% | 43 | 0.48 | 46.5% | 0.89 | -14.6% | 2.91% | -6.3% | 53.5% | 39.5% | 58.1% / 20.9% / 16.3% | 33.4% (-25%) | active |
| 27 | S120836. Short: Breakout 29-candle high, 2.2x volume, Bitcoin-up only · 15m | 15 min | $481.48 | -3.7% | 208 | 2.31 | 41.8% | 0.94 | -27.8% | -19.96% | 20.32% | — | — | — / — / — | 49.3% (-28%) | new idea (not added) |
| 28 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | 40.7% / 35.6% / 18.6% | 33.9% (-27%) | active |
| 29 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $479.72 | -4.1% | 109 | 1.21 | 33.9% | 0.95 | -23.5% | -1.63% | -2.46% | 42.2% | 42.2% | 50.9% / 38.2% / 3.6% | 39.4% (-37%) | active |
| 30 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $476.44 | -4.7% | 43 | 0.48 | 37.2% | 0.85 | -14.0% | -7.09% | 2.56% | 41.9% | 34.9% | 51.2% / 20.9% / 18.6% | 33.5% (-20%) | active |
| 31 | S120835. Short: Moving-average cross · 5m | 5 min | $475.83 | -4.8% | 105 | 1.17 | 41.0% | 0.94 | -31.0% | -18.63% | 16.96% | — | — | — / — / — | 41.7% (-34%) | new idea (not added) |
| 32 | S120815. Short: Momentum +3.5% in 4 candles, Bitcoin-up only · 5m | 5 min | $475.62 | -4.9% | 75 | 0.83 | 45.3% | 0.93 | -24.3% | -15.3% | 12.31% | — | — | — / — / — | 41.9% (-35%) | new idea (not added) |
| 33 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $471.31 | -5.7% | 59 | 0.66 | 42.4% | 0.87 | -14.8% | 2.0% | -7.58% | 47.5% | 42.4% | 40.7% / 33.9% / 20.3% | 28.9% (-29%) | active |
| 34 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $467.02 | -6.6% | 118 | 1.31 | 38.1% | 0.94 | -27.4% | 1.29% | -7.78% | 37.1% | 38.8% | 46.6% / 30.5% / 13.6% | 30.2% (-55%) | active |
| 35 | S120828. Momentum +4.6% in 4 candles, Bitcoin-up only · 5m | 5 min | $463.23 | -7.3% | 51 | 0.57 | 37.3% | 0.78 | -16.7% | -1.3% | -6.13% | 35.3% | 49.0% | 51.0% / 49.0% / 0.0% | 20.0% (-23%) | new idea (not added) |
| 36 | S120801. Daily trend: new 20-day high · 15m · chop market | 15 min | $462.88 | -7.4% | 17 | 0.19 | 35.3% | 0.39 | -12.2% | -7.42% | 0.0% | 52.9% | 29.4% | 35.3% / 0.0% / 52.9% | — | new idea (not added) |
| 37 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $458.63 | -8.3% | 231 | 2.57 | 45.5% | 0.93 | -32.3% | -19.8% | 14.37% | — | — | — / — / — | 53.4% (-33%) | active |
| 38 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $455.87 | -8.8% | 102 | 1.13 | 33.3% | 0.88 | -21.2% | -2.35% | -6.63% | 39.2% | 45.1% | 49.5% / 35.9% / 6.8% | 31.9% (-38%) | active |
| 39 | CF2. Short: crowded longs | 15 min | $454.70 | -9.1% | 116 | 1.29 | 43.1% | 0.85 | -24.1% | -9.56% | 0.55% | — | — | — / — / — | 29.0% (-30%) | active |
| 40 | SR. Short: random entries (control) | 5 min | $450.76 | -9.8% | 330 | 3.67 | 50.0% | 0.91 | -34.6% | -25.31% | 20.7% | — | — | — / — / — | 51.9% (-31%) | active |
| 41 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $446.68 | -10.7% | 65 | 0.72 | 33.8% | 0.79 | -24.0% | -0.59% | -10.13% | 41.5% | 40.0% | 53.0% / 24.2% / 13.6% | 18.1% (-32%) | active |
| 42 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $429.83 | -14.0% | 105 | 1.17 | 30.5% | 0.82 | -23.4% | -8.75% | -5.79% | 41.0% | 44.8% | 50.9% / 32.1% / 10.4% | 18.8% (-43%) | active |
| 43 | SC. Short: volume dump | 5 min | $415.84 | -16.8% | 176 | 1.96 | 47.2% | 0.8 | -27.0% | -21.7% | 6.22% | — | — | — / — / — | 21.0% (-38%) | active |
| 44 | MD1. Contest rules, up market only | 15 min | $409.32 | -18.1% | 84 | 0.93 | 41.7% | 0.7 | -23.6% | -18.14% | 0.0% | 31.0% | 36.9% | 27.4% / 11.9% / 32.1% | 7.1% (-39%) | active |
| 45 | TD1. Daily trend: new 20-day high | 15 min | $398.28 | -20.3% | 23 | 0.26 | 26.1% | 0.5 | -30.8% | -19.7% | -0.8% | 8.7% | 17.4% | 21.7% / 0.0% / 21.7% | 6.8% (-40%) | active |
| 46 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.5% | 38.4% | 48.5% / 46.5% / 4.0% | 4.6% (-54%) | active |
| 47 | U. Bounce after a drop | 5 min | $376.34 | -24.7% | 197 | 2.19 | 41.1% | 0.76 | -29.1% | -12.3% | -14.17% | 45.9% | 34.2% | 43.1% / 22.3% / 23.9% | 6.5% (-53%) | active |
| 48 | A. Current bot | 15 min | $374.16 | -25.2% | 117 | 1.3 | 41.9% | 0.67 | -30.2% | -25.17% | 0.0% | 34.2% | 38.5% | 27.4% / 11.1% / 29.1% | 2.2% (-48%) | active |
| 49 | M. Big breakouts | 5 min | $358.41 | -28.3% | 55 | 0.61 | 23.6% | 0.52 | -36.0% | -14.96% | -15.7% | 18.2% | 41.8% | 25.5% / 10.9% / 29.1% | 1.2% (-48%) | active |
| 50 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $355.29 | -28.9% | 67 | 0.74 | 29.9% | 0.47 | -33.2% | 0.0% | -28.94% | 38.8% | 46.3% | 22.9% / 2.9% / 44.3% | 0.9% (-44%) | active |
| 51 | SD. Short: falling momentum | 5 min | $354.46 | -29.1% | 316 | 3.51 | 42.7% | 0.76 | -37.2% | -29.39% | 0.4% | — | — | — / — / — | 6.1% (-57%) | active |
| 52 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $354.01 | -29.2% | 321 | 3.57 | 44.9% | 0.73 | -39.3% | -32.25% | 4.51% | — | — | — / — / — | 8.5% (-50%) | active |
| 53 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 54.6% | 34.3% | 46.8% / 46.8% / 3.7% | 1.1% (-52%) | active |
| 54 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $345.58 | -30.9% | 174 | 1.93 | 36.2% | 0.71 | -44.3% | -14.01% | -19.63% | 36.0% | 37.2% | 30.1% / 4.0% / 30.7% | 0.5% (-65%) | active |
| 55 | K. Current entries, wide exits | 15 min | $344.15 | -31.2% | 142 | 1.58 | 31.7% | 0.7 | -43.0% | -5.19% | -27.4% | 29.1% | 44.7% | 29.4% / 4.2% / 30.1% | 0.8% (-66%) | active |
| 56 | L. Current bot, only when Bitcoin is trending up | 15 min | $334.67 | -33.1% | 85 | 0.94 | 32.9% | 0.51 | -39.6% | -20.23% | -16.09% | 27.1% | 38.8% | 23.5% / 9.4% / 30.6% | 0.2% (-53%) | active |
| 57 | PF3. Contest rules, futures fees | 15 min | $329.24 | -34.1% | 195 | 2.17 | 37.9% | 0.67 | -43.0% | -12.53% | -24.72% | 29.4% | 39.7% | 25.9% / 7.6% / 26.9% | 0.0% (-65%) | active |
| 58 | SE. Short: fade a spike | 5 min | $320.85 | -35.8% | 176 | 1.96 | 40.9% | 0.59 | -40.6% | -29.24% | -9.31% | — | — | — / — / — | 0.1% (-57%) | active |
| 59 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $312.93 | -37.4% | 223 | 2.48 | 34.1% | 0.69 | -38.0% | -23.08% | -18.63% | 42.2% | 37.7% | 29.3% / 1.8% / 44.9% | 0.1% (-72%) | active |
| 60 | B. Current bot, looks every 5 min | 5 min | $307.78 | -38.4% | 204 | 2.27 | 31.4% | 0.66 | -46.0% | -14.3% | -28.17% | 34.5% | 38.4% | 26.7% / 7.8% / 28.2% | 0.1% (-74%) | active |
| 61 | CF1. Short squeeze: crowded shorts | 15 min | $288.77 | -42.2% | 290 | 3.22 | 36.2% | 0.62 | -48.3% | -9.47% | -36.21% | 34.4% | 37.2% | 17.1% / 1.4% / 31.2% | 0.0% (-72%) | active |
| 62 | D. Looser breakout | 15 min | $276.96 | -44.6% | 209 | 2.32 | 32.1% | 0.59 | -45.9% | -25.91% | -25.24% | 33.3% | 41.5% | 28.9% / 7.6% / 32.7% | 0.1% (-74%) | active |
| 63 | LA. Contest bot rules, limit buys | 15 min | $275.37 | -44.9% | 195 | 2.17 | 34.9% | 0.58 | -48.4% | -21.12% | -30.18% | 32.5% | 38.7% | 25.9% / 6.1% / 29.4% | 0.0% (-73%) | active |
| 64 | L7. Random entries, limit buys (control) | 5 min | $273.84 | -45.2% | 326 | 3.62 | 36.2% | 0.61 | -47.2% | -20.31% | -31.27% | 31.3% | 34.7% | 21.8% / 1.2% / 31.6% | 0.0% (-75%) | active |
| 65 | Q. Momentum burst | 5 min | $258.59 | -48.3% | 269 | 2.99 | 37.9% | 0.57 | -48.3% | -40.18% | -13.55% | 37.2% | 40.9% | 36.4% / 5.6% / 32.7% | 0.0% (-75%) | active |
| 66 | Y. Random entries (control) | 5 min | $257.30 | -48.5% | 314 | 3.49 | 37.6% | 0.57 | -48.8% | -27.65% | -28.88% | 30.9% | 30.9% | 18.2% / 1.0% / 29.0% | 0.0% (-75%) | active |
| 67 | X. Moving-average cross, any trend | 5 min | $256.27 | -48.8% | 295 | 3.28 | 35.3% | 0.56 | -49.6% | -32.48% | -24.1% | 34.6% | 34.9% | 21.4% / 2.7% / 25.4% | 0.0% (-75%) | active |
| 68 | E. Looser breakout, every 5 min | 5 min | $251.53 | -49.7% | 210 | 2.33 | 30.5% | 0.55 | -49.7% | -26.65% | -31.42% | 33.3% | 38.6% | 27.1% / 7.6% / 27.6% | 0.0% (-78%) | active |
| 69 | H. Moving-average cross | 15 min | $249.59 | -50.1% | 178 | 1.98 | 35.4% | 0.47 | -50.8% | -34.74% | -23.51% | 32.2% | 33.3% | 25.7% / 3.9% / 22.3% | 0.0% (-70%) | active |
| 70 | G. Buy the dip | 15 min | $245.56 | -50.9% | 169 | 1.88 | 30.2% | 0.46 | -51.4% | -31.61% | -28.19% | 30.5% | 35.9% | 20.5% / 0.0% / 27.5% | 0.0% (-73%) | active |
| 71 | W. Buy the dip, any trend | 5 min | $242.16 | -51.6% | 294 | 3.27 | 36.4% | 0.53 | -51.7% | -35.61% | -24.79% | 26.9% | 37.1% | 20.1% / 0.0% / 31.3% | 0.0% (-76%) | active |
| 72 | F. Breakout, no filters | 15 min | $236.78 | -52.6% | 219 | 2.43 | 35.2% | 0.51 | -55.7% | -28.49% | -33.77% | 31.8% | 36.9% | 24.0% / 6.8% / 26.2% | 0.0% (-78%) | active |
| 73 | J. Current entries, tight exits | 15 min | $231.11 | -53.8% | 299 | 3.32 | 31.8% | 0.5 | -53.8% | -45.31% | -15.49% | 35.8% | 34.1% | 26.8% / 6.7% / 28.4% | 0.0% (-78%) | active |
| 74 | Z. Random entries, quick exits (control) | 5 min | $214.23 | -57.1% | 581 | 6.46 | 27.5% | 0.45 | -57.1% | -57.15% | 0.0% | 34.3% | 29.8% | 20.5% / 0.3% / 20.8% | 0.0% (-76%) | active |
| 75 | P. Fast breakout, no filters, every 5 min | 5 min | $203.84 | -59.2% | 480 | 5.33 | 30.4% | 0.41 | -59.3% | -59.23% | 0.0% | 39.2% | 29.8% | 27.9% / 3.5% / 24.4% | 0.0% (-76%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120801 | MD2 | London (2-8 AM ET) | $+81.24 / $+127.18 | no |
| H120802 | PF1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $-33.11 / $-24.05 | no |
| H120803 | S120820 | Asia (7 PM-2 AM ET), US morning (8 AM-12 PM ET) | $+35.11 / $+51.72 | no |
| H120804 | SA | London (2-8 AM ET), US morning (8 AM-12 PM ET) | $+98.06 / $+90.86 | yes |
| R120801 | PF1 | market: up or chop | $+0.00 / $-24.05 | yes |
| R120803 | PF2 | market: up or chop | $+0.00 / $+20.07 | no |
