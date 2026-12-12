# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-13 to 2026-12-12) on 40 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 50 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N121207. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $16175.89 | +61.8% | 30 | 0.33 | 80.0% | 7.21 | -7.8% | 0.31% | 61.26% | 13.8% | 13.8% | — / — / — | 100.0% (+39%) | active |
| 2 | N121213. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $15815.71 | +58.2% | 27 | 0.3 | 66.7% | 4.6 | -7.2% | 2.22% | 54.73% | 42.3% | 26.9% | — / — / — | 100.0% (+29%) | retired |
| 3 | N121113. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $15661.58 | +56.6% | 36 | 0.4 | 66.7% | 3.45 | -8.3% | 1.55% | 54.23% | 34.3% | 28.6% | — / — / — | 99.5% (+27%) | active |
| 4 | N121219. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · sweep: stop x1.5 | 5 min | $15020.94 | +50.2% | 45 | 0.5 | 62.2% | 2.57 | -7.6% | 3.1% | 45.69% | 34.1% | 36.4% | — / — / — | 99.8% (+25%) | retired |
| 5 | N121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $15005.44 | +50.0% | 35 | 0.39 | 65.7% | 2.93 | -11.6% | -8.71% | 64.38% | 29.4% | 20.6% | — / — / — | 99.9% (+18%) | active |
| 6 | T121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits | 5 min | $14797.17 | +48.0% | 50 | 0.56 | 60.0% | 2.58 | -7.6% | -1.8% | 50.68% | 32.7% | 34.7% | — / — / — | 99.8% (+24%) | active |
| 7 | N121205. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $14521.24 | +45.2% | 42 | 0.47 | 57.1% | 2.4 | -9.0% | 2.02% | 42.34% | 35.7% | 31.0% | — / — / — | 99.5% (+17%) | retired |
| 8 | N121215. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $14500.80 | +45.0% | 28 | 0.31 | 75.0% | 4.4 | -8.5% | -2.05% | 48.05% | 11.1% | 3.7% | — / — / — | 99.4% (+17%) | retired |
| 9 | X121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $14426.29 | +44.3% | 49 | 0.54 | 63.3% | 2.39 | -10.0% | 3.33% | 39.61% | 29.8% | 23.4% | — / — / — | 99.3% (+18%) | active |
| 10 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14214.72 | +42.1% | 54 | 0.6 | 61.1% | 2.37 | -9.2% | 5.33% | 34.95% | 48.1% | 25.9% | — / — / — | 99.5% (+19%) | active |
| 11 | N121221. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · sweep: time limit x2 | 5 min | $14007.46 | +40.1% | 40 | 0.44 | 52.5% | 2.36 | -9.2% | -5.9% | 48.85% | 32.5% | 35.0% | — / — / — | 99.7% (+17%) | retired |
| 12 | N121218. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · sweep: stop x0.75 | 5 min | $13955.63 | +39.6% | 50 | 0.56 | 58.0% | 2.3 | -8.3% | -1.8% | 42.11% | 38.8% | 32.7% | — / — / — | 99.4% (+16%) | retired |
| 13 | RV26121210. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 · fix: trade only in a downtrend | 5 min | $13953.83 | +39.5% | 27 | 0.3 | 55.6% | 3.05 | -5.3% | 0.0% | 39.54% | 38.5% | 26.9% | — / — / — | 99.4% (+12%) | active |
| 14 | R121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $13941.32 | +39.4% | 45 | 0.5 | 57.8% | 2.62 | -7.6% | 5.57% | 32.05% | 50.0% | 15.9% | — / — / — | 99.8% (+17%) | active |
| 15 | R121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $13927.06 | +39.3% | 45 | 0.5 | 57.8% | 2.61 | -7.6% | 5.57% | 31.92% | 50.0% | 15.9% | — / — / — | 99.7% (+17%) | active |
| 16 | W121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down | 5 min | $13914.56 | +39.1% | 54 | 0.6 | 55.6% | 2.27 | -6.4% | -0.13% | 39.33% | 55.6% | 27.8% | — / — / — | 99.6% (+16%) | active |
| 17 | RV26121213. Contest rules, up market only · fix: let winners run (trailing stop) | 15 min | $13875.53 | +38.8% | 33 | 0.37 | 51.5% | 2.5 | -8.9% | 38.76% | 0.0% | 48.5% | 30.3% | 24.2% / 15.2% / 30.3% | 96.8% (+2%) | active |
| 18 | N121212. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $13807.28 | +38.1% | 52 | 0.58 | 61.5% | 2.15 | -9.2% | 4.07% | 32.68% | 40.0% | 18.0% | — / — / — | 98.8% (+14%) | retired |
| 19 | U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and coin vs its 50-day average under · 5m | 5 min | $13805.08 | +38.0% | 21 | 0.23 | 76.2% | 4.91 | -6.1% | -4.06% | 43.89% | 33.3% | 14.3% | — / — / — | 99.8% (+20%) | active |
| 20 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13747.41 | +37.5% | 63 | 0.7 | 52.4% | 2.03 | -11.1% | 6.72% | 28.82% | 43.5% | 17.7% | — / — / — | 99.1% (+15%) | active |
| 21 | W121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13729.95 | +37.3% | 63 | 0.7 | 52.4% | 2.02 | -11.5% | 6.33% | 29.12% | 41.9% | 17.7% | — / — / — | 99.0% (+14%) | active |
| 22 | R121107. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only · down/chop market only | 5 min | $13703.96 | +37.0% | 45 | 0.5 | 55.6% | 2.52 | -7.7% | 3.01% | 33.03% | 52.3% | 15.9% | — / — / — | 99.4% (+13%) | active |
| 23 | N121217. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $13683.67 | +36.8% | 23 | 0.26 | 60.9% | 2.82 | -17.1% | -15.37% | 61.69% | 36.4% | 31.8% | — / — / — | 97.0% (+4%) | retired |
| 24 | RV26121134. Contest bot rules, limit buys · fix: trade only in an uptrend | 15 min | $13641.57 | +36.4% | 55 | 0.61 | 41.8% | 1.99 | -9.5% | 36.42% | 0.0% | 36.4% | 41.8% | 32.7% / 7.3% / 20.0% | 95.0% (+0%) | active |
| 25 | N121220. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits · sweep: time limit x0.5 | 5 min | $13569.79 | +35.7% | 54 | 0.6 | 59.3% | 2.33 | -6.9% | -2.57% | 39.27% | 43.4% | 26.4% | — / — / — | 99.8% (+17%) | retired |
| 26 | X121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 | 5 min | $13494.09 | +34.9% | 49 | 0.54 | 63.3% | 2.12 | -10.2% | 3.33% | 30.59% | 40.4% | 8.5% | — / — / — | 99.5% (+12%) | active |
| 27 | W121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only | 5 min | $13459.45 | +34.6% | 63 | 0.7 | 50.8% | 1.95 | -11.4% | 4.2% | 29.17% | 43.5% | 17.7% | — / — / — | 99.3% (+11%) | active |
| 28 | U121203. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and Fear & Greed index under 37 · 15m | 15 min | $13438.72 | +34.4% | 12 | 0.13 | 91.7% | 45.58 | -5.3% | 0.0% | 34.39% | 33.3% | 16.7% | — / — / — | — | new idea (not added) |
| 29 | U121204. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and Bitcoin vs its 50-day average un · 15m | 15 min | $13438.72 | +34.4% | 12 | 0.13 | 91.7% | 45.58 | -5.3% | 0.0% | 34.39% | 33.3% | 16.7% | — / — / — | — | new idea (not added) |
| 30 | R121108. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 · down/chop market only | 5 min | $13386.20 | +33.9% | 58 | 0.64 | 62.1% | 2.07 | -7.1% | -3.85% | 39.22% | 45.6% | 29.8% | — / — / — | 99.7% (+16%) | active |
| 31 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13363.84 | +33.6% | 80 | 0.89 | 58.8% | 1.74 | -14.7% | -1.6% | 35.81% | 45.6% | 34.2% | — / — / — | 99.4% (+16%) | retired |
| 32 | R121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13351.68 | +33.5% | 46 | 0.51 | 58.7% | 2.22 | -6.4% | 2.26% | 30.56% | 44.4% | 24.4% | — / — / — | 99.3% (+11%) | active |
| 33 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $13103.57 | +31.0% | 75 | 0.83 | 54.7% | 1.71 | -16.0% | -1.46% | 32.98% | 42.7% | 28.0% | — / — / — | 98.4% (+10%) | active |
| 34 | RV26121219. Big breakouts · fix: trade only in an uptrend | 5 min | $13034.30 | +30.3% | 30 | 0.33 | 53.3% | 2.62 | -8.0% | 30.34% | 0.0% | 36.7% | 30.0% | 30.0% / 10.0% / 13.3% | 96.0% (+2%) | active |
| 35 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $12877.64 | +28.8% | 63 | 0.7 | 65.1% | 1.91 | -6.4% | 0.7% | 27.88% | 49.2% | 24.6% | — / — / — | 99.1% (+12%) | active |
| 36 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12756.04 | +27.6% | 85 | 0.94 | 61.2% | 1.64 | -13.9% | 1.56% | 25.61% | 47.0% | 28.9% | — / — / — | 98.3% (+12%) | retired |
| 37 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12638.90 | +26.4% | 98 | 1.09 | 48.0% | 1.41 | -10.8% | -2.11% | 29.11% | 36.8% | 32.6% | — / — / — | 96.5% (+3%) | active |
| 38 | R121103. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · up/down market only | 15 min | $12633.11 | +26.3% | 75 | 0.83 | 50.7% | 1.5 | -7.4% | 4.78% | 20.57% | 34.7% | 34.7% | — / — / — | 93.4% (-3%) | active |
| 39 | W121109. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only when funding rate per hour (+ = longs crowded) +0.10 bp or more | 15 min | $12631.19 | +26.3% | 67 | 0.74 | 44.8% | 1.58 | -9.0% | 2.23% | 23.55% | 40.9% | 30.3% | — / — / — | 96.5% (+4%) | active |
| 40 | RV26121191. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 · fix: the exit its own trades liked best (target 1R, stop x2) | 5 min | $12608.77 | +26.1% | 77 | 0.86 | 55.8% | 1.69 | -11.6% | 1.43% | 24.31% | 36.4% | 20.8% | — / — / — | 98.6% (+8%) | active |
| 41 | W121103. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -1.1% or more | 5 min | $12607.40 | +26.1% | 34 | 0.38 | 47.1% | 2.25 | -5.4% | 18.04% | 6.8% | 44.1% | 35.3% | 48.6% / 20.0% / 20.0% | 96.7% (+4%) | active |
| 42 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12603.04 | +26.0% | 71 | 0.79 | 49.3% | 1.5 | -8.9% | 4.66% | 20.42% | 42.3% | 25.4% | — / — / — | 93.3% (-4%) | active |
| 43 | RV26121233. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · fix: trade only in a downtrend | 5 min | $12572.15 | +25.7% | 30 | 0.33 | 60.0% | 2.51 | -5.5% | 0.0% | 25.72% | 51.7% | 13.8% | — / — / — | 98.3% (+8%) | active |
| 44 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12437.84 | +24.4% | 36 | 0.4 | 55.6% | 2.27 | -4.9% | 15.88% | 7.33% | 38.9% | 44.4% | 47.2% / 22.2% / 19.4% | 98.1% (+6%) | active |
| 45 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12316.04 | +23.2% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.2% | 7.85% | 42.4% | 39.4% | 47.1% / 20.6% / 20.6% | 95.6% (+2%) | active |
| 46 | S121133. Short: Double bottom · 15m | 15 min | $12315.37 | +23.1% | 28 | 0.31 | 53.6% | 2.76 | -6.0% | 1.16% | 21.74% | 35.7% | 39.3% | — / — / — | 99.4% (+6%) | active |
| 47 | RS121010. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · exit: hold 24h, stop x1.5 | 5 min | $12292.06 | +22.9% | 33 | 0.37 | 57.6% | 2.48 | -4.2% | 18.57% | 3.67% | 37.5% | 43.8% | 33.3% / 21.2% / 27.3% | 96.8% (+3%) | active |
| 48 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12199.94 | +22.0% | 34 | 0.38 | 73.5% | 5.91 | -6.3% | 1.82% | 19.82% | 17.6% | 20.6% | — / — / — | 100.0% (+13%) | active |
| 49 | S121235. Selling climax: -14% in 36h on 2.9x volume · 1-hour chart · 15m | 15 min | $11990.18 | +19.9% | 49 | 0.54 | 42.9% | 1.54 | -6.7% | 12.82% | 6.28% | 38.8% | 30.6% | 38.0% / 0.0% / 46.0% | 88.2% (-7%) | active |
| 50 | RV26121246. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · fix: the exit its own trades liked best (target 2R, stop x2) | 15 min | $11814.44 | +18.1% | 34 | 0.38 | 73.5% | 5.29 | -6.2% | 1.82% | 16.03% | 26.5% | 14.7% | — / — / — | 99.8% (+12%) | active |
| 51 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11770.87 | +17.7% | 22 | 0.24 | 68.2% | 1.98 | -9.9% | 0.0% | 17.71% | 14.3% | 23.8% | — / — / — | 88.2% (-6%) | active |
| 52 | RV26121183. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits · fix: let winners run (trailing stop) | 5 min | $11760.11 | +17.6% | 53 | 0.59 | 50.9% | 1.62 | -6.6% | 14.61% | 2.61% | 39.6% | 41.5% | 46.3% / 18.5% / 16.7% | 86.2% (-7%) | active |
| 53 | RV261211123. Volume spike (5x), futures fees · up/chop market only · looser exits · fix: let winners run (trailing stop) | 5 min | $11730.92 | +17.3% | 28 | 0.31 | 53.6% | 2.06 | -5.6% | 13.89% | 3.0% | 46.4% | 32.1% | 53.6% / 25.0% / 10.7% | 94.0% (-1%) | active |
| 54 | RV26121178. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower · fix: let winners run (trailing stop) | 5 min | $11567.80 | +15.7% | 42 | 0.47 | 50.0% | 1.65 | -6.7% | 16.72% | -0.9% | 40.5% | 45.2% | 39.5% / 9.3% / 25.6% | 85.7% (-6%) | active |
| 55 | RV26121223. Volume spike +2.0% on 5.0x volume · 5m · limit buys · fix: trade not in a downtrend | 5 min | $11558.01 | +15.6% | 34 | 0.38 | 52.9% | 1.87 | -6.5% | 15.4% | 0.15% | 44.1% | 44.1% | 52.9% / 26.5% / 11.8% | 92.3% (-2%) | active |
| 56 | RV26121224. Volume spike +2.0% on 5.0x volume · 5m · limit buys · fix: trade only in an uptrend | 5 min | $11501.10 | +15.0% | 22 | 0.24 | 54.5% | 2.37 | -5.7% | 15.01% | 0.0% | 40.9% | 50.0% | 59.1% / 31.8% / 4.5% | 91.7% (-2%) | active |
| 57 | RV261211108. Grok exit on volume spike (futures fees), 2.5x target · fix: let winners run (trailing stop) | 5 min | $11447.70 | +14.5% | 53 | 0.59 | 49.1% | 1.5 | -7.9% | 13.89% | 0.51% | 37.7% | 39.6% | 46.3% / 18.5% / 16.7% | 85.1% (-8%) | active |
| 58 | RV261211113. Volume spike +2.0% on 5.0x volume · 5m · fix: let winners run (trailing stop) | 5 min | $11447.70 | +14.5% | 53 | 0.59 | 49.1% | 1.5 | -7.9% | 13.89% | 0.51% | 37.7% | 39.6% | 46.3% / 18.5% / 16.7% | 85.1% (-8%) | active |
| 59 | M121204. Early signs: coin's change over 7 days +8.5% or more and open interest (borrowed money in the · 15m | 15 min | $11437.56 | +14.4% | 72 | 0.8 | 44.4% | 1.27 | -19.5% | 28.54% | -11.02% | 40.8% | 42.3% | 32.4% / 2.7% / 41.9% | 62.2% (-22%) | new idea (not added) |
| 60 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $11396.63 | +14.0% | 34 | 0.38 | 52.9% | 1.68 | -8.9% | 4.66% | 8.89% | 32.4% | 26.5% | — / — / — | 93.1% (-2%) | active |
| 61 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11374.71 | +13.8% | 29 | 0.32 | 62.1% | 1.59 | -10.6% | 1.09% | 12.52% | 37.9% | 10.3% | — / — / — | 84.2% (-10%) | active |
| 62 | RV26121234. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · fix: trade only in a flat market | 5 min | $11261.34 | +12.6% | 21 | 0.23 | 57.1% | 1.92 | -6.6% | 4.02% | 8.27% | 28.6% | 47.6% | — / — / — | 91.8% (-2%) | new idea (not added) |
| 63 | RV26121145. Short: contest rules upside down, down market only · fix: let winners run (trailing stop) | 15 min | $11253.33 | +12.5% | 52 | 0.58 | 63.5% | 1.4 | -10.6% | 0.0% | 12.53% | 37.3% | 33.3% | — / — / — | 86.6% (-6%) | active |
| 64 | RV261211121. Volume spike (5x), futures fees · up/chop market only · looser exits · fix: the exit its own trades liked best (hold 12h) | 5 min | $11229.29 | +12.3% | 38 | 0.42 | 50.0% | 1.62 | -6.2% | 10.81% | 1.34% | 42.1% | 47.4% | 50.0% / 26.3% / 10.5% | 83.9% (-8%) | active |
| 65 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11221.81 | +12.2% | 36 | 0.4 | 63.9% | 2.77 | -5.6% | -1.99% | 14.49% | 32.4% | 14.7% | — / — / — | 99.6% (+4%) | active |
| 66 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11218.25 | +12.2% | 101 | 1.12 | 49.5% | 1.23 | -21.1% | -9.65% | 24.17% | 39.6% | 39.6% | — / — / — | 90.6% (-7%) | active |
| 67 | RS121101. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 1-hour chart · only in up / down markets | 15 min | $11206.52 | +12.1% | 66 | 0.73 | 48.5% | 1.3 | -20.3% | -10.87% | 25.73% | 43.8% | 39.1% | — / — / — | 88.7% (-8%) | active |
| 68 | RV261211105. Grok exit on our best short: down market, 2.5x target · fix: limit buys (cheaper, may not fill) | 15 min | $11194.62 | +11.9% | 42 | 0.47 | 45.2% | 1.33 | -11.3% | 0.0% | 11.95% | 45.2% | 26.2% | — / — / — | 82.0% (-10%) | active |
| 69 | RS121009. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · only in chop / up markets | 5 min | $11138.25 | +11.4% | 19 | 0.21 | 47.4% | 1.91 | -5.0% | 10.14% | 1.13% | 36.8% | 47.4% | 42.1% / 31.6% / 15.8% | — | active |
| 70 | RV26121142. Short: contest rules upside down, down market only · fix: only the 11 biggest coins | 15 min | $11126.83 | +11.3% | 68 | 0.76 | 47.1% | 1.35 | -13.2% | 0.0% | 11.27% | 34.8% | 24.2% | — / — / — | 83.2% (-8%) | active |
| 71 | Q121203. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 15m | 15 min | $11112.28 | +11.1% | 23 | 0.26 | 56.5% | 2.16 | -5.2% | 1.42% | 9.57% | 34.8% | 30.4% | — / — / — | 95.4% (+0%) | new idea (not added) |
| 72 | RV26121166. Short: Daily trend: new 20-day high · 15m · fix: room for 3 trades at once | 15 min | $10982.06 | +9.8% | 49 | 0.54 | 57.1% | 1.35 | -10.9% | 0.78% | 8.97% | 36.7% | 16.3% | — / — / — | 85.4% (-8%) | active |
| 73 | RV261211104. Grok exit on our best short: down market, 2.5x target · fix: wider stop (x1.5) | 15 min | $10967.35 | +9.7% | 44 | 0.49 | 43.2% | 1.23 | -15.6% | 0.0% | 9.67% | 44.2% | 20.9% | — / — / — | 76.6% (-14%) | active |
| 74 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10966.84 | +9.7% | 25 | 0.28 | 40.0% | 1.6 | -13.6% | 3.46% | 6.0% | 24.0% | 32.0% | 8.0% / 0.0% / 44.0% | 77.0% (-10%) | active |
| 75 | RV26121228. Short: daily downtrend, new 20-day low · fix: trade only in a downtrend | 15 min | $10927.57 | +9.3% | 26 | 0.29 | 50.0% | 1.33 | -12.9% | 0.0% | 9.28% | 34.6% | 7.7% | — / — / — | 77.5% (-14%) | active |
| 76 | RV26121238. Short: daily downtrend, new 20-day low · sweep: time limit x2 · fix: trade only in a downtrend | 15 min | $10927.57 | +9.3% | 26 | 0.29 | 50.0% | 1.33 | -12.9% | 0.0% | 9.28% | 34.6% | 7.7% | — / — / — | 77.5% (-14%) | new idea (not added) |
| 77 | K121204. Short: big-swing signs: day of the week (0 = Monday, UTC) 3 to 4 and small-cap stocks (Russell 2000) tod · 15m | 15 min | $10860.50 | +8.6% | 13 | 0.14 | 46.2% | 1.94 | -7.2% | -5.31% | 14.69% | 38.5% | 38.5% | — / — / — | — | new idea (not added) |
| 78 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.67 | +8.4% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 79 | RS121008. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more · 1-hour chart · exit: target 3R | 5 min | $10813.85 | +8.1% | 34 | 0.38 | 52.9% | 1.44 | -8.6% | 4.59% | 3.39% | 23.5% | 35.3% | 44.1% / 2.9% / 14.7% | 71.1% (-12%) | active |
| 80 | MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 5 min | $10804.15 | +8.0% | 25 | 0.28 | 44.0% | 1.22 | -23.8% | 8.04% | 0.0% | 4.0% | 4.0% | 16.0% / 0.0% / 8.0% | 61.4% (-27%) | active |
| 81 | RV26121198. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m · fix: bet the other way, read 4-hour candles | 15 min | $10743.78 | +7.4% | 31 | 0.34 | 51.6% | 1.56 | -8.6% | 2.72% | 4.59% | 10.0% | 0.0% | — / — / — | 77.2% (-9%) | active |
| 82 | RS121102. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · 1-hour chart · only in up markets | 15 min | $10693.78 | +6.9% | 15 | 0.17 | 60.0% | 1.82 | -5.4% | 6.94% | 0.0% | 33.3% | 33.3% | — / — / — | — | active |
| 83 | D121206. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and yesterday's close vs  · 5m | 5 min | $10635.67 | +6.4% | 54 | 0.6 | 55.6% | 1.35 | -7.4% | -0.15% | 6.52% | 35.8% | 50.9% | — / — / — | 75.1% (-9%) | new idea (not added) |
| 84 | MS1. Momentum +2.7% in 2 candles · market specialist: bull | 5 min | $10626.84 | +6.3% | 9 | 0.1 | 44.4% | 1.77 | -13.3% | 6.27% | 0.0% | 0.0% | 22.2% | 11.1% / 0.0% / 0.0% | — | active |
| 85 | RV26121144. Short: contest rules upside down, down market only · fix: sell at 2x the risk (fixed target) | 15 min | $10567.93 | +5.7% | 58 | 0.64 | 41.4% | 1.12 | -11.3% | 0.0% | 5.68% | 43.9% | 24.6% | — / — / — | 59.7% (-17%) | active |
| 86 | D121204. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 15m | 15 min | $10547.18 | +5.5% | 95 | 1.06 | 53.7% | 1.16 | -11.4% | -8.6% | 15.4% | 42.6% | 24.5% | — / — / — | 83.2% (-10%) | new idea (not added) |
| 87 | D121205. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $10532.55 | +5.3% | 89 | 0.99 | 46.1% | 1.15 | -15.7% | -14.42% | 23.07% | 46.1% | 21.3% | — / — / — | 80.3% (-12%) | new idea (not added) |
| 88 | RS121011. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · only in up markets | 15 min | $10477.82 | +4.8% | 19 | 0.21 | 42.1% | 1.3 | -7.2% | 4.78% | 0.0% | 26.3% | 42.1% | — / — / — | — | active |
| 89 | RV261211103. Grok exit on our best short: down market, 2.5x target · fix: read 4-hour candles | 15 min | $10345.62 | +3.5% | 26 | 0.29 | 42.3% | 1.13 | -11.9% | 0.0% | 3.46% | 23.1% | 15.4% | — / — / — | 60.1% (-17%) | active |
| 90 | CP2. Selling climax on the 1-hour chart: -12% in 24h on 2.5x volume, 2x target, out within a day | 15 min | $10242.83 | +2.4% | 91 | 1.01 | 40.7% | 1.08 | -11.1% | 8.2% | -5.33% | 45.1% | 38.5% | 35.2% / 0.0% / 53.8% | 62.7% (-12%) | active |
| 91 | RS121107. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -1.1% or more · 1-hour chart | 5 min | $10146.40 | +1.5% | 27 | 0.3 | 48.1% | 1.09 | -14.0% | 0.2% | 1.27% | 26.9% | 42.3% | 51.9% / 7.4% / 7.4% | 49.0% (-12%) | active |
| 92 | RS121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · only in up markets | 5 min | $10043.66 | +0.4% | 19 | 0.21 | 36.8% | 1.03 | -11.1% | 0.44% | 0.0% | 31.6% | 21.1% | — / — / — | — | active |
| 93 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.33 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 94 | SR1. Resistance zone break, lines on daily chart, 2+ touches (Brandon's rules) · 1-hour chart | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 95 | SR2. Resistance zone break, lines on daily chart, 3+ touches (Brandon's rules) · 1-hour chart | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 96 | RS121106. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 4-hour chart | 15 min | $9886.65 | -1.1% | 54 | 0.6 | 44.4% | 0.96 | -22.5% | -14.56% | 15.72% | 25.9% | 33.3% | — / — / — | 56.0% (-26%) | active |
| 97 | LV12. Resistance break, line on the daily chart (2% touch) · 1-hour chart | 15 min | $9840.73 | -1.6% | 2 | 0.02 | 50.0% | 0.12 | -3.1% | 0.51% | -2.09% | 0.0% | 50.0% | 0.0% / 0.0% / 50.0% | — | active |
| 98 | MS3. Volume spike, Grok-style exit, held 48 h · market specialist: rising and flat markets | 5 min | $9631.31 | -3.7% | 37 | 0.41 | 37.8% | 0.79 | -12.4% | 0.44% | -4.11% | 13.5% | 13.5% | 29.7% / 0.0% / 13.5% | 29.0% (-16%) | active |
| 99 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.28 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -2.39% | -1.33% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 100 | CP1. Selling climax: -10% in 12h on 3x volume, 1.5x target, out within a day | 15 min | $9597.95 | -4.0% | 92 | 1.02 | 40.2% | 0.86 | -8.2% | -3.85% | -0.18% | 51.1% | 37.0% | 34.8% / 0.0% / 56.5% | 23.0% (-18%) | active |
| 101 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9507.36 | -4.9% | 20 | 0.22 | 35.0% | 0.72 | -16.5% | -4.93% | 0.0% | 40.0% | 35.0% | — / — / — | 27.3% (-18%) | active |
| 102 | G7. Grok idea: Bitcoin leads, laggard coin catches up (BTC +0.8% in 30 min) | 5 min | $9007.07 | -9.9% | 161 | 1.79 | 46.0% | 0.73 | -14.5% | -2.29% | -7.82% | 43.7% | 47.5% | 44.1% / 4.3% / 44.7% | 4.2% (-22%) | active |
| 103 | LV4. Short: Double top · 4-hour chart | 15 min | $8786.01 | -12.1% | 71 | 0.79 | 47.9% | 0.8 | -31.1% | -19.56% | 9.23% | 25.7% | 20.0% | — / — / — | 30.1% (-40%) | active |
| 104 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8714.28 | -12.9% | 47 | 0.52 | 40.4% | 0.82 | -39.4% | 5.47% | -17.38% | 2.1% | 4.3% | 14.3% / 0.0% / 8.2% | 15.5% (-54%) | active |
| 105 | LV11. Resistance break, line on the 4-hour chart (1% touch) · 1-hour chart | 15 min | $8504.47 | -15.0% | 36 | 0.4 | 25.0% | 0.42 | -23.9% | -3.25% | -12.1% | 28.6% | 40.0% | 27.8% / 11.1% / 22.2% | 5.0% (-28%) | active |
| 106 | SR. Short: random entries (control) | 5 min | $8129.07 | -18.7% | 326 | 3.62 | 47.9% | 0.8 | -35.9% | -33.01% | 21.35% | 33.4% | 27.6% | — / — / — | 27.9% (-39%) | active |
| 107 | L7. Random entries, limit buys (control) | 5 min | $6784.23 | -32.2% | 344 | 3.82 | 40.1% | 0.71 | -45.0% | -5.75% | -28.02% | 28.8% | 34.1% | 22.5% / 0.6% / 28.6% | 0.1% (-68%) | active |
| 108 | Y. Random entries (control) | 5 min | $6382.26 | -36.2% | 337 | 3.74 | 39.8% | 0.67 | -47.1% | -9.19% | -29.72% | 29.3% | 32.0% | 21.5% / 1.2% / 26.8% | 0.1% (-68%) | active |
| 109 | Z. Random entries, quick exits (control) | 5 min | $4774.70 | -52.2% | 1196 | 13.29 | 26.3% | 0.6 | -53.9% | -31.76% | -30.03% | 26.2% | 29.8% | 18.5% / 0.5% / 21.3% | 0.0% (-90%) | active |
| 110 | A. Current bot | 15 min | $379.69 | -24.1% | 205 | 2.28 | 30.7% | 0.81 | -44.8% | 3.16% | -26.39% | 33.5% | 37.4% | 26.3% / 6.8% / 24.9% | 0.5% (-69%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.73% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 25 | 44.0% | +7.62% | +7.17% | -4.34% / +8.18% | 80.0% | 6.9 | +3.66% | +8.4% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 51 | 49.0% | +5.40% | +5.00% | -0.18% / +6.27% | 60.8% | 3.36 | +1.74% | +9.7% | wins raw and in its run |
| U121203. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 178 | 6.7% | +5.19% | +4.71% | +3.19% / +5.39% | 79.2% | 3.89 | +7.08% | +34.4% | wins raw and in its run |
| U121204. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 178 | 6.7% | +5.19% | +4.71% | +3.19% / +5.39% | 79.2% | 3.89 | +7.08% | +34.4% | wins raw and in its run |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 180 | 11.7% | +5.17% | +4.69% | +3.12% / +5.39% | 78.3% | 3.84 | +4.57% | +38.0% | wins raw and in its run |
| N121217. Short: early signs of a drop: S&P 500 over the last hour (ma | 216 | 10.6% | +5.10% | +4.58% | +3.52% / +5.87% | 63.0% | 3.29 | +4.00% | +36.8% | wins raw and in its run |
| N121213. Short: early signs of a drop: S&P 500 over the last hour (ma | 258 | 10.5% | +4.61% | +4.11% | +2.92% / +5.61% | 59.7% | 3.05 | +5.14% | +58.2% | wins raw and in its run |
| N121207. Short: early signs of a drop: S&P 500 over the last hour (ma | 291 | 10.3% | +4.10% | +3.60% | +2.35% / +5.18% | 64.6% | 3.04 | +4.80% | +61.8% | wins raw and in its run |
| N121215. Short: early signs of a drop: S&P 500 over the last hour (ma | 267 | 10.5% | +4.05% | +3.55% | +2.49% / +5.01% | 70.0% | 3.09 | +3.89% | +45.0% | wins raw and in its run |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 302 | 11.6% | +3.97% | +3.48% | +2.37% / +4.84% | 62.6% | 2.87 | +3.58% | +50.0% | wins raw and in its run |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 57 | 43.9% | +3.69% | +3.30% | +3.30% / — | 54.4% | 2.64 | +0.66% | +8.0% | beats random, not enough to win |
| N121113. Short: early signs of a drop: S&P 500 over the last hour (ma | 322 | 11.2% | +3.71% | +3.23% | +2.03% / +4.66% | 59.9% | 2.79 | +3.75% | +56.6% | wins raw and in its run |
| N121205. Short: early signs of a drop: S&P 500 over the last hour (ma | 347 | 12.1% | +3.63% | +3.16% | +2.23% / +4.24% | 58.8% | 2.79 | +2.95% | +45.2% | wins raw and in its run |
| N121221. Short: early signs of a drop: S&P 500 over the last hour (ma | 335 | 11.9% | +3.56% | +3.11% | +2.54% / +3.66% | 55.8% | 2.62 | +2.95% | +40.1% | wins raw and in its run |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.08% | +2.45% / +4.38% | 73.5% | 6.42 | +3.08% | +22.0% | wins raw and in its run |
| RV26121210. Short: early signs of a drop: S&P 500 over the last hour (ma | 230 | 11.7% | +3.16% | +2.71% | +2.49% / +2.78% | 54.8% | 2.51 | +3.18% | +39.5% | wins raw and in its run |
| N121219. Short: early signs of a drop: S&P 500 over the last hour (ma | 384 | 11.7% | +3.09% | +2.63% | +1.20% / +4.25% | 59.9% | 2.57 | +2.99% | +50.2% | wins raw and in its run |
| RV26121246. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · f | 34 | 100.0% | +2.87% | +2.55% | +2.49% / +2.68% | 73.5% | 5.49 | +2.56% | +18.1% | wins raw and in its run |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 412 | 11.9% | +2.90% | +2.44% | +1.07% / +4.19% | 60.4% | 2.53 | +2.69% | +44.3% | wins raw and in its run |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 406 | 12.3% | +2.82% | +2.37% | +1.27% / +3.52% | 58.1% | 2.37 | +2.73% | +48.0% | wins raw and in its run |
| N121218. Short: early signs of a drop: S&P 500 over the last hour (ma | 406 | 12.3% | +2.78% | +2.33% | +1.28% / +3.43% | 58.1% | 2.36 | +2.32% | +39.6% | wins raw and in its run |
| N121212. Short: early signs of a drop: S&P 500 over the last hour (ma | 424 | 12.3% | +2.73% | +2.27% | +0.96% / +3.91% | 59.2% | 2.43 | +2.28% | +38.1% | wins raw and in its run |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 219 | 20.5% | +2.61% | +2.16% | +1.35% / +3.00% | 60.7% | 2.44 | +2.02% | +37.0% | wins raw and in its run |
| W121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 339 | 15.9% | +2.58% | +2.15% | +1.13% / +3.91% | 59.0% | 2.38 | +2.11% | +39.1% | wins raw and in its run |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 428 | 11.4% | +2.59% | +2.13% | +1.14% / +3.42% | 60.0% | 2.33 | +2.18% | +34.9% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3635 | 32.9% | -0.10% | -0.51% | -0.41% / -0.69% | 27.8% | 0.51 | -0.50% | -52.2% | beats random, not enough to win |
| Y. Random entries (control) | 1807 | 18.6% | -0.31% | -0.73% | -0.50% / -1.16% | 38.3% | 0.62 | -0.68% | -36.2% | no better than random |
| A. Current bot | 1447 | 14.2% | -0.49% | -1.19% | -0.97% / -1.81% | 30.5% | 0.49 | -0.84% | -24.1% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 43.5%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 38 | 100.0% | +1.39% / +2.23% | +2.45% / +4.40% | target 2R | +2.68% / +1.86% | +1.15% | +1.86% / +3.62% / +1.90% |
| RV26121246. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · f | 38 | 100.0% | +1.39% / +2.23% | +2.49% / +2.69% | target 2R | +2.68% / +1.86% | +1.15% | +1.86% / +3.62% / +1.90% |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 25 | 100.0% | +2.29% / — | +0.66% / — | hold 12h | +2.39% / — | — | — / — / — |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 49 | 100.0% | +1.81% / -1.45% | +0.37% / -4.52% | hold 12h | +2.03% / -0.12% | -1.13% | -0.12% / -0.12% / -0.12% |
| RV26121198. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m · f | 31 | 88.9% | +0.64% / +2.32% | +0.72% / +0.59% | target 1R, stop x2 | +2.34% / +3.58% | +0.90% | +3.58% / +5.42% / +3.58% |
| N121207. Short: early signs of a drop: S&P 500 over the last hour (ma | 31 | 83.3% | +0.57% / +4.00% | +3.52% / +6.73% | target 3R | +0.70% / +6.46% | +1.26% | +6.46% / +5.73% / +5.73% |
| Q121203. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 23 | 77.8% | +1.99% / +4.47% | +0.82% / +3.37% | target 1R, stop x2 | +1.72% / +4.42% | +0.73% | +4.42% / +2.98% / +4.42% |
| RV26121219. Big breakouts · fix: trade only in an uptrend | 30 | 76.2% | +2.76% / — | +2.59% / — | hold 12h | +2.75% / — | — | — / — / — |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 38 | 76.2% | +1.39% / +2.23% | +1.50% / +1.93% | target 2R, stop x2 | +2.71% / +2.41% | +1.15% | +1.73% / +3.03% / +2.41% |
| RV26121210. Short: early signs of a drop: S&P 500 over the last hour (ma | 28 | 73.3% | +3.28% / +2.36% | +4.81% / +2.37% | target 1.5R, stop x2 | +3.21% / +3.38% | +0.04% | +1.51% / +2.18% / +3.38% |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +1.44% / +1.49% | +1.45% / +3.23% | target 1.5R, stop x1.5 | +2.55% / +3.31% | +0.79% | +2.56% / +3.31% / +3.08% |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +1.44% / +1.33% | +1.45% / +3.20% | target 1.5R, stop x1.5 | +2.55% / +3.29% | +0.76% | +2.53% / +3.29% / +3.05% |
| N121217. Short: early signs of a drop: S&P 500 over the last hour (ma | 25 | 72.7% | +0.78% / +4.09% | +0.89% / +9.84% | target 3R | +2.33% / +11.07% | +0.80% | +11.07% / +11.07% / +11.07% |
| N121215. Short: early signs of a drop: S&P 500 over the last hour (ma | 29 | 71.4% | +0.90% / +2.75% | +3.23% / +4.78% | hold 24h | +0.73% / +2.35% | +0.06% | +2.35% / +2.35% / +2.35% |
| RV26121228. Short: daily downtrend, new 20-day low · fix: trade only in  | 26 | 71.4% | -0.46% / +3.02% | +0.43% / +2.47% | hold 1h | -0.52% / -0.55% | +0.17% | -0.55% / -0.55% / -0.55% |
| RV26121238. Short: daily downtrend, new 20-day low · sweep: time limit x | 26 | 71.4% | -0.46% / +3.02% | +0.43% / +2.47% | hold 1h | -0.52% / -0.55% | +0.17% | -0.55% / -0.55% / -0.55% |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | 70.8% | +1.81% / +1.38% | +1.42% / +3.28% | target 3R | +2.32% / +4.81% | -0.21% | +4.81% / +5.38% / +5.42% |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 70.6% | +1.44% / +1.49% | +1.05% / +3.23% | target 1.5R, stop x1.5 | +2.55% / +3.31% | +0.86% | +2.53% / +3.31% / +2.86% |
| N121220. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 70.0% | +1.22% / +1.98% | +1.55% / +2.56% | target 2R, stop x2 | +1.85% / +3.33% | +0.03% | +3.63% / +3.31% / +3.33% |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | 68.9% | +1.66% / +2.43% | +1.15% / +1.65% | target 2R, stop x2 | +2.32% / +3.43% | -0.19% | +2.99% / +3.39% / +3.43% |
| A. Current bot | 205 | 45.6% | +0.39% / -2.36% | -0.41% / -1.83% | target 3R, stop x2 | -0.09% / -3.07% | -1.28% | -2.19% / -2.21% / -3.07% |
| Z. Random entries, quick exits (control) | 1198 | 43.6% | +0.17% / -0.81% | -0.43% / -0.66% | hold 24h, stop x2 | -0.37% / -1.26% | -0.63% | -0.63% / -0.84% / -1.26% |
| Y. Random entries (control) | 340 | 43.3% | +0.46% / -0.87% | -0.39% / -1.16% | hold 24h, stop x1.5 | -0.03% / -1.39% | -0.53% | -1.35% / -1.39% / -1.27% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N121207. Short: early signs of a drop: S&P 500 over the last hour (ma | 30 | +11.35% | +5.88% | 51.8% | 20.0% | 0.0% | 12.5% | 48.0 |
| N121213. Short: early signs of a drop: S&P 500 over the last hour (ma | 27 | +10.51% | +6.56% | 64.1% | 14.8% | 7.4% | 22.2% | 45.3 |
| N121113. Short: early signs of a drop: S&P 500 over the last hour (ma | 36 | +8.81% | +4.84% | 56.4% | 19.4% | 5.6% | 16.7% | 33.9 |
| N121219. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +8.05% | +3.95% | 50.2% | 24.4% | 11.1% | 17.9% | 31.1 |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 35 | +9.84% | +4.78% | 49.7% | 14.3% | 5.7% | 13.0% | 31.7 |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | +7.29% | +3.54% | 49.6% | 22.0% | 12.0% | 13.3% | 27.3 |
| N121205. Short: early signs of a drop: S&P 500 over the last hour (ma | 42 | +8.21% | +3.97% | 49.5% | 16.7% | 9.5% | 16.7% | 31.1 |
| N121215. Short: early signs of a drop: S&P 500 over the last hour (ma | 28 | +10.85% | +5.01% | 46.2% | 17.9% | 0.0% | 0.0% | 70.0 |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | +7.85% | +3.70% | 47.4% | 12.2% | 2.0% | 6.5% | 27.3 |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.98% | 47.6% | 22.2% | 9.3% | 18.2% | 23.4 |
| N121221. Short: early signs of a drop: S&P 500 over the last hour (ma | 40 | +7.89% | +3.93% | 52.3% | 17.5% | 15.0% | 9.5% | 27.3 |
| N121218. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | +6.94% | +3.08% | 45.5% | 24.0% | 12.0% | 13.8% | 24.1 |
| RV26121210. Short: early signs of a drop: S&P 500 over the last hour (ma | 27 | +7.91% | +4.10% | 51.8% | 11.1% | 11.1% | 6.7% | 25.9 |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +6.80% | +2.95% | 43.4% | 26.7% | 13.3% | 7.7% | 23.2 |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +6.71% | +2.94% | 44.2% | 24.4% | 11.1% | 7.7% | 22.2 |
| W121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.84% | 47.6% | 24.1% | 13.0% | 16.7% | 24.1 |
| RV26121213. Contest rules, up market only · fix: let winners run (traili | 33 | +8.64% | +3.20% | 37.1% | 21.2% | 3.0% | 29.4% | 10.9 |
| N121212. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +7.15% | +3.16% | 45.5% | 19.2% | 7.7% | 3.1% | 24.2 |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 21 | +8.92% | +5.57% | 62.5% | 9.5% | 4.8% | 25.0% | 47.4 |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 63 | +6.14% | +2.43% | 39.9% | 22.2% | 11.1% | 12.1% | 19.7 |
| Y. Random entries (control) | 337 | +3.19% | -0.40% | -9.7% | 12.2% | 3.3% | 9.7% | 7.1 |
| Z. Random entries, quick exits (control) | 1196 | +1.47% | -0.20% | -5.8% | 0.8% | 0.0% | 0.6% | 1.8 |
| A. Current bot | 205 | +4.04% | -0.35% | -1.3% | 16.1% | 5.9% | 12.7% | 5.0 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (14); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121213. Short: early signs of a drop: S&P 500 over the last hou | 5.16 | 13.55 | 3.28 | 0.866 | -0.43 | 9.6% | 38.5% | 61.5% | -3.53% | -3.13% | 11.7 days |
| N121207. Short: early signs of a drop: S&P 500 over the last hou | 5.0 | 13.15 | 4.08 | 0.843 | -0.42 | 10.51% | 37.4% | 69.2% | -3.36% | -3.55% | 11.6 days |
| N121219. Short: early signs of a drop: S&P 500 over the last hou | 4.81 | 12.26 | 2.79 | 0.809 | -0.41 | 8.07% | 37.4% | 61.5% | -2.61% | -2.7% | 11.3 days |
| N121205. Short: early signs of a drop: S&P 500 over the last hou | 4.37 | 10.5 | 2.59 | 0.718 | -0.38 | 7.39% | 35.2% | 61.5% | -2.88% | -2.64% | 9.0 days |
| N121215. Short: early signs of a drop: S&P 500 over the last hou | 4.42 | 9.63 | 2.79 | 0.718 | -0.33 | 8.09% | 38.5% | 69.2% | -3.48% | -4.15% | 20.0 days |
| N121218. Short: early signs of a drop: S&P 500 over the last hou | 4.0 | 9.58 | 2.62 | 0.642 | -0.38 | 6.11% | 36.3% | 53.8% | -2.55% | -2.64% | 11.2 days |
| N121221. Short: early signs of a drop: S&P 500 over the last hou | 3.89 | 9.61 | 2.61 | 0.62 | -0.39 | 6.08% | 36.3% | 53.8% | -3.13% | -2.64% | 21.5 days |
| N121220. Short: early signs of a drop: S&P 500 over the last hou | 3.79 | 9.99 | 2.55 | 0.599 | -0.3 | 6.22% | 30.8% | 46.2% | -2.42% | -2.64% | 20.0 days |
| N121212. Short: early signs of a drop: S&P 500 over the last hou | 3.72 | 8.9 | 2.3 | 0.578 | -0.41 | 5.39% | 34.1% | 53.8% | -3.29% | -3.13% | 8.8 days |
| N121217. Short: early signs of a drop: S&P 500 over the last hou | 2.98 | 5.33 | 2.02 | 0.415 | -0.43 | 5.01% | 39.6% | 53.8% | -6.69% | -8.95% | 30.1 days |
| U121203. Short: 1.5R-in-a-week signs: 10-year Treasury yield tod | 5.24 | 16.74 | 5.38 | 0.332 | -0.27 | 6.19% | 26.4% | 38.5% | -3.03% | -0.03% | 7.5 days |
| U121204. Short: 1.5R-in-a-week signs: 10-year Treasury yield tod | 5.24 | 16.74 | 5.38 | 0.332 | -0.27 | 6.19% | 26.4% | 38.5% | -3.03% | -0.03% | 7.5 days |
| N121113. Short: early signs of a drop: S&P 500 over the last hou | 5.04 | 12.57 | 3.04 | 0.308 | -0.42 | 9.45% | 37.4% | 61.5% | -3.53% | -3.13% | 11.6 days |
| T121101. Short: early signs of a drop: S&P 500 over the last hou | 4.53 | 11.67 | 2.97 | 0.201 | -0.4 | 7.79% | 37.4% | 53.8% | -2.55% | -2.64% | 11.2 days |
| R121108. Short: early signs of a drop: S&P 500 over the last hou | 4.17 | 9.53 | 2.88 | 0.158 | -0.27 | 6.16% | 40.7% | 53.8% | -2.44% | -2.64% | 20.0 days |
| RV26121210. Short: early signs of a drop: S&P 500 over the last hou | 4.39 | 14.07 | 2.45 | 0.155 | -0.34 | 6.49% | 20.9% | 38.5% | -2.96% | -3.04% | 9.3 days |
| N121104. Short: early signs of a drop: S&P 500 over the last hou | 4.13 | 9.71 | 2.63 | 0.15 | -0.44 | 7.89% | 36.3% | 53.8% | -5.05% | -4.11% | 21.2 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.16 | 11.0 | 2.71 | 0.143 | -0.37 | 6.83% | 33.0% | 53.8% | -2.25% | -2.64% | 14.1 days |
| R121104. Short: early signs of a drop: S&P 500 over the last hou | 4.21 | 11.57 | 2.64 | 0.134 | -0.35 | 6.36% | 31.9% | 53.8% | -3.05% | -2.18% | 11.5 days |
| R121101. Short: early signs of a drop: S&P 500 over the last hou | 4.2 | 11.6 | 2.62 | 0.132 | -0.35 | 6.33% | 31.9% | 53.8% | -3.05% | -2.18% | 11.5 days |
| Y. Random entries (control) | -3.99 | -4.63 | -3.29 | 0.0 | 0.49 | -7.07% | 45.1% | 23.1% | -6.86% | -13.39% | 78.0 days |
| Z. Random entries, quick exits (control) | -8.71 | -9.19 | -9.29 | 0.0 | 0.27 | -19.99% | 17.6% | 7.7% | -7.62% | -10.54% | 78.0 days |
| A. Current bot | -1.99 | -3.15 | -2.39 | 0.0 | 0.29 | -3.96% | 33.0% | 23.1% | -7.35% | -13.03% | 74.8 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N121113 | +56.6% | 100% of 4 | yes | stop x1.5: +61.8% |
| N121104 | +50.0% | 100% of 2 | yes | stop x1.5: +45.0% |
| T121101 | +48.0% | 100% of 4 | yes | stop x1.5: +50.2% |
