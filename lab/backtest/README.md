# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-13 to 2026-12-12) on 40 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 91 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N121204. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $15762.22 | +57.6% | 27 | 0.3 | 66.7% | 4.6 | -7.2% | 0.62% | 56.66% | 42.3% | 26.9% | — / — / — | 100.0% (+29%) | retired |
| 2 | N121113. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $15607.98 | +56.1% | 36 | 0.4 | 66.7% | 3.45 | -8.3% | 0.49% | 55.31% | 34.3% | 28.6% | — / — / — | 99.5% (+27%) | active |
| 3 | N121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $14942.10 | +49.4% | 35 | 0.39 | 65.7% | 2.93 | -11.5% | -9.36% | 64.85% | 29.4% | 20.6% | — / — / — | 99.9% (+18%) | active |
| 4 | N121201. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $14555.91 | +45.6% | 42 | 0.47 | 57.1% | 2.41 | -9.0% | 1.28% | 43.71% | 35.7% | 31.0% | — / — / — | 99.5% (+17%) | retired |
| 5 | N121206. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $14436.94 | +44.4% | 28 | 0.31 | 75.0% | 4.4 | -8.5% | -3.05% | 48.92% | 11.1% | 3.7% | — / — / — | 99.4% (+17%) | retired |
| 6 | X121103. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $14436.27 | +44.4% | 49 | 0.54 | 63.3% | 2.39 | -10.0% | 2.28% | 41.15% | 29.8% | 23.4% | — / — / — | 99.3% (+18%) | active |
| 7 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14239.04 | +42.4% | 54 | 0.6 | 61.1% | 2.37 | -9.2% | 4.26% | 36.57% | 48.1% | 25.9% | — / — / — | 99.5% (+19%) | active |
| 8 | R121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $14131.90 | +41.3% | 45 | 0.5 | 57.8% | 2.69 | -6.3% | 3.67% | 36.32% | 50.0% | 15.9% | — / — / — | 99.8% (+20%) | active |
| 9 | R121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · down/chop market only | 5 min | $14045.84 | +40.5% | 45 | 0.5 | 57.8% | 2.64 | -6.4% | 3.29% | 35.98% | 47.7% | 18.2% | — / — / — | 99.8% (+20%) | active |
| 10 | RV26121210. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 · fix: trade only in a downtrend | 5 min | $13955.71 | +39.6% | 27 | 0.3 | 55.6% | 3.05 | -5.3% | 0.0% | 39.56% | 38.5% | 26.9% | — / — / — | 99.4% (+12%) | active |
| 11 | W121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down | 5 min | $13931.54 | +39.3% | 54 | 0.6 | 55.6% | 2.27 | -6.4% | -0.84% | 40.5% | 55.6% | 27.8% | — / — / — | 99.6% (+16%) | active |
| 12 | RV26121213. Contest rules, up market only · fix: let winners run (trailing stop) | 15 min | $13875.59 | +38.8% | 33 | 0.37 | 51.5% | 2.5 | -8.9% | 38.76% | 0.0% | 48.5% | 30.3% | 24.2% / 15.2% / 30.3% | 96.7% (+2%) | active |
| 13 | T121101. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · looser exits | 5 min | $13857.30 | +38.6% | 50 | 0.56 | 58.0% | 2.28 | -7.6% | -2.79% | 42.56% | 34.7% | 30.6% | — / — / — | 99.5% (+15%) | active |
| 14 | R121107. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only · down/chop market only | 5 min | $13831.22 | +38.3% | 45 | 0.5 | 55.6% | 2.57 | -6.5% | 0.73% | 37.31% | 50.0% | 18.2% | — / — / — | 99.5% (+15%) | active |
| 15 | N121203. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $13828.76 | +38.3% | 52 | 0.58 | 61.5% | 2.16 | -9.1% | 2.99% | 34.27% | 40.0% | 18.0% | — / — / — | 98.8% (+15%) | retired |
| 16 | N121209. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $13828.76 | +38.3% | 52 | 0.58 | 61.5% | 2.16 | -9.1% | 2.99% | 34.27% | 40.0% | 18.0% | — / — / — | 98.8% (+15%) | retired |
| 17 | U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and coin vs its 50-day average under · 5m | 5 min | $13805.43 | +38.0% | 21 | 0.23 | 76.2% | 4.91 | -6.1% | -4.06% | 43.89% | 33.3% | 14.3% | — / — / — | 99.8% (+20%) | active |
| 18 | N121208. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $13662.01 | +36.6% | 23 | 0.26 | 60.9% | 2.82 | -17.1% | -15.9% | 62.44% | 36.4% | 31.8% | — / — / — | 97.0% (+4%) | retired |
| 19 | RV26121134. Contest bot rules, limit buys · fix: trade only in an uptrend | 15 min | $13605.06 | +36.0% | 55 | 0.61 | 41.8% | 1.97 | -9.8% | 36.05% | 0.0% | 36.4% | 41.8% | 32.7% / 7.3% / 20.0% | 95.0% (+0%) | active |
| 20 | X121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R, stop x2 | 5 min | $13503.03 | +35.0% | 49 | 0.54 | 63.3% | 2.12 | -10.2% | 2.28% | 32.02% | 40.4% | 8.5% | — / — / — | 99.5% (+12%) | active |
| 21 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13485.01 | +34.9% | 65 | 0.72 | 50.8% | 1.9 | -13.7% | 1.66% | 32.65% | 45.3% | 17.2% | — / — / — | 98.9% (+12%) | active |
| 22 | W121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13464.85 | +34.6% | 65 | 0.72 | 50.8% | 1.89 | -13.9% | 1.3% | 32.92% | 43.8% | 17.2% | — / — / — | 98.9% (+12%) | active |
| 23 | R121108. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 · down/chop market only | 5 min | $13456.47 | +34.6% | 58 | 0.64 | 62.1% | 2.09 | -7.1% | -4.54% | 40.96% | 42.1% | 29.8% | — / — / — | 99.7% (+16%) | active |
| 24 | U121201. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and Fear & Greed index under 37 · 15m | 15 min | $13438.68 | +34.4% | 12 | 0.13 | 91.7% | 45.57 | -5.3% | 0.0% | 34.39% | 33.3% | 16.7% | — / — / — | — | new idea (not added) |
| 25 | U121202. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0.4% to +0.7% and Bitcoin vs its 50-day average un · 15m | 15 min | $13438.68 | +34.4% | 12 | 0.13 | 91.7% | 45.57 | -5.3% | 0.0% | 34.39% | 33.3% | 16.7% | — / — / — | — | new idea (not added) |
| 26 | R121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13351.21 | +33.5% | 46 | 0.51 | 58.7% | 2.22 | -6.4% | 1.02% | 32.16% | 44.4% | 24.4% | — / — / — | 99.3% (+11%) | active |
| 27 | W121105. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · only | 5 min | $13062.55 | +30.6% | 65 | 0.72 | 49.2% | 1.79 | -13.8% | -1.31% | 32.36% | 45.3% | 17.2% | — / — / — | 98.5% (+9%) | active |
| 28 | RV26121219. Big breakouts · fix: trade only in an uptrend | 5 min | $13023.95 | +30.2% | 30 | 0.33 | 53.3% | 2.61 | -8.0% | 30.24% | 0.0% | 36.7% | 26.7% | 26.7% / 10.0% / 13.3% | 96.0% (+2%) | active |
| 29 | RV26121191. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 · fix: the exit its own trades liked best (target 1R, stop x2) | 5 min | $12939.86 | +29.4% | 79 | 0.88 | 57.0% | 1.76 | -11.3% | 2.65% | 26.05% | 35.4% | 21.5% | — / — / — | 97.8% (+7%) | active |
| 30 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12867.05 | +28.7% | 82 | 0.91 | 57.3% | 1.61 | -17.4% | -6.02% | 36.91% | 44.4% | 33.3% | — / — / — | 98.8% (+13%) | active |
| 31 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $12854.60 | +28.6% | 63 | 0.7 | 65.1% | 1.91 | -7.0% | -0.36% | 29.01% | 47.5% | 24.6% | — / — / — | 99.1% (+11%) | active |
| 32 | RV26121218. Big breakouts · fix: trade not in a downtrend | 5 min | $12790.22 | +27.9% | 38 | 0.42 | 47.4% | 2.04 | -10.8% | 33.41% | -4.13% | 28.9% | 34.2% | 23.7% / 10.5% / 7.9% | 91.5% (-4%) | new idea (not added) |
| 33 | N121211. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $12735.57 | +27.4% | 70 | 0.78 | 58.6% | 1.8 | -8.6% | -5.84% | 35.25% | 38.2% | 14.7% | — / — / — | 98.4% (+7%) | retired |
| 34 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $12681.88 | +26.8% | 77 | 0.86 | 53.2% | 1.59 | -18.8% | -5.27% | 33.88% | 44.2% | 27.3% | — / — / — | 97.4% (+7%) | active |
| 35 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12666.69 | +26.7% | 98 | 1.09 | 48.0% | 1.41 | -10.8% | -2.18% | 29.49% | 36.8% | 32.6% | — / — / — | 96.5% (+3%) | active |
| 36 | R121103. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · up/down market only | 15 min | $12664.43 | +26.6% | 75 | 0.83 | 50.7% | 1.5 | -7.4% | 4.78% | 20.86% | 34.7% | 34.7% | — / — / — | 93.4% (-3%) | active |
| 37 | W121109. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only when funding rate per hour (+ = longs crowded) +0.10 bp or more | 15 min | $12644.15 | +26.4% | 67 | 0.74 | 44.8% | 1.58 | -9.0% | 0.38% | 25.96% | 41.5% | 30.8% | — / — / — | 96.5% (+4%) | active |
| 38 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12602.28 | +26.0% | 71 | 0.79 | 49.3% | 1.5 | -8.9% | 2.81% | 22.58% | 42.3% | 25.4% | — / — / — | 93.3% (-4%) | active |
| 39 | W121103. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -1.1% or more | 5 min | $12593.70 | +25.9% | 34 | 0.38 | 47.1% | 2.25 | -5.4% | 18.05% | 6.68% | 44.1% | 35.3% | 48.6% / 20.0% / 20.0% | 96.7% (+4%) | active |
| 40 | RV26121212. Contest rules, up market only · fix: sell at 2x the risk (fixed target) | 15 min | $12529.48 | +25.3% | 48 | 0.53 | 52.1% | 1.7 | -10.1% | 25.29% | 0.0% | 45.8% | 33.3% | 33.3% / 16.7% / 25.0% | 96.3% (+2%) | active |
| 41 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12438.89 | +24.4% | 36 | 0.4 | 55.6% | 2.28 | -4.9% | 15.89% | 7.33% | 38.9% | 44.4% | 47.2% / 22.2% / 19.4% | 98.1% (+6%) | active |
| 42 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12302.33 | +23.0% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.21% | 7.72% | 42.4% | 39.4% | 47.1% / 20.6% / 20.6% | 95.6% (+2%) | active |
| 43 | RS121010. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · exit: hold 24h, stop x1.5 | 5 min | $12292.10 | +22.9% | 33 | 0.37 | 57.6% | 2.48 | -4.2% | 18.57% | 3.67% | 37.5% | 43.8% | 33.3% / 21.2% / 27.3% | 96.8% (+3%) | active |
| 44 | S121133. Short: Double bottom · 15m | 15 min | $12259.63 | +22.6% | 28 | 0.31 | 53.6% | 2.76 | -6.0% | 0.48% | 22.01% | 35.7% | 39.3% | — / — / — | 99.4% (+6%) | active |
| 45 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12225.37 | +22.2% | 34 | 0.38 | 73.5% | 5.9 | -6.2% | 0.96% | 21.09% | 17.6% | 20.6% | — / — / — | 100.0% (+13%) | active |
| 46 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12152.55 | +21.5% | 87 | 0.97 | 59.8% | 1.48 | -16.7% | -3.58% | 26.03% | 47.1% | 28.2% | — / — / — | 97.3% (+6%) | active |
| 47 | RV26121202. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · fix: sell at 2x the risk (fixed target) | 5 min | $12082.57 | +20.8% | 75 | 0.83 | 54.7% | 1.47 | -19.2% | -10.39% | 34.84% | 51.4% | 28.4% | — / — / — | 96.1% (+2%) | new idea (not added) |
| 48 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $12009.73 | +20.1% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 11.6% | 7.61% | 46.4% | 39.3% | 62.1% / 20.7% / 10.3% | 94.5% (-1%) | retired |
| 49 | S121235. Selling climax: -14% in 36h on 2.9x volume · 1-hour chart · 15m | 15 min | $11988.79 | +19.9% | 49 | 0.54 | 42.9% | 1.55 | -6.7% | 12.83% | 6.26% | 38.8% | 30.6% | 38.0% / 0.0% / 46.0% | 88.2% (-7%) | active |
| 50 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11840.73 | +18.4% | 65 | 0.72 | 49.2% | 1.6 | -5.1% | 18.4% | 0.01% | 39.7% | 42.9% | 46.2% / 27.7% / 16.9% | 87.7% (-7%) | retired |
| 51 | RV26121205. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · fix: limit buys (cheaper, may not fill) | 5 min | $11812.51 | +18.1% | 80 | 0.89 | 47.5% | 1.41 | -19.1% | -6.36% | 26.14% | 49.4% | 29.1% | — / — / — | 93.0% (-3%) | new idea (not added) |
| 52 | RV26121214. Contest rules, up market only · fix: read 1-hour candles | 15 min | $11807.34 | +18.1% | 45 | 0.5 | 35.6% | 1.53 | -14.7% | 18.07% | 0.0% | 37.8% | 26.7% | 33.3% / 13.3% / 24.4% | 76.3% (-16%) | active |
| 53 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11806.43 | +18.1% | 22 | 0.24 | 68.2% | 1.99 | -9.9% | 0.0% | 18.06% | 14.3% | 23.8% | — / — / — | 88.2% (-6%) | active |
| 54 | RV26121183. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits · fix: let winners run (trailing stop) | 5 min | $11753.13 | +17.5% | 53 | 0.59 | 50.9% | 1.62 | -6.6% | 15.29% | 1.94% | 39.6% | 41.5% | 46.3% / 18.5% / 16.7% | 86.2% (-7%) | active |
| 55 | RV261211123. Volume spike (5x), futures fees · up/chop market only · looser exits · fix: let winners run (trailing stop) | 5 min | $11731.60 | +17.3% | 28 | 0.31 | 53.6% | 2.07 | -5.6% | 14.58% | 2.39% | 46.4% | 32.1% | 53.6% / 25.0% / 10.7% | 94.0% (-1%) | active |
| 56 | K121201. Short: big-swing signs: Nasdaq 100 today +0.5% to +0.9% and 10-year Treasury yield today -0.7% to +0.2% · 15m | 15 min | $11721.96 | +17.2% | 24 | 0.27 | 50.0% | 2.1 | -7.7% | 7.59% | 8.95% | 41.7% | 16.7% | — / — / — | 94.1% (-1%) | new idea (not added) |
| 57 | RV26121203. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · fix: let winners run (trailing stop) | 5 min | $11599.73 | +16.0% | 79 | 0.88 | 62.0% | 1.42 | -17.3% | -9.41% | 28.05% | 44.9% | 29.5% | — / — / — | 92.3% (-2%) | new idea (not added) |
| 58 | RV26121207. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 · fix: limit buys (cheaper, may not fill) | 5 min | $11586.28 | +15.9% | 58 | 0.64 | 41.4% | 1.32 | -22.9% | -18.61% | 42.36% | 45.6% | 24.6% | — / — / — | 85.1% (-10%) | new idea (not added) |
| 59 | RV26121178. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower · fix: let winners run (trailing stop) | 5 min | $11560.55 | +15.6% | 42 | 0.47 | 50.0% | 1.65 | -6.7% | 17.41% | -1.54% | 40.5% | 45.2% | 39.5% / 9.3% / 25.6% | 85.7% (-6%) | active |
| 60 | RV26121223. Volume spike +2.0% on 5.0x volume · 5m · limit buys · fix: trade not in a downtrend | 5 min | $11558.81 | +15.6% | 34 | 0.38 | 52.9% | 1.87 | -6.5% | 15.41% | 0.15% | 44.1% | 44.1% | 52.9% / 26.5% / 11.8% | 92.3% (-2%) | active |
| 61 | RV26121204. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · fix: wider stop (x1.5) | 5 min | $11554.04 | +15.5% | 79 | 0.88 | 46.8% | 1.36 | -20.7% | -8.86% | 26.77% | 48.7% | 28.2% | — / — / — | 91.7% (-4%) | new idea (not added) |
| 62 | RV26121206. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 · fix: wider stop (x1.5) | 5 min | $11538.37 | +15.4% | 58 | 0.64 | 41.4% | 1.3 | -23.7% | -19.34% | 43.05% | 45.6% | 22.8% | — / — / — | 83.9% (-11%) | new idea (not added) |
| 63 | RV26121224. Volume spike +2.0% on 5.0x volume · 5m · limit buys · fix: trade only in an uptrend | 5 min | $11501.38 | +15.0% | 22 | 0.24 | 54.5% | 2.37 | -5.7% | 15.01% | 0.0% | 40.9% | 50.0% | 59.1% / 31.8% / 4.5% | 91.7% (-2%) | active |
| 64 | N121210. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11447.89 | +14.5% | 48 | 0.53 | 62.5% | 1.42 | -11.6% | -0.19% | 14.69% | 19.6% | 2.2% | — / — / — | 85.6% (-12%) | retired |
| 65 | RV261211108. Grok exit on volume spike (futures fees), 2.5x target · fix: let winners run (trailing stop) | 5 min | $11440.74 | +14.4% | 53 | 0.59 | 49.1% | 1.5 | -7.9% | 14.58% | -0.15% | 37.7% | 39.6% | 46.3% / 18.5% / 16.7% | 85.1% (-8%) | active |
| 66 | RV261211113. Volume spike +2.0% on 5.0x volume · 5m · fix: let winners run (trailing stop) | 5 min | $11440.74 | +14.4% | 53 | 0.59 | 49.1% | 1.5 | -7.9% | 14.58% | -0.15% | 37.7% | 39.6% | 46.3% / 18.5% / 16.7% | 85.1% (-8%) | active |
| 67 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11409.13 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.43% | 13.6% | 37.9% | 10.3% | — / — / — | 84.6% (-9%) | active |
| 68 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $11397.12 | +14.0% | 34 | 0.38 | 52.9% | 1.68 | -8.9% | 2.81% | 10.86% | 32.4% | 26.5% | — / — / — | 93.1% (-2%) | active |
| 69 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11354.54 | +13.6% | 102 | 1.13 | 51.0% | 1.26 | -20.5% | -9.75% | 25.81% | 37.3% | 39.2% | — / — / — | 89.1% (-7%) | retired |
| 70 | RV26121145. Short: contest rules upside down, down market only · fix: let winners run (trailing stop) | 15 min | $11301.98 | +13.0% | 52 | 0.58 | 63.5% | 1.4 | -10.6% | 0.0% | 13.02% | 37.3% | 33.3% | — / — / — | 86.6% (-6%) | active |
| 71 | RV261211121. Volume spike (5x), futures fees · up/chop market only · looser exits · fix: the exit its own trades liked best (hold 12h) | 5 min | $11230.46 | +12.3% | 38 | 0.42 | 50.0% | 1.62 | -6.2% | 10.82% | 1.34% | 42.1% | 47.4% | 50.0% / 26.3% / 10.5% | 83.9% (-8%) | active |
| 72 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11227.64 | +12.3% | 36 | 0.4 | 63.9% | 2.77 | -5.6% | -2.28% | 14.89% | 32.4% | 14.7% | — / — / — | 99.6% (+4%) | active |
| 73 | RV261211105. Grok exit on our best short: down market, 2.5x target · fix: limit buys (cheaper, may not fill) | 15 min | $11194.85 | +11.9% | 42 | 0.47 | 45.2% | 1.33 | -11.3% | 0.0% | 11.95% | 46.3% | 26.8% | — / — / — | 82.0% (-10%) | active |
| 74 | RV26121211. Contest rules, up market only · fix: the exit its own trades liked best (target 3R, stop x2) | 15 min | $11182.76 | +11.8% | 42 | 0.47 | 38.1% | 1.3 | -19.8% | 11.83% | 0.0% | 35.7% | 35.7% | 40.5% / 2.4% / 26.2% | 76.4% (-14%) | active |
| 75 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11153.93 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.4% | -8.82% | 22.33% | 32.1% | 21.4% | — / — / — | 80.2% (-13%) | retired |
| 76 | RS121009. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more · 1-hour chart · only in chop / up markets | 5 min | $11138.38 | +11.4% | 19 | 0.21 | 47.4% | 1.91 | -5.0% | 10.14% | 1.13% | 36.8% | 47.4% | 42.1% / 31.6% / 15.8% | — | active |
| 77 | RV26121142. Short: contest rules upside down, down market only · fix: only the 11 biggest coins | 15 min | $11128.86 | +11.3% | 68 | 0.76 | 47.1% | 1.35 | -13.2% | 0.0% | 11.29% | 34.8% | 24.2% | — / — / — | 83.3% (-8%) | active |
| 78 | RS121101. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 1-hour chart · only in up / down markets | 15 min | $11009.16 | +10.1% | 68 | 0.76 | 48.5% | 1.24 | -21.7% | -12.68% | 26.08% | 42.4% | 37.9% | — / — / — | 82.5% (-10%) | active |
| 79 | RV261211104. Grok exit on our best short: down market, 2.5x target · fix: wider stop (x1.5) | 15 min | $10999.15 | +10.0% | 44 | 0.49 | 43.2% | 1.23 | -15.6% | 0.0% | 9.99% | 44.2% | 20.9% | — / — / — | 76.7% (-14%) | active |
| 80 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10967.57 | +9.7% | 25 | 0.28 | 40.0% | 1.6 | -13.6% | 3.46% | 6.01% | 24.0% | 32.0% | 8.0% / 0.0% / 44.0% | 76.7% (-10%) | retired |
| 81 | RV26121228. Short: daily downtrend, new 20-day low · fix: trade only in a downtrend | 15 min | $10928.59 | +9.3% | 26 | 0.29 | 50.0% | 1.33 | -12.9% | 0.0% | 9.29% | 34.6% | 7.7% | — / — / — | 77.5% (-14%) | active |
| 82 | RV26121166. Short: Daily trend: new 20-day high · 15m · fix: room for 3 trades at once | 15 min | $10907.20 | +9.1% | 48 | 0.53 | 56.2% | 1.31 | -10.9% | 0.46% | 8.57% | 37.5% | 16.7% | — / — / — | 82.9% (-8%) | active |
| 83 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.66 | +8.4% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 84 | RS121008. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more · 1-hour chart · exit: target 3R | 5 min | $10814.29 | +8.1% | 34 | 0.38 | 52.9% | 1.44 | -8.6% | 4.59% | 3.39% | 23.5% | 35.3% | 44.1% / 2.9% / 14.7% | 71.1% (-12%) | active |
| 85 | MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 5 min | $10804.10 | +8.0% | 25 | 0.28 | 44.0% | 1.22 | -23.8% | 8.04% | 0.0% | 4.0% | 4.0% | 16.0% / 0.0% / 8.0% | 61.4% (-27%) | active |
| 86 | RV26121198. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m · fix: bet the other way, read 4-hour candles | 15 min | $10744.21 | +7.4% | 31 | 0.34 | 51.6% | 1.56 | -8.6% | 2.07% | 5.26% | 10.0% | 0.0% | — / — / — | 77.2% (-9%) | active |
| 87 | RS121102. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · 1-hour chart · only in up markets | 15 min | $10723.88 | +7.2% | 16 | 0.18 | 62.5% | 1.88 | -5.8% | 7.24% | 0.0% | 37.5% | 31.2% | — / — / — | — | active |
| 88 | MS1. Momentum +2.7% in 2 candles · market specialist: bull | 5 min | $10627.06 | +6.3% | 9 | 0.1 | 44.4% | 1.77 | -13.3% | 6.27% | 0.0% | 0.0% | 22.2% | 11.1% / 0.0% / 0.0% | — | active |
| 89 | RV26121144. Short: contest rules upside down, down market only · fix: sell at 2x the risk (fixed target) | 15 min | $10599.99 | +6.0% | 58 | 0.64 | 41.4% | 1.12 | -11.3% | 0.0% | 6.0% | 43.9% | 24.6% | — / — / — | 59.7% (-17%) | active |
| 90 | RS121011. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 · only in up markets | 15 min | $10478.33 | +4.8% | 19 | 0.21 | 42.1% | 1.3 | -7.2% | 4.78% | 0.0% | 26.3% | 42.1% | — / — / — | — | active |
| 91 | RV261211103. Grok exit on our best short: down market, 2.5x target · fix: read 4-hour candles | 15 min | $10345.48 | +3.5% | 26 | 0.29 | 42.3% | 1.13 | -11.9% | 0.0% | 3.45% | 23.1% | 15.4% | — / — / — | 60.1% (-17%) | active |
| 92 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10284.52 | +2.9% | 39 | 0.43 | 61.5% | 1.98 | -2.4% | -1.01% | 3.89% | 37.1% | 11.4% | — / — / — | 95.4% (+0%) | retired |
| 93 | CP2. Selling climax on the 1-hour chart: -12% in 24h on 2.5x volume, 2x target, out within a day | 15 min | $10244.95 | +2.5% | 91 | 1.01 | 40.7% | 1.08 | -11.1% | 8.21% | -5.32% | 45.1% | 38.5% | 35.2% / 0.0% / 53.8% | 62.7% (-12%) | active |
| 94 | RS121107. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -1.1% or more · 1-hour chart | 5 min | $10146.79 | +1.5% | 27 | 0.3 | 48.1% | 1.09 | -14.0% | 0.2% | 1.27% | 26.9% | 42.3% | 51.9% / 7.4% / 7.4% | 49.0% (-12%) | active |
| 95 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.44 | +0.6% | 6 | 0.07 | 66.7% | 2.57 | -0.7% | 0.57% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | retired |
| 96 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10027.87 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | retired |
| 97 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.35 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 98 | SR1. Resistance zone break, lines on daily chart, 2+ touches (Brandon's rules) · 1-hour chart | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 99 | SR2. Resistance zone break, lines on daily chart, 3+ touches (Brandon's rules) · 1-hour chart | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 100 | RS121106. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more · 4-hour chart | 15 min | $9911.52 | -0.9% | 55 | 0.61 | 45.5% | 0.97 | -22.8% | -15.79% | 17.71% | 25.5% | 32.7% | — / — / — | 57.8% (-23%) | active |
| 101 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.26 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | 100.0% | 0.0% | — / — / — | — | retired |
| 102 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9842.10 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | 83.3% | 0.0% | — / — / — | — | retired |
| 103 | LV12. Resistance break, line on the daily chart (2% touch) · 1-hour chart | 15 min | $9840.73 | -1.6% | 2 | 0.02 | 50.0% | 0.12 | -3.1% | 1.59% | -3.13% | 0.0% | 50.0% | 0.0% / 0.0% / 50.0% | — | active |
| 104 | RS121104. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee · only in up markets | 5 min | $9709.89 | -2.9% | 21 | 0.23 | 33.3% | 0.83 | -13.7% | -2.9% | 0.0% | 38.1% | 19.0% | — / — / — | 43.3% (-14%) | active |
| 105 | MS3. Volume spike, Grok-style exit, held 48 h · market specialist: rising and flat markets | 5 min | $9632.13 | -3.7% | 37 | 0.41 | 37.8% | 0.79 | -12.4% | 1.04% | -4.67% | 13.5% | 13.5% | 29.7% / 0.0% / 13.5% | 29.0% (-16%) | active |
| 106 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.86 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -1.83% | -1.88% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 107 | CP1. Selling climax: -10% in 12h on 3x volume, 1.5x target, out within a day | 15 min | $9600.07 | -4.0% | 92 | 1.02 | 40.2% | 0.86 | -8.2% | -3.83% | -0.17% | 51.1% | 37.0% | 34.8% / 0.0% / 56.5% | 23.2% (-18%) | active |
| 108 | LV4. Short: Double top · 4-hour chart | 15 min | $9155.12 | -8.4% | 68 | 0.76 | 50.0% | 0.86 | -27.6% | -16.78% | 10.02% | 27.3% | 19.7% | — / — / — | 40.5% (-34%) | active |
| 109 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9014.00 | -9.9% | 22 | 0.24 | 31.8% | 0.53 | -19.6% | -9.86% | 0.0% | 45.5% | 31.8% | — / — / — | 15.5% (-22%) | active |
| 110 | G7. Grok idea: Bitcoin leads, laggard coin catches up (BTC +0.8% in 30 min) | 5 min | $9009.06 | -9.9% | 161 | 1.79 | 46.0% | 0.73 | -14.4% | -2.28% | -7.8% | 43.7% | 47.5% | 44.1% / 4.3% / 44.7% | 4.3% (-22%) | active |
| 111 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8675.01 | -13.2% | 47 | 0.52 | 40.4% | 0.82 | -39.4% | 6.35% | -18.43% | 2.1% | 4.3% | 14.3% / 0.0% / 8.2% | 15.5% (-54%) | active |
| 112 | SR. Short: random entries (control) | 5 min | $8588.25 | -14.1% | 322 | 3.58 | 48.8% | 0.85 | -34.3% | -30.52% | 23.6% | 32.9% | 27.6% | — / — / — | 43.0% (-33%) | active |
| 113 | LV11. Resistance break, line on the 4-hour chart (1% touch) · 1-hour chart | 15 min | $8544.25 | -14.6% | 35 | 0.39 | 25.7% | 0.44 | -23.5% | -3.23% | -11.7% | 28.6% | 40.0% | 27.8% / 11.1% / 22.2% | 5.3% (-26%) | active |
| 114 | L7. Random entries, limit buys (control) | 5 min | $6570.43 | -34.3% | 345 | 3.83 | 40.6% | 0.69 | -45.7% | -6.53% | -29.71% | 29.0% | 34.0% | 21.9% / 0.6% / 28.8% | 0.0% (-69%) | active |
| 115 | Y. Random entries (control) | 5 min | $6176.50 | -38.2% | 338 | 3.76 | 39.6% | 0.65 | -47.8% | -8.76% | -32.3% | 29.6% | 31.9% | 21.2% / 1.2% / 26.5% | 0.1% (-70%) | active |
| 116 | Z. Random entries, quick exits (control) | 5 min | $4813.43 | -51.9% | 1196 | 13.29 | 26.3% | 0.6 | -54.1% | -30.74% | -30.51% | 26.2% | 29.8% | 18.5% / 0.5% / 21.3% | 0.0% (-90%) | active |
| 117 | A. Current bot | 15 min | $403.97 | -19.2% | 203 | 2.26 | 32.0% | 0.85 | -44.6% | 10.38% | -26.81% | 33.5% | 37.4% | 26.3% / 6.8% / 24.9% | 0.9% (-67%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.72% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 25 | 44.0% | +7.62% | +7.18% | -4.34% / +8.18% | 80.0% | 6.91 | +3.66% | +8.4% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 51 | 49.0% | +5.40% | +5.01% | -0.18% / +6.27% | 60.8% | 3.36 | +1.75% | +9.7% | wins raw and in its run |
| U121201. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 178 | 6.7% | +5.19% | +4.71% | +3.19% / +5.39% | 79.2% | 3.89 | +7.08% | +34.4% | wins raw and in its run |
| U121202. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 178 | 6.7% | +5.19% | +4.71% | +3.19% / +5.39% | 79.2% | 3.89 | +7.08% | +34.4% | wins raw and in its run |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 180 | 11.7% | +5.17% | +4.69% | +3.12% / +5.39% | 78.3% | 3.84 | +4.57% | +38.0% | wins raw and in its run |
| N121208. Short: early signs of a drop: S&P 500 over the last hour (ma | 217 | 10.6% | +5.10% | +4.58% | +3.49% / +5.91% | 63.1% | 3.32 | +4.00% | +36.6% | wins raw and in its run |
| N121204. Short: early signs of a drop: S&P 500 over the last hour (ma | 258 | 10.5% | +4.67% | +4.17% | +2.99% / +5.69% | 60.1% | 3.1 | +5.14% | +57.6% | wins raw and in its run |
| N121206. Short: early signs of a drop: S&P 500 over the last hour (ma | 267 | 10.5% | +4.03% | +3.53% | +2.46% / +5.02% | 70.0% | 3.08 | +3.89% | +44.4% | wins raw and in its run |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 302 | 11.6% | +3.96% | +3.47% | +2.34% / +4.84% | 62.6% | 2.86 | +3.58% | +49.4% | wins raw and in its run |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 57 | 43.9% | +3.69% | +3.30% | +3.30% / — | 54.4% | 2.64 | +0.66% | +8.0% | beats random, not enough to win |
| N121113. Short: early signs of a drop: S&P 500 over the last hour (ma | 322 | 11.2% | +3.70% | +3.22% | +2.01% / +4.66% | 59.9% | 2.78 | +3.75% | +56.1% | wins raw and in its run |
| N121201. Short: early signs of a drop: S&P 500 over the last hour (ma | 347 | 12.1% | +3.62% | +3.15% | +2.21% / +4.24% | 58.8% | 2.78 | +2.95% | +45.6% | wins raw and in its run |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.08% | +2.45% / +4.38% | 73.5% | 6.42 | +3.08% | +22.2% | wins raw and in its run |
| RV26121210. Short: early signs of a drop: S&P 500 over the last hour (ma | 230 | 11.7% | +3.16% | +2.71% | +2.50% / +2.78% | 54.8% | 2.51 | +3.18% | +39.6% | wins raw and in its run |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 412 | 11.9% | +2.89% | +2.44% | +1.06% / +4.19% | 60.4% | 2.53 | +2.69% | +44.4% | wins raw and in its run |
| K121201. Short: big-swing signs: Nasdaq 100 today +0.5% to +0.9% and  | 338 | 7.1% | +2.82% | +2.36% | +1.74% / +3.92% | 53.3% | 2.15 | +1.75% | +17.2% | wins raw and in its run |
| N121210. Short: early signs of a drop: S&P 500 over the last hour (ma | 393 | 12.2% | +2.79% | +2.33% | +0.75% / +4.42% | 61.3% | 2.47 | +1.02% | +14.5% | wins raw and in its run |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 406 | 12.3% | +2.77% | +2.32% | +1.18% / +3.52% | 57.9% | 2.33 | +2.27% | +38.6% | wins raw and in its run |
| N121203. Short: early signs of a drop: S&P 500 over the last hour (ma | 424 | 12.3% | +2.72% | +2.27% | +0.95% / +3.91% | 59.2% | 2.43 | +2.28% | +38.3% | wins raw and in its run |
| N121209. Short: early signs of a drop: S&P 500 over the last hour (ma | 424 | 12.3% | +2.72% | +2.27% | +0.95% / +3.91% | 59.2% | 2.43 | +2.28% | +38.3% | wins raw and in its run |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 428 | 11.4% | +2.61% | +2.16% | +1.19% / +3.42% | 60.3% | 2.35 | +2.18% | +35.0% | wins raw and in its run |
| W121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 337 | 16.0% | +2.58% | +2.15% | +1.12% / +3.91% | 59.1% | 2.39 | +2.11% | +39.3% | wins raw and in its run |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 218 | 20.6% | +2.48% | +2.04% | +1.08% / +3.00% | 60.6% | 2.35 | +2.09% | +38.3% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 448 | 12.1% | +2.44% | +2.00% | +1.06% / +3.10% | 57.4% | 2.27 | +2.23% | +42.4% | wins raw and in its run |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 218 | 20.6% | +2.41% | +1.97% | +0.96% / +2.99% | 60.1% | 2.29 | +2.31% | +40.5% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3633 | 32.9% | -0.10% | -0.51% | -0.41% / -0.70% | 27.8% | 0.51 | -0.50% | -51.9% | beats random, not enough to win |
| Y. Random entries (control) | 1804 | 18.7% | -0.31% | -0.72% | -0.48% / -1.17% | 38.4% | 0.62 | -0.71% | -38.2% | no better than random |
| A. Current bot | 1442 | 14.1% | -0.48% | -1.18% | -0.97% / -1.79% | 30.6% | 0.49 | -0.77% | -19.2% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 43.2%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 38 | 100.0% | +1.39% / +2.31% | +2.45% / +4.40% | target 2R | +2.68% / +1.93% | +1.15% | +1.93% / +3.69% / +1.98% |
| MS2. Volume spike +2.4% on 3.2x volume · market specialist: bull | 25 | 100.0% | +2.29% / — | +0.66% / — | hold 12h | +2.39% / — | — | — / — / — |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 49 | 100.0% | +1.81% / -1.55% | +0.38% / -4.52% | hold 12h | +2.04% / -0.12% | -1.13% | -0.12% / -0.12% / -0.12% |
| RV26121198. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m · f | 31 | 88.9% | +0.64% / +2.50% | +0.72% / +0.59% | target 1R, stop x2 | +2.34% / +3.76% | +0.90% | +3.76% / +5.60% / +3.76% |
| N121210. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | 86.7% | +1.74% / +2.03% | +0.88% / +1.21% | target 2R | +1.79% / +4.05% | -0.21% | +4.05% / +1.62% / +4.58% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 38 | 76.2% | +1.39% / +2.31% | +1.50% / +1.93% | target 2R, stop x2 | +2.71% / +2.49% | +1.15% | +1.75% / +3.11% / +2.49% |
| RV26121210. Short: early signs of a drop: S&P 500 over the last hour (ma | 28 | 73.3% | +3.28% / +2.36% | +4.81% / +2.37% | target 1.5R, stop x2 | +3.21% / +3.38% | +0.04% | +1.51% / +2.18% / +3.38% |
| N121211. Short: early signs of a drop: S&P 500 over the last hour (ma | 70 | 73.0% | +0.60% / +2.93% | +0.17% / +2.70% | target 1.5R, stop x2 | +1.32% / +8.27% | -0.14% | +3.10% / +7.63% / +8.27% |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +1.57% / +1.33% | +1.62% / +3.20% | target 1.5R, stop x1.5 | +2.77% / +3.30% | +0.76% | +2.55% / +3.30% / +3.07% |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 72.7% | +1.58% / +1.49% | +1.58% / +3.23% | target 1.5R, stop x1.5 | +2.65% / +3.33% | +0.79% | +2.57% / +3.33% / +3.09% |
| N121208. Short: early signs of a drop: S&P 500 over the last hour (ma | 25 | 72.7% | +0.78% / +4.04% | +0.89% / +9.84% | target 3R | +2.33% / +11.02% | +0.80% | +11.02% / +11.02% / +11.02% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 39 | 72.7% | +1.51% / +2.31% | +0.08% / +0.74% | target 2R, stop x2 | +2.80% / +2.05% | +1.15% | +0.39% / +2.61% / +2.05% |
| N121206. Short: early signs of a drop: S&P 500 over the last hour (ma | 29 | 71.4% | +0.90% / +2.75% | +3.23% / +4.78% | hold 24h | +0.73% / +2.35% | +0.05% | +2.35% / +2.35% / +2.35% |
| RV26121228. Short: daily downtrend, new 20-day low · fix: trade only in  | 26 | 71.4% | -0.46% / +3.02% | +0.43% / +2.47% | hold 1h | -0.52% / -0.54% | +0.17% | -0.54% / -0.54% / -0.54% |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | 70.8% | +1.81% / +1.39% | +1.42% / +3.28% | target 3R | +2.32% / +4.82% | -0.21% | +4.82% / +5.39% / +5.43% |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 46 | 70.6% | +1.58% / +1.49% | +1.18% / +3.23% | target 1.5R, stop x1.5 | +2.65% / +3.32% | +0.86% | +2.54% / +3.32% / +2.88% |
| RV26121219. Big breakouts · fix: trade only in an uptrend | 30 | 70.0% | +2.42% / — | +2.59% / — | target 3R, stop x2 | +2.85% / — | — | — / — / — |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | 69.6% | +1.55% / +2.44% | +1.12% / +1.65% | target 2R, stop x2 | +2.16% / +3.45% | -0.19% | +3.00% / +3.41% / +3.45% |
| W121109. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 69 | 68.4% | +0.29% / +0.92% | +1.36% / +1.65% | target 3R, stop x1.5 | +2.36% / +0.66% | -0.58% | +1.07% / +0.66% / +0.81% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 56 | 68.3% | +1.55% / +2.33% | +1.78% / +2.84% | target 2R, stop x2 | +2.14% / +3.54% | +0.04% | +3.03% / +3.34% / +3.54% |
| A. Current bot | 205 | 46.7% | +0.55% / -2.34% | -0.31% / -1.85% | hold 12h, stop x1.5 | -0.00% / -2.21% | -1.28% | -2.21% / -2.21% / -3.06% |
| Z. Random entries, quick exits (control) | 1199 | 43.6% | +0.16% / -0.81% | -0.42% / -0.66% | hold 24h, stop x2 | -0.37% / -1.26% | -0.64% | -0.85% / -0.84% / -1.26% |
| Y. Random entries (control) | 341 | 42.7% | +0.47% / -0.87% | -0.42% / -1.19% | hold 24h, stop x1.5 | -0.01% / -1.38% | -0.54% | -1.34% / -1.38% / -1.26% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N121204. Short: early signs of a drop: S&P 500 over the last hour (ma | 27 | +10.51% | +6.56% | 64.1% | 14.8% | 7.4% | 22.2% | 45.3 |
| N121113. Short: early signs of a drop: S&P 500 over the last hour (ma | 36 | +8.81% | +4.84% | 56.4% | 19.4% | 5.6% | 16.7% | 33.9 |
| N121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 35 | +9.84% | +4.78% | 49.7% | 14.3% | 5.7% | 13.0% | 31.7 |
| N121201. Short: early signs of a drop: S&P 500 over the last hour (ma | 42 | +8.21% | +3.97% | 49.5% | 16.7% | 9.5% | 16.7% | 31.1 |
| N121206. Short: early signs of a drop: S&P 500 over the last hour (ma | 28 | +10.85% | +5.01% | 46.2% | 17.9% | 0.0% | 0.0% | 70.0 |
| X121103. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | +7.85% | +3.70% | 47.4% | 12.2% | 2.0% | 6.5% | 27.3 |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.98% | 47.6% | 22.2% | 9.3% | 18.2% | 23.4 |
| R121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +6.72% | +3.03% | 45.5% | 24.4% | 11.1% | 7.7% | 22.2 |
| R121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +6.79% | +3.02% | 44.5% | 26.7% | 13.3% | 7.7% | 23.2 |
| RV26121210. Short: early signs of a drop: S&P 500 over the last hour (ma | 27 | +7.91% | +4.10% | 51.8% | 11.1% | 11.1% | 6.7% | 25.9 |
| W121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | +6.42% | +2.84% | 47.6% | 24.1% | 13.0% | 16.7% | 24.1 |
| RV26121213. Contest rules, up market only · fix: let winners run (traili | 33 | +8.64% | +3.20% | 37.1% | 21.2% | 3.0% | 29.4% | 10.9 |
| T121101. Short: early signs of a drop: S&P 500 over the last hour (ma | 50 | +7.10% | +3.05% | 44.1% | 26.0% | 12.0% | 13.8% | 24.1 |
| R121107. Short: early signs of a drop: S&P 500 over the last hour (ma | 45 | +6.63% | +2.79% | 42.0% | 26.7% | 13.3% | 4.0% | 22.2 |
| N121203. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +7.15% | +3.16% | 45.5% | 19.2% | 7.7% | 3.1% | 24.2 |
| N121209. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +7.15% | +3.16% | 45.5% | 19.2% | 7.7% | 3.1% | 24.2 |
| U121101. Short: 1.5R-in-a-week signs: 10-year Treasury yield today +0 | 21 | +8.92% | +5.57% | 62.5% | 9.5% | 4.8% | 25.0% | 47.4 |
| N121208. Short: early signs of a drop: S&P 500 over the last hour (ma | 23 | +13.09% | +5.58% | 42.6% | 26.1% | 17.4% | 21.4% | 47.2 |
| RV26121134. Contest bot rules, limit buys · fix: trade only in an uptren | 55 | +6.34% | +1.83% | 30.0% | 10.9% | 3.6% | 4.3% | 7.2 |
| X121104. Short: early signs of a drop: S&P 500 over the last hour (ma | 49 | +7.19% | +3.02% | 42.0% | 12.2% | 2.0% | 3.2% | 24.8 |
| Y. Random entries (control) | 338 | +3.19% | -0.42% | -10.4% | 12.4% | 3.0% | 9.7% | 7.0 |
| Z. Random entries, quick exits (control) | 1196 | +1.47% | -0.20% | -5.8% | 0.8% | 0.0% | 0.6% | 1.8 |
| A. Current bot | 203 | +4.12% | -0.27% | 0.6% | 17.2% | 5.9% | 12.3% | 5.0 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (13); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121204. Short: early signs of a drop: S&P 500 over the last hou | 5.11 | 13.34 | 3.28 | 0.922 | -0.43 | 9.44% | 38.5% | 61.5% | -3.53% | -3.13% | 11.7 days |
| N121201. Short: early signs of a drop: S&P 500 over the last hou | 4.39 | 10.59 | 2.59 | 0.82 | -0.38 | 7.44% | 35.2% | 61.5% | -2.87% | -2.64% | 9.0 days |
| N121206. Short: early signs of a drop: S&P 500 over the last hou | 4.36 | 9.47 | 2.79 | 0.803 | -0.33 | 7.9% | 38.5% | 69.2% | -3.48% | -4.15% | 20.0 days |
| N121203. Short: early signs of a drop: S&P 500 over the last hou | 3.74 | 8.96 | 2.3 | 0.704 | -0.41 | 5.41% | 34.1% | 53.8% | -3.28% | -3.13% | 8.8 days |
| N121209. Short: early signs of a drop: S&P 500 over the last hou | 3.74 | 8.96 | 2.3 | 0.704 | -0.41 | 5.41% | 34.1% | 53.8% | -3.28% | -3.13% | 8.8 days |
| N121208. Short: early signs of a drop: S&P 500 over the last hou | 2.97 | 5.31 | 2.02 | 0.526 | -0.44 | 4.9% | 39.6% | 53.8% | -6.69% | -8.95% | 30.1 days |
| N121211. Short: early signs of a drop: S&P 500 over the last hou | 2.96 | 6.58 | 2.01 | 0.526 | -0.35 | 3.52% | 27.5% | 53.8% | -2.93% | -4.11% | 35.5 days |
| N121210. Short: early signs of a drop: S&P 500 over the last hou | 1.53 | 2.81 | 1.06 | 0.246 | -0.36 | -0.07% | 29.7% | 38.5% | -3.9% | -4.15% | 14.8 days |
| U121201. Short: 1.5R-in-a-week signs: 10-year Treasury yield tod | 5.24 | 16.74 | 5.38 | 0.219 | -0.27 | 6.16% | 26.4% | 38.5% | -3.03% | -0.03% | 7.5 days |
| U121202. Short: 1.5R-in-a-week signs: 10-year Treasury yield tod | 5.24 | 16.74 | 5.38 | 0.219 | -0.27 | 6.16% | 26.4% | 38.5% | -3.03% | -0.03% | 7.5 days |
| N121113. Short: early signs of a drop: S&P 500 over the last hou | 5.0 | 12.38 | 3.04 | 0.203 | -0.42 | 9.29% | 37.4% | 61.5% | -3.53% | -3.13% | 11.6 days |
| R121101. Short: early signs of a drop: S&P 500 over the last hou | 4.43 | 12.65 | 2.75 | 0.095 | -0.35 | 6.76% | 31.9% | 61.5% | -3.04% | -2.18% | 9.3 days |
| RV26121210. Short: early signs of a drop: S&P 500 over the last hou | 4.39 | 14.09 | 2.45 | 0.088 | -0.34 | 6.47% | 20.9% | 38.5% | -2.96% | -3.03% | 9.3 days |
| N121104. Short: early signs of a drop: S&P 500 over the last hou | 4.08 | 9.57 | 2.63 | 0.087 | -0.44 | 7.69% | 36.3% | 53.8% | -5.05% | -4.11% | 21.2 days |
| R121108. Short: early signs of a drop: S&P 500 over the last hou | 4.13 | 9.91 | 2.87 | 0.087 | -0.27 | 6.31% | 40.7% | 53.8% | -2.43% | -2.64% | 20.0 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.18 | 11.08 | 2.71 | 0.086 | -0.37 | 6.86% | 33.0% | 53.8% | -2.25% | -2.64% | 14.1 days |
| R121104. Short: early signs of a drop: S&P 500 over the last hou | 4.34 | 12.23 | 2.73 | 0.086 | -0.36 | 6.54% | 31.9% | 61.5% | -3.05% | -2.14% | 9.3 days |
| X121103. Short: early signs of a drop: S&P 500 over the last hou | 4.0 | 9.64 | 2.45 | 0.079 | -0.42 | 6.72% | 34.1% | 61.5% | -3.06% | -4.11% | 8.8 days |
| W121103. Momentum +2.7% in 2 candles · 5m · only when VIX fear g | 3.77 | 8.43 | 1.93 | 0.074 | 0.12 | 9.59% | 31.9% | 69.2% | -3.53% | -2.23% | 23.7 days |
| R121004. Short: early signs of a drop: S&P 500 over the last hou | 4.03 | 10.77 | 2.48 | 0.073 | -0.31 | 5.41% | 31.9% | 61.5% | -2.78% | -4.04% | 9.3 days |
| Y. Random entries (control) | -4.3 | -4.93 | -3.41 | 0.0 | 0.49 | -8.11% | 45.1% | 23.1% | -6.99% | -13.45% | 77.8 days |
| Z. Random entries, quick exits (control) | -8.53 | -9.05 | -9.26 | 0.0 | 0.27 | -19.62% | 18.7% | 7.7% | -7.6% | -10.46% | 77.9 days |
| A. Current bot | -1.58 | -2.67 | -2.16 | 0.0 | 0.28 | -2.2% | 33.0% | 23.1% | -4.68% | -12.96% | 74.6 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N121113 | +56.1% | 100% of 4 | yes | stop x1.5: +61.0% |
| N121104 | +49.4% | 100% of 2 | yes | stop x1.5: +44.4% |
| X121103 | +44.4% | 100% of 3 | yes | stop x0.75: +38.3% |
