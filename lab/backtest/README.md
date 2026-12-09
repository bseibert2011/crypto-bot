# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-10 to 2026-12-09) on 40 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 70 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs last 30 under 0.49x and S&P 500 today +0.6% or more · 15m | 15 min | $651.87 | +30.4% | 21 | 0.23 | 76.2% | 3.12 | -9.4% | 7.5% | 21.28% | — | — | — / — / — | 99.1% (+10%) | new idea (not added) |
| 2 | N120905. Contest rules, up market only · sweep: stop x0.75 | 15 min | $650.89 | +30.2% | 68 | 0.76 | 42.6% | 1.6 | -12.4% | 30.18% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 90.1% (-6%) | retired |
| 3 | MD1. Contest rules, up market only | 15 min | $648.98 | +29.8% | 68 | 0.76 | 42.6% | 1.58 | -12.4% | 29.8% | 0.0% | 39.7% | 36.8% | 27.9% / 10.3% / 23.5% | 89.8% (-6%) | active |
| 4 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $643.35 | +28.7% | 83 | 0.92 | 60.2% | 1.55 | -14.7% | 4.07% | 23.64% | — | — | — / — / — | 96.5% (+4%) | active |
| 5 | N120908. Contest rules, up market only · sweep: time limit x2 | 15 min | $620.56 | +24.1% | 56 | 0.62 | 46.4% | 1.51 | -11.6% | 24.11% | 0.0% | 37.5% | 35.7% | 35.7% / 8.9% / 23.2% | 85.5% (-11%) | retired |
| 6 | N120909. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $616.33 | +23.3% | 84 | 0.93 | 59.5% | 1.45 | -15.2% | 3.34% | 19.28% | — | — | — / — / — | 94.9% (-0%) | retired |
| 7 | N120913. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 15 min | $616.13 | +23.2% | 38 | 0.42 | 47.4% | 1.81 | -11.9% | -1.0% | 24.47% | — | — | — / — / — | 95.2% (+0%) | retired |
| 8 | N120906. Contest rules, up market only · sweep: stop x1.5 | 15 min | $615.77 | +23.1% | 65 | 0.72 | 43.1% | 1.48 | -12.8% | 23.15% | 0.0% | 40.0% | 29.2% | 29.2% / 6.2% / 21.5% | 85.3% (-11%) | retired |
| 9 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $615.11 | +23.0% | 34 | 0.38 | 50.0% | 1.8 | -12.8% | -1.0% | 24.26% | — | — | — / — / — | 93.7% (-2%) | active |
| 10 | N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 15 min | $609.86 | +22.0% | 27 | 0.3 | 55.6% | 2.03 | -14.0% | -1.0% | 23.2% | — | — | — / — / — | 94.5% (-0%) | retired |
| 11 | N120911. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $602.01 | +20.4% | 101 | 1.12 | 58.4% | 1.39 | -12.6% | 0.07% | 20.31% | — | — | — / — / — | 93.3% (-3%) | retired |
| 12 | H120903. Volume spike +2.0% on 5.0x volume · 5m · London, US morning only | 5 min | $600.93 | +20.2% | 43 | 0.48 | 51.2% | 1.84 | -10.3% | 23.13% | -2.39% | 33.3% | 42.9% | 50.0% / 15.9% / 20.5% | 90.4% (-5%) | retired |
| 13 | TD2. Short: daily downtrend, new 20-day low | 15 min | $598.68 | +19.7% | 34 | 0.38 | 52.9% | 1.62 | -12.8% | 2.53% | 16.78% | — | — | — / — / — | 90.1% (-5%) | active |
| 14 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $597.89 | +19.6% | 64 | 0.71 | 51.6% | 1.43 | -20.0% | -7.53% | 29.31% | — | — | — / — / — | 94.7% (-1%) | active |
| 15 | N120901. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $591.42 | +18.3% | 69 | 0.77 | 39.1% | 1.35 | -13.9% | 18.28% | 0.0% | 34.8% | 39.1% | 24.6% / 8.7% / 27.5% | 80.2% (-14%) | retired |
| 16 | N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $589.02 | +17.8% | 76 | 0.84 | 43.4% | 1.33 | -10.1% | 17.8% | 0.0% | 39.5% | 34.2% | 30.3% / 14.5% / 19.7% | 81.4% (-13%) | retired |
| 17 | H120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $585.50 | +17.1% | 43 | 0.48 | 53.5% | 1.53 | -10.8% | 4.6% | 11.95% | — | — | — / — / — | 91.1% (-4%) | retired |
| 18 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $585.46 | +17.1% | 35 | 0.39 | 54.3% | 1.87 | -7.2% | 19.28% | -1.84% | 42.9% | 45.7% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 19 | N120915. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $585.14 | +17.0% | 37 | 0.41 | 45.9% | 1.52 | -13.0% | -1.07% | 18.29% | — | — | — / — / — | 88.3% (-7%) | retired |
| 20 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $581.76 | +16.4% | 32 | 0.36 | 53.1% | 1.51 | -12.9% | 2.53% | 13.48% | — | — | — / — / — | 84.7% (-10%) | active |
| 21 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $577.91 | +15.6% | 59 | 0.66 | 45.8% | 1.46 | -8.4% | 19.28% | -3.1% | 36.8% | 45.6% | 48.3% / 20.0% / 15.0% | 83.4% (-8%) | active |
| 22 | M. Big breakouts | 5 min | $577.86 | +15.6% | 47 | 0.52 | 40.4% | 1.37 | -17.6% | 31.74% | -12.27% | 25.5% | 36.2% | 27.7% / 10.6% / 8.5% | 73.7% (-18%) | active |
| 23 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $576.71 | +15.3% | 29 | 0.32 | 48.3% | 1.7 | -6.3% | 14.54% | 0.7% | 44.8% | 44.8% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 24 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $576.28 | +15.3% | 59 | 0.66 | 45.8% | 1.43 | -9.4% | 18.25% | -2.53% | 42.1% | 43.9% | 48.3% / 21.7% / 15.0% | 81.8% (-9%) | active |
| 25 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $574.13 | +14.8% | 89 | 0.99 | 38.2% | 1.17 | -22.8% | 38.43% | -17.05% | 33.7% | 45.3% | 43.3% / 32.2% / 15.6% | 53.6% (-37%) | active |
| 26 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $570.88 | +14.2% | 56 | 0.62 | 46.4% | 1.33 | -23.3% | -16.53% | 36.79% | — | — | — / — / — | 86.3% (-10%) | active |
| 27 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $568.37 | +13.7% | 30 | 0.33 | 50.0% | 1.69 | -6.2% | 14.31% | -0.56% | 40.0% | 33.3% | 56.7% / 23.3% / 10.0% | 85.5% (-6%) | active |
| 28 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $566.78 | +13.4% | 55 | 0.61 | 40.0% | 1.34 | -7.7% | 13.1% | 0.22% | 44.4% | 35.2% | 50.0% / 25.0% / 16.1% | 80.7% (-11%) | active |
| 29 | D120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $563.34 | +12.7% | 97 | 1.08 | 55.7% | 1.24 | -12.8% | -0.35% | 13.07% | — | — | — / — / — | 83.5% (-9%) | new idea (not added) |
| 30 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $562.88 | +12.6% | 77 | 0.86 | 46.8% | 1.26 | -20.7% | -5.56% | 19.2% | — | — | — / — / — | 83.7% (-12%) | active |
| 31 | H120901. Contest rules, up market only · Asia, London, US evening only | 15 min | $556.43 | +11.3% | 60 | 0.67 | 41.7% | 1.27 | -8.5% | 11.29% | 0.0% | 28.3% | 41.7% | 28.3% / 5.0% / 26.7% | 69.8% (-16%) | retired |
| 32 | N120910. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $553.49 | +10.7% | 78 | 0.87 | 55.1% | 1.18 | -23.7% | -4.32% | 15.69% | — | — | — / — / — | 76.7% (-15%) | retired |
| 33 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $553.10 | +10.6% | 52 | 0.58 | 44.2% | 1.29 | -9.5% | 15.03% | -3.83% | 42.0% | 34.0% | 50.9% / 17.0% / 15.1% | 71.7% (-13%) | active |
| 34 | S120928. Short: Follow stocks: Nasdaq +0.6% today, Bitcoin-up only · 15m | 15 min | $550.68 | +10.1% | 22 | 0.24 | 59.1% | 1.76 | -13.6% | -2.1% | 12.5% | — | — | — / — / — | 82.5% (-8%) | new idea (not added) |
| 35 | R120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · up/chop market only | 5 min | $548.08 | +9.6% | 43 | 0.48 | 58.1% | 1.34 | -14.7% | 4.07% | 5.33% | — | — | — / — / — | 81.8% (-8%) | retired |
| 36 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $546.92 | +9.4% | 48 | 0.53 | 39.6% | 1.22 | -8.6% | 14.54% | -4.5% | 37.0% | 45.7% | 59.2% / 20.4% / 8.2% | 68.1% (-13%) | active |
| 37 | D120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and yesterday's close vs  · 15m | 15 min | $543.88 | +8.8% | 49 | 0.54 | 55.1% | 1.45 | -10.7% | 4.33% | 4.26% | — | — | — / — / — | 83.9% (-5%) | new idea (not added) |
| 38 | R120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $541.83 | +8.4% | 18 | 0.2 | 55.6% | 1.6 | -7.5% | 0.76% | 7.55% | — | — | — / — / — | — | retired |
| 39 | S120903. Short: Momentum +2.4% in 6 candles · 5m · down market | 5 min | $539.49 | +7.9% | 56 | 0.62 | 44.6% | 1.18 | -10.7% | 0.0% | 7.9% | — | — | — / — / — | 71.1% (-15%) | new idea (not added) |
| 40 | N120907. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $536.88 | +7.4% | 97 | 1.08 | 39.2% | 1.14 | -15.3% | 7.38% | 0.0% | 38.1% | 29.9% | 26.8% / 6.2% / 24.7% | 59.5% (-21%) | retired |
| 41 | S120823. Bounce after a 7% drop · 5m | 5 min | $536.40 | +7.3% | 25 | 0.28 | 48.0% | 1.28 | -13.2% | 17.98% | -9.07% | 36.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.3% (-17%) | active |
| 42 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $535.97 | +7.2% | 41 | 0.46 | 41.5% | 1.21 | -10.8% | 0.0% | 7.19% | — | — | — / — / — | 72.8% (-14%) | active |
| 43 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $535.86 | +7.2% | 49 | 0.54 | 40.8% | 1.2 | -15.3% | 19.0% | -9.94% | 48.9% | 40.4% | 40.0% / 14.0% / 26.0% | 61.4% (-16%) | active |
| 44 | K120902. Short: big-swing signs: day of the week (0 = Monday, UTC) 3 to 4 and distance above the 5-hour low +2.3% · 5m | 5 min | $533.17 | +6.6% | 45 | 0.5 | 40.0% | 1.14 | -14.6% | -8.42% | 16.44% | — | — | — / — / — | 68.9% (-18%) | new idea (not added) |
| 45 | S120932. Short: Breakout 21-candle high, 1.6x volume, Bitcoin-up only · 15m · US morning, US evening only | 15 min | $526.68 | +5.3% | 97 | 1.08 | 51.5% | 1.15 | -8.5% | -1.59% | 7.04% | — | — | — / — / — | 68.7% (-13%) | new idea (not added) |
| 46 | N120904. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $522.44 | +4.5% | 71 | 0.79 | 39.4% | 1.09 | -10.1% | 4.49% | 0.0% | 43.7% | 32.4% | 25.4% / 15.5% / 28.2% | 54.6% (-22%) | retired |
| 47 | LA. Contest bot rules, limit buys | 15 min | $521.08 | +4.2% | 160 | 1.78 | 37.5% | 1.03 | -33.6% | 32.23% | -21.18% | 29.1% | 39.2% | 26.5% / 3.1% / 19.1% | 28.4% (-44%) | active |
| 48 | Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $518.70 | +3.7% | 43 | 0.48 | 60.5% | 1.23 | -6.5% | 2.07% | 1.64% | — | — | — / — / — | 71.2% (-8%) | new idea (not added) |
| 49 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $516.62 | +3.3% | 35 | 0.39 | 62.9% | 2.15 | -2.5% | -1.33% | 4.72% | — | — | — / — / — | 96.0% (+0%) | active |
| 50 | D. Looser breakout | 15 min | $514.85 | +3.0% | 177 | 1.97 | 39.5% | 1.02 | -31.0% | 25.14% | -17.71% | 28.2% | 36.8% | 27.9% / 3.4% / 17.9% | 26.5% (-42%) | active |
| 51 | TD1. Daily trend: new 20-day high | 15 min | $514.12 | +2.8% | 18 | 0.2 | 33.3% | 1.1 | -20.6% | 2.82% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 52 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $513.53 | +2.7% | 68 | 0.76 | 39.7% | 1.07 | -22.2% | -7.82% | 11.42% | — | — | — / — / — | 65.0% (-18%) | active |
| 53 | S120939. Momentum +4.1% in 2 candles, Bitcoin-up only, limit buys · 15m | 15 min | $513.28 | +2.7% | 32 | 0.36 | 53.1% | 1.15 | -5.0% | 1.72% | 0.93% | 40.6% | 46.9% | 50.0% / 46.9% / 0.0% | 61.6% (-10%) | new idea (not added) |
| 54 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $510.99 | +2.2% | 68 | 0.76 | 39.7% | 1.06 | -22.9% | -8.45% | 11.63% | — | — | — / — / — | 64.0% (-19%) | active |
| 55 | Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $510.18 | +2.0% | 21 | 0.23 | 47.6% | 1.18 | -7.3% | -1.29% | 3.37% | — | — | — / — / — | 64.1% (-8%) | new idea (not added) |
| 56 | SK3. Short: stocks falling, coin turning down | 5 min | $505.11 | +1.0% | 37 | 0.41 | 40.5% | 1.05 | -12.6% | -5.35% | 6.73% | — | — | — / — / — | 52.6% (-15%) | active |
| 57 | L. Current bot, only when Bitcoin is trending up | 15 min | $504.14 | +0.8% | 74 | 0.82 | 32.4% | 1.01 | -27.4% | 11.73% | -9.76% | 24.3% | 45.9% | 24.3% / 12.2% / 20.3% | 36.3% (-30%) | active |
| 58 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $504.03 | +0.8% | 6 | 0.07 | 66.7% | 3.28 | -0.7% | 0.81% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 59 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $501.70 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.34% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 60 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $500.55 | +0.1% | 44 | 0.49 | 36.4% | 1.0 | -14.0% | 2.14% | -1.99% | — | — | — / — / — | 47.7% (-23%) | active |
| 61 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 62 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $498.12 | -0.4% | 35 | 0.39 | 28.6% | 0.99 | -15.7% | 7.52% | -7.34% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 63 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $495.95 | -0.8% | 150 | 1.67 | 40.7% | 0.99 | -33.8% | 27.94% | -22.47% | 39.9% | 36.5% | 35.1% / 3.3% / 25.8% | 19.6% (-49%) | active |
| 64 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $494.59 | -1.1% | 6 | 0.07 | 0.0% | 0.0 | -1.3% | 0.0% | -1.08% | — | — | — / — / — | — | active |
| 65 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $494.46 | -1.1% | 106 | 1.18 | 46.2% | 0.97 | -11.2% | -3.06% | 2.01% | — | — | — / — / — | 49.1% (-15%) | active |
| 66 | S120731. Bounce after a 8% drop · 5m | 5 min | $491.80 | -1.6% | 35 | 0.39 | 42.9% | 0.95 | -13.2% | 2.19% | -3.75% | 44.1% | 41.2% | 37.1% / 31.4% / 25.7% | 41.0% (-22%) | active |
| 67 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $490.24 | -1.9% | 5 | 0.06 | 0.0% | 0.0 | -2.7% | -0.03% | -1.92% | — | — | — / — / — | — | active |
| 68 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $488.61 | -2.3% | 35 | 0.39 | 40.0% | 0.93 | -12.9% | 1.57% | -3.79% | 41.2% | 47.1% | 37.1% / 34.3% / 22.9% | 39.0% (-23%) | active |
| 69 | E. Looser breakout, every 5 min | 5 min | $486.18 | -2.8% | 192 | 2.13 | 37.0% | 0.97 | -36.0% | 29.46% | -24.89% | 30.7% | 32.3% | 24.7% / 5.2% / 18.6% | 11.2% (-53%) | active |
| 70 | Q. Momentum burst | 5 min | $484.82 | -3.0% | 312 | 3.47 | 42.0% | 0.97 | -31.9% | 13.18% | -14.33% | 37.9% | 41.1% | 33.7% / 6.7% / 37.8% | 15.9% (-58%) | active |
| 71 | K. Current entries, wide exits | 15 min | $482.45 | -3.5% | 124 | 1.38 | 35.5% | 0.96 | -39.0% | 24.7% | -22.62% | 22.3% | 41.3% | 23.0% / 2.4% / 26.2% | 16.6% (-50%) | active |
| 72 | PF3. Contest rules, futures fees | 15 min | $477.01 | -4.6% | 171 | 1.9 | 36.3% | 0.95 | -36.4% | 24.95% | -23.65% | 31.4% | 39.1% | 26.6% / 4.6% / 22.0% | 13.9% (-50%) | active |
| 73 | MD2. Short: contest rules upside down, down market only | 15 min | $474.89 | -5.0% | 77 | 0.86 | 44.2% | 0.9 | -15.1% | 0.0% | -5.02% | — | — | — / — / — | 37.8% (-21%) | active |
| 74 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $472.28 | -5.5% | 115 | 1.28 | 42.6% | 0.87 | -14.9% | -7.94% | 2.6% | — | — | — / — / — | 33.4% (-22%) | active |
| 75 | A. Current bot | 15 min | $468.83 | -6.2% | 132 | 1.47 | 36.4% | 0.93 | -26.6% | -3.73% | -2.6% | 37.1% | 37.1% | 28.0% / 10.6% / 23.5% | 27.1% (-44%) | active |
| 76 | SC. Short: volume dump | 5 min | $467.09 | -6.6% | 122 | 1.36 | 45.1% | 0.9 | -15.5% | -9.7% | 3.45% | — | — | — / — / — | 35.7% (-30%) | active |
| 77 | B. Current bot, looks every 5 min | 5 min | $466.49 | -6.7% | 188 | 2.09 | 33.0% | 0.94 | -39.7% | 20.29% | -22.44% | 34.4% | 34.9% | 25.3% / 6.3% / 20.5% | 9.0% (-55%) | active |
| 78 | U. Bounce after a drop | 5 min | $465.92 | -6.8% | 166 | 1.84 | 40.4% | 0.93 | -28.5% | -2.54% | -4.39% | 45.1% | 39.0% | 34.3% / 26.5% / 25.3% | 34.1% (-43%) | active |
| 79 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $465.62 | -6.9% | 34 | 0.38 | 29.4% | 0.84 | -19.0% | 3.31% | -9.86% | 40.6% | 40.6% | 38.2% / 32.4% / 23.5% | 29.1% (-31%) | active |
| 80 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $461.78 | -7.6% | 49 | 0.54 | 28.6% | 0.24 | -7.6% | -5.86% | -1.89% | 12.2% | 30.6% | 18.4% / 0.0% / 28.6% | 0.1% (-11%) | active |
| 81 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $460.36 | -7.9% | 25 | 0.28 | 32.0% | 0.67 | -20.2% | 4.64% | -12.01% | 54.2% | 37.5% | 32.0% / 24.0% / 32.0% | 19.8% (-23%) | active |
| 82 | I. Volume spike | 5 min | $458.30 | -8.3% | 61 | 0.68 | 37.7% | 0.85 | -16.5% | 3.62% | -11.54% | 39.0% | 45.8% | 43.5% / 41.9% / 4.8% | 23.4% (-34%) | active |
| 83 | SA. Short: contest rules upside down | 15 min | $453.74 | -9.2% | 166 | 1.84 | 44.6% | 0.88 | -20.3% | -13.24% | 4.6% | — | — | — / — / — | 34.4% (-32%) | active |
| 84 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $440.15 | -12.0% | 89 | 0.99 | 30.3% | 0.84 | -26.9% | -0.29% | -11.71% | 48.3% | 43.7% | 40.4% / 29.2% / 15.7% | 18.0% (-38%) | active |
| 85 | CF2. Short: crowded longs | 15 min | $429.32 | -14.1% | 130 | 1.44 | 46.2% | 0.8 | -29.9% | -15.05% | 1.07% | — | — | — / — / — | 23.1% (-34%) | active |
| 86 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $425.68 | -14.9% | 174 | 1.93 | 46.0% | 0.84 | -31.3% | -21.82% | 8.9% | — | — | — / — / — | 32.5% (-36%) | active |
| 87 | F. Breakout, no filters | 15 min | $425.60 | -14.9% | 188 | 2.09 | 38.8% | 0.84 | -36.6% | 11.27% | -23.51% | 26.3% | 33.3% | 21.1% / 3.7% / 19.5% | 8.6% (-53%) | active |
| 88 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $421.42 | -15.7% | 49 | 0.54 | 34.7% | 0.73 | -35.2% | -1.19% | -14.7% | 27.1% | 35.4% | 18.0% / 2.0% / 28.0% | 14.2% (-47%) | active |
| 89 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $415.90 | -16.8% | 97 | 1.08 | 28.9% | 0.78 | -31.5% | -8.19% | -9.4% | 47.9% | 41.5% | 41.2% / 41.2% / 10.3% | 9.9% (-44%) | active |
| 90 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $393.92 | -21.2% | 35 | 0.39 | 20.0% | 0.28 | -21.2% | -14.13% | -8.25% | 37.1% | 42.9% | 31.4% / 31.4% / 20.0% | 0.0% (-29%) | active |
| 91 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $391.89 | -21.6% | 91 | 1.01 | 28.6% | 0.71 | -34.7% | -14.28% | -8.56% | 48.3% | 39.3% | 39.6% / 36.3% / 14.3% | 6.4% (-48%) | active |
| 92 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $390.93 | -21.8% | 100 | 1.11 | 27.0% | 0.73 | -35.5% | -13.31% | -9.81% | 47.4% | 40.2% | 41.0% / 43.0% / 8.0% | 4.9% (-48%) | active |
| 93 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $386.88 | -22.6% | 30 | 0.33 | 16.7% | 0.19 | -23.4% | -5.7% | -17.95% | 26.7% | 20.0% | 3.3% / 0.0% / 30.0% | 0.0% (-30%) | active |
| 94 | N. Volume spike, tight exits | 5 min | $385.73 | -22.9% | 72 | 0.8 | 40.3% | 0.54 | -25.8% | -5.16% | -18.66% | 57.1% | 34.3% | 42.5% / 45.2% / 4.1% | 0.8% (-40%) | active |
| 95 | SR. Short: random entries (control) | 5 min | $383.06 | -23.4% | 322 | 3.58 | 47.8% | 0.78 | -36.7% | -30.28% | 9.89% | — | — | — / — / — | 16.6% (-45%) | active |
| 96 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $368.59 | -26.3% | 69 | 0.77 | 29.0% | 0.51 | -31.7% | 0.0% | -26.28% | 42.0% | 44.9% | 27.8% / 2.8% / 45.8% | 1.8% (-43%) | active |
| 97 | X. Moving-average cross, any trend | 5 min | $360.41 | -27.9% | 304 | 3.38 | 37.2% | 0.76 | -44.3% | 0.52% | -28.29% | 28.0% | 32.3% | 15.6% / 2.9% / 20.5% | 0.5% (-64%) | active |
| 98 | H. Moving-average cross | 15 min | $360.40 | -27.9% | 166 | 1.84 | 31.3% | 0.71 | -45.1% | -1.75% | -26.64% | 28.7% | 27.4% | 20.2% / 3.0% / 20.8% | 1.7% (-62%) | active |
| 99 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $356.64 | -28.7% | 291 | 3.23 | 41.6% | 0.7 | -39.5% | -33.08% | 6.58% | — | — | — / — / — | 9.4% (-45%) | active |
| 100 | W. Buy the dip, any trend | 5 min | $351.49 | -29.7% | 298 | 3.31 | 38.3% | 0.72 | -44.4% | -3.75% | -26.96% | 25.0% | 30.7% | 19.6% / 0.7% / 19.9% | 0.1% (-63%) | active |
| 101 | L7. Random entries, limit buys (control) | 5 min | $333.90 | -33.2% | 343 | 3.81 | 41.4% | 0.72 | -47.5% | -2.77% | -31.32% | 26.5% | 34.1% | 23.1% / 0.9% / 26.3% | 0.0% (-69%) | active |
| 102 | CF1. Short squeeze: crowded shorts | 15 min | $333.77 | -33.2% | 242 | 2.69 | 39.3% | 0.67 | -47.8% | 1.57% | -34.28% | 33.8% | 33.3% | 18.4% / 0.4% / 24.9% | 0.5% (-62%) | active |
| 103 | SD. Short: falling momentum | 5 min | $329.79 | -34.0% | 265 | 2.94 | 41.9% | 0.69 | -43.0% | -27.5% | -9.03% | — | — | — / — / — | 3.3% (-59%) | active |
| 104 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $324.52 | -35.1% | 188 | 2.09 | 30.3% | 0.7 | -46.9% | -8.54% | -29.04% | 38.9% | 40.5% | 34.2% / 1.1% / 40.5% | 0.2% (-72%) | active |
| 105 | SE. Short: fade a spike | 5 min | $315.79 | -36.8% | 139 | 1.54 | 40.3% | 0.48 | -38.1% | -29.22% | -10.77% | — | — | — / — / — | 0.1% (-53%) | active |
| 106 | Y. Random entries (control) | 5 min | $308.42 | -38.3% | 330 | 3.67 | 38.5% | 0.67 | -49.6% | -10.52% | -31.06% | 26.0% | 30.9% | 22.2% / 0.3% / 26.4% | 0.0% (-71%) | active |
| 107 | G. Buy the dip | 15 min | $292.60 | -41.5% | 151 | 1.68 | 29.8% | 0.48 | -46.0% | -24.48% | -22.51% | 26.8% | 30.2% | 15.0% / 0.0% / 21.6% | 0.0% (-62%) | active |
| 108 | Z. Random entries, quick exits (control) | 5 min | $266.40 | -46.7% | 706 | 7.85 | 25.8% | 0.59 | -48.2% | -44.41% | -4.16% | 29.9% | 24.6% | 19.0% / 0.3% / 17.1% | 0.0% (-72%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 48.0%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 21 | 100.0% | -0.19% / +0.95% | +2.98% / +5.14% | hold 4h | +0.52% / -0.62% | -0.62% | -0.62% / -0.62% / -0.62% |
| N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 29 | 81.8% | +0.15% / +3.07% | +2.67% / +3.47% | target 1R, stop x2 | +0.36% / +3.72% | +0.01% | +2.51% / +3.47% / +3.72% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.03% / +3.98% | +0.04% / +0.91% | target 2R, stop x2 | +2.38% / +4.53% | +1.34% | +2.39% / +4.82% / +4.53% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 32 | 75.0% | +0.57% / +3.00% | +1.47% / +2.04% | target 1R, stop x2 | +1.07% / +1.38% | -0.02% | +2.40% / +3.24% / +1.38% |
| TD2. Short: daily downtrend, new 20-day low | 34 | 72.2% | +0.73% / +3.02% | +1.10% / +2.82% | target 1R, stop x2 | +1.13% / +1.20% | -0.10% | +1.98% / +3.06% / +1.20% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.62% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 21 | 71.4% | +0.72% / +5.28% | -0.34% / +3.06% | target 1.5R, stop x2 | +0.44% / +6.89% | +0.57% | +2.73% / +2.73% / +6.89% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 34 | 68.8% | +0.10% / +3.07% | -0.00% / +4.21% | target 2R, stop x1.5 | +0.80% / +3.41% | +0.14% | +4.05% / +3.41% / +3.14% |
| N120915. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 68.4% | +0.10% / +3.07% | -0.77% / +4.21% | target 1.5R, stop x2 | +0.34% / +3.14% | +0.14% | +3.12% / +1.61% / +3.14% |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 102 | 67.6% | +0.47% / +2.92% | +0.18% / +1.36% | target 1R, stop x1.5 | +0.80% / +2.53% | -0.15% | +2.35% / +2.53% / +5.63% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 49 | 66.7% | +2.05% / -0.03% | +0.90% / -0.19% | hold 12h | +2.58% / +0.16% | -0.24% | +0.16% / +0.20% / +0.20% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | 66.1% | +0.32% / +3.25% | +0.52% / +1.83% | target 1.5R | +0.84% / +2.07% | +0.16% | +2.07% / +2.00% / +3.08% |
| K120902. Short: big-swing signs: day of the week (0 = Monday, UTC) 3  | 45 | 65.8% | +1.34% / +0.05% | -0.48% / +2.67% | target 2R, 12h, stop x1.5 | +1.00% / -0.71% | -1.03% | +0.04% / -0.71% / -1.14% |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | 65.1% | -0.44% / +1.53% | -0.70% / +2.46% | target 1.5R, stop x1.5 | +0.82% / +2.15% | +0.78% | +1.74% / +2.15% / +1.76% |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | 65.1% | -0.44% / +1.53% | -0.73% / +2.49% | target 1R, stop x2 | +0.54% / +1.79% | +0.78% | +0.57% / +1.27% / +1.79% |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | 65.0% | +0.32% / +3.48% | +0.47% / +1.42% | target 2R | +0.79% / +2.37% | +0.19% | +2.37% / +2.94% / +2.83% |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 78 | 64.7% | -0.54% / +3.61% | +0.05% / +1.77% | target 1.5R, stop x1.5 | +0.81% / +2.94% | +0.52% | +2.02% / +2.94% / +2.47% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 115 | 64.6% | +0.17% / +3.30% | -0.19% / +0.05% | target 2R | +0.56% / +2.44% | +0.13% | +2.44% / +3.34% / +3.25% |
| D120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 98 | 64.3% | +0.83% / +2.62% | +0.04% / +1.17% | target 3R | +0.87% / +2.92% | -0.23% | +2.92% / +2.22% / +2.57% |
| D120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 106 | 64.2% | -0.23% / +2.70% | +0.01% / -0.04% | target 1.5R, stop x1.5 | +0.84% / +3.02% | +0.45% | +1.81% / +3.02% / +2.89% |
| Z. Random entries, quick exits (control) | 706 | 51.3% | +0.37% / — | -0.43% / — | hold 24h, stop x2 | -0.16% / — | — | — / — / — |
| A. Current bot | 132 | 47.9% | +0.46% / — | -0.26% / — | target 3R, stop x2 | -0.11% / — | — | — / — / — |
| Y. Random entries (control) | 333 | 44.8% | +0.56% / -1.49% | -0.45% / -1.43% | hold 24h, stop x1.5 | +0.05% / -1.88% | -0.67% | -1.58% / -1.88% / -1.93% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 21 | +7.80% | +4.64% | 59.5% | 9.5% | 4.8% | 0.0% | 89.7 |
| N120905. Contest rules, up market only · sweep: stop x0.75 | 68 | +5.85% | +1.37% | 23.8% | 11.8% | 2.9% | 6.9% | 5.6 |
| MD1. Contest rules, up market only | 68 | +5.85% | +1.36% | 23.6% | 11.8% | 2.9% | 6.9% | 5.6 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 83 | +4.48% | +1.67% | 38.3% | 10.8% | 3.6% | 10.0% | 16.0 |
| N120908. Contest rules, up market only · sweep: time limit x2 | 56 | +6.33% | +1.41% | 23.4% | 12.5% | 3.6% | 11.5% | 6.8 |
| N120909. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | +4.35% | +1.49% | 35.2% | 11.9% | 4.8% | 16.0% | 15.9 |
| N120913. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 38 | +10.43% | +2.95% | 29.3% | 23.7% | 10.5% | 0.0% | 31.5 |
| N120906. Contest rules, up market only · sweep: stop x1.5 | 65 | +5.53% | +1.14% | 21.1% | 12.3% | 4.6% | 3.6% | 6.7 |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 34 | +11.35% | +3.28% | 30.1% | 26.5% | 14.7% | 5.9% | 37.1 |
| N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 27 | +13.27% | +4.40% | 33.2% | 22.2% | 7.4% | 6.7% | 37.1 |
| N120911. Short: early signs of a drop: S&P 500 over the last hour (ma | 101 | +3.91% | +1.17% | 32.3% | 7.9% | 2.0% | 1.7% | 8.8 |
| H120903. Volume spike +2.0% on 5.0x volume · 5m · London, US morning  | 43 | +6.46% | +1.75% | 28.6% | 23.3% | 4.7% | 13.6% | 3.1 |
| TD2. Short: daily downtrend, new 20-day low | 34 | +10.94% | +3.03% | 27.7% | 17.6% | 8.8% | 0.0% | 32.0 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | +5.30% | +1.83% | 34.6% | 12.5% | 9.4% | 18.2% | 17.7 |
| N120901. Contest rules, up market only · sweep: breakout_lookback 20  | 69 | +5.25% | +0.88% | 18.0% | 11.6% | 2.9% | 3.7% | 4.8 |
| N120903. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 76 | +5.13% | +0.83% | 16.7% | 13.2% | 1.3% | 9.1% | 5.5 |
| H120902. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | +5.11% | +1.81% | 35.4% | 9.3% | 7.0% | 13.0% | 10.7 |
| R120801. Volume spike (5x), futures fees · up/chop market only | 35 | +6.83% | +1.86% | 30.5% | 25.7% | 2.9% | 15.8% | 4.8 |
| N120915. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | +10.60% | +2.70% | 26.6% | 27.0% | 16.2% | 0.0% | 31.5 |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 32 | +10.95% | +2.85% | 26.0% | 21.9% | 9.4% | 5.9% | 28.1 |
| A. Current bot | 132 | +4.83% | +0.24% | 9.5% | 16.7% | 5.3% | 12.5% | 5.5 |
| Y. Random entries (control) | 330 | +3.00% | -0.44% | -9.7% | 12.7% | 3.6% | 12.6% | 6.8 |
| Z. Random entries, quick exits (control) | 706 | +1.52% | -0.06% | 3.1% | 1.0% | 0.0% | 0.5% | 1.8 |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| MD1 | +29.8% | 100% of 8 | yes | breakout_lookback 20 -> 27: +36.4% |
| X120901 | +28.7% | 100% of 4 | yes | time limit x2: +36.7% |
| N120805 | +23.0% | 100% of 3 | yes | stop x0.75: +23.2% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120901 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H120902 | N120816 | US morning (8 AM-12 PM ET) | $+43.68 / $+85.24 | no |
| H120903 | S120708 | London (2-8 AM ET), US morning (8 AM-12 PM ET) | $-33.23 / $-12.02 | no |
| H120904 | M | Asia (7 PM-2 AM ET) | $-17.64 / $-47.48 | yes |
| R120901 | X120901 | market: up or chop | $+0.00 / $+103.63 | no |
| R120902 | N120816 | market: chop | $+0.00 / $+85.24 | no |
| R120903 | S120708 | market: up | $+0.00 / $-12.02 | yes |
| R120904 | M | market: up | $+0.00 / $-47.48 | yes |
