# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-12 to 2026-12-11) on 40 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 94 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | X121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $14724.63 | +47.2% | 47 | 0.52 | 63.8% | 2.34 | -10.0% | 4.72% | 40.61% | — | — | — / — / — | 99.0% (+16%) | active |
| 2 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14420.27 | +44.2% | 54 | 0.6 | 61.1% | 2.37 | -9.2% | 6.73% | 35.11% | — | — | — / — / — | 99.5% (+18%) | active |
| 3 | N121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x0.75 | 5 min | $14401.77 | +44.0% | 54 | 0.6 | 61.1% | 2.36 | -9.2% | 6.73% | 34.94% | — | — | — / — / — | 99.5% (+18%) | retired |
| 4 | N121102. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x1.5 | 5 min | $14313.64 | +43.1% | 54 | 0.6 | 59.3% | 2.24 | -8.6% | 6.74% | 34.1% | — | — | — / — / — | 99.5% (+16%) | retired |
| 5 | N121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x2 | 5 min | $14105.19 | +41.0% | 42 | 0.47 | 54.8% | 2.4 | -9.4% | -1.52% | 43.23% | — | — | — / — / — | 99.4% (+14%) | retired |
| 6 | N121106. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only · sweep: stop x1.5 | 5 min | $14052.58 | +40.5% | 41 | 0.46 | 61.0% | 2.67 | -8.1% | 5.25% | 33.51% | — | — | — / — / — | 99.4% (+13%) | retired |
| 7 | N121110. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 · sweep: stop x1.5 | 5 min | $13863.93 | +38.6% | 46 | 0.51 | 65.2% | 2.04 | -9.5% | 2.26% | 35.58% | — | — | — / — / — | 96.2% (+3%) | retired |
| 8 | R121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $13822.04 | +38.2% | 44 | 0.49 | 56.8% | 2.46 | -7.6% | 5.62% | 30.87% | — | — | — / — / — | 98.7% (+12%) | active |
| 9 | N121109. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 · sweep: stop x0.75 | 5 min | $13806.88 | +38.1% | 56 | 0.62 | 60.7% | 2.02 | -10.6% | 7.28% | 28.7% | — | — | — / — / — | 98.9% (+12%) | retired |
| 10 | U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and coin vs its 50-day average under · 5m | 5 min | $13804.47 | +38.0% | 21 | 0.23 | 76.2% | 4.91 | -6.1% | -1.94% | 40.78% | — | — | — / — / — | 99.8% (+20%) | new idea (not added) |
| 11 | N121108. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only · sweep: time limit x2 | 5 min | $13773.53 | +37.7% | 36 | 0.4 | 58.3% | 2.4 | -7.0% | 2.48% | 34.41% | — | — | — / — / — | 99.4% (+11%) | retired |
| 12 | X121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 | 5 min | $13769.41 | +37.7% | 47 | 0.52 | 63.8% | 2.06 | -10.2% | 4.72% | 31.49% | — | — | — / — / — | 98.5% (+11%) | active |
| 13 | R121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13698.02 | +37.0% | 45 | 0.5 | 60.0% | 2.36 | -6.4% | 2.49% | 33.66% | — | — | — / — / — | 99.3% (+13%) | active |
| 14 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13677.46 | +36.8% | 62 | 0.69 | 51.6% | 1.96 | -11.2% | 6.79% | 28.08% | — | — | — / — / — | 99.2% (+11%) | active |
| 15 | RV26121118. Contest bot rules, limit buys 0.5% lower · fix: trade only in an uptrend | 15 min | $13672.13 | +36.7% | 60 | 0.67 | 46.7% | 1.87 | -9.7% | 36.72% | 0.0% | 43.3% | 35.0% | 38.3% / 6.7% / 23.3% | 94.7% (-0%) | new idea (not added) |
| 16 | N121112. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 · sweep: time limit x2 | 5 min | $13645.02 | +36.5% | 36 | 0.4 | 61.1% | 2.14 | -11.6% | -6.45% | 45.85% | — | — | — / — / — | 97.6% (+6%) | retired |
| 17 | W121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13641.92 | +36.4% | 62 | 0.69 | 51.6% | 1.94 | -11.5% | 6.39% | 28.22% | — | — | — / — / — | 99.0% (+11%) | active |
| 18 | N121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only · sweep: stop x0.75 | 5 min | $13573.87 | +35.7% | 44 | 0.49 | 54.5% | 2.35 | -7.7% | 3.05% | 31.72% | — | — | — / — / — | 98.4% (+8%) | retired |
| 19 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13464.28 | +34.6% | 79 | 0.88 | 58.2% | 1.7 | -14.7% | 0.42% | 34.08% | — | — | — / — / — | 99.4% (+14%) | active |
| 20 | N121111. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 · sweep: time limit x0.5 | 5 min | $13402.33 | +34.0% | 69 | 0.77 | 59.4% | 1.98 | -9.4% | -3.69% | 39.16% | — | — | — / — / — | 99.1% (+12%) | retired |
| 21 | W121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only | 5 min | $13348.08 | +33.5% | 62 | 0.69 | 50.0% | 1.87 | -11.4% | 4.25% | 28.03% | — | — | — / — / — | 98.2% (+8%) | active |
| 22 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $13283.38 | +32.8% | 75 | 0.83 | 54.7% | 1.71 | -16.0% | -0.24% | 33.16% | — | — | — / — / — | 98.4% (+10%) | active |
| 23 | RV26121109. Current entries, wide exits · fix: trade only in an uptrend | 15 min | $13232.94 | +32.3% | 45 | 0.5 | 44.4% | 1.9 | -11.4% | 32.33% | 0.0% | 31.1% | 40.0% | 28.9% / 4.4% / 28.9% | 92.7% (-6%) | new idea (not added) |
| 24 | RV26121117. Contest bot rules, limit buys 0.5% lower · fix: trade not in a downtrend | 15 min | $13069.72 | +30.7% | 93 | 1.03 | 46.2% | 1.49 | -13.6% | 33.63% | -2.2% | 40.9% | 35.5% | 34.4% / 4.3% / 23.7% | 88.0% (-8%) | new idea (not added) |
| 25 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $13065.04 | +30.6% | 61 | 0.68 | 65.6% | 1.89 | -6.4% | 2.08% | 27.99% | — | — | — / — / — | 99.5% (+10%) | active |
| 26 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12934.98 | +29.4% | 83 | 0.92 | 61.4% | 1.61 | -13.9% | 2.79% | 25.84% | — | — | — / — / — | 98.6% (+10%) | active |
| 27 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12906.20 | +29.1% | 98 | 1.09 | 48.0% | 1.46 | -10.9% | -0.56% | 29.78% | — | — | — / — / — | 96.7% (+4%) | active |
| 28 | R121103. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · up/down market only | 15 min | $12829.89 | +28.3% | 75 | 0.83 | 50.7% | 1.55 | -10.9% | 4.72% | 22.52% | — | — | — / — / — | 94.9% (-0%) | active |
| 29 | K121101. Short: big-swing signs: day of the week (0 = Monday, UTC) 2 to 3 and Bitcoin ETF (IBIT) today +0.9% or m · 5m | 5 min | $12791.49 | +27.9% | 16 | 0.18 | 68.8% | 4.0 | -6.0% | 3.52% | 23.57% | — | — | — / — / — | — | new idea (not added) |
| 30 | MD1. Contest rules, up market only | 15 min | $12635.33 | +26.4% | 64 | 0.71 | 40.6% | 1.6 | -11.9% | 26.35% | 0.0% | 40.6% | 35.9% | 29.7% / 10.9% / 23.4% | 87.4% (-10%) | active |
| 31 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12534.96 | +25.4% | 71 | 0.79 | 49.3% | 1.47 | -10.1% | 5.89% | 18.38% | — | — | — / — / — | 92.5% (-3%) | active |
| 32 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12509.46 | +25.1% | 64 | 0.71 | 51.6% | 1.58 | -16.5% | -4.39% | 30.83% | — | — | — / — / — | 96.4% (+2%) | active |
| 33 | RV26121108. Current entries, wide exits · fix: trade not in a downtrend | 15 min | $12466.40 | +24.7% | 72 | 0.8 | 41.7% | 1.43 | -16.6% | 27.89% | -2.52% | 29.2% | 38.9% | 27.8% / 2.8% / 23.6% | 82.5% (-14%) | new idea (not added) |
| 34 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12437.20 | +24.4% | 36 | 0.4 | 55.6% | 2.27 | -4.9% | 15.88% | 7.33% | 40.0% | 42.9% | 47.2% / 22.2% / 19.4% | 98.1% (+6%) | active |
| 35 | RV26121104. Looser breakout, every 5 min · fix: trade only in an uptrend | 5 min | $12411.05 | +24.1% | 68 | 0.76 | 45.6% | 1.54 | -11.6% | 24.11% | 0.0% | 44.1% | 26.5% | 27.9% / 7.4% / 23.5% | 88.5% (-8%) | new idea (not added) |
| 36 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12398.80 | +24.0% | 34 | 0.38 | 73.5% | 5.9 | -4.8% | 2.56% | 20.89% | — | — | — / — / — | 100.0% (+13%) | active |
| 37 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $12365.28 | +23.6% | 77 | 0.86 | 48.1% | 1.52 | -16.5% | -0.58% | 24.37% | — | — | — / — / — | 96.3% (+4%) | active |
| 38 | RS121010. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · exit: hold 24h, stop x1.5 | 5 min | $12281.71 | +22.8% | 32 | 0.36 | 56.2% | 2.47 | -4.2% | 18.56% | 3.59% | 37.5% | 43.8% | 33.3% / 21.2% / 27.3% | 97.4% (+3%) | active |
| 39 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12278.64 | +22.8% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 13.66% | 8.03% | 42.4% | 39.4% | 47.1% / 20.6% / 20.6% | 95.6% (+2%) | active |
| 40 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $12192.23 | +21.9% | 55 | 0.61 | 43.6% | 1.49 | -19.0% | -12.73% | 39.71% | — | — | — / — / — | 87.4% (-9%) | active |
| 41 | U121102. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -9.2% and MicroStrategy stock today -0.3% to +2 · 15m | 15 min | $12191.56 | +21.9% | 11 | 0.12 | 81.8% | 4.47 | -5.2% | -0.36% | 22.35% | — | — | — / — / — | — | new idea (not added) |
| 42 | S121133. Short: Double bottom · 15m | 15 min | $12096.37 | +21.0% | 33 | 0.37 | 48.5% | 2.15 | -9.9% | 0.95% | 19.82% | — | — | — / — / — | 97.2% (+4%) | active |
| 43 | RV26121114. Current bot, only when Bitcoin is trending up · fix: trade only in an uptrend | 15 min | $12033.55 | +20.3% | 50 | 0.56 | 46.0% | 1.64 | -14.2% | 20.34% | 0.0% | 30.0% | 40.0% | 26.0% / 12.0% / 24.0% | 86.3% (-8%) | new idea (not added) |
| 44 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11980.35 | +19.8% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 10.6% | 8.33% | 46.4% | 39.3% | 62.1% / 20.7% / 10.3% | 94.5% (-1%) | active |
| 45 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11974.23 | +19.7% | 89 | 0.99 | 40.4% | 1.24 | -20.0% | 37.96% | -13.2% | 36.0% | 44.9% | 42.2% / 33.3% / 15.6% | 60.2% (-31%) | active |
| 46 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11931.58 | +19.3% | 55 | 0.61 | 40.0% | 1.57 | -5.4% | 17.19% | 1.82% | 46.3% | 31.5% | 50.0% / 25.0% / 16.1% | 88.5% (-6%) | active |
| 47 | S121124. Short: Daily trend: new 20-day high · 15m | 15 min | $11926.85 | +19.3% | 18 | 0.2 | 66.7% | 2.57 | -7.7% | 1.15% | 17.92% | — | — | — / — / — | — | new idea (not added) |
| 48 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11926.15 | +19.3% | 63 | 0.7 | 50.8% | 1.65 | -5.1% | 17.76% | 1.28% | 41.0% | 41.0% | 46.0% / 27.0% / 17.5% | 90.1% (-5%) | active |
| 49 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11818.95 | +18.2% | 28 | 0.31 | 50.0% | 1.99 | -5.2% | 16.63% | 1.33% | 46.4% | 42.9% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | active |
| 50 | N121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x0.5 | 5 min | $11713.31 | +17.1% | 71 | 0.79 | 52.1% | 1.46 | -10.7% | -4.57% | 22.74% | — | — | — / — / — | 91.6% (-4%) | retired |
| 51 | H121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · US morning only | 5 min | $11702.92 | +17.0% | 42 | 0.47 | 47.6% | 1.66 | -8.2% | 5.89% | 10.52% | — | — | — / — / — | 91.8% (-3%) | retired |
| 52 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11676.86 | +16.8% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 16.77% | — | — | — / — / — | 81.5% (-9%) | active |
| 53 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11637.56 | +16.4% | 103 | 1.14 | 51.5% | 1.31 | -20.7% | -5.97% | 23.76% | — | — | — / — / — | 90.4% (-6%) | active |
| 54 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $11601.47 | +16.0% | 67 | 0.74 | 40.3% | 1.33 | -17.5% | -2.03% | 18.42% | — | — | — / — / — | 83.3% (-11%) | active |
| 55 | LV2. Short: Triple top · 1-hour chart | 15 min | $11573.29 | +15.7% | 115 | 1.28 | 48.7% | 1.24 | -27.4% | -12.77% | 32.68% | — | — | — / — / — | 90.4% (-8%) | active |
| 56 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11503.84 | +15.0% | 34 | 0.38 | 52.9% | 1.88 | -6.0% | 15.98% | -0.81% | 44.1% | 44.1% | 52.9% / 23.5% / 11.8% | 92.2% (-2%) | active |
| 57 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11482.53 | +14.8% | 67 | 0.74 | 40.3% | 1.3 | -18.0% | -2.96% | 18.33% | — | — | — / — / — | 82.9% (-12%) | active |
| 58 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11467.88 | +14.7% | 37 | 0.41 | 51.4% | 1.43 | -12.3% | 3.79% | 10.49% | — | — | — / — / — | 90.0% (-6%) | active |
| 59 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11467.88 | +14.7% | 37 | 0.41 | 51.4% | 1.43 | -12.3% | 3.79% | 10.49% | — | — | — / — / — | 90.0% (-6%) | active |
| 60 | M. Big breakouts | 5 min | $11465.37 | +14.7% | 47 | 0.52 | 40.4% | 1.36 | -19.1% | 33.56% | -14.15% | 27.7% | 38.3% | 27.7% / 8.5% / 10.6% | 70.3% (-18%) | active |
| 61 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11431.02 | +14.3% | 34 | 0.38 | 67.6% | 3.25 | -3.9% | -0.75% | 15.17% | — | — | — / — / — | 99.6% (+6%) | active |
| 62 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11407.47 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.9% | 13.06% | — | — | — / — / — | 84.4% (-9%) | active |
| 63 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11330.00 | +13.3% | 58 | 0.64 | 43.1% | 1.44 | -7.6% | 16.42% | -2.68% | 44.8% | 43.1% | 49.2% / 22.0% / 15.3% | 82.0% (-9%) | active |
| 64 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $11309.63 | +13.1% | 34 | 0.38 | 52.9% | 1.63 | -10.1% | 5.89% | 6.81% | — | — | — / — / — | 92.6% (-2%) | active |
| 65 | RS121101. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 1-hour chart · only in up / down markets | 15 min | $11288.23 | +12.9% | 67 | 0.74 | 49.3% | 1.28 | -22.0% | -11.29% | 27.25% | — | — | — / — / — | 84.3% (-10%) | active |
| 66 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11285.85 | +12.9% | 49 | 0.54 | 38.8% | 1.35 | -7.4% | 16.63% | -3.24% | 38.8% | 44.9% | 60.0% / 22.0% / 8.0% | 78.1% (-12%) | active |
| 67 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11258.20 | +12.6% | 41 | 0.46 | 43.9% | 1.32 | -11.3% | 0.0% | 12.58% | — | — | — / — / — | 81.2% (-10%) | active |
| 68 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11257.30 | +12.6% | 58 | 0.64 | 43.1% | 1.43 | -7.3% | 15.98% | -2.94% | 39.7% | 44.8% | 49.2% / 20.3% / 15.3% | 81.3% (-9%) | active |
| 69 | S120823. Bounce after a 7% drop · 5m | 5 min | $11220.86 | +12.2% | 25 | 0.28 | 56.0% | 1.62 | -10.3% | 20.7% | -7.03% | 36.0% | 28.0% | 32.0% / 24.0% / 40.0% | 73.8% (-13%) | active |
| 70 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11192.44 | +11.9% | 29 | 0.32 | 51.7% | 1.69 | -6.2% | 12.04% | -0.11% | 41.4% | 31.0% | 55.2% / 24.1% / 10.3% | 86.9% (-6%) | active |
| 71 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11152.24 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.5% | -7.21% | 20.19% | — | — | — / — / — | 80.2% (-13%) | active |
| 72 | RS121009. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · only in chop / up markets | 5 min | $11137.99 | +11.4% | 19 | 0.21 | 47.4% | 1.91 | -5.0% | 10.14% | 1.13% | 36.8% | 47.4% | 42.1% / 31.6% / 15.8% | — | active |
| 73 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11074.73 | +10.8% | 37 | 0.41 | 45.9% | 1.32 | -12.5% | -0.11% | 10.86% | — | — | — / — / — | 82.1% (-11%) | active |
| 74 | RS121102. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · 1-hour chart · only in up markets | 15 min | $11009.14 | +10.1% | 15 | 0.17 | 73.3% | 2.8 | -4.9% | 10.09% | 0.0% | — | — | — / — / — | — | active |
| 75 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10848.44 | +8.5% | 26 | 0.29 | 38.5% | 1.49 | -13.7% | 2.28% | 6.07% | 23.1% | 34.6% | 7.7% / 0.0% / 42.3% | 75.5% (-11%) | active |
| 76 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.15 | +8.3% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 77 | N121107. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only · sweep: time limit x0.5 | 5 min | $10813.60 | +8.1% | 53 | 0.59 | 50.9% | 1.26 | -9.6% | -6.03% | 15.07% | — | — | — / — / — | 76.3% (-11%) | retired |
| 78 | RS121008. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more · 1-hour chart · exit: target 3R | 5 min | $10812.96 | +8.1% | 34 | 0.38 | 52.9% | 1.44 | -8.6% | 4.59% | 3.39% | 24.2% | 33.3% | 44.1% / 2.9% / 14.7% | 71.1% (-12%) | active |
| 79 | MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 5 min | $10803.12 | +8.0% | 25 | 0.28 | 44.0% | 1.21 | -23.8% | 8.03% | 0.0% | 4.0% | 4.0% | 16.0% / 0.0% / 8.0% | 61.4% (-27%) | active |
| 80 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10754.31 | +7.5% | 52 | 0.58 | 42.3% | 1.23 | -8.4% | 12.58% | -4.48% | 44.2% | 34.6% | 50.9% / 18.9% / 15.1% | 64.3% (-16%) | active |
| 81 | Q. Momentum burst | 5 min | $10699.15 | +7.0% | 304 | 3.38 | 43.8% | 1.05 | -23.6% | 15.61% | -7.46% | 38.2% | 40.5% | 34.4% / 7.2% / 37.4% | 43.3% (-42%) | active |
| 82 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10647.21 | +6.5% | 49 | 0.54 | 38.8% | 1.22 | -13.3% | 14.28% | -6.83% | 51.0% | 38.8% | 40.0% / 14.0% / 26.0% | 61.5% (-15%) | active |
| 83 | MS1. Momentum +2.7% in 2 candles · market specialist: bull | 5 min | $10625.75 | +6.3% | 9 | 0.1 | 44.4% | 1.77 | -13.3% | 6.26% | 0.0% | 0.0% | 22.2% | 11.1% / 0.0% / 0.0% | — | active |
| 84 | RS121011. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · only in up markets | 15 min | $10472.04 | +4.7% | 22 | 0.24 | 40.9% | 1.26 | -10.9% | 4.72% | 0.0% | — | — | — / — / — | 70.8% (-12%) | active |
| 85 | SK3. Short: stocks falling, coin turning down | 5 min | $10461.69 | +4.6% | 38 | 0.42 | 42.1% | 1.24 | -12.0% | -5.05% | 10.18% | — | — | — / — / — | 75.7% (-11%) | active |
| 86 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10363.54 | +3.6% | 33 | 0.37 | 33.3% | 1.17 | -14.4% | 10.96% | -6.61% | 18.2% | 51.5% | 39.4% / 36.4% / 12.1% | 54.6% (-17%) | active |
| 87 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10271.74 | +2.7% | 35 | 0.39 | 62.9% | 1.99 | -2.4% | -1.01% | 3.77% | — | — | — / — / — | 94.6% (-0%) | active |
| 88 | LV7. Resistance break (3+ touches) · 1-hour chart | 15 min | $10192.24 | +1.9% | 92 | 1.02 | 29.3% | 1.03 | -25.3% | 21.12% | -15.85% | 34.8% | 38.0% | 35.9% / 7.6% / 26.1% | 37.8% (-34%) | active |
| 89 | MD2. Short: contest rules upside down, down market only | 15 min | $10146.70 | +1.5% | 82 | 0.91 | 48.8% | 1.03 | -12.6% | 0.0% | 1.47% | — | — | — / — / — | 58.9% (-17%) | retired |
| 90 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.36 | +0.6% | 6 | 0.07 | 66.7% | 2.57 | -0.7% | 0.57% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 91 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10027.83 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 92 | TD1. Daily trend: new 20-day high | 15 min | $10017.60 | +0.2% | 18 | 0.2 | 33.3% | 1.01 | -18.9% | 0.18% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | retired |
| 93 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.31 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 94 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | retired |
| 95 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.20 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | — | — | — / — / — | — | active |
| 96 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9842.04 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | — | — | — / — / — | — | active |
| 97 | LV12. Resistance break, line on the daily chart (2% touch) · 1-hour chart | 15 min | $9840.53 | -1.6% | 2 | 0.02 | 50.0% | 0.12 | -3.1% | 0.0% | -1.59% | 0.0% | 50.0% | 0.0% / 0.0% / 50.0% | — | active |
| 98 | LV8. Short: Support break (down) (3+ touches) · 1-hour chart | 15 min | $9680.06 | -3.2% | 91 | 1.01 | 37.4% | 0.91 | -18.6% | -7.82% | 5.01% | — | — | — / — / — | 38.6% (-24%) | active |
| 99 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.25 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.65% | 1.01% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 100 | MS3. Volume spike, Grok-style exit, held 48 h · market specialist: rising and flat markets | 5 min | $9630.38 | -3.7% | 37 | 0.41 | 35.1% | 0.79 | -12.4% | 0.54% | -4.22% | 13.5% | 13.5% | 29.7% / 0.0% / 13.5% | 29.0% (-16%) | active |
| 101 | RS121103. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart | 5 min | $9608.14 | -3.9% | 26 | 0.29 | 26.9% | 0.74 | -23.5% | 2.96% | -6.68% | 3.8% | 23.1% | 7.4% / 0.0% / 3.7% | 30.1% (-24%) | active |
| 102 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9506.92 | -4.9% | 20 | 0.22 | 35.0% | 0.72 | -16.5% | -4.93% | 0.0% | — | — | — / — / — | 27.3% (-18%) | active |
| 103 | LV10. Short: Breakdown retest (2+ touches) · 1-hour chart | 15 min | $9374.77 | -6.2% | 115 | 1.28 | 40.9% | 0.9 | -22.0% | -13.79% | 8.74% | — | — | — / — / — | 40.9% (-32%) | active |
| 104 | LV6. Short: Triple-top neckline break (down) · 1-hour chart | 15 min | $9110.00 | -8.9% | 97 | 1.08 | 39.2% | 0.83 | -21.1% | -15.03% | 7.21% | — | — | — / — / — | 28.2% (-31%) | active |
| 105 | LV5. Triple-bottom neckline break · 1-hour chart | 15 min | $8829.75 | -11.7% | 91 | 1.01 | 33.0% | 0.81 | -31.1% | 13.29% | -22.06% | 38.2% | 40.4% | 32.6% / 4.3% / 30.4% | 9.0% (-43%) | active |
| 106 | SR. Short: random entries (control) | 5 min | $8740.43 | -12.6% | 324 | 3.6 | 48.1% | 0.87 | -32.9% | -26.99% | 19.72% | — | — | — / — / — | 42.2% (-33%) | active |
| 107 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8709.86 | -12.9% | 47 | 0.52 | 40.4% | 0.82 | -39.4% | 2.81% | -15.28% | 2.2% | 4.4% | 14.6% / 0.0% / 8.3% | 15.5% (-54%) | active |
| 108 | LV11. Resistance break, line on the 4-hour chart (1% touch) · 1-hour chart | 15 min | $8617.83 | -13.8% | 35 | 0.39 | 25.7% | 0.44 | -22.9% | -3.25% | -10.93% | 28.6% | 40.0% | 28.6% / 8.6% / 22.9% | 5.2% (-26%) | active |
| 109 | LV4. Short: Double top · 4-hour chart | 15 min | $8538.06 | -14.6% | 68 | 0.76 | 47.1% | 0.73 | -32.2% | -21.54% | 8.83% | — | — | — / — / — | 20.2% (-41%) | active |
| 110 | LV3. Double bottom · 4-hour chart | 15 min | $7601.62 | -24.0% | 68 | 0.76 | 33.8% | 0.66 | -35.6% | -2.44% | -22.08% | 10.6% | 34.8% | 7.2% / 0.0% / 13.0% | 4.9% (-51%) | active |
| 111 | L7. Random entries, limit buys (control) | 5 min | $6391.90 | -36.1% | 345 | 3.83 | 40.0% | 0.68 | -46.2% | -11.05% | -28.14% | 28.9% | 33.9% | 22.2% / 0.6% / 28.2% | 0.0% (-70%) | active |
| 112 | Y. Random entries (control) | 5 min | $5916.15 | -40.8% | 335 | 3.72 | 38.5% | 0.63 | -48.3% | -12.46% | -32.42% | 30.4% | 30.1% | 21.7% / 0.9% / 26.7% | 0.0% (-71%) | active |
| 113 | Z. Random entries, quick exits (control) | 5 min | $4830.06 | -51.7% | 1199 | 13.32 | 26.3% | 0.6 | -52.9% | -31.62% | -29.36% | 26.0% | 29.8% | 18.3% / 0.5% / 21.2% | 0.0% (-90%) | active |
| 114 | A. Current bot | 15 min | $382.68 | -23.5% | 205 | 2.28 | 31.2% | 0.81 | -44.4% | 3.72% | -26.21% | 33.3% | 37.8% | 25.9% / 7.3% / 24.4% | 1.1% (-69%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.75% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 25 | 44.0% | +7.62% | +7.17% | +0.11% / +7.47% | 80.0% | 6.9 | +3.65% | +8.3% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 52 | 50.0% | +5.22% | +4.82% | -0.60% / +6.27% | 59.6% | 3.22 | +1.49% | +8.5% | wins raw and in its run |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 180 | 11.7% | +5.17% | +4.69% | +3.12% / +5.39% | 78.3% | 3.83 | +4.57% | +38.0% | wins raw and in its run |
| K121101. Short: big-swing signs: day of the week (0 = Monday, UTC) 2  | 189 | 8.5% | +4.08% | +3.62% | +2.94% / +4.48% | 63.0% | 3.3 | +4.41% | +27.9% | wins raw and in its run |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 57 | 43.9% | +3.69% | +3.30% | +3.30% / — | 54.4% | 2.63 | +0.66% | +8.0% | beats random, not enough to win |
| N121112. Short: early signs of a drop: S&P 500 over the last hour (ma | 323 | 11.1% | +3.74% | +3.26% | +2.37% / +4.44% | 63.8% | 2.83 | +2.56% | +36.5% | wins raw and in its run |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.07% | +2.10% / +4.65% | 73.5% | 6.41 | +3.08% | +24.0% | wins raw and in its run |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 352 | 11.9% | +3.26% | +2.80% | +2.02% / +3.67% | 57.1% | 2.55 | +2.58% | +41.0% | wins raw and in its run |
| N121106. Short: early signs of a drop: S&P 500 over the last hour (ma | 214 | 19.2% | +2.90% | +2.44% | +1.33% / +3.53% | 62.6% | 2.64 | +2.32% | +40.5% | wins raw and in its run |
| N121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 196 | 18.4% | +2.91% | +2.43% | +2.00% / +2.83% | 54.6% | 2.34 | +2.59% | +37.7% | wins raw and in its run |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 400 | 11.8% | +2.87% | +2.42% | +0.81% / +4.29% | 60.0% | 2.51 | +2.64% | +47.2% | wins raw and in its run |
| N121110. Short: early signs of a drop: S&P 500 over the last hour (ma | 387 | 11.9% | +2.83% | +2.37% | +0.75% / +4.32% | 60.7% | 2.49 | +2.15% | +38.6% | wins raw and in its run |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 222 | 19.8% | +2.60% | +2.14% | +1.07% / +3.15% | 60.8% | 2.42 | +2.08% | +38.2% | wins raw and in its run |
| N121105. Short: early signs of a drop: S&P 500 over the last hour (ma | 222 | 19.8% | +2.60% | +2.14% | +1.06% / +3.16% | 60.8% | 2.42 | +1.86% | +35.7% | wins raw and in its run |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 416 | 11.3% | +2.55% | +2.09% | +0.85% / +3.59% | 59.6% | 2.3 | +2.11% | +37.7% | wins raw and in its run |
| N121102. Short: early signs of a drop: S&P 500 over the last hour (ma | 434 | 12.4% | +2.53% | +2.08% | +0.83% / +3.46% | 57.4% | 2.31 | +2.25% | +43.1% | wins raw and in its run |
| N121109. Short: early signs of a drop: S&P 500 over the last hour (ma | 445 | 12.6% | +2.49% | +2.04% | +0.80% / +3.48% | 59.6% | 2.33 | +1.98% | +38.1% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 437 | 12.4% | +2.44% | +2.00% | +0.81% / +3.29% | 57.2% | 2.27 | +2.23% | +44.2% | wins raw and in its run |
| N121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 437 | 12.4% | +2.43% | +1.99% | +0.81% / +3.27% | 57.2% | 2.27 | +2.23% | +44.0% | wins raw and in its run |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 337 | 13.4% | +2.33% | +1.88% | +1.63% / +2.08% | 59.3% | 2.13 | +2.05% | +37.0% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.87% | +1.16% / +3.01% | 67.6% | 3.26 | +1.89% | +14.3% | wins raw and in its run |
| S121133. Short: Double bottom · 15m | 42 | 78.6% | +1.95% | +1.56% | +0.79% / +11.59% | 45.2% | 2.29 | +1.65% | +21.0% | beats random, not enough to win |
| RS121101. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 88 | 76.1% | +1.96% | +1.53% | +0.87% / +2.93% | 54.5% | 1.77 | +0.80% | +12.9% | wins raw and in its run |
| LV4. Short: Double top · 4-hour chart | 283 | 24.0% | +1.96% | +1.48% | +0.92% / +2.81% | 58.0% | 1.64 | -0.61% | -14.6% | **hidden winner** |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 503 | 12.1% | +1.89% | +1.46% | +0.95% / +2.00% | 63.0% | 2.05 | +1.36% | +30.6% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3644 | 32.9% | -0.10% | -0.51% | -0.41% / -0.71% | 27.6% | 0.5 | -0.50% | -51.7% | beats random, not enough to win |
| Y. Random entries (control) | 1807 | 18.5% | -0.33% | -0.75% | -0.47% / -1.25% | 37.9% | 0.61 | -0.76% | -40.8% | no better than random |
| A. Current bot | 1455 | 14.1% | -0.48% | -1.18% | -0.94% / -1.87% | 30.7% | 0.49 | -0.83% | -23.5% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 43.3%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +1.15% / +3.76% | +2.10% / +4.66% | target 2R | +2.44% / +3.61% | +1.32% | +3.61% / +4.21% / +3.66% |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 25 | 100.0% | +2.29% / — | +0.66% / — | hold 12h | +2.39% / — | — | — / — / — |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 48 | 100.0% | +1.81% / -1.62% | +0.37% / -4.52% | hold 12h | +2.03% / +0.00% | -1.09% | +0.00% / +0.00% / +0.00% |
| N121110. Short: early signs of a drop: S&P 500 over the last hour (ma | 48 | 84.6% | +1.43% / +2.04% | +1.29% / +3.38% | target 2R | +1.75% / +4.39% | -0.39% | +4.39% / +4.69% / +4.92% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.18% / +3.03% | target 2R, stop x2 | +2.47% / +4.25% | +1.32% | +3.48% / +5.03% / +4.25% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.06% / +0.85% | target 2R, stop x2 | +2.58% / +3.75% | +1.32% | +1.92% / +4.45% / +3.75% |
| N121106. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | 76.0% | +1.09% / +2.54% | +1.18% / +3.65% | target 2R | +2.59% / +4.21% | +1.48% | +4.21% / +5.32% / +4.67% |
| N121111. Short: early signs of a drop: S&P 500 over the last hour (ma | 71 | 73.7% | +0.63% / +3.13% | +0.55% / +2.74% | target 1.5R, stop x2 | +1.57% / +7.98% | -0.04% | +7.22% / +7.39% / +7.98% |
| N121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 38 | 73.1% | +0.62% / +3.25% | +2.00% / +3.19% | target 1R, stop x2 | +2.94% / +3.65% | +0.44% | +0.51% / +3.76% / +3.65% |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +0.73% / +2.02% | +0.69% / +3.61% | target 1.5R, stop x1.5 | +2.04% / +3.57% | +1.04% | +2.96% / +3.57% / +3.43% |
| RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 34 | 72.7% | +0.47% / — | +1.37% / — | target 2R, stop x2 | +2.44% / — | — | — / — / — |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.34% / +3.09% | +0.45% / +2.43% | target 1.5R, stop x2 | +0.43% / +2.73% | +0.07% | +1.32% / +3.04% / +2.73% |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | 70.8% | +1.73% / +1.72% | +1.39% / +3.17% | target 3R | +2.32% / +5.20% | -0.14% | +5.20% / +5.76% / +5.81% |
| N121105. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 70.6% | +0.73% / +2.02% | +0.27% / +3.60% | target 1.5R, stop x1.5 | +2.04% / +3.71% | +1.09% | +2.92% / +3.71% / +3.21% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +3.09% | +1.35% / +2.43% | target 1.5R, stop x2 | +0.56% / +2.73% | +0.07% | +0.70% / +3.04% / +2.73% |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +3.09% | +1.35% / +2.43% | target 1.5R, stop x2 | +0.56% / +2.73% | +0.07% | +0.70% / +3.04% / +2.73% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.69% / — | +2.14% / — | hold 12h | +2.98% / — | — | — / — / — |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 63 | 68.9% | +1.50% / +2.69% | +0.92% / +1.85% | target 2R, stop x2 | +2.29% / +3.76% | -0.15% | +3.37% / +3.72% / +3.76% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 68.3% | +1.38% / +2.64% | +1.72% / +2.83% | target 2R, stop x2 | +2.09% / +3.77% | +0.07% | +3.33% / +3.62% / +3.77% |
| N121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 68.3% | +1.38% / +2.64% | +1.72% / +2.81% | target 2R, stop x2 | +2.09% / +3.74% | +0.07% | +3.30% / +3.60% / +3.74% |
| A. Current bot | 207 | 46.4% | +0.45% / -2.40% | -0.40% / -1.85% | hold 12h, stop x1.5 | -0.03% / -2.18% | -1.25% | -2.21% / -2.18% / -2.19% |
| Y. Random entries (control) | 338 | 43.3% | +0.49% / -0.97% | -0.44% / -1.28% | hold 24h, stop x2 | -0.09% / -1.36% | -0.50% | -1.44% / -1.48% / -1.36% |
| Z. Random entries, quick exits (control) | 1202 | 43.3% | +0.16% / -0.91% | -0.40% / -0.69% | hold 24h, stop x2 | -0.36% / -1.36% | -0.67% | -0.93% / -0.91% / -1.36% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 47 | +7.79% | +3.66% | 47.3% | 12.8% | 2.1% | 6.7% | 24.8 |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.98% | 47.6% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.97% | 47.4% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121102. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.70% | +3.06% | 46.8% | 18.5% | 9.3% | 15.6% | 22.8 |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 42 | +7.30% | +3.44% | 48.4% | 19.0% | 11.9% | 13.0% | 28.5 |
| N121106. Short: early signs of a drop: S&P 500 over the last hour (ma | 41 | +7.25% | +3.06% | 42.7% | 24.4% | 9.8% | 4.0% | 26.7 |
| N121110. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | +7.43% | +3.09% | 41.8% | 2.2% | 0.0% | 0.0% | 24.8 |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.61% | +2.79% | 42.6% | 25.0% | 11.4% | 8.0% | 22.2 |
| N121109. Short: early signs of a drop: S&P 500 over the last hour (ma | 56 | +6.46% | +2.72% | 43.7% | 16.1% | 8.9% | 2.9% | 22.7 |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 21 | +8.92% | +5.57% | 62.5% | 9.5% | 4.8% | 25.0% | 47.4 |
| N121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 36 | +8.06% | +3.50% | 43.4% | 16.7% | 13.9% | 14.3% | 31.0 |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 47 | +7.10% | +2.95% | 41.6% | 12.8% | 2.1% | 3.3% | 24.2 |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +5.73% | +2.71% | 47.4% | 6.7% | 4.4% | 18.5% | 20.7 |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 62 | +6.07% | +2.32% | 38.6% | 22.6% | 11.3% | 12.5% | 19.7 |
| RV26121118. Contest bot rules, limit buys 0.5% lower · fix: trade only i | 60 | +6.61% | +1.85% | 28.0% | 16.7% | 5.0% | 3.6% | 7.7 |
| N121112. Short: early signs of a drop: S&P 500 over the last hour (ma | 36 | +8.46% | +3.60% | 43.8% | 11.1% | 5.6% | 4.5% | 30.4 |
| W121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 62 | +6.06% | +2.30% | 38.4% | 22.6% | 11.3% | 12.5% | 19.7 |
| N121105. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.45% | +2.54% | 39.9% | 25.0% | 11.4% | 4.2% | 19.7 |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 79 | +4.70% | +1.92% | 43.0% | 6.3% | 3.8% | 8.7% | 15.0 |
| N121111. Short: early signs of a drop: S&P 500 over the last hour (ma | 69 | +5.09% | +2.11% | 42.5% | 4.3% | 1.4% | 0.0% | 11.9 |
| Y. Random entries (control) | 335 | +3.09% | -0.46% | -10.9% | 12.8% | 3.6% | 9.3% | 6.7 |
| Z. Random entries, quick exits (control) | 1199 | +1.46% | -0.19% | -5.8% | 0.9% | 0.0% | 0.6% | 1.8 |
| A. Current bot | 205 | +4.08% | -0.33% | -0.9% | 17.1% | 5.9% | 10.9% | 4.9 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (21); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121101. Short: early signs of a drop: S&P 500 over the last hou | 4.33 | 11.45 | 2.7 | 0.777 | -0.37 | 6.99% | 34.1% | 53.8% | -2.25% | -1.63% | 14.1 days |
| N121108. Short: early signs of a drop: S&P 500 over the last hou | 4.24 | 11.24 | 2.39 | 0.769 | -0.33 | 6.05% | 35.2% | 53.8% | -2.69% | -4.78% | 14.5 days |
| N121104. Short: early signs of a drop: S&P 500 over the last hou | 4.22 | 10.69 | 2.54 | 0.754 | -0.36 | 6.33% | 36.3% | 46.2% | -3.09% | -1.66% | 11.0 days |
| X121103. Short: early signs of a drop: S&P 500 over the last hou | 4.24 | 10.47 | 2.33 | 0.752 | -0.42 | 7.04% | 34.1% | 53.8% | -3.07% | -2.55% | 8.8 days |
| N121102. Short: early signs of a drop: S&P 500 over the last hou | 4.13 | 10.13 | 2.51 | 0.732 | -0.37 | 6.75% | 35.2% | 53.8% | -3.31% | -1.63% | 14.1 days |
| N121106. Short: early signs of a drop: S&P 500 over the last hou | 3.99 | 10.17 | 2.58 | 0.716 | -0.35 | 6.52% | 31.9% | 46.2% | -4.28% | -5.68% | 11.3 days |
| N121105. Short: early signs of a drop: S&P 500 over the last hou | 3.9 | 10.69 | 2.19 | 0.7 | -0.36 | 5.14% | 30.8% | 46.2% | -3.09% | -1.73% | 14.8 days |
| N121109. Short: early signs of a drop: S&P 500 over the last hou | 3.88 | 9.27 | 2.36 | 0.677 | -0.36 | 5.65% | 31.9% | 53.8% | -3.26% | -1.89% | 9.2 days |
| N121110. Short: early signs of a drop: S&P 500 over the last hou | 3.65 | 8.27 | 1.94 | 0.623 | -0.4 | 5.32% | 33.0% | 53.8% | -3.06% | -3.18% | 14.8 days |
| N121111. Short: early signs of a drop: S&P 500 over the last hou | 3.44 | 8.15 | 2.44 | 0.576 | -0.36 | 4.76% | 26.4% | 46.2% | -2.79% | -2.45% | 21.3 days |
| W121105. Short: early signs of a drop: S&P 500 over the last hou | 3.45 | 7.35 | 2.07 | 0.576 | -0.37 | 4.46% | 39.6% | 61.5% | -3.92% | -6.65% | 21.9 days |
| N121112. Short: early signs of a drop: S&P 500 over the last hou | 3.38 | 6.97 | 2.02 | 0.559 | -0.4 | 4.81% | 33.0% | 53.8% | -5.05% | -5.39% | 26.2 days |
| H121101. Short: early signs of a drop: S&P 500 over the last hou | 2.44 | 4.52 | 1.38 | 0.362 | -0.25 | 1.72% | 30.8% | 53.8% | -3.86% | -4.23% | 30.1 days |
| N121103. Short: early signs of a drop: S&P 500 over the last hou | 2.03 | 4.43 | 1.5 | 0.271 | -0.32 | 0.79% | 25.3% | 38.5% | -2.8% | -2.85% | 33.4 days |
| N121107. Short: early signs of a drop: S&P 500 over the last hou | 1.21 | 2.71 | 0.8 | 0.145 | -0.29 | -1.45% | 22.0% | 38.5% | -2.66% | -3.4% | 34.3 days |
| K121101. Short: big-swing signs: day of the week (0 = Monday, UT | 4.77 | 11.86 | 2.76 | 0.113 | -0.18 | 5.57% | 19.8% | 46.2% | -3.61% | -2.97% | 7.5 days |
| R121004. Short: early signs of a drop: S&P 500 over the last hou | 4.43 | 12.63 | 2.64 | 0.06 | -0.31 | 6.07% | 31.9% | 53.8% | -2.78% | -1.54% | 9.3 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.33 | 11.5 | 2.71 | 0.057 | -0.37 | 7.0% | 34.1% | 53.8% | -2.25% | -1.63% | 14.1 days |
| N120912. Short: early signs of a drop: S&P 500 over the last hou | 3.83 | 7.83 | 2.57 | 0.047 | -0.29 | 5.92% | 47.3% | 69.2% | -3.78% | -6.96% | 22.1 days |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.68 | 7.92 | 1.93 | 0.04 | 0.13 | 9.35% | 33.0% | 69.2% | -3.56% | -2.81% | 23.7 days |
| Y. Random entries (control) | -4.85 | -5.47 | -3.73 | 0.0 | 0.5 | -9.0% | 44.0% | 15.4% | -7.21% | -11.27% | 76.9 days |
| Z. Random entries, quick exits (control) | -8.68 | -9.22 | -9.21 | 0.0 | 0.27 | -19.42% | 18.7% | 7.7% | -6.81% | -11.28% | 77.0 days |
| A. Current bot | -2.04 | -3.38 | -2.34 | 0.0 | 0.27 | -3.87% | 31.9% | 23.1% | -4.69% | -11.7% | 73.7 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| R121001 | +44.2% | 100% of 4 | yes | stop x0.75: +44.0% |
| R121101 | +38.2% | 100% of 4 | yes | stop x1.5: +40.5% |
| X121104 | +37.7% | 100% of 4 | yes | stop x1.5: +38.6% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H121101 | W121006 | US morning (8 AM-12 PM ET) | $+938.69 / $+2753.12 | no |
