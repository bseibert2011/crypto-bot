# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-10 to 2026-12-09) on 40 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 68 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120905. Contest rules, up market only · sweep: stop x0.75 | 15 min | $12947.93 | +29.5% | 68 | 0.76 | 42.6% | 1.66 | -11.8% | 29.48% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 90.1% (-6%) | retired |
| 2 | MD1. Contest rules, up market only | 15 min | $12937.75 | +29.4% | 68 | 0.76 | 42.6% | 1.65 | -11.8% | 29.38% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 89.8% (-6%) | active |
| 3 | N120906. Contest rules, up market only · sweep: stop x1.5 | 15 min | $12575.78 | +25.8% | 64 | 0.71 | 46.9% | 1.64 | -9.8% | 25.76% | 0.0% | 39.1% | 31.2% | 29.7% / 4.7% / 21.9% | 89.7% (-8%) | retired |
| 4 | U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs last 30 under 0.49x and S&P 500 today +0.6% or more · 15m | 15 min | $12554.11 | +25.5% | 20 | 0.22 | 75.0% | 2.87 | -9.1% | 5.59% | 18.9% | — | — | — / — / — | 99.0% (+9%) | new idea (not added) |
| 5 | N120901. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $12249.22 | +22.5% | 68 | 0.76 | 41.2% | 1.51 | -10.8% | 22.49% | 0.0% | 35.3% | 39.7% | 26.5% / 8.8% / 29.4% | 85.1% (-10%) | retired |
| 6 | N120908. Contest rules, up market only · sweep: time limit x2 | 15 min | $12195.47 | +21.9% | 56 | 0.62 | 42.9% | 1.51 | -12.6% | 21.95% | 0.0% | 39.3% | 37.5% | 37.5% / 8.9% / 25.0% | 82.9% (-14%) | retired |
| 7 | N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $11881.65 | +18.8% | 74 | 0.82 | 45.9% | 1.41 | -7.8% | 18.82% | 0.0% | 41.9% | 36.5% | 31.1% / 14.9% / 18.9% | 87.1% (-6%) | retired |
| 8 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $11864.17 | +18.6% | 85 | 0.94 | 60.0% | 1.39 | -17.6% | -0.8% | 19.6% | — | — | — / — / — | 95.1% (+0%) | active |
| 9 | H120904. Momentum +2.7% in 2 candles · 5m · London, US morning, US afternoon only | 5 min | $11750.81 | +17.5% | 43 | 0.48 | 44.2% | 1.64 | -10.3% | 19.96% | -2.05% | 42.9% | 40.5% | 52.3% / 22.7% / 13.6% | 89.4% (-6%) | retired |
| 10 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $11677.51 | +16.8% | 66 | 0.73 | 50.0% | 1.36 | -20.1% | -9.43% | 28.93% | — | — | — / — / — | 90.8% (-6%) | active |
| 11 | N120913. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x0.75 | 5 min | $11677.51 | +16.8% | 66 | 0.73 | 50.0% | 1.36 | -20.1% | -9.43% | 28.93% | — | — | — / — / — | 90.8% (-6%) | retired |
| 12 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11660.96 | +16.6% | 54 | 0.6 | 40.7% | 1.49 | -7.1% | 14.53% | 1.81% | 45.3% | 34.0% | 50.9% / 25.5% / 14.5% | 81.3% (-10%) | active |
| 13 | N120914. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x1.5 | 5 min | $11606.33 | +16.1% | 65 | 0.72 | 49.2% | 1.35 | -21.0% | -10.52% | 29.71% | — | — | — / — / — | 89.9% (-6%) | retired |
| 14 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11511.36 | +15.1% | 29 | 0.32 | 48.3% | 1.77 | -5.2% | 15.03% | 0.08% | 44.8% | 44.8% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 15 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 2.3% | 12.46% | — | — | — / — / — | 90.3% (-5%) | active |
| 16 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 2.3% | 12.46% | — | — | — / — / — | 90.3% (-5%) | active |
| 17 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11460.02 | +14.6% | 58 | 0.64 | 44.8% | 1.33 | -23.1% | -16.76% | 37.68% | — | — | — / — / — | 85.1% (-10%) | active |
| 18 | N120909. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $11448.20 | +14.5% | 86 | 0.96 | 59.3% | 1.31 | -17.8% | -1.26% | 15.94% | — | — | — / — / — | 92.5% (-3%) | retired |
| 19 | N120911. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $11447.31 | +14.5% | 104 | 1.16 | 58.7% | 1.3 | -15.5% | -1.86% | 16.64% | — | — | — / — / — | 93.3% (-2%) | retired |
| 20 | H120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $11420.29 | +14.2% | 44 | 0.49 | 52.3% | 1.47 | -11.3% | 2.64% | 11.27% | — | — | — / — / — | 89.2% (-6%) | retired |
| 21 | M. Big breakouts | 5 min | $11407.14 | +14.1% | 47 | 0.52 | 38.3% | 1.35 | -18.0% | 31.45% | -13.22% | 25.5% | 36.2% | 29.8% / 10.6% / 8.5% | 70.2% (-20%) | active |
| 22 | R120903. Momentum +2.7% in 2 candles · 5m · up/chop market only | 5 min | $11371.10 | +13.7% | 32 | 0.36 | 46.9% | 1.75 | -4.9% | 14.53% | -0.72% | 43.8% | 34.4% | 56.2% / 18.8% / 15.6% | 86.7% (-5%) | retired |
| 23 | N120916. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $11354.11 | +13.5% | 61 | 0.68 | 49.2% | 1.3 | -20.1% | -12.87% | 30.31% | — | — | — / — / — | 88.6% (-7%) | retired |
| 24 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11336.22 | +13.4% | 35 | 0.39 | 54.3% | 1.74 | -7.2% | 16.39% | -2.6% | 42.9% | 45.7% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 25 | H120901. Contest rules, up market only · Asia, London, US evening only | 15 min | $11295.46 | +12.9% | 60 | 0.67 | 45.0% | 1.36 | -7.6% | 12.95% | 0.0% | 30.0% | 40.0% | 30.0% / 5.0% / 25.0% | 75.1% (-15%) | retired |
| 26 | N120907. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $11294.77 | +12.9% | 96 | 1.07 | 40.6% | 1.29 | -12.3% | 12.95% | 0.0% | 36.5% | 31.2% | 28.1% / 6.2% / 24.0% | 69.0% (-19%) | retired |
| 27 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11269.68 | +12.7% | 58 | 0.64 | 44.8% | 1.42 | -7.9% | 16.39% | -3.17% | 38.6% | 45.6% | 49.2% / 20.3% / 15.3% | 80.7% (-10%) | active |
| 28 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11226.45 | +12.3% | 89 | 0.99 | 38.2% | 1.15 | -21.9% | 34.0% | -16.22% | 35.2% | 44.3% | 43.3% / 32.2% / 15.6% | 53.6% (-37%) | active |
| 29 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11225.22 | +12.2% | 58 | 0.64 | 44.8% | 1.38 | -9.1% | 15.22% | -2.57% | 42.9% | 44.6% | 49.2% / 22.0% / 15.3% | 79.2% (-10%) | active |
| 30 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11148.04 | +11.5% | 49 | 0.54 | 38.8% | 1.3 | -8.0% | 15.03% | -3.08% | 36.2% | 46.8% | 60.0% / 22.0% / 8.0% | 72.3% (-14%) | active |
| 31 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11116.51 | +11.2% | 37 | 0.41 | 45.9% | 1.33 | -12.5% | -1.07% | 12.36% | — | — | — / — / — | 82.8% (-11%) | active |
| 32 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11065.24 | +10.7% | 30 | 0.33 | 50.0% | 1.6 | -6.0% | 11.82% | -1.04% | 40.0% | 33.3% | 56.7% / 23.3% / 10.0% | 85.5% (-6%) | active |
| 33 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11039.45 | +10.4% | 43 | 0.48 | 44.2% | 1.26 | -12.2% | 0.0% | 10.39% | — | — | — / — / — | 77.5% (-13%) | active |
| 34 | S120928. Short: Follow stocks: Nasdaq +0.6% today, Bitcoin-up only · 15m | 15 min | $10987.92 | +9.9% | 23 | 0.26 | 56.5% | 1.65 | -11.9% | -2.96% | 13.23% | — | — | — / — / — | 84.9% (-8%) | new idea (not added) |
| 35 | R120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $10914.93 | +9.2% | 18 | 0.2 | 55.6% | 1.75 | -7.1% | 1.31% | 7.74% | — | — | — / — / — | — | retired |
| 36 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $10861.81 | +8.6% | 80 | 0.89 | 46.2% | 1.17 | -21.7% | -8.56% | 18.79% | — | — | — / — / — | 83.8% (-12%) | active |
| 37 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10861.43 | +8.6% | 52 | 0.58 | 42.3% | 1.26 | -9.1% | 12.44% | -3.4% | 42.0% | 36.0% | 50.9% / 18.9% / 15.1% | 67.6% (-15%) | active |
| 38 | S120823. Bounce after a 7% drop · 5m | 5 min | $10803.52 | +8.0% | 25 | 0.28 | 48.0% | 1.35 | -12.6% | 18.57% | -8.88% | 36.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.3% (-17%) | active |
| 39 | Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10769.62 | +7.7% | 21 | 0.23 | 57.1% | 1.79 | -5.0% | 1.39% | 6.22% | — | — | — / — / — | 88.5% (-3%) | new idea (not added) |
| 40 | SK3. Short: stocks falling, coin turning down | 5 min | $10681.20 | +6.8% | 37 | 0.41 | 43.2% | 1.34 | -12.2% | -5.24% | 12.72% | — | — | — / — / — | 79.1% (-8%) | active |
| 41 | N120904. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $10664.15 | +6.6% | 71 | 0.79 | 43.7% | 1.14 | -8.6% | 6.64% | 0.0% | 42.3% | 33.8% | 25.4% / 14.1% / 31.0% | 56.7% (-22%) | retired |
| 42 | D120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and yesterday's close vs  · 15m | 15 min | $10642.27 | +6.4% | 49 | 0.54 | 55.1% | 1.38 | -9.3% | 3.21% | 3.11% | — | — | — / — / — | 82.0% (-6%) | new idea (not added) |
| 43 | S120903. Short: Momentum +2.4% in 6 candles · 5m · down market | 5 min | $10609.01 | +6.1% | 57 | 0.63 | 43.9% | 1.16 | -10.2% | 0.0% | 6.09% | — | — | — / — / — | 68.5% (-16%) | new idea (not added) |
| 44 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10592.90 | +5.9% | 49 | 0.54 | 40.8% | 1.18 | -14.2% | 16.11% | -8.77% | 48.9% | 40.4% | 40.0% / 14.0% / 26.0% | 61.4% (-16%) | active |
| 45 | N120910. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $10561.84 | +5.6% | 80 | 0.89 | 55.0% | 1.1 | -23.7% | -7.22% | 13.84% | — | — | — / — / — | 71.3% (-20%) | retired |
| 46 | K120902. Short: big-swing signs: day of the week (0 = Monday, UTC) 3 to 4 and distance above the 5-hour low +2.3% · 5m | 5 min | $10510.41 | +5.1% | 45 | 0.5 | 40.0% | 1.12 | -13.1% | -8.23% | 14.52% | — | — | — / — / — | 68.9% (-18%) | new idea (not added) |
| 47 | R120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · chop market only | 5 min | $10503.98 | +5.0% | 20 | 0.22 | 65.0% | 1.54 | -6.2% | -0.13% | 5.17% | — | — | — / — / — | 75.8% (-7%) | retired |
| 48 | Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10502.78 | +5.0% | 44 | 0.49 | 59.1% | 1.23 | -6.0% | 3.29% | 1.68% | — | — | — / — / — | 74.3% (-9%) | new idea (not added) |
| 49 | S120916. Short: Strongest coins (top 26% by 7 days) · 5m | 5 min | $10372.13 | +3.7% | 159 | 1.77 | 53.5% | 1.05 | -15.9% | -2.94% | 6.86% | — | — | — / — / — | 65.6% (-24%) | new idea (not added) |
| 50 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $10330.49 | +3.3% | 71 | 0.79 | 39.4% | 1.07 | -22.4% | -10.14% | 14.96% | — | — | — / — / — | 66.9% (-19%) | active |
| 51 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10299.05 | +3.0% | 35 | 0.39 | 62.9% | 2.14 | -2.3% | -1.28% | 4.33% | — | — | — / — / — | 96.0% (+0%) | active |
| 52 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $10275.35 | +2.8% | 71 | 0.79 | 39.4% | 1.06 | -23.0% | -10.53% | 14.85% | — | — | — / — / — | 64.1% (-20%) | active |
| 53 | L. Current bot, only when Bitcoin is trending up | 15 min | $10245.42 | +2.5% | 73 | 0.81 | 37.0% | 1.05 | -25.3% | 15.18% | -11.05% | 26.0% | 46.6% | 27.4% / 11.0% / 20.5% | 40.4% (-29%) | active |
| 54 | S120939. Momentum +4.1% in 2 candles, Bitcoin-up only, limit buys · 15m | 15 min | $10119.29 | +1.2% | 32 | 0.36 | 53.1% | 1.07 | -4.6% | 0.43% | 0.76% | 40.6% | 46.9% | 50.0% / 46.9% / 0.0% | 61.6% (-10%) | new idea (not added) |
| 55 | Q. Momentum burst | 5 min | $10084.63 | +0.8% | 298 | 3.31 | 43.3% | 1.0 | -27.4% | 17.51% | -14.18% | 36.9% | 41.7% | 34.0% / 7.3% / 38.0% | 29.9% (-48%) | active |
| 56 | H120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · US afternoon only | 5 min | $10068.31 | +0.7% | 66 | 0.73 | 51.5% | 1.04 | -17.3% | -12.86% | 15.54% | — | — | — / — / — | 67.8% (-16%) | retired |
| 57 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10063.71 | +0.6% | 6 | 0.07 | 66.7% | 2.86 | -0.7% | 0.64% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 58 | TD1. Daily trend: new 20-day high | 15 min | $10033.40 | +0.3% | 18 | 0.2 | 33.3% | 1.01 | -18.8% | 0.33% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 59 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10031.20 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.31% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 60 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10016.88 | +0.2% | 149 | 1.66 | 40.3% | 0.99 | -33.0% | 29.35% | -22.56% | 39.5% | 37.4% | 33.8% / 3.3% / 26.5% | 18.3% (-50%) | active |
| 61 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10013.70 | +0.1% | 35 | 0.39 | 28.6% | 1.01 | -14.7% | 7.94% | -7.23% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 62 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 63 | S120921. Short: US-close fade: coin -1.3% in the last hour · 15m · down market | 15 min | $9997.15 | -0.0% | 1 | 0.01 | 0.0% | 0.0 | -0.4% | 0.0% | -0.03% | — | — | — / — / — | — | new idea (not added) |
| 64 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $9997.12 | -0.0% | 44 | 0.49 | 38.6% | 1.0 | -12.6% | 2.45% | -2.42% | — | — | — / — / — | 48.8% (-23%) | active |
| 65 | D. Looser breakout | 15 min | $9977.54 | -0.2% | 177 | 1.97 | 39.0% | 0.98 | -33.6% | 22.82% | -18.76% | 32.8% | 39.7% | 31.3% / 3.9% / 17.9% | 24.8% (-45%) | active |
| 66 | MD2. Short: contest rules upside down, down market only | 15 min | $9949.90 | -0.5% | 79 | 0.88 | 46.8% | 0.99 | -14.1% | 0.0% | -0.5% | — | — | — / — / — | 53.0% (-19%) | active |
| 67 | E. Looser breakout, every 5 min | 5 min | $9900.01 | -1.0% | 188 | 2.09 | 38.3% | 0.98 | -35.2% | 26.76% | -21.9% | 34.6% | 34.1% | 29.5% / 5.3% / 19.5% | 17.9% (-48%) | active |
| 68 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9899.34 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.01% | — | — | — / — / — | — | active |
| 69 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9830.21 | -1.7% | 5 | 0.06 | 0.0% | 0.0 | -2.4% | -0.02% | -1.67% | — | — | — / — / — | — | active |
| 70 | S120731. Bounce after a 8% drop · 5m | 5 min | $9801.71 | -2.0% | 35 | 0.39 | 42.9% | 0.93 | -12.8% | 1.4% | -3.34% | 44.1% | 41.2% | 37.1% / 31.4% / 25.7% | 41.0% (-22%) | active |
| 71 | LA. Contest bot rules, limit buys | 15 min | $9797.44 | -2.0% | 160 | 1.78 | 34.4% | 0.97 | -37.1% | 34.43% | -27.12% | 32.3% | 40.5% | 26.5% / 3.7% / 22.8% | 11.6% (-52%) | active |
| 72 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $9756.05 | -2.4% | 35 | 0.39 | 40.0% | 0.92 | -12.5% | 0.91% | -3.32% | 41.2% | 47.1% | 37.1% / 34.3% / 22.9% | 39.0% (-23%) | active |
| 73 | K. Current entries, wide exits | 15 min | $9641.33 | -3.6% | 124 | 1.38 | 35.5% | 0.95 | -37.2% | 29.21% | -25.38% | 24.4% | 41.5% | 25.4% / 1.6% / 26.2% | 19.8% (-51%) | active |
| 74 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9494.97 | -5.0% | 107 | 1.19 | 47.7% | 0.86 | -11.4% | -6.46% | 1.51% | — | — | — / — / — | 33.6% (-20%) | active |
| 75 | I. Volume spike | 5 min | $9456.06 | -5.4% | 61 | 0.68 | 37.7% | 0.89 | -14.7% | 4.68% | -9.66% | 40.0% | 45.0% | 43.5% / 41.9% / 4.8% | 23.4% (-34%) | active |
| 76 | SC. Short: volume dump | 5 min | $9321.57 | -6.8% | 122 | 1.36 | 45.1% | 0.89 | -15.5% | -8.32% | 1.68% | — | — | — / — / — | 35.7% (-30%) | active |
| 77 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $9315.70 | -6.8% | 49 | 0.54 | 28.6% | 0.24 | -6.8% | -5.21% | -1.73% | 12.2% | 30.6% | 18.4% / 0.0% / 28.6% | 0.1% (-11%) | active |
| 78 | U. Bounce after a drop | 5 min | $9313.96 | -6.9% | 163 | 1.81 | 41.1% | 0.92 | -27.0% | -2.54% | -4.43% | 46.0% | 38.5% | 35.6% / 26.4% / 24.5% | 39.9% (-42%) | active |
| 79 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $9277.56 | -7.2% | 25 | 0.28 | 32.0% | 0.67 | -18.9% | 4.36% | -11.1% | 54.2% | 37.5% | 32.0% / 24.0% / 32.0% | 19.8% (-23%) | active |
| 80 | B. Current bot, looks every 5 min | 5 min | $9184.73 | -8.2% | 182 | 2.02 | 33.5% | 0.92 | -39.6% | 19.04% | -22.84% | 37.2% | 37.2% | 29.3% / 6.5% / 22.3% | 9.5% (-56%) | active |
| 81 | PF3. Contest rules, futures fees | 15 min | $9126.05 | -8.7% | 169 | 1.88 | 34.9% | 0.9 | -39.1% | 26.31% | -27.75% | 32.3% | 40.1% | 26.9% / 5.3% / 23.4% | 6.8% (-56%) | active |
| 82 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9106.92 | -8.9% | 34 | 0.38 | 29.4% | 0.77 | -16.8% | -1.0% | -8.01% | 40.6% | 40.6% | 38.2% / 32.4% / 23.5% | 29.1% (-31%) | active |
| 83 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $9104.98 | -8.9% | 88 | 0.98 | 30.7% | 0.86 | -24.7% | 2.74% | -11.38% | 49.4% | 42.5% | 40.9% / 28.4% / 15.9% | 19.7% (-38%) | active |
| 84 | CF2. Short: crowded longs | 15 min | $8970.04 | -10.3% | 119 | 1.32 | 47.1% | 0.81 | -24.1% | -11.98% | 1.91% | — | — | — / — / — | 23.0% (-32%) | active |
| 85 | SA. Short: contest rules upside down | 15 min | $8862.03 | -11.4% | 163 | 1.81 | 46.0% | 0.84 | -20.2% | -15.34% | 4.68% | — | — | — / — / — | 30.3% (-34%) | active |
| 86 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $8813.76 | -11.9% | 117 | 1.3 | 41.9% | 0.72 | -20.0% | -10.86% | -1.12% | — | — | — / — / — | 20.2% (-25%) | active |
| 87 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $8761.43 | -12.4% | 95 | 1.06 | 29.5% | 0.82 | -28.5% | -3.01% | -9.66% | 49.5% | 40.9% | 42.1% / 41.1% / 9.5% | 15.1% (-42%) | active |
| 88 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $8683.19 | -13.2% | 48 | 0.53 | 33.3% | 0.74 | -33.5% | 1.43% | -14.39% | 25.5% | 36.2% | 18.4% / 2.0% / 26.5% | 13.7% (-45%) | active |
| 89 | F. Breakout, no filters | 15 min | $8585.45 | -14.2% | 186 | 2.07 | 39.2% | 0.84 | -34.1% | 10.74% | -22.47% | 29.2% | 38.4% | 22.9% / 4.3% / 21.8% | 7.7% (-54%) | active |
| 90 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $8296.21 | -17.0% | 189 | 2.1 | 46.6% | 0.82 | -32.5% | -21.44% | 5.6% | — | — | — / — / — | 35.2% (-39%) | active |
| 91 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $8294.27 | -17.1% | 98 | 1.09 | 27.6% | 0.76 | -32.0% | -7.71% | -10.13% | 49.0% | 39.6% | 41.8% / 41.8% / 8.2% | 7.1% (-46%) | active |
| 92 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $8293.18 | -17.1% | 89 | 0.99 | 29.2% | 0.75 | -30.9% | -8.69% | -9.18% | 49.4% | 39.1% | 40.4% / 36.0% / 13.5% | 9.1% (-45%) | active |
| 93 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $8241.88 | -17.6% | 34 | 0.38 | 20.6% | 0.3 | -17.7% | -11.12% | -7.27% | 35.3% | 44.1% | 35.3% / 29.4% / 17.6% | 0.2% (-29%) | active |
| 94 | SR. Short: random entries (control) | 5 min | $8149.72 | -18.5% | 322 | 3.58 | 48.4% | 0.81 | -34.5% | -28.23% | 13.56% | — | — | — / — / — | 29.5% (-39%) | active |
| 95 | N. Volume spike, tight exits | 5 min | $7919.16 | -20.8% | 72 | 0.8 | 40.3% | 0.55 | -23.7% | -3.47% | -17.96% | 57.7% | 33.8% | 42.5% / 45.2% / 4.1% | 0.8% (-40%) | active |
| 96 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $7420.71 | -25.8% | 30 | 0.33 | 6.7% | 0.12 | -26.6% | -5.37% | -21.58% | 26.7% | 23.3% | 3.3% / 0.0% / 33.3% | 0.0% (-34%) | active |
| 97 | H. Moving-average cross | 15 min | $7302.81 | -27.0% | 161 | 1.79 | 35.4% | 0.71 | -43.3% | -1.58% | -25.8% | 30.6% | 29.4% | 20.2% / 3.1% / 24.5% | 1.3% (-62%) | active |
| 98 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $7221.20 | -27.8% | 84 | 0.93 | 29.8% | 0.5 | -33.5% | 0.0% | -27.79% | 41.7% | 40.5% | 35.6% / 2.3% / 37.9% | 0.5% (-48%) | active |
| 99 | SD. Short: falling momentum | 5 min | $7017.49 | -29.8% | 251 | 2.79 | 42.2% | 0.69 | -35.3% | -21.13% | -11.03% | — | — | — / — / — | 3.1% (-57%) | active |
| 100 | X. Moving-average cross, any trend | 5 min | $6934.66 | -30.6% | 312 | 3.47 | 34.3% | 0.73 | -45.9% | -6.89% | -25.52% | 28.5% | 35.0% | 15.9% / 2.2% / 23.2% | 0.6% (-68%) | active |
| 101 | CF1. Short squeeze: crowded shorts | 15 min | $6891.47 | -31.1% | 241 | 2.68 | 39.4% | 0.67 | -46.0% | 1.16% | -31.88% | 33.3% | 33.3% | 18.4% / 0.4% / 25.0% | 0.5% (-61%) | active |
| 102 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $6731.38 | -32.7% | 176 | 1.96 | 30.1% | 0.68 | -44.1% | -9.55% | -25.58% | 41.0% | 39.3% | 34.3% / 1.7% / 38.8% | 0.4% (-71%) | active |
| 103 | L7. Random entries, limit buys (control) | 5 min | $6718.01 | -32.8% | 346 | 3.84 | 40.5% | 0.7 | -46.6% | -7.84% | -27.1% | 29.3% | 34.2% | 23.5% / 0.6% / 27.8% | 0.0% (-71%) | active |
| 104 | SE. Short: fade a spike | 5 min | $6652.89 | -33.5% | 133 | 1.48 | 39.1% | 0.47 | -35.0% | -26.06% | -10.02% | — | — | — / — / — | 0.0% (-53%) | active |
| 105 | W. Buy the dip, any trend | 5 min | $6591.18 | -34.1% | 301 | 3.34 | 36.2% | 0.67 | -46.6% | -8.16% | -28.23% | 28.1% | 32.4% | 20.1% / 0.7% / 19.7% | 0.0% (-70%) | active |
| 106 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $6496.92 | -35.0% | 301 | 3.34 | 42.2% | 0.63 | -42.7% | -36.76% | 2.73% | — | — | — / — / — | 3.9% (-55%) | active |
| 107 | Y. Random entries (control) | 5 min | $6239.11 | -37.6% | 337 | 3.74 | 39.5% | 0.65 | -48.6% | -8.65% | -31.7% | 31.2% | 30.4% | 22.4% / 0.9% / 25.6% | 0.0% (-72%) | active |
| 108 | G. Buy the dip | 15 min | $5957.03 | -40.4% | 146 | 1.62 | 32.9% | 0.45 | -46.0% | -26.66% | -18.78% | 27.8% | 34.0% | 18.2% / 0.0% / 23.6% | 0.0% (-62%) | active |
| 109 | Z. Random entries, quick exits (control) | 5 min | $5081.65 | -49.2% | 742 | 8.25 | 26.0% | 0.56 | -49.3% | -42.76% | -11.22% | 29.6% | 24.7% | 18.3% / 0.3% / 17.1% | 0.0% (-77%) | active |
| 110 | A. Current bot | 15 min | $469.04 | -6.2% | 132 | 1.47 | 36.4% | 0.93 | -26.6% | -3.34% | -2.95% | 37.1% | 37.1% | 28.0% / 10.6% / 23.5% | 27.2% (-44%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 47.1%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 20 | 100.0% | -0.22% / +0.95% | +2.91% / +5.14% | hold 4h | +0.60% / -0.62% | -0.62% | -0.62% / -0.62% / -0.62% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.03% / +3.98% | +0.04% / +0.91% | target 2R, stop x2 | +2.38% / +4.09% | +1.34% | +2.15% / +4.41% / +4.09% |
| Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 21 | 76.5% | +1.49% / +6.53% | +0.37% / +3.55% | target 1R, stop x2 | +1.33% / +6.06% | +0.34% | +6.06% / +5.03% / +6.06% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.09% / +3.05% | -0.46% / +3.23% | target 1.5R, stop x2 | +0.10% / +2.83% | +0.09% | +0.67% / +3.11% / +2.83% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.62% / — | +1.62% / — | hold 12h | +2.91% / — | — | — / — / — |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.21% / +3.05% | +0.53% / +3.23% | target 2R, 12h, stop x1.5 | +0.25% / +0.56% | +0.09% | +0.67% / +0.56% / +2.83% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.21% / +3.05% | +0.53% / +3.23% | target 2R, 12h, stop x1.5 | +0.25% / +0.56% | +0.09% | +0.67% / +0.56% / +2.83% |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 105 | 66.7% | +0.55% / +2.89% | +0.14% / +1.36% | target 1R, stop x1.5 | +0.82% / +2.47% | -0.15% | +2.32% / +2.47% / +3.56% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 50 | 65.9% | +2.05% / +0.37% | +0.90% / +0.09% | hold 12h | +2.58% / -0.31% | -0.64% | -0.31% / -0.34% / -0.46% |
| K120902. Short: big-swing signs: day of the week (0 = Monday, UTC) 3  | 45 | 65.8% | +1.04% / +0.05% | -0.49% / +2.67% | target 2R, 12h, stop x1.5 | +1.04% / -0.70% | -1.02% | +0.04% / -0.70% / -1.14% |
| SK3. Short: stocks falling, coin turning down | 37 | 65.2% | -0.33% / +4.14% | -0.95% / +2.84% | target 2R, 12h | +0.69% / +1.22% | -0.12% | +1.22% / -0.12% / +1.66% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | 64.5% | +0.33% / +3.23% | +0.36% / +1.83% | target 1R, stop x1.5 | +0.81% / +1.93% | +0.17% | +2.04% / +1.93% / +2.91% |
| R120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 20 | 64.3% | -0.25% / — | +0.71% / — | target 1R, stop x2 | +1.75% / — | — | — / — / — |
| Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 44 | 64.3% | +1.24% / +2.77% | +0.51% / -0.07% | target 1R, stop x1.5 | +1.76% / +1.45% | -0.72% | +1.89% / +1.45% / +2.23% |
| H120904. Momentum +2.7% in 2 candles · 5m · London, US morning, US af | 44 | 64.1% | +3.26% / -0.16% | +2.38% / +0.16% | target 2R, stop x2 | +4.33% / +0.69% | -0.23% | +0.15% / -0.15% / +0.69% |
| S120823. Bounce after a 7% drop · 5m | 25 | 63.2% | +4.36% / -2.34% | +1.59% / -2.65% | hold 24h, stop x2 | +3.79% / -0.49% | -1.84% | +1.76% / +0.15% / -0.49% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 63.0% | +2.29% / — | +1.40% / — | hold 12h | +2.28% / — | — | — / — / — |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | 62.9% | +0.33% / +3.45% | +0.31% / +1.42% | target 1.5R, stop x1.5 | +0.96% / +2.87% | +0.19% | +2.34% / +2.87% / +2.65% |
| T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser | 53 | 62.2% | +1.96% / +0.50% | +1.04% / -0.52% | hold 12h | +2.12% / -0.17% | -0.49% | -0.17% / -0.54% / -0.04% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 117 | 62.2% | +0.18% / +3.11% | -0.25% / -0.09% | target 1.5R, stop x1.5 | +0.59% / +3.05% | +0.10% | +2.22% / +3.05% / +3.15% |
| Z. Random entries, quick exits (control) | 742 | 50.0% | +0.30% / — | -0.48% / — | hold 24h, stop x2 | -0.23% / — | — | — / — / — |
| A. Current bot | 132 | 47.9% | +0.42% / — | -0.26% / — | target 3R, stop x2 | -0.14% / — | — | — / — / — |
| Y. Random entries (control) | 340 | 44.3% | +0.63% / -0.90% | -0.40% / -1.41% | hold 24h, stop x2 | +0.07% / -1.29% | -0.53% | -1.37% / -1.43% / -1.29% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N120905. Contest rules, up market only · sweep: stop x0.75 | 68 | +5.85% | +1.37% | 23.8% | 11.8% | 2.9% | 6.9% | 5.6 |
| MD1. Contest rules, up market only | 68 | +5.85% | +1.36% | 23.6% | 11.8% | 2.9% | 6.9% | 5.6 |
| N120906. Contest rules, up market only · sweep: stop x1.5 | 64 | +5.68% | +1.31% | 23.4% | 12.5% | 4.7% | 3.3% | 7.2 |
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 20 | +7.96% | +4.65% | 58.4% | 10.0% | 5.0% | 0.0% | 89.7 |
| N120901. Contest rules, up market only · sweep: breakout_lookback 20  | 68 | +5.47% | +1.01% | 19.6% | 11.8% | 2.9% | 3.6% | 5.1 |
| N120908. Contest rules, up market only · sweep: time limit x2 | 56 | +6.37% | +1.30% | 21.5% | 12.5% | 3.6% | 12.5% | 6.6 |
| N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 74 | +5.38% | +1.00% | 19.1% | 14.9% | 2.7% | 8.8% | 6.8 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | +4.39% | +1.52% | 37.8% | 11.8% | 3.5% | 9.8% | 16.0 |
| H120904. Momentum +2.7% in 2 candles · 5m · London, US morning, US af | 43 | +9.70% | +2.27% | 25.4% | 32.6% | 16.3% | 5.3% | 5.9 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 66 | +5.32% | +1.77% | 34.4% | 13.6% | 10.6% | 18.2% | 17.7 |
| N120913. Short: early signs of a drop: S&P 500 over the last hour (ma | 66 | +5.32% | +1.77% | 34.4% | 13.6% | 10.6% | 18.2% | 17.7 |
| S120734. Momentum +2.7% in 2 candles · 5m | 54 | +8.73% | +1.74% | 22.8% | 27.8% | 16.7% | 4.5% | 5.8 |
| N120914. Short: early signs of a drop: S&P 500 over the last hour (ma | 65 | +5.46% | +1.69% | 32.1% | 15.4% | 12.3% | 18.8% | 17.8 |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | +6.86% | +2.17% | 33.7% | 27.6% | 20.7% | 7.1% | 2.5 |
| TD2. Short: daily downtrend, new 20-day low | 37 | +11.12% | +2.92% | 27.4% | 21.6% | 8.1% | 0.0% | 27.0 |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | +11.12% | +2.92% | 27.4% | 21.6% | 8.1% | 0.0% | 27.0 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 58 | +6.86% | +1.96% | 29.6% | 24.1% | 19.0% | 26.9% | 19.7 |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | +4.27% | +1.35% | 34.7% | 11.6% | 3.5% | 15.7% | 15.0 |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 104 | +3.91% | +1.13% | 32.6% | 8.7% | 1.9% | 1.6% | 9.2 |
| H120903. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +4.99% | +1.68% | 35.4% | 9.1% | 6.8% | 13.0% | 10.7 |
| Y. Random entries (control) | 337 | +3.14% | -0.40% | -8.8% | 13.1% | 3.3% | 8.3% | 7.2 |
| Z. Random entries, quick exits (control) | 742 | +1.51% | -0.07% | 1.8% | 0.9% | 0.0% | 0.5% | 1.8 |
| A. Current bot | 132 | +4.81% | +0.24% | 9.5% | 16.7% | 5.3% | 12.5% | 5.5 |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| MD1 | +29.4% | 100% of 8 | yes | breakout_lookback 20 -> 27: +34.2% |
| X120901 | +18.6% | 100% of 4 | yes | time limit x2: +25.4% |
| N120816 | +16.8% | 100% of 3 | yes | stop x0.75: +16.8% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120901 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H120902 | X120901 | US afternoon (12-4 PM ET) | $+1316.17 / $+1765.04 | no |
| H120903 | N120816 | US morning (8 AM-12 PM ET) | $+785.87 / $+1655.61 | no |
| H120904 | S120734 | London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $+150.79 / $+549.19 | no |
| R120901 | X120901 | market: chop | $+0.00 / $+1765.04 | no |
| R120902 | N120816 | market: chop | $+0.00 / $+1655.61 | no |
| R120903 | S120734 | market: up or chop | $+0.00 / $+549.19 | no |
| R120904 | M | market: up | $+0.00 / $-900.13 | yes |
