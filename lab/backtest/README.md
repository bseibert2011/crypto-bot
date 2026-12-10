# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-11 to 2026-12-10) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 63 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14257.75 | +42.6% | 53 | 0.59 | 60.4% | 2.25 | -9.2% | 5.49% | 35.16% | — | — | — / — / — | 99.1% (+15%) | active |
| 2 | N121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x0.75 | 5 min | $14239.25 | +42.4% | 53 | 0.59 | 60.4% | 2.24 | -9.2% | 5.49% | 34.98% | — | — | — / — / — | 99.1% (+14%) | retired |
| 3 | N121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x1.5 | 5 min | $14148.03 | +41.5% | 53 | 0.59 | 58.5% | 2.12 | -8.6% | 5.5% | 34.1% | — | — | — / — / — | 98.9% (+13%) | retired |
| 4 | N121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x2 | 5 min | $14041.99 | +40.4% | 41 | 0.46 | 53.7% | 2.27 | -9.4% | -2.67% | 44.27% | — | — | — / — / — | 98.4% (+11%) | retired |
| 5 | W121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · swee | 5 min | $13587.19 | +35.9% | 62 | 0.69 | 51.6% | 1.95 | -11.2% | 5.33% | 29.0% | — | — | — / — / — | 99.1% (+11%) | active |
| 6 | R121003. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 · down/chop market only | 5 min | $13585.53 | +35.9% | 40 | 0.44 | 55.0% | 2.22 | -11.8% | -3.58% | 40.89% | — | — | — / — / — | 97.2% (+5%) | retired |
| 7 | R121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13479.15 | +34.8% | 44 | 0.49 | 59.1% | 2.19 | -6.4% | 1.4% | 32.93% | — | — | — / — / — | 98.6% (+9%) | active |
| 8 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13435.55 | +34.4% | 79 | 0.88 | 58.2% | 1.7 | -14.7% | -0.32% | 34.79% | — | — | — / — / — | 99.4% (+14%) | active |
| 9 | N121008. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13219.69 | +32.2% | 76 | 0.84 | 59.2% | 1.66 | -14.7% | -1.88% | 34.73% | — | — | — / — / — | 99.1% (+12%) | retired |
| 10 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $13144.83 | +31.4% | 74 | 0.82 | 54.1% | 1.64 | -16.0% | -1.32% | 33.21% | — | — | — / — / — | 97.8% (+6%) | active |
| 11 | N121009. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $13131.98 | +31.3% | 74 | 0.82 | 54.1% | 1.63 | -16.0% | -1.29% | 33.03% | — | — | — / — / — | 97.9% (+6%) | retired |
| 12 | N121012. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $13118.74 | +31.2% | 59 | 0.66 | 45.8% | 1.66 | -16.8% | -7.08% | 41.18% | — | — | — / — / — | 96.2% (+2%) | retired |
| 13 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $12949.19 | +29.5% | 61 | 0.68 | 65.6% | 1.89 | -6.4% | 0.86% | 28.39% | — | — | — / — / — | 99.5% (+10%) | active |
| 14 | N121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12946.26 | +29.5% | 80 | 0.89 | 57.5% | 1.6 | -14.8% | -0.87% | 30.6% | — | — | — / — / — | 98.8% (+9%) | retired |
| 15 | N121010. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $12905.24 | +29.1% | 74 | 0.82 | 52.7% | 1.55 | -16.3% | -1.63% | 31.18% | — | — | — / — / — | 96.3% (+3%) | retired |
| 16 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12821.23 | +28.2% | 83 | 0.92 | 61.4% | 1.61 | -13.9% | 1.7% | 26.08% | — | — | — / — / — | 98.6% (+10%) | active |
| 17 | MD1. Contest rules, up market only | 15 min | $12785.81 | +27.9% | 65 | 0.72 | 43.1% | 1.63 | -11.8% | 27.86% | 0.0% | 40.0% | 36.9% | 27.7% / 10.8% / 23.1% | 91.1% (-5%) | active |
| 18 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $12531.97 | +25.3% | 55 | 0.61 | 45.5% | 1.59 | -19.0% | -13.81% | 45.4% | — | — | — / — / — | 91.4% (-5%) | active |
| 19 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12435.80 | +24.4% | 35 | 0.39 | 54.3% | 2.27 | -4.9% | 15.88% | 7.32% | 40.0% | 42.9% | 45.7% / 22.9% / 20.0% | 98.0% (+5%) | active |
| 20 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12399.54 | +24.0% | 34 | 0.38 | 73.5% | 5.9 | -4.8% | 2.66% | 20.79% | — | — | — / — / — | 100.0% (+13%) | active |
| 21 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12329.43 | +23.3% | 63 | 0.7 | 50.8% | 1.5 | -16.5% | -5.47% | 30.43% | — | — | — / — / — | 90.9% (-4%) | active |
| 22 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12320.30 | +23.2% | 72 | 0.8 | 48.6% | 1.42 | -8.6% | 4.55% | 17.84% | — | — | — / — / — | 91.1% (-6%) | active |
| 23 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12271.24 | +22.7% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.37% | 7.29% | 42.4% | 39.4% | 45.5% / 21.2% / 21.2% | 95.6% (+2%) | active |
| 24 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $12271.09 | +22.7% | 76 | 0.84 | 47.4% | 1.47 | -16.5% | -1.99% | 25.2% | — | — | — / — / — | 95.0% (+0%) | active |
| 25 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12005.36 | +20.1% | 98 | 1.09 | 45.9% | 1.32 | -11.5% | -6.32% | 28.15% | — | — | — / — / — | 91.1% (-6%) | active |
| 26 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11969.93 | +19.7% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 11.67% | 7.19% | 42.9% | 42.9% | 60.7% / 21.4% / 10.7% | 94.5% (-1%) | active |
| 27 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11967.13 | +19.7% | 89 | 0.99 | 40.4% | 1.24 | -19.6% | 37.97% | -13.26% | 36.0% | 44.9% | 41.6% / 33.7% / 15.7% | 60.2% (-31%) | active |
| 28 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11925.46 | +19.2% | 62 | 0.69 | 50.0% | 1.65 | -5.1% | 17.76% | 1.27% | 41.0% | 41.0% | 45.2% / 27.4% / 17.7% | 88.7% (-6%) | active |
| 29 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11924.82 | +19.2% | 55 | 0.61 | 40.0% | 1.58 | -5.4% | 17.91% | 1.14% | 46.3% | 31.5% | 49.1% / 25.5% / 16.4% | 88.5% (-6%) | active |
| 30 | N121011. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $11887.80 | +18.9% | 96 | 1.07 | 53.1% | 1.39 | -12.4% | -2.35% | 21.74% | — | — | — / — / — | 93.8% (-2%) | retired |
| 31 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11818.19 | +18.2% | 28 | 0.31 | 50.0% | 1.99 | -5.2% | 17.71% | 0.4% | 42.9% | 46.4% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | active |
| 32 | U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.8% and Bitcoin ETF (IBIT) today -0.4% to +0. · 15m | 15 min | $11809.10 | +18.1% | 12 | 0.13 | 75.0% | 3.54 | -7.6% | 2.69% | 15.0% | — | — | — / — / — | — | new idea (not added) |
| 33 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $11777.56 | +17.8% | 67 | 0.74 | 40.3% | 1.39 | -17.5% | -3.44% | 21.98% | — | — | — / — / — | 85.9% (-9%) | active |
| 34 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11720.66 | +17.2% | 67 | 0.74 | 40.3% | 1.37 | -18.0% | -4.37% | 22.57% | — | — | — / — / — | 85.6% (-10%) | active |
| 35 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11671.56 | +16.7% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 16.72% | — | — | — / — / — | 81.5% (-9%) | active |
| 36 | N121003. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x0.5 | 5 min | $11661.95 | +16.6% | 70 | 0.78 | 51.4% | 1.45 | -10.7% | -5.7% | 23.67% | — | — | — / — / — | 90.1% (-4%) | retired |
| 37 | S121024. Breakout 47-candle high, 1.7x volume, limit buys · 5m · up market · 4-hour chart | 5 min | $11579.89 | +15.8% | 26 | 0.29 | 42.3% | 1.58 | -15.8% | 15.8% | 0.0% | 38.5% | 38.5% | 34.6% / 15.4% / 26.9% | 63.2% (-22%) | new idea (not added) |
| 38 | S121038. Buy the dip, RSI under 27 · 5m · 4-hour chart · breakeven after 1.5R | 5 min | $11526.62 | +15.3% | 41 | 0.46 | 51.2% | 2.53 | -12.0% | 18.89% | -3.04% | 22.0% | 14.6% | 22.0% / 0.0% / 7.3% | 79.1% (-5%) | new idea (not added) |
| 39 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11503.32 | +15.0% | 34 | 0.38 | 52.9% | 1.88 | -6.0% | 16.16% | -0.97% | 41.2% | 47.1% | 52.9% / 23.5% / 11.8% | 92.2% (-2%) | active |
| 40 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11467.96 | +14.7% | 37 | 0.41 | 51.4% | 1.43 | -12.3% | 2.33% | 12.07% | — | — | — / — / — | 90.0% (-6%) | active |
| 41 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11467.96 | +14.7% | 37 | 0.41 | 51.4% | 1.43 | -12.3% | 2.33% | 12.07% | — | — | — / — / — | 90.0% (-6%) | active |
| 42 | M. Big breakouts | 5 min | $11464.87 | +14.7% | 47 | 0.52 | 40.4% | 1.36 | -19.1% | 33.56% | -14.16% | 28.3% | 37.0% | 27.7% / 8.5% / 10.6% | 70.3% (-18%) | active |
| 43 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11454.47 | +14.5% | 104 | 1.16 | 51.0% | 1.27 | -19.8% | -7.76% | 24.18% | — | — | — / — / — | 89.0% (-7%) | active |
| 44 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11431.75 | +14.3% | 34 | 0.38 | 67.6% | 3.25 | -3.9% | -0.66% | 15.07% | — | — | — / — / — | 99.6% (+6%) | active |
| 45 | N121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11421.19 | +14.2% | 71 | 0.79 | 54.9% | 1.27 | -19.8% | -13.81% | 32.51% | — | — | — / — / — | 87.4% (-11%) | retired |
| 46 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11407.77 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.48% | 13.53% | — | — | — / — / — | 84.4% (-9%) | active |
| 47 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11320.60 | +13.2% | 58 | 0.64 | 43.1% | 1.44 | -7.2% | 16.61% | -2.92% | 43.1% | 44.8% | 48.3% / 22.4% / 15.5% | 82.0% (-9%) | active |
| 48 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11288.50 | +12.9% | 41 | 0.46 | 43.9% | 1.32 | -11.3% | 0.0% | 12.88% | — | — | — / — / — | 81.3% (-10%) | active |
| 49 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $11286.26 | +12.9% | 34 | 0.38 | 52.9% | 1.62 | -7.6% | 4.55% | 7.95% | — | — | — / — / — | 93.1% (-2%) | active |
| 50 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11277.71 | +12.8% | 49 | 0.54 | 38.8% | 1.35 | -7.4% | 17.71% | -4.19% | 36.7% | 46.9% | 59.2% / 22.4% / 8.2% | 78.1% (-12%) | active |
| 51 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11249.59 | +12.5% | 58 | 0.64 | 43.1% | 1.43 | -6.9% | 16.16% | -3.15% | 37.9% | 46.6% | 48.3% / 20.7% / 15.5% | 81.4% (-9%) | active |
| 52 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11184.64 | +11.8% | 29 | 0.32 | 51.7% | 1.68 | -6.2% | 11.99% | -0.13% | 37.9% | 34.5% | 55.2% / 24.1% / 10.3% | 86.9% (-6%) | active |
| 53 | LV2. Short: Triple top · 1-hour chart | 15 min | $11179.94 | +11.8% | 112 | 1.24 | 47.3% | 1.15 | -28.2% | -15.48% | 32.28% | — | — | — / — / — | 83.8% (-13%) | active |
| 54 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11152.42 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.5% | -8.16% | 21.44% | — | — | — / — / — | 80.2% (-13%) | active |
| 55 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11074.74 | +10.8% | 37 | 0.41 | 45.9% | 1.32 | -12.5% | -1.26% | 12.16% | — | — | — / — / — | 82.1% (-11%) | active |
| 56 | S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 15 min | $11070.25 | +10.7% | 17 | 0.19 | 41.2% | 1.18 | -22.2% | 9.54% | 1.07% | 23.5% | 29.4% | 15.8% / 0.0% / 26.3% | — | new idea (not added) |
| 57 | S121028. Daily trend: new 20-day high · 5m | 5 min | $10970.74 | +9.7% | 14 | 0.16 | 28.6% | 1.39 | -21.6% | 9.71% | 0.0% | 14.3% | 35.7% | 35.7% / 0.0% / 21.4% | — | new idea (not added) |
| 58 | S120823. Bounce after a 7% drop · 5m | 5 min | $10938.24 | +9.4% | 25 | 0.28 | 52.0% | 1.43 | -12.6% | 20.7% | -9.38% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.5% (-16%) | active |
| 59 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10906.19 | +9.1% | 25 | 0.28 | 40.0% | 1.58 | -13.7% | 2.31% | 6.6% | 20.0% | 32.0% | 8.0% / 0.0% / 44.0% | 77.7% (-9%) | active |
| 60 | D121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 15m | 15 min | $10860.76 | +8.6% | 83 | 0.92 | 45.8% | 1.16 | -15.6% | -14.17% | 26.54% | — | — | — / — / — | 72.5% (-15%) | new idea (not added) |
| 61 | O121001. 1.5R-in-a-day signs: MicroStrategy stock today -3.2% to -1.5% and futures price vs spot +0.0% or more · 5m | 5 min | $10845.62 | +8.5% | 77 | 0.86 | 49.4% | 1.18 | -7.0% | 2.1% | 6.23% | 39.0% | 31.2% | 35.1% / 11.7% / 37.7% | 69.1% (-16%) | new idea (not added) |
| 62 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.29 | +8.3% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 63 | SK3. Short: stocks falling, coin turning down | 5 min | $10745.18 | +7.5% | 37 | 0.41 | 43.2% | 1.43 | -12.0% | -5.04% | 13.16% | — | — | — / — / — | 82.0% (-7%) | active |
| 64 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10737.25 | +7.4% | 52 | 0.58 | 42.3% | 1.23 | -8.5% | 12.53% | -4.58% | 42.3% | 36.5% | 50.0% / 19.2% / 15.4% | 64.1% (-17%) | active |
| 65 | Q. Momentum burst | 5 min | $10699.05 | +7.0% | 304 | 3.38 | 43.8% | 1.06 | -23.6% | 16.17% | -7.9% | 38.3% | 40.3% | 34.1% / 6.9% / 37.7% | 41.0% (-43%) | active |
| 66 | S121019. Breakout 8-candle high, 2.9x volume, Bitcoin-up only, limit buys · 5m · up market · 1-hour chart | 5 min | $10633.08 | +6.3% | 36 | 0.4 | 38.9% | 1.27 | -10.7% | 6.33% | 0.0% | 33.3% | 25.0% | 16.7% / 0.0% / 41.7% | 59.8% (-16%) | new idea (not added) |
| 67 | S121013. Flush bounce: -23% in 3 days · 5m | 5 min | $10594.33 | +5.9% | 2 | 0.02 | 50.0% | 1.42 | -4.8% | 0.0% | 5.94% | 100.0% | 0.0% | 50.0% / 0.0% / 25.0% | — | new idea (not added) |
| 68 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10591.20 | +5.9% | 49 | 0.54 | 38.8% | 1.21 | -13.3% | 14.47% | -7.47% | 51.0% | 40.8% | 36.7% / 14.3% / 26.5% | 62.0% (-15%) | active |
| 69 | S121022. Short: Daily trend: new 20-day high, Bitcoin-up only · 15m | 15 min | $10587.96 | +5.9% | 12 | 0.13 | 50.0% | 1.71 | -4.8% | -2.79% | 8.92% | — | — | — / — / — | — | new idea (not added) |
| 70 | LA. Contest bot rules, limit buys | 15 min | $10496.29 | +5.0% | 157 | 1.74 | 36.3% | 1.05 | -31.4% | 37.95% | -23.91% | 32.7% | 40.4% | 27.8% / 3.8% / 22.8% | 28.5% (-44%) | active |
| 71 | D. Looser breakout | 15 min | $10488.25 | +4.9% | 182 | 2.02 | 41.8% | 1.05 | -30.9% | 22.17% | -14.15% | 31.7% | 40.6% | 31.9% / 4.4% / 19.2% | 33.2% (-41%) | retired |
| 72 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10434.91 | +4.3% | 149 | 1.66 | 39.6% | 1.05 | -29.8% | 31.13% | -20.42% | 40.1% | 38.1% | 35.3% / 3.3% / 26.0% | 26.7% (-44%) | retired |
| 73 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $10396.22 | +4.0% | 105 | 1.17 | 49.5% | 1.13 | -8.0% | -1.59% | 5.64% | — | — | — / — / — | 70.3% (-10%) | active |
| 74 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10364.10 | +3.6% | 33 | 0.37 | 33.3% | 1.17 | -14.4% | 10.97% | -6.6% | 18.2% | 51.5% | 39.4% / 36.4% / 12.1% | 54.7% (-17%) | active |
| 75 | K. Current entries, wide exits | 15 min | $10307.74 | +3.1% | 122 | 1.36 | 36.9% | 1.04 | -32.2% | 31.33% | -21.51% | 27.0% | 39.3% | 27.4% / 1.6% / 26.6% | 32.6% (-43%) | retired |
| 76 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10272.47 | +2.7% | 35 | 0.39 | 62.9% | 1.99 | -2.4% | -1.01% | 3.77% | — | — | — / — / — | 94.7% (-0%) | active |
| 77 | L. Current bot, only when Bitcoin is trending up | 15 min | $10255.87 | +2.6% | 73 | 0.81 | 37.0% | 1.05 | -26.9% | 18.38% | -13.37% | 27.4% | 43.8% | 26.0% / 9.6% / 24.7% | 36.4% (-30%) | retired |
| 78 | LV7. Resistance break (3+ touches) · 1-hour chart | 15 min | $10242.28 | +2.4% | 91 | 1.01 | 29.7% | 1.04 | -24.9% | 21.13% | -15.44% | 35.2% | 38.5% | 36.3% / 7.7% / 26.4% | 35.5% (-33%) | active |
| 79 | E. Looser breakout, every 5 min | 5 min | $10223.47 | +2.2% | 190 | 2.11 | 38.9% | 1.02 | -31.5% | 24.98% | -18.2% | 35.4% | 34.9% | 29.8% / 5.8% / 20.4% | 28.4% (-43%) | retired |
| 80 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10188.00 | +1.9% | 43 | 0.48 | 39.5% | 1.05 | -12.0% | 3.0% | -1.08% | — | — | — / — / — | 56.0% (-22%) | active |
| 81 | MD2. Short: contest rules upside down, down market only | 15 min | $10123.04 | +1.2% | 81 | 0.9 | 48.1% | 1.02 | -12.6% | 0.0% | 1.23% | — | — | — / — / — | 58.0% (-18%) | active |
| 82 | S120731. Bounce after a 8% drop · 5m | 5 min | $10065.07 | +0.7% | 35 | 0.39 | 42.9% | 1.02 | -11.5% | 3.32% | -2.58% | 42.9% | 45.7% | 34.3% / 34.3% / 25.7% | 45.8% (-20%) | retired |
| 83 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.51 | +0.6% | 6 | 0.07 | 66.7% | 2.58 | -0.7% | 0.58% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 84 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $10054.70 | +0.6% | 117 | 1.3 | 46.2% | 1.01 | -11.6% | -5.64% | 6.56% | — | — | — / — / — | 57.5% (-14%) | active |
| 85 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10027.96 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 86 | TD1. Daily trend: new 20-day high | 15 min | $10017.91 | +0.2% | 18 | 0.2 | 33.3% | 1.01 | -18.9% | 0.18% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 87 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.31 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 88 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 89 | SC. Short: volume dump | 5 min | $9989.62 | -0.1% | 120 | 1.33 | 45.8% | 0.98 | -12.2% | -4.87% | 5.0% | — | — | — / — / — | 53.9% (-22%) | active |
| 90 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.33 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | — | — | — / — / — | — | active |
| 91 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9842.16 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | — | — | — / — / — | — | active |
| 92 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9630.93 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.73% | 1.1% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 93 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9507.09 | -4.9% | 20 | 0.22 | 35.0% | 0.72 | -16.5% | -4.93% | 0.0% | — | — | — / — / — | 27.3% (-18%) | active |
| 94 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9236.44 | -7.6% | 34 | 0.38 | 26.5% | 0.8 | -16.6% | 1.0% | -8.55% | 44.1% | 38.2% | 35.3% / 35.3% / 23.5% | 32.7% (-30%) | active |
| 95 | LV10. Short: Breakdown retest (2+ touches) · 1-hour chart | 15 min | $9202.12 | -8.0% | 114 | 1.27 | 41.2% | 0.88 | -22.9% | -15.03% | 8.3% | — | — | — / — / — | 40.8% (-32%) | active |
| 96 | LV8. Short: Support break (down) (3+ touches) · 1-hour chart | 15 min | $9144.55 | -8.6% | 88 | 0.98 | 36.4% | 0.81 | -20.6% | -10.81% | 2.53% | — | — | — / — / — | 30.3% (-28%) | active |
| 97 | LV6. Short: Triple-top neckline break (down) · 1-hour chart | 15 min | $8814.12 | -11.9% | 97 | 1.08 | 39.2% | 0.78 | -24.1% | -17.64% | 7.02% | — | — | — / — / — | 23.0% (-34%) | active |
| 98 | RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit: target 3R, stop x1.5 | 5 min | $8805.68 | -11.9% | 46 | 0.51 | 41.3% | 0.85 | -39.4% | 2.82% | -14.36% | 2.2% | 4.4% | 14.9% / 0.0% / 8.5% | 17.9% (-52%) | active |
| 99 | LV4. Short: Double top · 4-hour chart | 15 min | $8671.87 | -13.3% | 64 | 0.71 | 48.4% | 0.74 | -31.9% | -20.62% | 9.24% | — | — | — / — / — | 20.7% (-41%) | active |
| 100 | LV5. Triple-bottom neckline break · 1-hour chart | 15 min | $8638.51 | -13.6% | 87 | 0.97 | 32.2% | 0.8 | -30.7% | 11.15% | -22.28% | 36.8% | 40.2% | 33.7% / 4.5% / 30.3% | 9.8% (-44%) | active |
| 101 | SR. Short: random entries (control) | 5 min | $8462.96 | -15.4% | 327 | 3.63 | 49.5% | 0.84 | -32.2% | -26.4% | 14.98% | — | — | — / — / — | 36.9% (-37%) | active |
| 102 | LV3. Double bottom · 4-hour chart | 15 min | $7242.75 | -27.6% | 68 | 0.76 | 32.4% | 0.63 | -36.8% | -5.22% | -23.58% | 14.9% | 32.8% | 7.1% / 0.0% / 12.9% | 2.3% (-56%) | active |
| 103 | L7. Random entries, limit buys (control) | 5 min | $7157.92 | -28.4% | 343 | 3.81 | 40.2% | 0.76 | -45.1% | -4.04% | -25.41% | 27.6% | 35.0% | 22.6% / 0.6% / 29.3% | 0.0% (-69%) | active |
| 104 | LV9. Breakout retest (2+ touches) · 1-hour chart | 15 min | $6463.58 | -35.4% | 116 | 1.29 | 23.3% | 0.61 | -43.8% | -8.1% | -29.67% | 33.0% | 40.0% | 28.8% / 0.8% / 27.1% | 0.1% (-66%) | active |
| 105 | Y. Random entries (control) | 5 min | $6306.89 | -36.9% | 345 | 3.83 | 38.0% | 0.68 | -47.0% | -9.09% | -30.62% | 28.9% | 32.5% | 23.1% / 1.2% / 26.8% | 0.1% (-71%) | active |
| 106 | LV1. Triple bottom · 1-hour chart | 15 min | $5818.88 | -41.8% | 124 | 1.38 | 23.4% | 0.52 | -48.3% | -16.86% | -30.01% | 36.6% | 40.7% | 23.2% / 0.8% / 29.6% | 0.0% (-68%) | active |
| 107 | Z. Random entries, quick exits (control) | 5 min | $4807.26 | -51.9% | 1183 | 13.15 | 26.4% | 0.6 | -52.7% | -32.11% | -29.19% | 25.8% | 30.6% | 18.2% / 0.5% / 21.0% | 0.0% (-90%) | active |
| 108 | A. Current bot | 15 min | $381.11 | -23.8% | 201 | 2.23 | 32.8% | 0.81 | -43.4% | 2.2% | -25.42% | 34.3% | 38.4% | 27.7% / 6.9% / 24.3% | 1.1% (-68%) | active |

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
| S121013. Flush bounce: -23% in 3 days · 5m | 3 | 66.7% | +4.34% | +3.85% | — / +3.85% | 66.7% | 2.86 | +1.50% | +5.9% | beats random, not enough to win |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.08% | +2.10% / +4.65% | 73.5% | 6.42 | +3.08% | +24.0% | wins raw and in its run |
| S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 48 | 35.4% | +3.22% | +2.80% | +3.69% / +2.65% | 50.0% | 1.69 | +1.96% | +10.7% | wins raw and in its run |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 343 | 12.0% | +3.19% | +2.74% | +1.97% / +3.59% | 56.3% | 2.48 | +2.40% | +40.4% | wins raw and in its run |
| R121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 289 | 13.8% | +2.95% | +2.50% | +1.83% / +3.03% | 55.4% | 2.42 | +2.20% | +35.9% | wins raw and in its run |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 422 | 12.6% | +2.47% | +2.02% | +0.81% / +3.37% | 57.1% | 2.25 | +2.09% | +41.5% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 425 | 12.5% | +2.39% | +1.94% | +0.79% / +3.20% | 56.9% | 2.21 | +2.09% | +42.6% | wins raw and in its run |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 425 | 12.5% | +2.38% | +1.93% | +0.79% / +3.18% | 56.9% | 2.21 | +2.08% | +42.4% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.87% | +1.16% / +3.01% | 67.6% | 3.27 | +1.89% | +14.3% | wins raw and in its run |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 324 | 13.6% | +2.23% | +1.77% | +1.60% / +1.92% | 58.3% | 2.04 | +1.88% | +34.8% | wins raw and in its run |
| LV4. Short: Double top · 4-hour chart | 266 | 24.1% | +2.07% | +1.59% | +1.12% / +2.69% | 59.0% | 1.69 | -0.61% | -13.3% | **hidden winner** |
| N121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 512 | 13.7% | +1.88% | +1.45% | +0.26% / +2.80% | 54.9% | 2.08 | +0.82% | +16.6% | wins raw and in its run |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 486 | 12.6% | +1.86% | +1.42% | +0.96% / +1.93% | 62.8% | 2.01 | +1.37% | +29.5% | wins raw and in its run |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 313 | 19.8% | +1.80% | +1.33% | +0.37% / +3.07% | 52.7% | 1.75 | +1.63% | +35.9% | wins raw and in its run |
| N121012. Short: early signs of a drop: S&P 500 over the last hour (ma | 523 | 11.3% | +1.74% | +1.27% | +0.23% / +3.59% | 45.5% | 1.55 | +1.45% | +31.2% | wins raw and in its run |
| W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 141 | 73.8% | +1.66% | +1.25% | +0.64% / +2.98% | 56.7% | 1.66 | +0.72% | +14.5% | wins raw and in its run |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average unde | 125 | 9.6% | +1.75% | +1.25% | +2.71% / +0.20% | 54.4% | 1.42 | +3.50% | +18.1% | wins raw and in its run |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 51 | 66.7% | +1.57% | +1.19% | -0.66% / +3.27% | 35.3% | 1.37 | -0.46% | -7.6% | **hidden winner** |
| N121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 583 | 12.2% | +1.61% | +1.15% | +0.37% / +2.87% | 57.3% | 1.54 | +0.81% | +14.2% | wins raw and in its run |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 88 | 33.0% | +1.50% | +1.11% | +1.11% / — | 39.8% | 1.54 | +1.57% | +11.8% | beats random, not enough to win |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 439 | 12.5% | +1.57% | +1.11% | -0.00% / +3.03% | 44.9% | 1.5 | +1.27% | +25.3% | wins raw and in its run |
| N121008. Short: early signs of a drop: S&P 500 over the last hour (ma | 620 | 12.3% | +1.52% | +1.08% | +0.49% / +2.23% | 58.5% | 1.56 | +1.40% | +32.2% | wins raw and in its run |
| TD1. Daily trend: new 20-day high | 44 | 40.9% | +1.44% | +1.04% | +1.04% / — | 38.6% | 1.26 | +0.47% | +0.2% | beats random, not enough to win |
| Z. Random entries, quick exits (control) | 3504 | 33.8% | -0.09% | -0.50% | -0.41% / -0.67% | 28.3% | 0.52 | -0.50% | -51.9% | beats random, not enough to win |
| Y. Random entries (control) | 1742 | 19.8% | -0.30% | -0.72% | -0.47% / -1.19% | 38.2% | 0.62 | -0.70% | -36.9% | no better than random |
| A. Current bot | 1424 | 14.1% | -0.46% | -1.16% | -0.91% / -1.86% | 31.2% | 0.5 | -0.80% | -23.8% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.6%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +1.15% / +3.76% | +2.10% / +4.67% | target 2R | +2.44% / +3.61% | +1.32% | +3.61% / +4.21% / +3.66% |
| RS121007. Volume spike +2.4% on 3.2x volume · 5m · 4-hour chart · exit | 47 | 100.0% | +1.81% / -1.70% | +0.38% / -4.25% | hold 12h | +2.04% / +0.06% | -1.13% | +0.06% / +0.06% / +0.06% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.18% / +3.03% | target 2R, stop x2 | +2.47% / +4.26% | +1.32% | +3.48% / +5.03% / +4.26% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.06% / +0.85% | target 2R, stop x2 | +2.58% / +3.75% | +1.32% | +1.92% / +4.45% / +3.75% |
| RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 34 | 72.2% | +0.26% / — | +1.38% / — | target 2R, stop x2 | +2.46% / — | — | — / — / — |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.33% / +2.94% | -0.21% / +3.09% | target 1.5R, stop x2 | +0.32% / +2.72% | +0.08% | +0.60% / +3.01% / +2.72% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.45% / +2.72% | +0.08% | +0.60% / +3.01% / +2.72% |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.45% / +2.72% | +0.08% | +0.60% / +3.01% / +2.72% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.64% / — | +2.14% / — | hold 12h | +2.98% / — | — | — / — / — |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 63 | 68.2% | +1.50% / +2.61% | +0.92% / +1.85% | target 2R, stop x2 | +2.30% / +3.65% | -0.17% | +3.17% / +3.61% / +3.65% |
| SK3. Short: stocks falling, coin turning down | 39 | 68.2% | -0.33% / +3.62% | -0.93% / +2.95% | target 2R, 12h | +0.68% / +0.91% | -0.22% | +0.91% / -0.22% / +1.52% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 67.5% | +1.38% / +2.52% | +1.72% / +2.53% | target 2R, stop x2 | +2.10% / +3.65% | +0.05% | +3.12% / +3.42% / +3.65% |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 67.5% | +1.38% / +2.52% | +1.72% / +2.51% | target 2R, stop x2 | +2.10% / +3.62% | +0.05% | +3.10% / +3.40% / +3.62% |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 64 | 67.4% | +0.52% / +2.06% | +0.63% / +3.57% | target 1R, stop x2 | +1.54% / +3.21% | +0.99% | +2.74% / +3.46% / +3.21% |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | 66.7% | +1.38% / +1.87% | +1.77% / +2.48% | target 3R | +2.13% / +3.20% | -0.08% | +3.20% / +3.29% / +4.20% |
| S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m ·  | 29 | 66.7% | +0.53% / +3.90% | +0.77% / +2.55% | target 2R, stop x1.5 | +2.29% / +4.01% | +0.08% | +3.69% / +4.01% / +3.86% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | 66.1% | +0.92% / +2.61% | +0.73% / +1.85% | target 3R | +1.02% / +3.17% | -0.17% | +3.17% / +3.61% / +3.65% |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | 65.4% | +4.56% / +3.39% | +2.21% / +2.06% | hold 24h | +4.22% / +1.64% | -0.29% | +1.64% / +2.41% / +0.11% |
| N121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 72 | 65.3% | +0.59% / +2.35% | +0.17% / +1.54% | target 1.5R, stop x1.5 | +1.46% / +2.93% | -0.49% | +3.48% / +2.93% / +4.65% |
| N121011. Short: early signs of a drop: S&P 500 over the last hour (ma | 98 | 65.2% | +0.50% / +2.35% | +0.28% / +1.54% | target 1.5R, stop x1.5 | +0.90% / +2.93% | -0.49% | +3.48% / +2.93% / +4.65% |
| A. Current bot | 202 | 45.6% | +0.35% / -2.40% | -0.28% / -2.02% | hold 12h, stop x2 | -0.10% / -2.31% | -1.20% | -2.43% / -2.30% / -2.31% |
| Z. Random entries, quick exits (control) | 1185 | 42.7% | +0.18% / -0.92% | -0.42% / -0.66% | hold 24h, stop x2 | -0.37% / -1.36% | -0.64% | -0.64% / -0.89% / -1.36% |
| Y. Random entries (control) | 348 | 42.5% | +0.40% / -0.99% | -0.35% / -1.26% | hold 24h, stop x1.5 | -0.10% / -1.52% | -0.56% | -1.44% / -1.52% / -1.35% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 53 | +6.27% | +2.82% | 46.2% | 22.6% | 9.4% | 18.8% | 22.8 |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 53 | +6.27% | +2.81% | 46.0% | 22.6% | 9.4% | 18.8% | 22.8 |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 53 | +6.56% | +2.89% | 45.2% | 18.9% | 9.4% | 16.1% | 22.2 |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 41 | +7.13% | +3.24% | 46.8% | 19.5% | 12.2% | 13.6% | 24.1 |
| W121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 62 | +6.10% | +2.31% | 38.2% | 24.2% | 12.9% | 12.5% | 19.7 |
| R121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 40 | +7.45% | +3.07% | 41.2% | 17.5% | 15.0% | 22.7% | 31.0 |
| R121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +5.72% | +2.55% | 44.6% | 9.1% | 6.8% | 19.2% | 20.5 |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 79 | +4.70% | +1.92% | 43.0% | 6.3% | 3.8% | 8.7% | 15.0 |
| N121008. Short: early signs of a drop: S&P 500 over the last hour (ma | 76 | +4.76% | +1.93% | 42.8% | 6.6% | 3.9% | 11.1% | 16.0 |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 74 | +5.82% | +2.00% | 35.2% | 21.6% | 9.5% | 17.5% | 20.7 |
| N121009. Short: early signs of a drop: S&P 500 over the last hour (ma | 74 | +5.73% | +1.99% | 35.7% | 20.3% | 8.1% | 17.5% | 20.2 |
| N121012. Short: early signs of a drop: S&P 500 over the last hour (ma | 59 | +6.70% | +2.21% | 34.0% | 22.0% | 15.3% | 14.8% | 20.7 |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 61 | +4.50% | +1.87% | 43.0% | 13.1% | 4.9% | 12.5% | 16.8 |
| N121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 80 | +4.56% | +1.71% | 39.6% | 7.5% | 5.0% | 15.2% | 11.6 |
| N121010. Short: early signs of a drop: S&P 500 over the last hour (ma | 74 | +6.03% | +2.02% | 34.3% | 18.9% | 9.5% | 15.4% | 20.7 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 83 | +4.43% | +1.61% | 37.4% | 10.8% | 3.6% | 11.8% | 15.0 |
| MD1. Contest rules, up market only | 65 | +5.86% | +1.38% | 24.0% | 10.8% | 3.1% | 7.1% | 6.7 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 55 | +6.98% | +2.09% | 29.9% | 25.5% | 21.8% | 24.0% | 19.7 |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 35 | +9.77% | +3.22% | 35.4% | 22.9% | 2.9% | 5.3% | 7.6 |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | +6.45% | +3.86% | 59.9% | 8.8% | 2.9% | 0.0% | 31.2 |
| Y. Random entries (control) | 345 | +3.19% | -0.41% | -8.5% | 11.3% | 2.9% | 8.4% | 6.6 |
| Z. Random entries, quick exits (control) | 1183 | +1.49% | -0.19% | -5.3% | 0.8% | 0.0% | 0.6% | 1.8 |
| A. Current bot | 201 | +4.10% | -0.30% | 0.1% | 16.9% | 5.0% | 12.1% | 4.2 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (23); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R121004. Short: early signs of a drop: S&P 500 over the last hou | 4.28 | 11.79 | 2.37 | 0.807 | -0.3 | 5.79% | 30.8% | 53.8% | -2.8% | -2.44% | 9.3 days |
| N121001. Short: early signs of a drop: S&P 500 over the last hou | 4.21 | 11.11 | 2.52 | 0.791 | -0.37 | 6.8% | 33.0% | 61.5% | -2.25% | -1.65% | 14.1 days |
| N121004. Short: early signs of a drop: S&P 500 over the last hou | 4.19 | 10.57 | 2.35 | 0.787 | -0.36 | 6.39% | 36.3% | 53.8% | -3.09% | -3.06% | 11.0 days |
| N121002. Short: early signs of a drop: S&P 500 over the last hou | 4.01 | 9.81 | 2.33 | 0.748 | -0.37 | 6.56% | 34.1% | 53.8% | -3.31% | -1.83% | 14.1 days |
| R121003. Short: early signs of a drop: S&P 500 over the last hou | 3.84 | 8.9 | 2.14 | 0.707 | -0.34 | 5.54% | 33.0% | 46.2% | -3.08% | -4.39% | 24.3 days |
| W121006. Short: early signs of a drop: S&P 500 over the last hou | 3.59 | 7.67 | 2.27 | 0.651 | -0.37 | 5.18% | 41.8% | 53.8% | -3.9% | -5.59% | 21.9 days |
| N121008. Short: early signs of a drop: S&P 500 over the last hou | 3.58 | 7.32 | 2.47 | 0.642 | -0.29 | 5.38% | 46.2% | 69.2% | -3.78% | -7.78% | 22.3 days |
| N121005. Short: early signs of a drop: S&P 500 over the last hou | 3.32 | 6.75 | 2.34 | 0.588 | -0.3 | 4.59% | 45.1% | 69.2% | -3.78% | -7.92% | 22.1 days |
| N121012. Short: early signs of a drop: S&P 500 over the last hou | 3.11 | 6.35 | 1.72 | 0.543 | -0.38 | 4.01% | 45.1% | 69.2% | -3.78% | -9.97% | 28.1 days |
| N121009. Short: early signs of a drop: S&P 500 over the last hou | 3.01 | 6.17 | 1.97 | 0.521 | -0.39 | 3.89% | 41.8% | 76.9% | -3.78% | -9.94% | 42.4 days |
| N121010. Short: early signs of a drop: S&P 500 over the last hou | 2.78 | 5.52 | 1.79 | 0.47 | -0.39 | 3.26% | 42.9% | 69.2% | -3.78% | -10.28% | 42.5 days |
| N121011. Short: early signs of a drop: S&P 500 over the last hou | 2.09 | 4.09 | 1.57 | 0.328 | -0.34 | 1.23% | 36.3% | 53.8% | -3.78% | -5.26% | 36.9 days |
| N121003. Short: early signs of a drop: S&P 500 over the last hou | 1.98 | 4.32 | 1.47 | 0.3 | -0.33 | 0.75% | 24.2% | 38.5% | -2.8% | -2.97% | 33.4 days |
| N121006. Short: early signs of a drop: S&P 500 over the last hou | 1.58 | 2.77 | 1.18 | 0.243 | -0.34 | -0.02% | 44.0% | 53.8% | -3.78% | -10.69% | 58.7 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.21 | 11.15 | 2.52 | 0.146 | -0.37 | 6.81% | 33.0% | 61.5% | -2.25% | -1.65% | 14.1 days |
| N120912. Short: early signs of a drop: S&P 500 over the last hou | 3.81 | 7.78 | 2.57 | 0.125 | -0.29 | 6.0% | 47.3% | 69.2% | -3.78% | -7.78% | 22.1 days |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.67 | 7.91 | 1.93 | 0.11 | 0.13 | 9.3% | 31.9% | 53.8% | -3.56% | -2.74% | 23.7 days |
| R121005. Short: early signs of a drop: S&P 500 over the last hou | 3.76 | 8.53 | 2.39 | 0.104 | -0.27 | 4.95% | 35.2% | 46.2% | -2.5% | -3.35% | 16.9 days |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average | 3.23 | 5.48 | 2.1 | 0.101 | -0.13 | 3.75% | 24.2% | 53.8% | -5.23% | 0.0% | 11.4 days |
| W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear g | 3.47 | 7.78 | 1.7 | 0.087 | 0.11 | 8.67% | 30.8% | 53.8% | -3.07% | -2.76% | 23.7 days |
| Y. Random entries (control) | -4.12 | -4.83 | -3.33 | 0.0 | 0.49 | -7.23% | 42.9% | 7.7% | -6.84% | -11.96% | 76.3 days |
| Z. Random entries, quick exits (control) | -8.82 | -9.22 | -9.1 | 0.0 | 0.27 | -19.63% | 17.6% | 7.7% | -7.09% | -10.05% | 76.4 days |
| A. Current bot | -1.98 | -3.12 | -2.22 | 0.0 | 0.29 | -3.66% | 34.1% | 15.4% | -6.69% | -8.17% | 73.1 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| R121001 | +42.6% | 100% of 4 | yes | stop x0.75: +42.4% |
| N120912 | +34.4% | 100% of 3 | yes | time limit x2: +32.2% |
| X121001 | +31.4% | 100% of 4 | yes | stop x0.75: +31.3% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| R121003 | N120804 | market: down or chop | $+2155.90 / $+2284.22 | no |
| R121004 | N120816 | market: down or chop | $+1098.25 / $+902.58 | yes |
