# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 47 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | MD2. Short: contest rules upside down, down market only | 15 min | $642.40 | +28.5% | 78 | 0.87 | 60.3% | 1.83 | -7.5% | 0.0% | 28.48% | — | — | — / — / — | 98.8% (+7%) | active |
| 2 | H120801. Short: contest rules upside down, down market only · London only | 15 min | $614.09 | +22.8% | 53 | 0.59 | 60.4% | 1.87 | -6.6% | 0.0% | 22.82% | — | — | — / — / — | 96.8% (+3%) | retired |
| 3 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $609.86 | +22.0% | 39 | 0.43 | 43.6% | 1.74 | -4.3% | 15.44% | 5.66% | 46.2% | 46.2% | 46.2% / 33.3% / 15.4% | 94.2% (-1%) | active |
| 4 | TD2. Short: daily downtrend, new 20-day low | 15 min | $598.83 | +19.8% | 46 | 0.51 | 50.0% | 1.57 | -13.6% | -2.34% | 22.63% | — | — | — / — / — | 91.8% (-4%) | active |
| 5 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $587.31 | +17.5% | 50 | 0.56 | 42.0% | 1.35 | -10.5% | 0.0% | 17.46% | — | — | — / — / — | 84.7% (-10%) | active |
| 6 | H120802. Volume spike (5x), futures fees · up/chop market only · Asia, London, US morning, US afternoon only | 5 min | $584.96 | +17.0% | 52 | 0.58 | 38.5% | 1.51 | -8.6% | 13.0% | 3.53% | 46.2% | 32.7% | 53.8% / 25.0% / 17.3% | 85.1% (-8%) | retired |
| 7 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $583.13 | +16.6% | 53 | 0.59 | 39.6% | 1.48 | -8.6% | 13.91% | 2.38% | 47.2% | 32.1% | 52.8% / 24.5% / 17.0% | 84.7% (-9%) | active |
| 8 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $580.62 | +16.1% | 55 | 0.61 | 32.7% | 1.17 | -18.5% | 23.87% | -6.25% | 47.3% | 40.0% | 40.4% / 35.1% / 19.3% | 58.7% (-30%) | active |
| 9 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $568.71 | +13.7% | 45 | 0.5 | 42.2% | 1.45 | -7.6% | 9.76% | 3.63% | 40.0% | 35.6% | 53.3% / 22.2% / 17.8% | 78.1% (-11%) | active |
| 10 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $559.10 | +11.8% | 55 | 0.61 | 34.5% | 1.22 | -9.4% | 15.44% | -3.13% | 43.6% | 43.6% | 50.0% / 26.8% / 14.3% | 73.3% (-17%) | active |
| 11 | PF1. Volume spike (5x), futures fees | 5 min | $551.98 | +10.4% | 86 | 0.96 | 39.5% | 1.19 | -10.0% | 13.91% | -3.09% | 40.0% | 38.8% | 52.3% / 25.6% / 15.1% | 71.0% (-16%) | active |
| 12 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $551.95 | +10.4% | 46 | 0.51 | 39.1% | 1.21 | -17.1% | -6.65% | 18.25% | — | — | — / — / — | 71.4% (-20%) | active |
| 13 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $543.49 | +8.7% | 108 | 1.2 | 35.2% | 1.1 | -18.5% | 8.35% | 0.32% | 41.7% | 42.6% | 51.4% / 37.6% / 3.7% | 66.0% (-24%) | active |
| 14 | G2. Grok: bounce after an 8% drop, 2.5x target, Alpaca fees | 5 min | $541.33 | +8.3% | 55 | 0.61 | 32.7% | 1.06 | -20.6% | 18.05% | -8.29% | 47.3% | 40.0% | 40.4% / 35.1% / 19.3% | 46.6% (-36%) | active |
| 15 | SA. Short: contest rules upside down | 15 min | $539.07 | +7.8% | 182 | 2.02 | 53.3% | 1.09 | -20.1% | -8.64% | 18.01% | — | — | — / — / — | 78.4% (-16%) | active |
| 16 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $530.19 | +6.0% | 80 | 0.89 | 37.5% | 1.11 | -16.6% | 14.47% | -7.37% | 48.1% | 36.7% | 43.8% / 20.0% / 27.5% | 51.6% (-22%) | active |
| 17 | S120806. Short: Breakout 10-candle high, 2.3x volume · 15m | 15 min | $521.43 | +4.3% | 208 | 2.31 | 28.8% | 1.04 | -30.3% | -15.59% | 23.55% | — | — | — / — / — | 69.5% (-22%) | new idea (not added) |
| 18 | S120831. Short: Buy extreme fear (Fear & Greed under 24) · 5m · up/chop market | 5 min | $521.21 | +4.2% | 2 | 0.02 | 100.0% | — | -2.2% | 4.24% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 19 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $518.49 | +3.7% | 108 | 1.2 | 36.1% | 1.04 | -19.8% | 3.52% | 0.17% | 43.5% | 43.5% | 53.2% / 35.8% / 5.5% | 53.7% (-28%) | active |
| 20 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $517.28 | +3.5% | 86 | 0.96 | 39.5% | 1.06 | -14.2% | 11.1% | -6.88% | 42.4% | 40.0% | 46.5% / 26.7% / 20.9% | 52.6% (-22%) | active |
| 21 | S120817. Short: Momentum +3.4% in 1 candles · 5m | 5 min | $510.91 | +2.2% | 40 | 0.44 | 37.5% | 1.08 | -10.6% | 0.75% | 1.42% | — | — | — / — / — | 53.5% (-18%) | new idea (not added) |
| 22 | S120823. Bounce after a 7% drop · 5m | 5 min | $509.07 | +1.8% | 31 | 0.34 | 48.4% | 1.06 | -17.4% | 17.0% | -12.98% | 35.5% | 12.9% | 35.5% / 16.1% / 29.0% | 47.1% (-24%) | active |
| 23 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $502.20 | +0.4% | 86 | 0.96 | 39.5% | 1.01 | -15.0% | 7.9% | -6.91% | 40.0% | 38.8% | 52.3% / 25.6% / 15.1% | 45.1% (-25%) | active |
| 24 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 25 | S120837. Volume spike +1.7% on 2.9x volume, Bitcoin-up only · 5m · up market | 5 min | $495.35 | -0.9% | 84 | 0.93 | 34.5% | 0.98 | -15.6% | -0.93% | 0.0% | 36.9% | 44.0% | 41.7% / 25.0% / 22.6% | 42.3% (-25%) | new idea (not added) |
| 26 | D120801. Short: early signs of a drop: Bitcoin's change over the last 4 hours under -0.4% and funding rate per hour (+  · 5m | 5 min | $491.76 | -1.6% | 85 | 0.94 | 50.6% | 0.96 | -14.3% | -0.6% | -1.06% | — | — | — / — / — | 45.1% (-19%) | new idea (not added) |
| 27 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $488.77 | -2.2% | 49 | 0.54 | 38.8% | 0.95 | -17.5% | 2.68% | -4.8% | 26.5% | 51.0% | 42.9% / 38.8% / 10.2% | 39.4% (-27%) | active |
| 28 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $488.20 | -2.4% | 108 | 1.2 | 34.3% | 0.97 | -23.5% | 0.23% | -2.59% | 41.7% | 42.6% | 51.4% / 37.6% / 3.7% | 42.3% (-34%) | active |
| 29 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $484.43 | -3.1% | 70 | 0.78 | 37.1% | 0.94 | -17.5% | 7.75% | -10.08% | 40.6% | 39.1% | 45.7% / 24.3% / 21.4% | 35.8% (-28%) | active |
| 30 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $483.75 | -3.2% | 42 | 0.47 | 38.1% | 0.89 | -14.0% | -5.66% | 2.56% | 40.5% | 35.7% | 52.4% / 19.0% / 19.0% | 38.5% (-20%) | active |
| 31 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $482.14 | -3.6% | 43 | 0.48 | 46.5% | 0.89 | -14.6% | 2.91% | -6.3% | 53.5% | 39.5% | 58.1% / 20.9% / 16.3% | 33.4% (-25%) | active |
| 32 | S120836. Short: Breakout 29-candle high, 2.2x volume, Bitcoin-up only · 15m | 15 min | $481.54 | -3.7% | 208 | 2.31 | 41.8% | 0.94 | -27.8% | -19.83% | 20.13% | — | — | — / — / — | 49.3% (-28%) | new idea (not added) |
| 33 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | 40.7% / 35.6% / 18.6% | 33.9% (-27%) | active |
| 34 | S120835. Short: Moving-average cross · 5m | 5 min | $476.38 | -4.7% | 105 | 1.17 | 41.0% | 0.94 | -31.0% | -18.75% | 17.26% | — | — | — / — / — | 41.6% (-34%) | new idea (not added) |
| 35 | S120815. Short: Momentum +3.5% in 4 candles, Bitcoin-up only · 5m | 5 min | $475.62 | -4.9% | 75 | 0.83 | 45.3% | 0.93 | -24.3% | -15.19% | 12.16% | — | — | — / — / — | 41.9% (-35%) | new idea (not added) |
| 36 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $471.31 | -5.7% | 59 | 0.66 | 42.4% | 0.87 | -14.8% | 2.0% | -7.58% | 47.5% | 42.4% | 40.7% / 33.9% / 20.3% | 28.9% (-29%) | active |
| 37 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $467.02 | -6.6% | 118 | 1.31 | 38.1% | 0.94 | -27.4% | 1.29% | -7.78% | 37.1% | 38.8% | 46.6% / 30.5% / 13.6% | 30.2% (-55%) | active |
| 38 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $465.50 | -6.9% | 101 | 1.12 | 33.7% | 0.91 | -21.2% | -0.15% | -6.76% | 39.6% | 45.5% | 50.0% / 35.3% / 6.9% | 33.4% (-37%) | active |
| 39 | S120828. Momentum +4.6% in 4 candles, Bitcoin-up only · 5m | 5 min | $463.23 | -7.3% | 51 | 0.57 | 37.3% | 0.78 | -16.7% | -1.3% | -6.13% | 35.3% | 49.0% | 51.0% / 49.0% / 0.0% | 20.0% (-23%) | new idea (not added) |
| 40 | S120801. Daily trend: new 20-day high · 15m · chop market | 15 min | $462.88 | -7.4% | 17 | 0.19 | 35.3% | 0.39 | -12.2% | -7.42% | 0.0% | 52.9% | 29.4% | 35.3% / 0.0% / 52.9% | — | new idea (not added) |
| 41 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $457.39 | -8.5% | 231 | 2.57 | 45.5% | 0.93 | -32.4% | -20.25% | 14.7% | — | — | — / — / — | 52.9% (-33%) | active |
| 42 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $456.28 | -8.7% | 64 | 0.71 | 34.4% | 0.82 | -24.0% | 1.69% | -10.26% | 42.2% | 40.6% | 53.8% / 24.6% / 12.3% | 21.8% (-32%) | active |
| 43 | CF2. Short: crowded longs | 15 min | $453.91 | -9.2% | 116 | 1.29 | 43.1% | 0.85 | -24.2% | -9.72% | 0.55% | — | — | — / — / — | 28.9% (-30%) | active |
| 44 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $437.32 | -12.5% | 104 | 1.16 | 30.8% | 0.84 | -23.4% | -7.04% | -5.92% | 40.4% | 45.2% | 51.4% / 31.4% / 10.5% | 22.4% (-41%) | active |
| 45 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $430.30 | -13.9% | 61 | 0.68 | 36.1% | 0.81 | -24.7% | 2.17% | -15.77% | 31.1% | 37.7% | 21.0% / 0.0% / 24.2% | 19.4% (-44%) | active |
| 46 | SR. Short: random entries (control) | 5 min | $429.28 | -14.1% | 331 | 3.68 | 48.6% | 0.86 | -35.9% | -28.9% | 20.76% | — | — | — / — / — | 43.4% (-35%) | active |
| 47 | MD1. Contest rules, up market only | 15 min | $417.99 | -16.4% | 83 | 0.92 | 42.2% | 0.72 | -23.6% | -16.4% | 0.0% | 30.1% | 37.3% | 27.7% / 10.8% / 32.5% | 9.1% (-37%) | active |
| 48 | SC. Short: volume dump | 5 min | $415.84 | -16.8% | 176 | 1.96 | 47.2% | 0.8 | -27.0% | -21.59% | 6.07% | — | — | — / — / — | 21.0% (-38%) | active |
| 49 | TD1. Daily trend: new 20-day high | 15 min | $406.64 | -18.7% | 22 | 0.24 | 27.3% | 0.52 | -30.8% | -18.03% | -0.78% | 9.1% | 18.2% | 22.7% / 0.0% / 22.7% | 9.6% (-36%) | active |
| 50 | U. Bounce after a drop | 5 min | $382.84 | -23.4% | 196 | 2.18 | 41.3% | 0.77 | -27.9% | -10.99% | -13.98% | 45.4% | 34.2% | 43.4% / 21.9% / 24.0% | 7.5% (-53%) | active |
| 51 | A. Current bot | 15 min | $382.09 | -23.6% | 116 | 1.29 | 42.2% | 0.69 | -30.2% | -23.58% | 0.0% | 33.6% | 38.8% | 27.6% / 10.3% / 29.3% | 3.2% (-47%) | active |
| 52 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.0% | 38.0% | 48.5% / 46.5% / 4.0% | 4.6% (-54%) | active |
| 53 | M. Big breakouts | 5 min | $376.39 | -24.7% | 53 | 0.59 | 24.5% | 0.57 | -36.0% | -10.7% | -15.7% | 18.9% | 41.5% | 26.4% / 9.4% / 28.3% | 1.8% (-46%) | active |
| 54 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $357.88 | -28.4% | 172 | 1.91 | 36.6% | 0.73 | -44.3% | -10.58% | -19.95% | 35.9% | 37.1% | 30.5% / 3.4% / 31.0% | 0.7% (-64%) | active |
| 55 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $354.76 | -29.1% | 67 | 0.74 | 29.9% | 0.47 | -33.2% | 0.0% | -29.05% | 38.8% | 46.3% | 22.9% / 2.9% / 44.3% | 0.9% (-44%) | active |
| 56 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $354.70 | -29.1% | 321 | 3.57 | 44.9% | 0.73 | -39.3% | -32.05% | 4.4% | — | — | — / — / — | 8.5% (-50%) | active |
| 57 | SD. Short: falling momentum | 5 min | $354.46 | -29.1% | 316 | 3.51 | 42.7% | 0.76 | -37.2% | -29.3% | 0.27% | — | — | — / — / — | 6.1% (-57%) | active |
| 58 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 54.6% | 34.3% | 46.8% / 46.8% / 3.7% | 1.1% (-52%) | active |
| 59 | K. Current entries, wide exits | 15 min | $348.12 | -30.4% | 142 | 1.58 | 31.7% | 0.7 | -43.0% | -4.26% | -27.28% | 29.1% | 44.7% | 29.4% / 3.5% / 30.8% | 0.9% (-65%) | active |
| 60 | L. Current bot, only when Bitcoin is trending up | 15 min | $348.10 | -30.4% | 83 | 0.92 | 33.7% | 0.54 | -39.6% | -17.03% | -16.09% | 26.5% | 38.6% | 24.1% / 8.4% / 30.1% | 0.2% (-51%) | active |
| 61 | PF3. Contest rules, futures fees | 15 min | $334.52 | -33.1% | 194 | 2.16 | 38.1% | 0.68 | -43.0% | -10.82% | -24.98% | 28.9% | 39.7% | 26.0% / 7.1% / 27.0% | 0.1% (-65%) | active |
| 62 | SE. Short: fade a spike | 5 min | $318.49 | -36.3% | 175 | 1.94 | 40.6% | 0.58 | -40.7% | -29.73% | -9.35% | — | — | — / — / — | 0.3% (-58%) | active |
| 63 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $315.06 | -37.0% | 223 | 2.48 | 34.1% | 0.69 | -37.6% | -22.74% | -18.45% | 42.2% | 36.3% | 29.8% / 1.8% / 44.4% | 0.1% (-72%) | active |
| 64 | B. Current bot, looks every 5 min | 5 min | $313.36 | -37.3% | 203 | 2.26 | 31.5% | 0.67 | -46.0% | -12.5% | -28.38% | 34.0% | 38.4% | 26.8% / 7.3% / 28.3% | 0.2% (-73%) | active |
| 65 | CF1. Short squeeze: crowded shorts | 15 min | $288.78 | -42.2% | 290 | 3.22 | 36.2% | 0.62 | -48.3% | -9.64% | -36.08% | 34.4% | 37.2% | 17.1% / 1.4% / 31.2% | 0.0% (-72%) | active |
| 66 | D. Looser breakout | 15 min | $282.56 | -43.5% | 208 | 2.31 | 32.2% | 0.6 | -45.2% | -24.33% | -25.31% | 32.9% | 42.0% | 29.5% / 7.1% / 32.4% | 0.2% (-74%) | active |
| 67 | LA. Contest bot rules, limit buys | 15 min | $280.20 | -44.0% | 194 | 2.16 | 35.1% | 0.59 | -48.4% | -19.48% | -30.4% | 32.0% | 38.7% | 26.0% / 5.6% / 29.6% | 0.0% (-73%) | active |
| 68 | X. Moving-average cross, any trend | 5 min | $277.50 | -44.5% | 304 | 3.38 | 36.5% | 0.62 | -47.4% | -24.85% | -26.15% | 35.9% | 33.2% | 22.4% / 2.3% / 25.3% | 0.0% (-75%) | active |
| 69 | W. Buy the dip, any trend | 5 min | $259.76 | -48.0% | 300 | 3.33 | 36.7% | 0.57 | -48.1% | -31.24% | -24.45% | 26.0% | 37.3% | 21.0% / 0.0% / 29.3% | 0.0% (-75%) | active |
| 70 | Q. Momentum burst | 5 min | $258.48 | -48.3% | 271 | 3.01 | 37.6% | 0.57 | -48.3% | -39.25% | -14.9% | 36.9% | 40.6% | 36.2% / 5.2% / 33.6% | 0.0% (-75%) | active |
| 71 | Y. Random entries (control) | 5 min | $256.65 | -48.7% | 314 | 3.49 | 36.9% | 0.57 | -48.7% | -27.27% | -29.42% | 31.8% | 31.5% | 17.8% / 1.0% / 30.6% | 0.0% (-75%) | active |
| 72 | G. Buy the dip | 15 min | $254.70 | -49.1% | 167 | 1.86 | 30.5% | 0.48 | -50.8% | -29.02% | -28.24% | 30.9% | 35.8% | 20.7% / 0.0% / 26.6% | 0.0% (-73%) | active |
| 73 | E. Looser breakout, every 5 min | 5 min | $253.16 | -49.4% | 211 | 2.34 | 30.3% | 0.56 | -49.4% | -25.09% | -32.41% | 32.7% | 39.3% | 27.0% / 7.1% / 28.4% | 0.0% (-79%) | active |
| 74 | H. Moving-average cross | 15 min | $248.66 | -50.3% | 178 | 1.98 | 35.4% | 0.47 | -50.8% | -34.8% | -23.72% | 32.2% | 33.3% | 25.7% / 3.9% / 22.9% | 0.0% (-70%) | active |
| 75 | L7. Random entries, limit buys (control) | 5 min | $243.94 | -51.2% | 305 | 3.39 | 35.1% | 0.53 | -51.5% | -29.23% | -31.06% | 32.8% | 35.1% | 21.0% / 1.3% / 32.1% | 0.0% (-76%) | active |
| 76 | F. Breakout, no filters | 15 min | $236.01 | -52.8% | 220 | 2.44 | 34.5% | 0.51 | -56.0% | -27.04% | -35.3% | 32.3% | 36.9% | 24.5% / 6.4% / 26.8% | 0.0% (-79%) | active |
| 77 | J. Current entries, tight exits | 15 min | $234.12 | -53.2% | 298 | 3.31 | 31.9% | 0.5 | -53.2% | -44.59% | -15.49% | 35.6% | 34.2% | 26.8% / 6.4% / 28.5% | 0.0% (-78%) | active |
| 78 | Z. Random entries, quick exits (control) | 5 min | $217.00 | -56.6% | 582 | 6.47 | 27.5% | 0.45 | -56.6% | -56.6% | 0.0% | 34.2% | 29.7% | 20.4% / 0.3% / 21.0% | 0.0% (-75%) | active |
| 79 | P. Fast breakout, no filters, every 5 min | 5 min | $203.75 | -59.2% | 481 | 5.34 | 30.1% | 0.41 | -59.2% | -59.25% | 0.0% | 39.5% | 29.7% | 27.9% / 3.5% / 24.3% | 0.0% (-77%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120801 | MD2 | London (2-8 AM ET) | $+81.24 / $+127.18 | no |
| H120802 | R120801 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $+0.00 / $+0.00 | no |
| H120803 | G1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US afternoon (12-4 PM ET) | $-23.06 / $-33.58 | yes |
| R120802 | G1 | market: up | $+0.00 / $-33.58 | yes |
| R120803 | G4 | market: up or chop | $+0.00 / $-18.19 | yes |
