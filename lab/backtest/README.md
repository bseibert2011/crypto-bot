# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 47 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $733.40 | +46.7% | 79 | 0.88 | 51.9% | 1.85 | -13.1% | 23.7% | 18.58% | — | — | — / — / — | 99.6% (+18%) | active |
| 2 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $699.12 | +39.8% | 83 | 0.92 | 53.0% | 1.73 | -13.0% | 15.43% | 21.14% | — | — | — / — / — | 99.4% (+14%) | active |
| 3 | H120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · US morning, US afternoon only | 5 min | $661.45 | +32.3% | 79 | 0.88 | 51.9% | 1.61 | -12.3% | 16.31% | 13.74% | — | — | — / — / — | 98.7% (+9%) | retired |
| 4 | MD2. Short: contest rules upside down, down market only | 15 min | $649.58 | +29.9% | 78 | 0.87 | 60.3% | 1.83 | -7.5% | 0.0% | 29.92% | — | — | — / — / — | 98.8% (+7%) | active |
| 5 | H120802. Short: contest rules upside down, down market only · London only | 15 min | $622.03 | +24.4% | 53 | 0.59 | 60.4% | 1.87 | -6.6% | 0.0% | 24.41% | — | — | — / — / — | 96.8% (+3%) | retired |
| 6 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $617.56 | +23.5% | 111 | 1.23 | 55.0% | 1.71 | -6.4% | 9.26% | 13.05% | — | — | — / — / — | 97.7% (+5%) | active |
| 7 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $609.86 | +22.0% | 39 | 0.43 | 43.6% | 1.74 | -4.3% | 15.44% | 5.66% | 46.2% | 46.2% | 46.2% / 33.3% / 15.4% | 94.2% (-1%) | active |
| 8 | TD2. Short: daily downtrend, new 20-day low | 15 min | $606.86 | +21.4% | 46 | 0.51 | 50.0% | 1.57 | -13.6% | -2.12% | 24.01% | — | — | — / — / — | 91.8% (-4%) | active |
| 9 | H120803. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · US morning, US afternoon only | 5 min | $604.82 | +21.0% | 105 | 1.17 | 54.3% | 1.66 | -6.4% | 11.18% | 8.8% | — | — | — / — / — | 96.1% (+2%) | retired |
| 10 | R120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · up/chop market only | 5 min | $600.55 | +20.1% | 49 | 0.54 | 53.1% | 1.61 | -13.0% | 15.43% | 4.06% | — | — | — / — / — | 93.8% (-1%) | retired |
| 11 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $593.44 | +18.7% | 50 | 0.56 | 42.0% | 1.35 | -10.5% | 0.0% | 18.69% | — | — | — / — / — | 84.7% (-10%) | active |
| 12 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $583.13 | +16.6% | 53 | 0.59 | 39.6% | 1.48 | -8.6% | 13.91% | 2.38% | 47.2% | 32.1% | 52.8% / 24.5% / 17.0% | 84.7% (-9%) | active |
| 13 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $572.66 | +14.5% | 55 | 0.61 | 32.7% | 1.17 | -18.5% | 23.69% | -7.41% | 47.3% | 40.0% | 40.4% / 35.1% / 19.3% | 58.7% (-30%) | active |
| 14 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $568.71 | +13.7% | 45 | 0.5 | 42.2% | 1.45 | -7.6% | 9.76% | 3.63% | 40.0% | 35.6% | 53.3% / 22.2% / 17.8% | 78.1% (-11%) | active |
| 15 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $567.82 | +13.6% | 121 | 1.34 | 52.1% | 1.36 | -10.2% | 2.13% | 11.19% | — | — | — / — / — | 89.3% (-4%) | active |
| 16 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $556.54 | +11.3% | 55 | 0.61 | 34.5% | 1.22 | -9.4% | 15.44% | -3.58% | 43.6% | 43.6% | 50.0% / 26.8% / 14.3% | 73.3% (-17%) | active |
| 17 | PF1. Volume spike (5x), futures fees | 5 min | $551.98 | +10.4% | 86 | 0.96 | 39.5% | 1.19 | -10.0% | 13.91% | -3.09% | 40.7% | 38.4% | 52.3% / 25.6% / 15.1% | 71.0% (-16%) | active |
| 18 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $543.15 | +8.6% | 46 | 0.51 | 39.1% | 1.16 | -17.3% | -9.4% | 19.9% | — | — | — / — / — | 67.4% (-22%) | active |
| 19 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $542.55 | +8.5% | 108 | 1.2 | 35.2% | 1.1 | -18.5% | 8.35% | 0.15% | 41.7% | 42.6% | 51.4% / 37.6% / 3.7% | 66.0% (-24%) | active |
| 20 | SA. Short: contest rules upside down | 15 min | $536.56 | +7.3% | 182 | 2.02 | 52.7% | 1.07 | -20.3% | -8.92% | 17.82% | — | — | — / — / — | 75.2% (-17%) | active |
| 21 | G2. Grok: bounce after an 8% drop, 2.5x target, Alpaca fees | 5 min | $533.94 | +6.8% | 55 | 0.61 | 32.7% | 1.06 | -20.6% | 17.81% | -9.36% | 47.3% | 40.0% | 40.4% / 35.1% / 19.3% | 46.6% (-36%) | active |
| 22 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $530.19 | +6.0% | 80 | 0.89 | 37.5% | 1.11 | -16.6% | 14.47% | -7.37% | 48.1% | 36.7% | 43.8% / 20.0% / 27.5% | 51.6% (-22%) | active |
| 23 | SK3. Short: stocks falling, coin turning down | 5 min | $526.13 | +5.2% | 41 | 0.46 | 51.2% | 1.21 | -11.8% | -3.2% | 8.71% | — | — | — / — / — | 69.9% (-12%) | active |
| 24 | S120817. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $523.72 | +4.7% | 193 | 2.14 | 36.3% | 1.05 | -12.1% | 5.5% | -0.72% | — | — | — / — / — | 59.0% (-28%) | new idea (not added) |
| 25 | S120819. Short: Buy the dip, RSI under 24, any trend · 5m | 5 min | $521.33 | +4.3% | 138 | 1.53 | 26.1% | 1.07 | -24.4% | -2.5% | 6.94% | — | — | — / — / — | 68.8% (-21%) | new idea (not added) |
| 26 | D120806. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and Bitcoin's change over · 5m | 5 min | $521.06 | +4.2% | 70 | 0.78 | 48.6% | 1.15 | -12.5% | -0.69% | 4.93% | — | — | — / — / — | 70.0% (-11%) | new idea (not added) |
| 27 | S120815. Short: Daily trend: new 20-day high · 5m | 5 min | $520.55 | +4.1% | 66 | 0.73 | 30.3% | 1.09 | -10.3% | -5.7% | 10.4% | — | — | — / — / — | 63.0% (-18%) | new idea (not added) |
| 28 | S120826. Short: Volume spike +5.5% on 2.6x volume · 15m | 15 min | $519.77 | +4.0% | 11 | 0.12 | 54.5% | 1.72 | -7.8% | -3.14% | 7.32% | — | — | — / — / — | — | new idea (not added) |
| 29 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $517.60 | +3.5% | 108 | 1.2 | 36.1% | 1.04 | -19.8% | 3.52% | -0.0% | 43.5% | 43.5% | 53.2% / 35.8% / 5.5% | 53.7% (-28%) | active |
| 30 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $517.28 | +3.5% | 86 | 0.96 | 39.5% | 1.06 | -14.2% | 11.1% | -6.88% | 43.0% | 39.5% | 46.5% / 26.7% / 20.9% | 52.6% (-22%) | active |
| 31 | S120823. Bounce after a 7% drop · 5m | 5 min | $509.07 | +1.8% | 31 | 0.34 | 48.4% | 1.06 | -17.4% | 17.0% | -12.98% | 35.5% | 12.9% | 35.5% / 16.1% / 29.0% | 47.1% (-24%) | active |
| 32 | S120801. Strongest coins (top 8% by 7 days) · 15m · chop market | 15 min | $505.49 | +1.1% | 52 | 0.58 | 38.5% | 1.02 | -25.6% | 8.77% | -7.05% | 40.4% | 40.4% | 30.8% / 0.0% / 46.2% | 41.9% (-36%) | new idea (not added) |
| 33 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $502.20 | +0.4% | 86 | 0.96 | 39.5% | 1.01 | -15.0% | 7.9% | -6.91% | 40.7% | 38.4% | 52.3% / 25.6% / 15.1% | 45.1% (-25%) | active |
| 34 | S120806. Short: Breakout 10-candle high, 2.3x volume · 15m | 15 min | $501.08 | +0.2% | 208 | 2.31 | 27.9% | 0.98 | -31.2% | -19.52% | 24.52% | — | — | — / — / — | 60.3% (-26%) | new idea (not added) |
| 35 | S120835. Short: Moving-average cross · 5m | 5 min | $500.44 | +0.1% | 103 | 1.14 | 41.7% | 0.99 | -27.4% | -14.99% | 17.73% | — | — | — / — / — | 53.3% (-31%) | new idea (not added) |
| 36 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 37 | S120827. Short: Buy extreme fear (Fear & Greed under 20), Bitcoin-up only · 5m | 5 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 38 | S120832. Buy extreme fear (Fear & Greed under 27) · 15m · up/chop market | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 39 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $488.77 | -2.2% | 49 | 0.54 | 38.8% | 0.95 | -17.5% | 2.68% | -4.8% | 26.5% | 51.0% | 42.9% / 38.8% / 10.2% | 39.4% (-27%) | active |
| 40 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $487.37 | -2.5% | 108 | 1.2 | 34.3% | 0.97 | -23.5% | 0.23% | -2.75% | 41.7% | 42.6% | 51.4% / 37.6% / 3.7% | 42.3% (-34%) | active |
| 41 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $484.43 | -3.1% | 70 | 0.78 | 37.1% | 0.94 | -17.5% | 7.75% | -10.08% | 41.4% | 38.6% | 45.7% / 24.3% / 21.4% | 35.8% (-28%) | active |
| 42 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $483.75 | -3.2% | 42 | 0.47 | 38.1% | 0.89 | -14.0% | -5.66% | 2.56% | 40.5% | 35.7% | 52.4% / 19.0% / 19.0% | 38.5% (-20%) | active |
| 43 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $483.01 | -3.4% | 225 | 2.5 | 46.2% | 0.96 | -29.3% | -17.22% | 16.69% | — | — | — / — / — | 63.0% (-27%) | active |
| 44 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $482.14 | -3.6% | 43 | 0.48 | 46.5% | 0.89 | -14.6% | 2.91% | -6.3% | 53.5% | 39.5% | 58.1% / 20.9% / 16.3% | 33.4% (-25%) | active |
| 45 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | 40.7% / 35.6% / 18.6% | 33.9% (-27%) | active |
| 46 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $480.21 | -4.0% | 65 | 0.72 | 38.5% | 0.95 | -26.2% | 13.68% | -15.51% | 31.2% | 43.8% | 23.1% / 0.0% / 29.2% | 30.7% (-44%) | active |
| 47 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $471.31 | -5.7% | 59 | 0.66 | 42.4% | 0.87 | -14.8% | 2.0% | -7.58% | 47.5% | 42.4% | 40.7% / 33.9% / 20.3% | 28.9% (-29%) | active |
| 48 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $467.02 | -6.6% | 118 | 1.31 | 38.1% | 0.94 | -27.4% | 1.29% | -7.78% | 37.6% | 38.5% | 46.6% / 30.5% / 13.6% | 30.2% (-55%) | active |
| 49 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $464.66 | -7.1% | 101 | 1.12 | 33.7% | 0.91 | -21.2% | -0.15% | -6.92% | 39.6% | 45.5% | 50.0% / 35.3% / 6.9% | 33.4% (-37%) | active |
| 50 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $455.38 | -8.9% | 64 | 0.71 | 34.4% | 0.82 | -24.0% | 1.69% | -10.44% | 42.2% | 40.6% | 53.8% / 24.6% / 12.3% | 21.8% (-32%) | active |
| 51 | CF2. Short: crowded longs | 15 min | $454.91 | -9.0% | 116 | 1.29 | 43.1% | 0.85 | -24.1% | -9.52% | 0.55% | — | — | — / — / — | 29.2% (-30%) | active |
| 52 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $436.53 | -12.7% | 104 | 1.16 | 30.8% | 0.84 | -23.4% | -7.04% | -6.09% | 40.4% | 45.2% | 51.4% / 31.4% / 10.5% | 22.4% (-41%) | active |
| 53 | SR. Short: random entries (control) | 5 min | $431.50 | -13.7% | 332 | 3.69 | 48.8% | 0.86 | -35.9% | -28.88% | 21.35% | — | — | — / — / — | 41.0% (-35%) | active |
| 54 | MD1. Contest rules, up market only | 15 min | $417.99 | -16.4% | 83 | 0.92 | 42.2% | 0.72 | -23.6% | -16.4% | 0.0% | 30.1% | 37.3% | 27.7% / 10.8% / 32.5% | 9.1% (-37%) | active |
| 55 | SC. Short: volume dump | 5 min | $408.08 | -18.4% | 176 | 1.96 | 46.6% | 0.78 | -27.6% | -23.51% | 6.7% | — | — | — / — / — | 19.3% (-40%) | active |
| 56 | TD1. Daily trend: new 20-day high | 15 min | $405.40 | -18.9% | 22 | 0.24 | 27.3% | 0.52 | -30.8% | -18.92% | 0.0% | 9.1% | 18.2% | 22.7% / 0.0% / 18.2% | 9.4% (-37%) | active |
| 57 | SK2. Follow stocks, futures fees | 5 min | $389.50 | -22.1% | 28 | 0.31 | 21.4% | 0.12 | -22.7% | -7.65% | -15.65% | 21.4% | 21.4% | 14.3% / 0.0% / 17.9% | 0.0% (-28%) | active |
| 58 | U. Bounce after a drop | 5 min | $388.81 | -22.2% | 195 | 2.17 | 41.5% | 0.78 | -27.0% | -10.33% | -13.28% | 45.6% | 33.8% | 43.6% / 22.1% / 23.6% | 8.0% (-53%) | active |
| 59 | A. Current bot | 15 min | $382.09 | -23.6% | 116 | 1.29 | 42.2% | 0.69 | -30.2% | -23.58% | 0.0% | 33.6% | 38.8% | 27.6% / 10.3% / 29.3% | 3.2% (-47%) | active |
| 60 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.5% | 37.6% | 48.5% / 46.5% / 4.0% | 4.6% (-54%) | active |
| 61 | M. Big breakouts | 5 min | $376.39 | -24.7% | 53 | 0.59 | 24.5% | 0.57 | -36.0% | -10.7% | -15.7% | 18.9% | 41.5% | 26.4% / 9.4% / 28.3% | 1.8% (-46%) | active |
| 62 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $372.43 | -25.5% | 28 | 0.31 | 14.3% | 0.08 | -26.0% | -8.53% | -18.57% | 21.4% | 21.4% | 14.3% / 0.0% / 17.9% | 0.0% (-31%) | active |
| 63 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $356.26 | -28.8% | 321 | 3.57 | 44.9% | 0.73 | -38.9% | -32.05% | 4.85% | — | — | — / — / — | 8.0% (-50%) | active |
| 64 | SD. Short: falling momentum | 5 min | $356.14 | -28.8% | 315 | 3.5 | 43.2% | 0.76 | -37.6% | -29.08% | 0.43% | — | — | — / — / — | 7.0% (-58%) | active |
| 65 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $356.09 | -28.8% | 172 | 1.91 | 36.6% | 0.73 | -44.3% | -10.58% | -20.35% | 35.9% | 37.1% | 30.5% / 3.4% / 31.0% | 0.7% (-64%) | active |
| 66 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 55.0% | 33.9% | 46.8% / 46.8% / 3.7% | 1.1% (-52%) | active |
| 67 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $348.88 | -30.2% | 67 | 0.74 | 29.9% | 0.47 | -33.2% | 0.0% | -30.22% | 38.8% | 46.3% | 22.9% / 2.9% / 44.3% | 0.9% (-44%) | active |
| 68 | L. Current bot, only when Bitcoin is trending up | 15 min | $348.10 | -30.4% | 83 | 0.92 | 33.7% | 0.54 | -39.6% | -17.03% | -16.09% | 26.5% | 38.6% | 24.1% / 8.4% / 30.1% | 0.2% (-51%) | active |
| 69 | K. Current entries, wide exits | 15 min | $346.02 | -30.8% | 143 | 1.59 | 32.2% | 0.71 | -43.0% | -4.83% | -27.29% | 29.1% | 44.7% | 29.2% / 3.5% / 31.2% | 1.0% (-64%) | active |
| 70 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $338.52 | -32.3% | 224 | 2.49 | 35.3% | 0.74 | -35.7% | -18.41% | -17.01% | 42.9% | 36.6% | 29.2% / 1.8% / 44.2% | 1.0% (-70%) | active |
| 71 | PF3. Contest rules, futures fees | 15 min | $332.59 | -33.5% | 196 | 2.18 | 37.8% | 0.68 | -43.0% | -10.82% | -25.41% | 28.9% | 39.7% | 26.0% / 7.1% / 27.0% | 0.0% (-65%) | active |
| 72 | SE. Short: fade a spike | 5 min | $315.43 | -36.9% | 174 | 1.93 | 40.2% | 0.57 | -40.9% | -30.44% | -9.31% | — | — | — / — / — | 0.2% (-58%) | active |
| 73 | B. Current bot, looks every 5 min | 5 min | $311.48 | -37.7% | 205 | 2.28 | 31.2% | 0.67 | -46.0% | -12.5% | -28.81% | 34.0% | 38.4% | 26.8% / 7.3% / 28.3% | 0.1% (-73%) | active |
| 74 | CF1. Short squeeze: crowded shorts | 15 min | $285.85 | -42.8% | 290 | 3.22 | 36.2% | 0.62 | -48.3% | -11.28% | -35.56% | 34.4% | 37.2% | 17.4% / 1.4% / 31.1% | 0.0% (-72%) | active |
| 75 | D. Looser breakout | 15 min | $280.82 | -43.8% | 209 | 2.32 | 32.1% | 0.6 | -45.2% | -24.33% | -25.77% | 32.9% | 42.0% | 29.5% / 7.1% / 32.4% | 0.1% (-73%) | active |
| 76 | LA. Contest bot rules, limit buys | 15 min | $278.47 | -44.3% | 196 | 2.18 | 34.7% | 0.59 | -48.4% | -19.48% | -30.83% | 32.0% | 38.7% | 26.0% / 5.6% / 29.6% | 0.0% (-73%) | active |
| 77 | Q. Momentum burst | 5 min | $262.59 | -47.5% | 270 | 3.0 | 37.8% | 0.58 | -47.6% | -38.8% | -14.19% | 37.4% | 40.7% | 36.3% / 5.2% / 33.3% | 0.0% (-75%) | active |
| 78 | Y. Random entries (control) | 5 min | $262.58 | -47.5% | 321 | 3.57 | 37.1% | 0.58 | -48.4% | -25.34% | -29.66% | 30.5% | 31.8% | 18.4% / 0.9% / 29.3% | 0.0% (-75%) | active |
| 79 | W. Buy the dip, any trend | 5 min | $260.42 | -47.9% | 299 | 3.32 | 36.8% | 0.57 | -48.3% | -31.73% | -23.71% | 26.1% | 37.8% | 21.1% / 0.0% / 28.4% | 0.0% (-75%) | active |
| 80 | G. Buy the dip | 15 min | $256.21 | -48.8% | 168 | 1.87 | 31.0% | 0.49 | -50.6% | -28.45% | -28.39% | 30.7% | 35.5% | 21.2% / 0.0% / 27.1% | 0.0% (-72%) | active |
| 81 | L7. Random entries, limit buys (control) | 5 min | $255.58 | -48.9% | 314 | 3.49 | 35.0% | 0.56 | -49.0% | -26.95% | -30.02% | 32.2% | 34.1% | 22.0% / 1.3% / 32.2% | 0.0% (-75%) | active |
| 82 | X. Moving-average cross, any trend | 5 min | $255.43 | -48.9% | 296 | 3.29 | 35.5% | 0.56 | -49.6% | -33.99% | -22.6% | 34.8% | 34.5% | 21.3% / 2.7% / 25.7% | 0.0% (-76%) | active |
| 83 | E. Looser breakout, every 5 min | 5 min | $253.15 | -49.4% | 211 | 2.34 | 30.3% | 0.56 | -49.4% | -25.09% | -32.41% | 32.7% | 39.3% | 27.5% / 7.1% / 28.0% | 0.0% (-79%) | active |
| 84 | H. Moving-average cross | 15 min | $246.54 | -50.7% | 179 | 1.99 | 35.2% | 0.46 | -50.8% | -35.01% | -24.13% | 32.2% | 33.3% | 25.6% / 3.9% / 23.3% | 0.0% (-70%) | active |
| 85 | F. Breakout, no filters | 15 min | $236.01 | -52.8% | 220 | 2.44 | 34.5% | 0.51 | -56.0% | -27.28% | -35.09% | 32.4% | 36.5% | 24.5% / 6.4% / 26.8% | 0.0% (-79%) | active |
| 86 | J. Current entries, tight exits | 15 min | $234.12 | -53.2% | 298 | 3.31 | 31.9% | 0.5 | -53.2% | -44.59% | -15.49% | 35.6% | 34.2% | 26.8% / 6.4% / 28.5% | 0.0% (-78%) | active |
| 87 | Z. Random entries, quick exits (control) | 5 min | $217.00 | -56.6% | 581 | 6.46 | 27.5% | 0.46 | -56.6% | -56.6% | 0.0% | 34.6% | 29.1% | 20.5% / 0.3% / 21.2% | 0.0% (-76%) | active |
| 88 | P. Fast breakout, no filters, every 5 min | 5 min | $207.40 | -58.5% | 498 | 5.53 | 30.7% | 0.43 | -58.5% | -58.52% | 0.0% | 39.6% | 30.5% | 28.5% / 3.4% / 23.5% | 0.0% (-76%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 48.0%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

| Strategy | Entries | Went up 1R first | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) |
|---|---|---|---|---|---|---|
| TD1. Daily trend: new 20-day high | 22 | 75.0% | -2.71% / — | hold 1h | -0.59% / — | — |
| S120823. Bounce after a 7% drop · 5m | 31 | 66.7% | +0.79% / -2.73% | target 3R | +2.61% / -2.77% | +0.69% |
| H120802. Short: contest rules upside down, down market only · London  | 55 | 64.5% | +1.21% / +1.08% | target 3R | +1.76% / +1.93% | -0.58% |
| MD2. Short: contest rules upside down, down market only | 80 | 64.4% | +0.41% / +1.13% | hold 24h | +1.83% / +1.15% | +0.20% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 39 | 63.9% | +1.77% / — | target 3R | +2.09% / — | — |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | 61.4% | +0.79% / +2.63% | target 3R | +1.05% / +4.28% | +1.10% |
| D120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 111 | 60.0% | +0.54% / +0.63% | target 2R | +0.70% / +2.88% | +0.63% |
| PF2. Momentum (+4.8%/6 candles), futures fees | 109 | 59.8% | +0.13% / +0.94% | target 1.5R | +0.46% / +1.33% | +0.27% |
| S120728. Momentum +4.8% in 6 candles · 15m | 109 | 59.8% | -0.27% / +0.54% | target 1.5R | +0.06% / +0.93% | -0.13% |
| H120803. Short: early signs of a drop: S&P 500 over the last hour (ma | 105 | 59.7% | +0.62% / +0.30% | target 2R | +0.85% / +2.74% | +0.19% |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 81 | 59.6% | +0.71% / +3.94% | target 2R | +0.94% / +2.89% | +0.17% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 121 | 59.5% | +0.32% / +0.35% | target 2R | +0.40% / +2.30% | +0.74% |
| TD2. Short: daily downtrend, new 20-day low | 48 | 59.3% | -0.00% / +3.28% | target 1.5R | -0.17% / +1.77% | -0.01% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 56 | 58.7% | +1.01% / -0.97% | target 3R | +1.36% / -0.15% | -0.59% |
| SK3. Short: stocks falling, coin turning down | 41 | 58.6% | -0.86% / +1.79% | hold 4h | -0.04% / -1.35% | -1.35% |
| SA. Short: contest rules upside down | 184 | 57.9% | -0.26% / +1.27% | hold 12h | +0.05% / +0.86% | +0.19% |
| L3. Momentum +4.8% in 6 candles · 15m · limit buys | 109 | 57.8% | -0.04% / +0.88% | target 1.5R | -0.12% / +1.20% | -0.06% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 45 | 57.5% | +1.00% / — | hold 24h | +1.15% / — | — |
| H120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 79 | 57.4% | +0.86% / +2.02% | target 3R | +1.13% / +3.56% | -0.48% |
| S120838. Buy the dip, RSI under 23, any trend · 15m | 66 | 56.8% | +0.35% / -1.34% | target 3R | +0.18% / -1.73% | +0.16% |
| Z. Random entries, quick exits (control) | 581 | 50.0% | -0.60% / — | target 3R | -0.48% / — | — |
| A. Current bot | 116 | 48.8% | -0.73% / — | hold 24h | -0.36% / — | — |
| Y. Random entries (control) | 321 | 45.9% | -0.78% / -1.48% | hold 24h | -0.69% / -1.60% | -0.83% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120801 | X120801 | US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $+72.75 / $+105.20 | no |
| H120802 | MD2 | London (2-8 AM ET) | $+81.24 / $+127.18 | no |
| H120803 | D120801 | US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $+16.88 / $+39.59 | no |
| R120802 | X120801 | market: up or chop | $+0.00 / $+105.20 | no |
| R120804 | G1 | market: up | $+0.00 / $-33.58 | yes |
