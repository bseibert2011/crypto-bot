# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-11 to 2026-12-10) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 64 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14257.87 | +42.6% | 53 | 0.59 | 60.4% | 2.25 | -9.2% | 5.49% | 35.16% | — | — | — / — / — | 99.1% (+15%) | active |
| 2 | N121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x0.75 | 5 min | $14239.36 | +42.4% | 53 | 0.59 | 60.4% | 2.24 | -9.2% | 5.49% | 34.98% | — | — | — / — / — | 99.1% (+14%) | retired |
| 3 | N121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x1.5 | 5 min | $14148.32 | +41.5% | 53 | 0.59 | 58.5% | 2.12 | -8.6% | 5.5% | 34.1% | — | — | — / — / — | 98.9% (+13%) | retired |
| 4 | N121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x2 | 5 min | $14042.11 | +40.4% | 41 | 0.46 | 53.7% | 2.27 | -9.4% | -2.67% | 44.27% | — | — | — / — / — | 98.4% (+11%) | retired |
| 5 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13096.85 | +31.0% | 64 | 0.71 | 50.0% | 1.77 | -13.9% | 1.73% | 28.75% | — | — | — / — / — | 98.5% (+8%) | active |
| 6 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13037.88 | +30.4% | 81 | 0.9 | 56.8% | 1.59 | -17.4% | -4.24% | 36.15% | — | — | — / — / — | 98.8% (+15%) | active |
| 7 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $12917.19 | +29.2% | 61 | 0.68 | 65.6% | 1.88 | -7.0% | 0.86% | 28.07% | — | — | — / — / — | 99.4% (+10%) | active |
| 8 | N121008. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12870.06 | +28.7% | 80 | 0.89 | 57.5% | 1.55 | -17.4% | -5.71% | 36.5% | — | — | — / — / — | 98.0% (+9%) | retired |
| 9 | MD1. Contest rules, up market only | 15 min | $12786.23 | +27.9% | 65 | 0.72 | 43.1% | 1.63 | -11.8% | 27.86% | 0.0% | 40.0% | 36.9% | 27.7% / 10.8% / 23.1% | 91.1% (-5%) | active |
| 10 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $12694.78 | +26.9% | 76 | 0.84 | 52.6% | 1.52 | -18.8% | -4.28% | 32.63% | — | — | — / — / — | 96.0% (+1%) | active |
| 11 | N121010. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only · sweep: stop x1.5 | 5 min | $12639.05 | +26.4% | 57 | 0.63 | 61.4% | 1.7 | -8.4% | 3.25% | 22.41% | — | — | — / — / — | 96.5% (+3%) | retired |
| 12 | N121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12621.37 | +26.2% | 82 | 0.91 | 56.1% | 1.51 | -17.6% | -4.66% | 32.38% | — | — | — / — / — | 97.7% (+8%) | retired |
| 13 | N121009. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only · sweep: stop x0.75 | 5 min | $12563.60 | +25.6% | 62 | 0.69 | 64.5% | 1.77 | -8.2% | 0.92% | 24.49% | — | — | — / — / — | 97.7% (+6%) | retired |
| 14 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12435.98 | +24.4% | 35 | 0.39 | 54.3% | 2.27 | -4.9% | 15.88% | 7.32% | 40.0% | 42.9% | 45.7% / 22.9% / 20.0% | 98.0% (+5%) | active |
| 15 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12399.85 | +24.0% | 34 | 0.38 | 73.5% | 5.91 | -4.8% | 2.66% | 20.79% | — | — | — / — / — | 100.0% (+13%) | active |
| 16 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12321.04 | +23.2% | 72 | 0.8 | 48.6% | 1.42 | -8.6% | 4.55% | 17.84% | — | — | — / — / — | 91.1% (-6%) | active |
| 17 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12271.41 | +22.7% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.37% | 7.29% | 42.4% | 39.4% | 45.5% / 21.2% / 21.2% | 95.6% (+2%) | active |
| 18 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12218.29 | +22.2% | 85 | 0.94 | 60.0% | 1.46 | -16.7% | -2.49% | 25.3% | — | — | — / — / — | 97.0% (+4%) | active |
| 19 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12006.25 | +20.1% | 98 | 1.09 | 45.9% | 1.32 | -11.5% | -6.31% | 28.15% | — | — | — / — / — | 91.1% (-6%) | active |
| 20 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $11979.46 | +19.8% | 65 | 0.72 | 49.2% | 1.41 | -19.6% | -10.26% | 33.49% | — | — | — / — / — | 92.5% (-3%) | active |
| 21 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11970.12 | +19.7% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 11.67% | 7.19% | 42.9% | 42.9% | 60.7% / 21.4% / 10.7% | 94.5% (-1%) | active |
| 22 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11967.83 | +19.7% | 89 | 0.99 | 40.4% | 1.24 | -19.6% | 37.97% | -13.26% | 36.0% | 44.9% | 41.6% / 33.7% / 15.7% | 60.2% (-31%) | active |
| 23 | N121003. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x0.5 | 5 min | $11929.58 | +19.3% | 70 | 0.78 | 52.9% | 1.52 | -9.2% | -3.93% | 24.18% | — | — | — / — / — | 92.4% (-2%) | retired |
| 24 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11925.75 | +19.3% | 62 | 0.69 | 50.0% | 1.65 | -5.1% | 17.76% | 1.27% | 41.0% | 41.0% | 45.2% / 27.4% / 17.7% | 88.7% (-6%) | active |
| 25 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11925.12 | +19.2% | 55 | 0.61 | 40.0% | 1.58 | -5.4% | 17.91% | 1.14% | 46.3% | 31.5% | 49.1% / 25.5% / 16.4% | 88.5% (-6%) | active |
| 26 | N121011. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only · sweep: time limit x0.5 | 5 min | $11856.01 | +18.6% | 75 | 0.83 | 56.0% | 1.48 | -9.5% | -4.28% | 23.86% | — | — | — / — / — | 94.7% (-0%) | retired |
| 27 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11818.39 | +18.2% | 28 | 0.31 | 50.0% | 1.99 | -5.2% | 17.71% | 0.4% | 42.9% | 46.4% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | active |
| 28 | U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.8% and Bitcoin ETF (IBIT) today -0.4% to +0. · 15m | 15 min | $11809.02 | +18.1% | 12 | 0.13 | 75.0% | 3.54 | -7.6% | 2.69% | 15.0% | — | — | — / — / — | — | new idea (not added) |
| 29 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11782.98 | +17.8% | 78 | 0.87 | 46.2% | 1.35 | -19.2% | -5.93% | 25.26% | — | — | — / — / — | 90.3% (-5%) | active |
| 30 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11724.29 | +17.2% | 57 | 0.63 | 42.1% | 1.37 | -23.0% | -18.07% | 43.1% | — | — | — / — / — | 87.1% (-9%) | active |
| 31 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11671.65 | +16.7% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 16.72% | — | — | — / — / — | 81.5% (-9%) | active |
| 32 | S121024. Breakout 47-candle high, 1.7x volume, limit buys · 5m · up market · 4-hour chart | 5 min | $11580.14 | +15.8% | 26 | 0.29 | 42.3% | 1.58 | -15.8% | 15.8% | 0.0% | 38.5% | 38.5% | 34.6% / 15.4% / 26.9% | 63.2% (-22%) | new idea (not added) |
| 33 | S121038. Buy the dip, RSI under 27 · 5m · 4-hour chart · breakeven after 1.5R | 5 min | $11526.97 | +15.3% | 41 | 0.46 | 51.2% | 2.53 | -12.0% | 18.89% | -3.04% | 22.0% | 14.6% | 22.0% / 0.0% / 7.3% | 79.1% (-5%) | new idea (not added) |
| 34 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11503.51 | +15.0% | 34 | 0.38 | 52.9% | 1.88 | -6.0% | 16.16% | -0.97% | 41.2% | 47.1% | 52.9% / 23.5% / 11.8% | 92.2% (-2%) | active |
| 35 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11468.20 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 2.33% | 12.08% | — | — | — / — / — | 90.0% (-6%) | active |
| 36 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11468.20 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 2.33% | 12.08% | — | — | — / — / — | 90.0% (-6%) | active |
| 37 | M. Big breakouts | 5 min | $11465.17 | +14.7% | 47 | 0.52 | 40.4% | 1.36 | -19.1% | 33.56% | -14.16% | 28.3% | 37.0% | 27.7% / 8.5% / 10.6% | 70.3% (-18%) | active |
| 38 | H121001. Contest rules, up market only · Asia, London, US evening only | 15 min | $11461.92 | +14.6% | 58 | 0.64 | 48.3% | 1.41 | -7.3% | 14.62% | 0.0% | 32.8% | 39.7% | 31.0% / 5.2% / 24.1% | 78.5% (-13%) | retired |
| 39 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11432.05 | +14.3% | 34 | 0.38 | 67.6% | 3.25 | -3.9% | -0.65% | 15.07% | — | — | — / — / — | 99.6% (+6%) | active |
| 40 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11407.92 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.48% | 13.53% | — | — | — / — / — | 84.4% (-9%) | active |
| 41 | D121003. Short: early signs of a drop: funding rate per hour (+ = longs crowded) +0.12 bp or more and Dow today -0.4% t · 15m | 15 min | $11361.69 | +13.6% | 35 | 0.39 | 60.0% | 1.72 | -6.1% | 5.17% | 8.04% | — | — | — / — / — | 88.5% (-6%) | new idea (not added) |
| 42 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11320.87 | +13.2% | 58 | 0.64 | 43.1% | 1.44 | -7.2% | 16.61% | -2.92% | 43.1% | 44.8% | 48.3% / 22.4% / 15.5% | 82.1% (-9%) | active |
| 43 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11288.24 | +12.9% | 41 | 0.46 | 43.9% | 1.32 | -11.3% | 0.0% | 12.88% | — | — | — / — / — | 81.3% (-10%) | active |
| 44 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $11286.57 | +12.9% | 34 | 0.38 | 52.9% | 1.62 | -7.6% | 4.55% | 7.95% | — | — | — / — / — | 93.1% (-2%) | active |
| 45 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11278.04 | +12.8% | 49 | 0.54 | 38.8% | 1.35 | -7.4% | 17.71% | -4.19% | 36.7% | 46.9% | 59.2% / 22.4% / 8.2% | 78.1% (-12%) | active |
| 46 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11264.11 | +12.6% | 105 | 1.17 | 50.5% | 1.23 | -21.1% | -9.45% | 24.4% | — | — | — / — / — | 88.0% (-8%) | active |
| 47 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11249.89 | +12.5% | 58 | 0.64 | 43.1% | 1.43 | -6.9% | 16.16% | -3.15% | 37.9% | 46.6% | 48.3% / 20.7% / 15.5% | 81.4% (-9%) | active |
| 48 | N121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11223.73 | +12.2% | 73 | 0.81 | 53.4% | 1.22 | -22.5% | -16.02% | 33.65% | — | — | — / — / — | 82.1% (-13%) | retired |
| 49 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11184.80 | +11.8% | 29 | 0.32 | 51.7% | 1.68 | -6.2% | 11.99% | -0.13% | 37.9% | 34.5% | 55.2% / 24.1% / 10.3% | 86.9% (-6%) | active |
| 50 | LV2. Short: Triple top · 1-hour chart | 15 min | $11180.64 | +11.8% | 112 | 1.24 | 47.3% | 1.15 | -28.2% | -15.48% | 32.28% | — | — | — / — / — | 83.8% (-13%) | active |
| 51 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11152.61 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.5% | -8.16% | 21.44% | — | — | — / — / — | 80.2% (-13%) | active |
| 52 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $11096.95 | +11.0% | 69 | 0.77 | 39.1% | 1.22 | -20.2% | -8.66% | 21.49% | — | — | — / — / — | 80.1% (-14%) | active |
| 53 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11074.97 | +10.8% | 37 | 0.41 | 45.9% | 1.32 | -12.5% | -1.26% | 12.16% | — | — | — / — / — | 82.1% (-11%) | active |
| 54 | S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 15 min | $11070.36 | +10.7% | 17 | 0.19 | 41.2% | 1.18 | -22.2% | 9.54% | 1.07% | 23.5% | 29.4% | 15.8% / 0.0% / 26.3% | — | new idea (not added) |
| 55 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11051.50 | +10.5% | 69 | 0.77 | 39.1% | 1.2 | -20.8% | -9.14% | 21.64% | — | — | — / — / — | 78.9% (-15%) | active |
| 56 | S121028. Daily trend: new 20-day high · 5m | 5 min | $10970.82 | +9.7% | 14 | 0.16 | 28.6% | 1.39 | -21.6% | 9.71% | 0.0% | 14.3% | 35.7% | 35.7% / 0.0% / 21.4% | — | new idea (not added) |
| 57 | S120823. Bounce after a 7% drop · 5m | 5 min | $10938.48 | +9.4% | 25 | 0.28 | 52.0% | 1.43 | -12.6% | 20.7% | -9.37% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.6% (-16%) | active |
| 58 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10906.32 | +9.1% | 25 | 0.28 | 40.0% | 1.58 | -13.7% | 2.31% | 6.6% | 20.0% | 32.0% | 8.0% / 0.0% / 44.0% | 77.7% (-9%) | active |
| 59 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.33 | +8.3% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 60 | SK3. Short: stocks falling, coin turning down | 5 min | $10756.88 | +7.6% | 37 | 0.41 | 43.2% | 1.43 | -12.0% | -5.04% | 13.28% | — | — | — / — / — | 83.2% (-7%) | active |
| 61 | Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10745.10 | +7.5% | 25 | 0.28 | 52.0% | 1.55 | -9.9% | -2.78% | 10.52% | — | — | — / — / — | 78.9% (-6%) | new idea (not added) |
| 62 | Q. Momentum burst | 5 min | $10743.00 | +7.4% | 304 | 3.38 | 43.8% | 1.06 | -23.5% | 16.13% | -7.49% | 38.3% | 40.3% | 34.1% / 6.9% / 37.7% | 41.0% (-43%) | active |
| 63 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10737.50 | +7.4% | 52 | 0.58 | 42.3% | 1.23 | -8.5% | 12.53% | -4.58% | 42.3% | 36.5% | 50.0% / 19.2% / 15.4% | 64.1% (-17%) | active |
| 64 | Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10702.62 | +7.0% | 44 | 0.49 | 61.4% | 1.32 | -5.9% | 4.83% | 2.1% | — | — | — / — / — | 80.0% (-7%) | new idea (not added) |
| 65 | S121019. Breakout 8-candle high, 2.9x volume, Bitcoin-up only, limit buys · 5m · up market · 1-hour chart | 5 min | $10633.15 | +6.3% | 36 | 0.4 | 38.9% | 1.27 | -10.7% | 6.33% | 0.0% | 33.3% | 25.0% | 16.7% / 0.0% / 41.7% | 59.8% (-16%) | new idea (not added) |
| 66 | S121013. Flush bounce: -23% in 3 days · 5m | 5 min | $10594.39 | +5.9% | 2 | 0.02 | 50.0% | 1.42 | -4.8% | 0.0% | 5.94% | 100.0% | 0.0% | 50.0% / 0.0% / 25.0% | — | new idea (not added) |
| 67 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10591.43 | +5.9% | 49 | 0.54 | 38.8% | 1.21 | -13.3% | 14.47% | -7.47% | 51.0% | 40.8% | 36.7% / 14.3% / 26.5% | 62.0% (-15%) | active |
| 68 | LA. Contest bot rules, limit buys | 15 min | $10497.11 | +5.0% | 157 | 1.74 | 36.3% | 1.05 | -31.4% | 37.96% | -23.91% | 32.7% | 40.4% | 27.8% / 3.8% / 22.8% | 28.5% (-43%) | active |
| 69 | D. Looser breakout | 15 min | $10489.17 | +4.9% | 182 | 2.02 | 41.8% | 1.05 | -30.9% | 22.18% | -14.15% | 31.7% | 40.6% | 31.9% / 4.4% / 19.2% | 33.2% (-41%) | active |
| 70 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10435.70 | +4.4% | 149 | 1.66 | 39.6% | 1.05 | -29.8% | 31.14% | -20.42% | 40.1% | 38.1% | 35.3% / 3.3% / 26.0% | 26.7% (-44%) | retired |
| 71 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10364.36 | +3.6% | 33 | 0.37 | 33.3% | 1.17 | -14.4% | 10.97% | -6.6% | 18.2% | 51.5% | 39.4% / 36.4% / 12.1% | 54.7% (-17%) | active |
| 72 | K. Current entries, wide exits | 15 min | $10308.49 | +3.1% | 122 | 1.36 | 36.9% | 1.04 | -32.2% | 31.34% | -21.51% | 27.0% | 39.3% | 27.4% / 1.6% / 26.6% | 32.6% (-43%) | retired |
| 73 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10272.78 | +2.7% | 35 | 0.39 | 62.9% | 1.99 | -2.4% | -1.01% | 3.77% | — | — | — / — / — | 94.7% (-0%) | active |
| 74 | L. Current bot, only when Bitcoin is trending up | 15 min | $10249.79 | +2.5% | 73 | 0.81 | 37.0% | 1.05 | -26.9% | 18.39% | -13.42% | 27.4% | 43.8% | 26.0% / 9.6% / 24.7% | 36.4% (-30%) | retired |
| 75 | LV7. Resistance break (3+ touches) · 1-hour chart | 15 min | $10242.69 | +2.4% | 91 | 1.01 | 29.7% | 1.04 | -24.9% | 21.13% | -15.44% | 35.2% | 38.5% | 36.3% / 7.7% / 26.4% | 35.5% (-33%) | active |
| 76 | E. Looser breakout, every 5 min | 5 min | $10224.07 | +2.2% | 190 | 2.11 | 38.9% | 1.02 | -31.5% | 24.98% | -18.2% | 35.4% | 34.9% | 29.8% / 5.8% / 20.4% | 28.4% (-43%) | retired |
| 77 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10188.35 | +1.9% | 43 | 0.48 | 39.5% | 1.05 | -12.0% | 3.0% | -1.08% | — | — | — / — / — | 56.1% (-22%) | active |
| 78 | MD2. Short: contest rules upside down, down market only | 15 min | $10123.38 | +1.2% | 81 | 0.9 | 48.1% | 1.02 | -12.6% | 0.0% | 1.23% | — | — | — / — / — | 58.1% (-18%) | active |
| 79 | S120731. Bounce after a 8% drop · 5m | 5 min | $10065.33 | +0.7% | 35 | 0.39 | 42.9% | 1.02 | -11.5% | 3.32% | -2.58% | 42.9% | 45.7% | 34.3% / 34.3% / 25.7% | 45.8% (-20%) | retired |
| 80 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.57 | +0.6% | 6 | 0.07 | 66.7% | 2.58 | -0.7% | 0.58% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 81 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10027.99 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 82 | TD1. Daily trend: new 20-day high | 15 min | $10017.96 | +0.2% | 18 | 0.2 | 33.3% | 1.01 | -18.9% | 0.18% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 83 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.30 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 84 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 85 | SC. Short: volume dump | 5 min | $9990.07 | -0.1% | 120 | 1.33 | 45.8% | 0.98 | -12.2% | -4.86% | 5.01% | — | — | — / — / — | 54.0% (-22%) | active |
| 86 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.37 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | — | — | — / — / — | — | active |
| 87 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9848.86 | -1.5% | 107 | 1.19 | 48.6% | 0.95 | -9.3% | -4.73% | 3.38% | — | — | — / — / — | 43.4% (-16%) | active |
| 88 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9842.21 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | — | — | — / — / — | — | active |
| 89 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.02 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.73% | 1.1% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 90 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9552.85 | -4.5% | 119 | 1.32 | 45.4% | 0.87 | -14.5% | -9.31% | 5.34% | — | — | — / — / — | 45.9% (-18%) | active |
| 91 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9236.69 | -7.6% | 34 | 0.38 | 26.5% | 0.8 | -16.6% | 1.0% | -8.55% | 44.1% | 38.2% | 35.3% / 35.3% / 23.5% | 32.7% (-30%) | active |
| 92 | LV10. Short: Breakdown retest (2+ touches) · 1-hour chart | 15 min | $9202.74 | -8.0% | 114 | 1.27 | 41.2% | 0.88 | -22.9% | -15.03% | 8.3% | — | — | — / — / — | 40.8% (-32%) | active |
| 93 | LV8. Short: Support break (down) (3+ touches) · 1-hour chart | 15 min | $9144.87 | -8.6% | 88 | 0.98 | 36.4% | 0.81 | -20.6% | -10.81% | 2.53% | — | — | — / — / — | 30.3% (-28%) | active |
| 94 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9013.11 | -9.9% | 22 | 0.24 | 31.8% | 0.53 | -19.6% | -9.87% | 0.0% | — | — | — / — / — | 15.5% (-22%) | active |
| 95 | LV6. Short: Triple-top neckline break (down) · 1-hour chart | 15 min | $8814.56 | -11.8% | 97 | 1.08 | 39.2% | 0.78 | -24.1% | -17.64% | 7.02% | — | — | — / — / — | 23.0% (-34%) | active |
| 96 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8805.84 | -11.9% | 46 | 0.51 | 41.3% | 0.85 | -39.4% | 2.82% | -14.36% | 2.2% | 4.4% | 14.9% / 0.0% / 8.5% | 17.9% (-52%) | active |
| 97 | LV5. Triple-bottom neckline break · 1-hour chart | 15 min | $8787.43 | -12.1% | 89 | 0.99 | 33.7% | 0.82 | -30.5% | 12.94% | -22.19% | 37.1% | 39.3% | 33.0% / 4.4% / 30.8% | 11.9% (-42%) | active |
| 98 | LV4. Short: Double top · 4-hour chart | 15 min | $8677.81 | -13.2% | 64 | 0.71 | 48.4% | 0.74 | -31.9% | -20.56% | 9.23% | — | — | — / — / — | 20.7% (-41%) | active |
| 99 | SR. Short: random entries (control) | 5 min | $8397.31 | -16.0% | 327 | 3.63 | 49.2% | 0.83 | -31.8% | -27.16% | 15.28% | — | — | — / — / — | 32.8% (-38%) | active |
| 100 | LV3. Double bottom · 4-hour chart | 15 min | $7376.84 | -26.2% | 68 | 0.76 | 32.4% | 0.65 | -36.9% | -3.3% | -23.71% | 16.4% | 32.8% | 8.6% / 0.0% / 12.9% | 3.1% (-55%) | active |
| 101 | L7. Random entries, limit buys (control) | 5 min | $7159.17 | -28.4% | 343 | 3.81 | 40.2% | 0.76 | -45.1% | -4.03% | -25.4% | 27.6% | 35.0% | 22.6% / 0.6% / 29.3% | 0.0% (-69%) | active |
| 102 | LV9. Breakout retest (2+ touches) · 1-hour chart | 15 min | $6448.31 | -35.5% | 116 | 1.29 | 23.3% | 0.61 | -44.0% | -8.07% | -29.85% | 33.0% | 40.0% | 28.8% / 0.8% / 27.1% | 0.1% (-66%) | active |
| 103 | Y. Random entries (control) | 5 min | $6308.06 | -36.9% | 345 | 3.83 | 38.0% | 0.68 | -47.0% | -9.09% | -30.61% | 28.9% | 32.5% | 23.1% / 1.2% / 26.8% | 0.1% (-71%) | active |
| 104 | LV1. Triple bottom · 1-hour chart | 15 min | $5913.76 | -40.9% | 123 | 1.37 | 23.6% | 0.53 | -48.4% | -15.16% | -30.29% | 36.9% | 40.2% | 23.4% / 0.8% / 29.0% | 0.0% (-68%) | active |
| 105 | Z. Random entries, quick exits (control) | 5 min | $4747.00 | -52.5% | 1180 | 13.11 | 26.1% | 0.6 | -52.9% | -32.85% | -29.31% | 25.5% | 30.5% | 17.9% / 0.5% / 21.0% | 0.0% (-90%) | active |
| 106 | A. Current bot | 15 min | $381.11 | -23.8% | 201 | 2.23 | 32.8% | 0.81 | -43.4% | 2.2% | -25.42% | 34.3% | 38.4% | 27.7% / 6.9% / 24.3% | 1.1% (-68%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.72% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 24 | 45.8% | +7.47% | +7.02% | +0.11% / +7.32% | 79.2% | 6.54 | +3.65% | +8.3% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 49 | 51.0% | +5.71% | +5.30% | +0.84% / +6.31% | 61.2% | 3.65 | +1.65% | +9.1% | wins raw and in its run |
| S121013. Flush bounce: -23% in 3 days · 5m | 3 | 66.7% | +4.34% | +3.86% | — / +3.86% | 66.7% | 2.86 | +1.50% | +5.9% | beats random, not enough to win |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.08% | +2.10% / +4.65% | 73.5% | 6.42 | +3.08% | +24.0% | wins raw and in its run |
| S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 48 | 35.4% | +3.20% | +2.78% | +3.69% / +2.63% | 50.0% | 1.68 | +1.96% | +10.7% | wins raw and in its run |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 343 | 12.0% | +3.19% | +2.74% | +1.97% / +3.59% | 56.3% | 2.48 | +2.40% | +40.4% | wins raw and in its run |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 422 | 12.6% | +2.47% | +2.02% | +0.81% / +3.37% | 57.1% | 2.25 | +2.09% | +41.5% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 425 | 12.5% | +2.39% | +1.94% | +0.79% / +3.20% | 56.9% | 2.21 | +2.09% | +42.6% | wins raw and in its run |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 425 | 12.5% | +2.38% | +1.93% | +0.79% / +3.18% | 56.9% | 2.21 | +2.08% | +42.4% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.87% | +1.16% / +3.01% | 67.6% | 3.27 | +1.89% | +14.3% | wins raw and in its run |
| N121010. Short: early signs of a drop: S&P 500 over the last hour (ma | 454 | 12.6% | +2.16% | +1.71% | +0.97% / +2.58% | 61.9% | 2.16 | +1.33% | +26.4% | wins raw and in its run |
| LV4. Short: Double top · 4-hour chart | 266 | 24.1% | +2.07% | +1.59% | +1.12% / +2.69% | 59.0% | 1.69 | -0.60% | -13.2% | **hidden winner** |
| N121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 512 | 13.7% | +1.88% | +1.45% | +0.26% / +2.80% | 55.1% | 2.08 | +0.89% | +19.3% | wins raw and in its run |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 485 | 12.6% | +1.87% | +1.44% | +0.99% / +1.93% | 62.9% | 2.02 | +1.35% | +29.2% | wins raw and in its run |
| N121009. Short: early signs of a drop: S&P 500 over the last hour (ma | 490 | 12.7% | +1.84% | +1.40% | +0.91% / +1.93% | 63.3% | 2.02 | +1.16% | +25.6% | wins raw and in its run |
| Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 265 | 9.4% | +1.78% | +1.35% | +0.68% / +3.16% | 61.1% | 2.2 | +0.75% | +7.5% | wins raw and in its run |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average unde | 125 | 9.6% | +1.76% | +1.25% | +2.71% / +0.21% | 54.4% | 1.43 | +3.50% | +18.1% | wins raw and in its run |
| W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 142 | 73.9% | +1.62% | +1.21% | +0.59% / +2.98% | 56.3% | 1.63 | +0.67% | +12.6% | wins raw and in its run |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 311 | 20.6% | +1.66% | +1.20% | +0.20% / +3.08% | 52.1% | 1.68 | +1.46% | +31.0% | wins raw and in its run |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 51 | 66.7% | +1.57% | +1.19% | -0.66% / +3.27% | 35.3% | 1.37 | -0.46% | -7.6% | **hidden winner** |
| N121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 587 | 12.4% | +1.60% | +1.14% | +0.36% / +2.88% | 57.2% | 1.54 | +0.70% | +12.2% | wins raw and in its run |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 88 | 33.0% | +1.50% | +1.11% | +1.11% / — | 39.8% | 1.54 | +1.57% | +11.8% | beats random, not enough to win |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 437 | 13.0% | +1.52% | +1.06% | -0.09% / +3.03% | 44.9% | 1.48 | +1.04% | +17.2% | wins raw and in its run |
| N121008. Short: early signs of a drop: S&P 500 over the last hour (ma | 621 | 12.9% | +1.50% | +1.05% | +0.45% / +2.23% | 58.3% | 1.54 | +1.24% | +28.7% | wins raw and in its run |
| TD1. Daily trend: new 20-day high | 44 | 40.9% | +1.44% | +1.04% | +1.04% / — | 38.6% | 1.26 | +0.47% | +0.2% | beats random, not enough to win |
| Z. Random entries, quick exits (control) | 3505 | 33.7% | -0.09% | -0.50% | -0.41% / -0.68% | 28.3% | 0.52 | -0.50% | -52.5% | beats random, not enough to win |
| Y. Random entries (control) | 1742 | 19.8% | -0.30% | -0.72% | -0.46% / -1.20% | 38.1% | 0.62 | -0.70% | -36.9% | no better than random |
| A. Current bot | 1424 | 14.1% | -0.46% | -1.16% | -0.91% / -1.86% | 31.2% | 0.5 | -0.80% | -23.8% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.5%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +1.15% / +3.76% | +2.10% / +4.67% | target 2R | +2.44% / +3.61% | +1.32% | +3.61% / +4.21% / +3.66% |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 47 | 100.0% | +1.81% / -1.70% | +0.38% / -4.25% | hold 12h | +2.04% / +0.06% | -1.13% | +0.06% / +0.06% / +0.06% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.18% / +3.03% | target 2R, stop x2 | +2.47% / +4.26% | +1.32% | +3.48% / +5.03% / +4.26% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.06% / +0.85% | target 2R, stop x2 | +2.58% / +3.75% | +1.32% | +1.92% / +4.46% / +3.75% |
| D121003. Short: early signs of a drop: funding rate per hour (+ = lon | 35 | 74.2% | +1.16% / +7.02% | +0.40% / +5.42% | target 1R | +1.53% / +2.00% | +0.66% | +2.00% / +3.15% / +6.94% |
| RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 34 | 72.2% | +0.26% / — | +1.38% / — | target 2R, stop x2 | +2.46% / — | — | — / — / — |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.33% / +2.94% | -0.21% / +3.09% | target 1.5R, stop x2 | +0.32% / +2.72% | +0.08% | +0.60% / +3.01% / +2.72% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.45% / +2.72% | +0.08% | +0.60% / +3.01% / +2.72% |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.45% / +2.72% | +0.08% | +0.60% / +3.01% / +2.72% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.64% / — | +2.14% / — | hold 12h | +2.98% / — | — | — / — / — |
| N121011. Short: early signs of a drop: S&P 500 over the last hour (ma | 77 | 69.1% | +1.14% / +2.46% | +0.26% / +1.43% | target 2R, stop x2 | +1.71% / +5.13% | -0.43% | +3.95% / +4.92% / +5.13% |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 63 | 68.9% | +1.39% / +2.60% | +0.89% / +1.85% | target 2R, stop x2 | +2.12% / +3.66% | -0.17% | +3.18% / +3.62% / +3.66% |
| SK3. Short: stocks falling, coin turning down | 39 | 68.2% | -0.33% / +3.68% | -0.93% / +3.03% | target 2R, 12h | +0.68% / +0.97% | -0.24% | +0.97% / -0.24% / +1.53% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 67.5% | +1.38% / +2.52% | +1.72% / +2.53% | target 2R, stop x2 | +2.10% / +3.67% | +0.05% | +3.14% / +3.44% / +3.67% |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 67.5% | +1.38% / +2.52% | +1.72% / +2.51% | target 2R, stop x2 | +2.10% / +3.64% | +0.05% | +3.12% / +3.42% / +3.64% |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 66.7% | +1.38% / +1.87% | +1.77% / +2.48% | target 3R | +2.13% / +3.22% | -0.09% | +3.22% / +3.31% / +4.22% |
| N121009. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | 66.7% | +1.39% / +2.85% | +0.83% / +1.51% | target 2R, stop x2 | +2.12% / +3.71% | -0.14% | +3.11% / +3.84% / +3.71% |
| S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m ·  | 29 | 66.7% | +0.53% / +3.90% | +0.77% / +2.55% | target 2R, stop x1.5 | +2.29% / +4.01% | +0.08% | +3.69% / +4.01% / +3.86% |
| Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 44 | 66.7% | +1.07% / +2.33% | +0.67% / +0.06% | target 1R, stop x1.5 | +1.52% / +1.70% | -0.38% | +1.76% / +1.70% / +2.65% |
| N121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 72 | 66.0% | +0.73% / +2.34% | +0.30% / +1.55% | target 1.5R, stop x1.5 | +1.43% / +2.92% | -0.50% | +3.48% / +2.92% / +4.66% |
| A. Current bot | 202 | 45.6% | +0.35% / -2.40% | -0.28% / -2.02% | hold 12h, stop x2 | -0.10% / -2.31% | -1.20% | -2.43% / -2.30% / -2.31% |
| Z. Random entries, quick exits (control) | 1180 | 42.6% | +0.16% / -0.93% | -0.42% / -0.66% | hold 24h, stop x2 | -0.39% / -1.37% | -0.64% | -0.64% / -0.90% / -1.37% |
| Y. Random entries (control) | 348 | 42.5% | +0.40% / -0.99% | -0.35% / -1.26% | hold 24h, stop x1.5 | -0.10% / -1.52% | -0.55% | -1.44% / -1.52% / -1.35% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 53 | +6.27% | +2.82% | 46.2% | 22.6% | 9.4% | 18.8% | 22.8 |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 53 | +6.27% | +2.81% | 46.0% | 22.6% | 9.4% | 18.8% | 22.8 |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 53 | +6.56% | +2.89% | 45.2% | 18.9% | 9.4% | 16.1% | 22.2 |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 41 | +7.13% | +3.24% | 46.8% | 19.5% | 12.2% | 13.6% | 24.1 |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | +5.93% | +2.14% | 38.5% | 23.4% | 12.5% | 12.5% | 18.8 |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 81 | +4.61% | +1.81% | 43.3% | 6.2% | 3.7% | 8.7% | 15.0 |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 61 | +4.53% | +1.85% | 42.3% | 14.8% | 4.9% | 12.5% | 16.8 |
| N121008. Short: early signs of a drop: S&P 500 over the last hour (ma | 80 | +4.66% | +1.77% | 42.1% | 6.2% | 3.8% | 8.7% | 16.0 |
| MD1. Contest rules, up market only | 65 | +5.86% | +1.38% | 24.0% | 10.8% | 3.1% | 7.1% | 6.7 |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 76 | +5.66% | +1.84% | 35.2% | 21.1% | 9.2% | 17.5% | 20.2 |
| N121010. Short: early signs of a drop: S&P 500 over the last hour (ma | 57 | +5.37% | +1.93% | 37.4% | 14.0% | 8.8% | 2.9% | 20.1 |
| N121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.48% | +1.60% | 40.0% | 7.3% | 4.9% | 15.2% | 11.6 |
| N121009. Short: early signs of a drop: S&P 500 over the last hour (ma | 62 | +4.36% | +1.64% | 39.1% | 14.5% | 4.8% | 17.5% | 15.9 |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 35 | +9.77% | +3.22% | 35.4% | 22.9% | 2.9% | 5.3% | 7.6 |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | +6.45% | +3.86% | 59.9% | 8.8% | 2.9% | 0.0% | 31.2 |
| S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 72 | +7.18% | +1.68% | 24.9% | 30.6% | 11.1% | 2.9% | 25.2 |
| W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge  | 33 | +10.10% | +3.08% | 31.7% | 21.2% | 12.1% | 6.7% | 8.7 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | +4.35% | +1.47% | 36.9% | 11.8% | 3.5% | 11.8% | 11.6 |
| X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 98 | +5.41% | +1.44% | 27.4% | 15.3% | 7.1% | 11.1% | 16.8 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 65 | +5.26% | +1.69% | 34.4% | 13.8% | 10.8% | 18.8% | 17.7 |
| Y. Random entries (control) | 345 | +3.19% | -0.41% | -8.5% | 11.3% | 2.9% | 8.4% | 6.6 |
| Z. Random entries, quick exits (control) | 1180 | +1.49% | -0.19% | -5.5% | 0.8% | 0.0% | 0.6% | 1.8 |
| A. Current bot | 201 | +4.10% | -0.30% | 0.1% | 16.9% | 5.0% | 12.1% | 4.2 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (24); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121001. Short: early signs of a drop: S&P 500 over the last hou | 4.21 | 11.11 | 2.52 | 0.788 | -0.37 | 6.8% | 33.0% | 61.5% | -2.25% | -1.65% | 14.1 days |
| N121004. Short: early signs of a drop: S&P 500 over the last hou | 4.19 | 10.57 | 2.35 | 0.784 | -0.36 | 6.39% | 36.3% | 53.8% | -3.09% | -3.06% | 11.0 days |
| N121002. Short: early signs of a drop: S&P 500 over the last hou | 4.01 | 9.81 | 2.33 | 0.745 | -0.37 | 6.56% | 34.1% | 53.8% | -3.31% | -1.83% | 14.1 days |
| N121009. Short: early signs of a drop: S&P 500 over the last hou | 3.23 | 7.24 | 2.15 | 0.57 | -0.29 | 3.69% | 33.0% | 46.2% | -2.38% | -3.18% | 16.9 days |
| N121008. Short: early signs of a drop: S&P 500 over the last hou | 3.17 | 6.13 | 2.24 | 0.551 | -0.3 | 4.36% | 48.4% | 69.2% | -3.8% | -7.92% | 48.7 days |
| W121006. Short: early signs of a drop: S&P 500 over the last hou | 3.15 | 6.34 | 2.06 | 0.548 | -0.38 | 3.89% | 39.6% | 53.8% | -3.93% | -6.52% | 39.3 days |
| N121010. Short: early signs of a drop: S&P 500 over the last hou | 3.11 | 6.51 | 1.87 | 0.539 | -0.3 | 3.69% | 30.8% | 46.2% | -3.38% | -2.97% | 11.6 days |
| N121005. Short: early signs of a drop: S&P 500 over the last hou | 2.92 | 5.66 | 2.15 | 0.498 | -0.32 | 3.53% | 45.1% | 69.2% | -3.8% | -7.92% | 45.4 days |
| N121011. Short: early signs of a drop: S&P 500 over the last hou | 2.43 | 5.09 | 1.72 | 0.39 | -0.29 | 1.73% | 27.5% | 53.8% | -2.76% | -3.35% | 31.8 days |
| N121003. Short: early signs of a drop: S&P 500 over the last hou | 2.22 | 4.98 | 1.6 | 0.343 | -0.33 | 1.42% | 25.3% | 46.2% | -2.78% | -2.97% | 31.8 days |
| H121001. Contest rules, up market only · Asia, London, US evenin | 1.94 | 3.93 | 0.85 | 0.292 | 0.08 | 6.05% | 17.6% | 23.1% | -3.42% | -2.69% | 71.3 days |
| N121006. Short: early signs of a drop: S&P 500 over the last hou | 1.35 | 2.37 | 1.04 | 0.207 | -0.37 | -0.95% | 45.1% | 53.8% | -3.8% | -10.89% | 65.0 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.21 | 11.15 | 2.52 | 0.157 | -0.37 | 6.81% | 33.0% | 61.5% | -2.25% | -1.65% | 14.1 days |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.67 | 7.91 | 1.93 | 0.118 | 0.13 | 9.3% | 31.9% | 53.8% | -3.56% | -2.74% | 23.7 days |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average | 3.23 | 5.48 | 2.1 | 0.108 | -0.13 | 3.75% | 24.2% | 53.8% | -5.23% | 0.0% | 11.4 days |
| R121005. Short: early signs of a drop: S&P 500 over the last hou | 3.68 | 8.42 | 2.36 | 0.103 | -0.27 | 4.85% | 34.1% | 46.2% | -2.51% | -3.35% | 16.9 days |
| W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear g | 3.47 | 7.78 | 1.7 | 0.094 | 0.11 | 8.67% | 30.8% | 53.8% | -3.07% | -2.76% | 23.7 days |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · | 3.51 | 7.99 | 1.66 | 0.09 | 0.03 | 6.51% | 26.4% | 61.5% | -2.2% | -1.46% | 22.1 days |
| N120912. Short: early signs of a drop: S&P 500 over the last hou | 3.32 | 6.44 | 2.38 | 0.087 | -0.31 | 4.75% | 47.3% | 69.2% | -3.8% | -7.92% | 45.3 days |
| S120734. Momentum +2.7% in 2 candles · 5m | 2.92 | 5.95 | 1.21 | 0.06 | 0.13 | 7.92% | 38.5% | 46.2% | -3.11% | -3.31% | 34.9 days |
| Y. Random entries (control) | -4.12 | -4.83 | -3.33 | 0.0 | 0.49 | -7.23% | 42.9% | 7.7% | -6.84% | -11.96% | 76.3 days |
| Z. Random entries, quick exits (control) | -8.65 | -9.01 | -9.13 | 0.0 | 0.28 | -19.96% | 17.6% | 7.7% | -8.5% | -10.19% | 76.4 days |
| A. Current bot | -1.98 | -3.12 | -2.22 | 0.0 | 0.29 | -3.66% | 34.1% | 15.4% | -6.69% | -8.17% | 73.1 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| R121001 | +42.6% | 100% of 4 | yes | stop x0.75: +42.4% |
| N120912 | +30.4% | 100% of 3 | yes | time limit x2: +28.7% |
| R121005 | +29.2% | 100% of 4 | yes | time limit x2: +36.1% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H121001 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| R121002 | N120912 | market: down or chop | $+1880.23 / $+1747.59 | yes |
| R121006 | X121003 | market: down | $+2192.70 / $+2144.25 | yes |
