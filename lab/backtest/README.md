# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-12 to 2026-12-11) on 40 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 52 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N121126. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $16016.37 | +60.2% | 27 | 0.3 | 66.7% | 4.6 | -7.2% | 1.9% | 57.17% | 42.3% | 26.9% | — / — / — | 100.0% (+29%) | retired |
| 2 | N121113. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $15861.96 | +58.6% | 36 | 0.4 | 66.7% | 3.45 | -8.3% | 1.65% | 56.05% | 34.3% | 28.6% | — / — / — | 99.5% (+27%) | active |
| 3 | N121132. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · sweep: stop x1.5 | 5 min | $15153.49 | +51.5% | 45 | 0.5 | 62.2% | 2.57 | -7.6% | 3.19% | 46.85% | 34.1% | 36.4% | — / — / — | 99.8% (+25%) | retired |
| 4 | N121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $15093.40 | +50.9% | 34 | 0.38 | 64.7% | 2.74 | -11.6% | -7.33% | 62.88% | 29.4% | 20.6% | — / — / — | 98.9% (+14%) | active |
| 5 | T121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits | 5 min | $14893.91 | +48.9% | 50 | 0.56 | 60.0% | 2.58 | -7.6% | -1.71% | 51.53% | 33.3% | 35.4% | — / — / — | 99.8% (+24%) | active |
| 6 | N121128. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $14588.33 | +45.9% | 27 | 0.3 | 74.1% | 4.01 | -8.5% | -1.96% | 48.8% | 11.1% | 3.7% | — / — / — | 99.3% (+14%) | retired |
| 7 | N121115. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $14585.20 | +45.9% | 42 | 0.47 | 57.1% | 2.39 | -9.0% | 2.11% | 42.84% | 36.6% | 31.7% | — / — / — | 99.5% (+17%) | retired |
| 8 | X121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $14513.52 | +45.1% | 48 | 0.53 | 64.6% | 2.45 | -10.0% | 3.43% | 40.32% | 29.8% | 23.4% | — / — / — | 99.1% (+19%) | active |
| 9 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14389.49 | +43.9% | 54 | 0.6 | 61.1% | 2.37 | -9.2% | 5.43% | 36.49% | 49.1% | 26.4% | — / — / — | 99.5% (+19%) | active |
| 10 | N121134. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · sweep: time limit x2 | 5 min | $14071.73 | +40.7% | 40 | 0.44 | 52.5% | 2.36 | -9.2% | -4.52% | 47.38% | 33.3% | 35.9% | — / — / — | 99.7% (+17%) | retired |
| 11 | N121131. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · sweep: stop x0.75 | 5 min | $14051.21 | +40.5% | 50 | 0.56 | 58.0% | 2.3 | -8.3% | -1.71% | 42.95% | 39.6% | 33.3% | — / — / — | 99.4% (+16%) | retired |
| 12 | W121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down | 5 min | $14011.38 | +40.1% | 54 | 0.6 | 55.6% | 2.27 | -6.4% | 0.76% | 39.06% | 56.6% | 28.3% | — / — / — | 99.6% (+16%) | active |
| 13 | N121125. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $13936.92 | +39.4% | 52 | 0.58 | 61.5% | 2.15 | -9.1% | 4.16% | 33.8% | 40.0% | 18.0% | — / — / — | 98.8% (+14%) | retired |
| 14 | R121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $13921.21 | +39.2% | 44 | 0.49 | 56.8% | 2.46 | -7.6% | 3.39% | 34.64% | 50.0% | 15.9% | — / — / — | 98.7% (+12%) | active |
| 15 | R121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $13881.26 | +38.8% | 44 | 0.49 | 56.8% | 2.42 | -7.6% | 3.02% | 34.75% | 47.7% | 18.2% | — / — / — | 98.7% (+11%) | active |
| 16 | U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and coin vs its 50-day average under · 5m | 5 min | $13804.93 | +38.0% | 21 | 0.23 | 76.2% | 4.91 | -6.1% | -4.06% | 43.89% | 33.3% | 14.3% | — / — / — | 99.8% (+20%) | active |
| 17 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13750.14 | +37.5% | 62 | 0.69 | 51.6% | 1.96 | -11.2% | 4.6% | 31.45% | 43.5% | 17.7% | — / — / — | 99.2% (+11%) | active |
| 18 | N121133. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · sweep: time limit x0.5 | 5 min | $13745.95 | +37.5% | 53 | 0.59 | 58.5% | 2.32 | -6.9% | -1.51% | 39.57% | 44.2% | 26.9% | — / — / — | 99.6% (+16%) | retired |
| 19 | W121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13714.61 | +37.1% | 62 | 0.69 | 51.6% | 1.95 | -11.5% | 4.21% | 31.61% | 41.9% | 17.7% | — / — / — | 99.0% (+11%) | active |
| 20 | RV26121134. Contest bot rules, limit buys · fix: trade only in an uptrend | 15 min | $13693.37 | +36.9% | 57 | 0.63 | 40.4% | 1.97 | -9.7% | 36.93% | 0.0% | 36.8% | 43.9% | 31.6% / 7.0% / 19.3% | 96.5% (+2%) | active |
| 21 | R121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13618.07 | +36.2% | 45 | 0.5 | 60.0% | 2.36 | -6.4% | 0.54% | 35.45% | 45.5% | 25.0% | — / — / — | 99.3% (+13%) | active |
| 22 | N121130. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $13585.15 | +35.9% | 23 | 0.26 | 60.9% | 2.82 | -17.1% | -14.49% | 58.88% | 36.4% | 31.8% | — / — / — | 97.0% (+4%) | retired |
| 23 | X121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 | 5 min | $13571.94 | +35.7% | 48 | 0.53 | 64.6% | 2.17 | -10.2% | 3.43% | 31.22% | 40.4% | 8.5% | — / — / — | 98.9% (+13%) | active |
| 24 | R121107. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only · down/chop market only | 5 min | $13527.97 | +35.3% | 44 | 0.49 | 54.5% | 2.32 | -7.8% | 0.45% | 34.67% | 50.0% | 18.2% | — / — / — | 98.4% (+8%) | active |
| 25 | W121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only | 5 min | $13420.75 | +34.2% | 62 | 0.69 | 50.0% | 1.87 | -11.4% | 2.07% | 31.49% | 43.5% | 17.7% | — / — / — | 98.2% (+9%) | active |
| 26 | R121108. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 · down/chop market only | 5 min | $13384.15 | +33.8% | 58 | 0.64 | 62.1% | 2.07 | -7.1% | -2.37% | 37.09% | 45.6% | 29.8% | — / — / — | 99.7% (+16%) | active |
| 27 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13368.65 | +33.7% | 80 | 0.89 | 58.8% | 1.74 | -14.7% | -0.23% | 33.99% | 45.6% | 34.2% | — / — / — | 99.4% (+16%) | active |
| 28 | U121106. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and Fear & Greed index under 48 · 5m | 5 min | $13292.45 | +32.9% | 14 | 0.16 | 78.6% | 10.11 | -5.5% | 0.0% | 32.92% | 21.4% | 21.4% | — / — / — | — | new idea (not added) |
| 29 | W121109. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only when funding rate per hour (+ = longs crowded) +0.10 bp or more | 15 min | $13275.73 | +32.8% | 65 | 0.72 | 46.2% | 1.7 | -8.7% | 1.96% | 30.21% | 45.3% | 28.1% | — / — / — | 97.7% (+8%) | active |
| 30 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $13255.55 | +32.6% | 75 | 0.83 | 54.7% | 1.71 | -16.0% | -1.39% | 34.42% | 43.2% | 28.4% | — / — / — | 98.4% (+10%) | active |
| 31 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $12953.85 | +29.5% | 62 | 0.69 | 66.1% | 1.95 | -6.4% | 0.79% | 28.53% | 49.2% | 24.6% | — / — / — | 99.5% (+12%) | active |
| 32 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12831.96 | +28.3% | 84 | 0.93 | 61.9% | 1.66 | -13.9% | 1.64% | 26.25% | 47.0% | 28.9% | — / — / — | 99.4% (+12%) | active |
| 33 | MD1. Contest rules, up market only | 15 min | $12825.97 | +28.3% | 64 | 0.71 | 42.2% | 1.64 | -11.8% | 28.26% | 0.0% | 40.6% | 39.1% | 29.7% / 10.9% / 23.4% | 90.5% (-8%) | retired |
| 34 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12812.10 | +28.1% | 70 | 0.78 | 50.0% | 1.54 | -8.7% | 4.18% | 22.98% | 45.7% | 24.3% | — / — / — | 94.7% (-1%) | active |
| 35 | RV261211127. Short: stocks falling, coin turning down · fix: read 4-hour candles | 5 min | $12740.60 | +27.4% | 19 | 0.21 | 36.8% | 2.73 | -8.9% | 5.81% | 20.41% | 11.1% | 27.8% | — / — / — | — | new idea (not added) |
| 36 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12701.04 | +27.0% | 96 | 1.07 | 47.9% | 1.43 | -10.8% | -2.02% | 29.63% | 38.9% | 32.6% | — / — / — | 96.9% (+4%) | active |
| 37 | RV26121191. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 · fix: the exit its own trades liked best (target 1R, stop x2) | 5 min | $12616.44 | +26.2% | 77 | 0.86 | 55.8% | 1.69 | -11.6% | -0.76% | 27.13% | 37.3% | 21.3% | — / — / — | 98.6% (+8%) | active |
| 38 | R121103. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · up/down market only | 15 min | $12602.99 | +26.0% | 73 | 0.81 | 50.7% | 1.51 | -8.8% | 4.49% | 20.61% | 37.5% | 34.7% | — / — / — | 93.5% (-2%) | active |
| 39 | W121103. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -1.1% or more | 5 min | $12570.28 | +25.7% | 34 | 0.38 | 47.1% | 2.25 | -5.4% | 18.04% | 6.49% | 44.1% | 35.3% | 48.6% / 20.0% / 20.0% | 96.7% (+4%) | active |
| 40 | RV261211149. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only · fix: read 4-hour candles | 5 min | $12473.49 | +24.7% | 19 | 0.21 | 57.9% | 2.98 | -4.6% | 25.7% | -0.77% | 42.1% | 52.6% | 31.6% / 21.1% / 21.1% | — | new idea (not added) |
| 41 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12437.63 | +24.4% | 36 | 0.4 | 55.6% | 2.27 | -4.9% | 15.88% | 7.33% | 40.0% | 42.9% | 47.2% / 22.2% / 19.4% | 98.1% (+6%) | active |
| 42 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12382.63 | +23.8% | 34 | 0.38 | 73.5% | 5.9 | -5.0% | 1.68% | 21.78% | 17.6% | 20.6% | — / — / — | 100.0% (+13%) | active |
| 43 | U121105. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -9.2% and MicroStrategy stock today -0.3% to +2 · 15m | 15 min | $12360.48 | +23.6% | 12 | 0.13 | 83.3% | 5.33 | -5.2% | -1.19% | 25.1% | 9.1% | 36.4% | — / — / — | — | new idea (not added) |
| 44 | RS121010. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · exit: hold 24h, stop x1.5 | 5 min | $12281.87 | +22.8% | 32 | 0.36 | 56.2% | 2.47 | -4.2% | 18.57% | 3.59% | 37.5% | 43.8% | 33.3% / 21.2% / 27.3% | 97.4% (+3%) | active |
| 45 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12278.87 | +22.8% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.2% | 7.52% | 42.4% | 39.4% | 47.1% / 20.6% / 20.6% | 95.6% (+2%) | active |
| 46 | S121133. Short: Double bottom · 15m | 15 min | $12104.87 | +21.1% | 33 | 0.37 | 48.5% | 2.15 | -9.9% | -0.8% | 22.03% | 33.3% | 45.5% | — / — / — | 97.2% (+4%) | active |
| 47 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $12017.40 | +20.2% | 63 | 0.7 | 50.8% | 1.65 | -5.1% | 17.95% | 1.88% | 40.3% | 41.9% | 46.0% / 27.0% / 17.5% | 90.1% (-5%) | active |
| 48 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11982.00 | +19.8% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 12.15% | 6.84% | 46.4% | 39.3% | 62.1% / 20.7% / 10.3% | 94.5% (-1%) | active |
| 49 | RV261211150. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only · fix: wider stop (x1.5) | 5 min | $11841.68 | +18.4% | 28 | 0.31 | 50.0% | 2.0 | -5.1% | 18.4% | 0.02% | 46.4% | 42.9% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | new idea (not added) |
| 50 | RV26121183. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits · fix: let winners run (trailing stop) | 5 min | $11812.73 | +18.1% | 53 | 0.59 | 50.9% | 1.61 | -6.6% | 14.95% | 2.76% | 40.4% | 42.3% | 47.2% / 18.9% / 17.0% | 86.2% (-7%) | active |
| 51 | RV261211123. Volume spike (5x), futures fees · up/chop market only · looser exits · fix: let winners run (trailing stop) | 5 min | $11730.68 | +17.3% | 28 | 0.31 | 53.6% | 2.06 | -5.6% | 14.23% | 2.69% | 46.4% | 32.1% | 53.6% / 25.0% / 10.7% | 94.0% (-1%) | active |
| 52 | RV261211143. Volume spike (5x), futures fees · up/chop market only · fix: let winners run (trailing stop) | 5 min | $11730.68 | +17.3% | 28 | 0.31 | 53.6% | 2.06 | -5.6% | 14.23% | 2.69% | 46.4% | 32.1% | 53.6% / 25.0% / 10.7% | 94.0% (-1%) | new idea (not added) |
| 53 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11658.94 | +16.6% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 16.59% | 14.3% | 23.8% | — / — / — | 81.5% (-9%) | active |
| 54 | RV26121178. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower · fix: let winners run (trailing stop) | 5 min | $11621.21 | +16.2% | 42 | 0.47 | 50.0% | 1.65 | -6.8% | 17.07% | -0.74% | 41.5% | 43.9% | 40.5% / 9.5% / 26.2% | 85.7% (-6%) | active |
| 55 | RV261211136. Momentum +2.7% in 2 candles · 5m · fix: the exit its own trades liked best (target 2R, stop x2) | 5 min | $11559.26 | +15.6% | 46 | 0.51 | 41.3% | 1.43 | -6.7% | 15.96% | -0.32% | 15.9% | 29.5% | 34.8% / 6.5% / 26.1% | 81.7% (-12%) | new idea (not added) |
| 56 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $11506.57 | +15.1% | 33 | 0.37 | 54.5% | 1.78 | -8.7% | 4.18% | 10.45% | 39.4% | 24.2% | — / — / — | 94.1% (-1%) | active |
| 57 | RV261211131. Volume spike +2.4% on 3.2x volume · 5m · fix: the exit its own trades liked best (hold 12h) | 5 min | $11501.62 | +15.0% | 100 | 1.11 | 39.0% | 1.17 | -17.7% | 30.48% | -11.85% | 38.4% | 45.5% | 40.0% / 36.0% / 15.0% | 60.4% (-34%) | new idea (not added) |
| 58 | RV261211113. Volume spike +2.0% on 5.0x volume · 5m · fix: let winners run (trailing stop) | 5 min | $11500.21 | +15.0% | 53 | 0.59 | 49.1% | 1.5 | -7.9% | 14.23% | 0.67% | 38.5% | 40.4% | 47.2% / 18.9% / 17.0% | 85.0% (-8%) | active |
| 59 | RV261211108. Grok exit on volume spike (futures fees), 2.5x target · fix: let winners run (trailing stop) | 5 min | $11500.21 | +15.0% | 53 | 0.59 | 49.1% | 1.5 | -7.9% | 14.23% | 0.67% | 38.5% | 40.4% | 47.2% / 18.9% / 17.0% | 85.0% (-8%) | active |
| 60 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11474.19 | +14.7% | 103 | 1.14 | 51.5% | 1.29 | -20.5% | -7.26% | 23.72% | 36.9% | 38.8% | — / — / — | 90.1% (-6%) | active |
| 61 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11415.83 | +14.2% | 34 | 0.38 | 67.6% | 3.25 | -4.1% | -1.63% | 16.05% | 32.4% | 14.7% | — / — / — | 99.6% (+6%) | active |
| 62 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11407.87 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.63% | 13.36% | 37.9% | 10.3% | — / — / — | 84.4% (-9%) | active |
| 63 | RV261211105. Grok exit on our best short: down market, 2.5x target · fix: limit buys (cheaper, may not fill) | 15 min | $11275.49 | +12.8% | 42 | 0.47 | 45.2% | 1.33 | -11.3% | 0.0% | 12.75% | 46.3% | 26.8% | — / — / — | 82.0% (-10%) | active |
| 64 | RV26121145. Short: contest rules upside down, down market only · fix: let winners run (trailing stop) | 15 min | $11272.87 | +12.7% | 52 | 0.58 | 63.5% | 1.39 | -10.6% | 0.0% | 12.73% | 37.3% | 33.3% | — / — / — | 86.6% (-6%) | active |
| 65 | RV261211125. Volume spike (5x), futures fees · up/chop market only · looser exits · fix: read 4-hour candles | 5 min | $11246.30 | +12.5% | 9 | 0.1 | 77.8% | 5.35 | -5.5% | 11.38% | 0.97% | 22.2% | 33.3% | 33.3% / 11.1% / 0.0% | — | new idea (not added) |
| 66 | RV261211121. Volume spike (5x), futures fees · up/chop market only · looser exits · fix: the exit its own trades liked best (hold 12h) | 5 min | $11229.45 | +12.3% | 38 | 0.42 | 50.0% | 1.62 | -6.2% | 11.26% | 0.93% | 42.1% | 47.4% | 50.0% / 26.3% / 10.5% | 83.9% (-8%) | active |
| 67 | RV261211141. Volume spike (5x), futures fees · up/chop market only · fix: the exit its own trades liked best (hold 12h) | 5 min | $11229.45 | +12.3% | 38 | 0.42 | 50.0% | 1.62 | -6.2% | 11.26% | 0.93% | 42.1% | 47.4% | 50.0% / 26.3% / 10.5% | 83.9% (-8%) | new idea (not added) |
| 68 | RS121101. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 1-hour chart · only in up / down markets | 15 min | $11192.26 | +11.9% | 67 | 0.74 | 49.3% | 1.26 | -22.1% | -12.04% | 27.24% | 41.8% | 37.3% | — / — / — | 83.1% (-11%) | active |
| 69 | RV26121142. Short: contest rules upside down, down market only · fix: only the 11 biggest coins | 15 min | $11175.19 | +11.8% | 66 | 0.73 | 48.5% | 1.4 | -13.2% | 0.0% | 11.75% | 35.9% | 25.0% | — / — / — | 86.1% (-6%) | active |
| 70 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11152.91 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.5% | -8.02% | 21.25% | 32.1% | 21.4% | — / — / — | 80.2% (-13%) | active |
| 71 | RS121009. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · only in chop / up markets | 5 min | $11138.14 | +11.4% | 19 | 0.21 | 47.4% | 1.91 | -5.0% | 10.14% | 1.13% | 36.8% | 47.4% | 42.1% / 31.6% / 15.8% | — | active |
| 72 | RV261211104. Grok exit on our best short: down market, 2.5x target · fix: wider stop (x1.5) | 15 min | $11010.70 | +10.1% | 44 | 0.49 | 43.2% | 1.23 | -15.6% | 0.0% | 10.11% | 44.2% | 20.9% | — / — / — | 76.7% (-14%) | active |
| 73 | RV26121166. Short: Daily trend: new 20-day high · 15m · fix: room for 3 trades at once | 15 min | $10905.90 | +9.1% | 48 | 0.53 | 56.2% | 1.31 | -10.9% | 1.1% | 7.87% | 37.5% | 16.7% | — / — / — | 82.9% (-8%) | active |
| 74 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10850.09 | +8.5% | 26 | 0.29 | 38.5% | 1.49 | -13.7% | 2.29% | 6.08% | 23.1% | 34.6% | 7.7% / 0.0% / 42.3% | 75.5% (-11%) | active |
| 75 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.30 | +8.3% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 76 | RS121008. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more · 1-hour chart · exit: target 3R | 5 min | $10813.44 | +8.1% | 34 | 0.38 | 52.9% | 1.44 | -8.6% | 4.59% | 3.39% | 24.2% | 33.3% | 44.1% / 2.9% / 14.7% | 71.1% (-12%) | active |
| 77 | MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 5 min | $10803.32 | +8.0% | 25 | 0.28 | 44.0% | 1.21 | -23.8% | 8.03% | 0.0% | 4.0% | 4.0% | 16.0% / 0.0% / 8.0% | 61.4% (-27%) | active |
| 78 | RV26121198. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m · fix: bet the other way, read 4-hour candles | 15 min | $10743.73 | +7.4% | 30 | 0.33 | 53.3% | 1.56 | -8.6% | 2.82% | 4.49% | 10.0% | 0.0% | — / — / — | 78.2% (-9%) | active |
| 79 | MS1. Momentum +2.7% in 2 candles · market specialist: bull | 5 min | $10626.01 | +6.3% | 9 | 0.1 | 44.4% | 1.77 | -13.3% | 6.26% | 0.0% | 0.0% | 22.2% | 11.1% / 0.0% / 0.0% | — | active |
| 80 | RV26121144. Short: contest rules upside down, down market only · fix: sell at 2x the risk (fixed target) | 15 min | $10610.58 | +6.1% | 58 | 0.64 | 41.4% | 1.12 | -11.3% | 0.0% | 6.11% | 44.6% | 25.0% | — / — / — | 59.7% (-17%) | active |
| 81 | RS121102. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · 1-hour chart · only in up markets | 15 min | $10565.27 | +5.7% | 16 | 0.18 | 56.2% | 1.58 | -6.5% | 5.65% | 0.0% | 31.2% | 31.2% | — / — / — | — | active |
| 82 | RS121011. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · only in up markets | 15 min | $10449.20 | +4.5% | 19 | 0.21 | 42.1% | 1.27 | -8.8% | 4.49% | 0.0% | 36.8% | 42.1% | — / — / — | — | active |
| 83 | RV261211103. Grok exit on our best short: down market, 2.5x target · fix: read 4-hour candles | 15 min | $10345.19 | +3.5% | 26 | 0.29 | 42.3% | 1.13 | -11.9% | 0.0% | 3.45% | 23.1% | 15.4% | — / — / — | 60.1% (-17%) | active |
| 84 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10256.37 | +2.6% | 35 | 0.39 | 62.9% | 1.98 | -2.4% | -1.01% | 3.62% | 37.1% | 11.4% | — / — / — | 94.4% (-0%) | active |
| 85 | CP2. Selling climax on the 1-hour chart: -12% in 24h on 2.5x volume, 2x target, out within a day | 15 min | $10242.86 | +2.4% | 91 | 1.01 | 40.7% | 1.08 | -11.1% | 8.2% | -5.33% | 45.1% | 38.5% | 35.2% / 0.0% / 53.8% | 62.7% (-12%) | active |
| 86 | RS121107. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -1.1% or more · 1-hour chart | 5 min | $10146.45 | +1.5% | 27 | 0.3 | 48.1% | 1.09 | -14.0% | 0.2% | 1.26% | 26.9% | 42.3% | 51.9% / 7.4% / 7.4% | 49.0% (-12%) | active |
| 87 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.16 | +0.6% | 6 | 0.07 | 66.7% | 2.56 | -0.7% | 0.57% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 88 | RS121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · only in up markets | 5 min | $10045.22 | +0.5% | 19 | 0.21 | 36.8% | 1.03 | -11.2% | 0.45% | 0.0% | 31.6% | 21.1% | — / — / — | — | active |
| 89 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10027.71 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 90 | RS121106. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 4-hour chart | 15 min | $10011.98 | +0.1% | 54 | 0.6 | 46.3% | 1.0 | -22.1% | -13.34% | 15.53% | 24.5% | 30.2% | — / — / — | 58.6% (-24%) | active |
| 91 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.30 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 92 | SR1. Resistance zone break, lines on daily chart, 2+ touches (Brandon's rules) · 1-hour chart | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 93 | SR2. Resistance zone break, lines on daily chart, 3+ touches (Brandon's rules) · 1-hour chart | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 94 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.02 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | 100.0% | 0.0% | — / — / — | — | active |
| 95 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9841.86 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | 83.3% | 0.0% | — / — / — | — | active |
| 96 | LV12. Resistance break, line on the daily chart (2% touch) · 1-hour chart | 15 min | $9840.99 | -1.6% | 2 | 0.02 | 50.0% | 0.12 | -3.1% | -0.35% | -1.25% | 0.0% | 50.0% | 0.0% / 0.0% / 50.0% | — | active |
| 97 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.96 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.28% | 0.62% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 98 | MS3. Volume spike, Grok-style exit, held 48 h · market specialist: rising and flat markets | 5 min | $9630.96 | -3.7% | 37 | 0.41 | 37.8% | 0.79 | -12.4% | 1.13% | -4.76% | 13.5% | 13.5% | 29.7% / 0.0% / 13.5% | 29.0% (-16%) | active |
| 99 | CP1. Selling climax: -10% in 12h on 3x volume, 1.5x target, out within a day | 15 min | $9597.91 | -4.0% | 92 | 1.02 | 40.2% | 0.86 | -8.2% | -3.85% | -0.18% | 51.1% | 37.0% | 34.8% / 0.0% / 56.5% | 23.1% (-18%) | active |
| 100 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9507.17 | -4.9% | 20 | 0.22 | 35.0% | 0.72 | -16.5% | -4.93% | 0.0% | 40.0% | 35.0% | — / — / — | 27.3% (-18%) | active |
| 101 | G7. Grok idea: Bitcoin leads, laggard coin catches up (BTC +0.8% in 30 min) | 5 min | $9014.39 | -9.9% | 161 | 1.79 | 46.0% | 0.73 | -14.5% | -2.29% | -7.74% | 43.7% | 47.5% | 44.1% / 4.3% / 44.7% | 4.2% (-22%) | active |
| 102 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8787.60 | -12.1% | 47 | 0.52 | 40.4% | 0.82 | -39.4% | 2.43% | -14.21% | 2.2% | 4.3% | 14.6% / 0.0% / 8.3% | 15.5% (-54%) | active |
| 103 | LV4. Short: Double top · 4-hour chart | 15 min | $8752.41 | -12.5% | 68 | 0.76 | 48.5% | 0.78 | -30.3% | -21.26% | 11.16% | 25.8% | 18.2% | — / — / — | 30.9% (-37%) | active |
| 104 | SR. Short: random entries (control) | 5 min | $8720.64 | -12.8% | 324 | 3.6 | 49.4% | 0.87 | -34.1% | -28.8% | 22.48% | 33.6% | 27.7% | — / — / — | 44.7% (-31%) | active |
| 105 | LV11. Resistance break, line on the 4-hour chart (1% touch) · 1-hour chart | 15 min | $8618.85 | -13.8% | 35 | 0.39 | 25.7% | 0.44 | -22.8% | -3.24% | -10.92% | 28.6% | 40.0% | 28.6% / 8.6% / 22.9% | 5.2% (-26%) | active |
| 106 | L7. Random entries, limit buys (control) | 5 min | $6765.76 | -32.3% | 343 | 3.81 | 39.9% | 0.71 | -44.9% | -6.07% | -27.97% | 28.5% | 34.4% | 21.7% / 0.6% / 29.3% | 0.0% (-69%) | active |
| 107 | Y. Random entries (control) | 5 min | $6156.57 | -38.4% | 338 | 3.76 | 38.8% | 0.65 | -47.6% | -10.23% | -31.42% | 29.0% | 32.2% | 21.2% / 1.2% / 27.1% | 0.0% (-71%) | active |
| 108 | Z. Random entries, quick exits (control) | 5 min | $4831.64 | -51.7% | 1194 | 13.27 | 26.1% | 0.6 | -53.6% | -31.01% | -29.97% | 25.8% | 29.8% | 18.2% / 0.5% / 21.3% | 0.0% (-90%) | active |
| 109 | A. Current bot | 15 min | $404.60 | -19.1% | 204 | 2.27 | 31.4% | 0.85 | -44.1% | 10.13% | -26.53% | 32.8% | 38.8% | 25.7% / 6.8% / 24.8% | 1.2% (-68%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.76% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 25 | 44.0% | +7.62% | +7.17% | -4.34% / +8.18% | 80.0% | 6.9 | +3.65% | +8.3% | beats random, not enough to win |
| RV261211125. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 30.0% | +5.52% | +5.11% | +5.11% / — | 63.3% | 5.56 | +4.43% | +12.5% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 52 | 50.0% | +5.22% | +4.82% | -0.60% / +6.27% | 59.6% | 3.22 | +1.49% | +8.5% | wins raw and in its run |
| N121130. Short: early signs of a drop: S&P 500 over the last hour (ma | 213 | 10.8% | +5.24% | +4.71% | +3.52% / +6.22% | 63.8% | 3.41 | +4.00% | +35.9% | wins raw and in its run |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 180 | 11.7% | +5.17% | +4.69% | +3.12% / +5.39% | 78.3% | 3.84 | +4.57% | +38.0% | wins raw and in its run |
| U121106. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 181 | 7.7% | +5.13% | +4.66% | +2.93% / +5.39% | 77.3% | 3.78 | +5.70% | +32.9% | wins raw and in its run |
| N121126. Short: early signs of a drop: S&P 500 over the last hour (ma | 254 | 10.6% | +4.75% | +4.25% | +2.92% / +6.00% | 60.6% | 3.18 | +5.14% | +60.2% | wins raw and in its run |
| N121128. Short: early signs of a drop: S&P 500 over the last hour (ma | 261 | 10.3% | +4.10% | +3.60% | +2.49% / +5.23% | 70.1% | 3.15 | +3.62% | +45.9% | wins raw and in its run |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 297 | 11.4% | +4.04% | +3.55% | +2.37% / +5.05% | 62.6% | 2.9 | +3.36% | +50.9% | wins raw and in its run |
| N121113. Short: early signs of a drop: S&P 500 over the last hour (ma | 315 | 11.4% | +3.81% | +3.33% | +2.03% / +4.96% | 60.3% | 2.87 | +3.75% | +58.6% | wins raw and in its run |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 57 | 43.9% | +3.69% | +3.30% | +3.30% / — | 54.4% | 2.63 | +0.66% | +8.0% | beats random, not enough to win |
| N121115. Short: early signs of a drop: S&P 500 over the last hour (ma | 340 | 12.4% | +3.71% | +3.25% | +2.22% / +4.47% | 59.1% | 2.86 | +2.95% | +45.9% | wins raw and in its run |
| N121134. Short: early signs of a drop: S&P 500 over the last hour (ma | 331 | 12.1% | +3.66% | +3.20% | +2.54% / +3.85% | 56.5% | 2.69 | +2.95% | +40.7% | wins raw and in its run |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.07% | +2.45% / +4.38% | 73.5% | 6.41 | +3.08% | +23.8% | wins raw and in its run |
| N121132. Short: early signs of a drop: S&P 500 over the last hour (ma | 380 | 11.8% | +3.17% | +2.70% | +1.20% / +4.45% | 60.5% | 2.64 | +2.99% | +51.5% | wins raw and in its run |
| RV261211149. Grok exit on volume spike (futures fees), 2.5x target · up/c | 44 | 43.2% | +3.08% | +2.66% | +2.66% / — | 52.3% | 2.14 | +3.80% | +24.7% | beats random, not enough to win |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 409 | 11.7% | +2.94% | +2.48% | +1.07% / +4.32% | 60.6% | 2.57 | +2.78% | +45.1% | wins raw and in its run |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 402 | 12.4% | +2.89% | +2.44% | +1.27% / +3.68% | 58.7% | 2.43 | +2.73% | +48.9% | wins raw and in its run |
| N121131. Short: early signs of a drop: S&P 500 over the last hour (ma | 402 | 12.4% | +2.84% | +2.39% | +1.28% / +3.59% | 58.7% | 2.42 | +2.32% | +40.5% | wins raw and in its run |
| N121125. Short: early signs of a drop: S&P 500 over the last hour (ma | 420 | 12.4% | +2.78% | +2.33% | +0.96% / +4.08% | 59.5% | 2.49 | +2.28% | +39.4% | wins raw and in its run |
| W121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 337 | 16.0% | +2.62% | +2.18% | +1.13% / +4.04% | 59.3% | 2.42 | +2.11% | +40.1% | wins raw and in its run |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 425 | 11.3% | +2.62% | +2.17% | +1.14% / +3.53% | 60.2% | 2.36 | +2.26% | +35.7% | wins raw and in its run |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 219 | 20.1% | +2.62% | +2.17% | +1.39% / +2.95% | 60.7% | 2.44 | +1.84% | +35.3% | wins raw and in its run |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 219 | 20.1% | +2.55% | +2.10% | +1.26% / +2.94% | 60.3% | 2.37 | +2.06% | +38.8% | wins raw and in its run |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 224 | 19.6% | +2.54% | +2.08% | +1.23% / +2.94% | 60.3% | 2.36 | +2.09% | +39.2% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3640 | 32.8% | -0.10% | -0.51% | -0.41% / -0.71% | 27.7% | 0.5 | -0.50% | -51.7% | beats random, not enough to win |
| Y. Random entries (control) | 1812 | 18.7% | -0.34% | -0.76% | -0.49% / -1.25% | 37.8% | 0.61 | -0.73% | -38.4% | no better than random |
| A. Current bot | 1452 | 14.0% | -0.49% | -1.19% | -0.97% / -1.82% | 30.5% | 0.49 | -0.77% | -19.1% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.8%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 38 | 100.0% | +1.39% / +2.83% | +2.45% / +4.40% | target 2R | +2.67% / +2.45% | +1.12% | +2.45% / +4.20% / +2.49% |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 25 | 100.0% | +2.29% / — | +0.66% / — | hold 12h | +2.39% / — | — | — / — / — |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 49 | 100.0% | +1.81% / -1.41% | +0.37% / -4.53% | hold 12h | +2.03% / -0.00% | -1.01% | -0.00% / -0.00% / -0.00% |
| RV26121198. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m · f | 30 | 88.9% | +0.64% / +2.86% | +0.72% / +0.67% | target 1R, stop x2 | +2.34% / +4.32% | +1.08% | +4.32% / +6.39% / +4.32% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 38 | 84.2% | +1.39% / +2.83% | +1.50% / +2.69% | target 2R, stop x2 | +2.70% / +3.00% | +1.12% | +2.33% / +3.62% / +3.00% |
| RV261211127. Short: stocks falling, coin turning down · fix: read 4-hour  | 20 | 83.3% | +0.52% / +4.51% | +2.69% / +2.31% | target 1.5R, stop x2 | +1.50% / +4.56% | +0.17% | +4.56% / +4.56% / +4.56% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 39 | 80.0% | +1.51% / +2.83% | +0.07% / +0.96% | target 2R, stop x2 | +2.80% / +2.56% | +1.12% | +0.97% / +3.12% / +2.56% |
| RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 33 | 75.0% | +0.74% / — | +1.52% / — | target 2R, stop x2 | +2.81% / — | — | — / — / — |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +1.44% / +1.33% | +1.45% / +2.93% | target 1.5R, stop x1.5 | +2.55% / +3.32% | +0.76% | +2.56% / +3.32% / +3.08% |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +1.45% / +1.33% | +1.41% / +2.93% | target 1.5R, stop x1.5 | +2.43% / +3.32% | +0.76% | +2.56% / +3.32% / +3.08% |
| N121130. Short: early signs of a drop: S&P 500 over the last hour (ma | 25 | 72.7% | +0.78% / +3.94% | +0.89% / +9.84% | target 3R | +2.33% / +10.92% | +0.73% | +10.92% / +10.92% / +10.92% |
| W121109. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 67 | 71.8% | +0.76% / +1.06% | +1.46% / +1.90% | target 3R, stop x1.5 | +2.69% / +0.88% | -0.56% | +1.31% / +0.88% / +1.05% |
| N121128. Short: early signs of a drop: S&P 500 over the last hour (ma | 29 | 71.4% | +0.90% / +2.75% | +3.23% / +4.20% | hold 24h | +0.73% / +2.35% | +0.05% | +2.35% / +2.35% / +2.35% |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | 70.8% | +1.81% / +1.48% | +1.42% / +3.54% | target 3R | +2.32% / +4.90% | -0.21% | +4.90% / +5.47% / +5.51% |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 70.6% | +1.45% / +1.33% | +1.01% / +2.93% | target 1.5R, stop x1.5 | +2.43% / +3.31% | +0.83% | +2.53% / +3.31% / +2.87% |
| RV261211150. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.69% / — | +2.17% / — | hold 12h | +2.97% / — | — | — / — / — |
| N121133. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 70.0% | +1.22% / +2.07% | +1.55% / +2.65% | target 2R, stop x2 | +1.85% / +3.53% | +0.03% | +3.83% / +3.51% / +3.53% |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | 68.9% | +1.66% / +2.51% | +1.15% / +1.77% | target 2R, stop x2 | +2.32% / +3.59% | -0.19% | +3.15% / +3.55% / +3.59% |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 51 | 68.4% | +1.53% / +1.81% | +1.50% / +4.06% | target 3R | +1.74% / +3.52% | -0.16% | +3.52% / +3.12% / +3.26% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 56 | 68.3% | +1.55% / +2.41% | +1.78% / +2.84% | target 2R, stop x2 | +2.14% / +3.72% | +0.04% | +3.21% / +3.52% / +3.72% |
| A. Current bot | 206 | 45.6% | +0.44% / -2.35% | -0.31% / -1.85% | hold 12h, stop x1.5 | -0.06% / -2.21% | -1.28% | -2.20% / -2.21% / -2.16% |
| Z. Random entries, quick exits (control) | 1197 | 43.4% | +0.18% / -0.87% | -0.41% / -0.68% | hold 24h, stop x2 | -0.35% / -1.32% | -0.64% | -0.90% / -1.26% / -1.32% |
| Y. Random entries (control) | 341 | 42.3% | +0.40% / -0.95% | -0.42% / -1.25% | hold 24h, stop x1.5 | -0.06% / -1.46% | -0.55% | -1.42% / -1.46% / -1.34% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N121126. Short: early signs of a drop: S&P 500 over the last hour (ma | 27 | +10.51% | +6.56% | 64.1% | 14.8% | 7.4% | 22.2% | 45.3 |
| N121113. Short: early signs of a drop: S&P 500 over the last hour (ma | 36 | +8.81% | +4.84% | 56.4% | 19.4% | 5.6% | 16.7% | 33.9 |
| N121132. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +8.05% | +3.95% | 50.2% | 24.4% | 11.1% | 17.9% | 31.1 |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 34 | +9.70% | +4.54% | 48.0% | 14.7% | 5.9% | 9.1% | 31.7 |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | +7.29% | +3.54% | 49.6% | 22.0% | 12.0% | 13.3% | 27.3 |
| N121128. Short: early signs of a drop: S&P 500 over the last hour (ma | 27 | +10.71% | +4.72% | 44.1% | 18.5% | 0.0% | 0.0% | 54.9 |
| N121115. Short: early signs of a drop: S&P 500 over the last hour (ma | 42 | +8.21% | +3.97% | 49.5% | 16.7% | 9.5% | 16.7% | 31.1 |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 48 | +7.93% | +3.81% | 48.4% | 12.5% | 2.1% | 6.5% | 27.3 |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.98% | 47.6% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121134. Short: early signs of a drop: S&P 500 over the last hour (ma | 40 | +7.89% | +3.93% | 52.3% | 17.5% | 15.0% | 9.5% | 27.3 |
| N121131. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | +6.94% | +3.08% | 45.5% | 24.0% | 12.0% | 13.8% | 24.1 |
| W121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.84% | 47.6% | 24.1% | 13.0% | 16.7% | 24.1 |
| N121125. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +7.15% | +3.16% | 45.5% | 19.2% | 7.7% | 3.1% | 24.2 |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.61% | +2.79% | 42.6% | 25.0% | 11.4% | 8.0% | 22.2 |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +6.59% | +2.77% | 42.4% | 25.0% | 11.4% | 8.0% | 22.2 |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 21 | +8.92% | +5.57% | 62.5% | 9.5% | 4.8% | 25.0% | 47.4 |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 62 | +6.07% | +2.32% | 38.6% | 22.6% | 11.3% | 12.5% | 19.7 |
| N121133. Short: early signs of a drop: S&P 500 over the last hour (ma | 53 | +5.98% | +2.71% | 46.6% | 17.0% | 7.5% | 12.9% | 23.2 |
| W121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 62 | +6.06% | +2.30% | 38.4% | 22.6% | 11.3% | 12.5% | 19.7 |
| RV26121134. Contest bot rules, limit buys · fix: trade only in an uptren | 57 | +6.32% | +1.83% | 30.1% | 10.5% | 3.5% | 4.3% | 8.6 |
| Y. Random entries (control) | 338 | +3.15% | -0.44% | -10.9% | 12.1% | 3.3% | 9.9% | 6.8 |
| Z. Random entries, quick exits (control) | 1194 | +1.46% | -0.19% | -6.0% | 0.8% | 0.0% | 1.0% | 1.7 |
| A. Current bot | 204 | +4.11% | -0.27% | 0.6% | 15.2% | 5.4% | 12.5% | 4.9 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (15); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121126. Short: early signs of a drop: S&P 500 over the last hou | 5.31 | 14.1 | 3.28 | 0.921 | -0.43 | 9.71% | 38.5% | 61.5% | -3.53% | -1.89% | 11.7 days |
| N121132. Short: early signs of a drop: S&P 500 over the last hou | 4.93 | 12.64 | 2.79 | 0.872 | -0.41 | 8.04% | 37.4% | 53.8% | -2.61% | -1.69% | 11.3 days |
| N121128. Short: early signs of a drop: S&P 500 over the last hou | 4.49 | 9.81 | 2.55 | 0.787 | -0.33 | 8.04% | 38.5% | 61.5% | -3.48% | -3.68% | 20.0 days |
| N121115. Short: early signs of a drop: S&P 500 over the last hou | 4.42 | 10.64 | 2.59 | 0.786 | -0.38 | 7.25% | 35.2% | 53.8% | -2.88% | -1.63% | 9.0 days |
| N121131. Short: early signs of a drop: S&P 500 over the last hou | 4.09 | 9.81 | 2.62 | 0.726 | -0.38 | 6.05% | 36.3% | 46.2% | -2.55% | -1.63% | 11.2 days |
| N121133. Short: early signs of a drop: S&P 500 over the last hou | 3.95 | 10.48 | 2.53 | 0.71 | -0.3 | 6.43% | 31.9% | 61.5% | -2.42% | -1.63% | 20.0 days |
| N121134. Short: early signs of a drop: S&P 500 over the last hou | 3.94 | 9.75 | 2.61 | 0.702 | -0.39 | 5.93% | 36.3% | 46.2% | -3.13% | -1.63% | 21.5 days |
| N121125. Short: early signs of a drop: S&P 500 over the last hou | 3.84 | 9.21 | 2.3 | 0.673 | -0.41 | 5.39% | 34.1% | 53.8% | -3.28% | -1.89% | 8.8 days |
| W121109. Short: Moving-average cross, any trend, Bitcoin-up only | 3.03 | 5.44 | 1.94 | 0.488 | -0.46 | 3.15% | 50.5% | 53.8% | -4.75% | -3.6% | 22.0 days |
| N121130. Short: early signs of a drop: S&P 500 over the last hou | 2.92 | 5.22 | 2.02 | 0.465 | -0.44 | 4.39% | 37.4% | 53.8% | -6.69% | -6.76% | 30.1 days |
| N121113. Short: early signs of a drop: S&P 500 over the last hou | 5.2 | 13.07 | 3.04 | 0.276 | -0.41 | 9.58% | 37.4% | 61.5% | -3.53% | -1.89% | 11.6 days |
| RV261211149. Grok exit on volume spike (futures fees), 2.5x target · | 4.98 | 13.81 | 2.08 | 0.224 | 0.05 | 8.16% | 22.0% | 38.5% | -2.22% | -0.77% | 49.2 days |
| U121106. Short: 1.5R-in-a-week signs: 10-year Treasury yield tod | 5.06 | 16.96 | 3.6 | 0.217 | -0.26 | 5.74% | 24.2% | 38.5% | -2.15% | -2.06% | 7.7 days |
| T121101. Short: early signs of a drop: S&P 500 over the last hou | 4.61 | 11.91 | 2.97 | 0.164 | -0.4 | 7.7% | 37.4% | 46.2% | -2.55% | -1.63% | 11.2 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.31 | 11.43 | 2.71 | 0.121 | -0.37 | 6.96% | 34.1% | 46.2% | -2.25% | -1.63% | 14.1 days |
| R121004. Short: early signs of a drop: S&P 500 over the last hou | 4.34 | 12.18 | 2.64 | 0.121 | -0.31 | 5.9% | 31.9% | 53.8% | -2.78% | -2.13% | 9.3 days |
| N121104. Short: early signs of a drop: S&P 500 over the last hou | 4.19 | 9.87 | 2.43 | 0.118 | -0.44 | 7.75% | 36.3% | 53.8% | -5.05% | -5.38% | 21.2 days |
| R121108. Short: early signs of a drop: S&P 500 over the last hou | 4.18 | 9.61 | 2.88 | 0.118 | -0.27 | 5.92% | 39.6% | 53.8% | -2.44% | -2.68% | 20.0 days |
| X121103. Short: early signs of a drop: S&P 500 over the last hou | 4.06 | 9.8 | 2.49 | 0.103 | -0.42 | 6.6% | 34.1% | 53.8% | -3.06% | -2.55% | 8.8 days |
| R121101. Short: early signs of a drop: S&P 500 over the last hou | 4.2 | 11.61 | 2.44 | 0.093 | -0.35 | 6.04% | 31.9% | 46.2% | -3.05% | -1.15% | 11.5 days |
| Y. Random entries (control) | -4.29 | -4.95 | -3.52 | 0.0 | 0.49 | -7.8% | 44.0% | 15.4% | -6.99% | -10.92% | 77.2 days |
| Z. Random entries, quick exits (control) | -8.64 | -9.14 | -9.24 | 0.0 | 0.27 | -19.37% | 18.7% | 7.7% | -6.85% | -12.09% | 77.3 days |
| A. Current bot | -1.54 | -2.54 | -2.15 | 0.0 | 0.27 | -1.95% | 35.2% | 23.1% | -5.59% | -11.53% | 74.0 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N121113 | +58.6% | 100% of 4 | yes | stop x1.5: +62.8% |
| N121104 | +50.9% | 100% of 2 | yes | stop x1.5: +45.9% |
| T121101 | +48.9% | 100% of 4 | yes | stop x1.5: +51.5% |
