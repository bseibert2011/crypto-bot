# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-12 to 2026-12-11) on 40 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 53 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N121113. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $15895.51 | +59.0% | 36 | 0.4 | 66.7% | 3.45 | -8.3% | 2.01% | 55.82% | 34.3% | 28.6% | — / — / — | 99.5% (+27%) | active |
| 2 | N121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $15172.63 | +51.7% | 34 | 0.38 | 64.7% | 2.74 | -11.5% | -6.98% | 63.11% | 29.4% | 20.6% | — / — / — | 98.9% (+14%) | active |
| 3 | N121114. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $14667.43 | +46.7% | 27 | 0.3 | 74.1% | 4.01 | -8.5% | -1.62% | 49.09% | 11.1% | 3.7% | — / — / — | 99.3% (+14%) | retired |
| 4 | X121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $14599.93 | +46.0% | 48 | 0.53 | 64.6% | 2.45 | -10.0% | 3.8% | 40.66% | 29.8% | 23.4% | — / — / — | 99.1% (+19%) | active |
| 5 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14421.05 | +44.2% | 54 | 0.6 | 61.1% | 2.37 | -9.2% | 5.8% | 36.31% | 48.1% | 26.9% | — / — / — | 99.5% (+19%) | active |
| 6 | N121121. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x0.75 | 5 min | $14402.55 | +44.0% | 54 | 0.6 | 61.1% | 2.36 | -9.2% | 5.8% | 36.13% | 48.1% | 26.9% | — / — / — | 99.5% (+18%) | retired |
| 7 | N121122. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x1.5 | 5 min | $14307.93 | +43.1% | 54 | 0.6 | 59.3% | 2.24 | -8.5% | 5.81% | 35.22% | 48.1% | 25.0% | — / — / — | 99.5% (+16%) | retired |
| 8 | R121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $14192.66 | +41.9% | 44 | 0.49 | 56.8% | 2.54 | -6.3% | 3.53% | 37.09% | 50.0% | 15.9% | — / — / — | 99.0% (+13%) | active |
| 9 | N121124. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x2 | 5 min | $14099.62 | +41.0% | 42 | 0.47 | 54.8% | 2.4 | -9.4% | -2.37% | 44.41% | 41.5% | 29.3% | — / — / — | 99.4% (+14%) | retired |
| 10 | R121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $14095.23 | +41.0% | 44 | 0.49 | 56.8% | 2.49 | -6.4% | 3.15% | 36.65% | 47.7% | 18.2% | — / — / — | 98.9% (+12%) | active |
| 11 | W121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down | 5 min | $14000.19 | +40.0% | 54 | 0.6 | 55.6% | 2.27 | -6.4% | 1.02% | 38.59% | 55.8% | 28.8% | — / — / — | 99.6% (+16%) | active |
| 12 | T121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits | 5 min | $13978.65 | +39.8% | 49 | 0.54 | 57.1% | 2.25 | -7.6% | -1.37% | 41.73% | 35.4% | 31.2% | — / — / — | 99.2% (+15%) | active |
| 13 | N121117. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $13953.94 | +39.5% | 52 | 0.58 | 61.5% | 2.16 | -9.1% | 4.54% | 33.49% | 40.0% | 18.0% | — / — / — | 98.8% (+15%) | retired |
| 14 | R121107. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only · down/chop market only | 5 min | $13875.61 | +38.8% | 44 | 0.49 | 54.5% | 2.41 | -6.5% | 0.59% | 37.94% | 50.0% | 18.2% | — / — / — | 98.6% (+9%) | active |
| 15 | U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and coin vs its 50-day average under · 5m | 5 min | $13805.49 | +38.0% | 21 | 0.23 | 76.2% | 4.91 | -6.1% | -3.55% | 43.13% | 33.3% | 14.3% | — / — / — | 99.9% (+20%) | active |
| 16 | RV26121134. Contest bot rules, limit buys · fix: trade only in an uptrend | 15 min | $13749.05 | +37.5% | 57 | 0.63 | 42.1% | 1.99 | -9.7% | 37.49% | 0.0% | 38.6% | 43.9% | 31.6% / 7.0% / 21.1% | 96.6% (+2%) | active |
| 17 | R121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13683.23 | +36.8% | 45 | 0.5 | 60.0% | 2.36 | -6.4% | 0.55% | 36.09% | 45.5% | 25.0% | — / — / — | 99.3% (+13%) | active |
| 18 | X121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 | 5 min | $13654.09 | +36.5% | 48 | 0.53 | 64.6% | 2.17 | -10.2% | 3.8% | 31.55% | 40.4% | 8.5% | — / — / — | 98.9% (+13%) | active |
| 19 | N121116. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $13645.74 | +36.5% | 23 | 0.26 | 60.9% | 2.82 | -17.1% | -14.63% | 59.85% | 36.4% | 31.8% | — / — / — | 97.0% (+4%) | retired |
| 20 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13534.32 | +35.3% | 64 | 0.71 | 50.0% | 1.84 | -13.7% | 1.49% | 33.35% | 45.3% | 17.2% | — / — / — | 98.7% (+10%) | active |
| 21 | R121108. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 · down/chop market only | 5 min | $13513.91 | +35.1% | 58 | 0.64 | 62.1% | 2.09 | -7.1% | -1.98% | 37.88% | 42.1% | 29.8% | — / — / — | 99.7% (+16%) | active |
| 22 | W121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13443.84 | +34.4% | 64 | 0.71 | 50.0% | 1.81 | -13.9% | 1.13% | 32.94% | 43.8% | 17.2% | — / — / — | 98.7% (+9%) | active |
| 23 | K121103. Short: big-swing signs: day of the week (0 = Monday, UTC) 2 to 3 and Bitcoin ETF (IBIT) today +0.9% or m · 5m | 5 min | $13384.21 | +33.8% | 14 | 0.16 | 78.6% | 7.08 | -6.0% | 3.51% | 29.3% | 38.5% | 30.8% | — / — / — | — | new idea (not added) |
| 24 | U121104. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and Fear & Greed index under 48 · 5m | 5 min | $13293.27 | +32.9% | 14 | 0.16 | 78.6% | 10.12 | -5.5% | 0.0% | 32.93% | 21.4% | 21.4% | — / — / — | — | new idea (not added) |
| 25 | W121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only | 5 min | $13094.62 | +30.9% | 64 | 0.71 | 48.4% | 1.72 | -13.8% | -1.48% | 32.92% | 45.3% | 17.2% | — / — / — | 97.9% (+6%) | active |
| 26 | H121102. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · US morning only | 5 min | $13094.35 | +30.9% | 36 | 0.4 | 58.3% | 2.47 | -8.3% | 0.28% | 30.57% | 38.2% | 26.5% | — / — / — | 99.3% (+12%) | retired |
| 27 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $12997.19 | +30.0% | 62 | 0.69 | 66.1% | 1.94 | -7.0% | 1.16% | 28.49% | 46.7% | 25.0% | — / — / — | 99.4% (+11%) | active |
| 28 | RV26121191. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 · fix: the exit its own trades liked best (target 1R, stop x2) | 5 min | $12996.27 | +30.0% | 79 | 0.88 | 57.0% | 1.76 | -11.3% | 2.81% | 26.41% | 36.4% | 22.1% | — / — / — | 97.8% (+7%) | active |
| 29 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12917.68 | +29.2% | 82 | 0.91 | 57.3% | 1.61 | -17.4% | -3.81% | 34.3% | 44.4% | 33.3% | — / — / — | 98.8% (+13%) | active |
| 30 | MD1. Contest rules, up market only | 15 min | $12853.34 | +28.5% | 64 | 0.71 | 42.2% | 1.65 | -11.8% | 28.53% | 0.0% | 42.2% | 39.1% | 29.7% / 10.9% / 25.0% | 91.4% (-7%) | active |
| 31 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $12816.75 | +28.2% | 77 | 0.86 | 53.2% | 1.59 | -18.8% | -4.01% | 33.52% | 44.0% | 28.0% | — / — / — | 97.4% (+7%) | active |
| 32 | N121119. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $12745.44 | +27.4% | 68 | 0.76 | 58.8% | 1.77 | -8.6% | -3.33% | 31.85% | 38.2% | 14.7% | — / — / — | 97.8% (+7%) | retired |
| 33 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12721.51 | +27.2% | 96 | 1.07 | 47.9% | 1.45 | -10.7% | -3.02% | 31.18% | 38.9% | 31.6% | — / — / — | 96.7% (+6%) | active |
| 34 | R121103. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · up/down market only | 15 min | $12647.36 | +26.5% | 73 | 0.81 | 50.7% | 1.54 | -9.3% | 2.89% | 22.93% | 37.5% | 33.3% | — / — / — | 95.1% (+0%) | active |
| 35 | W121103. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -1.1% or more | 5 min | $12563.69 | +25.6% | 34 | 0.38 | 47.1% | 2.25 | -5.4% | 18.05% | 6.43% | 44.1% | 35.3% | 48.6% / 20.0% / 20.0% | 96.7% (+4%) | active |
| 36 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12438.45 | +24.4% | 36 | 0.4 | 55.6% | 2.27 | -4.9% | 15.89% | 7.33% | 40.0% | 42.9% | 47.2% / 22.2% / 19.4% | 98.1% (+6%) | active |
| 37 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12388.06 | +23.9% | 34 | 0.38 | 73.5% | 5.9 | -4.9% | 1.84% | 21.64% | 17.6% | 20.6% | — / — / — | 100.0% (+13%) | active |
| 38 | U121103. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -9.2% and MicroStrategy stock today -0.3% to +2 · 15m | 15 min | $12371.20 | +23.7% | 12 | 0.13 | 83.3% | 5.33 | -5.2% | -1.01% | 24.97% | 9.1% | 36.4% | — / — / — | — | new idea (not added) |
| 39 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12279.79 | +22.8% | 86 | 0.96 | 60.5% | 1.5 | -16.7% | -2.22% | 25.59% | 46.4% | 28.6% | — / — / — | 97.8% (+7%) | active |
| 40 | RS121010. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · exit: hold 24h, stop x1.5 | 5 min | $12273.26 | +22.7% | 32 | 0.36 | 56.2% | 2.47 | -4.2% | 18.57% | 3.51% | 37.5% | 43.8% | 33.3% / 21.2% / 27.3% | 97.4% (+3%) | active |
| 41 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12272.27 | +22.7% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.21% | 7.46% | 42.4% | 39.4% | 47.1% / 20.6% / 20.6% | 95.6% (+2%) | active |
| 42 | RV26121192. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 · fix: sell at 2x the risk (fixed target) | 5 min | $12187.01 | +21.9% | 73 | 0.81 | 54.8% | 1.49 | -20.8% | -12.33% | 39.01% | 51.4% | 27.8% | — / — / — | 95.8% (+1%) | new idea (not added) |
| 43 | S121133. Short: Double bottom · 15m | 15 min | $12128.79 | +21.3% | 33 | 0.37 | 48.5% | 2.15 | -9.9% | -0.75% | 22.21% | 33.3% | 45.5% | — / — / — | 97.2% (+4%) | active |
| 44 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12043.63 | +20.4% | 66 | 0.73 | 50.0% | 1.45 | -19.6% | -11.11% | 35.5% | 47.7% | 27.7% | — / — / — | 95.4% (+1%) | retired |
| 45 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12022.84 | +20.2% | 73 | 0.81 | 46.6% | 1.35 | -13.0% | -1.25% | 21.75% | 43.8% | 26.0% | — / — / — | 90.5% (-8%) | active |
| 46 | N121123. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x0.5 | 5 min | $11996.00 | +20.0% | 71 | 0.79 | 53.5% | 1.53 | -9.2% | -4.24% | 25.27% | 48.6% | 18.6% | — / — / — | 93.1% (-2%) | retired |
| 47 | RV261211117. Bounce after a 7% drop · 5m · fix: sell at 2x the risk (fixed target) | 5 min | $11990.49 | +19.9% | 24 | 0.27 | 54.2% | 1.75 | -10.6% | 23.78% | -3.13% | 33.3% | 33.3% | 29.2% / 25.0% / 41.7% | 87.5% (-8%) | new idea (not added) |
| 48 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11973.67 | +19.7% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 11.76% | 7.13% | 46.4% | 39.3% | 62.1% / 20.7% / 10.3% | 94.5% (-1%) | active |
| 49 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11940.98 | +19.4% | 90 | 1.0 | 40.0% | 1.24 | -20.1% | 35.84% | -12.09% | 36.0% | 44.9% | 42.2% / 33.3% / 15.6% | 60.8% (-31%) | retired |
| 50 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11925.89 | +19.3% | 55 | 0.61 | 40.0% | 1.58 | -5.4% | 17.16% | 1.79% | 45.5% | 32.7% | 50.0% / 25.0% / 16.1% | 88.5% (-6%) | retired |
| 51 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11922.82 | +19.2% | 63 | 0.7 | 50.8% | 1.65 | -5.1% | 17.83% | 1.19% | 40.3% | 41.9% | 46.0% / 27.0% / 17.5% | 90.1% (-5%) | active |
| 52 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11886.82 | +18.9% | 57 | 0.63 | 42.1% | 1.36 | -22.9% | -18.94% | 46.63% | 45.6% | 24.6% | — / — / — | 86.9% (-9%) | retired |
| 53 | RV26121193. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 · fix: let winners run (trailing stop) | 5 min | $11869.22 | +18.7% | 78 | 0.87 | 62.8% | 1.47 | -15.5% | -6.69% | 27.21% | 43.4% | 27.6% | — / — / — | 94.7% (-0%) | new idea (not added) |
| 54 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11866.51 | +18.7% | 79 | 0.88 | 46.8% | 1.4 | -19.2% | -6.57% | 27.01% | 50.0% | 29.5% | — / — / — | 92.5% (-3%) | retired |
| 55 | RV26121183. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits · fix: let winners run (trailing stop) | 5 min | $11826.94 | +18.3% | 53 | 0.59 | 50.9% | 1.62 | -6.6% | 14.81% | 3.01% | 40.4% | 42.3% | 47.2% / 18.9% / 17.0% | 86.2% (-7%) | active |
| 56 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11821.03 | +18.2% | 28 | 0.31 | 50.0% | 1.99 | -5.2% | 17.8% | 0.35% | 46.4% | 42.9% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | retired |
| 57 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11719.66 | +17.2% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 17.2% | 14.3% | 23.8% | — / — / — | 81.5% (-9%) | active |
| 58 | RV26121178. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower · fix: let winners run (trailing stop) | 5 min | $11620.01 | +16.2% | 42 | 0.47 | 50.0% | 1.65 | -6.7% | 16.93% | -0.63% | 41.5% | 43.9% | 40.5% / 9.5% / 26.2% | 85.7% (-6%) | active |
| 59 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11619.91 | +16.2% | 103 | 1.14 | 51.5% | 1.3 | -20.7% | -6.72% | 24.57% | 36.9% | 38.8% | — / — / — | 90.4% (-6%) | active |
| 60 | LV2. Short: Triple top · 1-hour chart | 15 min | $11601.98 | +16.0% | 117 | 1.3 | 48.7% | 1.24 | -27.4% | -14.04% | 34.97% | 48.2% | 33.3% | — / — / — | 90.5% (-7%) | active |
| 61 | RV261211118. Bounce after a 7% drop · 5m · fix: let winners run (trailing stop) | 5 min | $11590.25 | +15.9% | 26 | 0.29 | 57.7% | 1.58 | -13.6% | 25.46% | -7.62% | 34.6% | 30.8% | 30.8% / 23.1% / 42.3% | 82.4% (-12%) | new idea (not added) |
| 62 | RV261211116. Bounce after a 7% drop · 5m · fix: the exit its own trades liked best (hold 24h, stop x2) | 5 min | $11587.67 | +15.9% | 23 | 0.26 | 56.5% | 1.66 | -15.3% | 23.91% | -6.48% | 4.3% | 17.4% | 26.1% / 8.7% / 21.7% | 80.4% (-14%) | new idea (not added) |
| 63 | N121118. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11579.55 | +15.8% | 47 | 0.52 | 63.8% | 1.45 | -11.6% | 1.33% | 14.27% | 19.6% | 2.2% | — / — / — | 85.8% (-10%) | retired |
| 64 | RV261211113. Volume spike +2.0% on 5.0x volume · 5m · fix: let winners run (trailing stop) | 5 min | $11516.86 | +15.2% | 53 | 0.59 | 49.1% | 1.5 | -7.9% | 14.1% | 0.94% | 38.5% | 40.4% | 47.2% / 18.9% / 17.0% | 85.0% (-8%) | active |
| 65 | RV261211108. Grok exit on volume spike (futures fees), 2.5x target · fix: let winners run (trailing stop) | 5 min | $11516.86 | +15.2% | 53 | 0.59 | 49.1% | 1.5 | -7.9% | 14.1% | 0.94% | 38.5% | 40.4% | 47.2% / 18.9% / 17.0% | 85.0% (-8%) | active |
| 66 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11505.73 | +15.1% | 34 | 0.38 | 52.9% | 1.89 | -6.0% | 15.19% | -0.12% | 44.1% | 44.1% | 52.9% / 23.5% / 11.8% | 92.3% (-2%) | retired |
| 67 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11469.72 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 2.99% | 11.37% | 37.8% | 8.1% | — / — / — | 90.0% (-6%) | retired |
| 68 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11469.72 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 2.99% | 11.37% | 37.8% | 8.1% | — / — / — | 90.0% (-6%) | retired |
| 69 | M. Big breakouts | 5 min | $11457.03 | +14.6% | 47 | 0.52 | 40.4% | 1.36 | -19.1% | 33.47% | -14.16% | 27.7% | 36.2% | 25.5% / 8.5% / 10.6% | 70.5% (-18%) | retired |
| 70 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11419.84 | +14.2% | 34 | 0.38 | 67.6% | 3.25 | -4.0% | -1.47% | 15.9% | 32.4% | 14.7% | — / — / — | 99.6% (+6%) | active |
| 71 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11408.49 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.76% | 13.22% | 37.9% | 10.3% | — / — / — | 84.5% (-9%) | active |
| 72 | RV261211105. Grok exit on our best short: down market, 2.5x target · fix: limit buys (cheaper, may not fill) | 15 min | $11328.92 | +13.3% | 42 | 0.47 | 45.2% | 1.33 | -11.3% | 0.0% | 13.29% | 46.3% | 26.8% | — / — / — | 82.0% (-10%) | active |
| 73 | RV26121145. Short: contest rules upside down, down market only · fix: let winners run (trailing stop) | 15 min | $11280.42 | +12.8% | 52 | 0.58 | 63.5% | 1.4 | -10.6% | 0.0% | 12.8% | 37.3% | 33.3% | — / — / — | 86.6% (-6%) | active |
| 74 | RS121101. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 1-hour chart · only in up / down markets | 15 min | $11247.77 | +12.5% | 67 | 0.74 | 49.3% | 1.27 | -22.2% | -11.72% | 27.41% | 41.8% | 37.3% | — / — / — | 83.6% (-11%) | active |
| 75 | RV26121142. Short: contest rules upside down, down market only · fix: only the 11 biggest coins | 15 min | $11239.36 | +12.4% | 66 | 0.73 | 48.5% | 1.4 | -13.2% | 0.0% | 12.39% | 35.9% | 25.0% | — / — / — | 86.1% (-6%) | active |
| 76 | Q121103. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $11182.05 | +11.8% | 23 | 0.26 | 56.5% | 2.23 | -5.2% | 1.42% | 10.25% | 28.6% | 38.1% | — / — / — | 96.3% (+1%) | new idea (not added) |
| 77 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11153.65 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.4% | -7.75% | 20.91% | 32.1% | 21.4% | — / — / — | 80.2% (-13%) | active |
| 78 | RS121009. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · only in chop / up markets | 5 min | $11138.47 | +11.4% | 19 | 0.21 | 47.4% | 1.91 | -5.0% | 10.14% | 1.13% | 36.8% | 47.4% | 42.1% / 31.6% / 15.8% | — | active |
| 79 | RV26121195. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 · fix: limit buys (cheaper, may not fill) | 5 min | $11099.06 | +11.0% | 69 | 0.77 | 39.1% | 1.17 | -20.7% | -9.79% | 23.04% | 49.3% | 23.2% | — / — / — | 74.5% (-17%) | new idea (not added) |
| 80 | RV261211104. Grok exit on our best short: down market, 2.5x target · fix: wider stop (x1.5) | 15 min | $11051.94 | +10.5% | 44 | 0.49 | 43.2% | 1.23 | -15.6% | 0.0% | 10.52% | 44.2% | 20.9% | — / — / — | 76.7% (-14%) | active |
| 81 | RS121102. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · 1-hour chart · only in up markets | 15 min | $10910.83 | +9.1% | 15 | 0.17 | 66.7% | 2.43 | -4.5% | 9.11% | 0.0% | 33.3% | 33.3% | — / — / — | — | active |
| 82 | RV26121166. Short: Daily trend: new 20-day high · 15m · fix: room for 3 trades at once | 15 min | $10907.62 | +9.1% | 48 | 0.53 | 56.2% | 1.31 | -10.9% | 1.47% | 7.5% | 37.5% | 16.7% | — / — / — | 82.9% (-8%) | active |
| 83 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10850.67 | +8.5% | 26 | 0.29 | 38.5% | 1.49 | -13.7% | 2.29% | 6.08% | 23.1% | 34.6% | 7.7% / 0.0% / 42.3% | 75.5% (-11%) | active |
| 84 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.48 | +8.3% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 85 | RS121008. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more · 1-hour chart · exit: target 3R | 5 min | $10814.16 | +8.1% | 34 | 0.38 | 52.9% | 1.44 | -8.6% | 4.6% | 3.39% | 24.2% | 33.3% | 44.1% / 2.9% / 14.7% | 71.1% (-12%) | active |
| 86 | MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 5 min | $10804.24 | +8.0% | 25 | 0.28 | 44.0% | 1.22 | -23.8% | 8.04% | 0.0% | 4.0% | 4.0% | 16.0% / 0.0% / 8.0% | 61.4% (-27%) | active |
| 87 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $10798.81 | +8.0% | 36 | 0.4 | 47.2% | 1.34 | -13.0% | -1.25% | 9.35% | 36.1% | 27.8% | — / — / — | 85.0% (-7%) | active |
| 88 | RV26121198. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m · fix: bet the other way, read 4-hour candles | 15 min | $10744.31 | +7.4% | 30 | 0.33 | 53.3% | 1.56 | -8.6% | 2.94% | 4.37% | 10.0% | 0.0% | — / — / — | 78.2% (-9%) | active |
| 89 | RV26121144. Short: contest rules upside down, down market only · fix: sell at 2x the risk (fixed target) | 15 min | $10670.15 | +6.7% | 58 | 0.64 | 41.4% | 1.12 | -11.3% | 0.0% | 6.7% | 44.6% | 25.0% | — / — / — | 59.7% (-17%) | active |
| 90 | MS1. Momentum +2.7% in 2 candles · market specialist: bull | 5 min | $10626.32 | +6.3% | 9 | 0.1 | 44.4% | 1.77 | -13.3% | 6.26% | 0.0% | 0.0% | 22.2% | 11.1% / 0.0% / 0.0% | — | active |
| 91 | RV261211103. Grok exit on our best short: down market, 2.5x target · fix: read 4-hour candles | 15 min | $10345.07 | +3.5% | 26 | 0.29 | 42.3% | 1.13 | -11.9% | 0.0% | 3.45% | 23.1% | 15.4% | — / — / — | 60.1% (-17%) | active |
| 92 | RS121011. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · only in up markets | 15 min | $10288.62 | +2.9% | 20 | 0.22 | 40.0% | 1.17 | -9.3% | 2.89% | 0.0% | 35.0% | 40.0% | — / — / — | 62.3% (-12%) | active |
| 93 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10261.38 | +2.6% | 35 | 0.39 | 62.9% | 1.98 | -2.4% | -1.01% | 3.66% | 37.1% | 11.4% | — / — / — | 94.4% (-0%) | active |
| 94 | LV7. Resistance break (3+ touches) · 1-hour chart | 15 min | $10195.73 | +2.0% | 92 | 1.02 | 29.3% | 1.03 | -25.3% | 21.29% | -15.94% | 34.8% | 38.0% | 35.9% / 7.6% / 26.1% | 38.0% (-34%) | active |
| 95 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.23 | +0.6% | 6 | 0.07 | 66.7% | 2.57 | -0.7% | 0.57% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 96 | RS121106. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 4-hour chart | 15 min | $10039.58 | +0.4% | 54 | 0.6 | 46.3% | 0.99 | -22.1% | -13.11% | 15.55% | 24.5% | 30.2% | — / — / — | 58.6% (-24%) | active |
| 97 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10027.77 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 98 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.30 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 99 | SR1. Resistance zone break, lines on daily chart, 2+ touches (Brandon's rules) · 1-hour chart | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 100 | SR2. Resistance zone break, lines on daily chart, 3+ touches (Brandon's rules) · 1-hour chart | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 101 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.07 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | 100.0% | 0.0% | — / — / — | — | active |
| 102 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9841.91 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | 83.3% | 0.0% | — / — / — | — | active |
| 103 | LV12. Resistance break, line on the daily chart (2% touch) · 1-hour chart | 15 min | $9840.98 | -1.6% | 2 | 0.02 | 50.0% | 0.12 | -3.1% | -0.08% | -1.51% | 0.0% | 50.0% | 0.0% / 0.0% / 50.0% | — | active |
| 104 | RS121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · only in up markets | 5 min | $9710.43 | -2.9% | 21 | 0.23 | 33.3% | 0.83 | -13.7% | -2.9% | 0.0% | 38.1% | 19.0% | — / — / — | 43.5% (-14%) | active |
| 105 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9632.36 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.52% | 0.89% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 106 | LV8. Short: Support break (down) (3+ touches) · 1-hour chart | 15 min | $9631.81 | -3.7% | 92 | 1.02 | 38.0% | 0.92 | -18.6% | -9.23% | 6.12% | 44.4% | 26.7% | — / — / — | 39.2% (-23%) | active |
| 107 | MS3. Volume spike, Grok-style exit, held 48 h · market specialist: rising and flat markets | 5 min | $9631.67 | -3.7% | 37 | 0.41 | 37.8% | 0.79 | -12.4% | 0.97% | -4.6% | 13.5% | 13.5% | 29.7% / 0.0% / 13.5% | 29.0% (-16%) | active |
| 108 | LV10. Short: Breakdown retest (2+ touches) · 1-hour chart | 15 min | $9428.23 | -5.7% | 119 | 1.32 | 40.3% | 0.9 | -20.5% | -14.89% | 10.78% | 42.9% | 28.6% | — / — / — | 43.4% (-32%) | active |
| 109 | LV6. Short: Triple-top neckline break (down) · 1-hour chart | 15 min | $9235.52 | -7.6% | 98 | 1.09 | 38.8% | 0.83 | -21.0% | -16.08% | 10.06% | 51.5% | 22.7% | — / — / — | 28.9% (-31%) | active |
| 110 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9013.63 | -9.9% | 22 | 0.24 | 31.8% | 0.53 | -19.6% | -9.86% | 0.0% | 45.5% | 31.8% | — / — / — | 15.5% (-22%) | active |
| 111 | LV4. Short: Double top · 4-hour chart | 15 min | $8897.31 | -11.0% | 68 | 0.76 | 48.5% | 0.81 | -29.8% | -19.58% | 10.63% | 25.8% | 18.2% | — / — / — | 32.5% (-37%) | active |
| 112 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8703.50 | -13.0% | 47 | 0.52 | 40.4% | 0.82 | -39.4% | 2.04% | -14.7% | 2.2% | 4.3% | 14.6% / 0.0% / 8.3% | 15.5% (-54%) | active |
| 113 | LV11. Resistance break, line on the 4-hour chart (1% touch) · 1-hour chart | 15 min | $8620.14 | -13.8% | 35 | 0.39 | 25.7% | 0.44 | -22.8% | -3.23% | -10.92% | 28.6% | 40.0% | 28.6% / 8.6% / 22.9% | 5.3% (-26%) | active |
| 114 | SR. Short: random entries (control) | 5 min | $8539.35 | -14.6% | 326 | 3.62 | 48.5% | 0.84 | -34.9% | -29.76% | 21.57% | 34.4% | 26.6% | — / — / — | 40.7% (-32%) | active |
| 115 | L7. Random entries, limit buys (control) | 5 min | $6778.63 | -32.2% | 343 | 3.81 | 39.7% | 0.72 | -44.8% | -5.78% | -28.05% | 29.1% | 33.8% | 22.5% / 0.6% / 28.9% | 0.0% (-69%) | active |
| 116 | Y. Random entries (control) | 5 min | $6030.32 | -39.7% | 334 | 3.71 | 38.3% | 0.64 | -48.2% | -9.83% | -33.12% | 30.2% | 29.9% | 21.1% / 0.9% / 27.3% | 0.0% (-70%) | active |
| 117 | Z. Random entries, quick exits (control) | 5 min | $4748.25 | -52.5% | 1199 | 13.32 | 26.0% | 0.6 | -53.1% | -32.91% | -29.23% | 25.8% | 29.7% | 18.3% / 0.5% / 20.8% | 0.0% (-90%) | active |
| 118 | A. Current bot | 15 min | $397.50 | -20.5% | 204 | 2.27 | 31.4% | 0.84 | -44.6% | 8.97% | -27.04% | 33.8% | 37.3% | 25.7% / 6.8% / 25.2% | 1.2% (-68%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.75% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 25 | 44.0% | +7.62% | +7.18% | -4.34% / +8.18% | 80.0% | 6.9 | +3.66% | +8.3% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 52 | 50.0% | +5.22% | +4.82% | -0.60% / +6.27% | 59.6% | 3.22 | +1.50% | +8.5% | wins raw and in its run |
| N121116. Short: early signs of a drop: S&P 500 over the last hour (ma | 213 | 10.8% | +5.29% | +4.76% | +3.40% / +6.46% | 64.3% | 3.49 | +4.00% | +36.5% | wins raw and in its run |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 180 | 11.7% | +5.17% | +4.69% | +3.12% / +5.39% | 78.3% | 3.84 | +4.57% | +38.0% | wins raw and in its run |
| U121104. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 181 | 7.7% | +5.13% | +4.66% | +2.93% / +5.39% | 77.3% | 3.78 | +5.70% | +32.9% | wins raw and in its run |
| K121103. Short: big-swing signs: day of the week (0 = Monday, UTC) 2  | 169 | 8.3% | +5.01% | +4.56% | +4.21% / +5.67% | 68.6% | 4.38 | +5.66% | +33.8% | wins raw and in its run |
| N121114. Short: early signs of a drop: S&P 500 over the last hour (ma | 261 | 10.3% | +4.09% | +3.59% | +2.46% / +5.23% | 70.1% | 3.14 | +3.63% | +46.7% | wins raw and in its run |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 296 | 11.5% | +4.05% | +3.56% | +2.34% / +5.13% | 62.8% | 2.92 | +3.36% | +51.7% | wins raw and in its run |
| N121113. Short: early signs of a drop: S&P 500 over the last hour (ma | 315 | 11.4% | +3.79% | +3.32% | +2.01% / +4.96% | 60.3% | 2.86 | +3.75% | +59.0% | wins raw and in its run |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 57 | 43.9% | +3.69% | +3.30% | +3.30% / — | 54.4% | 2.64 | +0.66% | +8.0% | beats random, not enough to win |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.07% | +2.45% / +4.38% | 73.5% | 6.41 | +3.08% | +23.9% | wins raw and in its run |
| N121124. Short: early signs of a drop: S&P 500 over the last hour (ma | 354 | 11.9% | +3.25% | +2.80% | +2.01% / +3.66% | 57.1% | 2.55 | +2.58% | +41.0% | wins raw and in its run |
| H121102. Short: early signs of a drop: S&P 500 over the last hour (ma | 226 | 15.9% | +2.99% | +2.53% | +0.64% / +7.02% | 60.2% | 2.54 | +2.56% | +30.9% | wins raw and in its run |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 408 | 11.8% | +2.95% | +2.50% | +0.83% / +4.40% | 60.8% | 2.59 | +2.78% | +46.0% | wins raw and in its run |
| RV261211117. Bounce after a 7% drop · 5m · fix: sell at 2x the risk (fixe | 46 | 52.2% | +2.82% | +2.43% | +2.06% / +2.79% | 58.7% | 1.81 | +2.36% | +19.9% | wins raw and in its run |
| N121118. Short: early signs of a drop: S&P 500 over the last hour (ma | 390 | 12.1% | +2.84% | +2.39% | +0.47% / +4.59% | 61.5% | 2.53 | +1.08% | +15.8% | wins raw and in its run |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 401 | 12.2% | +2.80% | +2.35% | +1.13% / +3.65% | 57.9% | 2.35 | +2.27% | +39.8% | wins raw and in its run |
| N121117. Short: early signs of a drop: S&P 500 over the last hour (ma | 420 | 12.4% | +2.78% | +2.33% | +0.78% / +4.08% | 59.5% | 2.49 | +2.28% | +39.5% | wins raw and in its run |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 424 | 11.3% | +2.67% | +2.22% | +0.92% / +3.72% | 60.6% | 2.4 | +2.26% | +36.5% | wins raw and in its run |
| W121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 335 | 16.1% | +2.62% | +2.18% | +0.95% / +4.15% | 59.4% | 2.43 | +2.11% | +40.0% | wins raw and in its run |
| N121122. Short: early signs of a drop: S&P 500 over the last hour (ma | 441 | 12.2% | +2.57% | +2.12% | +0.84% / +3.50% | 57.8% | 2.35 | +2.25% | +43.1% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 444 | 12.2% | +2.49% | +2.04% | +0.83% / +3.34% | 57.7% | 2.32 | +2.23% | +44.2% | wins raw and in its run |
| N121121. Short: early signs of a drop: S&P 500 over the last hour (ma | 444 | 12.2% | +2.48% | +2.03% | +0.83% / +3.32% | 57.7% | 2.31 | +2.23% | +44.0% | wins raw and in its run |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 219 | 20.1% | +2.46% | +2.02% | +0.93% / +3.04% | 60.3% | 2.34 | +1.94% | +38.8% | wins raw and in its run |
| R121108. Short: early signs of a drop: S&P 500 over the last hour (ma | 464 | 12.5% | +2.41% | +1.97% | +1.77% / +2.18% | 67.5% | 2.4 | +1.77% | +35.1% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3644 | 32.9% | -0.10% | -0.51% | -0.41% / -0.71% | 27.7% | 0.5 | -0.49% | -52.5% | beats random, not enough to win |
| Y. Random entries (control) | 1812 | 18.4% | -0.34% | -0.75% | -0.48% / -1.25% | 37.8% | 0.61 | -0.73% | -39.7% | no better than random |
| A. Current bot | 1453 | 14.0% | -0.48% | -1.18% | -0.96% / -1.82% | 30.6% | 0.49 | -0.78% | -20.5% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.9%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 38 | 100.0% | +1.39% / +2.68% | +2.45% / +4.40% | target 2R | +2.68% / +2.30% | +0.98% | +2.30% / +4.06% / +2.35% |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 25 | 100.0% | +2.29% / — | +0.66% / — | hold 12h | +2.39% / — | — | — / — / — |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 49 | 100.0% | +1.81% / -1.26% | +0.37% / -4.53% | hold 12h | +2.03% / +0.07% | -0.95% | +0.07% / +0.07% / +0.07% |
| RV26121198. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m · f | 30 | 88.9% | +0.64% / +2.86% | +0.72% / +0.67% | target 1R, stop x2 | +2.34% / +4.32% | +1.08% | +4.32% / +6.39% / +4.32% |
| N121118. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | 86.7% | +1.74% / +2.09% | +0.88% / +1.37% | target 2R | +1.79% / +4.08% | -0.23% | +4.08% / +1.68% / +4.61% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 38 | 84.2% | +1.39% / +2.68% | +1.50% / +2.69% | target 2R, stop x2 | +2.70% / +2.85% | +0.98% | +2.18% / +3.47% / +2.85% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 39 | 80.0% | +1.51% / +2.68% | +0.07% / +0.96% | target 2R, stop x2 | +2.80% / +2.42% | +0.98% | +0.83% / +2.98% / +2.42% |
| Q121103. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 23 | 77.8% | +2.04% / +4.47% | +0.94% / +3.37% | target 1R, stop x2 | +1.72% / +4.34% | +0.74% | +4.34% / +2.90% / +4.34% |
| N121119. Short: early signs of a drop: S&P 500 over the last hour (ma | 70 | 73.0% | +0.60% / +2.90% | +0.17% / +2.77% | target 1.5R, stop x2 | +1.32% / +8.33% | -0.14% | +3.11% / +7.70% / +8.33% |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +0.87% / +2.03% | +0.88% / +3.61% | target 1.5R, stop x1.5 | +2.28% / +3.74% | +1.04% | +2.97% / +3.74% / +3.44% |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +0.88% / +2.03% | +0.84% / +3.61% | target 1.5R, stop x1.5 | +2.16% / +3.74% | +1.04% | +2.97% / +3.74% / +3.44% |
| N121116. Short: early signs of a drop: S&P 500 over the last hour (ma | 25 | 72.7% | +0.78% / +3.73% | +0.89% / +9.84% | target 3R | +2.33% / +10.71% | +0.52% | +10.71% / +10.71% / +10.71% |
| N121114. Short: early signs of a drop: S&P 500 over the last hour (ma | 29 | 71.4% | +0.90% / +2.75% | +3.23% / +4.20% | hold 24h | +0.73% / +2.35% | +0.06% | +2.35% / +2.35% / +2.35% |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | 70.8% | +1.81% / +1.45% | +1.42% / +3.54% | target 3R | +2.32% / +4.86% | -0.23% | +4.86% / +5.42% / +5.47% |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 70.6% | +0.88% / +2.03% | +0.41% / +3.61% | target 1.5R, stop x1.5 | +2.16% / +3.73% | +1.10% | +2.94% / +3.73% / +3.25% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +3.09% | +1.35% / +2.44% | target 1.5R, stop x2 | +0.56% / +2.73% | +0.07% | +0.70% / +3.04% / +2.73% |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +3.09% | +1.35% / +2.44% | target 1.5R, stop x2 | +0.56% / +2.73% | +0.07% | +0.70% / +3.04% / +2.73% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.69% / — | +2.14% / — | hold 12h | +2.98% / — | — | — / — / — |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | 69.6% | +1.55% / +2.45% | +1.11% / +1.77% | target 2R, stop x2 | +2.16% / +3.53% | -0.21% | +3.09% / +3.50% / +3.53% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 56 | 68.3% | +1.55% / +2.35% | +1.78% / +2.84% | target 2R, stop x2 | +2.14% / +3.67% | +0.02% | +3.16% / +3.47% / +3.67% |
| A. Current bot | 206 | 46.7% | +0.67% / -2.32% | -0.33% / -1.85% | target 3R, stop x2 | +0.11% / -3.03% | -1.28% | -2.20% / -2.22% / -3.03% |
| Z. Random entries, quick exits (control) | 1202 | 43.0% | +0.14% / -0.87% | -0.41% / -0.66% | hold 12h, stop x1.5 | -0.39% / -0.87% | -0.63% | -0.63% / -0.87% / -1.31% |
| Y. Random entries (control) | 337 | 42.8% | +0.49% / -0.93% | -0.43% / -1.25% | hold 24h, stop x2 | -0.09% / -1.33% | -0.55% | -1.41% / -1.45% / -1.33% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N121113. Short: early signs of a drop: S&P 500 over the last hour (ma | 36 | +8.81% | +4.84% | 56.4% | 19.4% | 5.6% | 16.7% | 33.9 |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 34 | +9.70% | +4.54% | 48.0% | 14.7% | 5.9% | 9.1% | 31.7 |
| N121114. Short: early signs of a drop: S&P 500 over the last hour (ma | 27 | +10.71% | +4.72% | 44.1% | 18.5% | 0.0% | 0.0% | 54.9 |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 48 | +7.93% | +3.81% | 48.4% | 12.5% | 2.1% | 6.5% | 27.3 |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.98% | 47.6% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121121. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.97% | 47.4% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121122. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.70% | +3.06% | 46.8% | 18.5% | 9.3% | 15.6% | 22.8 |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.62% | +2.89% | 44.1% | 25.0% | 11.4% | 8.0% | 22.2 |
| N121124. Short: early signs of a drop: S&P 500 over the last hour (ma | 42 | +7.30% | +3.44% | 48.4% | 19.0% | 11.9% | 13.0% | 28.5 |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.60% | +2.86% | 43.9% | 25.0% | 11.4% | 8.0% | 22.2 |
| W121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.84% | 47.6% | 24.1% | 13.0% | 16.7% | 24.1 |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | +7.12% | +3.06% | 44.0% | 24.5% | 12.2% | 10.7% | 23.8 |
| N121117. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +7.15% | +3.16% | 45.5% | 19.2% | 7.7% | 3.1% | 24.2 |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.44% | +2.62% | 41.2% | 25.0% | 11.4% | 4.2% | 19.7 |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 21 | +8.92% | +5.57% | 62.5% | 9.5% | 4.8% | 25.0% | 47.4 |
| RV26121134. Contest bot rules, limit buys · fix: trade only in an uptren | 57 | +6.29% | +1.85% | 30.6% | 10.5% | 3.5% | 4.2% | 8.6 |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +5.70% | +2.71% | 47.7% | 6.7% | 4.4% | 18.5% | 20.7 |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 48 | +7.25% | +3.11% | 43.0% | 12.5% | 2.1% | 3.2% | 24.8 |
| N121116. Short: early signs of a drop: S&P 500 over the last hour (ma | 23 | +13.09% | +5.58% | 42.6% | 26.1% | 17.4% | 21.4% | 47.2 |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | +5.89% | +2.19% | 39.7% | 21.9% | 10.9% | 12.5% | 18.8 |
| Y. Random entries (control) | 334 | +3.08% | -0.43% | -10.2% | 12.3% | 3.3% | 9.4% | 6.7 |
| Z. Random entries, quick exits (control) | 1199 | +1.47% | -0.19% | -5.1% | 0.9% | 0.0% | 0.6% | 1.7 |
| A. Current bot | 204 | +4.09% | -0.29% | 0.2% | 16.7% | 5.9% | 10.9% | 5.0 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (17); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121113. Short: early signs of a drop: S&P 500 over the last hou | 5.23 | 13.15 | 3.04 | 0.918 | -0.41 | 9.61% | 37.4% | 61.5% | -3.53% | -1.89% | 11.6 days |
| N121114. Short: early signs of a drop: S&P 500 over the last hou | 4.56 | 9.95 | 2.55 | 0.817 | -0.33 | 8.2% | 39.6% | 61.5% | -3.48% | -3.67% | 20.0 days |
| N121121. Short: early signs of a drop: S&P 500 over the last hou | 4.33 | 11.46 | 2.71 | 0.806 | -0.37 | 6.99% | 34.1% | 53.8% | -2.25% | -1.63% | 14.1 days |
| N121124. Short: early signs of a drop: S&P 500 over the last hou | 4.21 | 10.68 | 2.54 | 0.783 | -0.36 | 6.32% | 36.3% | 46.2% | -3.09% | -1.66% | 11.0 days |
| N121122. Short: early signs of a drop: S&P 500 over the last hou | 4.13 | 10.12 | 2.52 | 0.763 | -0.37 | 6.74% | 35.2% | 53.8% | -3.31% | -1.63% | 14.1 days |
| W121101. Short: early signs of a drop: S&P 500 over the last hou | 3.94 | 10.08 | 2.52 | 0.726 | -0.36 | 6.14% | 33.0% | 61.5% | -2.95% | -1.63% | 16.8 days |
| N121117. Short: early signs of a drop: S&P 500 over the last hou | 3.85 | 9.26 | 2.3 | 0.704 | -0.41 | 5.4% | 34.1% | 53.8% | -3.28% | -1.89% | 8.8 days |
| H121102. Short: early signs of a drop: S&P 500 over the last hou | 3.75 | 8.77 | 2.31 | 0.679 | -0.28 | 5.11% | 26.4% | 46.2% | -3.2% | -2.12% | 17.2 days |
| N121119. Short: early signs of a drop: S&P 500 over the last hou | 2.97 | 6.6 | 1.94 | 0.503 | -0.35 | 3.26% | 27.5% | 46.2% | -2.93% | -1.92% | 35.5 days |
| N121116. Short: early signs of a drop: S&P 500 over the last hou | 2.96 | 5.29 | 2.02 | 0.5 | -0.44 | 4.51% | 38.5% | 53.8% | -6.69% | -6.75% | 30.1 days |
| K121103. Short: big-swing signs: day of the week (0 = Monday, UT | 5.68 | 16.36 | 3.64 | 0.452 | -0.18 | 7.12% | 19.8% | 46.2% | -3.61% | 0.0% | 4.1 days |
| N121123. Short: early signs of a drop: S&P 500 over the last hou | 2.29 | 5.13 | 1.63 | 0.352 | -0.33 | 1.49% | 26.4% | 38.5% | -2.78% | -2.85% | 31.8 days |
| U121104. Short: 1.5R-in-a-week signs: 10-year Treasury yield tod | 5.06 | 16.97 | 3.6 | 0.283 | -0.26 | 5.72% | 24.2% | 38.5% | -2.15% | -2.06% | 7.7 days |
| N121118. Short: early signs of a drop: S&P 500 over the last hou | 1.65 | 3.05 | 1.1 | 0.246 | -0.36 | 0.02% | 29.7% | 46.2% | -3.9% | -5.37% | 14.8 days |
| R121004. Short: early signs of a drop: S&P 500 over the last hou | 4.42 | 12.56 | 2.64 | 0.174 | -0.31 | 6.03% | 31.9% | 53.8% | -2.78% | -1.66% | 9.3 days |
| R121101. Short: early signs of a drop: S&P 500 over the last hou | 4.49 | 12.81 | 2.56 | 0.173 | -0.35 | 6.63% | 31.9% | 46.2% | -3.04% | -1.05% | 9.3 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.33 | 11.5 | 2.71 | 0.166 | -0.37 | 7.0% | 34.1% | 53.8% | -2.25% | -1.63% | 14.1 days |
| N121104. Short: early signs of a drop: S&P 500 over the last hou | 4.24 | 9.99 | 2.43 | 0.164 | -0.44 | 7.89% | 37.4% | 53.8% | -5.05% | -5.38% | 21.2 days |
| R121104. Short: early signs of a drop: S&P 500 over the last hou | 4.39 | 12.45 | 2.52 | 0.157 | -0.36 | 6.39% | 31.9% | 46.2% | -3.05% | -1.5% | 9.3 days |
| R121108. Short: early signs of a drop: S&P 500 over the last hou | 4.21 | 10.25 | 2.87 | 0.153 | -0.27 | 6.22% | 39.6% | 53.8% | -2.43% | -2.68% | 20.0 days |
| Y. Random entries (control) | -4.72 | -5.37 | -3.59 | 0.0 | 0.49 | -8.49% | 42.9% | 15.4% | -7.09% | -11.08% | 77.2 days |
| Z. Random entries, quick exits (control) | -8.45 | -8.92 | -9.16 | 0.0 | 0.27 | -19.89% | 19.8% | 7.7% | -8.28% | -11.28% | 77.2 days |
| A. Current bot | -1.73 | -2.93 | -2.21 | 0.0 | 0.27 | -2.66% | 33.0% | 23.1% | -4.68% | -11.68% | 74.0 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N121104 | +51.7% | 100% of 3 | yes | stop x0.75: +59.0% |
| X121103 | +46.0% | 100% of 3 | yes | stop x0.75: +39.5% |
| R121001 | +44.2% | 100% of 4 | yes | stop x0.75: +44.0% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H121102 | T121101 | US morning (8 AM-12 PM ET) | $+2615.85 / $+3478.75 | no |
