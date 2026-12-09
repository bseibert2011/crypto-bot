# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-10 to 2026-12-09) on 40 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 70 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs last 30 under 0.49x and S&P 500 today +0.6% or more · 15m | 15 min | $651.87 | +30.4% | 21 | 0.23 | 76.2% | 3.12 | -9.4% | 7.35% | 21.45% | — | — | — / — / — | 99.1% (+10%) | new idea (not added) |
| 2 | N120905. Contest rules, up market only · sweep: stop x0.75 | 15 min | $650.89 | +30.2% | 68 | 0.76 | 42.6% | 1.6 | -12.4% | 30.18% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 90.1% (-6%) | retired |
| 3 | MD1. Contest rules, up market only | 15 min | $648.98 | +29.8% | 68 | 0.76 | 42.6% | 1.58 | -12.4% | 29.8% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 89.8% (-6%) | active |
| 4 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $628.86 | +25.8% | 84 | 0.93 | 60.7% | 1.5 | -17.6% | 0.58% | 25.05% | — | — | — / — / — | 96.7% (+2%) | active |
| 5 | N120908. Contest rules, up market only · sweep: time limit x2 | 15 min | $620.56 | +24.1% | 56 | 0.62 | 46.4% | 1.51 | -11.6% | 24.11% | 0.0% | 37.5% | 35.7% | 35.7% / 8.9% / 23.2% | 85.5% (-11%) | retired |
| 6 | N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 15 min | $616.96 | +23.4% | 27 | 0.3 | 55.6% | 2.03 | -13.5% | -1.14% | 24.81% | — | — | — / — / — | 94.5% (-0%) | retired |
| 7 | N120913. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 15 min | $616.13 | +23.2% | 38 | 0.42 | 47.4% | 1.81 | -11.9% | -1.14% | 24.64% | — | — | — / — / — | 95.2% (+0%) | retired |
| 8 | N120906. Contest rules, up market only · sweep: stop x1.5 | 15 min | $615.77 | +23.1% | 65 | 0.72 | 43.1% | 1.48 | -12.8% | 23.15% | 0.0% | 40.0% | 29.2% | 29.2% / 6.2% / 21.5% | 85.3% (-11%) | retired |
| 9 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $615.11 | +23.0% | 34 | 0.38 | 50.0% | 1.8 | -12.8% | -1.14% | 24.44% | — | — | — / — / — | 93.7% (-2%) | active |
| 10 | N120909. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $602.52 | +20.5% | 85 | 0.94 | 60.0% | 1.41 | -18.0% | -0.12% | 20.65% | — | — | — / — / — | 94.6% (-1%) | retired |
| 11 | TD2. Short: daily downtrend, new 20-day low | 15 min | $598.68 | +19.7% | 34 | 0.38 | 52.9% | 1.62 | -12.8% | 2.28% | 17.07% | — | — | — / — / — | 90.1% (-5%) | active |
| 12 | H120905. Volume spike +2.0% on 5.0x volume · 5m · London, US morning only | 5 min | $597.87 | +19.6% | 43 | 0.48 | 51.2% | 1.84 | -10.3% | 23.13% | -2.89% | 33.3% | 42.9% | 50.0% / 15.9% / 20.5% | 90.4% (-5%) | retired |
| 13 | N120911. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $596.29 | +19.3% | 104 | 1.16 | 58.7% | 1.35 | -15.6% | -1.61% | 21.21% | — | — | — / — / — | 93.3% (-2%) | retired |
| 14 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $595.85 | +19.2% | 64 | 0.71 | 51.6% | 1.43 | -21.4% | -9.13% | 31.14% | — | — | — / — / — | 91.9% (-4%) | active |
| 15 | N120901. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $591.42 | +18.3% | 69 | 0.77 | 39.1% | 1.35 | -13.9% | 18.28% | 0.0% | 34.8% | 39.1% | 24.6% / 8.7% / 27.5% | 80.2% (-14%) | retired |
| 16 | N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $589.02 | +17.8% | 76 | 0.84 | 43.4% | 1.33 | -10.1% | 17.8% | 0.0% | 39.5% | 34.2% | 30.3% / 14.5% / 19.7% | 81.4% (-13%) | retired |
| 17 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $585.46 | +17.1% | 35 | 0.39 | 54.3% | 1.87 | -7.2% | 19.28% | -1.84% | 42.9% | 45.7% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 18 | N120915. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $585.14 | +17.0% | 37 | 0.41 | 45.9% | 1.52 | -13.0% | -1.21% | 18.46% | — | — | — / — / — | 88.3% (-7%) | retired |
| 19 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $581.76 | +16.4% | 32 | 0.36 | 53.1% | 1.51 | -12.9% | 2.28% | 13.76% | — | — | — / — / — | 84.7% (-10%) | active |
| 20 | M. Big breakouts | 5 min | $577.86 | +15.6% | 47 | 0.52 | 40.4% | 1.37 | -17.6% | 31.74% | -12.27% | 25.5% | 36.2% | 27.7% / 10.6% / 8.5% | 73.7% (-18%) | active |
| 21 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $576.71 | +15.3% | 29 | 0.32 | 48.3% | 1.7 | -6.3% | 14.54% | 0.7% | 44.8% | 44.8% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 22 | H120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $575.40 | +15.1% | 44 | 0.49 | 52.3% | 1.45 | -11.9% | 2.6% | 12.16% | — | — | — / — / — | 89.2% (-6%) | retired |
| 23 | PF1. Volume spike (5x), futures fees | 5 min | $575.07 | +15.0% | 59 | 0.66 | 45.8% | 1.46 | -8.4% | 19.28% | -3.58% | 36.8% | 45.6% | 48.3% / 20.0% / 15.0% | 83.4% (-8%) | active |
| 24 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $575.07 | +15.0% | 59 | 0.66 | 45.8% | 1.46 | -8.4% | 19.28% | -3.58% | 36.8% | 45.6% | 48.3% / 20.0% / 15.0% | 83.4% (-8%) | active |
| 25 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $573.47 | +14.7% | 59 | 0.66 | 45.8% | 1.43 | -9.4% | 18.25% | -3.01% | 42.1% | 43.9% | 48.3% / 21.7% / 15.0% | 81.8% (-9%) | active |
| 26 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $569.64 | +13.9% | 89 | 0.99 | 38.2% | 1.17 | -22.8% | 38.43% | -17.7% | 33.7% | 45.3% | 43.8% / 31.5% / 15.7% | 53.6% (-37%) | active |
| 27 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $569.09 | +13.8% | 56 | 0.62 | 46.4% | 1.33 | -24.6% | -17.97% | 38.75% | — | — | — / — / — | 84.9% (-9%) | active |
| 28 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $568.37 | +13.7% | 30 | 0.33 | 50.0% | 1.69 | -6.2% | 14.31% | -0.56% | 40.0% | 33.3% | 56.7% / 23.3% / 10.0% | 85.5% (-6%) | active |
| 29 | S120908. Volume spike +5.7% on 1.7x volume · 15m | 15 min | $565.21 | +13.0% | 12 | 0.13 | 58.3% | 2.16 | -8.2% | 17.92% | -4.14% | 16.7% | 41.7% | 66.7% / 33.3% / 0.0% | — | new idea (not added) |
| 30 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $564.22 | +12.8% | 55 | 0.61 | 40.0% | 1.34 | -7.7% | 13.1% | -0.23% | 44.4% | 35.2% | 50.0% / 25.0% / 16.1% | 80.7% (-11%) | active |
| 31 | H120901. Contest rules, up market only · Asia, London, US evening only | 15 min | $556.43 | +11.3% | 60 | 0.67 | 41.7% | 1.27 | -8.5% | 11.29% | 0.0% | 28.3% | 41.7% | 28.3% / 5.0% / 26.7% | 69.8% (-16%) | retired |
| 32 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $551.36 | +10.3% | 78 | 0.87 | 46.2% | 1.21 | -23.4% | -8.76% | 20.87% | — | — | — / — / — | 82.8% (-11%) | active |
| 33 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $550.37 | +10.1% | 52 | 0.58 | 44.2% | 1.29 | -9.5% | 15.03% | -4.31% | 42.0% | 34.0% | 50.9% / 17.0% / 15.1% | 71.7% (-13%) | active |
| 34 | S120903. Short: Momentum +2.4% in 6 candles · 5m · down market | 5 min | $544.79 | +9.0% | 56 | 0.62 | 44.6% | 1.18 | -10.7% | 0.0% | 8.96% | — | — | — / — / — | 71.1% (-15%) | new idea (not added) |
| 35 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $544.29 | +8.9% | 48 | 0.53 | 39.6% | 1.22 | -8.6% | 14.54% | -4.97% | 37.0% | 45.7% | 59.2% / 20.4% / 8.2% | 68.1% (-13%) | active |
| 36 | R120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $541.95 | +8.4% | 18 | 0.2 | 55.6% | 1.6 | -7.5% | 0.74% | 7.59% | — | — | — / — / — | — | retired |
| 37 | N120910. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $541.70 | +8.3% | 78 | 0.87 | 56.4% | 1.17 | -26.2% | -7.52% | 17.14% | — | — | — / — / — | 77.5% (-17%) | retired |
| 38 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $539.26 | +7.8% | 41 | 0.46 | 41.5% | 1.21 | -10.8% | 0.0% | 7.85% | — | — | — / — / — | 72.8% (-14%) | active |
| 39 | S120902. Short: Follow stocks: Nasdaq +0.4% today · 5m | 5 min | $537.86 | +7.6% | 64 | 0.71 | 54.7% | 1.23 | -10.7% | 2.78% | 4.67% | — | — | — / — / — | 71.2% (-14%) | new idea (not added) |
| 40 | N120907. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $536.88 | +7.4% | 97 | 1.08 | 39.2% | 1.14 | -15.3% | 7.38% | 0.0% | 38.1% | 29.9% | 26.8% / 6.2% / 24.7% | 59.5% (-21%) | retired |
| 41 | S120823. Bounce after a 7% drop · 5m | 5 min | $536.40 | +7.3% | 25 | 0.28 | 48.0% | 1.28 | -13.2% | 17.98% | -9.07% | 36.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.3% (-17%) | active |
| 42 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $533.13 | +6.6% | 49 | 0.54 | 40.8% | 1.2 | -15.3% | 19.0% | -10.4% | 48.9% | 40.4% | 40.0% / 14.0% / 26.0% | 61.4% (-16%) | active |
| 43 | R120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · up/chop market only | 5 min | $530.35 | +6.1% | 46 | 0.51 | 56.5% | 1.2 | -17.6% | 0.58% | 5.46% | — | — | — / — / — | 73.3% (-12%) | retired |
| 44 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $528.51 | +5.7% | 44 | 0.49 | 40.9% | 1.13 | -13.8% | 7.81% | -1.96% | — | — | — / — / — | 59.0% (-20%) | active |
| 45 | N120904. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $522.44 | +4.5% | 71 | 0.79 | 39.4% | 1.09 | -10.1% | 4.49% | 0.0% | 43.7% | 32.4% | 25.4% / 15.5% / 28.2% | 54.6% (-22%) | retired |
| 46 | O120901. 1.5R-in-a-day signs: MicroStrategy stock today -3.0% to -1.5% and futures price vs spot +0.0% or more · 5m | 5 min | $521.59 | +4.3% | 79 | 0.88 | 50.6% | 1.08 | -11.3% | 2.98% | 1.3% | 38.5% | 33.3% | 35.4% / 11.4% / 38.0% | 58.6% (-20%) | new idea (not added) |
| 47 | Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $521.14 | +4.2% | 43 | 0.48 | 60.5% | 1.23 | -6.5% | 2.07% | 2.11% | — | — | — / — / — | 71.2% (-8%) | new idea (not added) |
| 48 | SK3. Short: stocks falling, coin turning down | 5 min | $518.15 | +3.6% | 37 | 0.41 | 40.5% | 1.17 | -12.6% | -5.35% | 9.48% | — | — | — / — / — | 62.9% (-14%) | active |
| 49 | H120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · US afternoon only | 5 min | $517.11 | +3.4% | 66 | 0.73 | 51.5% | 1.07 | -17.9% | -13.19% | 19.14% | — | — | — / — / — | 67.8% (-16%) | retired |
| 50 | LA. Contest bot rules, limit buys | 15 min | $516.08 | +3.2% | 160 | 1.78 | 37.5% | 1.03 | -33.6% | 32.53% | -22.12% | 29.1% | 39.2% | 26.7% / 3.1% / 18.6% | 28.4% (-44%) | active |
| 51 | TD1. Daily trend: new 20-day high | 15 min | $514.12 | +2.8% | 18 | 0.2 | 33.3% | 1.1 | -20.6% | 2.82% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 52 | S120921. Short: Follow stocks: Nasdaq +0.9% today · 15m · down market | 15 min | $513.11 | +2.6% | 10 | 0.11 | 50.0% | 1.76 | -4.8% | 0.0% | 2.62% | — | — | — / — / — | — | new idea (not added) |
| 53 | D. Looser breakout | 15 min | $510.95 | +2.2% | 177 | 1.97 | 39.5% | 1.02 | -31.0% | 25.49% | -18.57% | 28.2% | 36.8% | 27.9% / 3.4% / 17.9% | 26.5% (-42%) | active |
| 54 | U120902. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -7.9% and Coinbase stock today -3.9% to -2.7% · 5m | 5 min | $509.24 | +1.9% | 20 | 0.22 | 55.0% | 1.1 | -21.7% | -1.46% | 3.36% | — | — | — / — / — | 55.4% (-21%) | new idea (not added) |
| 55 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $506.34 | +1.3% | 69 | 0.77 | 39.1% | 1.04 | -24.9% | -10.95% | 13.72% | — | — | — / — / — | 64.3% (-19%) | active |
| 56 | S120934. Bounce after a 7% drop, limit buys · 15m | 15 min | $504.68 | +0.9% | 25 | 0.28 | 56.0% | 1.05 | -18.2% | -8.86% | 10.75% | 37.5% | 33.3% | 34.6% / 3.8% / 30.8% | 58.6% (-26%) | new idea (not added) |
| 57 | S120915. Short: Daily trend: new 20-day high · 5m | 5 min | $504.46 | +0.9% | 70 | 0.78 | 52.9% | 1.02 | -12.4% | -5.64% | 6.92% | — | — | — / — / — | 54.5% (-23%) | new idea (not added) |
| 58 | L. Current bot, only when Bitcoin is trending up | 15 min | $504.14 | +0.8% | 74 | 0.82 | 32.4% | 1.01 | -27.4% | 11.73% | -9.76% | 24.3% | 45.9% | 24.3% / 12.2% / 20.3% | 36.3% (-30%) | active |
| 59 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $503.81 | +0.8% | 69 | 0.77 | 39.1% | 1.03 | -25.5% | -11.56% | 13.93% | — | — | — / — / — | 62.6% (-20%) | active |
| 60 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 61 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $498.12 | -0.4% | 35 | 0.39 | 28.6% | 0.99 | -15.7% | 7.52% | -7.34% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 62 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $492.24 | -1.6% | 150 | 1.67 | 40.7% | 0.99 | -33.8% | 28.19% | -23.2% | 39.9% | 36.5% | 34.7% / 3.3% / 26.0% | 19.6% (-49%) | active |
| 63 | S120731. Bounce after a 8% drop · 5m | 5 min | $491.80 | -1.6% | 35 | 0.39 | 42.9% | 0.95 | -13.2% | 2.19% | -3.75% | 44.1% | 41.2% | 37.1% / 31.4% / 25.7% | 41.0% (-22%) | active |
| 64 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $488.61 | -2.3% | 35 | 0.39 | 40.0% | 0.93 | -12.9% | 1.57% | -3.79% | 41.2% | 47.1% | 37.1% / 34.3% / 22.9% | 39.0% (-23%) | active |
| 65 | Q. Momentum burst | 5 min | $483.04 | -3.4% | 312 | 3.47 | 42.0% | 0.97 | -31.9% | 13.95% | -15.22% | 37.9% | 41.1% | 33.7% / 6.7% / 37.8% | 15.9% (-58%) | active |
| 66 | E. Looser breakout, every 5 min | 5 min | $482.93 | -3.4% | 192 | 2.13 | 37.0% | 0.97 | -36.0% | 30.1% | -25.76% | 30.7% | 32.3% | 24.7% / 5.2% / 18.6% | 11.2% (-53%) | active |
| 67 | MD2. Short: contest rules upside down, down market only | 15 min | $480.70 | -3.9% | 76 | 0.84 | 44.7% | 0.93 | -15.1% | 0.0% | -3.86% | — | — | — / — / — | 42.4% (-20%) | active |
| 68 | K. Current entries, wide exits | 15 min | $478.36 | -4.3% | 124 | 1.38 | 35.5% | 0.96 | -39.0% | 24.98% | -23.45% | 22.3% | 41.3% | 23.0% / 2.4% / 26.2% | 16.6% (-50%) | active |
| 69 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $478.29 | -4.3% | 108 | 1.2 | 45.4% | 0.88 | -12.0% | -6.37% | 2.16% | — | — | — / — / — | 36.6% (-20%) | active |
| 70 | PF3. Contest rules, futures fees | 15 min | $472.67 | -5.5% | 171 | 1.9 | 36.3% | 0.95 | -36.4% | 25.23% | -24.51% | 31.4% | 39.1% | 26.7% / 4.7% / 21.5% | 13.9% (-50%) | active |
| 71 | A. Current bot | 15 min | $468.83 | -6.2% | 132 | 1.47 | 36.4% | 0.93 | -26.6% | -3.54% | -2.79% | 37.1% | 37.1% | 28.0% / 10.6% / 23.5% | 27.1% (-44%) | active |
| 72 | G2. Grok: bounce after an 8% drop, 2.5x target, Alpaca fees | 5 min | $467.59 | -6.5% | 33 | 0.37 | 30.3% | 0.87 | -19.0% | 3.31% | -9.48% | 40.6% | 40.6% | 38.2% / 32.4% / 23.5% | 31.4% (-29%) | active |
| 73 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $467.59 | -6.5% | 33 | 0.37 | 30.3% | 0.87 | -19.0% | 3.31% | -9.48% | 40.6% | 40.6% | 38.2% / 32.4% / 23.5% | 31.4% (-29%) | active |
| 74 | SC. Short: volume dump | 5 min | $467.48 | -6.5% | 123 | 1.37 | 45.5% | 0.9 | -15.4% | -9.62% | 3.44% | — | — | — / — / — | 36.7% (-29%) | active |
| 75 | U. Bounce after a drop | 5 min | $465.92 | -6.8% | 166 | 1.84 | 40.4% | 0.93 | -28.5% | -2.54% | -4.39% | 45.1% | 39.0% | 34.3% / 26.5% / 25.3% | 34.1% (-43%) | active |
| 76 | B. Current bot, looks every 5 min | 5 min | $462.59 | -7.5% | 188 | 2.09 | 33.0% | 0.94 | -39.7% | 20.61% | -23.29% | 34.4% | 34.9% | 25.4% / 5.8% / 20.6% | 9.0% (-55%) | active |
| 77 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $462.26 | -7.5% | 117 | 1.3 | 41.9% | 0.83 | -16.7% | -11.05% | 3.94% | — | — | — / — / — | 25.3% (-24%) | active |
| 78 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $460.36 | -7.9% | 25 | 0.28 | 32.0% | 0.67 | -20.2% | 4.64% | -12.01% | 54.2% | 37.5% | 32.0% / 24.0% / 32.0% | 19.8% (-23%) | active |
| 79 | I. Volume spike | 5 min | $454.43 | -9.1% | 61 | 0.68 | 37.7% | 0.85 | -16.5% | 3.62% | -12.29% | 39.0% | 45.8% | 44.3% / 41.0% / 4.9% | 23.4% (-34%) | active |
| 80 | SA. Short: contest rules upside down | 15 min | $452.63 | -9.5% | 164 | 1.82 | 44.5% | 0.88 | -19.0% | -14.55% | 5.94% | — | — | — / — / — | 33.5% (-32%) | active |
| 81 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $441.72 | -11.7% | 88 | 0.98 | 30.7% | 0.85 | -26.9% | -0.29% | -11.4% | 48.8% | 43.0% | 40.4% / 29.2% / 15.7% | 19.3% (-38%) | active |
| 82 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $430.24 | -13.9% | 173 | 1.92 | 46.2% | 0.85 | -31.5% | -21.99% | 10.31% | — | — | — / — / — | 34.6% (-36%) | active |
| 83 | CF2. Short: crowded longs | 15 min | $429.32 | -14.1% | 130 | 1.44 | 46.2% | 0.8 | -29.9% | -15.05% | 1.07% | — | — | — / — / — | 23.1% (-34%) | active |
| 84 | F. Breakout, no filters | 15 min | $423.19 | -15.4% | 188 | 2.09 | 38.8% | 0.84 | -36.6% | 11.97% | -24.41% | 26.3% | 33.3% | 21.1% / 3.7% / 19.5% | 8.6% (-53%) | active |
| 85 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $420.98 | -15.8% | 48 | 0.53 | 35.4% | 0.73 | -35.5% | -0.01% | -15.8% | 25.5% | 36.2% | 18.4% / 2.0% / 26.5% | 14.5% (-45%) | active |
| 86 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $416.94 | -16.6% | 96 | 1.07 | 29.2% | 0.79 | -31.5% | -8.19% | -9.17% | 48.4% | 40.9% | 41.2% / 41.2% / 10.3% | 11.4% (-44%) | active |
| 87 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $393.92 | -21.2% | 35 | 0.39 | 20.0% | 0.28 | -21.2% | -14.13% | -8.25% | 37.1% | 42.9% | 31.4% / 31.4% / 20.0% | 0.0% (-29%) | active |
| 88 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $391.89 | -21.6% | 91 | 1.01 | 28.6% | 0.71 | -34.7% | -14.28% | -8.56% | 48.3% | 39.3% | 39.6% / 36.3% / 14.3% | 6.4% (-48%) | active |
| 89 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $391.83 | -21.6% | 100 | 1.11 | 27.0% | 0.73 | -35.5% | -13.31% | -9.6% | 47.9% | 39.6% | 41.0% / 43.0% / 8.0% | 4.9% (-48%) | active |
| 90 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $391.83 | -21.6% | 100 | 1.11 | 27.0% | 0.73 | -35.5% | -13.31% | -9.6% | 47.9% | 39.6% | 41.0% / 43.0% / 8.0% | 4.9% (-48%) | active |
| 91 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $386.88 | -22.6% | 30 | 0.33 | 16.7% | 0.19 | -23.4% | -5.7% | -17.95% | 26.7% | 20.0% | 3.3% / 0.0% / 30.0% | 0.0% (-30%) | active |
| 92 | SK2. Follow stocks, futures fees | 5 min | $386.88 | -22.6% | 30 | 0.33 | 16.7% | 0.19 | -23.4% | -5.7% | -17.95% | 26.7% | 20.0% | 3.3% / 0.0% / 30.0% | 0.0% (-30%) | active |
| 93 | N. Volume spike, tight exits | 5 min | $382.14 | -23.6% | 72 | 0.8 | 40.3% | 0.54 | -25.8% | -5.16% | -19.41% | 57.1% | 34.3% | 43.1% / 44.4% / 4.2% | 0.8% (-40%) | active |
| 94 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $380.44 | -23.9% | 291 | 3.23 | 42.3% | 0.75 | -36.7% | -29.31% | 7.64% | — | — | — / — / — | 16.5% (-43%) | active |
| 95 | SR. Short: random entries (control) | 5 min | $380.38 | -23.9% | 323 | 3.59 | 48.0% | 0.78 | -36.1% | -31.61% | 11.24% | — | — | — / — / — | 16.9% (-45%) | active |
| 96 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $364.54 | -27.1% | 69 | 0.77 | 29.0% | 0.51 | -31.7% | 0.0% | -27.09% | 42.0% | 44.9% | 27.8% / 2.8% / 45.8% | 1.8% (-43%) | active |
| 97 | H. Moving-average cross | 15 min | $358.95 | -28.2% | 166 | 1.84 | 31.3% | 0.71 | -45.1% | -1.21% | -27.33% | 28.8% | 27.6% | 20.2% / 3.0% / 20.8% | 1.7% (-62%) | active |
| 98 | X. Moving-average cross, any trend | 5 min | $358.88 | -28.2% | 304 | 3.38 | 37.2% | 0.76 | -44.3% | 0.89% | -28.86% | 28.0% | 32.3% | 15.6% / 2.9% / 20.5% | 0.5% (-64%) | active |
| 99 | W. Buy the dip, any trend | 5 min | $334.37 | -33.1% | 300 | 3.33 | 38.0% | 0.69 | -44.8% | -7.28% | -27.87% | 25.2% | 30.9% | 19.8% / 0.7% / 20.5% | 0.1% (-64%) | active |
| 100 | CF1. Short squeeze: crowded shorts | 15 min | $326.77 | -34.6% | 243 | 2.7 | 39.1% | 0.66 | -47.8% | 0.5% | -34.97% | 34.0% | 33.2% | 18.4% / 0.4% / 25.3% | 0.1% (-62%) | active |
| 101 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $320.50 | -35.9% | 187 | 2.08 | 29.9% | 0.69 | -46.9% | -8.82% | -29.7% | 39.1% | 40.2% | 33.9% / 1.1% / 41.8% | 0.0% (-72%) | active |
| 102 | L7. Random entries, limit buys (control) | 5 min | $319.90 | -36.0% | 341 | 3.79 | 41.1% | 0.7 | -48.2% | -5.06% | -32.61% | 25.7% | 33.7% | 22.1% / 0.9% / 26.5% | 0.0% (-70%) | active |
| 103 | SD. Short: falling momentum | 5 min | $318.79 | -36.2% | 264 | 2.93 | 41.3% | 0.66 | -43.5% | -30.32% | -8.5% | — | — | — / — / — | 1.8% (-62%) | active |
| 104 | SE. Short: fade a spike | 5 min | $314.88 | -37.0% | 139 | 1.54 | 40.3% | 0.47 | -38.2% | -29.41% | -10.78% | — | — | — / — / — | 0.1% (-53%) | active |
| 105 | J. Current entries, tight exits | 15 min | $313.82 | -37.2% | 334 | 3.71 | 35.0% | 0.67 | -39.0% | -14.79% | -26.34% | 33.0% | 31.2% | 23.3% / 4.2% / 22.7% | 0.0% (-68%) | active |
| 106 | Y. Random entries (control) | 5 min | $299.01 | -40.2% | 330 | 3.67 | 38.2% | 0.65 | -49.7% | -12.48% | -31.67% | 26.6% | 30.6% | 22.2% / 0.3% / 26.7% | 0.0% (-72%) | active |
| 107 | G. Buy the dip | 15 min | $289.53 | -42.1% | 151 | 1.68 | 29.8% | 0.48 | -46.0% | -24.21% | -23.59% | 26.8% | 30.2% | 15.0% / 0.0% / 21.6% | 0.0% (-62%) | active |
| 108 | P. Fast breakout, no filters, every 5 min | 5 min | $269.39 | -46.1% | 704 | 7.82 | 26.6% | 0.6 | -46.8% | -39.04% | -11.62% | 27.4% | 27.0% | 21.9% / 1.8% / 18.3% | 0.0% (-73%) | active |
| 109 | Z. Random entries, quick exits (control) | 5 min | $260.66 | -47.9% | 707 | 7.86 | 25.7% | 0.57 | -47.9% | -45.4% | -4.53% | 29.7% | 24.6% | 19.0% / 0.3% / 17.0% | 0.0% (-73%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 47.3%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 21 | 100.0% | -0.19% / +0.95% | +2.98% / +5.14% | hold 4h | +0.52% / -0.62% | -0.62% | -0.62% / -0.62% / -0.62% |
| N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 29 | 81.8% | +0.15% / +3.07% | +2.67% / +3.47% | target 1R, stop x2 | +0.36% / +3.72% | +0.00% | +2.51% / +3.47% / +3.72% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 32 | 75.0% | +0.65% / +2.79% | +1.04% / +2.38% | target 1R, stop x2 | +1.11% / +1.32% | -0.07% | +2.28% / +3.07% / +1.32% |
| TD2. Short: daily downtrend, new 20-day low | 34 | 72.2% | +0.81% / +2.82% | +0.67% / +3.10% | target 1R, stop x2 | +1.17% / +1.16% | -0.15% | +1.89% / +2.91% / +1.16% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.62% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 34 | 68.8% | +0.10% / +3.07% | -0.00% / +4.21% | target 2R, stop x1.5 | +0.79% / +3.41% | +0.14% | +4.05% / +3.41% / +3.13% |
| N120915. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 68.4% | +0.10% / +3.07% | -0.77% / +4.21% | target 1.5R, stop x2 | +0.34% / +3.13% | +0.14% | +3.12% / +1.61% / +3.13% |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 105 | 66.7% | +0.55% / +3.02% | +0.14% / +1.36% | target 1R, stop x1.5 | +0.82% / +2.61% | -0.15% | +2.41% / +2.61% / +3.90% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 49 | 66.7% | +2.17% / -0.41% | +1.07% / -0.46% | hold 12h | +2.62% / +0.07% | -0.03% | +0.07% / +0.27% / +0.40% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | 64.5% | +0.33% / +3.38% | +0.36% / +2.03% | target 1R, stop x1.5 | +0.80% / +2.10% | +0.16% | +2.15% / +2.10% / +3.32% |
| MD2. Short: contest rules upside down, down market only | 78 | 64.3% | +0.02% / +0.67% | -0.48% / +0.10% | target 2R, stop x2 | +0.50% / +0.10% | -0.14% | -0.01% / +0.29% / +0.10% |
| T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser | 53 | 63.6% | +2.07% / -0.02% | +1.14% / -0.33% | hold 12h | +2.13% / +0.09% | -0.04% | +0.09% / -0.16% / +0.09% |
| S120823. Bounce after a 7% drop · 5m | 25 | 63.2% | +4.36% / -2.34% | +1.59% / -2.65% | hold 24h, stop x2 | +3.79% / -0.49% | -1.84% | +1.76% / +0.15% / -0.49% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 63.0% | +2.29% / — | +1.40% / — | hold 12h | +2.28% / — | — | — / — / — |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 117 | 63.0% | +0.18% / +3.46% | -0.25% / +0.05% | target 1.5R, stop x1.5 | +0.59% / +3.47% | +0.13% | +2.55% / +3.47% / +3.50% |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | 62.9% | +0.33% / +3.60% | +0.31% / +1.60% | target 1.5R, stop x1.5 | +0.95% / +3.04% | +0.18% | +2.44% / +3.04% / +3.06% |
| H120905. Volume spike +2.0% on 5.0x volume · 5m · London, US morning  | 44 | 62.9% | +2.71% / -0.55% | +2.88% / -1.00% | hold 4h, stop x1.5 | +3.52% / -0.62% | -0.50% | -0.71% / -0.62% / -0.56% |
| Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 44 | 62.5% | +0.91% / +3.10% | +0.20% / +0.64% | target 1R, stop x1.5 | +1.35% / +1.84% | -0.54% | +1.44% / +1.84% / +2.67% |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 80 | 62.3% | -0.46% / +3.68% | -0.11% / +2.01% | target 1.5R, stop x1.5 | +0.95% / +3.17% | +0.52% | +2.16% / +3.17% / +2.70% |
| D120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 108 | 62.3% | -0.20% / +2.80% | -0.11% / -0.04% | target 1.5R, stop x1.5 | +0.93% / +3.23% | +0.45% | +1.95% / +3.23% / +3.10% |
| Z. Random entries, quick exits (control) | 707 | 51.2% | +0.35% / — | -0.43% / — | hold 24h, stop x2 | -0.19% / — | — | — / — / — |
| A. Current bot | 132 | 47.9% | +0.46% / — | -0.26% / — | target 3R, stop x2 | -0.11% / — | — | — / — / — |
| Y. Random entries (control) | 333 | 43.4% | +0.58% / -1.53% | -0.48% / -1.43% | hold 24h, stop x1.5 | +0.07% / -1.91% | -0.67% | -1.62% / -1.91% / -1.97% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 21 | +7.80% | +4.64% | 59.5% | 9.5% | 4.8% | 0.0% | 89.7 |
| N120905. Contest rules, up market only · sweep: stop x0.75 | 68 | +5.85% | +1.37% | 23.8% | 11.8% | 2.9% | 6.9% | 5.6 |
| MD1. Contest rules, up market only | 68 | +5.85% | +1.36% | 23.6% | 11.8% | 2.9% | 6.9% | 5.6 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | +4.43% | +1.59% | 39.0% | 11.9% | 3.6% | 9.8% | 16.0 |
| N120908. Contest rules, up market only · sweep: time limit x2 | 56 | +6.33% | +1.41% | 23.4% | 12.5% | 3.6% | 11.5% | 6.8 |
| N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 27 | +13.27% | +4.40% | 33.2% | 22.2% | 7.4% | 6.7% | 37.1 |
| N120913. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 38 | +10.43% | +2.95% | 29.3% | 23.7% | 10.5% | 0.0% | 31.5 |
| N120906. Contest rules, up market only · sweep: stop x1.5 | 65 | +5.53% | +1.14% | 21.1% | 12.3% | 4.6% | 3.6% | 6.7 |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 34 | +11.35% | +3.28% | 30.1% | 26.5% | 14.7% | 5.9% | 37.1 |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | +4.31% | +1.41% | 35.9% | 11.8% | 3.5% | 15.7% | 15.0 |
| TD2. Short: daily downtrend, new 20-day low | 34 | +10.94% | +3.03% | 27.7% | 17.6% | 8.8% | 0.0% | 32.0 |
| H120905. Volume spike +2.0% on 5.0x volume · 5m · London, US morning  | 43 | +6.46% | +1.75% | 28.6% | 23.3% | 4.7% | 13.6% | 3.1 |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 104 | +3.91% | +1.13% | 32.6% | 8.7% | 1.9% | 1.6% | 9.2 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | +5.25% | +1.83% | 36.0% | 12.5% | 9.4% | 18.2% | 15.0 |
| N120901. Contest rules, up market only · sweep: breakout_lookback 20  | 69 | +5.25% | +0.88% | 18.0% | 11.6% | 2.9% | 3.7% | 4.8 |
| N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 76 | +5.13% | +0.83% | 16.7% | 13.2% | 1.3% | 9.1% | 5.5 |
| R120801. Volume spike (5x), futures fees · up/chop market only | 35 | +6.83% | +1.86% | 30.5% | 25.7% | 2.9% | 15.8% | 4.8 |
| N120915. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | +10.60% | +2.70% | 26.6% | 27.0% | 16.2% | 0.0% | 31.5 |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 32 | +10.95% | +2.85% | 26.0% | 21.9% | 9.4% | 5.9% | 28.1 |
| M. Big breakouts | 47 | +6.64% | +1.00% | 15.1% | 25.5% | 12.8% | 31.6% | 12.5 |
| A. Current bot | 132 | +4.83% | +0.24% | 9.5% | 16.7% | 5.3% | 12.5% | 5.5 |
| Y. Random entries (control) | 330 | +2.96% | -0.46% | -10.2% | 12.1% | 3.3% | 12.7% | 6.6 |
| Z. Random entries, quick exits (control) | 707 | +1.52% | -0.07% | 2.1% | 1.1% | 0.0% | 0.5% | 1.8 |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| MD1 | +29.8% | 100% of 8 | yes | breakout_lookback 20 -> 27: +36.4% |
| X120901 | +25.8% | 100% of 4 | yes | time limit x2: +33.6% |
| N120805 | +23.0% | 100% of 3 | yes | stop x1.5: +23.4% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120901 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H120902 | X120901 | US afternoon (12-4 PM ET) | $+73.39 / $+108.04 | no |
| H120903 | N120816 | US morning (8 AM-12 PM ET) | $+42.92 / $+91.29 | no |
| H120904 | M | Asia (7 PM-2 AM ET) | $-17.64 / $-47.48 | yes |
| H120905 | S120708 | London (2-8 AM ET), US morning (8 AM-12 PM ET) | $-30.35 / $-9.40 | no |
| R120901 | X120901 | market: up or chop | $+0.00 / $+108.04 | no |
| R120902 | N120816 | market: chop | $+0.00 / $+91.29 | no |
| R120903 | M | market: up | $+0.00 / $-47.48 | yes |
| R120904 | S120708 | market: up | $+0.00 / $-9.40 | yes |
| R120905 | PF1 | market: up | $+0.00 / $-9.40 | yes |
