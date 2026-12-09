# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-10 to 2026-12-09) on 40 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 70 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | H120903. Volume spike +2.4% on 3.2x volume · 5m · London, US morning, US afternoon only | 5 min | $672.91 | +34.6% | 69 | 0.77 | 40.6% | 1.45 | -20.8% | 57.15% | -14.36% | 33.3% | 43.9% | 48.6% / 28.6% / 14.3% | 80.5% (-20%) | retired |
| 2 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $652.35 | +30.5% | 82 | 0.91 | 61.0% | 1.6 | -14.7% | 4.07% | 25.37% | — | — | — / — / — | 97.3% (+7%) | active |
| 3 | U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs last 30 under 0.50x and S&P 500 today +0.6% or more · 15m | 15 min | $650.80 | +30.2% | 21 | 0.23 | 76.2% | 3.11 | -9.4% | 6.91% | 21.75% | — | — | — / — / — | 99.1% (+10%) | new idea (not added) |
| 4 | K120902. Short: big-swing signs: Nasdaq 100 today +0.5% to +0.9% and Coinbase stock today -0.4% to +3.6% · 5m | 5 min | $648.15 | +29.6% | 12 | 0.13 | 91.7% | 9.66 | -4.7% | 19.01% | 8.92% | — | — | — / — / — | — | new idea (not added) |
| 5 | N120909. Contest rules, up market only · sweep: stop x0.75 | 15 min | $633.96 | +26.8% | 70 | 0.78 | 41.4% | 1.52 | -12.4% | 26.79% | 0.0% | 40.0% | 35.7% | 27.1% / 10.0% / 24.3% | 85.7% (-10%) | retired |
| 6 | MD1. Contest rules, up market only | 15 min | $632.10 | +26.4% | 70 | 0.78 | 41.4% | 1.51 | -12.4% | 26.42% | 0.0% | 40.0% | 35.7% | 27.1% / 10.0% / 24.3% | 85.4% (-10%) | active |
| 7 | N120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $625.07 | +25.0% | 83 | 0.92 | 60.2% | 1.49 | -15.2% | 3.34% | 20.97% | — | — | — / — / — | 95.6% (+1%) | retired |
| 8 | N120913. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 15 min | $616.13 | +23.2% | 38 | 0.42 | 47.4% | 1.81 | -11.9% | -2.13% | 25.91% | — | — | — / — / — | 95.2% (+0%) | retired |
| 9 | N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 15 min | $615.41 | +23.1% | 27 | 0.3 | 55.6% | 2.03 | -13.5% | -2.13% | 25.77% | — | — | — / — / — | 94.5% (-0%) | retired |
| 10 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $615.11 | +23.0% | 34 | 0.38 | 50.0% | 1.8 | -12.8% | -2.13% | 25.7% | — | — | — / — / — | 93.7% (-2%) | active |
| 11 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $609.14 | +21.8% | 63 | 0.7 | 52.4% | 1.48 | -20.0% | -8.02% | 32.45% | — | — | — / — / — | 93.4% (-2%) | active |
| 12 | N120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $605.09 | +21.0% | 101 | 1.12 | 58.4% | 1.39 | -12.6% | 0.07% | 20.93% | — | — | — / — / — | 93.3% (-3%) | retired |
| 13 | N120912. Contest rules, up market only · sweep: time limit x2 | 15 min | $602.21 | +20.4% | 57 | 0.63 | 43.9% | 1.43 | -11.6% | 20.44% | 0.0% | 38.6% | 33.3% | 33.3% / 8.8% / 24.6% | 83.4% (-11%) | retired |
| 14 | N120910. Contest rules, up market only · sweep: stop x1.5 | 15 min | $599.76 | +19.9% | 67 | 0.74 | 41.8% | 1.4 | -12.8% | 19.95% | 0.0% | 40.3% | 28.4% | 28.4% / 6.0% / 22.4% | 82.7% (-12%) | retired |
| 15 | TD2. Short: daily downtrend, new 20-day low | 15 min | $598.68 | +19.7% | 34 | 0.38 | 52.9% | 1.62 | -12.8% | 1.33% | 18.16% | — | — | — / — / — | 90.1% (-5%) | active |
| 16 | H120904. Volume spike +2.0% on 5.0x volume · 5m · London, US morning only | 5 min | $598.49 | +19.7% | 43 | 0.48 | 51.2% | 1.84 | -10.3% | 23.13% | -2.78% | 33.3% | 42.9% | 51.2% / 16.3% / 18.6% | 90.4% (-5%) | retired |
| 17 | H120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $585.50 | +17.1% | 43 | 0.48 | 53.5% | 1.53 | -10.8% | 3.17% | 13.5% | — | — | — / — / — | 91.1% (-4%) | retired |
| 18 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $585.46 | +17.1% | 35 | 0.39 | 54.3% | 1.87 | -7.2% | 19.28% | -1.84% | 42.9% | 45.7% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 19 | K120901. Short: big-swing signs: yesterday's close vs the 20-day low +36.5% or more and Bitcoin vs its 50-day ave · 15m | 15 min | $585.18 | +17.0% | 5 | 0.06 | 60.0% | 6.52 | -9.3% | 0.0% | 17.04% | — | — | — / — / — | — | new idea (not added) |
| 20 | N120915. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $585.14 | +17.0% | 37 | 0.41 | 45.9% | 1.52 | -13.0% | -2.21% | 19.67% | — | — | — / — / — | 88.3% (-7%) | retired |
| 21 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $584.42 | +16.9% | 88 | 0.98 | 38.6% | 1.2 | -21.1% | 38.43% | -15.57% | 32.9% | 45.9% | 43.8% / 31.5% / 15.7% | 58.3% (-35%) | active |
| 22 | PF1. Volume spike (5x), futures fees | 5 min | $582.76 | +16.6% | 58 | 0.64 | 46.6% | 1.51 | -8.4% | 19.28% | -2.29% | 36.8% | 45.6% | 49.2% / 20.3% / 13.6% | 83.7% (-8%) | active |
| 23 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $582.76 | +16.6% | 58 | 0.64 | 46.6% | 1.51 | -8.4% | 19.28% | -2.29% | 36.8% | 45.6% | 49.2% / 20.3% / 13.6% | 83.7% (-8%) | active |
| 24 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $581.92 | +16.4% | 55 | 0.61 | 47.3% | 1.38 | -23.3% | -17.0% | 40.22% | — | — | — / — / — | 86.8% (-8%) | active |
| 25 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $581.76 | +16.4% | 32 | 0.36 | 53.1% | 1.51 | -12.9% | 1.33% | 14.82% | — | — | — / — / — | 84.7% (-10%) | active |
| 26 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $581.09 | +16.2% | 58 | 0.64 | 46.6% | 1.48 | -9.4% | 18.25% | -1.72% | 42.1% | 43.9% | 49.2% / 22.0% / 13.6% | 83.7% (-8%) | active |
| 27 | M. Big breakouts | 5 min | $577.86 | +15.6% | 47 | 0.52 | 40.4% | 1.37 | -17.6% | 31.74% | -12.27% | 25.5% | 36.2% | 27.7% / 10.6% / 8.5% | 73.7% (-18%) | active |
| 28 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $576.71 | +15.3% | 29 | 0.32 | 48.3% | 1.7 | -6.3% | 14.54% | 0.7% | 44.8% | 44.8% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 29 | N120907. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $573.72 | +14.7% | 78 | 0.87 | 42.3% | 1.27 | -10.1% | 14.74% | 0.0% | 39.7% | 33.3% | 29.5% / 14.1% / 20.5% | 75.4% (-16%) | retired |
| 30 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $573.55 | +14.7% | 55 | 0.61 | 40.0% | 1.34 | -7.7% | 13.1% | 1.42% | 44.4% | 35.2% | 50.0% / 25.0% / 16.1% | 80.7% (-11%) | active |
| 31 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $573.38 | +14.7% | 76 | 0.84 | 47.4% | 1.3 | -20.7% | -5.56% | 21.43% | — | — | — / — / — | 85.6% (-10%) | active |
| 32 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $568.37 | +13.7% | 30 | 0.33 | 50.0% | 1.69 | -6.2% | 14.31% | -0.56% | 40.0% | 33.3% | 56.7% / 23.3% / 10.0% | 85.5% (-6%) | active |
| 33 | N120905. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $566.91 | +13.4% | 72 | 0.8 | 37.5% | 1.24 | -13.9% | 13.38% | 0.0% | 34.7% | 38.9% | 23.6% / 8.3% / 29.2% | 72.7% (-16%) | retired |
| 34 | N120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $565.78 | +13.2% | 76 | 0.84 | 56.6% | 1.24 | -23.7% | -4.32% | 18.26% | — | — | — / — / — | 84.2% (-15%) | retired |
| 35 | S120908. Volume spike +5.7% on 1.7x volume · 15m | 15 min | $565.21 | +13.0% | 12 | 0.13 | 58.3% | 2.16 | -8.2% | 17.92% | -4.14% | 16.7% | 41.7% | 66.7% / 33.3% / 0.0% | — | new idea (not added) |
| 36 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $559.13 | +11.8% | 51 | 0.57 | 45.1% | 1.34 | -9.5% | 15.03% | -2.78% | 42.0% | 34.0% | 51.9% / 17.3% / 13.5% | 75.7% (-11%) | active |
| 37 | D120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $557.98 | +11.6% | 97 | 1.08 | 54.6% | 1.21 | -13.5% | -1.88% | 13.73% | — | — | — / — / — | 80.3% (-11%) | new idea (not added) |
| 38 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $551.43 | +10.3% | 47 | 0.52 | 40.4% | 1.26 | -8.6% | 14.54% | -3.72% | 37.0% | 45.7% | 60.4% / 20.8% / 6.2% | 71.2% (-12%) | active |
| 39 | R120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · up/chop market only | 5 min | $548.08 | +9.6% | 43 | 0.48 | 58.1% | 1.34 | -14.7% | 4.07% | 5.33% | — | — | — / — / — | 81.8% (-8%) | retired |
| 40 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $544.22 | +8.8% | 40 | 0.44 | 42.5% | 1.26 | -10.8% | 0.0% | 8.84% | — | — | — / — / — | 77.5% (-12%) | active |
| 41 | H120901. Contest rules, up market only · Asia, London, US evening only | 15 min | $541.96 | +8.4% | 62 | 0.69 | 40.3% | 1.2 | -8.5% | 8.39% | 0.0% | 29.0% | 40.3% | 27.4% / 4.8% / 27.4% | 67.1% (-17%) | retired |
| 42 | R120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $541.83 | +8.4% | 18 | 0.2 | 55.6% | 1.6 | -7.5% | 0.17% | 8.18% | — | — | — / — / — | — | retired |
| 43 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $540.50 | +8.1% | 48 | 0.53 | 41.7% | 1.25 | -14.1% | 19.0% | -9.16% | 48.9% | 40.4% | 40.8% / 14.3% / 26.5% | 66.5% (-16%) | active |
| 44 | S120903. Short: Momentum +2.4% in 6 candles · 5m · down market | 5 min | $537.17 | +7.4% | 56 | 0.62 | 44.6% | 1.18 | -10.7% | 0.0% | 7.43% | — | — | — / — / — | 71.1% (-15%) | new idea (not added) |
| 45 | S120823. Bounce after a 7% drop · 5m | 5 min | $536.40 | +7.3% | 25 | 0.28 | 48.0% | 1.28 | -13.2% | 17.98% | -9.07% | 36.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.3% (-17%) | active |
| 46 | S120902. Short: Follow stocks: Nasdaq +0.4% today · 5m | 5 min | $534.50 | +6.9% | 64 | 0.71 | 54.7% | 1.21 | -10.7% | 2.78% | 4.01% | — | — | — / — / — | 68.9% (-15%) | new idea (not added) |
| 47 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $528.51 | +5.7% | 44 | 0.49 | 40.9% | 1.13 | -13.8% | 7.81% | -1.96% | — | — | — / — / — | 59.0% (-20%) | active |
| 48 | Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $527.56 | +5.5% | 42 | 0.47 | 61.9% | 1.33 | -6.5% | 2.07% | 3.37% | — | — | — / — / — | 77.8% (-6%) | new idea (not added) |
| 49 | N120911. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $524.38 | +4.9% | 99 | 1.1 | 38.4% | 1.09 | -15.3% | 4.88% | 0.0% | 38.4% | 29.3% | 26.3% / 6.1% / 25.3% | 58.8% (-24%) | retired |
| 50 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $523.57 | +4.7% | 67 | 0.74 | 40.3% | 1.1 | -22.2% | -7.82% | 13.6% | — | — | — / — / — | 69.7% (-18%) | active |
| 51 | S120934. Bounce after a 7% drop, limit buys · 15m | 15 min | $522.36 | +4.5% | 25 | 0.28 | 56.0% | 1.05 | -18.2% | -8.86% | 14.63% | 37.5% | 33.3% | 34.6% / 3.8% / 30.8% | 58.6% (-26%) | new idea (not added) |
| 52 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $520.96 | +4.2% | 67 | 0.74 | 40.3% | 1.09 | -22.9% | -8.45% | 13.81% | — | — | — / — / — | 69.0% (-18%) | active |
| 53 | S120921. Short: Follow stocks: Nasdaq +0.9% today · 15m · down market | 15 min | $519.20 | +3.8% | 9 | 0.1 | 55.6% | 2.71 | -3.6% | 0.0% | 3.84% | — | — | — / — / — | — | new idea (not added) |
| 54 | TD1. Daily trend: new 20-day high | 15 min | $514.12 | +2.8% | 18 | 0.2 | 33.3% | 1.1 | -20.6% | 2.82% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 55 | N120908. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $509.38 | +1.9% | 73 | 0.81 | 38.4% | 1.04 | -10.1% | 1.88% | 0.0% | 43.8% | 31.5% | 24.7% / 15.1% / 28.8% | 50.3% (-25%) | retired |
| 56 | LA. Contest bot rules, limit buys | 15 min | $506.26 | +1.2% | 160 | 1.78 | 37.5% | 1.01 | -33.4% | 30.6% | -22.47% | 29.7% | 39.2% | 25.9% / 3.1% / 19.1% | 25.0% (-44%) | active |
| 57 | SK3. Short: stocks falling, coin turning down | 5 min | $505.11 | +1.0% | 37 | 0.41 | 40.5% | 1.05 | -12.6% | -5.35% | 6.73% | — | — | — / — / — | 52.6% (-15%) | active |
| 58 | L. Current bot, only when Bitcoin is trending up | 15 min | $504.14 | +0.8% | 74 | 0.82 | 32.4% | 1.01 | -27.4% | 11.73% | -9.76% | 24.3% | 45.9% | 24.3% / 12.2% / 20.3% | 36.3% (-30%) | active |
| 59 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 60 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $498.12 | -0.4% | 35 | 0.39 | 28.6% | 0.99 | -15.7% | 7.52% | -7.34% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 61 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $494.89 | -1.0% | 148 | 1.64 | 40.5% | 0.99 | -33.7% | 28.13% | -22.75% | 40.1% | 36.7% | 34.7% / 3.3% / 26.0% | 21.1% (-49%) | active |
| 62 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $494.46 | -1.1% | 106 | 1.18 | 46.2% | 0.97 | -11.2% | -3.06% | 2.01% | — | — | — / — / — | 49.1% (-15%) | active |
| 63 | S120731. Bounce after a 8% drop · 5m | 5 min | $491.80 | -1.6% | 35 | 0.39 | 42.9% | 0.95 | -13.2% | 2.19% | -3.75% | 44.1% | 41.2% | 37.1% / 31.4% / 25.7% | 41.0% (-22%) | active |
| 64 | D. Looser breakout | 15 min | $490.66 | -1.9% | 179 | 1.99 | 38.5% | 0.95 | -31.0% | 20.46% | -18.54% | 28.2% | 36.7% | 27.8% / 3.3% / 18.9% | 18.2% (-48%) | active |
| 65 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $488.61 | -2.3% | 35 | 0.39 | 40.0% | 0.93 | -12.9% | 1.57% | -3.79% | 41.2% | 47.1% | 37.1% / 34.3% / 22.9% | 39.0% (-23%) | active |
| 66 | MD2. Short: contest rules upside down, down market only | 15 min | $483.63 | -3.3% | 76 | 0.84 | 44.7% | 0.93 | -15.1% | 0.0% | -3.27% | — | — | — / — / — | 42.4% (-20%) | active |
| 67 | G2. Grok: bounce after an 8% drop, 2.5x target, Alpaca fees | 5 min | $479.94 | -4.0% | 33 | 0.37 | 30.3% | 0.87 | -19.0% | 3.31% | -7.09% | 40.6% | 40.6% | 38.2% / 32.4% / 23.5% | 31.4% (-29%) | active |
| 68 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $479.94 | -4.0% | 33 | 0.37 | 30.3% | 0.87 | -19.0% | 3.31% | -7.09% | 40.6% | 40.6% | 38.2% / 32.4% / 23.5% | 31.4% (-29%) | active |
| 69 | Q. Momentum burst | 5 min | $470.60 | -5.9% | 313 | 3.48 | 41.9% | 0.96 | -31.9% | 10.95% | -15.17% | 37.9% | 41.2% | 33.3% / 6.7% / 38.1% | 14.3% (-58%) | active |
| 70 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $469.57 | -6.1% | 114 | 1.27 | 42.1% | 0.84 | -14.9% | -7.94% | 2.01% | — | — | — / — / — | 27.0% (-23%) | active |
| 71 | SC. Short: volume dump | 5 min | $467.48 | -6.5% | 123 | 1.37 | 45.5% | 0.9 | -15.4% | -9.62% | 3.44% | — | — | — / — / — | 36.7% (-29%) | active |
| 72 | U. Bounce after a drop | 5 min | $467.07 | -6.6% | 165 | 1.83 | 40.0% | 0.93 | -28.5% | -2.54% | -4.15% | 45.4% | 38.7% | 34.3% / 26.5% / 25.3% | 32.4% (-43%) | active |
| 73 | K. Current entries, wide exits | 15 min | $466.97 | -6.6% | 124 | 1.38 | 34.7% | 0.94 | -39.0% | 23.44% | -24.34% | 23.0% | 40.2% | 21.4% / 2.4% / 27.0% | 18.8% (-52%) | active |
| 74 | E. Looser breakout, every 5 min | 5 min | $465.78 | -6.8% | 193 | 2.14 | 36.8% | 0.94 | -35.3% | 24.75% | -25.33% | 30.4% | 32.5% | 24.7% / 5.2% / 19.1% | 12.0% (-53%) | active |
| 75 | I. Volume spike | 5 min | $464.71 | -7.1% | 60 | 0.67 | 38.3% | 0.87 | -15.8% | 3.62% | -10.31% | 39.0% | 45.8% | 44.3% / 41.0% / 4.9% | 27.9% (-33%) | active |
| 76 | A. Current bot | 15 min | $463.88 | -7.2% | 133 | 1.48 | 36.1% | 0.92 | -26.6% | -3.56% | -3.8% | 36.8% | 36.8% | 27.8% / 10.5% / 23.3% | 23.5% (-45%) | active |
| 77 | PF3. Contest rules, futures fees | 15 min | $463.15 | -7.4% | 171 | 1.9 | 36.3% | 0.93 | -36.2% | 23.32% | -24.89% | 31.4% | 39.1% | 26.0% / 4.6% / 22.0% | 11.3% (-51%) | active |
| 78 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $460.36 | -7.9% | 25 | 0.28 | 32.0% | 0.67 | -20.2% | 4.64% | -12.01% | 54.2% | 37.5% | 32.0% / 24.0% / 32.0% | 19.8% (-23%) | active |
| 79 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $449.19 | -10.2% | 88 | 0.98 | 30.7% | 0.85 | -26.9% | -0.29% | -9.9% | 48.8% | 43.0% | 40.4% / 29.2% / 15.7% | 19.3% (-38%) | active |
| 80 | SA. Short: contest rules upside down | 15 min | $445.61 | -10.9% | 166 | 1.84 | 44.0% | 0.85 | -20.8% | -16.85% | 7.18% | — | — | — / — / — | 30.8% (-33%) | active |
| 81 | B. Current bot, looks every 5 min | 5 min | $445.52 | -10.9% | 190 | 2.11 | 32.6% | 0.91 | -39.2% | 15.78% | -23.04% | 34.6% | 35.1% | 25.1% / 5.8% / 21.5% | 7.1% (-56%) | active |
| 82 | CF2. Short: crowded longs | 15 min | $434.53 | -13.1% | 131 | 1.46 | 46.6% | 0.81 | -29.8% | -14.01% | 1.07% | — | — | — / — / — | 25.5% (-34%) | active |
| 83 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $433.83 | -13.2% | 173 | 1.92 | 46.2% | 0.85 | -31.7% | -23.05% | 12.75% | — | — | — / — / — | 34.6% (-36%) | active |
| 84 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $427.88 | -14.4% | 95 | 1.06 | 28.4% | 0.79 | -31.5% | -8.19% | -6.79% | 48.4% | 40.9% | 41.2% / 41.2% / 10.3% | 11.3% (-44%) | active |
| 85 | SR. Short: random entries (control) | 5 min | $417.89 | -16.4% | 323 | 3.59 | 49.2% | 0.85 | -32.4% | -26.36% | 13.5% | — | — | — / — / — | 29.3% (-38%) | active |
| 86 | F. Breakout, no filters | 15 min | $408.69 | -18.3% | 188 | 2.09 | 38.3% | 0.81 | -36.9% | 9.88% | -25.61% | 26.3% | 32.8% | 20.6% / 3.7% / 19.6% | 7.0% (-55%) | active |
| 87 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $401.38 | -19.7% | 98 | 1.09 | 26.5% | 0.73 | -35.5% | -13.31% | -7.4% | 47.9% | 39.6% | 41.0% / 43.0% / 8.0% | 4.7% (-47%) | active |
| 88 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $401.38 | -19.7% | 98 | 1.09 | 26.5% | 0.73 | -35.5% | -13.31% | -7.4% | 47.9% | 39.6% | 41.0% / 43.0% / 8.0% | 4.7% (-47%) | active |
| 89 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $399.45 | -20.1% | 89 | 0.99 | 27.0% | 0.67 | -34.7% | -14.28% | -6.8% | 48.3% | 39.3% | 39.6% / 36.3% / 14.3% | 2.8% (-50%) | active |
| 90 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $393.92 | -21.2% | 35 | 0.39 | 20.0% | 0.28 | -21.2% | -14.13% | -8.25% | 37.1% | 42.9% | 31.4% / 31.4% / 20.0% | 0.0% (-29%) | active |
| 91 | N. Volume spike, tight exits | 5 min | $391.70 | -21.7% | 71 | 0.79 | 40.8% | 0.55 | -24.2% | -5.16% | -17.4% | 57.1% | 34.3% | 43.1% / 44.4% / 4.2% | 1.1% (-39%) | active |
| 92 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $386.88 | -22.6% | 30 | 0.33 | 16.7% | 0.19 | -23.4% | -5.7% | -17.95% | 26.7% | 20.0% | 3.3% / 0.0% / 30.0% | 0.0% (-30%) | active |
| 93 | SK2. Follow stocks, futures fees | 5 min | $386.88 | -22.6% | 30 | 0.33 | 16.7% | 0.19 | -23.4% | -5.7% | -17.95% | 26.7% | 20.0% | 3.3% / 0.0% / 30.0% | 0.0% (-30%) | active |
| 94 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $378.86 | -24.2% | 46 | 0.51 | 37.0% | 0.55 | -35.6% | -7.44% | -18.14% | 22.2% | 33.3% | 13.0% / 2.2% / 28.3% | 2.0% (-43%) | active |
| 95 | X. Moving-average cross, any trend | 5 min | $366.26 | -26.8% | 305 | 3.39 | 36.7% | 0.76 | -44.0% | 2.61% | -28.61% | 29.1% | 32.1% | 15.3% / 2.9% / 20.5% | 0.4% (-66%) | active |
| 96 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $362.78 | -27.4% | 69 | 0.77 | 29.0% | 0.51 | -31.7% | 0.0% | -27.44% | 42.0% | 44.9% | 27.8% / 2.8% / 45.8% | 1.8% (-43%) | active |
| 97 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $349.39 | -30.1% | 295 | 3.28 | 41.4% | 0.68 | -40.7% | -35.17% | 7.79% | — | — | — / — / — | 7.9% (-48%) | active |
| 98 | H. Moving-average cross | 15 min | $348.23 | -30.4% | 167 | 1.86 | 30.5% | 0.67 | -45.1% | -4.46% | -27.11% | 29.1% | 27.9% | 19.5% / 3.0% / 21.9% | 0.6% (-65%) | active |
| 99 | W. Buy the dip, any trend | 5 min | $330.57 | -33.9% | 299 | 3.32 | 37.8% | 0.68 | -44.7% | -8.11% | -28.05% | 24.8% | 31.2% | 19.9% / 0.7% / 19.3% | 0.1% (-64%) | active |
| 100 | CF1. Short squeeze: crowded shorts | 15 min | $326.18 | -34.8% | 241 | 2.68 | 39.0% | 0.66 | -47.8% | 2.37% | -36.27% | 34.0% | 33.2% | 18.0% / 0.4% / 25.0% | 0.0% (-62%) | active |
| 101 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $321.16 | -35.8% | 185 | 2.06 | 30.3% | 0.68 | -46.6% | -8.95% | -29.45% | 39.1% | 40.2% | 34.2% / 1.1% / 40.6% | 0.1% (-72%) | active |
| 102 | SD. Short: falling momentum | 5 min | $315.16 | -37.0% | 266 | 2.96 | 41.4% | 0.66 | -43.3% | -30.82% | -8.89% | — | — | — / — / — | 1.8% (-61%) | active |
| 103 | SE. Short: fade a spike | 5 min | $314.88 | -37.0% | 139 | 1.54 | 40.3% | 0.47 | -38.2% | -29.41% | -10.78% | — | — | — / — / — | 0.1% (-53%) | active |
| 104 | L7. Random entries, limit buys (control) | 5 min | $313.40 | -37.3% | 343 | 3.81 | 40.8% | 0.69 | -47.9% | -5.94% | -33.36% | 26.1% | 33.1% | 21.4% / 0.9% / 26.3% | 0.0% (-72%) | active |
| 105 | J. Current entries, tight exits | 15 min | $308.27 | -38.4% | 334 | 3.71 | 35.0% | 0.66 | -38.7% | -15.69% | -26.88% | 33.1% | 31.0% | 22.9% / 4.2% / 22.9% | 0.0% (-68%) | active |
| 106 | Y. Random entries (control) | 5 min | $294.67 | -41.1% | 332 | 3.69 | 38.0% | 0.64 | -49.6% | -12.69% | -32.5% | 26.4% | 29.7% | 20.6% / 0.3% / 26.6% | 0.0% (-73%) | active |
| 107 | G. Buy the dip | 15 min | $282.49 | -43.5% | 152 | 1.69 | 29.6% | 0.47 | -46.0% | -25.67% | -23.99% | 26.7% | 30.7% | 15.7% / 0.0% / 21.6% | 0.0% (-63%) | active |
| 108 | P. Fast breakout, no filters, every 5 min | 5 min | $261.73 | -47.6% | 694 | 7.71 | 26.5% | 0.58 | -47.8% | -41.54% | -10.46% | 27.5% | 27.7% | 22.0% / 1.7% / 18.7% | 0.0% (-73%) | active |
| 109 | Z. Random entries, quick exits (control) | 5 min | $255.73 | -48.9% | 687 | 7.63 | 25.5% | 0.56 | -49.0% | -46.29% | -4.78% | 30.1% | 24.3% | 18.9% / 0.3% / 17.3% | 0.0% (-73%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 46.9%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 21 | 100.0% | -0.19% / +0.88% | +2.98% / +5.05% | hold 4h | +0.52% / -0.62% | -0.62% | -0.62% / -0.62% / -0.62% |
| N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 29 | 81.8% | -0.03% / +3.04% | +1.67% / +4.34% | target 1R, stop x2 | +0.21% / +3.63% | +0.04% | +2.50% / +3.40% / +3.63% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 32 | 75.0% | +0.65% / +2.79% | +1.04% / +2.38% | target 1R, stop x2 | +1.11% / +1.32% | -0.07% | +2.29% / +3.08% / +1.32% |
| TD2. Short: daily downtrend, new 20-day low | 34 | 72.2% | +0.81% / +2.82% | +0.67% / +3.10% | target 1R, stop x2 | +1.17% / +1.16% | -0.15% | +1.89% / +2.92% / +1.16% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.62% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 34 | 68.8% | +0.10% / +3.07% | -0.00% / +4.21% | target 2R, stop x1.5 | +0.79% / +3.41% | +0.14% | +4.05% / +3.41% / +3.14% |
| N120915. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 68.4% | +0.10% / +3.07% | -0.77% / +4.21% | target 1.5R, stop x2 | +0.34% / +3.14% | +0.14% | +3.12% / +1.61% / +3.14% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 48 | 68.3% | +2.17% / +0.16% | +1.07% / -0.21% | hold 12h | +2.62% / +0.44% | +0.01% | +0.44% / +0.76% / +0.46% |
| N120903. Short: early signs of a drop: S&P 500 over the last hour (ma | 102 | 67.6% | +0.47% / +3.03% | +0.18% / +1.36% | target 1R, stop x1.5 | +0.79% / +2.69% | -0.15% | +2.46% / +2.69% / +5.77% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | 66.1% | +0.32% / +3.40% | +0.52% / +2.03% | target 1.5R | +0.84% / +2.22% | +0.16% | +2.22% / +2.21% / +3.25% |
| Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 44 | 65.2% | +0.91% / +3.36% | +0.20% / +1.09% | target 1R, stop x1.5 | +1.35% / +2.24% | -0.54% | +1.70% / +2.24% / +2.93% |
| T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser | 52 | 65.1% | +2.07% / +0.70% | +1.14% / -0.07% | hold 12h | +2.13% / +0.46% | -0.00% | +0.46% / +0.25% / +0.52% |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | 65.1% | -0.44% / +1.64% | -0.70% / +2.77% | target 1.5R, stop x1.5 | +0.82% / +2.50% | +0.78% | +1.99% / +2.50% / +2.13% |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | 65.1% | -0.44% / +1.64% | -0.73% / +2.81% | target 1R, stop x2 | +0.53% / +2.16% | +0.78% | +0.82% / +1.64% / +2.16% |
| N120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | 65.0% | +0.32% / +3.62% | +0.47% / +1.60% | target 2R | +0.79% / +2.51% | +0.18% | +2.51% / +3.14% / +2.99% |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 78 | 64.7% | -0.54% / +3.70% | +0.05% / +2.01% | target 1.5R, stop x1.5 | +0.80% / +3.25% | +0.52% | +2.24% / +3.25% / +2.78% |
| MD2. Short: contest rules upside down, down market only | 78 | 64.3% | +0.07% / +0.67% | -0.46% / +0.08% | target 2R, stop x2 | +0.28% / +0.22% | -0.18% | +0.11% / +0.40% / +0.22% |
| D120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 106 | 64.2% | -0.23% / +2.83% | +0.01% / -0.04% | target 1.5R, stop x1.5 | +0.83% / +3.29% | +0.44% | +2.02% / +3.29% / +3.17% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 115 | 64.1% | +0.17% / +3.36% | -0.19% / -0.06% | target 2R | +0.56% / +2.49% | +0.13% | +2.49% / +3.45% / +3.33% |
| D120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 98 | 63.8% | +0.64% / +2.75% | -0.04% / +1.17% | target 3R | +0.74% / +3.05% | -0.23% | +3.05% / +2.41% / +2.72% |
| Z. Random entries, quick exits (control) | 687 | 50.9% | +0.32% / — | -0.46% / — | target 3R, stop x2 | -0.17% / — | — | — / — / — |
| A. Current bot | 133 | 47.9% | +0.43% / — | -0.28% / — | target 3R, stop x2 | -0.11% / — | — | — / — / — |
| Y. Random entries (control) | 335 | 42.9% | +0.55% / -1.57% | -0.49% / -1.46% | hold 24h, stop x1.5 | +0.05% / -1.96% | -0.68% | -1.66% / -1.96% / -2.02% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| H120903. Volume spike +2.4% on 3.2x volume · 5m · London, US morning, | 69 | +7.53% | +1.40% | 20.0% | 27.5% | 8.7% | 7.1% | 2.0 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.52% | +1.74% | 39.5% | 11.0% | 3.7% | 10.0% | 16.0 |
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 21 | +7.71% | +4.60% | 59.7% | 9.5% | 4.8% | 0.0% | 89.7 |
| N120909. Contest rules, up market only · sweep: stop x0.75 | 70 | +5.70% | +1.24% | 22.2% | 11.4% | 2.9% | 6.9% | 5.5 |
| MD1. Contest rules, up market only | 70 | +5.70% | +1.23% | 22.0% | 11.4% | 2.9% | 6.9% | 5.5 |
| N120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 83 | +4.39% | +1.55% | 36.4% | 12.0% | 4.8% | 16.0% | 15.9 |
| N120913. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 38 | +10.43% | +2.95% | 29.3% | 23.7% | 10.5% | 0.0% | 31.5 |
| N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 27 | +13.27% | +4.40% | 33.2% | 22.2% | 7.4% | 6.7% | 37.1 |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 34 | +11.35% | +3.28% | 30.1% | 26.5% | 14.7% | 5.9% | 37.1 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 63 | +5.36% | +1.92% | 35.9% | 12.7% | 9.5% | 18.2% | 17.7 |
| N120903. Short: early signs of a drop: S&P 500 over the last hour (ma | 101 | +3.91% | +1.17% | 32.3% | 7.9% | 2.0% | 1.7% | 8.8 |
| N120912. Contest rules, up market only · sweep: time limit x2 | 57 | +6.10% | +1.25% | 21.6% | 10.5% | 3.5% | 12.0% | 6.6 |
| N120910. Contest rules, up market only · sweep: stop x1.5 | 67 | +5.40% | +1.01% | 19.3% | 11.9% | 4.5% | 3.6% | 5.6 |
| TD2. Short: daily downtrend, new 20-day low | 34 | +10.94% | +3.03% | 27.7% | 17.6% | 8.8% | 0.0% | 32.0 |
| H120904. Volume spike +2.0% on 5.0x volume · 5m · London, US morning  | 43 | +6.46% | +1.75% | 28.6% | 23.3% | 4.7% | 13.6% | 3.1 |
| H120902. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | +5.11% | +1.81% | 35.4% | 9.3% | 7.0% | 13.0% | 10.7 |
| R120801. Volume spike (5x), futures fees · up/chop market only | 35 | +6.83% | +1.86% | 30.5% | 25.7% | 2.9% | 15.8% | 4.8 |
| N120915. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | +10.60% | +2.70% | 26.6% | 27.0% | 16.2% | 0.0% | 31.5 |
| S120720. Volume spike +2.4% on 3.2x volume · 5m | 88 | +6.48% | +0.70% | 12.8% | 26.1% | 9.1% | 11.8% | 1.7 |
| PF1. Volume spike (5x), futures fees | 58 | +5.78% | +1.17% | 22.5% | 24.1% | 6.9% | 11.1% | 3.1 |
| A. Current bot | 133 | +4.80% | +0.22% | 9.1% | 16.5% | 5.3% | 12.5% | 5.5 |
| Y. Random entries (control) | 332 | +2.91% | -0.47% | -10.9% | 11.1% | 2.7% | 13.5% | 6.6 |
| Z. Random entries, quick exits (control) | 687 | +1.50% | -0.08% | 1.6% | 1.0% | 0.0% | 0.6% | 1.8 |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| X120901 | +30.5% | 100% of 4 | yes | time limit x2: +38.5% |
| MD1 | +26.4% | 100% of 8 | yes | breakout_lookback 20 -> 27: +35.2% |
| N120805 | +23.0% | 100% of 3 | yes | stop x0.75: +23.2% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120901 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H120902 | N120816 | US morning (8 AM-12 PM ET) | $+43.68 / $+92.90 | no |
| H120903 | S120720 | London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $-108.26 / $-93.60 | no |
| H120904 | S120708 | London (2-8 AM ET), US morning (8 AM-12 PM ET) | $-30.35 / $-2.95 | no |
| R120901 | X120901 | market: up or chop | $+0.00 / $+111.56 | no |
| R120902 | N120816 | market: chop | $+0.00 / $+92.90 | no |
| R120903 | S120720 | market: up | $+0.00 / $-93.60 | yes |
| R120904 | S120708 | market: up | $+0.00 / $-2.95 | yes |
| R120905 | PF1 | market: up | $+0.00 / $-2.95 | yes |
