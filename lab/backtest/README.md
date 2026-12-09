# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-10 to 2026-12-09) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 70 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120905. Contest rules, up market only · sweep: stop x0.75 | 15 min | $12947.93 | +29.5% | 68 | 0.76 | 42.6% | 1.66 | -11.8% | 29.48% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 90.1% (-6%) | retired |
| 2 | MD1. Contest rules, up market only | 15 min | $12937.75 | +29.4% | 68 | 0.76 | 42.6% | 1.65 | -11.8% | 29.38% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 89.8% (-6%) | active |
| 3 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12626.20 | +26.3% | 84 | 0.93 | 60.7% | 1.56 | -13.8% | 3.97% | 21.45% | — | — | — / — / — | 97.5% (+6%) | active |
| 4 | N120906. Contest rules, up market only · sweep: stop x1.5 | 15 min | $12575.78 | +25.8% | 64 | 0.71 | 46.9% | 1.64 | -9.8% | 25.76% | 0.0% | 39.1% | 31.2% | 29.7% / 4.7% / 21.9% | 89.7% (-8%) | retired |
| 5 | N120909. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12214.40 | +22.1% | 85 | 0.94 | 60.0% | 1.47 | -13.9% | 3.57% | 17.94% | — | — | — / — / — | 95.9% (+2%) | retired |
| 6 | N120908. Contest rules, up market only · sweep: time limit x2 | 15 min | $12195.47 | +21.9% | 56 | 0.62 | 42.9% | 1.51 | -12.6% | 21.95% | 0.0% | 39.3% | 37.5% | 37.5% / 8.9% / 25.0% | 82.9% (-14%) | retired |
| 7 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12130.61 | +21.3% | 65 | 0.72 | 50.8% | 1.47 | -18.5% | -6.98% | 30.41% | — | — | — / — / — | 93.6% (-2%) | active |
| 8 | N120913. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x0.75 | 5 min | $12130.61 | +21.3% | 65 | 0.72 | 50.8% | 1.47 | -18.5% | -6.98% | 30.41% | — | — | — / — / — | 93.6% (-2%) | retired |
| 9 | N120901. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $12067.76 | +20.7% | 69 | 0.77 | 42.0% | 1.44 | -10.9% | 20.68% | 0.0% | 39.1% | 39.1% | 27.5% / 8.7% / 27.5% | 82.9% (-11%) | retired |
| 10 | N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $12056.69 | +20.6% | 75 | 0.83 | 46.7% | 1.45 | -8.0% | 20.57% | 0.0% | 42.7% | 36.0% | 32.0% / 14.7% / 18.7% | 88.9% (-5%) | retired |
| 11 | N120914. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x1.5 | 5 min | $11975.79 | +19.8% | 64 | 0.71 | 50.0% | 1.45 | -19.4% | -8.87% | 31.41% | — | — | — / — / — | 91.7% (-4%) | retired |
| 12 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11870.06 | +18.7% | 57 | 0.63 | 45.6% | 1.44 | -20.5% | -14.02% | 38.05% | — | — | — / — / — | 87.4% (-8%) | active |
| 13 | N120911. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $11789.37 | +17.9% | 103 | 1.14 | 58.3% | 1.37 | -12.4% | 0.35% | 17.48% | — | — | — / — / — | 95.1% (+0%) | retired |
| 14 | N120916. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $11656.07 | +16.6% | 60 | 0.67 | 50.0% | 1.37 | -18.5% | -11.22% | 31.29% | — | — | — / — / — | 89.5% (-5%) | retired |
| 15 | H120901. Contest rules, up market only · Asia, London, US evening only | 15 min | $11641.29 | +16.4% | 60 | 0.67 | 46.7% | 1.46 | -7.5% | 16.41% | 0.0% | 31.7% | 40.0% | 31.7% / 5.0% / 23.3% | 80.7% (-12%) | retired |
| 16 | H120903. Momentum +2.7% in 2 candles · 5m · London, US morning, US afternoon only | 5 min | $11621.76 | +16.2% | 44 | 0.49 | 43.2% | 1.57 | -10.3% | 20.36% | -3.44% | 44.2% | 39.5% | 52.3% / 22.7% / 13.6% | 85.1% (-8%) | retired |
| 17 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11531.90 | +15.3% | 55 | 0.61 | 40.0% | 1.44 | -7.1% | 14.93% | 0.34% | 46.3% | 33.3% | 50.9% / 25.5% / 14.5% | 78.6% (-11%) | active |
| 18 | H120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $11523.45 | +15.2% | 43 | 0.48 | 53.5% | 1.51 | -10.0% | 4.17% | 10.62% | — | — | — / — / — | 89.8% (-5%) | retired |
| 19 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11510.55 | +15.1% | 29 | 0.32 | 48.3% | 1.77 | -5.2% | 15.62% | -0.44% | 41.4% | 48.3% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 20 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 1.62% | 13.22% | — | — | — / — / — | 90.3% (-5%) | active |
| 21 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 1.62% | 13.22% | — | — | — / — / — | 90.3% (-5%) | active |
| 22 | N120907. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $11448.58 | +14.5% | 96 | 1.07 | 43.8% | 1.33 | -11.1% | 14.49% | 0.0% | 37.5% | 32.3% | 27.1% / 7.3% / 22.9% | 73.1% (-17%) | retired |
| 23 | M. Big breakouts | 5 min | $11392.39 | +13.9% | 48 | 0.53 | 37.5% | 1.31 | -18.0% | 31.68% | -13.48% | 25.5% | 36.2% | 28.6% / 10.2% / 12.2% | 65.5% (-22%) | active |
| 24 | R120903. Momentum +2.7% in 2 candles · 5m · up/chop market only | 5 min | $11371.10 | +13.7% | 32 | 0.36 | 46.9% | 1.75 | -4.9% | 14.93% | -1.06% | 43.8% | 34.4% | 56.2% / 18.8% / 15.6% | 86.7% (-5%) | retired |
| 25 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11335.40 | +13.3% | 35 | 0.39 | 54.3% | 1.74 | -7.2% | 16.98% | -3.1% | 40.0% | 48.6% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 26 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11335.12 | +13.3% | 78 | 0.87 | 47.4% | 1.28 | -19.1% | -5.43% | 19.86% | — | — | — / — / — | 87.3% (-8%) | active |
| 27 | N120910. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11241.10 | +12.4% | 78 | 0.87 | 55.1% | 1.19 | -20.8% | -2.94% | 15.81% | — | — | — / — / — | 76.7% (-15%) | retired |
| 28 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11162.80 | +11.6% | 59 | 0.66 | 44.1% | 1.37 | -7.9% | 16.98% | -4.58% | 36.8% | 47.4% | 49.2% / 20.3% / 15.3% | 78.8% (-11%) | active |
| 29 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11118.26 | +11.2% | 59 | 0.66 | 44.1% | 1.34 | -9.1% | 15.81% | -3.99% | 42.1% | 45.6% | 49.2% / 22.0% / 15.3% | 77.7% (-12%) | active |
| 30 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11116.51 | +11.2% | 37 | 0.41 | 45.9% | 1.33 | -12.5% | -1.63% | 13.01% | — | — | — / — / — | 82.8% (-11%) | active |
| 31 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11095.73 | +11.0% | 91 | 1.01 | 37.4% | 1.12 | -22.4% | 34.0% | -17.2% | 35.2% | 44.3% | 42.9% / 33.0% / 15.4% | 46.0% (-39%) | active |
| 32 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11057.08 | +10.6% | 30 | 0.33 | 50.0% | 1.59 | -6.0% | 12.41% | -1.64% | 36.7% | 36.7% | 56.7% / 23.3% / 10.0% | 85.4% (-6%) | active |
| 33 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11041.15 | +10.4% | 50 | 0.56 | 38.0% | 1.26 | -8.0% | 15.62% | -4.5% | 35.4% | 47.9% | 60.0% / 22.0% / 8.0% | 68.8% (-15%) | active |
| 34 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11039.45 | +10.4% | 43 | 0.48 | 44.2% | 1.26 | -12.2% | 0.0% | 10.39% | — | — | — / — / — | 77.5% (-13%) | active |
| 35 | R120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $10918.14 | +9.2% | 18 | 0.2 | 55.6% | 1.75 | -7.1% | 1.27% | 7.81% | — | — | — / — / — | — | retired |
| 36 | D120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and yesterday's close vs  · 15m | 15 min | $10905.83 | +9.1% | 49 | 0.54 | 55.1% | 1.42 | -9.3% | 3.21% | 5.67% | — | — | — / — / — | 83.9% (-5%) | new idea (not added) |
| 37 | R120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · up/chop market only | 5 min | $10871.42 | +8.7% | 43 | 0.48 | 58.1% | 1.34 | -13.8% | 3.97% | 4.57% | — | — | — / — / — | 81.8% (-8%) | retired |
| 38 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $10818.08 | +8.2% | 69 | 0.77 | 40.6% | 1.18 | -20.3% | -6.64% | 15.87% | — | — | — / — / — | 72.6% (-18%) | active |
| 39 | SK3. Short: stocks falling, coin turning down | 5 min | $10805.78 | +8.1% | 37 | 0.41 | 43.2% | 1.42 | -12.2% | -5.24% | 14.03% | — | — | — / — / — | 81.0% (-8%) | active |
| 40 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $10794.67 | +8.0% | 69 | 0.77 | 40.6% | 1.18 | -19.8% | -6.79% | 15.81% | — | — | — / — / — | 74.5% (-17%) | active |
| 41 | S120928. Short: Follow stocks: Nasdaq +0.6% today, Bitcoin-up only · 15m · 1-hour chart | 15 min | $10780.81 | +7.8% | 21 | 0.23 | 42.9% | 1.39 | -10.1% | -0.57% | 8.43% | — | — | — / — / — | 69.2% (-14%) | new idea (not added) |
| 42 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10747.01 | +7.5% | 53 | 0.59 | 41.5% | 1.22 | -9.2% | 13.03% | -4.92% | 41.2% | 37.3% | 50.9% / 18.9% / 15.1% | 63.4% (-16%) | active |
| 43 | S120903. Short: Momentum +2.4% in 6 candles · 5m · down market | 5 min | $10742.29 | +7.4% | 57 | 0.63 | 43.9% | 1.16 | -10.2% | 0.0% | 7.42% | — | — | — / — / — | 68.5% (-16%) | new idea (not added) |
| 44 | N120904. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $10664.15 | +6.6% | 71 | 0.79 | 43.7% | 1.14 | -8.6% | 6.64% | 0.0% | 42.3% | 33.8% | 25.4% / 14.1% / 31.0% | 56.7% (-22%) | retired |
| 45 | Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10593.82 | +5.9% | 45 | 0.5 | 60.0% | 1.24 | -6.0% | 3.76% | 2.1% | — | — | — / — / — | 73.8% (-9%) | new idea (not added) |
| 46 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10581.72 | +5.8% | 50 | 0.56 | 40.0% | 1.19 | -13.4% | 16.11% | -8.86% | 50.0% | 41.7% | 38.0% / 14.0% / 26.0% | 59.7% (-17%) | active |
| 47 | S120823. Bounce after a 7% drop · 5m | 5 min | $10535.25 | +5.3% | 25 | 0.28 | 44.0% | 1.21 | -14.8% | 18.57% | -11.14% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 56.8% (-20%) | active |
| 48 | D120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $10474.01 | +4.7% | 96 | 1.07 | 53.1% | 1.07 | -12.7% | -2.88% | 7.85% | — | — | — / — / — | 75.3% (-14%) | new idea (not added) |
| 49 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10299.05 | +3.0% | 35 | 0.39 | 62.9% | 2.14 | -2.3% | -1.28% | 4.33% | — | — | — / — / — | 96.0% (+0%) | active |
| 50 | Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10269.66 | +2.7% | 23 | 0.26 | 52.2% | 1.21 | -9.7% | -2.78% | 5.63% | — | — | — / — / — | 61.6% (-10%) | new idea (not added) |
| 51 | LA. Contest bot rules, limit buys | 15 min | $10209.00 | +2.1% | 159 | 1.77 | 36.5% | 1.02 | -34.4% | 37.03% | -25.5% | 32.7% | 39.7% | 27.7% / 3.8% / 22.6% | 21.9% (-47%) | active |
| 52 | D120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 15m | 15 min | $10151.46 | +1.5% | 85 | 0.94 | 44.7% | 1.03 | -16.9% | -13.85% | 17.84% | — | — | — / — / — | 63.1% (-20%) | new idea (not added) |
| 53 | K. Current entries, wide exits | 15 min | $10137.25 | +1.4% | 125 | 1.39 | 36.8% | 1.0 | -34.3% | 30.59% | -22.37% | 26.8% | 39.0% | 27.8% / 1.6% / 27.0% | 27.8% (-48%) | active |
| 54 | S120939. Momentum +4.1% in 2 candles, Bitcoin-up only, limit buys · 15m | 15 min | $10119.29 | +1.2% | 32 | 0.36 | 53.1% | 1.07 | -4.6% | 0.43% | 0.76% | 40.6% | 46.9% | 50.0% / 46.9% / 0.0% | 61.6% (-10%) | new idea (not added) |
| 55 | D. Looser breakout | 15 min | $10115.34 | +1.1% | 182 | 2.02 | 41.2% | 1.01 | -33.3% | 22.48% | -17.41% | 33.7% | 38.8% | 32.4% / 4.4% / 19.2% | 28.3% (-42%) | active |
| 56 | K120901. Short: big-swing signs: day of the week (0 = Monday, UTC) 3 to 4 and Nasdaq 100 today +0.5% to +0.9% · 15m | 15 min | $10079.98 | +0.8% | 6 | 0.07 | 33.3% | 1.12 | -7.5% | 0.0% | 0.8% | — | — | — / — / — | — | new idea (not added) |
| 57 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10063.71 | +0.6% | 6 | 0.07 | 66.7% | 2.86 | -0.7% | 0.64% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 58 | TD1. Daily trend: new 20-day high | 15 min | $10033.40 | +0.3% | 18 | 0.2 | 33.3% | 1.01 | -18.8% | 0.33% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 59 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10031.20 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.31% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 60 | L. Current bot, only when Bitcoin is trending up | 15 min | $10021.47 | +0.2% | 75 | 0.83 | 36.0% | 0.98 | -26.7% | 14.88% | -12.77% | 27.4% | 45.2% | 26.7% / 10.7% / 26.7% | 28.4% (-33%) | active |
| 61 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10013.70 | +0.1% | 35 | 0.39 | 28.6% | 1.01 | -14.7% | 7.94% | -7.23% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 62 | U120902. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.2% and Coinbase stock today -4.0% to -2.7% · 5m | 5 min | $10009.97 | +0.1% | 20 | 0.22 | 55.0% | 1.04 | -21.6% | -1.89% | 2.02% | — | — | — / — / — | 55.4% (-21%) | new idea (not added) |
| 63 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10002.77 | +0.0% | 44 | 0.49 | 38.6% | 1.0 | -12.6% | 2.5% | -2.42% | — | — | — / — / — | 48.8% (-23%) | active |
| 64 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 65 | Q. Momentum burst | 5 min | $9984.93 | -0.1% | 300 | 3.33 | 43.7% | 1.0 | -26.6% | 16.96% | -14.63% | 37.5% | 41.2% | 33.6% / 7.0% / 38.5% | 33.4% (-48%) | active |
| 66 | MD2. Short: contest rules upside down, down market only | 15 min | $9949.90 | -0.5% | 79 | 0.88 | 46.8% | 0.99 | -14.1% | 0.0% | -0.5% | — | — | — / — / — | 53.0% (-19%) | active |
| 67 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9899.34 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.01% | — | — | — / — / — | — | active |
| 68 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9862.83 | -1.4% | 105 | 1.17 | 49.5% | 0.96 | -10.6% | -3.24% | 1.93% | — | — | — / — / — | 45.4% (-17%) | active |
| 69 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $9831.62 | -1.7% | 150 | 1.67 | 40.0% | 0.98 | -33.3% | 28.54% | -23.51% | 39.9% | 37.2% | 34.4% / 3.3% / 27.2% | 17.4% (-50%) | active |
| 70 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9830.21 | -1.7% | 5 | 0.06 | 0.0% | 0.0 | -2.4% | -0.02% | -1.67% | — | — | — / — / — | — | active |
| 71 | S120731. Bounce after a 8% drop · 5m | 5 min | $9723.09 | -2.8% | 35 | 0.39 | 40.0% | 0.91 | -13.5% | 1.4% | -4.12% | 44.1% | 44.1% | 34.3% / 34.3% / 25.7% | 38.0% (-23%) | active |
| 72 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $9594.07 | -4.1% | 35 | 0.39 | 37.1% | 0.87 | -14.1% | 0.91% | -4.93% | 44.1% | 47.1% | 37.1% / 34.3% / 22.9% | 33.5% (-25%) | active |
| 73 | E. Looser breakout, every 5 min | 5 min | $9443.94 | -5.6% | 191 | 2.12 | 38.7% | 0.95 | -35.8% | 21.0% | -21.95% | 35.5% | 33.9% | 30.4% / 5.2% / 20.4% | 17.4% (-51%) | active |
| 74 | I. Volume spike | 5 min | $9367.20 | -6.3% | 62 | 0.69 | 37.1% | 0.87 | -14.7% | 4.68% | -10.51% | 40.0% | 45.0% | 43.5% / 41.9% / 4.8% | 21.3% (-35%) | active |
| 75 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $9315.70 | -6.8% | 49 | 0.54 | 28.6% | 0.24 | -6.8% | -5.21% | -1.73% | 12.2% | 30.6% | 18.4% / 0.0% / 28.6% | 0.1% (-11%) | active |
| 76 | U. Bounce after a drop | 5 min | $9304.92 | -7.0% | 164 | 1.82 | 40.9% | 0.92 | -27.0% | -2.54% | -4.53% | 46.6% | 38.0% | 36.0% / 26.2% / 24.4% | 36.7% (-40%) | active |
| 77 | B. Current bot, looks every 5 min | 5 min | $9304.27 | -7.0% | 182 | 2.02 | 33.5% | 0.93 | -38.5% | 20.31% | -22.66% | 35.8% | 38.0% | 29.0% / 6.6% / 24.0% | 9.0% (-55%) | active |
| 78 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $9263.72 | -7.4% | 26 | 0.29 | 30.8% | 0.67 | -19.1% | 4.36% | -11.24% | 52.0% | 40.0% | 34.6% / 23.1% / 30.8% | 23.4% (-23%) | active |
| 79 | SC. Short: volume dump | 5 min | $9252.82 | -7.5% | 122 | 1.36 | 44.3% | 0.88 | -16.1% | -8.32% | 0.93% | — | — | — / — / — | 32.8% (-31%) | active |
| 80 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9239.07 | -7.6% | 115 | 1.28 | 42.6% | 0.76 | -17.8% | -7.38% | -0.25% | — | — | — / — / — | 27.5% (-24%) | active |
| 81 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $9084.19 | -9.2% | 89 | 0.99 | 30.3% | 0.85 | -24.7% | 2.74% | -11.58% | 49.4% | 42.5% | 40.4% / 28.1% / 15.7% | 18.1% (-39%) | active |
| 82 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9006.29 | -9.9% | 34 | 0.38 | 26.5% | 0.75 | -17.7% | -1.0% | -9.02% | 43.8% | 40.6% | 35.3% / 35.3% / 23.5% | 26.4% (-33%) | active |
| 83 | CF2. Short: crowded longs | 15 min | $8935.43 | -10.7% | 121 | 1.34 | 47.1% | 0.81 | -24.1% | -12.3% | 1.89% | — | — | — / — / — | 21.6% (-33%) | active |
| 84 | SR. Short: random entries (control) | 5 min | $8880.96 | -11.2% | 320 | 3.56 | 51.6% | 0.89 | -26.6% | -19.11% | 9.79% | — | — | — / — / — | 41.8% (-34%) | active |
| 85 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $8747.64 | -12.5% | 96 | 1.07 | 29.2% | 0.82 | -28.5% | -3.01% | -9.81% | 49.5% | 40.9% | 41.7% / 40.6% / 10.4% | 12.8% (-42%) | active |
| 86 | PF3. Contest rules, futures fees | 15 min | $8744.84 | -12.6% | 169 | 1.88 | 34.3% | 0.87 | -41.5% | 26.81% | -31.04% | 31.7% | 41.3% | 27.1% / 5.3% / 24.1% | 4.8% (-59%) | active |
| 87 | F. Breakout, no filters | 15 min | $8481.28 | -15.2% | 185 | 2.06 | 39.5% | 0.84 | -34.2% | 9.94% | -22.86% | 30.6% | 37.2% | 23.2% / 4.3% / 21.1% | 7.9% (-54%) | active |
| 88 | SA. Short: contest rules upside down | 15 min | $8440.56 | -15.6% | 164 | 1.82 | 45.7% | 0.79 | -22.9% | -19.4% | 4.72% | — | — | — / — / — | 18.4% (-39%) | active |
| 89 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $8280.49 | -17.2% | 99 | 1.1 | 27.3% | 0.76 | -32.0% | -7.71% | -10.27% | 49.0% | 39.6% | 41.4% / 42.4% / 8.1% | 6.4% (-47%) | active |
| 90 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $8279.39 | -17.2% | 90 | 1.0 | 28.9% | 0.74 | -30.9% | -8.69% | -9.33% | 49.4% | 39.1% | 40.0% / 35.6% / 14.4% | 7.3% (-45%) | active |
| 91 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $8241.88 | -17.6% | 34 | 0.38 | 20.6% | 0.3 | -17.7% | -11.12% | -7.27% | 35.3% | 44.1% | 35.3% / 29.4% / 17.6% | 0.2% (-29%) | active |
| 92 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $8205.31 | -17.9% | 191 | 2.12 | 46.1% | 0.81 | -32.7% | -21.6% | 4.66% | — | — | — / — / — | 30.1% (-40%) | active |
| 93 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $7901.30 | -21.0% | 50 | 0.56 | 30.0% | 0.65 | -39.7% | -0.96% | -20.22% | 26.5% | 32.7% | 15.7% / 0.0% / 37.3% | 6.6% (-51%) | active |
| 94 | N. Volume spike, tight exits | 5 min | $7887.39 | -21.1% | 73 | 0.81 | 39.7% | 0.54 | -23.7% | -3.47% | -18.29% | 57.7% | 33.8% | 42.5% / 45.2% / 4.1% | 1.1% (-41%) | active |
| 95 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $7420.71 | -25.8% | 30 | 0.33 | 6.7% | 0.12 | -26.6% | -5.37% | -21.58% | 26.7% | 23.3% | 3.3% / 0.0% / 33.3% | 0.0% (-34%) | active |
| 96 | H. Moving-average cross | 15 min | $7316.66 | -26.8% | 161 | 1.79 | 35.4% | 0.71 | -42.8% | -0.81% | -26.24% | 30.8% | 31.4% | 21.6% / 3.1% / 25.9% | 1.2% (-62%) | active |
| 97 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $7123.96 | -28.8% | 85 | 0.94 | 29.4% | 0.51 | -33.2% | 0.0% | -28.76% | 40.0% | 42.4% | 33.0% / 2.3% / 42.0% | 1.0% (-47%) | active |
| 98 | SD. Short: falling momentum | 5 min | $6974.85 | -30.2% | 250 | 2.78 | 42.0% | 0.69 | -35.5% | -21.55% | -11.09% | — | — | — / — / — | 2.6% (-57%) | active |
| 99 | L7. Random entries, limit buys (control) | 5 min | $6899.65 | -31.0% | 344 | 3.82 | 41.3% | 0.74 | -46.8% | -4.24% | -27.95% | 27.0% | 35.8% | 22.4% / 0.6% / 29.1% | 0.0% (-70%) | active |
| 100 | CF1. Short squeeze: crowded shorts | 15 min | $6897.83 | -31.0% | 240 | 2.67 | 40.0% | 0.68 | -45.2% | 2.2% | -32.51% | 34.6% | 32.5% | 18.6% / 0.4% / 25.6% | 0.3% (-61%) | active |
| 101 | SE. Short: fade a spike | 5 min | $6652.89 | -33.5% | 133 | 1.48 | 39.1% | 0.47 | -35.0% | -26.06% | -10.02% | — | — | — / — / — | 0.0% (-53%) | active |
| 102 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $6635.85 | -33.6% | 186 | 2.07 | 31.2% | 0.69 | -44.2% | -9.38% | -26.77% | 43.1% | 37.6% | 36.4% / 1.6% / 36.4% | 0.2% (-71%) | active |
| 103 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $6583.04 | -34.2% | 302 | 3.36 | 43.0% | 0.64 | -43.0% | -36.51% | 3.69% | — | — | — / — / — | 2.2% (-56%) | active |
| 104 | X. Moving-average cross, any trend | 5 min | $6578.13 | -34.2% | 316 | 3.51 | 35.1% | 0.7 | -46.8% | -11.31% | -25.83% | 29.8% | 36.2% | 17.1% / 2.2% / 23.4% | 0.4% (-70%) | active |
| 105 | Y. Random entries (control) | 5 min | $6335.80 | -36.6% | 345 | 3.83 | 38.3% | 0.68 | -48.9% | -7.54% | -31.48% | 28.1% | 33.0% | 22.9% / 1.2% / 26.4% | 0.1% (-70%) | active |
| 106 | W. Buy the dip, any trend | 5 min | $6036.57 | -39.6% | 314 | 3.49 | 33.8% | 0.63 | -47.2% | -12.28% | -31.18% | 30.2% | 33.1% | 19.3% / 0.6% / 20.6% | 0.0% (-74%) | active |
| 107 | G. Buy the dip | 15 min | $5803.26 | -42.0% | 146 | 1.62 | 32.2% | 0.46 | -47.1% | -29.84% | -17.29% | 28.7% | 36.4% | 18.5% / 0.0% / 24.7% | 0.0% (-64%) | active |
| 108 | Z. Random entries, quick exits (control) | 5 min | $3754.21 | -62.5% | 1130 | 12.56 | 24.7% | 0.51 | -62.5% | -44.63% | -32.2% | 26.9% | 29.2% | 18.3% / 0.5% / 19.6% | 0.0% (-94%) | active |
| 109 | A. Current bot | 15 min | $367.07 | -26.6% | 203 | 2.26 | 32.0% | 0.78 | -43.3% | -2.97% | -24.34% | 34.8% | 37.8% | 26.5% / 7.4% / 25.0% | 0.7% (-69%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 44.0%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.11% / +0.86% | target 2R, stop x2 | +2.59% / +3.75% | +1.32% | +1.92% / +4.46% / +3.75% |
| S120928. Short: Follow stocks: Nasdaq +0.6% today, Bitcoin-up only ·  | 22 | 77.8% | +0.09% / +2.77% | +0.84% / +1.16% | target 1.5R | +1.53% / +1.17% | -1.11% | +1.17% / +0.94% / -1.49% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.09% / +3.05% | -0.46% / +3.23% | target 1.5R, stop x2 | +0.10% / +2.83% | +0.09% | +0.67% / +3.10% / +2.83% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.57% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.21% / +3.05% | +0.53% / +3.23% | target 2R, 12h, stop x1.5 | +0.24% / +0.56% | +0.09% | +0.67% / +0.56% / +2.83% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.21% / +3.05% | +0.53% / +3.23% | target 2R, 12h, stop x1.5 | +0.24% / +0.56% | +0.09% | +0.67% / +0.56% / +2.83% |
| SK3. Short: stocks falling, coin turning down | 37 | 68.2% | -0.33% / +4.12% | -0.95% / +2.97% | target 2R, 12h | +0.69% / +1.16% | -0.11% | +1.16% / -0.11% / +1.85% |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 103 | 68.1% | +0.64% / +2.95% | +0.27% / +1.32% | target 1R, stop x1.5 | +0.88% / +2.55% | -0.04% | +2.40% / +2.55% / +5.67% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | 66.7% | +0.54% / +3.31% | +0.63% / +1.85% | target 1.5R | +0.94% / +2.13% | +0.31% | +2.13% / +2.02% / +4.45% |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | 65.6% | +0.54% / +3.54% | +0.58% / +1.42% | target 2R | +0.93% / +2.40% | +0.33% | +2.40% / +2.92% / +3.03% |
| Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 47 | 65.6% | +1.13% / +2.66% | +0.53% / -0.07% | target 1R, stop x1.5 | +1.86% / +1.76% | -0.31% | +1.90% / +1.76% / +2.76% |
| D120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 97 | 64.7% | +0.73% / +2.86% | -0.02% / +0.97% | target 3R | +0.97% / +3.05% | -0.11% | +3.05% / +2.54% / +4.34% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 117 | 64.6% | +0.32% / +3.42% | -0.16% / -0.15% | target 3R | +0.68% / +3.65% | +0.37% | +3.65% / +3.37% / +3.72% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 50 | 64.4% | +2.01% / -0.34% | +0.90% / -0.16% | hold 12h | +2.58% / -0.64% | -0.65% | -0.64% / -0.34% / -0.46% |
| H120903. Momentum +2.7% in 2 candles · 5m · London, US morning, US af | 44 | 64.1% | +3.26% / -0.52% | +2.38% / -0.24% | target 2R, stop x2 | +4.32% / +0.26% | -0.23% | -0.18% / -0.58% / +0.26% |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 78 | 63.5% | -0.28% / +3.64% | +0.20% / +1.81% | target 1.5R, stop x1.5 | +0.94% / +3.32% | +0.57% | +2.25% / +3.32% / +3.19% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 63.0% | +2.25% / — | +1.39% / — | hold 12h | +2.27% / — | — | — / — / — |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | 63.0% | -0.16% / +1.58% | -0.47% / +2.73% | target 1R, stop x2 | +0.68% / +2.96% | +0.89% | +0.82% / +1.68% / +2.96% |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | 62.2% | -0.16% / +1.36% | -0.44% / +2.72% | target 1.5R, stop x1.5 | +0.98% / +2.66% | +0.85% | +2.19% / +2.66% / +2.59% |
| R120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | 62.1% | +0.14% / — | +0.69% / — | target 1R, stop x1.5 | +0.96% / — | — | — / — / — |
| Z. Random entries, quick exits (control) | 1132 | 44.6% | +0.17% / -0.81% | -0.56% / -0.85% | hold 24h, stop x2 | -0.38% / -1.28% | -0.65% | -0.96% / -1.32% / -1.28% |
| A. Current bot | 204 | 44.5% | +0.28% / -2.50% | -0.30% / -2.19% | hold 12h, stop x1.5 | -0.21% / -2.49% | -1.30% | -2.53% / -2.49% / -2.31% |
| Y. Random entries (control) | 348 | 43.4% | +0.49% / -0.94% | -0.35% / -1.29% | hold 24h, stop x1.5 | -0.01% / -1.51% | -0.65% | -1.42% / -1.51% / -1.33% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N120905. Contest rules, up market only · sweep: stop x0.75 | 68 | +5.85% | +1.37% | 23.8% | 11.8% | 2.9% | 6.9% | 5.6 |
| MD1. Contest rules, up market only | 68 | +5.85% | +1.36% | 23.6% | 11.8% | 2.9% | 6.9% | 5.6 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | +4.50% | +1.72% | 39.3% | 10.7% | 3.6% | 9.8% | 16.0 |
| N120906. Contest rules, up market only · sweep: stop x1.5 | 64 | +5.68% | +1.31% | 23.4% | 12.5% | 4.7% | 3.3% | 7.2 |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | +4.37% | +1.53% | 36.2% | 11.8% | 4.7% | 15.7% | 15.9 |
| N120908. Contest rules, up market only · sweep: time limit x2 | 56 | +6.37% | +1.30% | 21.5% | 12.5% | 3.6% | 12.5% | 6.6 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 65 | +5.44% | +1.86% | 34.3% | 13.8% | 10.8% | 18.2% | 17.8 |
| N120913. Short: early signs of a drop: S&P 500 over the last hour (ma | 65 | +5.44% | +1.86% | 34.3% | 13.8% | 10.8% | 18.2% | 17.8 |
| N120901. Contest rules, up market only · sweep: breakout_lookback 20  | 69 | +5.63% | +1.01% | 18.8% | 13.0% | 2.9% | 3.4% | 4.8 |
| N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 75 | +5.43% | +1.06% | 19.9% | 16.0% | 2.7% | 5.7% | 5.6 |
| N120914. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | +5.59% | +1.79% | 32.0% | 15.6% | 12.5% | 18.8% | 17.8 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 57 | +7.00% | +2.07% | 29.6% | 24.6% | 19.3% | 26.9% | 19.7 |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 103 | +3.92% | +1.20% | 32.9% | 7.8% | 1.9% | 1.7% | 8.4 |
| N120916. Short: early signs of a drop: S&P 500 over the last hour (ma | 60 | +5.38% | +1.85% | 34.4% | 13.3% | 11.7% | 16.7% | 17.8 |
| H120901. Contest rules, up market only · Asia, London, US evening onl | 60 | +5.13% | +1.02% | 20.3% | 10.0% | 3.3% | 7.1% | 7.6 |
| H120903. Momentum +2.7% in 2 candles · 5m · London, US morning, US af | 44 | +9.63% | +2.09% | 23.7% | 34.1% | 18.2% | 5.3% | 5.9 |
| S120734. Momentum +2.7% in 2 candles · 5m | 55 | +8.69% | +1.60% | 21.3% | 29.1% | 18.2% | 4.5% | 5.4 |
| H120902. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | +5.15% | +1.76% | 34.1% | 11.6% | 9.3% | 13.0% | 10.7 |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | +6.82% | +2.17% | 33.9% | 27.6% | 20.7% | 7.1% | 2.5 |
| TD2. Short: daily downtrend, new 20-day low | 37 | +11.12% | +2.92% | 27.4% | 21.6% | 8.1% | 0.0% | 27.0 |
| Y. Random entries (control) | 345 | +3.24% | -0.34% | -6.6% | 11.9% | 3.5% | 9.1% | 6.8 |
| Z. Random entries, quick exits (control) | 1130 | +1.48% | -0.17% | -4.0% | 0.8% | 0.1% | 0.7% | 1.7 |
| A. Current bot | 203 | +4.04% | -0.35% | -1.2% | 15.8% | 4.9% | 13.8% | 4.0 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (34); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N120905. Contest rules, up market only · sweep: stop x0.75 | 3.04 | 7.65 | 1.35 | 0.3 | 0.09 | 10.18% | 16.5% | 23.1% | -3.37% | -5.84% | 72.0 days |
| R120903. Momentum +2.7% in 2 candles · 5m · up/chop market only | 2.78 | 5.77 | 1.17 | 0.266 | 0.06 | 5.13% | 25.3% | 38.5% | -2.57% | -2.95% | 55.0 days |
| N120909. Short: early signs of a drop: S&P 500 over the last hou | 2.64 | 4.93 | 1.86 | 0.248 | -0.27 | 3.68% | 42.9% | 61.5% | -4.1% | -8.17% | 22.3 days |
| N120906. Contest rules, up market only · sweep: stop x1.5 | 2.74 | 6.56 | 1.29 | 0.245 | 0.06 | 8.86% | 17.6% | 23.1% | -3.37% | -4.23% | 72.0 days |
| H120903. Momentum +2.7% in 2 candles · 5m · London, US morning,  | 2.58 | 5.18 | 1.14 | 0.236 | 0.1 | 6.42% | 37.4% | 46.2% | -3.22% | -3.13% | 41.1 days |
| N120901. Contest rules, up market only · sweep: breakout_lookbac | 2.58 | 5.19 | 1.03 | 0.235 | 0.14 | 8.25% | 17.6% | 23.1% | -3.11% | -5.24% | 70.2 days |
| N120913. Short: early signs of a drop: S&P 500 over the last hou | 2.53 | 4.85 | 1.59 | 0.228 | -0.35 | 2.57% | 44.0% | 61.5% | -3.32% | -8.7% | 57.9 days |
| H120902. Short: early signs of a drop: S&P 500 over the last hou | 2.4 | 4.54 | 1.31 | 0.21 | -0.19 | 2.57% | 36.3% | 53.8% | -3.11% | -4.8% | 26.0 days |
| R120902. Short: early signs of a drop: S&P 500 over the last hou | 2.46 | 5.4 | 0.99 | 0.203 | -0.03 | 2.56% | 14.3% | 15.4% | -1.72% | -1.43% | 37.0 days |
| N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1. | 2.42 | 5.07 | 1.22 | 0.202 | 0.16 | 8.54% | 18.7% | 23.1% | -4.4% | -4.49% | 70.2 days |
| N120914. Short: early signs of a drop: S&P 500 over the last hou | 2.33 | 4.55 | 1.47 | 0.197 | -0.36 | 2.02% | 41.8% | 61.5% | -3.31% | -9.96% | 59.7 days |
| N120911. Short: early signs of a drop: S&P 500 over the last hou | 2.2 | 3.99 | 1.69 | 0.184 | -0.29 | 2.3% | 39.6% | 69.2% | -4.16% | -7.02% | 33.8 days |
| N120908. Contest rules, up market only · sweep: time limit x2 | 2.26 | 5.22 | 1.04 | 0.172 | 0.12 | 8.64% | 15.4% | 23.1% | -4.5% | -7.22% | 72.0 days |
| H120901. Contest rules, up market only · Asia, London, US evenin | 2.13 | 4.26 | 0.95 | 0.162 | 0.08 | 6.38% | 17.6% | 23.1% | -3.96% | -3.53% | 70.2 days |
| N120916. Short: early signs of a drop: S&P 500 over the last hou | 1.96 | 3.65 | 1.38 | 0.151 | -0.38 | 0.88% | 41.8% | 61.5% | -3.32% | -8.7% | 61.2 days |
| N120907. Contest rules, up market only · sweep: time limit x0.5 | 1.82 | 3.86 | 0.76 | 0.12 | 0.06 | 5.63% | 15.4% | 15.4% | -3.85% | -7.73% | 70.2 days |
| R120901. Short: early signs of a drop: S&P 500 over the last hou | 1.54 | 2.6 | 1.0 | 0.11 | -0.06 | 2.24% | 24.2% | 38.5% | -4.09% | -8.08% | 40.7 days |
| N120910. Short: early signs of a drop: S&P 500 over the last hou | 1.44 | 2.53 | 0.88 | 0.099 | -0.33 | 0.43% | 40.7% | 61.5% | -4.09% | -13.14% | 61.7 days |
| N120904. Contest rules, up market only · sweep: vol_mult 2 -> 2. | 1.09 | 1.74 | 0.32 | 0.077 | 0.08 | 3.45% | 17.6% | 15.4% | -3.98% | -4.12% | 72.0 days |
| X120901. Short: early signs of a drop: S&P 500 over the last hou | 3.03 | 5.74 | 2.12 | 0.029 | -0.27 | 4.86% | 44.0% | 61.5% | -4.09% | -8.08% | 22.3 days |
| Y. Random entries (control) | -3.98 | -4.74 | -3.39 | 0.0 | 0.5 | -8.11% | 41.8% | 23.1% | -6.45% | -12.01% | 77.6 days |
| Z. Random entries, quick exits (control) | -11.08 | -10.5 | -11.3 | 0.0 | 0.23 | -28.77% | 11.0% | 7.7% | -8.76% | -19.37% | 89.9 days |
| A. Current bot | -2.28 | -3.54 | -2.38 | 0.0 | 0.29 | -5.61% | 34.1% | 15.4% | -6.67% | -12.34% | 72.0 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| MD1 | +29.4% | 100% of 8 | yes | breakout_lookback 20 -> 27: +34.2% |
| X120901 | +26.3% | 100% of 4 | yes | time limit x2: +32.2% |
| N120816 | +21.3% | 100% of 3 | yes | stop x0.75: +21.3% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120901 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H120902 | N120816 | US morning (8 AM-12 PM ET) | $+730.93 / $+1787.72 | no |
| H120903 | S120734 | London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $+27.38 / $+425.78 | no |
| R120901 | X120901 | market: up or chop | $+0.00 / $+1835.52 | no |
| R120902 | N120816 | market: chop | $+0.00 / $+1787.72 | no |
| R120903 | S120734 | market: up or chop | $+0.00 / $+425.78 | no |
| R120904 | M | market: up | $+0.00 / $-1039.17 | yes |
