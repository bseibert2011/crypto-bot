# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-12 to 2026-12-11) on 40 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 98 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14372.12 | +43.7% | 54 | 0.6 | 61.1% | 2.37 | -9.2% | 6.23% | 35.29% | — | — | — / — / — | 99.5% (+18%) | active |
| 2 | N121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x0.75 | 5 min | $14353.62 | +43.5% | 54 | 0.6 | 61.1% | 2.36 | -9.2% | 6.23% | 35.11% | — | — | — / — / — | 99.5% (+18%) | retired |
| 3 | N121102. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x1.5 | 5 min | $14269.66 | +42.7% | 54 | 0.6 | 59.3% | 2.24 | -8.6% | 6.24% | 34.31% | — | — | — / — / — | 99.5% (+16%) | retired |
| 4 | N121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x2 | 5 min | $14131.06 | +41.3% | 42 | 0.47 | 54.8% | 2.4 | -9.4% | -1.99% | 44.18% | — | — | — / — / — | 99.4% (+14%) | retired |
| 5 | R121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $13991.58 | +39.9% | 44 | 0.49 | 56.8% | 2.54 | -6.3% | 4.27% | 34.18% | — | — | — / — / — | 99.0% (+13%) | active |
| 6 | U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and coin vs its 50-day average under · 5m | 5 min | $13803.16 | +38.0% | 21 | 0.23 | 76.2% | 4.9 | -6.1% | -1.95% | 40.78% | — | — | — / — / — | 99.8% (+20%) | new idea (not added) |
| 7 | X121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 | 5 min | $13796.13 | +38.0% | 47 | 0.52 | 63.8% | 2.06 | -10.2% | 4.24% | 32.35% | — | — | — / — / — | 98.5% (+11%) | active |
| 8 | N121106. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x1.5 | 5 min | $13787.96 | +37.9% | 44 | 0.49 | 59.1% | 2.3 | -6.4% | 1.57% | 35.74% | — | — | — / — / — | 98.6% (+11%) | retired |
| 9 | N121108. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $13772.85 | +37.7% | 39 | 0.43 | 59.0% | 2.36 | -6.5% | 0.38% | 37.21% | — | — | — / — / — | 99.3% (+11%) | retired |
| 10 | R121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13723.92 | +37.2% | 44 | 0.49 | 59.1% | 2.28 | -6.4% | 1.6% | 35.07% | — | — | — / — / — | 98.6% (+11%) | active |
| 11 | N121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x0.75 | 5 min | $13723.92 | +37.2% | 44 | 0.49 | 59.1% | 2.28 | -6.4% | 1.6% | 35.07% | — | — | — / — / — | 98.6% (+11%) | retired |
| 12 | N121110. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · sweep: stop x1.5 | 5 min | $13591.21 | +35.9% | 59 | 0.66 | 52.5% | 1.98 | -14.4% | 3.65% | 31.12% | — | — | — / — / — | 98.7% (+11%) | retired |
| 13 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13389.36 | +33.9% | 64 | 0.71 | 50.0% | 1.84 | -13.7% | 2.24% | 30.96% | — | — | — / — / — | 98.7% (+10%) | active |
| 14 | K121101. Short: big-swing signs: day of the week (0 = Monday, UTC) 2 to 3 and Bitcoin ETF (IBIT) today +0.9% or m · 5m | 5 min | $13364.83 | +33.6% | 14 | 0.16 | 78.6% | 7.08 | -6.0% | 3.51% | 29.11% | — | — | — / — / — | — | new idea (not added) |
| 15 | N121109. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · sweep: stop x0.75 | 5 min | $12977.19 | +29.8% | 64 | 0.71 | 48.4% | 1.73 | -13.6% | -0.36% | 30.24% | — | — | — / — / — | 97.8% (+6%) | retired |
| 16 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $12946.32 | +29.5% | 61 | 0.68 | 65.6% | 1.88 | -7.0% | 1.59% | 27.43% | — | — | — / — / — | 99.4% (+10%) | active |
| 17 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12919.91 | +29.2% | 81 | 0.9 | 56.8% | 1.57 | -17.4% | -3.92% | 34.48% | — | — | — / — / — | 98.6% (+13%) | active |
| 18 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12799.88 | +28.0% | 96 | 1.07 | 47.9% | 1.48 | -10.9% | -0.41% | 28.52% | — | — | — / — / — | 98.0% (+9%) | active |
| 19 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $12781.43 | +27.8% | 77 | 0.86 | 53.2% | 1.59 | -18.8% | -3.69% | 32.71% | — | — | — / — / — | 97.3% (+7%) | active |
| 20 | R121103. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · up/down market only | 15 min | $12780.40 | +27.8% | 73 | 0.81 | 50.7% | 1.58 | -7.4% | 5.63% | 21.0% | — | — | — / — / — | 97.1% (+3%) | active |
| 21 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12656.20 | +26.6% | 70 | 0.78 | 50.0% | 1.53 | -8.7% | 6.09% | 19.3% | — | — | — / — / — | 94.7% (-1%) | active |
| 22 | MD1. Contest rules, up market only | 15 min | $12505.55 | +25.1% | 64 | 0.71 | 40.6% | 1.57 | -12.0% | 25.06% | 0.0% | 40.6% | 35.9% | 29.7% / 10.9% / 23.4% | 86.4% (-11%) | active |
| 23 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12435.15 | +24.4% | 35 | 0.39 | 54.3% | 2.27 | -4.9% | 15.87% | 7.32% | 40.0% | 42.9% | 45.7% / 22.9% / 20.0% | 98.0% (+5%) | active |
| 24 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12398.60 | +24.0% | 34 | 0.38 | 73.5% | 5.9 | -4.8% | 2.59% | 20.85% | — | — | — / — / — | 100.0% (+13%) | active |
| 25 | N121107. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x0.5 | 5 min | $12393.52 | +23.9% | 55 | 0.61 | 49.1% | 1.65 | -6.3% | 0.38% | 23.47% | — | — | — / — / — | 94.4% (-0%) | retired |
| 26 | RS121010. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · exit: hold 24h, stop x1.5 | 5 min | $12272.23 | +22.7% | 32 | 0.36 | 56.2% | 2.47 | -4.2% | 18.56% | 3.51% | 37.5% | 43.8% | 31.2% / 21.9% / 28.1% | 97.4% (+3%) | active |
| 27 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12270.61 | +22.7% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.23% | 7.42% | 42.4% | 39.4% | 45.5% / 21.2% / 21.2% | 95.6% (+2%) | active |
| 28 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12240.50 | +22.4% | 85 | 0.94 | 60.0% | 1.46 | -16.7% | -1.85% | 24.71% | — | — | — / — / — | 97.0% (+4%) | active |
| 29 | RV26121124. Current bot, looks every 5 min · fix: trade only in an uptrend | 5 min | $12230.69 | +22.3% | 71 | 0.79 | 38.0% | 1.43 | -16.2% | 22.31% | 0.0% | 45.1% | 35.2% | 29.6% / 8.5% / 26.8% | 78.8% (-15%) | new idea (not added) |
| 30 | S121133. Short: Double bottom · 15m | 15 min | $12170.22 | +21.7% | 33 | 0.37 | 48.5% | 2.15 | -9.9% | 0.63% | 20.95% | — | — | — / — / — | 97.2% (+3%) | new idea (not added) |
| 31 | N121112. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · sweep: time limit x2 | 5 min | $12166.14 | +21.7% | 54 | 0.6 | 48.1% | 1.5 | -17.9% | -11.12% | 36.89% | — | — | — / — / — | 92.4% (-4%) | retired |
| 32 | U121102. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -9.2% and MicroStrategy stock today -0.3% to +2 · 15m | 15 min | $12146.43 | +21.5% | 11 | 0.12 | 81.8% | 4.47 | -5.2% | -0.46% | 22.03% | — | — | — / — / — | — | new idea (not added) |
| 33 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12069.28 | +20.7% | 65 | 0.72 | 49.2% | 1.4 | -19.6% | -10.07% | 34.21% | — | — | — / — / — | 92.5% (-3%) | active |
| 34 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11970.18 | +19.7% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 11.46% | 7.39% | 46.4% | 39.3% | 60.7% / 21.4% / 10.7% | 94.5% (-1%) | active |
| 35 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11962.95 | +19.6% | 89 | 0.99 | 40.4% | 1.24 | -19.6% | 37.94% | -13.27% | 36.0% | 44.9% | 41.6% / 33.7% / 15.7% | 60.2% (-31%) | active |
| 36 | N121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x0.5 | 5 min | $11951.05 | +19.5% | 71 | 0.79 | 53.5% | 1.53 | -9.2% | -3.26% | 23.54% | — | — | — / — / — | 93.1% (-2%) | retired |
| 37 | S121124. Short: Daily trend: new 20-day high · 15m | 15 min | $11925.68 | +19.3% | 18 | 0.2 | 66.7% | 2.57 | -7.7% | 0.65% | 18.49% | — | — | — / — / — | — | new idea (not added) |
| 38 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11924.04 | +19.2% | 62 | 0.69 | 50.0% | 1.65 | -5.1% | 17.75% | 1.27% | 41.0% | 41.0% | 45.2% / 27.4% / 17.7% | 88.7% (-6%) | active |
| 39 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11923.66 | +19.2% | 55 | 0.61 | 40.0% | 1.57 | -5.4% | 17.76% | 1.25% | 46.3% | 31.5% | 49.1% / 25.5% / 16.4% | 88.5% (-6%) | active |
| 40 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11884.38 | +18.8% | 78 | 0.87 | 46.2% | 1.35 | -19.2% | -5.78% | 26.13% | — | — | — / — / — | 90.3% (-6%) | active |
| 41 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11818.44 | +18.2% | 28 | 0.31 | 50.0% | 1.99 | -5.2% | 17.5% | 0.58% | 46.4% | 42.9% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | active |
| 42 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11814.44 | +18.1% | 57 | 0.63 | 42.1% | 1.36 | -23.0% | -17.88% | 43.87% | — | — | — / — / — | 86.9% (-9%) | active |
| 43 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11695.43 | +16.9% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 16.95% | — | — | — / — / — | 81.5% (-9%) | active |
| 44 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11651.76 | +16.5% | 103 | 1.14 | 51.5% | 1.31 | -19.5% | -6.92% | 25.18% | — | — | — / — / — | 90.4% (-6%) | active |
| 45 | RV26121118. Contest bot rules, limit buys 0.5% lower · fix: let winners run (trailing stop) | 15 min | $11528.71 | +15.3% | 118 | 1.31 | 40.7% | 1.16 | -33.6% | 46.75% | -21.44% | 33.9% | 44.9% | 35.0% / 4.2% / 28.3% | 42.6% (-41%) | new idea (not added) |
| 46 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11502.95 | +15.0% | 34 | 0.38 | 52.9% | 1.88 | -6.0% | 16.21% | -1.02% | 44.1% | 44.1% | 52.9% / 23.5% / 11.8% | 92.2% (-2%) | active |
| 47 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $11498.68 | +15.0% | 33 | 0.37 | 54.5% | 1.78 | -8.7% | 6.09% | 8.39% | — | — | — / — / — | 94.0% (-1%) | active |
| 48 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11466.52 | +14.7% | 37 | 0.41 | 51.4% | 1.43 | -12.3% | 2.93% | 11.4% | — | — | — / — / — | 89.9% (-6%) | active |
| 49 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11466.52 | +14.7% | 37 | 0.41 | 51.4% | 1.43 | -12.3% | 2.93% | 11.4% | — | — | — / — / — | 89.9% (-6%) | active |
| 50 | M. Big breakouts | 5 min | $11463.51 | +14.6% | 47 | 0.52 | 40.4% | 1.36 | -19.1% | 33.54% | -14.16% | 28.3% | 37.0% | 27.7% / 8.5% / 10.6% | 70.2% (-18%) | active |
| 51 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11430.83 | +14.3% | 34 | 0.38 | 67.6% | 3.25 | -3.9% | -0.72% | 15.14% | — | — | — / — / — | 99.6% (+6%) | active |
| 52 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11406.42 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.44% | 13.57% | — | — | — / — / — | 84.4% (-9%) | active |
| 53 | S121112. Short: Breakout 19-candle high, 2.0x volume · 15m · Asia only · 4-hour chart | 15 min | $11400.21 | +14.0% | 19 | 0.21 | 26.3% | 1.54 | -10.2% | 5.78% | 7.77% | — | — | — / — / — | — | new idea (not added) |
| 54 | LV2. Short: Triple top · 1-hour chart | 15 min | $11363.05 | +13.6% | 112 | 1.24 | 48.2% | 1.22 | -28.1% | -14.44% | 32.81% | — | — | — / — / — | 87.4% (-10%) | active |
| 55 | RV26121123. Current bot, looks every 5 min · fix: trade not in a downtrend | 5 min | $11362.21 | +13.6% | 109 | 1.21 | 36.7% | 1.18 | -22.2% | 15.56% | -1.67% | 39.4% | 35.8% | 28.4% / 5.5% / 22.9% | 59.2% (-28%) | new idea (not added) |
| 56 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11319.56 | +13.2% | 58 | 0.64 | 43.1% | 1.44 | -7.2% | 16.66% | -2.97% | 44.8% | 43.1% | 48.3% / 22.4% / 15.5% | 82.0% (-9%) | active |
| 57 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11319.36 | +13.2% | 41 | 0.46 | 43.9% | 1.32 | -11.3% | 0.0% | 13.19% | — | — | — / — / — | 81.2% (-10%) | active |
| 58 | RV26121101. Looser breakout, every 5 min · fix: the exit its own trades liked best (target 3R, stop x2) | 5 min | $11288.72 | +12.9% | 118 | 1.31 | 39.8% | 1.14 | -32.8% | 37.11% | -17.67% | 23.1% | 39.3% | 29.4% / 1.7% / 19.3% | 45.7% (-40%) | new idea (not added) |
| 59 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11277.28 | +12.8% | 49 | 0.54 | 38.8% | 1.35 | -7.4% | 17.5% | -4.02% | 38.8% | 44.9% | 59.2% / 22.4% / 8.2% | 78.1% (-12%) | active |
| 60 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11248.50 | +12.5% | 58 | 0.64 | 43.1% | 1.43 | -6.9% | 16.21% | -3.21% | 39.7% | 44.8% | 48.3% / 20.7% / 15.5% | 81.3% (-9%) | active |
| 61 | S120823. Bounce after a 7% drop · 5m | 5 min | $11220.48 | +12.2% | 25 | 0.28 | 56.0% | 1.62 | -10.3% | 20.69% | -7.03% | 36.0% | 28.0% | 32.0% / 24.0% / 40.0% | 73.8% (-13%) | active |
| 62 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11191.91 | +11.9% | 29 | 0.32 | 51.7% | 1.69 | -6.2% | 12.05% | -0.11% | 41.4% | 31.0% | 55.2% / 24.1% / 10.3% | 86.9% (-6%) | active |
| 63 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11151.00 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.5% | -7.92% | 21.1% | — | — | — / — / — | 80.2% (-13%) | active |
| 64 | RS121009. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · only in chop / up markets | 5 min | $11137.85 | +11.4% | 19 | 0.21 | 47.4% | 1.91 | -5.0% | 10.14% | 1.13% | 36.8% | 47.4% | 42.1% / 31.6% / 15.8% | — | active |
| 65 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $11089.05 | +10.9% | 69 | 0.77 | 39.1% | 1.19 | -20.2% | -8.5% | 21.19% | — | — | — / — / — | 77.1% (-15%) | active |
| 66 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11073.23 | +10.7% | 37 | 0.41 | 45.9% | 1.32 | -12.5% | -0.77% | 11.59% | — | — | — / — / — | 82.1% (-11%) | active |
| 67 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11020.96 | +10.2% | 69 | 0.77 | 39.1% | 1.17 | -20.8% | -8.99% | 21.09% | — | — | — / — / — | 74.2% (-17%) | active |
| 68 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10851.97 | +8.5% | 26 | 0.29 | 38.5% | 1.5 | -13.7% | 2.31% | 6.07% | 23.1% | 30.8% | 7.7% / 0.0% / 42.3% | 75.5% (-11%) | active |
| 69 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.09 | +8.3% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 70 | RS121008. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more · 1-hour chart · exit: target 3R | 5 min | $10811.01 | +8.1% | 33 | 0.37 | 51.5% | 1.44 | -8.6% | 5.14% | 2.83% | 24.2% | 33.3% | 42.4% / 3.0% / 15.2% | 70.9% (-12%) | active |
| 71 | MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 5 min | $10803.14 | +8.0% | 25 | 0.28 | 44.0% | 1.21 | -23.8% | 8.03% | 0.0% | 4.0% | 4.0% | 16.0% / 0.0% / 8.0% | 61.4% (-27%) | active |
| 72 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10743.96 | +7.4% | 52 | 0.58 | 42.3% | 1.23 | -8.4% | 12.58% | -4.57% | 44.2% | 34.6% | 50.0% / 19.2% / 15.4% | 64.3% (-16%) | active |
| 73 | Q. Momentum burst | 5 min | $10664.49 | +6.6% | 305 | 3.39 | 43.6% | 1.05 | -23.6% | 16.14% | -8.17% | 38.3% | 40.3% | 34.1% / 7.2% / 37.4% | 39.3% (-43%) | active |
| 74 | MS1. Momentum +2.7% in 2 candles · market specialist: bull | 5 min | $10625.31 | +6.2% | 9 | 0.1 | 44.4% | 1.77 | -13.3% | 6.25% | 0.0% | 0.0% | 22.2% | 11.1% / 0.0% / 0.0% | — | active |
| 75 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10624.66 | +6.2% | 49 | 0.54 | 38.8% | 1.22 | -13.1% | 14.52% | -7.23% | 51.0% | 38.8% | 38.8% / 14.3% / 26.5% | 61.5% (-15%) | active |
| 76 | RS121011. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · only in up markets | 15 min | $10562.74 | +5.6% | 20 | 0.22 | 40.0% | 1.37 | -7.3% | 5.63% | 0.0% | — | — | — / — / — | 75.7% (-9%) | active |
| 77 | SK3. Short: stocks falling, coin turning down | 5 min | $10540.13 | +5.4% | 37 | 0.41 | 43.2% | 1.34 | -12.0% | -5.05% | 11.01% | — | — | — / — / — | 79.6% (-8%) | active |
| 78 | N121111. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · sweep: time limit x0.5 | 5 min | $10406.95 | +4.1% | 77 | 0.86 | 48.1% | 1.09 | -11.6% | -9.4% | 14.86% | — | — | — / — / — | 64.5% (-18%) | retired |
| 79 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10362.46 | +3.6% | 33 | 0.37 | 33.3% | 1.17 | -14.4% | 10.95% | -6.61% | 18.2% | 51.5% | 39.4% / 36.4% / 12.1% | 54.6% (-17%) | active |
| 80 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10271.55 | +2.7% | 35 | 0.39 | 62.9% | 1.99 | -2.4% | -1.01% | 3.76% | — | — | — / — / — | 94.6% (-0%) | active |
| 81 | MD2. Short: contest rules upside down, down market only | 15 min | $10199.07 | +2.0% | 81 | 0.9 | 48.1% | 1.02 | -12.6% | 0.0% | 1.99% | — | — | — / — / — | 57.9% (-19%) | active |
| 82 | LV7. Resistance break (3+ touches) · 1-hour chart | 15 min | $10189.12 | +1.9% | 92 | 1.02 | 29.3% | 1.03 | -25.3% | 21.1% | -15.86% | 34.8% | 38.0% | 35.9% / 7.6% / 26.1% | 37.8% (-34%) | active |
| 83 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.36 | +0.6% | 6 | 0.07 | 66.7% | 2.57 | -0.7% | 0.57% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 84 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10027.88 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 85 | TD1. Daily trend: new 20-day high | 15 min | $10017.47 | +0.2% | 18 | 0.2 | 33.3% | 1.01 | -18.9% | 0.17% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 86 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.27 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 87 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 88 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $9966.61 | -0.3% | 43 | 0.48 | 37.2% | 0.99 | -11.5% | 0.82% | -1.15% | — | — | — / — / — | 49.1% (-24%) | retired |
| 89 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.17 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | — | — | — / — / — | — | active |
| 90 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9842.01 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | — | — | — / — / — | — | active |
| 91 | LV12. Resistance break, line on the daily chart (2% touch) · 1-hour chart | 15 min | $9840.54 | -1.6% | 2 | 0.02 | 50.0% | 0.12 | -3.1% | 0.0% | -1.59% | 0.0% | 50.0% | 0.0% / 0.0% / 50.0% | — | active |
| 92 | LA. Contest bot rules, limit buys | 15 min | $9828.02 | -1.7% | 159 | 1.77 | 34.0% | 0.99 | -33.9% | 31.1% | -25.03% | 32.9% | 40.5% | 27.5% / 3.8% / 23.1% | 14.3% (-50%) | retired |
| 93 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9630.85 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.77% | 1.13% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 94 | MS3. Volume spike, Grok-style exit, held 48 h · market specialist: rising and flat markets | 5 min | $9629.87 | -3.7% | 37 | 0.41 | 35.1% | 0.79 | -12.4% | 0.83% | -4.49% | 13.5% | 13.5% | 29.7% / 0.0% / 13.5% | 29.0% (-16%) | active |
| 95 | LV8. Short: Support break (down) (3+ touches) · 1-hour chart | 15 min | $9613.34 | -3.9% | 91 | 1.01 | 37.4% | 0.91 | -18.6% | -8.7% | 5.3% | — | — | — / — / — | 38.6% (-24%) | active |
| 96 | LV10. Short: Breakdown retest (2+ touches) · 1-hour chart | 15 min | $9305.65 | -6.9% | 113 | 1.26 | 41.6% | 0.89 | -22.3% | -13.95% | 8.14% | — | — | — / — / — | 44.8% (-29%) | active |
| 97 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9283.20 | -7.2% | 34 | 0.38 | 26.5% | 0.81 | -16.1% | 1.0% | -8.08% | 41.2% | 38.2% | 38.2% / 32.4% / 23.5% | 36.5% (-29%) | retired |
| 98 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9011.76 | -9.9% | 22 | 0.24 | 31.8% | 0.53 | -19.6% | -9.88% | 0.0% | — | — | — / — / — | 15.4% (-22%) | active |
| 99 | LV6. Short: Triple-top neckline break (down) · 1-hour chart | 15 min | $8825.09 | -11.8% | 97 | 1.08 | 39.2% | 0.79 | -23.2% | -16.9% | 6.2% | — | — | — / — / — | 24.5% (-34%) | active |
| 100 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8783.24 | -12.2% | 46 | 0.51 | 41.3% | 0.85 | -39.4% | 2.81% | -14.57% | 2.2% | 4.4% | 14.9% / 0.0% / 8.5% | 17.9% (-52%) | active |
| 101 | LV5. Triple-bottom neckline break · 1-hour chart | 15 min | $8683.27 | -13.2% | 93 | 1.03 | 32.3% | 0.79 | -31.1% | 12.02% | -22.49% | 37.4% | 39.6% | 32.3% / 4.3% / 30.1% | 8.9% (-45%) | active |
| 102 | LV11. Resistance break, line on the 4-hour chart (1% touch) · 1-hour chart | 15 min | $8615.33 | -13.8% | 35 | 0.39 | 25.7% | 0.43 | -22.9% | -3.27% | -10.94% | 28.6% | 40.0% | 28.6% / 8.6% / 22.9% | 5.2% (-26%) | active |
| 103 | SR. Short: random entries (control) | 5 min | $8482.35 | -15.2% | 325 | 3.61 | 48.3% | 0.84 | -35.9% | -28.79% | 19.12% | — | — | — / — / — | 41.4% (-35%) | active |
| 104 | LV4. Short: Double top · 4-hour chart | 15 min | $8414.67 | -15.8% | 67 | 0.74 | 46.3% | 0.69 | -32.6% | -22.82% | 9.03% | — | — | — / — / — | 16.0% (-43%) | active |
| 105 | LV3. Double bottom · 4-hour chart | 15 min | $7351.72 | -26.5% | 67 | 0.74 | 32.8% | 0.64 | -35.6% | -4.83% | -22.75% | 12.1% | 33.3% | 7.2% / 0.0% / 13.0% | 4.2% (-51%) | active |
| 106 | L7. Random entries, limit buys (control) | 5 min | $7003.94 | -30.0% | 346 | 3.84 | 41.0% | 0.74 | -44.6% | -4.5% | -26.66% | 27.5% | 34.8% | 21.6% / 0.9% / 29.3% | 0.2% (-67%) | active |
| 107 | Y. Random entries (control) | 5 min | $5967.16 | -40.3% | 336 | 3.73 | 40.5% | 0.63 | -49.6% | -13.05% | -31.37% | 28.5% | 31.5% | 19.5% / 1.2% / 26.3% | 0.0% (-71%) | active |
| 108 | Z. Random entries, quick exits (control) | 5 min | $4826.60 | -51.7% | 1202 | 13.36 | 26.3% | 0.6 | -52.6% | -32.21% | -28.8% | 25.9% | 29.7% | 18.5% / 0.5% / 20.5% | 0.0% (-90%) | active |
| 109 | A. Current bot | 15 min | $402.88 | -19.4% | 202 | 2.24 | 32.7% | 0.85 | -43.8% | 8.44% | -25.69% | 34.2% | 36.2% | 26.1% / 6.9% / 24.1% | 1.7% (-66%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.74% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 25 | 44.0% | +7.62% | +7.17% | +0.11% / +7.47% | 80.0% | 6.9 | +3.65% | +8.3% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 51 | 51.0% | +5.46% | +5.05% | +0.19% / +6.24% | 60.8% | 3.44 | +1.49% | +8.5% | wins raw and in its run |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 180 | 11.7% | +5.17% | +4.68% | +3.12% / +5.39% | 78.3% | 3.83 | +4.57% | +38.0% | wins raw and in its run |
| K121101. Short: big-swing signs: day of the week (0 = Monday, UTC) 2  | 163 | 8.6% | +4.99% | +4.53% | +2.94% / +7.41% | 68.7% | 4.37 | +5.65% | +33.6% | wins raw and in its run |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 57 | 43.9% | +3.69% | +3.30% | +3.30% / — | 54.4% | 2.63 | +0.66% | +8.0% | beats random, not enough to win |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.07% | +2.10% / +4.65% | 73.5% | 6.41 | +3.08% | +24.0% | wins raw and in its run |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 352 | 11.9% | +3.25% | +2.80% | +2.01% / +3.67% | 57.1% | 2.55 | +2.58% | +41.3% | wins raw and in its run |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 416 | 11.3% | +2.58% | +2.12% | +0.89% / +3.59% | 59.9% | 2.32 | +2.10% | +38.0% | wins raw and in its run |
| N121102. Short: early signs of a drop: S&P 500 over the last hour (ma | 434 | 12.4% | +2.52% | +2.08% | +0.82% / +3.46% | 57.4% | 2.31 | +2.25% | +42.7% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 437 | 12.4% | +2.44% | +2.00% | +0.80% / +3.29% | 57.2% | 2.27 | +2.23% | +43.7% | wins raw and in its run |
| N121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 437 | 12.4% | +2.43% | +1.99% | +0.80% / +3.27% | 57.2% | 2.27 | +2.22% | +43.5% | wins raw and in its run |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 222 | 19.8% | +2.45% | +1.99% | +0.76% / +3.15% | 60.4% | 2.32 | +2.18% | +39.9% | wins raw and in its run |
| N121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 317 | 12.3% | +2.44% | +1.98% | +1.60% / +2.29% | 58.0% | 2.08 | +2.18% | +37.7% | wins raw and in its run |
| N121106. Short: early signs of a drop: S&P 500 over the last hour (ma | 326 | 13.5% | +2.33% | +1.87% | +1.74% / +1.98% | 58.9% | 2.1 | +1.96% | +37.9% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.87% | +1.16% / +3.01% | 67.6% | 3.26 | +1.89% | +14.3% | wins raw and in its run |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 330 | 13.3% | +2.30% | +1.85% | +1.63% / +2.02% | 58.8% | 2.1 | +1.94% | +37.2% | wins raw and in its run |
| N121105. Short: early signs of a drop: S&P 500 over the last hour (ma | 330 | 13.3% | +2.30% | +1.84% | +1.62% / +2.02% | 58.8% | 2.1 | +1.94% | +37.2% | wins raw and in its run |
| S121133. Short: Double bottom · 15m | 42 | 78.6% | +1.95% | +1.56% | +0.79% / +11.58% | 45.2% | 2.29 | +1.65% | +21.7% | beats random, not enough to win |
| U121102. Short: 1.5R-in-a-week signs: coin vs its 50-day average unde | 97 | 11.3% | +2.03% | +1.54% | -0.07% / +2.29% | 60.8% | 1.54 | +4.24% | +21.5% | wins raw and in its run |
| N121110. Short: early signs of a drop: S&P 500 over the last hour (ma | 311 | 19.0% | +1.97% | +1.50% | +0.43% / +3.53% | 55.0% | 1.86 | +1.65% | +35.9% | wins raw and in its run |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 502 | 12.2% | +1.90% | +1.47% | +0.98% / +1.99% | 63.1% | 2.07 | +1.35% | +29.5% | wins raw and in its run |
| N121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 527 | 13.5% | +1.88% | +1.45% | +0.25% / +2.79% | 54.8% | 2.09 | +0.89% | +19.5% | wins raw and in its run |
| LV4. Short: Double top · 4-hour chart | 281 | 23.8% | +1.92% | +1.44% | +0.91% / +2.74% | 57.7% | 1.62 | -0.75% | -15.8% | **hidden winner** |
| N121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 358 | 15.4% | +1.85% | +1.41% | +0.91% / +1.80% | 57.8% | 1.94 | +1.08% | +23.9% | wins raw and in its run |
| N121109. Short: early signs of a drop: S&P 500 over the last hour (ma | 324 | 19.8% | +1.73% | +1.26% | +0.24% / +3.15% | 52.8% | 1.73 | +1.37% | +29.8% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3641 | 33.0% | -0.10% | -0.51% | -0.41% / -0.69% | 27.8% | 0.51 | -0.49% | -51.7% | beats random, not enough to win |
| Y. Random entries (control) | 1808 | 18.6% | -0.32% | -0.74% | -0.46% / -1.25% | 38.3% | 0.61 | -0.76% | -40.3% | no better than random |
| A. Current bot | 1453 | 13.9% | -0.47% | -1.17% | -0.93% / -1.85% | 30.8% | 0.49 | -0.73% | -19.4% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.5%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +1.15% / +3.76% | +2.10% / +4.66% | target 2R | +2.44% / +3.61% | +1.32% | +3.61% / +4.21% / +3.66% |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 25 | 100.0% | +2.29% / — | +0.66% / — | hold 12h | +2.39% / — | — | — / — / — |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 47 | 100.0% | +1.81% / -1.70% | +0.37% / -4.25% | hold 12h | +2.03% / +0.06% | -1.13% | +0.06% / +0.06% / +0.06% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.18% / +3.03% | target 2R, stop x2 | +2.47% / +4.25% | +1.32% | +3.48% / +5.03% / +4.25% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.06% / +0.85% | target 2R, stop x2 | +2.58% / +3.75% | +1.32% | +1.92% / +4.45% / +3.75% |
| RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 33 | 73.7% | +0.65% / — | +1.51% / — | target 2R, stop x2 | +2.96% / — | — | — / — / — |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +0.87% / +2.09% | +0.88% / +3.61% | target 1.5R, stop x1.5 | +2.28% / +3.66% | +1.04% | +2.93% / +3.66% / +3.40% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.34% / +3.09% | +0.45% / +2.43% | target 1.5R, stop x2 | +0.43% / +2.73% | +0.07% | +1.32% / +3.04% / +2.73% |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | 70.8% | +1.73% / +1.72% | +1.39% / +3.17% | target 3R | +2.31% / +5.36% | -0.14% | +5.36% / +5.92% / +5.97% |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +3.09% | +1.35% / +2.43% | target 1.5R, stop x2 | +0.55% / +2.73% | +0.07% | +0.69% / +3.04% / +2.73% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +3.09% | +1.35% / +2.43% | target 1.5R, stop x2 | +0.55% / +2.73% | +0.07% | +0.69% / +3.04% / +2.73% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.69% / — | +2.14% / — | hold 12h | +2.97% / — | — | — / — / — |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 63 | 68.9% | +1.39% / +2.66% | +0.89% / +1.85% | target 2R, stop x2 | +2.12% / +3.84% | -0.15% | +3.33% / +3.80% / +3.84% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 67.5% | +1.38% / +2.60% | +1.72% / +2.83% | target 2R, stop x2 | +2.09% / +3.86% | +0.07% | +3.29% / +3.58% / +3.86% |
| N121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 67.5% | +1.38% / +2.60% | +1.72% / +2.81% | target 2R, stop x2 | +2.09% / +3.83% | +0.07% | +3.26% / +3.56% / +3.83% |
| N121102. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 66.7% | +1.38% / +1.95% | +1.77% / +2.80% | target 3R | +2.13% / +3.38% | -0.06% | +3.38% / +3.48% / +4.42% |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 21 | 66.7% | +0.36% / +1.32% | +1.47% / +7.98% | target 1R, stop x2 | +0.84% / +6.84% | +0.10% | +4.27% / +7.38% / +6.84% |
| RS121010. Grok exit on volume spike (futures fees), 2.5x target · only | 32 | 66.7% | +2.82% / +1.81% | +2.22% / +1.57% | hold 24h | +2.58% / +1.12% | +0.24% | +1.12% / +1.33% / +2.61% |
| S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m ·  | 29 | 66.7% | +0.53% / +3.90% | +0.77% / +2.55% | target 2R, stop x1.5 | +2.29% / +4.01% | +0.08% | +3.69% / +4.01% / +3.86% |
| N121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 72 | 66.0% | +0.73% / +2.40% | +0.30% / +1.53% | target 1.5R, stop x1.5 | +1.43% / +2.99% | -0.48% | +3.60% / +2.99% / +4.82% |
| A. Current bot | 204 | 47.8% | +0.56% / -2.41% | -0.33% / -1.73% | target 3R, stop x2 | +0.04% / -3.16% | -1.23% | -2.19% / -2.17% / -3.16% |
| Z. Random entries, quick exits (control) | 1205 | 43.3% | +0.17% / -0.94% | -0.41% / -0.66% | hold 24h, stop x2 | -0.36% / -1.39% | -0.64% | -0.94% / -0.91% / -1.39% |
| Y. Random entries (control) | 339 | 41.6% | +0.51% / -1.02% | -0.45% / -1.27% | hold 24h, stop x2 | -0.02% / -1.42% | -0.51% | -1.50% / -1.54% / -1.42% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.98% | 47.6% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.97% | 47.4% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121102. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.70% | +3.06% | 46.8% | 18.5% | 9.3% | 15.6% | 22.8 |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 42 | +7.30% | +3.44% | 48.4% | 19.0% | 11.9% | 13.0% | 28.5 |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.62% | +2.89% | 44.1% | 25.0% | 11.4% | 8.0% | 22.2 |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 21 | +8.92% | +5.57% | 62.5% | 9.5% | 4.8% | 25.0% | 47.4 |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 47 | +7.10% | +2.95% | 41.6% | 12.8% | 2.1% | 3.3% | 24.2 |
| N121106. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +5.67% | +2.64% | 46.6% | 6.8% | 4.5% | 19.2% | 20.5 |
| N121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 39 | +5.97% | +2.89% | 48.4% | 7.7% | 5.1% | 26.1% | 23.0 |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +5.65% | +2.60% | 46.1% | 6.8% | 4.5% | 19.2% | 20.5 |
| N121105. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +5.65% | +2.60% | 46.1% | 6.8% | 4.5% | 19.2% | 20.5 |
| N121110. Short: early signs of a drop: S&P 500 over the last hour (ma | 59 | +6.45% | +2.34% | 38.7% | 22.0% | 8.5% | 6.5% | 23.9 |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | +5.89% | +2.19% | 39.7% | 21.9% | 10.9% | 12.5% | 18.8 |
| N121109. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | +5.77% | +2.03% | 37.6% | 21.9% | 10.9% | 9.7% | 18.7 |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 61 | +4.53% | +1.85% | 42.3% | 14.8% | 4.9% | 12.5% | 16.8 |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 81 | +4.57% | +1.76% | 42.8% | 6.2% | 3.7% | 8.7% | 11.5 |
| X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 96 | +5.58% | +1.80% | 33.0% | 14.6% | 8.3% | 10.9% | 17.8 |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 77 | +5.78% | +1.97% | 36.7% | 20.8% | 9.1% | 17.1% | 20.2 |
| R121103. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 73 | +5.91% | +1.98% | 34.5% | 17.8% | 11.0% | 10.8% | 20.3 |
| S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 70 | +7.52% | +1.83% | 25.9% | 32.9% | 12.9% | 8.6% | 28.8 |
| Y. Random entries (control) | 336 | +3.04% | -0.47% | -12.1% | 11.9% | 2.4% | 10.3% | 7.7 |
| Z. Random entries, quick exits (control) | 1202 | +1.46% | -0.18% | -4.6% | 0.9% | 0.0% | 0.6% | 1.8 |
| A. Current bot | 202 | +4.13% | -0.23% | 1.6% | 17.8% | 5.9% | 12.1% | 5.5 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (26); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121105. Short: early signs of a drop: S&P 500 over the last hou | 4.47 | 12.75 | 2.46 | 0.754 | -0.31 | 6.22% | 31.9% | 53.8% | -2.78% | -1.31% | 9.3 days |
| N121106. Short: early signs of a drop: S&P 500 over the last hou | 4.43 | 12.97 | 2.46 | 0.751 | -0.32 | 6.28% | 30.8% | 53.8% | -2.77% | -1.39% | 9.3 days |
| R121101. Short: early signs of a drop: S&P 500 over the last hou | 4.31 | 12.29 | 2.56 | 0.732 | -0.36 | 6.26% | 30.8% | 46.2% | -3.05% | -2.24% | 9.3 days |
| N121101. Short: early signs of a drop: S&P 500 over the last hou | 4.29 | 11.36 | 2.7 | 0.712 | -0.37 | 7.0% | 34.1% | 46.2% | -2.25% | -1.63% | 14.1 days |
| N121104. Short: early signs of a drop: S&P 500 over the last hou | 4.24 | 10.76 | 2.54 | 0.7 | -0.36 | 6.5% | 36.3% | 46.2% | -3.09% | -1.66% | 11.0 days |
| N121108. Short: early signs of a drop: S&P 500 over the last hou | 4.24 | 11.5 | 2.48 | 0.699 | -0.35 | 5.8% | 31.9% | 53.8% | -2.82% | -2.68% | 9.3 days |
| N121102. Short: early signs of a drop: S&P 500 over the last hou | 4.09 | 10.04 | 2.51 | 0.664 | -0.37 | 6.77% | 35.2% | 53.8% | -3.31% | -1.63% | 14.1 days |
| X121103. Short: early signs of a drop: S&P 500 over the last hou | 3.76 | 8.58 | 2.09 | 0.584 | -0.36 | 5.77% | 30.8% | 53.8% | -3.16% | -2.74% | 11.6 days |
| N121110. Short: early signs of a drop: S&P 500 over the last hou | 3.4 | 7.12 | 2.23 | 0.501 | -0.37 | 5.23% | 42.9% | 61.5% | -3.97% | -7.9% | 24.0 days |
| R121103. Short: Moving-average cross, any trend, Bitcoin-up only | 3.17 | 6.08 | 1.9 | 0.451 | -0.36 | 3.15% | 35.2% | 69.2% | -4.19% | -3.92% | 35.4 days |
| N121109. Short: early signs of a drop: S&P 500 over the last hou | 3.08 | 6.16 | 1.96 | 0.43 | -0.38 | 3.51% | 41.8% | 61.5% | -3.98% | -7.02% | 40.0 days |
| N121107. Short: early signs of a drop: S&P 500 over the last hou | 3.1 | 7.39 | 1.65 | 0.429 | -0.29 | 3.08% | 28.6% | 46.2% | -2.81% | -3.31% | 17.5 days |
| K121101. Short: big-swing signs: day of the week (0 = Monday, UT | 5.65 | 16.25 | 3.64 | 0.331 | -0.18 | 7.13% | 19.8% | 46.2% | -3.61% | 0.0% | 4.1 days |
| N121112. Short: early signs of a drop: S&P 500 over the last hou | 2.38 | 4.5 | 1.43 | 0.29 | -0.4 | 1.05% | 45.1% | 61.5% | -3.43% | -7.13% | 60.7 days |
| N121103. Short: early signs of a drop: S&P 500 over the last hou | 2.24 | 5.02 | 1.63 | 0.255 | -0.33 | 1.48% | 26.4% | 38.5% | -2.79% | -2.86% | 31.8 days |
| R121004. Short: early signs of a drop: S&P 500 over the last hou | 4.47 | 12.75 | 2.46 | 0.111 | -0.31 | 6.22% | 31.9% | 53.8% | -2.78% | -1.31% | 9.3 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.29 | 11.4 | 2.71 | 0.098 | -0.37 | 7.01% | 34.1% | 46.2% | -2.25% | -1.63% | 14.1 days |
| N121111. Short: early signs of a drop: S&P 500 over the last hou | 0.65 | 1.15 | 0.52 | 0.079 | -0.32 | -2.95% | 33.0% | 53.8% | -3.43% | -6.52% | 65.2 days |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.67 | 7.91 | 1.93 | 0.069 | 0.13 | 9.29% | 31.9% | 69.2% | -3.56% | -2.81% | 23.7 days |
| RS121010. Grok exit on volume spike (futures fees), 2.5x target · | 4.02 | 12.04 | 1.92 | 0.069 | -0.04 | 6.41% | 25.3% | 61.5% | -1.23% | -2.63% | 41.2 days |
| Y. Random entries (control) | -4.48 | -5.2 | -3.86 | 0.0 | 0.5 | -8.85% | 42.9% | 15.4% | -7.15% | -11.18% | 76.5 days |
| Z. Random entries, quick exits (control) | -8.57 | -9.09 | -9.07 | 0.0 | 0.27 | -19.53% | 20.9% | 7.7% | -6.84% | -11.28% | 76.6 days |
| A. Current bot | -1.59 | -2.68 | -2.05 | 0.0 | 0.28 | -2.12% | 34.1% | 23.1% | -4.69% | -11.71% | 73.3 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| R121001 | +43.7% | 100% of 4 | yes | stop x0.75: +43.5% |
| R121004 | +37.2% | 100% of 4 | yes | stop x1.5: +37.9% |
| W121006 | +33.9% | 100% of 4 | yes | stop x1.5: +35.9% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| R121101 | W121006 | market: down or chop | $+2979.50 / $+2666.40 | yes |
| R121102 | N120912 | market: down or chop | $+1888.82 / $+1735.41 | yes |
| R121103 | X121003 | market: up or down | $+2399.73 / $+2117.77 | yes |
