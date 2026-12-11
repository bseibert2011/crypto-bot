# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-12 to 2026-12-11) on 40 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 95 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $15032.50 | +50.3% | 34 | 0.38 | 64.7% | 2.74 | -11.6% | -6.67% | 61.07% | 29.4% | 20.6% | — / — / — | 98.9% (+14%) | active |
| 2 | X121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $14715.26 | +47.1% | 47 | 0.52 | 63.8% | 2.34 | -10.0% | 3.9% | 41.63% | 29.8% | 23.4% | — / — / — | 99.0% (+16%) | active |
| 3 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14457.90 | +44.6% | 54 | 0.6 | 61.1% | 2.37 | -9.2% | 5.9% | 36.52% | 48.1% | 26.9% | — / — / — | 99.5% (+18%) | active |
| 4 | N121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x0.75 | 5 min | $14439.40 | +44.4% | 54 | 0.6 | 61.1% | 2.36 | -9.2% | 5.9% | 36.35% | 48.1% | 26.9% | — / — / — | 99.5% (+18%) | retired |
| 5 | N121106. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x1.5 | 5 min | $14343.92 | +43.4% | 54 | 0.6 | 59.3% | 2.24 | -8.6% | 5.91% | 35.43% | 48.1% | 25.0% | — / — / — | 99.5% (+16%) | retired |
| 6 | N121108. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x2 | 5 min | $14156.09 | +41.6% | 42 | 0.47 | 54.8% | 2.4 | -9.4% | -2.27% | 44.84% | 41.5% | 29.3% | — / — / — | 99.4% (+14%) | retired |
| 7 | R121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $14076.65 | +40.8% | 44 | 0.49 | 56.8% | 2.54 | -6.3% | 4.37% | 34.87% | 50.0% | 15.9% | — / — / — | 99.0% (+13%) | active |
| 8 | N121110. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only · sweep: stop x1.5 | 5 min | $14061.75 | +40.6% | 41 | 0.46 | 58.5% | 2.64 | -8.2% | 4.01% | 35.2% | 39.0% | 26.8% | — / — / — | 99.4% (+12%) | retired |
| 9 | T121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits | 5 min | $14034.89 | +40.4% | 49 | 0.54 | 57.1% | 2.25 | -7.6% | -1.27% | 42.15% | 35.4% | 31.2% | — / — / — | 99.2% (+14%) | active |
| 10 | R121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $13979.31 | +39.8% | 44 | 0.49 | 56.8% | 2.49 | -6.4% | 3.99% | 34.43% | 47.7% | 18.2% | — / — / — | 98.9% (+12%) | active |
| 11 | N121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $13962.23 | +39.6% | 50 | 0.56 | 60.0% | 1.95 | -9.2% | 4.64% | 33.43% | 40.0% | 18.0% | — / — / — | 97.1% (+5%) | retired |
| 12 | U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and coin vs its 50-day average under · 5m | 5 min | $13803.70 | +38.0% | 21 | 0.23 | 76.2% | 4.9 | -6.1% | -2.51% | 41.59% | 33.3% | 14.3% | — / — / — | 99.8% (+20%) | active |
| 13 | N121109. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only · sweep: stop x0.75 | 5 min | $13787.02 | +37.9% | 44 | 0.49 | 54.5% | 2.44 | -6.5% | 1.81% | 35.42% | 52.3% | 15.9% | — / — / — | 98.7% (+10%) | retired |
| 14 | N121112. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only · sweep: time limit x2 | 5 min | $13772.36 | +37.7% | 36 | 0.4 | 58.3% | 2.38 | -7.0% | 1.33% | 35.91% | 52.8% | 11.1% | — / — / — | 99.3% (+11%) | retired |
| 15 | X121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 | 5 min | $13760.41 | +37.6% | 47 | 0.52 | 63.8% | 2.06 | -10.2% | 3.9% | 32.44% | 40.4% | 8.5% | — / — / — | 98.5% (+11%) | active |
| 16 | R121107. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only · down/chop market only | 5 min | $13759.86 | +37.6% | 44 | 0.49 | 54.5% | 2.41 | -6.5% | 1.43% | 35.66% | 50.0% | 18.2% | — / — / — | 98.6% (+9%) | active |
| 17 | R121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13702.72 | +37.0% | 45 | 0.5 | 60.0% | 2.35 | -6.4% | 1.35% | 35.2% | 45.5% | 25.0% | — / — / — | 99.3% (+13%) | active |
| 18 | R121108. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 · down/chop market only | 5 min | $13565.68 | +35.7% | 57 | 0.63 | 61.4% | 2.03 | -7.1% | -1.82% | 38.17% | 42.1% | 29.8% | — / — / — | 99.6% (+14%) | active |
| 19 | RV26121134. Contest bot rules, limit buys · fix: trade only in an uptrend | 15 min | $13555.27 | +35.5% | 57 | 0.63 | 40.4% | 1.94 | -9.7% | 35.55% | 0.0% | 36.8% | 43.9% | 31.6% / 7.0% / 21.1% | 95.1% (+0%) | active |
| 20 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13453.81 | +34.5% | 64 | 0.71 | 50.0% | 1.84 | -13.7% | 2.31% | 31.5% | 45.3% | 17.2% | — / — / — | 98.7% (+10%) | active |
| 21 | W121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13363.36 | +33.6% | 64 | 0.71 | 50.0% | 1.81 | -13.9% | 1.95% | 31.08% | 43.8% | 17.2% | — / — / — | 98.7% (+9%) | active |
| 22 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $13049.09 | +30.5% | 61 | 0.68 | 65.6% | 1.88 | -7.0% | 1.25% | 28.88% | 46.7% | 25.0% | — / — / — | 99.4% (+10%) | active |
| 23 | W121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only | 5 min | $13014.21 | +30.1% | 64 | 0.71 | 48.4% | 1.72 | -13.8% | -0.66% | 31.01% | 45.3% | 17.2% | — / — / — | 97.9% (+6%) | active |
| 24 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12968.56 | +29.7% | 81 | 0.9 | 56.8% | 1.57 | -17.4% | -3.69% | 34.65% | 44.4% | 33.3% | — / — / — | 98.6% (+13%) | active |
| 25 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12858.54 | +28.6% | 96 | 1.07 | 49.0% | 1.45 | -10.7% | -2.68% | 32.13% | 37.9% | 31.6% | — / — / — | 97.3% (+7%) | active |
| 26 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $12842.26 | +28.4% | 77 | 0.86 | 53.2% | 1.59 | -18.8% | -3.94% | 33.69% | 44.0% | 28.0% | — / — / — | 97.3% (+7%) | active |
| 27 | R121103. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · up/down market only | 15 min | $12730.01 | +27.3% | 73 | 0.81 | 52.1% | 1.53 | -9.1% | 3.28% | 23.26% | 36.1% | 33.3% | — / — / — | 95.7% (+1%) | active |
| 28 | N121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $12723.87 | +27.2% | 68 | 0.76 | 58.8% | 1.77 | -8.6% | -2.63% | 30.68% | 37.9% | 15.2% | — / — / — | 97.8% (+7%) | retired |
| 29 | MD1. Contest rules, up market only | 15 min | $12723.11 | +27.2% | 64 | 0.71 | 40.6% | 1.63 | -11.9% | 27.23% | 0.0% | 40.6% | 39.1% | 28.1% / 10.9% / 25.0% | 88.8% (-8%) | active |
| 30 | W121103. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -1.1% or more | 5 min | $12501.77 | +25.0% | 34 | 0.38 | 47.1% | 2.25 | -5.4% | 18.26% | 5.71% | 44.1% | 35.3% | 48.6% / 20.0% / 20.0% | 96.7% (+4%) | active |
| 31 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12437.13 | +24.4% | 36 | 0.4 | 55.6% | 2.27 | -4.9% | 15.88% | 7.32% | 40.0% | 42.9% | 47.2% / 22.2% / 19.4% | 98.1% (+6%) | active |
| 32 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12398.11 | +24.0% | 34 | 0.38 | 73.5% | 5.9 | -4.8% | 2.01% | 21.54% | 17.6% | 20.6% | — / — / — | 100.0% (+13%) | active |
| 33 | RV26121187. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · fix: sell at 2x the risk (fixed target) | 5 min | $12385.84 | +23.9% | 74 | 0.82 | 55.4% | 1.52 | -19.3% | -9.79% | 37.29% | 52.1% | 28.8% | — / — / — | 96.7% (+3%) | new idea (not added) |
| 34 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12327.53 | +23.3% | 85 | 0.94 | 60.0% | 1.46 | -16.8% | -2.15% | 25.99% | 46.4% | 28.6% | — / — / — | 97.0% (+4%) | active |
| 35 | U121102. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -9.2% and MicroStrategy stock today -0.3% to +2 · 15m | 15 min | $12266.15 | +22.7% | 11 | 0.12 | 81.8% | 4.47 | -5.2% | -0.53% | 23.31% | 9.1% | 36.4% | — / — / — | — | new idea (not added) |
| 36 | RV26121170. Short: Daily trend: new 20-day high · 15m · fix: wider stop (x1.5) | 15 min | $12240.66 | +22.4% | 15 | 0.17 | 66.7% | 2.9 | -6.3% | 1.06% | 21.12% | 46.7% | 0.0% | — / — / — | — | new idea (not added) |
| 37 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12210.56 | +22.1% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.42% | 6.71% | 42.4% | 39.4% | 47.1% / 20.6% / 20.6% | 95.6% (+2%) | active |
| 38 | RS121010. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · exit: hold 24h, stop x1.5 | 5 min | $12195.83 | +22.0% | 32 | 0.36 | 56.2% | 2.47 | -4.2% | 18.56% | 2.87% | 37.5% | 43.8% | 33.3% / 21.2% / 27.3% | 97.4% (+3%) | active |
| 39 | S121133. Short: Double bottom · 15m | 15 min | $12101.71 | +21.0% | 33 | 0.37 | 48.5% | 2.15 | -9.9% | 0.08% | 20.92% | 33.3% | 45.5% | — / — / — | 97.2% (+4%) | active |
| 40 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12079.29 | +20.8% | 73 | 0.81 | 46.6% | 1.35 | -12.9% | -0.29% | 21.14% | 42.5% | 27.4% | — / — / — | 90.6% (-8%) | active |
| 41 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12057.37 | +20.6% | 66 | 0.73 | 50.0% | 1.45 | -19.6% | -10.33% | 34.46% | 47.7% | 27.7% | — / — / — | 95.4% (+0%) | active |
| 42 | N121107. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x0.5 | 5 min | $12024.99 | +20.2% | 71 | 0.79 | 53.5% | 1.53 | -9.2% | -3.55% | 24.67% | 47.8% | 18.8% | — / — / — | 93.1% (-2%) | retired |
| 43 | S121124. Short: Daily trend: new 20-day high · 15m | 15 min | $11926.78 | +19.3% | 18 | 0.2 | 66.7% | 2.57 | -7.7% | 1.03% | 18.05% | 44.4% | 5.6% | — / — / — | — | new idea (not added) |
| 44 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11925.38 | +19.2% | 63 | 0.7 | 50.8% | 1.65 | -5.1% | 17.39% | 1.59% | 41.0% | 41.0% | 46.0% / 27.0% / 17.5% | 90.1% (-5%) | active |
| 45 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11895.64 | +19.0% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 11.74% | 6.45% | 46.4% | 39.3% | 62.1% / 20.7% / 10.3% | 94.5% (-1%) | active |
| 46 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11887.88 | +18.9% | 89 | 0.99 | 40.4% | 1.24 | -20.1% | 37.95% | -13.83% | 36.0% | 44.9% | 42.2% / 33.3% / 15.6% | 60.1% (-31%) | active |
| 47 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11881.97 | +18.8% | 79 | 0.88 | 46.8% | 1.4 | -19.2% | -5.75% | 26.07% | 50.0% | 29.5% | — / — / — | 92.5% (-4%) | active |
| 48 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11862.85 | +18.6% | 55 | 0.61 | 40.0% | 1.57 | -5.4% | 17.95% | 0.57% | 46.3% | 31.5% | 50.0% / 25.0% / 16.1% | 88.5% (-6%) | active |
| 49 | RV26121183. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits · fix: let winners run (trailing stop) | 5 min | $11824.04 | +18.2% | 53 | 0.59 | 50.9% | 1.61 | -6.6% | 13.96% | 3.75% | 40.4% | 42.3% | 47.2% / 18.9% / 17.0% | 86.1% (-7%) | active |
| 50 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11818.46 | +18.2% | 28 | 0.31 | 50.0% | 1.99 | -5.2% | 17.78% | 0.35% | 46.4% | 42.9% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | active |
| 51 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11784.99 | +17.9% | 57 | 0.63 | 42.1% | 1.36 | -23.0% | -18.14% | 43.97% | 45.6% | 24.6% | — / — / — | 86.9% (-9%) | active |
| 52 | RV26121169. Short: Daily trend: new 20-day high · 15m · fix: let winners run (trailing stop) | 15 min | $11735.37 | +17.4% | 19 | 0.21 | 78.9% | 2.21 | -5.2% | 2.22% | 14.8% | 36.8% | 10.5% | — / — / — | — | new idea (not added) |
| 53 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11716.85 | +17.2% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 17.17% | 14.3% | 23.8% | — / — / — | 81.5% (-9%) | active |
| 54 | RV26121188. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · fix: let winners run (trailing stop) | 5 min | $11714.99 | +17.1% | 79 | 0.88 | 62.0% | 1.42 | -17.3% | -9.63% | 29.63% | 45.5% | 28.6% | — / — / — | 92.2% (-2%) | new idea (not added) |
| 55 | N121102. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11669.90 | +16.7% | 46 | 0.51 | 63.0% | 1.36 | -11.6% | 1.43% | 15.05% | 19.6% | 2.2% | — / — / — | 82.0% (-13%) | retired |
| 56 | RV26121167. Short: Daily trend: new 20-day high · 15m · fix: the exit its own trades liked best (target 3R) | 15 min | $11647.29 | +16.5% | 21 | 0.23 | 57.1% | 2.19 | -5.2% | -0.58% | 17.15% | 28.6% | 9.5% | — / — / — | 94.4% (-0%) | new idea (not added) |
| 57 | RV26121178. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower · fix: let winners run (trailing stop) | 5 min | $11617.79 | +16.2% | 42 | 0.47 | 50.0% | 1.65 | -6.8% | 16.08% | 0.08% | 41.5% | 43.9% | 40.5% / 9.5% / 26.2% | 85.5% (-6%) | active |
| 58 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11617.41 | +16.2% | 103 | 1.14 | 51.5% | 1.31 | -20.7% | -6.23% | 23.89% | 36.9% | 38.8% | — / — / — | 90.4% (-6%) | active |
| 59 | RV26121168. Short: Daily trend: new 20-day high · 15m · fix: sell at 2x the risk (fixed target) | 15 min | $11606.98 | +16.1% | 19 | 0.21 | 57.9% | 2.1 | -4.6% | -0.77% | 16.97% | 57.9% | 10.5% | — / — / — | — | new idea (not added) |
| 60 | LV2. Short: Triple top · 1-hour chart | 15 min | $11534.88 | +15.3% | 114 | 1.27 | 48.2% | 1.23 | -27.6% | -14.41% | 34.77% | 47.3% | 33.9% | — / — / — | 88.3% (-11%) | active |
| 61 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11503.56 | +15.0% | 34 | 0.38 | 52.9% | 1.88 | -6.0% | 15.98% | -0.82% | 44.1% | 44.1% | 52.9% / 23.5% / 11.8% | 92.2% (-2%) | active |
| 62 | S121112. Short: Breakout 19-candle high, 2.0x volume · 15m · Asia only · 4-hour chart | 15 min | $11482.97 | +14.8% | 19 | 0.21 | 26.3% | 1.54 | -10.2% | 6.02% | 8.31% | 36.8% | 10.5% | — / — / — | — | new idea (not added) |
| 63 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11467.82 | +14.7% | 37 | 0.41 | 51.4% | 1.43 | -12.3% | 3.08% | 11.25% | 37.8% | 8.1% | — / — / — | 90.0% (-6%) | active |
| 64 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11467.82 | +14.7% | 37 | 0.41 | 51.4% | 1.43 | -12.3% | 3.08% | 11.25% | 37.8% | 8.1% | — / — / — | 90.0% (-6%) | active |
| 65 | M. Big breakouts | 5 min | $11464.11 | +14.6% | 47 | 0.52 | 40.4% | 1.36 | -19.1% | 33.55% | -14.16% | 27.7% | 38.3% | 27.7% / 8.5% / 10.6% | 70.2% (-18%) | active |
| 66 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11430.35 | +14.3% | 34 | 0.38 | 67.6% | 3.25 | -3.9% | -1.3% | 15.81% | 32.4% | 14.7% | — / — / — | 99.6% (+6%) | active |
| 67 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11406.73 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.79% | 13.17% | 37.9% | 10.3% | — / — / — | 84.4% (-9%) | active |
| 68 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11312.16 | +13.1% | 42 | 0.47 | 45.2% | 1.32 | -11.3% | 0.0% | 13.12% | 46.3% | 26.8% | — / — / — | 82.0% (-10%) | retired |
| 69 | RV26121145. Short: contest rules upside down, down market only · fix: let winners run (trailing stop) | 15 min | $11281.79 | +12.8% | 51 | 0.57 | 62.7% | 1.37 | -10.6% | 0.0% | 12.82% | 37.3% | 33.3% | — / — / — | 84.8% (-7%) | active |
| 70 | RS121101. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 1-hour chart · only in up / down markets | 15 min | $11278.85 | +12.8% | 67 | 0.74 | 49.3% | 1.28 | -21.9% | -11.34% | 27.22% | 41.8% | 37.3% | — / — / — | 84.2% (-10%) | active |
| 71 | RV26121142. Short: contest rules upside down, down market only · fix: only the 11 biggest coins | 15 min | $11269.59 | +12.7% | 66 | 0.73 | 48.5% | 1.4 | -13.2% | 0.0% | 12.7% | 35.9% | 25.0% | — / — / — | 86.0% (-6%) | active |
| 72 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11260.83 | +12.6% | 58 | 0.64 | 43.1% | 1.44 | -7.7% | 16.42% | -3.27% | 44.8% | 43.1% | 49.2% / 22.0% / 15.3% | 82.0% (-9%) | retired |
| 73 | RV26121165. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · fix: bet the other way | 5 min | $11228.94 | +12.3% | 13 | 0.14 | 53.8% | 2.6 | -5.5% | 4.79% | 7.16% | 7.7% | 0.0% | — / — / — | — | new idea (not added) |
| 74 | S120823. Bounce after a 7% drop · 5m | 5 min | $11220.79 | +12.2% | 25 | 0.28 | 56.0% | 1.62 | -10.3% | 20.7% | -7.04% | 36.0% | 28.0% | 32.0% / 24.0% / 40.0% | 73.8% (-13%) | retired |
| 75 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11217.26 | +12.2% | 49 | 0.54 | 38.8% | 1.35 | -7.4% | 17.78% | -4.76% | 38.8% | 44.9% | 60.0% / 22.0% / 8.0% | 78.1% (-12%) | retired |
| 76 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11191.92 | +11.9% | 29 | 0.32 | 51.7% | 1.69 | -6.2% | 12.49% | -0.51% | 41.4% | 31.0% | 55.2% / 24.1% / 10.3% | 86.8% (-6%) | retired |
| 77 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11188.57 | +11.9% | 58 | 0.64 | 43.1% | 1.43 | -7.4% | 15.98% | -3.53% | 39.7% | 44.8% | 49.2% / 20.3% / 15.3% | 81.3% (-9%) | retired |
| 78 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11151.73 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.5% | -7.61% | 20.71% | 32.1% | 21.4% | — / — / — | 80.2% (-13%) | active |
| 79 | RS121009. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · only in chop / up markets | 5 min | $11137.45 | +11.4% | 19 | 0.21 | 47.4% | 1.91 | -5.0% | 10.13% | 1.13% | 36.8% | 47.4% | 42.1% / 31.6% / 15.8% | — | active |
| 80 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11074.53 | +10.8% | 37 | 0.41 | 45.9% | 1.32 | -12.5% | -0.98% | 11.84% | 43.2% | 5.4% | — / — / — | 82.1% (-11%) | retired |
| 81 | RS121102. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · 1-hour chart · only in up markets | 15 min | $11013.14 | +10.1% | 15 | 0.17 | 73.3% | 2.89 | -5.1% | 10.13% | 0.0% | 26.7% | 40.0% | — / — / — | — | active |
| 82 | RV26121166. Short: Daily trend: new 20-day high · 15m · fix: room for 3 trades at once | 15 min | $10904.81 | +9.1% | 48 | 0.53 | 56.2% | 1.31 | -10.9% | 1.56% | 7.37% | 37.5% | 16.7% | — / — / — | 82.9% (-8%) | active |
| 83 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10848.84 | +8.5% | 26 | 0.29 | 38.5% | 1.49 | -13.7% | 2.28% | 6.07% | 23.1% | 34.6% | 7.7% / 0.0% / 42.3% | 75.5% (-11%) | active |
| 84 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.16 | +8.3% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 85 | RS121008. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more · 1-hour chart · exit: target 3R | 5 min | $10812.62 | +8.1% | 34 | 0.38 | 52.9% | 1.44 | -8.6% | 4.59% | 3.38% | 24.2% | 33.3% | 44.1% / 2.9% / 14.7% | 71.1% (-12%) | active |
| 86 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $10811.91 | +8.1% | 36 | 0.4 | 47.2% | 1.34 | -12.9% | -0.29% | 8.43% | 33.3% | 30.6% | — / — / — | 85.3% (-7%) | active |
| 87 | MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 5 min | $10802.29 | +8.0% | 25 | 0.28 | 44.0% | 1.21 | -23.8% | 8.02% | 0.0% | 4.0% | 4.0% | 16.0% / 0.0% / 8.0% | 61.4% (-27%) | active |
| 88 | N121111. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only · sweep: time limit x0.5 | 5 min | $10743.90 | +7.4% | 53 | 0.59 | 50.9% | 1.23 | -10.6% | -7.29% | 15.88% | 61.5% | 9.6% | — / — / — | 72.4% (-12%) | retired |
| 89 | RV26121144. Short: contest rules upside down, down market only · fix: sell at 2x the risk (fixed target) | 15 min | $10720.59 | +7.2% | 57 | 0.63 | 42.1% | 1.15 | -11.4% | 0.0% | 7.21% | 44.6% | 25.0% | — / — / — | 64.3% (-17%) | active |
| 90 | MS1. Momentum +2.7% in 2 candles · market specialist: bull | 5 min | $10625.43 | +6.2% | 9 | 0.1 | 44.4% | 1.77 | -13.3% | 6.25% | 0.0% | 0.0% | 22.2% | 11.1% / 0.0% / 0.0% | — | active |
| 91 | RS121011. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · only in up markets | 15 min | $10327.60 | +3.3% | 20 | 0.22 | 45.0% | 1.2 | -9.1% | 3.28% | 0.0% | 30.0% | 40.0% | — / — / — | 64.3% (-11%) | active |
| 92 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10271.06 | +2.7% | 35 | 0.39 | 62.9% | 1.99 | -2.4% | -1.01% | 3.76% | 37.1% | 11.4% | — / — / — | 94.4% (-0%) | active |
| 93 | LV7. Resistance break (3+ touches) · 1-hour chart | 15 min | $10189.38 | +1.9% | 92 | 1.02 | 29.3% | 1.03 | -25.3% | 21.27% | -15.98% | 34.8% | 38.0% | 35.9% / 7.6% / 26.1% | 37.8% (-34%) | active |
| 94 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.25 | +0.6% | 6 | 0.07 | 66.7% | 2.57 | -0.7% | 0.57% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 95 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10027.80 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 96 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.30 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 97 | RS121106. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 4-hour chart | 15 min | $9918.89 | -0.8% | 54 | 0.6 | 46.3% | 0.97 | -24.7% | -14.1% | 15.47% | 22.6% | 30.2% | — / — / — | 56.3% (-25%) | active |
| 98 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.08 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | 100.0% | 0.0% | — / — / — | — | active |
| 99 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9841.92 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | 83.3% | 0.0% | — / — / — | — | active |
| 100 | LV12. Resistance break, line on the daily chart (2% touch) · 1-hour chart | 15 min | $9840.48 | -1.6% | 2 | 0.02 | 50.0% | 0.12 | -3.1% | 0.0% | -1.6% | 0.0% | 50.0% | 0.0% / 0.0% / 50.0% | — | active |
| 101 | RS121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · only in up markets | 5 min | $9708.72 | -2.9% | 21 | 0.23 | 33.3% | 0.83 | -13.7% | -2.91% | 0.0% | 38.1% | 19.0% | — / — / — | 43.3% (-14%) | active |
| 102 | LV8. Short: Support break (down) (3+ touches) · 1-hour chart | 15 min | $9697.43 | -3.0% | 91 | 1.01 | 37.4% | 0.91 | -18.6% | -8.72% | 6.24% | 44.4% | 26.7% | — / — / — | 38.6% (-24%) | active |
| 103 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.76 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.4% | 0.75% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 104 | MS3. Volume spike, Grok-style exit, held 48 h · market specialist: rising and flat markets | 5 min | $9630.35 | -3.7% | 37 | 0.41 | 35.1% | 0.79 | -12.4% | 1.02% | -4.67% | 13.5% | 13.5% | 29.7% / 0.0% / 13.5% | 29.0% (-16%) | active |
| 105 | LV10. Short: Breakdown retest (2+ touches) · 1-hour chart | 15 min | $9442.28 | -5.6% | 119 | 1.32 | 40.3% | 0.9 | -20.6% | -14.46% | 10.38% | 42.9% | 28.6% | — / — / — | 42.7% (-32%) | active |
| 106 | LV6. Short: Triple-top neckline break (down) · 1-hour chart | 15 min | $9237.38 | -7.6% | 97 | 1.08 | 39.2% | 0.83 | -21.1% | -16.03% | 10.01% | 51.5% | 22.7% | — / — / — | 28.1% (-31%) | active |
| 107 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9011.90 | -9.9% | 22 | 0.24 | 31.8% | 0.53 | -19.6% | -9.88% | 0.0% | 45.5% | 31.8% | — / — / — | 15.4% (-22%) | active |
| 108 | LV5. Triple-bottom neckline break · 1-hour chart | 15 min | $8850.02 | -11.5% | 91 | 1.01 | 33.0% | 0.81 | -31.1% | 14.33% | -22.59% | 38.2% | 40.4% | 32.6% / 4.3% / 30.4% | 9.0% (-43%) | active |
| 109 | LV4. Short: Double top · 4-hour chart | 15 min | $8758.31 | -12.4% | 67 | 0.74 | 47.8% | 0.75 | -30.3% | -20.58% | 10.27% | 25.8% | 19.7% | — / — / — | 20.6% (-41%) | active |
| 110 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8639.65 | -13.6% | 47 | 0.52 | 40.4% | 0.82 | -39.4% | 2.8% | -15.95% | 2.2% | 4.3% | 14.6% / 0.0% / 8.3% | 15.5% (-54%) | active |
| 111 | LV11. Resistance break, line on the 4-hour chart (1% touch) · 1-hour chart | 15 min | $8617.11 | -13.8% | 35 | 0.39 | 25.7% | 0.44 | -22.9% | -3.25% | -10.93% | 28.6% | 40.0% | 28.6% / 8.6% / 22.9% | 5.2% (-26%) | active |
| 112 | SR. Short: random entries (control) | 5 min | $8366.73 | -16.3% | 327 | 3.63 | 47.7% | 0.82 | -35.5% | -30.78% | 20.87% | 33.2% | 27.1% | — / — / — | 32.0% (-37%) | active |
| 113 | LV3. Double bottom · 4-hour chart | 15 min | $7490.19 | -25.1% | 68 | 0.76 | 33.8% | 0.65 | -35.9% | -2.09% | -23.5% | 10.6% | 34.8% | 7.1% / 0.0% / 12.9% | 4.8% (-51%) | active |
| 114 | L7. Random entries, limit buys (control) | 5 min | $6435.99 | -35.6% | 342 | 3.8 | 39.8% | 0.68 | -45.7% | -9.6% | -28.8% | 28.6% | 34.2% | 22.4% / 0.6% / 28.5% | 0.0% (-69%) | active |
| 115 | Y. Random entries (control) | 5 min | $5946.99 | -40.5% | 334 | 3.71 | 38.3% | 0.63 | -48.6% | -11.06% | -33.14% | 29.9% | 30.2% | 21.4% / 0.9% / 27.1% | 0.0% (-70%) | active |
| 116 | Z. Random entries, quick exits (control) | 5 min | $4703.13 | -53.0% | 1197 | 13.3 | 26.0% | 0.59 | -53.1% | -33.54% | -29.24% | 25.9% | 29.5% | 18.1% / 0.5% / 20.7% | 0.0% (-90%) | active |
| 117 | A. Current bot | 15 min | $372.24 | -25.6% | 204 | 2.27 | 30.4% | 0.79 | -44.8% | 2.04% | -27.04% | 32.5% | 37.0% | 26.0% / 6.9% / 25.5% | 0.7% (-70%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.75% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 25 | 44.0% | +7.62% | +7.17% | -4.34% / +8.18% | 80.0% | 6.9 | +3.65% | +8.3% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 52 | 50.0% | +5.22% | +4.82% | -0.60% / +6.27% | 59.6% | 3.22 | +1.49% | +8.5% | wins raw and in its run |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 180 | 11.7% | +5.17% | +4.69% | +3.12% / +5.39% | 78.3% | 3.83 | +4.57% | +38.0% | wins raw and in its run |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 295 | 11.5% | +4.01% | +3.52% | +2.34% / +5.04% | 62.7% | 2.89 | +3.35% | +50.3% | wins raw and in its run |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 57 | 43.9% | +3.69% | +3.30% | +3.30% / — | 54.4% | 2.63 | +0.66% | +8.0% | beats random, not enough to win |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.07% | +2.10% / +4.65% | 73.5% | 6.41 | +3.08% | +24.0% | wins raw and in its run |
| N121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 352 | 11.9% | +3.25% | +2.80% | +2.01% / +3.67% | 57.1% | 2.55 | +2.58% | +41.6% | wins raw and in its run |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 400 | 11.8% | +2.87% | +2.41% | +0.80% / +4.29% | 60.0% | 2.5 | +2.64% | +47.1% | wins raw and in its run |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 399 | 12.3% | +2.80% | +2.35% | +1.13% / +3.65% | 57.9% | 2.35 | +2.27% | +40.4% | wins raw and in its run |
| N121102. Short: early signs of a drop: S&P 500 over the last hour (ma | 385 | 11.9% | +2.79% | +2.33% | +0.45% / +4.54% | 61.0% | 2.48 | +0.90% | +16.7% | wins raw and in its run |
| N121112. Short: early signs of a drop: S&P 500 over the last hour (ma | 195 | 18.5% | +2.81% | +2.33% | +1.78% / +2.83% | 54.9% | 2.29 | +2.54% | +37.7% | wins raw and in its run |
| N121110. Short: early signs of a drop: S&P 500 over the last hour (ma | 214 | 19.2% | +2.78% | +2.31% | +1.07% / +3.53% | 62.1% | 2.55 | +2.28% | +40.6% | wins raw and in its run |
| N121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 412 | 12.1% | +2.69% | +2.24% | +0.76% / +3.96% | 58.7% | 2.4 | +1.93% | +39.6% | wins raw and in its run |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 416 | 11.3% | +2.58% | +2.12% | +0.89% / +3.59% | 59.9% | 2.32 | +2.10% | +37.6% | wins raw and in its run |
| N121106. Short: early signs of a drop: S&P 500 over the last hour (ma | 434 | 12.4% | +2.52% | +2.08% | +0.82% / +3.46% | 57.4% | 2.31 | +2.25% | +43.4% | wins raw and in its run |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 217 | 20.3% | +2.52% | +2.07% | +0.92% / +3.17% | 60.8% | 2.4 | +1.94% | +37.6% | wins raw and in its run |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 217 | 20.3% | +2.46% | +2.00% | +0.79% / +3.16% | 60.4% | 2.33 | +2.16% | +39.8% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 437 | 12.4% | +2.44% | +2.00% | +0.81% / +3.29% | 57.2% | 2.27 | +2.23% | +44.6% | wins raw and in its run |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 222 | 19.8% | +2.45% | +1.99% | +0.76% / +3.15% | 60.4% | 2.32 | +2.18% | +40.8% | wins raw and in its run |
| N121105. Short: early signs of a drop: S&P 500 over the last hour (ma | 437 | 12.4% | +2.43% | +1.99% | +0.80% / +3.27% | 57.2% | 2.27 | +2.22% | +44.4% | wins raw and in its run |
| N121109. Short: early signs of a drop: S&P 500 over the last hour (ma | 222 | 19.8% | +2.44% | +1.98% | +0.75% / +3.16% | 60.4% | 2.32 | +1.95% | +37.9% | wins raw and in its run |
| R121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 462 | 12.3% | +2.42% | +1.98% | +1.76% / +2.19% | 67.5% | 2.4 | +1.71% | +35.7% | wins raw and in its run |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 332 | 13.6% | +2.33% | +1.88% | +1.63% / +2.08% | 59.0% | 2.13 | +2.05% | +37.0% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.87% | +1.16% / +3.01% | 67.6% | 3.26 | +1.89% | +14.3% | wins raw and in its run |
| RS121106. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 87 | 62.1% | +2.34% | +1.84% | +1.27% / +3.63% | 49.4% | 1.67 | +0.39% | -0.8% | **hidden winner** |
| Z. Random entries, quick exits (control) | 3645 | 32.8% | -0.10% | -0.51% | -0.41% / -0.71% | 27.6% | 0.5 | -0.50% | -53.0% | beats random, not enough to win |
| Y. Random entries (control) | 1808 | 18.5% | -0.33% | -0.75% | -0.48% / -1.25% | 37.9% | 0.61 | -0.75% | -40.5% | no better than random |
| A. Current bot | 1452 | 14.0% | -0.48% | -1.18% | -0.94% / -1.85% | 30.6% | 0.49 | -0.86% | -25.6% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.8%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +1.15% / +3.76% | +2.10% / +4.66% | target 2R | +2.44% / +3.60% | +1.32% | +3.60% / +4.21% / +3.66% |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 25 | 100.0% | +2.29% / — | +0.66% / — | hold 12h | +2.39% / — | — | — / — / — |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 48 | 100.0% | +1.81% / -1.76% | +0.37% / -4.53% | hold 12h | +2.03% / -0.14% | -1.09% | -0.14% / -0.14% / -0.14% |
| RV26121167. Short: Daily trend: new 20-day high · 15m · fix: the exit it | 21 | 91.7% | +1.57% / +1.77% | +1.79% / +2.32% | target 3R | +2.05% / +2.90% | +1.35% | +2.90% / +3.61% / +3.05% |
| N121102. Short: early signs of a drop: S&P 500 over the last hour (ma | 48 | 86.7% | +1.56% / +2.44% | +0.74% / +1.10% | target 2R | +1.71% / +4.38% | -0.16% | +4.38% / +1.99% / +4.89% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.18% / +3.03% | target 2R, stop x2 | +2.47% / +4.25% | +1.32% | +3.48% / +5.02% / +4.25% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.06% / +0.85% | target 2R, stop x2 | +2.58% / +3.75% | +1.32% | +1.92% / +4.45% / +3.75% |
| N121110. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | 76.0% | +0.93% / +2.59% | +1.09% / +3.65% | target 2R | +2.41% / +4.34% | +1.48% | +4.34% / +5.44% / +4.80% |
| N121112. Short: early signs of a drop: S&P 500 over the last hour (ma | 38 | 73.1% | +0.53% / +3.31% | +1.90% / +3.19% | target 1R, stop x2 | +2.94% / +3.70% | +0.44% | +0.56% / +3.89% / +3.70% |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +0.87% / +2.07% | +0.88% / +3.61% | target 1.5R, stop x1.5 | +2.28% / +3.68% | +1.04% | +3.00% / +3.68% / +3.47% |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +0.88% / +2.07% | +0.83% / +3.61% | target 1.5R, stop x1.5 | +2.15% / +3.68% | +1.04% | +3.00% / +3.68% / +3.47% |
| N121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 70 | 72.2% | +0.41% / +3.00% | +0.01% / +2.80% | target 1.5R, stop x2 | +1.24% / +7.95% | -0.14% | +3.10% / +7.36% / +7.95% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.34% / +3.09% | +0.45% / +2.44% | target 1.5R, stop x2 | +0.43% / +2.73% | +0.07% | +1.33% / +3.04% / +2.73% |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | 70.8% | +1.73% / +1.72% | +1.39% / +3.17% | target 3R | +2.31% / +5.21% | -0.14% | +5.21% / +5.78% / +5.83% |
| N121109. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 70.6% | +0.87% / +2.07% | +0.45% / +3.60% | target 1.5R, stop x1.5 | +2.28% / +3.75% | +1.09% | +2.96% / +3.75% / +3.26% |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 70.6% | +0.88% / +2.07% | +0.41% / +3.61% | target 1.5R, stop x1.5 | +2.15% / +3.77% | +1.10% | +2.97% / +3.77% / +3.28% |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +3.09% | +1.35% / +2.44% | target 1.5R, stop x2 | +0.55% / +2.73% | +0.07% | +0.70% / +3.04% / +2.73% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +3.09% | +1.35% / +2.44% | target 1.5R, stop x2 | +0.55% / +2.73% | +0.07% | +0.70% / +3.04% / +2.73% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.69% / — | +2.14% / — | hold 12h | +2.97% / — | — | — / — / — |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 63 | 69.6% | +1.39% / +2.72% | +0.89% / +1.85% | target 2R, stop x2 | +2.12% / +3.80% | -0.15% | +3.40% / +3.76% / +3.80% |
| A. Current bot | 206 | 46.0% | +0.45% / -2.46% | -0.44% / -1.85% | target 3R, stop x2 | -0.06% / -3.19% | -1.26% | -2.22% / -2.22% / -3.19% |
| Z. Random entries, quick exits (control) | 1199 | 43.2% | +0.14% / -0.93% | -0.41% / -0.67% | hold 12h, stop x1.5 | -0.39% / -0.90% | -0.64% | -0.93% / -0.90% / -1.37% |
| Y. Random entries (control) | 337 | 42.4% | +0.49% / -0.99% | -0.42% / -1.28% | hold 24h, stop x2 | -0.08% / -1.38% | -0.51% | -1.46% / -1.50% / -1.38% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 34 | +9.70% | +4.54% | 48.0% | 14.7% | 5.9% | 9.1% | 31.7 |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 47 | +7.79% | +3.66% | 47.3% | 12.8% | 2.1% | 6.7% | 24.8 |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.98% | 47.6% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121105. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.97% | 47.4% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121106. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.70% | +3.06% | 46.8% | 18.5% | 9.3% | 15.6% | 22.8 |
| N121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 42 | +7.30% | +3.44% | 48.4% | 19.0% | 11.9% | 13.0% | 28.5 |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.62% | +2.89% | 44.1% | 25.0% | 11.4% | 8.0% | 22.2 |
| N121110. Short: early signs of a drop: S&P 500 over the last hour (ma | 41 | +7.19% | +3.01% | 42.4% | 26.8% | 12.2% | 4.2% | 26.7 |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | +7.12% | +3.06% | 44.0% | 24.5% | 12.2% | 10.7% | 23.8 |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.60% | +2.86% | 43.9% | 25.0% | 11.4% | 8.0% | 22.2 |
| N121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | +6.84% | +2.78% | 42.0% | 20.0% | 8.0% | 3.3% | 24.2 |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 21 | +8.92% | +5.57% | 62.5% | 9.5% | 4.8% | 25.0% | 47.4 |
| N121109. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.46% | +2.64% | 41.4% | 25.0% | 11.4% | 4.2% | 19.7 |
| N121112. Short: early signs of a drop: S&P 500 over the last hour (ma | 36 | +8.02% | +3.45% | 43.0% | 19.4% | 13.9% | 14.3% | 31.0 |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 47 | +7.10% | +2.95% | 41.6% | 12.8% | 2.1% | 3.3% | 24.2 |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.44% | +2.62% | 41.2% | 25.0% | 11.4% | 4.2% | 19.7 |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +5.70% | +2.71% | 47.7% | 6.7% | 4.4% | 18.5% | 20.7 |
| R121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 57 | +4.76% | +2.25% | 50.2% | 7.0% | 3.5% | 5.7% | 11.5 |
| RV26121134. Contest bot rules, limit buys · fix: trade only in an uptren | 57 | +6.15% | +1.74% | 30.0% | 10.5% | 3.5% | 4.3% | 7.4 |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | +5.89% | +2.19% | 39.7% | 21.9% | 10.9% | 12.5% | 18.8 |
| Y. Random entries (control) | 334 | +3.07% | -0.44% | -10.0% | 12.3% | 3.0% | 9.4% | 6.6 |
| Z. Random entries, quick exits (control) | 1197 | +1.46% | -0.19% | -5.2% | 0.9% | 0.0% | 0.6% | 1.7 |
| A. Current bot | 204 | +4.03% | -0.37% | -1.4% | 16.7% | 6.4% | 11.3% | 4.9 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (21); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121105. Short: early signs of a drop: S&P 500 over the last hou | 4.36 | 11.54 | 2.7 | 0.744 | -0.37 | 7.0% | 34.1% | 53.8% | -2.25% | -1.63% | 14.1 days |
| N121112. Short: early signs of a drop: S&P 500 over the last hou | 4.25 | 11.19 | 2.35 | 0.73 | -0.33 | 5.97% | 36.3% | 53.8% | -2.7% | -4.77% | 14.5 days |
| N121108. Short: early signs of a drop: S&P 500 over the last hou | 4.26 | 10.82 | 2.54 | 0.723 | -0.36 | 6.37% | 36.3% | 53.8% | -3.09% | -1.66% | 11.0 days |
| R121108. Short: early signs of a drop: S&P 500 over the last hou | 4.27 | 10.39 | 2.74 | 0.722 | -0.27 | 6.31% | 39.6% | 53.8% | -2.43% | -2.69% | 20.0 days |
| N121109. Short: early signs of a drop: S&P 500 over the last hou | 4.16 | 11.86 | 2.31 | 0.717 | -0.36 | 5.57% | 31.9% | 46.2% | -3.08% | -1.27% | 14.8 days |
| N121106. Short: early signs of a drop: S&P 500 over the last hou | 4.15 | 10.18 | 2.51 | 0.696 | -0.37 | 6.74% | 35.2% | 53.8% | -3.31% | -1.63% | 14.1 days |
| N121104. Short: early signs of a drop: S&P 500 over the last hou | 4.14 | 9.76 | 2.43 | 0.689 | -0.44 | 7.49% | 36.3% | 53.8% | -5.05% | -5.38% | 21.2 days |
| N121110. Short: early signs of a drop: S&P 500 over the last hou | 3.99 | 10.13 | 2.52 | 0.67 | -0.35 | 6.46% | 33.0% | 46.2% | -4.3% | -5.26% | 9.3 days |
| T121101. Short: early signs of a drop: S&P 500 over the last hou | 3.97 | 9.73 | 2.44 | 0.655 | -0.39 | 5.68% | 34.1% | 46.2% | -2.55% | -2.56% | 22.8 days |
| N121101. Short: early signs of a drop: S&P 500 over the last hou | 3.86 | 9.27 | 1.93 | 0.627 | -0.41 | 5.34% | 34.1% | 53.8% | -3.28% | -1.89% | 8.8 days |
| N121103. Short: early signs of a drop: S&P 500 over the last hou | 2.95 | 6.55 | 1.94 | 0.418 | -0.35 | 3.14% | 27.5% | 46.2% | -2.93% | -1.93% | 35.5 days |
| N121107. Short: early signs of a drop: S&P 500 over the last hou | 2.31 | 5.19 | 1.63 | 0.284 | -0.33 | 1.5% | 26.4% | 38.5% | -2.78% | -2.86% | 31.8 days |
| N121102. Short: early signs of a drop: S&P 500 over the last hou | 1.73 | 3.21 | 0.91 | 0.202 | -0.36 | 0.2% | 29.7% | 46.2% | -3.91% | -4.6% | 14.8 days |
| N121111. Short: early signs of a drop: S&P 500 over the last hou | 1.12 | 2.48 | 0.71 | 0.112 | -0.29 | -1.71% | 23.1% | 38.5% | -2.65% | -3.4% | 35.8 days |
| R121004. Short: early signs of a drop: S&P 500 over the last hou | 4.44 | 12.66 | 2.64 | 0.098 | -0.31 | 6.02% | 31.9% | 53.8% | -2.78% | -1.49% | 9.3 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.36 | 11.58 | 2.71 | 0.095 | -0.37 | 7.01% | 34.1% | 53.8% | -2.25% | -1.63% | 14.1 days |
| X121103. Short: early signs of a drop: S&P 500 over the last hou | 4.23 | 10.45 | 2.33 | 0.09 | -0.42 | 6.94% | 34.1% | 53.8% | -3.06% | -2.55% | 8.8 days |
| R121101. Short: early signs of a drop: S&P 500 over the last hou | 4.39 | 12.51 | 2.56 | 0.082 | -0.35 | 6.28% | 31.9% | 46.2% | -3.04% | -1.67% | 9.3 days |
| R121104. Short: early signs of a drop: S&P 500 over the last hou | 4.29 | 12.15 | 2.52 | 0.072 | -0.36 | 6.04% | 31.9% | 46.2% | -3.06% | -1.59% | 9.3 days |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.68 | 7.91 | 1.93 | 0.063 | 0.13 | 9.38% | 33.0% | 69.2% | -3.56% | -2.81% | 23.7 days |
| Y. Random entries (control) | -4.91 | -5.56 | -3.68 | 0.0 | 0.49 | -8.9% | 42.9% | 15.4% | -7.17% | -11.2% | 77.0 days |
| Z. Random entries, quick exits (control) | -8.5 | -8.94 | -9.25 | 0.0 | 0.27 | -20.1% | 19.8% | 7.7% | -8.3% | -11.33% | 77.1 days |
| A. Current bot | -2.19 | -3.49 | -2.43 | 0.0 | 0.29 | -4.39% | 33.0% | 23.1% | -5.96% | -11.77% | 73.8 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| X121103 | +47.1% | 100% of 4 | yes | time limit x2: +50.3% |
| R121001 | +44.6% | 100% of 4 | yes | stop x0.75: +44.4% |
| R121101 | +40.8% | 100% of 4 | yes | stop x1.5: +40.6% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| R121108 | N120912 | market: down or chop | $+1889.67 / $+1736.03 | yes |
