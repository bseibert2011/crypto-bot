# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-10 to 2026-12-09) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 69 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120905. Contest rules, up market only · sweep: stop x0.75 | 15 min | $12947.93 | +29.5% | 68 | 0.76 | 42.6% | 1.66 | -11.8% | 29.48% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 90.1% (-6%) | retired |
| 2 | MD1. Contest rules, up market only | 15 min | $12937.75 | +29.4% | 68 | 0.76 | 42.6% | 1.65 | -11.8% | 29.38% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 89.8% (-6%) | active |
| 3 | N120906. Contest rules, up market only · sweep: stop x1.5 | 15 min | $12575.78 | +25.8% | 64 | 0.71 | 46.9% | 1.64 | -9.8% | 25.76% | 0.0% | 39.1% | 31.2% | 29.7% / 4.7% / 21.9% | 89.7% (-8%) | retired |
| 4 | N120908. Contest rules, up market only · sweep: time limit x2 | 15 min | $12195.47 | +21.9% | 56 | 0.62 | 42.9% | 1.51 | -12.6% | 21.95% | 0.0% | 39.3% | 37.5% | 37.5% / 8.9% / 25.0% | 82.9% (-14%) | retired |
| 5 | N120901. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $12067.76 | +20.7% | 69 | 0.77 | 42.0% | 1.44 | -10.9% | 20.68% | 0.0% | 39.1% | 39.1% | 27.5% / 8.7% / 27.5% | 82.9% (-11%) | retired |
| 6 | N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $12056.69 | +20.6% | 75 | 0.83 | 46.7% | 1.45 | -8.0% | 20.57% | 0.0% | 42.7% | 36.0% | 32.0% / 14.7% / 18.7% | 88.9% (-5%) | retired |
| 7 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12055.41 | +20.6% | 85 | 0.94 | 60.0% | 1.39 | -17.6% | -0.8% | 21.53% | — | — | — / — / — | 95.1% (+0%) | active |
| 8 | H120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $11708.94 | +17.1% | 44 | 0.49 | 54.5% | 1.58 | -11.3% | 2.56% | 14.16% | — | — | — / — / — | 92.0% (-3%) | retired |
| 9 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $11701.60 | +17.0% | 66 | 0.73 | 50.0% | 1.37 | -20.1% | -9.44% | 29.22% | — | — | — / — / — | 91.0% (-5%) | active |
| 10 | N120913. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x0.75 | 5 min | $11701.60 | +17.0% | 66 | 0.73 | 50.0% | 1.37 | -20.1% | -9.44% | 29.22% | — | — | — / — / — | 91.0% (-5%) | retired |
| 11 | H120904. Momentum +2.7% in 2 candles · 5m · London, US morning, US afternoon only | 5 min | $11644.38 | +16.4% | 44 | 0.49 | 43.2% | 1.57 | -10.3% | 20.41% | -3.3% | 44.2% | 39.5% | 52.3% / 22.7% / 13.6% | 85.1% (-8%) | retired |
| 12 | H120901. Contest rules, up market only · Asia, London, US evening only | 15 min | $11641.29 | +16.4% | 60 | 0.67 | 46.7% | 1.46 | -7.5% | 16.41% | 0.0% | 31.7% | 40.0% | 31.7% / 5.0% / 23.3% | 80.7% (-12%) | retired |
| 13 | N120909. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $11636.98 | +16.4% | 87 | 0.97 | 59.8% | 1.34 | -17.8% | -1.26% | 17.85% | — | — | — / — / — | 94.1% (-1%) | retired |
| 14 | N120911. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $11636.10 | +16.4% | 104 | 1.16 | 58.7% | 1.3 | -15.5% | -1.86% | 18.57% | — | — | — / — / — | 93.3% (-2%) | retired |
| 15 | N120914. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x1.5 | 5 min | $11626.90 | +16.3% | 65 | 0.72 | 49.2% | 1.36 | -21.0% | -10.54% | 29.96% | — | — | — / — / — | 90.1% (-6%) | retired |
| 16 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11554.53 | +15.6% | 55 | 0.61 | 40.0% | 1.44 | -7.1% | 14.98% | 0.49% | 46.3% | 33.3% | 50.9% / 25.5% / 14.5% | 78.6% (-11%) | active |
| 17 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11510.55 | +15.1% | 29 | 0.32 | 48.3% | 1.77 | -5.2% | 15.7% | -0.51% | 41.4% | 48.3% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 18 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 1.62% | 13.21% | — | — | — / — / — | 90.3% (-5%) | active |
| 19 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 1.62% | 13.21% | — | — | — / — / — | 90.3% (-5%) | active |
| 20 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11480.30 | +14.8% | 58 | 0.64 | 44.8% | 1.34 | -23.1% | -16.78% | 37.95% | — | — | — / — / — | 85.4% (-9%) | active |
| 21 | N120907. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $11448.58 | +14.5% | 96 | 1.07 | 43.8% | 1.33 | -11.1% | 14.49% | 0.0% | 37.5% | 32.3% | 27.1% / 7.3% / 22.9% | 73.1% (-17%) | retired |
| 22 | M. Big breakouts | 5 min | $11383.45 | +13.8% | 47 | 0.52 | 38.3% | 1.36 | -18.0% | 31.68% | -13.55% | 25.5% | 36.2% | 29.8% / 10.6% / 10.6% | 69.9% (-20%) | active |
| 23 | R120903. Momentum +2.7% in 2 candles · 5m · up/chop market only | 5 min | $11371.10 | +13.7% | 32 | 0.36 | 46.9% | 1.75 | -4.9% | 14.98% | -1.11% | 43.8% | 34.4% | 56.2% / 18.8% / 15.6% | 86.7% (-5%) | retired |
| 24 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11335.40 | +13.3% | 35 | 0.39 | 54.3% | 1.74 | -7.2% | 17.06% | -3.17% | 40.0% | 48.6% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 25 | N120916. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $11333.81 | +13.3% | 61 | 0.68 | 49.2% | 1.29 | -20.1% | -12.88% | 30.1% | — | — | — / — / — | 88.6% (-7%) | retired |
| 26 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11157.44 | +11.6% | 58 | 0.64 | 44.8% | 1.42 | -7.9% | 17.06% | -4.69% | 36.8% | 47.4% | 49.2% / 20.3% / 15.3% | 80.7% (-10%) | active |
| 27 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11116.51 | +11.2% | 37 | 0.41 | 45.9% | 1.33 | -12.5% | -1.59% | 12.96% | — | — | — / — / — | 82.8% (-11%) | active |
| 28 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11112.89 | +11.1% | 58 | 0.64 | 44.8% | 1.38 | -9.1% | 15.89% | -4.11% | 42.1% | 45.6% | 49.2% / 22.0% / 15.3% | 79.2% (-10%) | active |
| 29 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11074.57 | +10.8% | 89 | 0.99 | 38.2% | 1.15 | -22.4% | 34.0% | -17.35% | 35.2% | 44.3% | 42.9% / 33.0% / 15.4% | 53.6% (-37%) | active |
| 30 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11057.08 | +10.6% | 30 | 0.33 | 50.0% | 1.59 | -6.0% | 12.49% | -1.71% | 36.7% | 36.7% | 56.7% / 23.3% / 10.0% | 85.4% (-6%) | active |
| 31 | S120928. Short: Follow stocks: Nasdaq +0.6% today, Bitcoin-up only · 15m | 15 min | $11050.89 | +10.5% | 23 | 0.26 | 56.5% | 1.65 | -11.9% | -2.96% | 13.88% | — | — | — / — / — | 84.9% (-8%) | new idea (not added) |
| 32 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11039.45 | +10.4% | 43 | 0.48 | 44.2% | 1.26 | -12.2% | 0.0% | 10.39% | — | — | — / — / — | 77.5% (-13%) | active |
| 33 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11035.79 | +10.4% | 49 | 0.54 | 38.8% | 1.3 | -8.0% | 15.7% | -4.62% | 35.4% | 47.9% | 60.0% / 22.0% / 8.0% | 72.4% (-14%) | active |
| 34 | R120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $10914.93 | +9.2% | 18 | 0.2 | 55.6% | 1.75 | -7.1% | 1.29% | 7.76% | — | — | — / — / — | — | retired |
| 35 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $10858.93 | +8.6% | 80 | 0.89 | 46.2% | 1.17 | -21.7% | -8.56% | 18.76% | — | — | — / — / — | 83.5% (-12%) | active |
| 36 | SK3. Short: stocks falling, coin turning down | 5 min | $10816.87 | +8.2% | 37 | 0.41 | 43.2% | 1.43 | -12.2% | -5.24% | 14.15% | — | — | — / — / — | 82.9% (-7%) | active |
| 37 | N120910. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $10772.69 | +7.7% | 80 | 0.89 | 55.0% | 1.1 | -23.7% | -7.22% | 16.11% | — | — | — / — / — | 71.3% (-20%) | retired |
| 38 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10741.65 | +7.4% | 52 | 0.58 | 42.3% | 1.26 | -9.2% | 13.11% | -5.04% | 41.2% | 37.3% | 50.9% / 18.9% / 15.1% | 67.2% (-15%) | active |
| 39 | S120903. Short: Momentum +2.4% in 6 candles · 5m · down market | 5 min | $10725.38 | +7.2% | 57 | 0.63 | 43.9% | 1.16 | -10.2% | 0.0% | 7.25% | — | — | — / — / — | 68.5% (-16%) | new idea (not added) |
| 40 | N120904. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $10664.15 | +6.6% | 71 | 0.79 | 43.7% | 1.14 | -8.6% | 6.64% | 0.0% | 42.3% | 33.8% | 25.4% / 14.1% / 31.0% | 56.7% (-22%) | retired |
| 41 | Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10595.92 | +6.0% | 45 | 0.5 | 60.0% | 1.24 | -6.0% | 3.76% | 2.12% | — | — | — / — / — | 73.8% (-9%) | new idea (not added) |
| 42 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10576.33 | +5.8% | 49 | 0.54 | 40.8% | 1.22 | -13.4% | 16.11% | -8.91% | 50.0% | 41.7% | 38.0% / 14.0% / 26.0% | 62.3% (-15%) | active |
| 43 | S120823. Bounce after a 7% drop · 5m | 5 min | $10535.25 | +5.3% | 25 | 0.28 | 44.0% | 1.21 | -14.8% | 18.57% | -11.14% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 56.8% (-20%) | active |
| 44 | R120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · chop market only | 5 min | $10503.98 | +5.0% | 20 | 0.22 | 65.0% | 1.54 | -6.2% | -0.13% | 5.17% | — | — | — / — / — | 75.8% (-7%) | retired |
| 45 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $10422.55 | +4.2% | 71 | 0.79 | 39.4% | 1.09 | -22.4% | -10.14% | 15.98% | — | — | — / — / — | 70.9% (-18%) | active |
| 46 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $10396.70 | +4.0% | 71 | 0.79 | 39.4% | 1.08 | -23.0% | -10.53% | 16.2% | — | — | — / — / — | 68.9% (-18%) | active |
| 47 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10299.05 | +3.0% | 35 | 0.39 | 62.9% | 2.14 | -2.3% | -1.28% | 4.33% | — | — | — / — / — | 96.0% (+0%) | active |
| 48 | Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10291.06 | +2.9% | 23 | 0.26 | 52.2% | 1.21 | -9.7% | -2.78% | 5.85% | — | — | — / — / — | 61.6% (-10%) | new idea (not added) |
| 49 | LA. Contest bot rules, limit buys | 15 min | $10201.28 | +2.0% | 158 | 1.76 | 36.1% | 1.01 | -34.4% | 37.06% | -25.57% | 32.7% | 39.7% | 27.7% / 3.8% / 22.6% | 19.6% (-48%) | active |
| 50 | K. Current entries, wide exits | 15 min | $10132.69 | +1.3% | 125 | 1.39 | 36.8% | 1.0 | -34.3% | 30.61% | -22.42% | 26.8% | 39.0% | 27.8% / 1.6% / 27.0% | 27.8% (-48%) | active |
| 51 | S120939. Momentum +4.1% in 2 candles, Bitcoin-up only, limit buys · 15m | 15 min | $10119.29 | +1.2% | 32 | 0.36 | 53.1% | 1.07 | -4.6% | 0.43% | 0.76% | 40.6% | 46.9% | 50.0% / 46.9% / 0.0% | 61.6% (-10%) | new idea (not added) |
| 52 | D. Looser breakout | 15 min | $10110.78 | +1.1% | 181 | 2.01 | 40.9% | 1.0 | -33.3% | 22.57% | -17.51% | 33.7% | 38.8% | 32.4% / 4.4% / 19.2% | 25.8% (-42%) | active |
| 53 | K120901. Short: big-swing signs: day of the week (0 = Monday, UTC) 3 to 4 and Nasdaq 100 today +0.5% to +0.9% · 15m | 15 min | $10079.98 | +0.8% | 6 | 0.07 | 33.3% | 1.12 | -7.5% | 0.0% | 0.8% | — | — | — / — / — | — | new idea (not added) |
| 54 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10063.71 | +0.6% | 6 | 0.07 | 66.7% | 2.86 | -0.7% | 0.64% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 55 | TD1. Daily trend: new 20-day high | 15 min | $10033.40 | +0.3% | 18 | 0.2 | 33.3% | 1.01 | -18.8% | 0.33% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 56 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10031.20 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.31% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 57 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10013.70 | +0.1% | 35 | 0.39 | 28.6% | 1.01 | -14.7% | 7.94% | -7.23% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 58 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10002.77 | +0.0% | 44 | 0.49 | 38.6% | 1.0 | -12.6% | 2.5% | -2.42% | — | — | — / — / — | 48.8% (-23%) | active |
| 59 | S120910. Short squeeze: funding under -0.48 bp/h, limit buys · 5m | 5 min | $10000.82 | +0.0% | 67 | 0.74 | 38.8% | 0.99 | -16.9% | -0.39% | 0.4% | 47.0% | 25.8% | 27.9% / 0.0% / 27.9% | 48.7% (-19%) | new idea (not added) |
| 60 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 61 | S120921. Short: US-close fade: coin -1.3% in the last hour · 15m · down market | 15 min | $9997.15 | -0.0% | 1 | 0.01 | 0.0% | 0.0 | -0.4% | 0.0% | -0.03% | — | — | — / — / — | — | new idea (not added) |
| 62 | L. Current bot, only when Bitcoin is trending up | 15 min | $9994.50 | -0.1% | 73 | 0.81 | 37.0% | 1.02 | -26.7% | 14.88% | -13.0% | 27.4% | 45.2% | 27.4% / 11.0% / 24.7% | 33.9% (-30%) | active |
| 63 | U120902. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.2% and Coinbase stock today -3.9% to -2.7% · 5m | 5 min | $9988.47 | -0.1% | 20 | 0.22 | 55.0% | 1.04 | -21.6% | -1.9% | 1.82% | — | — | — / — / — | 55.4% (-21%) | new idea (not added) |
| 64 | S120916. Short: Strongest coins (top 26% by 7 days) · 5m | 5 min | $9982.37 | -0.2% | 164 | 1.82 | 53.0% | 0.99 | -17.1% | -5.92% | 6.1% | — | — | — / — / — | 55.8% (-29%) | new idea (not added) |
| 65 | Q. Momentum burst | 5 min | $9969.82 | -0.3% | 299 | 3.32 | 43.5% | 1.0 | -26.6% | 17.05% | -14.83% | 37.5% | 41.2% | 33.6% / 7.0% / 38.5% | 32.5% (-50%) | active |
| 66 | MD2. Short: contest rules upside down, down market only | 15 min | $9949.90 | -0.5% | 79 | 0.88 | 46.8% | 0.99 | -14.1% | 0.0% | -0.5% | — | — | — / — / — | 53.0% (-19%) | active |
| 67 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9899.34 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.01% | — | — | — / — / — | — | active |
| 68 | H120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · US afternoon only | 5 min | $9850.73 | -1.5% | 66 | 0.73 | 50.0% | 0.97 | -19.9% | -15.48% | 16.56% | — | — | — / — / — | 59.6% (-19%) | retired |
| 69 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9830.21 | -1.7% | 5 | 0.06 | 0.0% | 0.0 | -2.4% | -0.02% | -1.67% | — | — | — / — / — | — | active |
| 70 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $9806.32 | -1.9% | 149 | 1.66 | 39.6% | 0.98 | -33.3% | 28.77% | -23.85% | 39.9% | 37.2% | 34.4% / 3.3% / 27.2% | 17.4% (-50%) | active |
| 71 | S120731. Bounce after a 8% drop · 5m | 5 min | $9723.09 | -2.8% | 35 | 0.39 | 40.0% | 0.91 | -13.5% | 1.4% | -4.12% | 44.1% | 44.1% | 34.3% / 34.3% / 25.7% | 38.0% (-23%) | active |
| 72 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $9594.07 | -4.1% | 35 | 0.39 | 37.1% | 0.87 | -14.1% | 0.91% | -4.93% | 44.1% | 47.1% | 37.1% / 34.3% / 22.9% | 33.5% (-25%) | active |
| 73 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9459.37 | -5.4% | 107 | 1.19 | 48.6% | 0.85 | -11.7% | -6.46% | 1.13% | — | — | — / — / — | 31.6% (-21%) | active |
| 74 | E. Looser breakout, every 5 min | 5 min | $9440.52 | -5.6% | 190 | 2.11 | 38.4% | 0.94 | -35.8% | 21.08% | -22.03% | 35.5% | 33.9% | 30.4% / 5.2% / 20.4% | 15.2% (-51%) | active |
| 75 | I. Volume spike | 5 min | $9356.42 | -6.4% | 61 | 0.68 | 37.7% | 0.89 | -14.7% | 4.68% | -10.62% | 40.0% | 45.0% | 43.5% / 41.9% / 4.8% | 23.4% (-34%) | active |
| 76 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $9315.70 | -6.8% | 49 | 0.54 | 28.6% | 0.24 | -6.8% | -5.21% | -1.73% | 12.2% | 30.6% | 18.4% / 0.0% / 28.6% | 0.1% (-11%) | active |
| 77 | U. Bounce after a drop | 5 min | $9304.92 | -7.0% | 164 | 1.82 | 40.9% | 0.92 | -27.0% | -2.54% | -4.53% | 46.6% | 38.0% | 36.0% / 26.2% / 24.4% | 36.7% (-40%) | active |
| 78 | B. Current bot, looks every 5 min | 5 min | $9294.56 | -7.0% | 181 | 2.01 | 33.7% | 0.93 | -38.5% | 20.37% | -22.78% | 35.8% | 38.0% | 29.0% / 6.6% / 24.0% | 9.9% (-54%) | active |
| 79 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $9263.72 | -7.4% | 26 | 0.29 | 30.8% | 0.67 | -19.1% | 4.36% | -11.24% | 52.0% | 40.0% | 34.6% / 23.1% / 30.8% | 23.4% (-23%) | active |
| 80 | SC. Short: volume dump | 5 min | $9252.82 | -7.5% | 122 | 1.36 | 44.3% | 0.88 | -16.1% | -8.32% | 0.93% | — | — | — / — / — | 32.8% (-31%) | active |
| 81 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $9078.46 | -9.2% | 88 | 0.98 | 30.7% | 0.86 | -24.7% | 2.74% | -11.64% | 49.4% | 42.5% | 40.4% / 28.1% / 15.7% | 19.7% (-38%) | active |
| 82 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9006.29 | -9.9% | 34 | 0.38 | 26.5% | 0.75 | -17.7% | -1.0% | -9.02% | 43.8% | 40.6% | 35.3% / 35.3% / 23.5% | 26.4% (-33%) | active |
| 83 | CF2. Short: crowded longs | 15 min | $8935.43 | -10.7% | 121 | 1.34 | 47.1% | 0.81 | -24.1% | -12.3% | 1.89% | — | — | — / — / — | 21.6% (-33%) | active |
| 84 | SR. Short: random entries (control) | 5 min | $8903.11 | -11.0% | 320 | 3.56 | 51.6% | 0.89 | -26.6% | -19.14% | 10.11% | — | — | — / — / — | 41.8% (-34%) | active |
| 85 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $8872.86 | -11.3% | 117 | 1.3 | 41.9% | 0.7 | -20.5% | -10.86% | -0.46% | — | — | — / — / — | 18.1% (-26%) | active |
| 86 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $8743.85 | -12.6% | 95 | 1.06 | 29.5% | 0.82 | -28.5% | -3.01% | -9.85% | 49.5% | 40.9% | 41.7% / 40.6% / 10.4% | 15.1% (-42%) | active |
| 87 | PF3. Contest rules, futures fees | 15 min | $8738.79 | -12.6% | 169 | 1.88 | 34.3% | 0.87 | -41.5% | 26.84% | -31.1% | 31.7% | 41.3% | 27.1% / 5.3% / 24.1% | 4.8% (-59%) | active |
| 88 | F. Breakout, no filters | 15 min | $8478.86 | -15.2% | 185 | 2.06 | 39.5% | 0.84 | -34.2% | 10.0% | -22.92% | 30.6% | 37.2% | 23.2% / 4.3% / 21.1% | 7.9% (-54%) | active |
| 89 | SA. Short: contest rules upside down | 15 min | $8464.92 | -15.3% | 164 | 1.82 | 45.7% | 0.79 | -22.6% | -19.19% | 4.75% | — | — | — / — / — | 18.5% (-38%) | active |
| 90 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $8276.70 | -17.2% | 98 | 1.09 | 27.6% | 0.76 | -32.0% | -7.71% | -10.32% | 49.0% | 39.6% | 41.4% / 42.4% / 8.1% | 7.1% (-46%) | active |
| 91 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $8275.59 | -17.2% | 89 | 0.99 | 29.2% | 0.75 | -30.9% | -8.69% | -9.37% | 49.4% | 39.1% | 40.0% / 35.6% / 14.4% | 9.1% (-45%) | active |
| 92 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $8241.88 | -17.6% | 34 | 0.38 | 20.6% | 0.3 | -17.7% | -11.12% | -7.27% | 35.3% | 44.1% | 35.3% / 29.4% / 17.6% | 0.2% (-29%) | active |
| 93 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $8219.62 | -17.8% | 191 | 2.12 | 46.1% | 0.81 | -32.7% | -21.6% | 4.84% | — | — | — / — / — | 30.1% (-40%) | active |
| 94 | N. Volume spike, tight exits | 5 min | $7887.39 | -21.1% | 73 | 0.81 | 39.7% | 0.54 | -23.7% | -3.47% | -18.29% | 57.7% | 33.8% | 42.5% / 45.2% / 4.1% | 1.1% (-41%) | active |
| 95 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $7871.34 | -21.3% | 50 | 0.56 | 30.0% | 0.65 | -39.7% | -0.94% | -20.54% | 26.5% | 32.7% | 15.7% / 0.0% / 37.3% | 6.6% (-51%) | active |
| 96 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $7420.71 | -25.8% | 30 | 0.33 | 6.7% | 0.12 | -26.6% | -5.37% | -21.58% | 26.7% | 23.3% | 3.3% / 0.0% / 33.3% | 0.0% (-34%) | active |
| 97 | H. Moving-average cross | 15 min | $7315.17 | -26.9% | 161 | 1.79 | 35.4% | 0.71 | -42.8% | -0.67% | -26.35% | 30.8% | 31.4% | 21.6% / 3.1% / 25.9% | 1.2% (-62%) | active |
| 98 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $7129.83 | -28.7% | 85 | 0.94 | 29.4% | 0.51 | -33.2% | 0.0% | -28.7% | 40.0% | 42.4% | 33.0% / 2.3% / 42.0% | 1.0% (-47%) | active |
| 99 | SD. Short: falling momentum | 5 min | $6965.65 | -30.3% | 250 | 2.78 | 42.0% | 0.69 | -35.5% | -21.55% | -11.21% | — | — | — / — / — | 2.6% (-57%) | active |
| 100 | CF1. Short squeeze: crowded shorts | 15 min | $6887.74 | -31.1% | 240 | 2.67 | 40.0% | 0.68 | -45.2% | 2.26% | -32.65% | 34.6% | 32.5% | 18.6% / 0.4% / 25.6% | 0.3% (-61%) | active |
| 101 | L7. Random entries, limit buys (control) | 5 min | $6877.83 | -31.2% | 346 | 3.84 | 41.3% | 0.73 | -46.5% | -4.94% | -27.64% | 26.9% | 36.0% | 22.5% / 0.6% / 29.2% | 0.0% (-70%) | active |
| 102 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $6708.84 | -32.9% | 186 | 2.07 | 31.2% | 0.69 | -43.9% | -8.51% | -26.67% | 43.1% | 37.6% | 35.8% / 1.6% / 36.9% | 0.2% (-71%) | active |
| 103 | SE. Short: fade a spike | 5 min | $6652.89 | -33.5% | 133 | 1.48 | 39.1% | 0.47 | -35.0% | -26.06% | -10.02% | — | — | — / — / — | 0.0% (-53%) | active |
| 104 | X. Moving-average cross, any trend | 5 min | $6588.34 | -34.1% | 314 | 3.49 | 35.0% | 0.7 | -46.8% | -11.08% | -25.9% | 29.5% | 35.9% | 17.1% / 2.2% / 23.1% | 0.0% (-70%) | active |
| 105 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $6247.38 | -37.5% | 302 | 3.36 | 42.4% | 0.6 | -45.2% | -39.17% | 2.7% | — | — | — / — / — | 2.0% (-57%) | active |
| 106 | Y. Random entries (control) | 5 min | $6171.92 | -38.3% | 346 | 3.84 | 37.9% | 0.67 | -48.7% | -9.48% | -31.81% | 28.7% | 33.3% | 23.4% / 1.2% / 26.3% | 0.0% (-72%) | active |
| 107 | W. Buy the dip, any trend | 5 min | $5894.29 | -41.1% | 315 | 3.5 | 33.7% | 0.62 | -48.0% | -13.82% | -31.6% | 30.4% | 33.0% | 18.9% / 0.6% / 20.8% | 0.0% (-74%) | active |
| 108 | G. Buy the dip | 15 min | $5796.05 | -42.0% | 145 | 1.61 | 31.7% | 0.45 | -47.1% | -29.84% | -17.39% | 28.7% | 36.4% | 18.5% / 0.0% / 24.7% | 0.0% (-64%) | active |
| 109 | Z. Random entries, quick exits (control) | 5 min | $3755.91 | -62.4% | 1130 | 12.56 | 24.7% | 0.51 | -62.5% | -44.63% | -32.16% | 26.9% | 29.2% | 18.3% / 0.5% / 19.6% | 0.0% (-94%) | active |
| 110 | A. Current bot | 15 min | $366.93 | -26.6% | 203 | 2.26 | 32.0% | 0.78 | -43.3% | -2.95% | -24.38% | 34.8% | 37.8% | 26.5% / 7.4% / 25.0% | 0.7% (-69%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 43.8%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.11% / +0.86% | target 2R, stop x2 | +2.59% / +3.75% | +1.33% | +1.92% / +4.46% / +3.75% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.09% / +3.05% | -0.46% / +3.23% | target 1.5R, stop x2 | +0.10% / +2.83% | +0.09% | +0.67% / +3.11% / +2.83% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.57% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.21% / +3.05% | +0.53% / +3.23% | target 2R, 12h, stop x1.5 | +0.25% / +0.56% | +0.09% | +0.67% / +0.56% / +2.83% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.21% / +3.05% | +0.53% / +3.23% | target 2R, 12h, stop x1.5 | +0.25% / +0.56% | +0.09% | +0.67% / +0.56% / +2.83% |
| SK3. Short: stocks falling, coin turning down | 37 | 68.2% | -0.33% / +4.17% | -0.95% / +3.04% | target 2R, 12h | +0.69% / +1.22% | -0.13% | +1.22% / -0.13% / +1.84% |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 106 | 67.1% | +0.71% / +2.88% | +0.23% / +1.27% | target 1R, stop x1.5 | +0.90% / +2.49% | -0.08% | +2.34% / +2.49% / +5.43% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 50 | 65.9% | +2.01% / -0.10% | +0.90% / +0.09% | hold 12h | +2.58% / -0.51% | -0.65% | -0.51% / -0.34% / -0.46% |
| Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 47 | 65.6% | +1.13% / +2.39% | +0.53% / -0.07% | target 1R, stop x1.5 | +1.87% / +1.34% | -0.57% | +1.64% / +1.34% / +2.20% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | 65.1% | +0.54% / +3.22% | +0.47% / +1.73% | target 1R, stop x1.5 | +0.90% / +1.94% | +0.26% | +2.05% / +1.94% / +4.15% |
| R120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 20 | 64.3% | -0.25% / — | +0.71% / — | target 1R, stop x2 | +1.75% / — | — | — / — / — |
| H120904. Momentum +2.7% in 2 candles · 5m · London, US morning, US af | 44 | 64.1% | +3.26% / -0.52% | +2.38% / -0.24% | target 2R, stop x2 | +4.33% / +0.37% | -0.23% | -0.18% / -0.48% / +0.37% |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 88 | 63.5% | +0.54% / +3.46% | +0.42% / +1.42% | target 1.5R, stop x1.5 | +1.10% / +2.82% | +0.28% | +2.30% / +2.82% / +2.74% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 119 | 63.1% | +0.33% / +3.21% | -0.24% / -0.15% | target 1.5R, stop x1.5 | +0.75% / +3.11% | +0.24% | +2.30% / +3.11% / +3.33% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 63.0% | +2.25% / — | +1.39% / — | hold 12h | +2.27% / — | — | — / — / — |
| T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser | 53 | 62.2% | +1.93% / +0.07% | +1.03% / -0.52% | hold 12h | +2.11% / -0.35% | -0.49% | -0.35% / -0.73% / -0.23% |
| Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 25 | 61.9% | +0.03% / +4.33% | -0.33% / +3.55% | target 1R, stop x2 | -0.01% / +3.83% | +0.01% | +3.83% / +1.99% / +3.83% |
| H120902. Short: early signs of a drop: S&P 500 over the last hour (ma | 67 | 60.9% | +1.26% / +2.26% | -0.61% / +1.50% | target 3R, stop x1.5 | +1.21% / +2.42% | -0.77% | +1.81% / +2.42% / +2.90% |
| L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 59 | 60.8% | +1.26% / +0.09% | +1.31% / -0.43% | hold 12h | +1.67% / -0.32% | -0.49% | -0.32% / -0.69% / -0.40% |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 71 | 60.4% | -0.02% / +1.58% | -0.59% / +2.73% | target 1R, stop x2 | +1.01% / +2.62% | +0.89% | +1.67% / +1.57% / +2.62% |
| Z. Random entries, quick exits (control) | 1132 | 44.6% | +0.17% / -0.75% | -0.56% / -0.85% | hold 24h, stop x2 | -0.37% / -1.22% | -0.63% | -0.92% / -1.26% / -1.22% |
| A. Current bot | 204 | 44.5% | +0.28% / -2.45% | -0.30% / -2.19% | hold 12h, stop x1.5 | -0.21% / -2.44% | -1.30% | -2.48% / -2.44% / -2.26% |
| Y. Random entries (control) | 348 | 42.9% | +0.44% / -0.89% | -0.40% / -1.29% | hold 24h, stop x1.5 | -0.06% / -1.46% | -0.61% | -1.36% / -1.46% / -1.28% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N120905. Contest rules, up market only · sweep: stop x0.75 | 68 | +5.85% | +1.37% | 23.8% | 11.8% | 2.9% | 6.9% | 5.6 |
| MD1. Contest rules, up market only | 68 | +5.85% | +1.36% | 23.6% | 11.8% | 2.9% | 6.9% | 5.6 |
| N120906. Contest rules, up market only · sweep: stop x1.5 | 64 | +5.68% | +1.31% | 23.4% | 12.5% | 4.7% | 3.3% | 7.2 |
| N120908. Contest rules, up market only · sweep: time limit x2 | 56 | +6.37% | +1.30% | 21.5% | 12.5% | 3.6% | 12.5% | 6.6 |
| N120901. Contest rules, up market only · sweep: breakout_lookback 20  | 69 | +5.63% | +1.01% | 18.8% | 13.0% | 2.9% | 3.4% | 4.8 |
| N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 75 | +5.43% | +1.06% | 19.9% | 16.0% | 2.7% | 5.7% | 5.6 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | +4.39% | +1.52% | 37.8% | 11.8% | 3.5% | 9.8% | 16.0 |
| H120903. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +5.19% | +1.89% | 38.1% | 11.4% | 9.1% | 12.5% | 10.7 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 66 | +5.34% | +1.78% | 34.4% | 13.6% | 10.6% | 18.2% | 17.7 |
| N120913. Short: early signs of a drop: S&P 500 over the last hour (ma | 66 | +5.34% | +1.78% | 34.4% | 13.6% | 10.6% | 18.2% | 17.7 |
| H120904. Momentum +2.7% in 2 candles · 5m · London, US morning, US af | 44 | +9.63% | +2.09% | 23.7% | 34.1% | 18.2% | 5.3% | 5.9 |
| H120901. Contest rules, up market only · Asia, London, US evening onl | 60 | +5.13% | +1.02% | 20.3% | 10.0% | 3.3% | 7.1% | 7.6 |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | +4.29% | +1.40% | 35.7% | 11.5% | 3.4% | 15.4% | 15.0 |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 104 | +3.91% | +1.13% | 32.6% | 8.7% | 1.9% | 1.6% | 9.2 |
| N120914. Short: early signs of a drop: S&P 500 over the last hour (ma | 65 | +5.48% | +1.70% | 32.1% | 15.4% | 12.3% | 18.8% | 17.8 |
| S120734. Momentum +2.7% in 2 candles · 5m | 55 | +8.69% | +1.60% | 21.3% | 29.1% | 18.2% | 4.5% | 5.4 |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | +6.82% | +2.17% | 33.9% | 27.6% | 20.7% | 7.1% | 2.5 |
| TD2. Short: daily downtrend, new 20-day low | 37 | +11.12% | +2.92% | 27.4% | 21.6% | 8.1% | 0.0% | 27.0 |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | +11.12% | +2.92% | 27.4% | 21.6% | 8.1% | 0.0% | 27.0 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 58 | +6.88% | +1.97% | 29.6% | 24.1% | 19.0% | 26.9% | 19.7 |
| Y. Random entries (control) | 346 | +3.24% | -0.37% | -7.2% | 11.8% | 3.2% | 9.2% | 6.6 |
| Z. Random entries, quick exits (control) | 1130 | +1.48% | -0.17% | -4.0% | 0.8% | 0.1% | 0.7% | 1.7 |
| A. Current bot | 203 | +4.04% | -0.35% | -1.2% | 15.8% | 4.9% | 13.8% | 4.0 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (34); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N120905. Contest rules, up market only · sweep: stop x0.75 | 3.04 | 7.65 | 1.35 | 0.297 | 0.09 | 10.2% | 16.5% | 23.1% | -3.37% | -5.84% | 72.0 days |
| R120903. Momentum +2.7% in 2 candles · 5m · up/chop market only | 2.78 | 5.77 | 1.17 | 0.263 | 0.06 | 5.14% | 25.3% | 38.5% | -2.57% | -2.95% | 54.9 days |
| N120906. Contest rules, up market only · sweep: stop x1.5 | 2.74 | 6.56 | 1.29 | 0.242 | 0.07 | 8.88% | 17.6% | 23.1% | -3.37% | -4.23% | 72.0 days |
| H120904. Momentum +2.7% in 2 candles · 5m · London, US morning,  | 2.62 | 5.29 | 1.14 | 0.239 | 0.1 | 6.53% | 37.4% | 46.2% | -3.22% | -3.13% | 41.0 days |
| N120901. Contest rules, up market only · sweep: breakout_lookbac | 2.58 | 5.19 | 1.03 | 0.233 | 0.14 | 8.27% | 17.6% | 23.1% | -3.11% | -5.24% | 70.2 days |
| H120903. Short: early signs of a drop: S&P 500 over the last hou | 2.56 | 4.81 | 1.48 | 0.232 | -0.22 | 2.75% | 38.5% | 53.8% | -3.13% | -4.82% | 26.0 days |
| R120902. Short: early signs of a drop: S&P 500 over the last hou | 2.46 | 5.39 | 0.99 | 0.201 | -0.03 | 2.55% | 14.3% | 15.4% | -1.72% | -1.43% | 36.9 days |
| N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1. | 2.42 | 5.07 | 1.22 | 0.2 | 0.16 | 8.57% | 18.7% | 23.1% | -4.4% | -4.49% | 70.2 days |
| N120908. Contest rules, up market only · sweep: time limit x2 | 2.26 | 5.22 | 1.04 | 0.17 | 0.12 | 8.66% | 15.4% | 23.1% | -4.5% | -7.22% | 72.0 days |
| N120913. Short: early signs of a drop: S&P 500 over the last hou | 2.08 | 3.85 | 1.48 | 0.163 | -0.36 | 1.2% | 44.0% | 61.5% | -3.34% | -8.73% | 59.7 days |
| H120901. Contest rules, up market only · Asia, London, US evenin | 2.13 | 4.26 | 0.95 | 0.16 | 0.08 | 6.4% | 17.6% | 23.1% | -3.96% | -3.53% | 70.2 days |
| N120909. Short: early signs of a drop: S&P 500 over the last hou | 1.98 | 3.52 | 1.65 | 0.155 | -0.29 | 1.82% | 41.8% | 53.8% | -4.12% | -9.15% | 45.2 days |
| N120911. Short: early signs of a drop: S&P 500 over the last hou | 1.98 | 3.48 | 1.52 | 0.155 | -0.31 | 1.64% | 41.8% | 69.2% | -4.18% | -7.26% | 31.8 days |
| N120914. Short: early signs of a drop: S&P 500 over the last hou | 1.96 | 3.71 | 1.36 | 0.148 | -0.37 | 0.87% | 41.8% | 61.5% | -3.33% | -10.06% | 61.5 days |
| N120907. Contest rules, up market only · sweep: time limit x0.5 | 1.82 | 3.86 | 0.76 | 0.119 | 0.06 | 5.64% | 15.4% | 15.4% | -3.85% | -7.73% | 70.2 days |
| N120916. Short: early signs of a drop: S&P 500 over the last hou | 1.64 | 2.95 | 1.28 | 0.117 | -0.38 | -0.13% | 41.8% | 61.5% | -3.34% | -8.73% | 63.3 days |
| R120901. Short: early signs of a drop: S&P 500 over the last hou | 1.39 | 2.95 | 0.79 | 0.078 | -0.04 | 1.18% | 9.9% | 15.4% | -2.15% | -2.89% | 40.7 days |
| N120904. Contest rules, up market only · sweep: vol_mult 2 -> 2. | 1.09 | 1.74 | 0.32 | 0.076 | 0.08 | 3.46% | 17.6% | 15.4% | -3.98% | -4.12% | 72.0 days |
| N120910. Short: early signs of a drop: S&P 500 over the last hou | 0.96 | 1.64 | 0.71 | 0.065 | -0.34 | -1.15% | 41.8% | 61.5% | -4.11% | -13.46% | 71.4 days |
| H120902. Short: early signs of a drop: S&P 500 over the last hou | -0.05 | -0.08 | 0.33 | 0.024 | -0.27 | -3.43% | 30.8% | 46.2% | -3.05% | -9.3% | 89.0 days |
| Y. Random entries (control) | -4.39 | -5.11 | -3.55 | 0.0 | 0.49 | -9.05% | 40.7% | 23.1% | -6.43% | -12.11% | 77.5 days |
| Z. Random entries, quick exits (control) | -11.07 | -10.5 | -11.3 | 0.0 | 0.23 | -28.71% | 11.0% | 7.7% | -8.76% | -19.37% | 89.9 days |
| A. Current bot | -2.28 | -3.55 | -2.38 | 0.0 | 0.29 | -5.57% | 34.1% | 15.4% | -6.67% | -12.34% | 72.0 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| MD1 | +29.4% | 100% of 8 | yes | breakout_lookback 20 -> 27: +34.2% |
| X120901 | +20.6% | 100% of 4 | yes | time limit x2: +28.9% |
| N120816 | +17.0% | 100% of 3 | yes | stop x0.75: +17.0% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120901 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H120902 | X120901 | US afternoon (12-4 PM ET) | $+1018.17 / $+1589.45 | no |
| H120903 | N120816 | US morning (8 AM-12 PM ET) | $+1074.52 / $+1679.70 | no |
| H120904 | S120734 | London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $+27.38 / $+425.78 | no |
| R120901 | X120901 | market: chop | $+0.00 / $+1589.45 | no |
| R120902 | N120816 | market: chop | $+0.00 / $+1679.70 | no |
| R120903 | S120734 | market: up or chop | $+0.00 / $+425.78 | no |
| R120904 | M | market: up | $+0.00 / $-901.46 | yes |
