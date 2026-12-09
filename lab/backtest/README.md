# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-10 to 2026-12-09) on 40 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 69 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | H120903. Volume spike +2.4% on 3.2x volume · 5m · London, US morning, US afternoon only | 5 min | $667.59 | +33.5% | 69 | 0.77 | 40.6% | 1.45 | -20.8% | 57.15% | -15.04% | 33.3% | 43.9% | 48.6% / 28.6% / 14.3% | 80.5% (-20%) | retired |
| 2 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $652.22 | +30.4% | 82 | 0.91 | 61.0% | 1.6 | -14.7% | 4.07% | 25.35% | — | — | — / — / — | 97.3% (+7%) | active |
| 3 | U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs last 30 under 0.49x and S&P 500 today +0.6% or more · 15m | 15 min | $651.87 | +30.4% | 21 | 0.23 | 76.2% | 3.12 | -9.4% | 6.98% | 21.87% | — | — | — / — / — | 99.1% (+10%) | new idea (not added) |
| 4 | N120909. Contest rules, up market only · sweep: stop x0.75 | 15 min | $633.96 | +26.8% | 70 | 0.78 | 41.4% | 1.52 | -12.4% | 26.79% | 0.0% | 40.0% | 35.7% | 27.1% / 10.0% / 24.3% | 85.7% (-10%) | retired |
| 5 | MD1. Contest rules, up market only | 15 min | $632.10 | +26.4% | 70 | 0.78 | 41.4% | 1.51 | -12.4% | 26.42% | 0.0% | 40.0% | 35.7% | 27.1% / 10.0% / 24.3% | 85.4% (-10%) | active |
| 6 | N120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $624.94 | +25.0% | 83 | 0.92 | 60.2% | 1.49 | -15.2% | 3.34% | 20.95% | — | — | — / — / — | 95.6% (+1%) | retired |
| 7 | N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 15 min | $616.94 | +23.4% | 27 | 0.3 | 55.6% | 2.03 | -13.5% | -2.09% | 26.02% | — | — | — / — / — | 94.5% (-0%) | retired |
| 8 | N120913. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 15 min | $616.13 | +23.2% | 38 | 0.42 | 47.4% | 1.81 | -11.9% | -2.09% | 25.86% | — | — | — / — / — | 95.2% (+0%) | retired |
| 9 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $615.11 | +23.0% | 34 | 0.38 | 50.0% | 1.8 | -12.8% | -2.09% | 25.65% | — | — | — / — / — | 93.7% (-2%) | active |
| 10 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $609.00 | +21.8% | 63 | 0.7 | 52.4% | 1.48 | -20.0% | -7.88% | 32.22% | — | — | — / — / — | 93.4% (-2%) | active |
| 11 | N120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $605.53 | +21.1% | 101 | 1.12 | 58.4% | 1.39 | -12.6% | 0.07% | 21.01% | — | — | — / — / — | 93.3% (-3%) | retired |
| 12 | N120912. Contest rules, up market only · sweep: time limit x2 | 15 min | $602.21 | +20.4% | 57 | 0.63 | 43.9% | 1.43 | -11.6% | 20.44% | 0.0% | 38.6% | 33.3% | 33.3% / 8.8% / 24.6% | 83.4% (-11%) | retired |
| 13 | N120910. Contest rules, up market only · sweep: stop x1.5 | 15 min | $599.76 | +19.9% | 67 | 0.74 | 41.8% | 1.4 | -12.8% | 19.95% | 0.0% | 40.3% | 28.4% | 28.4% / 6.0% / 22.4% | 82.7% (-12%) | retired |
| 14 | TD2. Short: daily downtrend, new 20-day low | 15 min | $598.68 | +19.7% | 34 | 0.38 | 52.9% | 1.62 | -12.8% | 1.35% | 18.14% | — | — | — / — / — | 90.1% (-5%) | active |
| 15 | H120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $585.50 | +17.1% | 43 | 0.48 | 53.5% | 1.53 | -10.8% | 3.54% | 13.09% | — | — | — / — / — | 91.1% (-4%) | retired |
| 16 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $585.46 | +17.1% | 35 | 0.39 | 54.3% | 1.87 | -7.2% | 19.28% | -1.84% | 42.9% | 45.7% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 17 | N120915. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $585.14 | +17.0% | 37 | 0.41 | 45.9% | 1.52 | -13.0% | -2.16% | 19.61% | — | — | — / — / — | 88.3% (-7%) | retired |
| 18 | K120901. Short: big-swing signs: yesterday's close vs the 20-day low +36.3% or more and Bitcoin vs its 50-day ave · 15m | 15 min | $584.88 | +17.0% | 5 | 0.06 | 60.0% | 6.52 | -9.3% | 0.0% | 16.98% | — | — | — / — / — | — | new idea (not added) |
| 19 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $581.78 | +16.4% | 55 | 0.61 | 47.3% | 1.38 | -23.3% | -16.86% | 39.96% | — | — | — / — / — | 86.8% (-8%) | active |
| 20 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $581.76 | +16.4% | 32 | 0.36 | 53.1% | 1.51 | -12.9% | 1.35% | 14.81% | — | — | — / — / — | 84.7% (-10%) | active |
| 21 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $579.99 | +16.0% | 88 | 0.98 | 38.6% | 1.2 | -21.2% | 38.43% | -16.21% | 32.9% | 45.9% | 43.8% / 31.5% / 15.7% | 58.3% (-35%) | active |
| 22 | PF1. Volume spike (5x), futures fees | 5 min | $578.65 | +15.7% | 59 | 0.66 | 45.8% | 1.46 | -8.4% | 19.28% | -2.98% | 36.8% | 45.6% | 49.2% / 20.3% / 13.6% | 83.4% (-8%) | active |
| 23 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $578.65 | +15.7% | 59 | 0.66 | 45.8% | 1.46 | -8.4% | 19.28% | -2.98% | 36.8% | 45.6% | 49.2% / 20.3% / 13.6% | 83.4% (-8%) | active |
| 24 | M. Big breakouts | 5 min | $577.86 | +15.6% | 47 | 0.52 | 40.4% | 1.37 | -17.6% | 31.74% | -12.27% | 25.5% | 36.2% | 27.7% / 10.6% / 8.5% | 73.7% (-18%) | active |
| 25 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $577.02 | +15.4% | 58 | 0.64 | 46.6% | 1.48 | -9.4% | 18.25% | -2.41% | 42.1% | 43.9% | 49.2% / 22.0% / 13.6% | 83.7% (-8%) | active |
| 26 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $576.71 | +15.3% | 29 | 0.32 | 48.3% | 1.7 | -6.3% | 14.54% | 0.7% | 44.8% | 44.8% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 27 | N120907. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $573.72 | +14.7% | 78 | 0.87 | 42.3% | 1.27 | -10.1% | 14.74% | 0.0% | 39.7% | 33.3% | 29.5% / 14.1% / 20.5% | 75.4% (-16%) | retired |
| 28 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $573.26 | +14.7% | 76 | 0.84 | 47.4% | 1.3 | -20.7% | -5.56% | 21.4% | — | — | — / — / — | 85.6% (-10%) | active |
| 29 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $570.25 | +14.1% | 55 | 0.61 | 40.0% | 1.34 | -7.7% | 13.1% | 0.84% | 44.4% | 35.2% | 50.0% / 25.0% / 16.1% | 80.7% (-11%) | active |
| 30 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $568.37 | +13.7% | 30 | 0.33 | 50.0% | 1.69 | -6.2% | 14.31% | -0.56% | 40.0% | 33.3% | 56.7% / 23.3% / 10.0% | 85.5% (-6%) | active |
| 31 | N120905. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $566.91 | +13.4% | 72 | 0.8 | 37.5% | 1.24 | -13.9% | 13.38% | 0.0% | 34.7% | 38.9% | 23.6% / 8.3% / 29.2% | 72.7% (-16%) | retired |
| 32 | S120908. Volume spike +5.7% on 1.7x volume · 15m | 15 min | $565.21 | +13.0% | 12 | 0.13 | 58.3% | 2.16 | -8.2% | 17.92% | -4.14% | 16.7% | 41.7% | 66.7% / 33.3% / 0.0% | — | new idea (not added) |
| 33 | N120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $565.07 | +13.0% | 76 | 0.84 | 56.6% | 1.24 | -23.7% | -4.32% | 18.11% | — | — | — / — / — | 84.2% (-15%) | retired |
| 34 | D120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $558.39 | +11.7% | 97 | 1.08 | 54.6% | 1.21 | -13.5% | -1.88% | 13.81% | — | — | — / — / — | 80.3% (-11%) | new idea (not added) |
| 35 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $555.17 | +11.0% | 51 | 0.57 | 45.1% | 1.34 | -9.5% | 15.03% | -3.47% | 42.0% | 34.0% | 51.9% / 17.3% / 13.5% | 75.7% (-11%) | active |
| 36 | R120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · up/chop market only | 5 min | $548.08 | +9.6% | 43 | 0.48 | 58.1% | 1.34 | -14.7% | 4.07% | 5.33% | — | — | — / — / — | 81.8% (-8%) | retired |
| 37 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $547.61 | +9.5% | 48 | 0.53 | 39.6% | 1.22 | -8.6% | 14.54% | -4.38% | 37.0% | 45.7% | 60.4% / 20.8% / 6.2% | 68.1% (-13%) | active |
| 38 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $545.41 | +9.1% | 40 | 0.44 | 42.5% | 1.26 | -10.8% | 0.0% | 9.08% | — | — | — / — / — | 77.5% (-12%) | active |
| 39 | H120901. Contest rules, up market only · Asia, London, US evening only | 15 min | $541.96 | +8.4% | 62 | 0.69 | 40.3% | 1.2 | -8.5% | 8.39% | 0.0% | 29.0% | 40.3% | 27.4% / 4.8% / 27.4% | 67.1% (-17%) | retired |
| 40 | R120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $541.83 | +8.4% | 18 | 0.2 | 55.6% | 1.6 | -7.5% | 0.34% | 8.0% | — | — | — / — / — | — | retired |
| 41 | S120903. Short: Momentum +2.4% in 6 candles · 5m · down market | 5 min | $536.83 | +7.4% | 56 | 0.62 | 44.6% | 1.18 | -10.7% | 0.0% | 7.37% | — | — | — / — / — | 71.1% (-15%) | new idea (not added) |
| 42 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $536.55 | +7.3% | 48 | 0.53 | 41.7% | 1.25 | -14.3% | 19.0% | -9.82% | 48.9% | 40.4% | 40.8% / 14.3% / 26.5% | 66.5% (-16%) | active |
| 43 | S120823. Bounce after a 7% drop · 5m | 5 min | $536.40 | +7.3% | 25 | 0.28 | 48.0% | 1.28 | -13.2% | 17.98% | -9.07% | 36.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.3% (-17%) | active |
| 44 | S120902. Short: Follow stocks: Nasdaq +0.4% today · 5m | 5 min | $534.50 | +6.9% | 64 | 0.71 | 54.7% | 1.21 | -10.7% | 2.78% | 4.01% | — | — | — / — / — | 68.9% (-15%) | new idea (not added) |
| 45 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $528.51 | +5.7% | 44 | 0.49 | 40.9% | 1.13 | -13.8% | 7.81% | -1.96% | — | — | — / — / — | 59.0% (-20%) | active |
| 46 | Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $527.80 | +5.6% | 42 | 0.47 | 61.9% | 1.33 | -6.5% | 2.07% | 3.42% | — | — | — / — / — | 77.8% (-6%) | new idea (not added) |
| 47 | N120911. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $524.38 | +4.9% | 99 | 1.1 | 38.4% | 1.09 | -15.3% | 4.88% | 0.0% | 38.4% | 29.3% | 26.3% / 6.1% / 25.3% | 58.8% (-24%) | retired |
| 48 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $523.45 | +4.7% | 67 | 0.74 | 40.3% | 1.1 | -22.2% | -7.82% | 13.57% | — | — | — / — / — | 69.7% (-18%) | active |
| 49 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $520.84 | +4.2% | 67 | 0.74 | 40.3% | 1.09 | -22.9% | -8.45% | 13.78% | — | — | — / — / — | 69.0% (-18%) | active |
| 50 | U120902. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -7.9% and Coinbase stock today -4.0% to -2.7% · 5m | 5 min | $520.49 | +4.1% | 19 | 0.21 | 57.9% | 1.19 | -21.7% | -1.83% | 6.04% | — | — | — / — / — | — | new idea (not added) |
| 51 | S120921. Short: Follow stocks: Nasdaq +0.9% today · 15m · down market | 15 min | $519.20 | +3.8% | 9 | 0.1 | 55.6% | 2.71 | -3.6% | 0.0% | 3.84% | — | — | — / — / — | — | new idea (not added) |
| 52 | S120934. Bounce after a 7% drop, limit buys · 15m | 15 min | $516.11 | +3.2% | 25 | 0.28 | 56.0% | 1.05 | -18.2% | -8.86% | 13.26% | 37.5% | 33.3% | 34.6% / 3.8% / 30.8% | 58.6% (-26%) | new idea (not added) |
| 53 | TD1. Daily trend: new 20-day high | 15 min | $514.12 | +2.8% | 18 | 0.2 | 33.3% | 1.1 | -20.6% | 2.82% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 54 | N120908. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $509.38 | +1.9% | 73 | 0.81 | 38.4% | 1.04 | -10.1% | 1.88% | 0.0% | 43.8% | 31.5% | 24.7% / 15.1% / 28.8% | 50.3% (-25%) | retired |
| 55 | LA. Contest bot rules, limit buys | 15 min | $506.04 | +1.2% | 160 | 1.78 | 37.5% | 1.01 | -33.4% | 30.68% | -22.55% | 29.6% | 39.0% | 25.9% / 3.1% / 19.1% | 25.0% (-44%) | active |
| 56 | SK3. Short: stocks falling, coin turning down | 5 min | $505.11 | +1.0% | 37 | 0.41 | 40.5% | 1.05 | -12.6% | -5.35% | 6.73% | — | — | — / — / — | 52.6% (-15%) | active |
| 57 | L. Current bot, only when Bitcoin is trending up | 15 min | $504.14 | +0.8% | 74 | 0.82 | 32.4% | 1.01 | -27.4% | 11.73% | -9.76% | 24.3% | 45.9% | 24.3% / 12.2% / 20.3% | 36.3% (-30%) | active |
| 58 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 59 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $498.12 | -0.4% | 35 | 0.39 | 28.6% | 0.99 | -15.7% | 7.52% | -7.34% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 60 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $494.68 | -1.1% | 148 | 1.64 | 40.5% | 0.99 | -33.7% | 28.13% | -22.78% | 40.1% | 36.7% | 34.7% / 3.3% / 26.0% | 21.1% (-49%) | active |
| 61 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $494.46 | -1.1% | 106 | 1.18 | 46.2% | 0.97 | -11.2% | -3.06% | 2.01% | — | — | — / — / — | 49.1% (-15%) | active |
| 62 | S120731. Bounce after a 8% drop · 5m | 5 min | $491.80 | -1.6% | 35 | 0.39 | 42.9% | 0.95 | -13.2% | 2.19% | -3.75% | 44.1% | 41.2% | 37.1% / 31.4% / 25.7% | 41.0% (-22%) | active |
| 63 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $488.61 | -2.3% | 35 | 0.39 | 40.0% | 0.93 | -12.9% | 1.57% | -3.79% | 41.2% | 47.1% | 37.1% / 34.3% / 22.9% | 39.0% (-23%) | active |
| 64 | D. Looser breakout | 15 min | $488.12 | -2.4% | 180 | 2.0 | 38.9% | 0.98 | -31.0% | 20.63% | -19.07% | 28.2% | 36.7% | 27.8% / 3.3% / 18.9% | 24.8% (-46%) | active |
| 65 | MD2. Short: contest rules upside down, down market only | 15 min | $483.54 | -3.3% | 76 | 0.84 | 44.7% | 0.93 | -15.1% | 0.0% | -3.29% | — | — | — / — / — | 42.4% (-20%) | active |
| 66 | G2. Grok: bounce after an 8% drop, 2.5x target, Alpaca fees | 5 min | $475.58 | -4.9% | 33 | 0.37 | 30.3% | 0.87 | -19.0% | 3.31% | -7.93% | 40.6% | 40.6% | 38.2% / 32.4% / 23.5% | 31.4% (-29%) | active |
| 67 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $475.58 | -4.9% | 33 | 0.37 | 30.3% | 0.87 | -19.0% | 3.31% | -7.93% | 40.6% | 40.6% | 38.2% / 32.4% / 23.5% | 31.4% (-29%) | active |
| 68 | Q. Momentum burst | 5 min | $470.41 | -5.9% | 313 | 3.48 | 41.9% | 0.96 | -31.9% | 10.45% | -14.82% | 37.9% | 41.2% | 33.3% / 6.7% / 38.1% | 14.3% (-58%) | active |
| 69 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $469.73 | -6.0% | 114 | 1.27 | 42.1% | 0.84 | -14.9% | -7.94% | 2.05% | — | — | — / — / — | 27.0% (-23%) | active |
| 70 | SC. Short: volume dump | 5 min | $467.48 | -6.5% | 123 | 1.37 | 45.5% | 0.9 | -15.4% | -9.62% | 3.44% | — | — | — / — / — | 36.7% (-29%) | active |
| 71 | K. Current entries, wide exits | 15 min | $467.02 | -6.6% | 124 | 1.38 | 34.7% | 0.94 | -39.0% | 23.51% | -24.38% | 23.0% | 40.2% | 21.4% / 2.4% / 27.0% | 18.8% (-52%) | active |
| 72 | U. Bounce after a drop | 5 min | $465.92 | -6.8% | 166 | 1.84 | 40.4% | 0.93 | -28.5% | -2.54% | -4.39% | 45.4% | 38.7% | 34.3% / 26.5% / 25.3% | 34.1% (-43%) | active |
| 73 | A. Current bot | 15 min | $463.88 | -7.2% | 133 | 1.48 | 36.1% | 0.92 | -26.6% | -3.51% | -3.85% | 36.8% | 36.8% | 27.8% / 10.5% / 23.3% | 23.5% (-45%) | active |
| 74 | PF3. Contest rules, futures fees | 15 min | $462.95 | -7.4% | 171 | 1.9 | 36.3% | 0.93 | -36.2% | 23.39% | -24.96% | 31.8% | 38.8% | 26.0% / 4.6% / 22.0% | 11.3% (-51%) | active |
| 75 | E. Looser breakout, every 5 min | 5 min | $462.66 | -7.5% | 194 | 2.16 | 36.6% | 0.94 | -35.8% | 24.6% | -25.74% | 30.4% | 32.5% | 24.7% / 5.2% / 19.1% | 10.5% (-53%) | active |
| 76 | I. Volume spike | 5 min | $460.95 | -7.8% | 61 | 0.68 | 37.7% | 0.85 | -15.8% | 3.62% | -11.03% | 39.0% | 45.8% | 44.3% / 41.0% / 4.9% | 23.4% (-34%) | active |
| 77 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $460.36 | -7.9% | 25 | 0.28 | 32.0% | 0.67 | -20.2% | 4.64% | -12.01% | 54.2% | 37.5% | 32.0% / 24.0% / 32.0% | 19.8% (-23%) | active |
| 78 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $446.55 | -10.7% | 88 | 0.98 | 30.7% | 0.85 | -26.9% | -0.29% | -10.43% | 48.8% | 43.0% | 40.4% / 29.2% / 15.7% | 19.3% (-38%) | active |
| 79 | SA. Short: contest rules upside down | 15 min | $445.54 | -10.9% | 166 | 1.84 | 44.0% | 0.85 | -20.8% | -16.84% | 7.15% | — | — | — / — / — | 30.8% (-33%) | active |
| 80 | B. Current bot, looks every 5 min | 5 min | $445.32 | -10.9% | 190 | 2.11 | 32.6% | 0.91 | -39.2% | 15.79% | -23.08% | 34.6% | 35.1% | 25.1% / 5.8% / 21.5% | 7.1% (-56%) | active |
| 81 | CF2. Short: crowded longs | 15 min | $434.53 | -13.1% | 131 | 1.46 | 46.6% | 0.81 | -29.8% | -14.01% | 1.07% | — | — | — / — / — | 25.5% (-34%) | active |
| 82 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $433.41 | -13.3% | 173 | 1.92 | 46.2% | 0.85 | -31.7% | -22.78% | 12.25% | — | — | — / — / — | 34.6% (-36%) | active |
| 83 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $425.12 | -15.0% | 95 | 1.06 | 28.4% | 0.79 | -31.5% | -8.19% | -7.39% | 48.4% | 40.9% | 41.2% / 41.2% / 10.3% | 11.3% (-44%) | active |
| 84 | F. Breakout, no filters | 15 min | $408.59 | -18.3% | 188 | 2.09 | 38.3% | 0.81 | -36.9% | 9.68% | -25.49% | 26.3% | 32.8% | 20.6% / 3.7% / 19.6% | 7.0% (-55%) | active |
| 85 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $398.82 | -20.2% | 98 | 1.09 | 26.5% | 0.73 | -35.5% | -13.31% | -7.99% | 47.9% | 39.6% | 41.0% / 43.0% / 8.0% | 4.7% (-47%) | active |
| 86 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $398.82 | -20.2% | 98 | 1.09 | 26.5% | 0.73 | -35.5% | -13.31% | -7.99% | 47.9% | 39.6% | 41.0% / 43.0% / 8.0% | 4.7% (-47%) | active |
| 87 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $395.28 | -20.9% | 90 | 1.0 | 27.8% | 0.71 | -34.7% | -14.28% | -7.77% | 48.3% | 39.3% | 39.6% / 36.3% / 14.3% | 5.8% (-48%) | active |
| 88 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $393.92 | -21.2% | 35 | 0.39 | 20.0% | 0.28 | -21.2% | -14.13% | -8.25% | 37.1% | 42.9% | 31.4% / 31.4% / 20.0% | 0.0% (-29%) | active |
| 89 | N. Volume spike, tight exits | 5 min | $388.20 | -22.4% | 72 | 0.8 | 40.3% | 0.54 | -24.4% | -5.16% | -18.14% | 57.1% | 34.3% | 43.1% / 44.4% / 4.2% | 0.8% (-40%) | active |
| 90 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $386.88 | -22.6% | 30 | 0.33 | 16.7% | 0.19 | -23.4% | -5.7% | -17.95% | 26.7% | 20.0% | 3.3% / 0.0% / 30.0% | 0.0% (-30%) | active |
| 91 | SK2. Follow stocks, futures fees | 5 min | $386.88 | -22.6% | 30 | 0.33 | 16.7% | 0.19 | -23.4% | -5.7% | -17.95% | 26.7% | 20.0% | 3.3% / 0.0% / 30.0% | 0.0% (-30%) | active |
| 92 | SR. Short: random entries (control) | 5 min | $386.02 | -22.8% | 323 | 3.59 | 48.6% | 0.78 | -37.1% | -31.9% | 13.37% | — | — | — / — / — | 19.1% (-44%) | active |
| 93 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $379.39 | -24.1% | 46 | 0.51 | 37.0% | 0.55 | -35.6% | -7.65% | -17.84% | 22.2% | 33.3% | 13.0% / 2.2% / 28.3% | 2.0% (-43%) | active |
| 94 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $374.74 | -25.1% | 292 | 3.24 | 41.8% | 0.73 | -38.7% | -30.43% | 7.74% | — | — | — / — / — | 12.8% (-45%) | active |
| 95 | X. Moving-average cross, any trend | 5 min | $365.29 | -26.9% | 306 | 3.4 | 36.9% | 0.77 | -44.0% | 2.4% | -28.65% | 29.1% | 32.1% | 15.3% / 2.9% / 20.5% | 0.6% (-64%) | active |
| 96 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $361.73 | -27.6% | 69 | 0.77 | 29.0% | 0.51 | -31.7% | 0.0% | -27.65% | 42.0% | 44.9% | 27.8% / 2.8% / 45.8% | 1.8% (-43%) | active |
| 97 | H. Moving-average cross | 15 min | $346.54 | -30.7% | 168 | 1.87 | 31.0% | 0.69 | -45.1% | -4.46% | -27.46% | 29.1% | 27.9% | 19.5% / 3.0% / 21.9% | 0.8% (-63%) | active |
| 98 | W. Buy the dip, any trend | 5 min | $330.32 | -33.9% | 299 | 3.32 | 37.8% | 0.68 | -44.7% | -8.19% | -28.05% | 24.8% | 31.2% | 19.6% / 0.7% / 19.3% | 0.1% (-64%) | active |
| 99 | CF1. Short squeeze: crowded shorts | 15 min | $325.42 | -34.9% | 241 | 2.68 | 39.0% | 0.66 | -47.8% | 1.63% | -35.96% | 34.0% | 33.2% | 18.0% / 0.4% / 25.0% | 0.0% (-62%) | active |
| 100 | L7. Random entries, limit buys (control) | 5 min | $320.04 | -36.0% | 342 | 3.8 | 40.9% | 0.7 | -47.9% | -4.25% | -33.15% | 26.5% | 33.3% | 21.5% / 0.9% / 26.2% | 0.0% (-70%) | active |
| 101 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $317.23 | -36.5% | 186 | 2.07 | 30.1% | 0.68 | -46.6% | -10.43% | -29.17% | 39.5% | 40.5% | 34.0% / 1.1% / 39.9% | 0.1% (-72%) | active |
| 102 | SD. Short: falling momentum | 5 min | $315.05 | -37.0% | 266 | 2.96 | 41.4% | 0.66 | -43.3% | -30.79% | -8.96% | — | — | — / — / — | 1.8% (-61%) | active |
| 103 | SE. Short: fade a spike | 5 min | $314.88 | -37.0% | 139 | 1.54 | 40.3% | 0.47 | -38.2% | -29.41% | -10.78% | — | — | — / — / — | 0.1% (-53%) | active |
| 104 | J. Current entries, tight exits | 15 min | $308.30 | -38.3% | 336 | 3.73 | 34.8% | 0.65 | -38.7% | -15.64% | -26.91% | 33.1% | 31.0% | 22.9% / 4.2% / 22.9% | 0.0% (-69%) | active |
| 105 | Y. Random entries (control) | 5 min | $306.77 | -38.6% | 333 | 3.7 | 38.7% | 0.67 | -49.2% | -9.62% | -32.12% | 27.3% | 30.6% | 21.5% / 0.3% / 25.1% | 0.0% (-71%) | active |
| 106 | G. Buy the dip | 15 min | $282.85 | -43.4% | 152 | 1.69 | 29.6% | 0.47 | -46.0% | -25.67% | -23.9% | 26.7% | 30.7% | 15.0% / 0.0% / 21.6% | 0.0% (-63%) | active |
| 107 | P. Fast breakout, no filters, every 5 min | 5 min | $261.73 | -47.6% | 694 | 7.71 | 26.5% | 0.58 | -47.8% | -41.65% | -10.29% | 27.5% | 27.7% | 22.0% / 1.7% / 18.7% | 0.0% (-73%) | active |
| 108 | Z. Random entries, quick exits (control) | 5 min | $258.62 | -48.3% | 693 | 7.7 | 25.7% | 0.57 | -48.3% | -45.98% | -4.26% | 30.2% | 24.4% | 19.0% / 0.3% / 17.3% | 0.0% (-73%) | active |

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
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 21 | 100.0% | -0.19% / +0.95% | +2.98% / +5.14% | hold 4h | +0.52% / -0.63% | -0.63% | -0.63% / -0.63% / -0.63% |
| N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 29 | 81.8% | -0.03% / +3.04% | +1.67% / +4.34% | target 1R, stop x2 | +0.21% / +3.63% | +0.04% | +2.50% / +3.39% / +3.63% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 32 | 75.0% | +0.65% / +2.79% | +1.04% / +2.38% | target 1R, stop x2 | +1.11% / +1.32% | -0.07% | +2.28% / +3.07% / +1.32% |
| TD2. Short: daily downtrend, new 20-day low | 34 | 72.2% | +0.81% / +2.82% | +0.67% / +3.10% | target 1R, stop x2 | +1.17% / +1.16% | -0.15% | +1.89% / +2.92% / +1.16% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.62% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 34 | 68.8% | +0.10% / +3.07% | -0.00% / +4.21% | target 2R, stop x1.5 | +0.79% / +3.41% | +0.14% | +4.05% / +3.41% / +3.13% |
| N120915. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 68.4% | +0.10% / +3.07% | -0.77% / +4.21% | target 1.5R, stop x2 | +0.34% / +3.13% | +0.14% | +3.12% / +1.61% / +3.13% |
| N120903. Short: early signs of a drop: S&P 500 over the last hour (ma | 102 | 67.6% | +0.47% / +3.06% | +0.18% / +1.36% | target 1R, stop x1.5 | +0.79% / +2.73% | -0.15% | +2.48% / +2.73% / +5.82% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 48 | 66.7% | +2.17% / -0.10% | +1.07% / -0.46% | hold 12h | +2.61% / +0.15% | +0.01% | +0.15% / +0.50% / +0.46% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | 66.1% | +0.32% / +3.43% | +0.52% / +2.03% | target 1.5R | +0.84% / +2.23% | +0.16% | +2.23% / +2.25% / +3.32% |
| Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 44 | 65.2% | +0.91% / +3.39% | +0.20% / +1.09% | target 1R, stop x1.5 | +1.35% / +2.27% | -0.54% | +1.72% / +2.27% / +2.96% |
| T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser | 52 | 65.1% | +2.07% / +0.45% | +1.14% / -0.07% | hold 12h | +2.13% / +0.24% | -0.00% | +0.24% / +0.03% / +0.30% |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | 65.1% | -0.44% / +1.66% | -0.70% / +2.77% | target 1.5R, stop x1.5 | +0.82% / +2.59% | +0.78% | +2.03% / +2.59% / +2.21% |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | 65.1% | -0.44% / +1.66% | -0.73% / +2.81% | target 1R, stop x2 | +0.53% / +2.24% | +0.78% | +0.86% / +1.72% / +2.24% |
| N120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | 65.0% | +0.32% / +3.65% | +0.47% / +1.60% | target 2R | +0.79% / +2.52% | +0.18% | +2.52% / +3.19% / +3.06% |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 78 | 64.7% | -0.54% / +3.72% | +0.05% / +2.01% | target 1.5R, stop x1.5 | +0.80% / +3.31% | +0.52% | +2.27% / +3.31% / +2.85% |
| MD2. Short: contest rules upside down, down market only | 78 | 64.3% | +0.07% / +0.68% | -0.46% / +0.08% | target 2R, stop x2 | +0.28% / +0.24% | -0.18% | +0.14% / +0.43% / +0.24% |
| D120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 106 | 64.2% | -0.23% / +2.84% | +0.01% / -0.04% | target 1.5R, stop x1.5 | +0.83% / +3.35% | +0.44% | +2.04% / +3.35% / +3.22% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 115 | 64.1% | +0.17% / +3.40% | -0.19% / -0.06% | target 2R | +0.56% / +2.52% | +0.13% | +2.52% / +3.50% / +3.40% |
| D120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 98 | 63.8% | +0.64% / +2.78% | -0.04% / +1.17% | target 3R | +0.74% / +3.07% | -0.23% | +3.07% / +2.45% / +2.79% |
| Z. Random entries, quick exits (control) | 693 | 51.2% | +0.35% / — | -0.45% / — | target 3R, stop x2 | -0.14% / — | — | — / — / — |
| A. Current bot | 133 | 47.9% | +0.43% / — | -0.28% / — | target 3R, stop x2 | -0.11% / — | — | — / — / — |
| Y. Random entries (control) | 336 | 43.4% | +0.65% / -1.56% | -0.44% / -1.43% | hold 24h, stop x1.5 | +0.14% / -1.95% | -0.68% | -1.65% / -1.95% / -2.00% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| H120903. Volume spike +2.4% on 3.2x volume · 5m · London, US morning, | 69 | +7.53% | +1.40% | 20.0% | 27.5% | 8.7% | 7.1% | 2.0 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.52% | +1.74% | 39.5% | 11.0% | 3.7% | 10.0% | 16.0 |
| U120901. Short: 1.5R-in-a-week signs: daily swings, last 3 days vs la | 21 | +7.80% | +4.64% | 59.5% | 9.5% | 4.8% | 0.0% | 89.7 |
| N120909. Contest rules, up market only · sweep: stop x0.75 | 70 | +5.70% | +1.24% | 22.2% | 11.4% | 2.9% | 6.9% | 5.5 |
| MD1. Contest rules, up market only | 70 | +5.70% | +1.23% | 22.0% | 11.4% | 2.9% | 6.9% | 5.5 |
| N120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 83 | +4.39% | +1.55% | 36.4% | 12.0% | 4.8% | 16.0% | 15.9 |
| N120914. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 27 | +13.27% | +4.40% | 33.2% | 22.2% | 7.4% | 6.7% | 37.1 |
| N120913. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 38 | +10.43% | +2.95% | 29.3% | 23.7% | 10.5% | 0.0% | 31.5 |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 34 | +11.35% | +3.28% | 30.1% | 26.5% | 14.7% | 5.9% | 37.1 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 63 | +5.36% | +1.92% | 35.9% | 12.7% | 9.5% | 18.2% | 17.7 |
| N120903. Short: early signs of a drop: S&P 500 over the last hour (ma | 101 | +3.91% | +1.17% | 32.3% | 7.9% | 2.0% | 1.7% | 8.8 |
| N120912. Contest rules, up market only · sweep: time limit x2 | 57 | +6.10% | +1.25% | 21.6% | 10.5% | 3.5% | 12.0% | 6.6 |
| N120910. Contest rules, up market only · sweep: stop x1.5 | 67 | +5.40% | +1.01% | 19.3% | 11.9% | 4.5% | 3.6% | 5.6 |
| TD2. Short: daily downtrend, new 20-day low | 34 | +10.94% | +3.03% | 27.7% | 17.6% | 8.8% | 0.0% | 32.0 |
| H120902. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | +5.11% | +1.81% | 35.4% | 9.3% | 7.0% | 13.0% | 10.7 |
| R120801. Volume spike (5x), futures fees · up/chop market only | 35 | +6.83% | +1.86% | 30.5% | 25.7% | 2.9% | 15.8% | 4.8 |
| N120915. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | +10.60% | +2.70% | 26.6% | 27.0% | 16.2% | 0.0% | 31.5 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | +6.89% | +2.08% | 30.2% | 23.6% | 18.2% | 26.9% | 19.7 |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 32 | +10.95% | +2.85% | 26.0% | 21.9% | 9.4% | 5.9% | 28.1 |
| S120720. Volume spike +2.4% on 3.2x volume · 5m | 88 | +6.48% | +0.70% | 12.8% | 26.1% | 9.1% | 11.8% | 1.7 |
| A. Current bot | 133 | +4.80% | +0.22% | 9.1% | 16.5% | 5.3% | 12.5% | 5.5 |
| Y. Random entries (control) | 333 | +2.99% | -0.43% | -9.6% | 12.6% | 3.0% | 12.4% | 6.9 |
| Z. Random entries, quick exits (control) | 693 | +1.52% | -0.07% | 2.6% | 1.0% | 0.0% | 0.6% | 1.8 |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| X120901 | +30.4% | 100% of 4 | yes | time limit x2: +38.5% |
| MD1 | +26.4% | 100% of 8 | yes | breakout_lookback 20 -> 27: +35.2% |
| N120805 | +23.0% | 100% of 3 | yes | stop x1.5: +23.4% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120901 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H120902 | N120816 | US morning (8 AM-12 PM ET) | $+43.68 / $+92.90 | no |
| H120903 | S120720 | London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $-108.26 / $-93.60 | no |
| R120901 | X120901 | market: up or chop | $+0.00 / $+111.56 | no |
| R120902 | N120816 | market: chop | $+0.00 / $+92.90 | no |
| R120903 | S120720 | market: up | $+0.00 / $-93.60 | yes |
| R120904 | S120708 | market: up | $+0.00 / $-9.40 | yes |
