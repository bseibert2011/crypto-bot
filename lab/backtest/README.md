# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-10 to 2026-12-09) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 65 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120909. Contest rules, up market only · sweep: stop x0.75 | 15 min | $12956.32 | +29.6% | 67 | 0.74 | 43.3% | 1.66 | -11.8% | 29.56% | 0.0% | 38.8% | 37.3% | 28.4% / 10.4% / 22.4% | 91.8% (-4%) | retired |
| 2 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12930.30 | +29.3% | 83 | 0.92 | 57.8% | 1.58 | -18.3% | -1.26% | 30.95% | — | — | — / — / — | 98.5% (+10%) | active |
| 3 | MD1. Contest rules, up market only | 15 min | $12920.76 | +29.2% | 67 | 0.74 | 43.3% | 1.64 | -11.8% | 29.21% | 0.0% | 38.8% | 37.3% | 28.4% / 10.4% / 22.4% | 91.6% (-4%) | active |
| 4 | N120904. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12717.30 | +27.2% | 82 | 0.91 | 58.5% | 1.53 | -18.3% | -2.54% | 30.49% | — | — | — / — / — | 98.4% (+9%) | retired |
| 5 | N120910. Contest rules, up market only · sweep: stop x1.5 | 15 min | $12610.28 | +26.1% | 64 | 0.71 | 43.8% | 1.63 | -12.1% | 26.1% | 0.0% | 39.1% | 29.7% | 29.7% / 6.2% / 20.3% | 88.3% (-9%) | retired |
| 6 | N120913. Contest rules, up market only · sweep: time limit x2 | 15 min | $12534.26 | +25.3% | 55 | 0.61 | 47.3% | 1.62 | -10.9% | 25.34% | 0.0% | 36.4% | 36.4% | 36.4% / 9.1% / 21.8% | 89.1% (-8%) | retired |
| 7 | N120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12430.95 | +24.3% | 84 | 0.93 | 57.1% | 1.48 | -18.5% | -1.92% | 26.75% | — | — | — / — / — | 96.5% (+5%) | retired |
| 8 | N120905. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $12369.06 | +23.7% | 68 | 0.76 | 42.6% | 1.52 | -10.6% | 23.69% | 0.0% | 38.2% | 39.7% | 27.9% / 8.8% / 26.5% | 84.5% (-9%) | retired |
| 9 | N120907. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $12235.56 | +22.4% | 74 | 0.82 | 47.3% | 1.49 | -7.9% | 22.36% | 0.0% | 41.9% | 36.5% | 32.4% / 14.9% / 17.6% | 91.6% (-4%) | retired |
| 10 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12093.52 | +20.9% | 86 | 0.96 | 60.5% | 1.43 | -17.6% | -0.8% | 21.91% | — | — | — / — / — | 97.0% (+4%) | active |
| 11 | H120904. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · London, US morning, US afternoon only | 5 min | $12050.15 | +20.5% | 48 | 0.53 | 50.0% | 1.83 | -9.6% | 23.89% | -2.74% | 43.5% | 41.3% | 50.0% / 25.0% / 14.6% | 93.4% (-2%) | retired |
| 12 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11934.87 | +19.4% | 28 | 0.31 | 50.0% | 2.09 | -3.8% | 11.42% | 7.12% | 40.7% | 44.4% | 60.7% / 21.4% / 10.7% | 93.3% (-2%) | active |
| 13 | H120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $11708.94 | +17.1% | 44 | 0.49 | 54.5% | 1.58 | -11.3% | 3.03% | 13.65% | — | — | — / — / — | 92.0% (-3%) | retired |
| 14 | N120916. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $11674.21 | +16.7% | 106 | 1.18 | 58.5% | 1.32 | -15.5% | -1.86% | 18.96% | — | — | — / — / — | 93.8% (-1%) | retired |
| 15 | N120914. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $11667.14 | +16.7% | 87 | 0.97 | 59.8% | 1.34 | -17.8% | -1.26% | 18.16% | — | — | — / — / — | 94.1% (-1%) | retired |
| 16 | H120901. Contest rules, up market only · Asia, London, US evening only | 15 min | $11641.29 | +16.4% | 60 | 0.67 | 46.7% | 1.46 | -7.5% | 16.41% | 0.0% | 31.7% | 40.0% | 31.7% / 5.0% / 23.3% | 80.7% (-12%) | retired |
| 17 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $11640.75 | +16.4% | 66 | 0.73 | 50.0% | 1.37 | -20.1% | -9.28% | 28.32% | — | — | — / — / — | 91.0% (-5%) | active |
| 18 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11604.02 | +16.0% | 62 | 0.69 | 50.0% | 1.5 | -7.2% | 17.38% | -1.14% | 41.7% | 40.0% | 46.8% / 27.4% / 16.1% | 84.1% (-9%) | active |
| 19 | N120911. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $11562.38 | +15.6% | 95 | 1.06 | 44.2% | 1.36 | -11.1% | 15.62% | 0.0% | 36.8% | 32.6% | 27.4% / 7.4% / 22.1% | 77.1% (-15%) | retired |
| 20 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11531.90 | +15.3% | 55 | 0.61 | 40.0% | 1.44 | -7.1% | 14.89% | 0.37% | 46.3% | 33.3% | 50.9% / 25.5% / 14.5% | 78.6% (-11%) | active |
| 21 | R120904. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · up/chop market only | 5 min | $11526.81 | +15.3% | 35 | 0.39 | 54.3% | 1.94 | -5.0% | 17.38% | -1.8% | 40.0% | 37.1% | 51.4% / 17.1% / 20.0% | 89.7% (-4%) | retired |
| 22 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11510.55 | +15.1% | 29 | 0.32 | 48.3% | 1.77 | -5.2% | 15.57% | -0.4% | 41.4% | 48.3% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 23 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 2.13% | 12.66% | — | — | — / — / — | 90.3% (-5%) | active |
| 24 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 2.13% | 12.66% | — | — | — / — / — | 90.3% (-5%) | active |
| 25 | U120902. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.8% · 5m | 5 min | $11499.79 | +15.0% | 31 | 0.34 | 58.1% | 1.63 | -24.0% | -14.07% | 33.82% | — | — | — / — / — | 89.6% (-6%) | new idea (not added) |
| 26 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11419.44 | +14.2% | 58 | 0.64 | 44.8% | 1.34 | -23.1% | -16.62% | 36.95% | — | — | — / — / — | 85.4% (-9%) | active |
| 27 | U120901. Short: 1.5R-in-a-week signs: Bitcoin ETF (IBIT) today -0.4% to +0.3% · 15m | 15 min | $11410.88 | +14.1% | 26 | 0.29 | 57.7% | 1.6 | -11.1% | 6.11% | 7.54% | — | — | — / — / — | 85.6% (-7%) | new idea (not added) |
| 28 | N120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11387.57 | +13.9% | 73 | 0.81 | 53.4% | 1.23 | -21.2% | -11.41% | 28.54% | — | — | — / — / — | 82.6% (-13%) | retired |
| 29 | R120905. Momentum +2.7% in 2 candles · 5m · up/chop market only | 5 min | $11371.10 | +13.7% | 32 | 0.36 | 46.9% | 1.75 | -4.9% | 14.89% | -1.03% | 43.8% | 34.4% | 56.2% / 18.8% / 15.6% | 86.7% (-5%) | retired |
| 30 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11335.40 | +13.3% | 35 | 0.39 | 54.3% | 1.74 | -7.2% | 16.93% | -3.06% | 40.0% | 48.6% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 31 | M. Big breakouts | 5 min | $11284.67 | +12.8% | 48 | 0.53 | 37.5% | 1.31 | -18.9% | 31.68% | -14.3% | 25.5% | 36.2% | 28.6% / 10.2% / 12.2% | 65.5% (-22%) | active |
| 32 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11183.54 | +11.8% | 28 | 0.31 | 50.0% | 1.37 | -12.4% | -8.61% | 22.38% | — | — | — / — / — | 81.0% (-12%) | active |
| 33 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11116.51 | +11.2% | 37 | 0.41 | 45.9% | 1.33 | -12.5% | -1.36% | 12.7% | — | — | — / — / — | 82.8% (-11%) | active |
| 34 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11112.10 | +11.1% | 59 | 0.66 | 44.1% | 1.37 | -7.9% | 16.93% | -4.97% | 36.8% | 47.4% | 49.2% / 20.3% / 15.3% | 78.8% (-11%) | active |
| 35 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11098.37 | +11.0% | 106 | 1.18 | 50.9% | 1.2 | -24.0% | -9.74% | 22.95% | — | — | — / — / — | 89.8% (-6%) | active |
| 36 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11065.74 | +10.7% | 59 | 0.66 | 44.1% | 1.34 | -9.1% | 15.75% | -4.4% | 42.1% | 45.6% | 49.2% / 22.0% / 15.3% | 77.7% (-12%) | active |
| 37 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11057.08 | +10.6% | 30 | 0.33 | 50.0% | 1.59 | -6.0% | 12.36% | -1.59% | 36.7% | 36.7% | 56.7% / 23.3% / 10.0% | 85.4% (-6%) | active |
| 38 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $10990.45 | +9.9% | 50 | 0.56 | 38.0% | 1.26 | -8.0% | 15.57% | -4.9% | 35.4% | 47.9% | 60.0% / 22.0% / 8.0% | 68.8% (-15%) | active |
| 39 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $10980.60 | +9.8% | 91 | 1.01 | 37.4% | 1.12 | -23.1% | 33.09% | -17.49% | 35.2% | 44.3% | 42.9% / 33.0% / 15.4% | 46.0% (-39%) | active |
| 40 | S120930. Flush bounce: -23% in 3 days, Bitcoin-up only, limit buys · 5m · breakeven after 1.0R | 5 min | $10966.21 | +9.7% | 2 | 0.02 | 100.0% | — | -2.6% | 0.0% | 9.66% | — | — | 0.0% / 0.0% / 0.0% | — | new idea (not added) |
| 41 | R120903. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $10914.93 | +9.2% | 18 | 0.2 | 55.6% | 1.75 | -7.1% | 1.48% | 7.56% | — | — | — / — / — | — | retired |
| 42 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $10900.20 | +9.0% | 43 | 0.48 | 44.2% | 1.26 | -12.5% | 0.0% | 9.0% | — | — | — / — / — | 77.5% (-13%) | active |
| 43 | N120915. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $10877.73 | +8.8% | 81 | 0.9 | 55.6% | 1.14 | -23.7% | -7.22% | 17.24% | — | — | — / — / — | 76.4% (-18%) | retired |
| 44 | S120923. Follow stocks: Nasdaq +0.5% today, Bitcoin-up only, limit buys · 15m · up market | 15 min | $10858.85 | +8.6% | 4 | 0.04 | 50.0% | 3.38 | -5.7% | 8.59% | 0.0% | 25.0% | 25.0% | 0.0% / 0.0% / 25.0% | — | new idea (not added) |
| 45 | SK3. Short: stocks falling, coin turning down | 5 min | $10816.87 | +8.2% | 37 | 0.41 | 43.2% | 1.43 | -12.2% | -5.24% | 14.15% | — | — | — / — / — | 82.9% (-7%) | active |
| 46 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $10798.08 | +8.0% | 80 | 0.89 | 46.2% | 1.17 | -21.7% | -8.56% | 18.09% | — | — | — / — / — | 83.5% (-12%) | active |
| 47 | N120908. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $10796.01 | +8.0% | 70 | 0.78 | 44.3% | 1.17 | -8.8% | 7.96% | 0.0% | 41.4% | 34.3% | 25.7% / 14.3% / 30.0% | 58.3% (-22%) | retired |
| 48 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10737.66 | +7.4% | 25 | 0.28 | 40.0% | 1.43 | -15.2% | 2.42% | 4.84% | 22.7% | 36.4% | 8.0% / 0.0% / 44.0% | 73.2% (-10%) | active |
| 49 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10694.50 | +6.9% | 53 | 0.59 | 41.5% | 1.22 | -9.2% | 12.98% | -5.34% | 41.2% | 37.3% | 50.9% / 18.9% / 15.1% | 63.4% (-16%) | active |
| 50 | S120919. Short: Strongest coins (top 6% by 7 days) · 15m | 15 min | $10641.01 | +6.4% | 78 | 0.87 | 42.3% | 1.11 | -12.8% | -2.65% | 9.31% | — | — | — / — / — | 68.4% (-21%) | new idea (not added) |
| 51 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10546.68 | +5.5% | 50 | 0.56 | 40.0% | 1.19 | -13.7% | 15.61% | -8.77% | 50.0% | 41.7% | 38.0% / 14.0% / 26.0% | 59.7% (-17%) | active |
| 52 | S120823. Bounce after a 7% drop · 5m | 5 min | $10535.25 | +5.3% | 25 | 0.28 | 44.0% | 1.21 | -14.8% | 18.57% | -11.14% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 56.8% (-20%) | active |
| 53 | Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10512.38 | +5.1% | 45 | 0.5 | 60.0% | 1.24 | -6.0% | 3.76% | 1.31% | — | — | — / — / — | 73.8% (-9%) | new idea (not added) |
| 54 | R120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · chop market only | 5 min | $10503.98 | +5.0% | 20 | 0.22 | 65.0% | 1.54 | -6.2% | -0.13% | 5.17% | — | — | — / — / — | 75.8% (-7%) | retired |
| 55 | S120913. Volume spike +5.2% on 3.8x volume, limit buys · 5m | 5 min | $10452.57 | +4.5% | 13 | 0.14 | 38.5% | 1.29 | -8.2% | 10.24% | -5.19% | 38.5% | 23.1% | 76.9% / 7.7% / 15.4% | — | new idea (not added) |
| 56 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $10361.70 | +3.6% | 71 | 0.79 | 39.4% | 1.09 | -22.4% | -10.14% | 15.31% | — | — | — / — / — | 70.9% (-18%) | active |
| 57 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $10335.85 | +3.4% | 71 | 0.79 | 39.4% | 1.08 | -23.0% | -10.53% | 15.52% | — | — | — / — / — | 68.9% (-18%) | active |
| 58 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10299.05 | +3.0% | 35 | 0.39 | 62.9% | 2.14 | -2.3% | -1.28% | 4.33% | — | — | — / — / — | 96.0% (+0%) | active |
| 59 | Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10299.02 | +3.0% | 23 | 0.26 | 52.2% | 1.21 | -9.7% | -2.78% | 5.94% | — | — | — / — / — | 61.6% (-10%) | new idea (not added) |
| 60 | S120909. Short: Bounce after a 10% drop · 15m | 15 min | $10227.27 | +2.3% | 28 | 0.31 | 50.0% | 1.07 | -16.7% | -8.24% | 11.46% | — | — | — / — / — | 50.8% (-22%) | new idea (not added) |
| 61 | LA. Contest bot rules, limit buys | 15 min | $10225.78 | +2.3% | 158 | 1.76 | 36.7% | 1.02 | -34.5% | 37.14% | -25.43% | 32.3% | 40.0% | 27.8% / 3.8% / 22.2% | 23.8% (-46%) | active |
| 62 | K. Current entries, wide exits | 15 min | $10205.14 | +2.0% | 124 | 1.38 | 37.1% | 1.01 | -34.3% | 31.36% | -22.31% | 26.2% | 39.3% | 28.0% / 1.6% / 26.4% | 28.0% (-47%) | active |
| 63 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10169.90 | +1.7% | 43 | 0.48 | 39.5% | 1.04 | -13.8% | 4.37% | -2.56% | — | — | — / — / — | 52.1% (-23%) | active |
| 64 | D. Looser breakout | 15 min | $10103.78 | +1.0% | 182 | 2.02 | 41.2% | 1.01 | -33.9% | 22.48% | -17.51% | 32.4% | 38.5% | 32.4% / 4.4% / 18.7% | 29.2% (-43%) | active |
| 65 | K120901. Short: big-swing signs: day of the week (0 = Monday, UTC) 3 to 4 and Nasdaq 100 today +0.5% to +0.9% · 15m | 15 min | $10079.98 | +0.8% | 6 | 0.07 | 33.3% | 1.12 | -7.5% | 0.0% | 0.8% | — | — | — / — / — | — | new idea (not added) |
| 66 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10063.71 | +0.6% | 6 | 0.07 | 66.7% | 2.86 | -0.7% | 0.64% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 67 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10056.40 | +0.6% | 149 | 1.66 | 40.3% | 1.01 | -32.9% | 31.07% | -23.28% | 39.5% | 37.4% | 34.7% / 3.3% / 26.7% | 20.5% (-49%) | active |
| 68 | TD1. Daily trend: new 20-day high | 15 min | $10033.40 | +0.3% | 18 | 0.2 | 33.3% | 1.01 | -18.8% | 0.33% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 69 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10031.20 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.31% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 70 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10013.70 | +0.1% | 35 | 0.39 | 28.6% | 1.01 | -14.7% | 7.94% | -7.23% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 71 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 72 | Q. Momentum burst | 5 min | $9985.30 | -0.1% | 300 | 3.33 | 43.7% | 1.0 | -26.6% | 16.71% | -14.44% | 37.4% | 41.1% | 33.6% / 7.0% / 38.5% | 33.4% (-48%) | active |
| 73 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9899.34 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.01% | — | — | — / — / — | — | active |
| 74 | L. Current bot, only when Bitcoin is trending up | 15 min | $9885.68 | -1.1% | 75 | 0.83 | 36.0% | 0.98 | -27.5% | 14.88% | -13.95% | 27.4% | 45.2% | 26.7% / 10.7% / 26.7% | 28.4% (-33%) | active |
| 75 | H120902. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · US afternoon only | 5 min | $9854.64 | -1.4% | 66 | 0.73 | 50.0% | 0.97 | -19.9% | -15.48% | 16.6% | — | — | — / — / — | 59.6% (-19%) | retired |
| 76 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9823.76 | -1.8% | 5 | 0.06 | 0.0% | 0.0 | -2.4% | -0.02% | -1.74% | — | — | — / — / — | — | active |
| 77 | MD2. Short: contest rules upside down, down market only | 15 min | $9817.91 | -1.8% | 79 | 0.88 | 46.8% | 0.99 | -14.1% | 0.0% | -1.82% | — | — | — / — / — | 53.0% (-19%) | active |
| 78 | S120731. Bounce after a 8% drop · 5m | 5 min | $9723.09 | -2.8% | 35 | 0.39 | 40.0% | 0.91 | -13.5% | 1.4% | -4.12% | 44.1% | 44.1% | 34.3% / 34.3% / 25.7% | 38.0% (-23%) | active |
| 79 | E. Looser breakout, every 5 min | 5 min | $9633.76 | -3.7% | 191 | 2.12 | 39.3% | 0.97 | -35.1% | 22.97% | -21.66% | 34.8% | 33.7% | 30.4% / 5.8% / 19.9% | 19.3% (-50%) | active |
| 80 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $9594.07 | -4.1% | 35 | 0.39 | 37.1% | 0.87 | -14.1% | 0.91% | -4.93% | 44.1% | 47.1% | 37.1% / 34.3% / 22.9% | 33.5% (-25%) | active |
| 81 | B. Current bot, looks every 5 min | 5 min | $9456.45 | -5.4% | 181 | 2.01 | 33.7% | 0.94 | -38.2% | 22.49% | -22.8% | 35.2% | 38.0% | 29.1% / 6.6% / 23.6% | 9.3% (-54%) | active |
| 82 | U. Bounce after a drop | 5 min | $9430.86 | -5.7% | 163 | 1.81 | 40.5% | 0.94 | -26.9% | -1.29% | -4.46% | 46.3% | 38.9% | 35.0% / 26.4% / 25.2% | 41.5% (-40%) | active |
| 83 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9398.51 | -6.0% | 107 | 1.19 | 48.6% | 0.85 | -11.7% | -6.46% | 0.48% | — | — | — / — / — | 31.6% (-21%) | active |
| 84 | I. Volume spike | 5 min | $9324.72 | -6.8% | 62 | 0.69 | 37.1% | 0.87 | -14.9% | 4.68% | -10.92% | 40.0% | 45.0% | 43.5% / 41.9% / 4.8% | 21.3% (-35%) | active |
| 85 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $9315.70 | -6.8% | 49 | 0.54 | 28.6% | 0.24 | -6.8% | -5.21% | -1.73% | 12.2% | 30.6% | 18.4% / 0.0% / 28.6% | 0.1% (-11%) | active |
| 86 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $9263.72 | -7.4% | 26 | 0.29 | 30.8% | 0.67 | -19.1% | 4.36% | -11.24% | 52.0% | 40.0% | 34.6% / 23.1% / 30.8% | 23.4% (-23%) | active |
| 87 | SC. Short: volume dump | 5 min | $9186.74 | -8.1% | 121 | 1.34 | 44.6% | 0.88 | -16.7% | -7.69% | -0.47% | — | — | — / — / — | 34.1% (-31%) | active |
| 88 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $9031.66 | -9.7% | 89 | 0.99 | 30.3% | 0.85 | -24.7% | 2.74% | -12.09% | 49.4% | 42.5% | 40.4% / 28.1% / 15.7% | 18.1% (-39%) | active |
| 89 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9006.29 | -9.9% | 34 | 0.38 | 26.5% | 0.75 | -17.7% | -1.0% | -9.02% | 42.4% | 39.4% | 35.3% / 35.3% / 23.5% | 26.4% (-33%) | active |
| 90 | CF2. Short: crowded longs | 15 min | $8935.43 | -10.7% | 121 | 1.34 | 47.1% | 0.81 | -24.1% | -12.3% | 1.89% | — | — | — / — / — | 21.6% (-33%) | active |
| 91 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $8898.23 | -11.0% | 119 | 1.32 | 42.9% | 0.75 | -20.5% | -10.86% | -0.17% | — | — | — / — / — | 27.9% (-23%) | active |
| 92 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $8718.99 | -12.8% | 96 | 1.07 | 29.2% | 0.82 | -28.5% | -3.01% | -10.1% | 49.5% | 40.9% | 41.7% / 40.6% / 10.4% | 12.8% (-42%) | active |
| 93 | PF3. Contest rules, futures fees | 15 min | $8717.23 | -12.8% | 168 | 1.87 | 34.5% | 0.87 | -41.6% | 26.21% | -30.93% | 31.3% | 41.6% | 27.2% / 5.3% / 23.7% | 4.8% (-59%) | active |
| 94 | F. Breakout, no filters | 15 min | $8464.23 | -15.4% | 183 | 2.03 | 38.3% | 0.84 | -34.5% | 9.97% | -23.03% | 29.8% | 36.5% | 24.0% / 4.4% / 20.8% | 8.7% (-54%) | active |
| 95 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $8392.07 | -16.1% | 52 | 0.58 | 30.8% | 0.74 | -38.2% | 4.0% | -19.3% | 28.8% | 32.7% | 17.0% / 0.0% / 37.7% | 11.4% (-49%) | active |
| 96 | SA. Short: contest rules upside down | 15 min | $8357.59 | -16.4% | 164 | 1.82 | 45.7% | 0.79 | -22.2% | -19.45% | 3.76% | — | — | — / — / — | 18.5% (-38%) | active |
| 97 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $8252.85 | -17.5% | 99 | 1.1 | 27.3% | 0.76 | -32.0% | -7.71% | -10.57% | 49.0% | 39.6% | 41.4% / 42.4% / 8.1% | 6.4% (-47%) | active |
| 98 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $8250.73 | -17.5% | 90 | 1.0 | 28.9% | 0.74 | -30.9% | -8.69% | -9.64% | 49.4% | 39.1% | 40.0% / 35.6% / 14.4% | 7.3% (-45%) | active |
| 99 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $8224.65 | -17.8% | 191 | 2.12 | 46.1% | 0.81 | -32.5% | -21.21% | 4.39% | — | — | — / — / — | 30.1% (-40%) | active |
| 100 | SR. Short: random entries (control) | 5 min | $8117.48 | -18.8% | 326 | 3.62 | 51.2% | 0.81 | -30.4% | -25.47% | 8.91% | — | — | — / — / — | 29.4% (-41%) | active |
| 101 | N. Volume spike, tight exits | 5 min | $7887.39 | -21.1% | 73 | 0.81 | 39.7% | 0.54 | -23.7% | -3.47% | -18.29% | 57.7% | 33.8% | 42.5% / 45.2% / 4.1% | 1.1% (-41%) | active |
| 102 | H. Moving-average cross | 15 min | $7299.66 | -27.0% | 162 | 1.8 | 35.2% | 0.71 | -42.8% | -0.98% | -26.28% | 30.6% | 31.2% | 21.6% / 3.1% / 25.9% | 1.3% (-62%) | active |
| 103 | CF1. Short squeeze: crowded shorts | 15 min | $6951.39 | -30.5% | 239 | 2.66 | 40.6% | 0.69 | -45.2% | 2.44% | -32.14% | 34.7% | 32.2% | 18.2% / 0.4% / 26.0% | 0.4% (-60%) | active |
| 104 | L7. Random entries, limit buys (control) | 5 min | $6869.98 | -31.3% | 346 | 3.84 | 40.8% | 0.73 | -46.9% | -4.91% | -27.75% | 27.4% | 35.0% | 22.3% / 0.6% / 29.5% | 0.0% (-70%) | active |
| 105 | SD. Short: falling momentum | 5 min | $6854.43 | -31.5% | 250 | 2.78 | 42.0% | 0.68 | -35.5% | -22.17% | -11.94% | — | — | — / — / — | 2.3% (-57%) | active |
| 106 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $6755.87 | -32.4% | 186 | 2.07 | 31.7% | 0.7 | -44.2% | -8.69% | -26.01% | 42.9% | 37.4% | 36.4% / 1.6% / 36.4% | 0.4% (-70%) | active |
| 107 | X. Moving-average cross, any trend | 5 min | $6610.62 | -33.9% | 317 | 3.52 | 36.0% | 0.7 | -46.3% | -11.5% | -25.3% | 29.4% | 36.4% | 17.4% / 2.2% / 22.7% | 0.4% (-69%) | active |
| 108 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $6224.64 | -37.8% | 303 | 3.37 | 42.2% | 0.59 | -44.7% | -39.32% | 2.58% | — | — | — / — / — | 1.7% (-58%) | active |
| 109 | Y. Random entries (control) | 5 min | $5954.62 | -40.5% | 348 | 3.87 | 37.6% | 0.64 | -49.1% | -10.61% | -33.39% | 29.0% | 32.5% | 23.6% / 1.1% / 26.5% | 0.1% (-72%) | active |
| 110 | Z. Random entries, quick exits (control) | 5 min | $3949.30 | -60.5% | 1136 | 12.62 | 24.6% | 0.53 | -61.6% | -42.21% | -31.67% | 26.2% | 29.6% | 18.3% / 0.5% / 19.5% | 0.0% (-93%) | active |
| 111 | A. Current bot | 15 min | $380.71 | -23.9% | 201 | 2.23 | 32.3% | 0.8 | -43.3% | 0.4% | -24.16% | 34.0% | 38.0% | 26.7% / 7.4% / 24.3% | 0.9% (-67%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.80% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| S120930. Flush bounce: -23% in 3 days, Bitcoin-up only, limit buys ·  | 3 | 66.7% | +13.65% | +13.14% | — / +13.14% | 100.0% | — | +12.46% | +9.7% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 49 | 51.0% | +5.73% | +5.16% | +0.90% / +6.12% | 61.2% | 3.47 | +1.46% | +7.4% | wins raw and in its run |
| K120901. Short: big-swing signs: day of the week (0 = Monday, UTC) 3  | 73 | 8.2% | +4.21% | +3.67% | +4.05% / +3.46% | 61.6% | 3.03 | +0.50% | +0.8% | wins raw and in its run |
| U120902. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 373 | 8.3% | +2.45% | +1.88% | +0.25% / +5.22% | 62.2% | 1.68 | +1.86% | +15.0% | wins raw and in its run |
| R120903. Short: early signs of a drop: S&P 500 over the last hour (ma | 90 | 20.0% | +1.93% | +1.37% | +1.37% / — | 58.9% | 1.82 | +1.27% | +9.2% | beats random, not enough to win |
| W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 141 | 75.2% | +1.72% | +1.26% | +0.68% / +2.91% | 57.4% | 1.66 | +0.66% | +11.0% | wins raw and in its run |
| Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 245 | 9.4% | +1.66% | +1.15% | +0.60% / +3.23% | 58.0% | 1.9 | +0.34% | +3.0% | wins raw and in its run |
| N120902. Short: early signs of a drop: S&P 500 over the last hour (ma | 601 | 12.1% | +1.71% | +1.15% | +0.32% / +2.97% | 57.7% | 1.55 | +0.73% | +13.9% | wins raw and in its run |
| U120901. Short: 1.5R-in-a-week signs: Bitcoin ETF (IBIT) today -0.4%  | 322 | 8.1% | +1.66% | +1.08% | +1.30% / +0.37% | 56.8% | 1.36 | +1.33% | +14.1% | wins raw and in its run |
| TD1. Daily trend: new 20-day high | 44 | 40.9% | +1.44% | +1.03% | +1.03% / — | 38.6% | 1.26 | +0.50% | +0.3% | beats random, not enough to win |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 455 | 12.7% | +1.58% | +1.01% | -0.27% / +3.05% | 46.2% | 1.45 | +0.98% | +14.2% | wins raw and in its run |
| N120904. Short: early signs of a drop: S&P 500 over the last hour (ma | 637 | 12.9% | +1.55% | +0.99% | +0.40% / +2.11% | 58.6% | 1.5 | +1.22% | +27.2% | wins raw and in its run |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 51 | 66.7% | +1.57% | +0.96% | -0.82% / +2.82% | 35.3% | 1.28 | -0.70% | -9.9% | **hidden winner** |
| N120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 672 | 12.5% | +1.45% | +0.90% | +0.37% / +1.94% | 57.7% | 1.49 | +1.06% | +24.3% | wins raw and in its run |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 664 | 12.5% | +1.44% | +0.88% | +0.35% / +1.93% | 57.2% | 1.46 | +1.27% | +29.3% | wins raw and in its run |
| H120902. Short: early signs of a drop: S&P 500 over the last hour (ma | 421 | 15.7% | +1.37% | +0.81% | +0.47% / +1.29% | 56.5% | 1.47 | +0.19% | -1.4% | **hidden winner** |
| R120905. Momentum +2.7% in 2 candles · 5m · up/chop market only | 142 | 22.5% | +1.34% | +0.78% | +0.78% / — | 40.1% | 1.32 | +1.75% | +13.7% | beats random, not enough to win |
| N120915. Short: early signs of a drop: S&P 500 over the last hour (ma | 682 | 11.9% | +1.31% | +0.77% | -0.03% / +2.54% | 55.4% | 1.4 | +0.52% | +8.8% | wins raw and in its run |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 515 | 13.8% | +1.22% | +0.66% | -0.36% / +2.35% | 48.3% | 1.35 | +0.41% | +3.6% | wins raw and in its run |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 104 | 28.8% | +1.16% | +0.65% | +0.65% / — | 38.5% | 1.32 | +1.39% | +10.6% | beats random, not enough to win |
| SK3. Short: stocks falling, coin turning down | 418 | 8.9% | +1.14% | +0.64% | -0.85% / +2.12% | 46.7% | 1.44 | +0.88% | +8.2% | wins raw and in its run |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 514 | 13.8% | +1.19% | +0.64% | -0.41% / +2.34% | 48.4% | 1.33 | +0.39% | +3.4% | wins raw and in its run |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 508 | 13.0% | +1.20% | +0.63% | -0.17% / +1.95% | 49.0% | 1.29 | +1.00% | +16.4% | wins raw and in its run |
| N120914. Short: early signs of a drop: S&P 500 over the last hour (ma | 733 | 11.9% | +1.17% | +0.62% | +0.07% / +1.72% | 55.5% | 1.36 | +0.79% | +16.7% | wins raw and in its run |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 725 | 11.9% | +1.16% | +0.61% | +0.05% / +1.73% | 55.3% | 1.34 | +0.97% | +20.9% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3508 | 32.4% | -0.08% | -0.58% | -0.48% / -0.76% | 27.2% | 0.47 | -0.62% | -60.5% | beats random, not enough to win |
| Y. Random entries (control) | 1759 | 19.8% | -0.29% | -0.80% | -0.51% / -1.34% | 36.8% | 0.59 | -0.77% | -40.5% | no better than random |
| A. Current bot | 1442 | 13.9% | -0.52% | -1.22% | -0.97% / -1.97% | 30.7% | 0.48 | -0.81% | -23.9% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 43.2%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| U120901. Short: 1.5R-in-a-week signs: Bitcoin ETF (IBIT) today -0.4%  | 28 | 100.0% | +1.36% / +2.48% | +0.86% / +3.28% | target 1.5R, stop x1.5 | +2.54% / +1.12% | -0.29% | +1.12% / +1.12% / +1.12% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.11% / +0.86% | target 2R, stop x2 | +2.59% / +3.75% | +1.33% | +1.92% / +4.46% / +3.75% |
| U120902. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 32 | 75.0% | +0.24% / +1.42% | -0.75% / +8.23% | hold 12h | +0.68% / -0.24% | -0.10% | -0.24% / -0.24% / -0.24% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.09% / +3.05% | -0.46% / +3.23% | target 1.5R, stop x2 | +0.10% / +2.83% | +0.09% | +0.67% / +3.11% / +2.83% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.57% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.21% / +3.05% | +0.53% / +3.23% | target 2R, 12h, stop x1.5 | +0.25% / +0.56% | +0.09% | +0.67% / +0.56% / +2.83% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.21% / +3.05% | +0.53% / +3.23% | target 2R, 12h, stop x1.5 | +0.25% / +0.56% | +0.09% | +0.67% / +0.56% / +2.83% |
| SK3. Short: stocks falling, coin turning down | 37 | 68.2% | -0.33% / +4.17% | -0.95% / +3.04% | target 2R, 12h | +0.69% / +1.22% | -0.13% | +1.22% / -0.13% / +1.84% |
| N120916. Short: early signs of a drop: S&P 500 over the last hour (ma | 107 | 67.1% | +0.71% / +2.84% | +0.23% / +1.32% | target 1R, stop x1.5 | +0.90% / +2.46% | -0.04% | +2.31% / +2.46% / +5.38% |
| Q120901. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 47 | 65.6% | +1.13% / +2.29% | +0.53% / -0.07% | target 1R, stop x1.5 | +1.87% / +1.33% | -0.38% | +1.54% / +1.33% / +2.14% |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | 65.4% | +4.80% / +3.13% | +2.41% / +1.55% | hold 24h | +4.75% / +1.15% | -0.62% | +1.15% / +1.65% / -0.16% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 88 | 65.1% | +0.54% / +3.16% | +0.47% / +1.85% | target 1R, stop x1.5 | +0.90% / +1.92% | +0.29% | +2.03% / +1.92% / +4.13% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 50 | 64.4% | +2.01% / -0.10% | +0.90% / -0.16% | hold 12h | +2.58% / -0.64% | -0.65% | -0.64% / -0.34% / -0.46% |
| R120902. Short: early signs of a drop: S&P 500 over the last hour (ma | 20 | 64.3% | -0.25% / — | +0.71% / — | target 1R, stop x2 | +1.75% / — | — | — / — / — |
| N120914. Short: early signs of a drop: S&P 500 over the last hour (ma | 89 | 63.5% | +0.54% / +3.39% | +0.42% / +1.42% | target 1.5R, stop x1.5 | +1.10% / +2.86% | +0.31% | +2.32% / +2.86% / +2.83% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 120 | 63.1% | +0.33% / +3.25% | -0.24% / +0.09% | target 1.5R, stop x1.5 | +0.75% / +3.25% | +0.36% | +2.48% / +3.25% / +3.55% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 63.0% | +2.25% / — | +1.39% / — | hold 12h | +2.27% / — | — | — / — / — |
| Q120902. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 25 | 61.9% | +0.03% / +4.50% | -0.33% / +3.55% | target 1R, stop x2 | -0.01% / +4.00% | +0.22% | +4.00% / +2.16% / +4.00% |
| S120929. Short: Daily trend: new 20-day high · 15m | 28 | 61.5% | -0.20% / +2.79% | +0.35% / +3.24% | target 2R, 12h, stop x1.5 | +0.03% / -0.22% | -0.69% | +1.66% / -0.22% / -0.22% |
| T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser | 53 | 60.9% | +1.93% / +0.08% | +1.03% / -0.72% | hold 12h | +2.11% / -0.47% | -0.49% | -0.47% / -0.80% / -0.30% |
| A. Current bot | 203 | 45.2% | +0.34% / -2.42% | -0.24% / -2.19% | hold 12h, stop x1.5 | -0.13% / -2.45% | -1.28% | -2.46% / -2.45% / -3.50% |
| Z. Random entries, quick exits (control) | 1137 | 43.7% | +0.20% / -0.78% | -0.53% / -0.84% | hold 24h, stop x2 | -0.34% / -1.25% | -0.60% | -0.60% / -1.29% / -1.25% |
| Y. Random entries (control) | 351 | 42.7% | +0.43% / -0.93% | -0.43% / -1.32% | hold 24h, stop x1.5 | -0.05% / -1.50% | -0.60% | -1.41% / -1.50% / -1.32% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N120909. Contest rules, up market only · sweep: stop x0.75 | 67 | +5.93% | +1.45% | 24.9% | 11.9% | 3.0% | 6.9% | 5.6 |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 83 | +4.66% | +1.91% | 45.0% | 6.0% | 3.6% | 8.3% | 16.0 |
| MD1. Contest rules, up market only | 67 | +5.93% | +1.44% | 24.7% | 11.9% | 3.0% | 6.9% | 5.6 |
| N120904. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.71% | +1.87% | 43.9% | 6.1% | 3.7% | 8.3% | 16.0 |
| N120910. Contest rules, up market only · sweep: stop x1.5 | 64 | +5.62% | +1.22% | 22.2% | 12.5% | 4.7% | 3.6% | 6.8 |
| N120913. Contest rules, up market only · sweep: time limit x2 | 55 | +6.44% | +1.50% | 24.5% | 12.7% | 3.6% | 11.5% | 6.8 |
| N120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | +4.52% | +1.70% | 41.7% | 7.1% | 4.8% | 14.6% | 15.0 |
| N120905. Contest rules, up market only · sweep: breakout_lookback 20  | 68 | +5.71% | +1.09% | 19.9% | 13.2% | 2.9% | 3.4% | 5.1 |
| N120907. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 74 | +5.50% | +1.13% | 21.0% | 16.2% | 2.7% | 5.7% | 6.8 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | +4.41% | +1.58% | 38.8% | 11.6% | 3.5% | 9.6% | 16.0 |
| H120904. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 48 | +8.93% | +2.30% | 28.6% | 33.3% | 8.3% | 4.2% | 5.9 |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | +6.53% | +2.40% | 36.7% | 21.4% | 14.3% | 7.1% | 2.5 |
| H120903. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +5.19% | +1.89% | 38.1% | 11.4% | 9.1% | 12.5% | 10.7 |
| N120916. Short: early signs of a drop: S&P 500 over the last hour (ma | 106 | +3.92% | +1.16% | 33.2% | 8.5% | 1.9% | 1.6% | 8.8 |
| N120914. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | +4.29% | +1.40% | 35.7% | 11.5% | 3.4% | 15.4% | 15.0 |
| H120901. Contest rules, up market only · Asia, London, US evening onl | 60 | +5.13% | +1.02% | 20.3% | 10.0% | 3.3% | 7.1% | 7.6 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 66 | +5.34% | +1.78% | 34.4% | 13.6% | 10.6% | 18.2% | 17.7 |
| BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 62 | +7.77% | +1.54% | 23.5% | 33.9% | 6.5% | 6.5% | 5.4 |
| N120911. Contest rules, up market only · sweep: time limit x0.5 | 95 | +3.99% | +0.65% | 16.7% | 11.6% | 0.0% | 7.1% | 5.0 |
| S120734. Momentum +2.7% in 2 candles · 5m | 55 | +8.69% | +1.60% | 21.3% | 29.1% | 18.2% | 4.5% | 5.4 |
| Y. Random entries (control) | 348 | +3.12% | -0.38% | -7.8% | 10.9% | 3.4% | 7.6% | 6.5 |
| Z. Random entries, quick exits (control) | 1136 | +1.50% | -0.16% | -3.3% | 0.8% | 0.1% | 0.7% | 1.7 |
| A. Current bot | 201 | +4.07% | -0.32% | -0.2% | 15.9% | 5.0% | 13.8% | 4.2 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (33); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H120904. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.19 | 6.49 | 1.49 | 0.329 | 0.1 | 7.74% | 41.1% | 66.7% | -3.11% | -3.74% | 41.2 days |
| N120909. Contest rules, up market only · sweep: stop x0.75 | 3.12 | 7.68 | 1.43 | 0.301 | 0.1 | 10.36% | 16.7% | 25.0% | -3.32% | -6.07% | 72.2 days |
| N120904. Short: early signs of a drop: S&P 500 over the last hou | 3.01 | 5.66 | 2.2 | 0.298 | -0.29 | 4.82% | 51.1% | 66.7% | -4.11% | -8.12% | 49.2 days |
| R120904. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.01 | 6.15 | 1.27 | 0.295 | 0.06 | 5.67% | 27.8% | 33.3% | -2.56% | -1.91% | 55.1 days |
| N120905. Contest rules, up market only · sweep: breakout_lookbac | 2.85 | 5.89 | 1.12 | 0.265 | 0.14 | 9.26% | 17.8% | 25.0% | -3.29% | -6.26% | 70.4 days |
| N120901. Short: early signs of a drop: S&P 500 over the last hou | 2.76 | 5.12 | 2.07 | 0.256 | -0.29 | 4.04% | 48.9% | 66.7% | -4.12% | -8.27% | 48.9 days |
| R120905. Momentum +2.7% in 2 candles · 5m · up/chop market only | 2.8 | 5.81 | 1.17 | 0.255 | 0.06 | 5.21% | 25.6% | 25.0% | -2.57% | -1.1% | 55.1 days |
| N120910. Contest rules, up market only · sweep: stop x1.5 | 2.72 | 6.74 | 1.19 | 0.227 | 0.06 | 9.08% | 16.7% | 25.0% | -3.32% | -6.26% | 72.2 days |
| H120903. Short: early signs of a drop: S&P 500 over the last hou | 2.57 | 4.84 | 1.48 | 0.225 | -0.22 | 2.75% | 38.9% | 50.0% | -3.13% | -2.95% | 26.0 days |
| N120907. Contest rules, up market only · sweep: vol_mult 2 -> 1. | 2.62 | 5.51 | 1.31 | 0.222 | 0.16 | 9.19% | 18.9% | 25.0% | -4.39% | -3.72% | 70.4 days |
| N120913. Contest rules, up market only · sweep: time limit x2 | 2.6 | 6.17 | 1.25 | 0.209 | 0.13 | 9.68% | 15.6% | 25.0% | -4.48% | -6.16% | 72.2 days |
| R120903. Short: early signs of a drop: S&P 500 over the last hou | 2.47 | 5.42 | 0.99 | 0.193 | -0.03 | 2.57% | 14.4% | 25.0% | -1.72% | -1.29% | 37.1 days |
| N120916. Short: early signs of a drop: S&P 500 over the last hou | 2.02 | 3.57 | 1.62 | 0.154 | -0.31 | 1.75% | 42.2% | 50.0% | -4.18% | -6.89% | 31.8 days |
| H120901. Contest rules, up market only · Asia, London, US evenin | 2.14 | 4.28 | 0.95 | 0.154 | 0.08 | 6.5% | 17.8% | 25.0% | -3.96% | -2.61% | 70.4 days |
| N120914. Short: early signs of a drop: S&P 500 over the last hou | 2.03 | 3.6 | 1.65 | 0.153 | -0.29 | 1.92% | 43.3% | 58.3% | -4.12% | -8.27% | 45.2 days |
| N120911. Contest rules, up market only · sweep: time limit x0.5 | 1.96 | 4.16 | 0.85 | 0.127 | 0.06 | 6.05% | 15.6% | 25.0% | -3.92% | -6.2% | 70.4 days |
| N120902. Short: early signs of a drop: S&P 500 over the last hou | 1.53 | 2.68 | 1.06 | 0.101 | -0.35 | 0.51% | 47.8% | 50.0% | -4.09% | -10.72% | 66.9 days |
| N120908. Contest rules, up market only · sweep: vol_mult 2 -> 2. | 1.29 | 2.08 | 0.41 | 0.086 | 0.09 | 3.93% | 17.8% | 25.0% | -3.92% | -2.17% | 72.2 days |
| R120902. Short: early signs of a drop: S&P 500 over the last hou | 1.4 | 2.96 | 0.79 | 0.075 | -0.04 | 1.18% | 10.0% | 16.7% | -2.15% | -3.25% | 40.9 days |
| N120915. Short: early signs of a drop: S&P 500 over the last hou | 1.07 | 1.82 | 0.85 | 0.068 | -0.33 | -0.79% | 43.3% | 50.0% | -4.11% | -11.04% | 71.4 days |
| Y. Random entries (control) | -4.88 | -5.61 | -3.74 | 0.0 | 0.5 | -10.27% | 41.1% | 8.3% | -6.63% | -12.69% | 77.8 days |
| Z. Random entries, quick exits (control) | -10.63 | -10.35 | -11.0 | 0.0 | 0.25 | -27.17% | 13.3% | 8.3% | -8.63% | -14.95% | 89.4 days |
| A. Current bot | -2.01 | -3.16 | -2.26 | 0.0 | 0.3 | -4.38% | 34.4% | 16.7% | -6.67% | -8.14% | 72.2 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N120912 | +29.3% | 100% of 3 | yes | time limit x2: +27.2% |
| MD1 | +29.2% | 100% of 8 | yes | breakout_lookback 20 -> 27: +35.7% |
| X120901 | +20.9% | 100% of 3 | yes | time limit x0.5: +16.7% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120901 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H120902 | X120901 | US afternoon (12-4 PM ET) | $+1018.17 / $+1762.83 | no |
| H120903 | N120816 | US morning (8 AM-12 PM ET) | $+1074.52 / $+1679.70 | no |
| H120904 | BE1 | London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $-51.79 / $+170.67 | no |
| R120901 | N120912 | market: down or chop | $+2008.90 / $+1817.90 | yes |
| R120902 | X120901 | market: chop | $+0.00 / $+1762.83 | no |
| R120903 | N120816 | market: chop | $+0.00 / $+1679.70 | no |
| R120904 | BE1 | market: up or chop | $+0.00 / $+170.67 | no |
| R120905 | S120734 | market: up or chop | $+0.00 / $+425.78 | no |
