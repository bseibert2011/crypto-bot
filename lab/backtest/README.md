# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-11 to 2026-12-10) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 66 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14182.60 | +41.8% | 52 | 0.58 | 59.6% | 2.24 | -9.2% | 4.67% | 35.5% | — | — | — / — / — | 99.2% (+14%) | active |
| 2 | N121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x0.75 | 5 min | $14164.09 | +41.6% | 52 | 0.58 | 59.6% | 2.24 | -9.2% | 4.67% | 35.32% | — | — | — / — / — | 99.2% (+14%) | retired |
| 3 | N121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: stop x1.5 | 5 min | $14075.06 | +40.8% | 52 | 0.58 | 57.7% | 2.12 | -8.5% | 4.68% | 34.46% | — | — | — / — / — | 98.7% (+12%) | retired |
| 4 | N121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x2 | 5 min | $13922.27 | +39.2% | 41 | 0.46 | 53.7% | 2.27 | -9.4% | -3.42% | 44.15% | — | — | — / — / — | 98.4% (+11%) | retired |
| 5 | R121003. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · down/chop market only | 5 min | $13376.32 | +33.8% | 44 | 0.49 | 59.1% | 2.19 | -6.4% | 1.0% | 32.44% | — | — | — / — / — | 98.6% (+9%) | retired |
| 6 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12976.61 | +29.8% | 81 | 0.9 | 56.8% | 1.59 | -18.3% | -4.52% | 35.91% | — | — | — / — / — | 98.8% (+14%) | active |
| 7 | R121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · down/chop market only | 5 min | $12890.06 | +28.9% | 60 | 0.67 | 65.0% | 1.87 | -7.0% | 0.05% | 28.83% | — | — | — / — / — | 99.4% (+9%) | active |
| 8 | N121008. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $12847.97 | +28.5% | 80 | 0.89 | 57.5% | 1.56 | -18.3% | -6.0% | 36.68% | — | — | — / — / — | 98.0% (+9%) | retired |
| 9 | N121013. Contest rules, up market only · sweep: stop x0.75 | 15 min | $12823.22 | +28.2% | 65 | 0.72 | 43.1% | 1.64 | -11.8% | 28.23% | 0.0% | 40.0% | 36.9% | 27.7% / 10.8% / 23.1% | 91.7% (-5%) | retired |
| 10 | MD1. Contest rules, up market only | 15 min | $12789.18 | +27.9% | 65 | 0.72 | 43.1% | 1.63 | -11.8% | 27.89% | 0.0% | 40.0% | 36.9% | 27.7% / 10.8% / 23.1% | 91.2% (-5%) | active |
| 11 | N121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12560.44 | +25.6% | 82 | 0.91 | 56.1% | 1.51 | -18.4% | -4.95% | 32.14% | — | — | — / — / — | 97.7% (+8%) | retired |
| 12 | N121014. Contest rules, up market only · sweep: stop x1.5 | 15 min | $12492.85 | +24.9% | 61 | 0.68 | 47.5% | 1.64 | -9.8% | 24.93% | 0.0% | 39.3% | 31.1% | 29.5% / 4.9% / 21.3% | 87.1% (-9%) | retired |
| 13 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12462.71 | +24.6% | 66 | 0.73 | 51.5% | 1.54 | -19.1% | -7.1% | 34.16% | — | — | — / — / — | 94.5% (-1%) | active |
| 14 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12436.50 | +24.4% | 35 | 0.39 | 54.3% | 2.27 | -4.9% | 15.89% | 7.32% | 40.0% | 42.9% | 45.7% / 22.9% / 20.0% | 98.0% (+5%) | active |
| 15 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $12426.97 | +24.3% | 77 | 0.86 | 50.6% | 1.46 | -20.4% | -6.71% | 33.2% | — | — | — / — / — | 94.0% (-2%) | active |
| 16 | N121016. Contest rules, up market only · sweep: time limit x2 | 15 min | $12422.83 | +24.2% | 53 | 0.59 | 45.3% | 1.61 | -11.4% | 24.23% | 0.0% | 37.7% | 35.8% | 35.8% / 9.4% / 22.6% | 85.9% (-9%) | retired |
| 17 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12400.39 | +24.0% | 34 | 0.38 | 73.5% | 5.91 | -4.8% | 2.27% | 21.25% | — | — | — / — / — | 100.0% (+13%) | active |
| 18 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12271.93 | +22.7% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.65% | 7.03% | 42.4% | 39.4% | 45.5% / 21.2% / 21.2% | 95.6% (+2%) | active |
| 19 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12105.84 | +21.1% | 86 | 0.96 | 58.1% | 1.43 | -18.4% | -4.03% | 26.14% | — | — | — / — / — | 96.8% (+2%) | active |
| 20 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $12023.02 | +20.2% | 58 | 0.64 | 43.1% | 1.45 | -21.4% | -14.86% | 41.22% | — | — | — / — / — | 89.7% (-6%) | active |
| 21 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11970.91 | +19.7% | 89 | 0.99 | 40.4% | 1.25 | -19.6% | 37.99% | -13.25% | 35.6% | 46.0% | 41.6% / 33.7% / 15.7% | 60.2% (-31%) | active |
| 22 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11970.68 | +19.7% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 12.09% | 6.8% | 40.7% | 44.4% | 60.7% / 21.4% / 10.7% | 94.5% (-1%) | active |
| 23 | N121009. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $11953.53 | +19.5% | 66 | 0.73 | 42.4% | 1.42 | -11.3% | 19.54% | 0.0% | 39.4% | 39.4% | 27.3% / 9.1% / 27.3% | 83.2% (-13%) | retired |
| 24 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11926.86 | +19.3% | 62 | 0.69 | 50.0% | 1.65 | -5.1% | 17.77% | 1.27% | 41.7% | 41.7% | 45.2% / 27.4% / 17.7% | 88.8% (-6%) | active |
| 25 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11926.06 | +19.3% | 55 | 0.61 | 40.0% | 1.58 | -5.4% | 18.19% | 0.9% | 47.2% | 32.1% | 49.1% / 25.5% / 16.4% | 88.5% (-6%) | active |
| 26 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $11923.95 | +19.2% | 97 | 1.08 | 46.4% | 1.3 | -12.8% | -7.55% | 28.98% | — | — | — / — / — | 90.2% (-6%) | active |
| 27 | N121011. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $11919.95 | +19.2% | 72 | 0.8 | 47.2% | 1.42 | -8.5% | 19.2% | 0.0% | 43.1% | 36.1% | 31.9% / 15.3% / 18.1% | 86.1% (-10%) | retired |
| 28 | N121003. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only · sweep: time limit x0.5 | 5 min | $11913.58 | +19.1% | 70 | 0.78 | 52.9% | 1.52 | -9.2% | -4.67% | 24.97% | — | — | — / — / — | 92.4% (-2%) | retired |
| 29 | LV2. Short: Triple top · 1-hour chart | 15 min | $11832.71 | +18.3% | 105 | 1.17 | 50.5% | 1.27 | -25.6% | -9.7% | 31.04% | — | — | — / — / — | 93.1% (-4%) | active |
| 30 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11819.06 | +18.2% | 28 | 0.31 | 50.0% | 1.99 | -5.2% | 18.13% | 0.05% | 42.9% | 46.4% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | active |
| 31 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $11815.82 | +18.2% | 74 | 0.82 | 47.3% | 1.31 | -11.3% | 1.71% | 16.18% | — | — | — / — / — | 88.8% (-9%) | active |
| 32 | U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.8% and Bitcoin ETF (IBIT) today -0.4% to +0. · 15m | 15 min | $11798.55 | +18.0% | 12 | 0.13 | 75.0% | 3.55 | -7.6% | 2.27% | 15.36% | — | — | — / — / — | — | new idea (not added) |
| 33 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11752.29 | +17.5% | 80 | 0.89 | 46.2% | 1.36 | -20.1% | -6.01% | 25.04% | — | — | — / — / — | 91.9% (-4%) | active |
| 34 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11643.48 | +16.4% | 105 | 1.17 | 51.4% | 1.3 | -19.4% | -6.26% | 24.22% | — | — | — / — / — | 91.1% (-5%) | active |
| 35 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11633.86 | +16.3% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 16.34% | — | — | — / — / — | 81.5% (-9%) | active |
| 36 | S121024. Breakout 47-candle high, 1.7x volume, limit buys · 5m · up market · 4-hour chart | 5 min | $11582.21 | +15.8% | 26 | 0.29 | 42.3% | 1.58 | -15.8% | 15.82% | 0.0% | 38.5% | 38.5% | 34.6% / 15.4% / 26.9% | 63.2% (-22%) | new idea (not added) |
| 37 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11504.69 | +15.1% | 34 | 0.38 | 52.9% | 1.89 | -6.0% | 16.99% | -1.66% | 41.2% | 47.1% | 52.9% / 23.5% / 11.8% | 92.2% (-2%) | active |
| 38 | N121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11502.79 | +15.0% | 72 | 0.8 | 54.2% | 1.24 | -20.9% | -14.38% | 34.35% | — | — | — / — / — | 79.8% (-14%) | retired |
| 39 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11469.23 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 1.48% | 13.02% | — | — | — / — / — | 90.0% (-6%) | active |
| 40 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11469.23 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 1.48% | 13.02% | — | — | — / — / — | 90.0% (-6%) | active |
| 41 | M. Big breakouts | 5 min | $11465.82 | +14.7% | 47 | 0.52 | 40.4% | 1.36 | -19.1% | 33.57% | -14.16% | 26.7% | 37.8% | 27.7% / 8.5% / 10.6% | 70.4% (-18%) | active |
| 42 | H121001. Contest rules, up market only · Asia, London, US evening only | 15 min | $11464.60 | +14.7% | 58 | 0.64 | 48.3% | 1.41 | -7.3% | 14.65% | 0.0% | 32.8% | 39.7% | 31.0% / 5.2% / 24.1% | 78.5% (-13%) | retired |
| 43 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11432.57 | +14.3% | 34 | 0.38 | 67.6% | 3.25 | -3.9% | -1.04% | 15.53% | — | — | — / — / — | 99.6% (+6%) | active |
| 44 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11408.68 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.21% | 13.84% | — | — | — / — / — | 84.5% (-9%) | active |
| 45 | S121038. Buy the dip, RSI under 27 · 5m · 4-hour chart · breakeven after 1.5R | 5 min | $11392.55 | +13.9% | 43 | 0.48 | 48.8% | 2.24 | -12.1% | 17.55% | -3.08% | 21.4% | 14.3% | 20.9% / 0.0% / 7.0% | 78.1% (-6%) | new idea (not added) |
| 46 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11322.45 | +13.2% | 58 | 0.64 | 43.1% | 1.44 | -7.2% | 17.45% | -3.59% | 42.1% | 45.6% | 48.3% / 22.4% / 15.5% | 82.2% (-8%) | active |
| 47 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11279.23 | +12.8% | 49 | 0.54 | 38.8% | 1.35 | -7.4% | 18.13% | -4.52% | 35.4% | 47.9% | 59.2% / 22.4% / 8.2% | 78.1% (-12%) | active |
| 48 | N121015. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $11276.04 | +12.8% | 93 | 1.03 | 43.0% | 1.3 | -11.8% | 12.76% | 0.0% | 37.6% | 32.3% | 26.9% / 7.5% / 22.6% | 72.1% (-16%) | retired |
| 49 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11251.59 | +12.5% | 58 | 0.64 | 43.1% | 1.43 | -6.9% | 16.99% | -3.83% | 36.8% | 47.4% | 48.3% / 20.7% / 15.5% | 81.4% (-9%) | active |
| 50 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11216.73 | +12.2% | 41 | 0.46 | 43.9% | 1.33 | -11.3% | 0.0% | 12.17% | — | — | — / — / — | 81.3% (-10%) | active |
| 51 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11185.68 | +11.9% | 29 | 0.32 | 51.7% | 1.68 | -6.2% | 12.82% | -0.86% | 37.9% | 34.5% | 55.2% / 24.1% / 10.3% | 86.9% (-6%) | active |
| 52 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $11173.20 | +11.7% | 71 | 0.79 | 39.4% | 1.25 | -21.2% | -7.73% | 21.1% | — | — | — / — / — | 83.5% (-10%) | active |
| 53 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11153.69 | +11.5% | 28 | 0.31 | 50.0% | 1.36 | -12.4% | -8.75% | 22.23% | — | — | — / — / — | 80.2% (-13%) | active |
| 54 | S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 15 min | $11101.45 | +11.0% | 17 | 0.19 | 41.2% | 1.18 | -22.2% | 9.54% | 1.35% | 23.5% | 29.4% | 15.8% / 0.0% / 26.3% | — | new idea (not added) |
| 55 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11076.13 | +10.8% | 37 | 0.41 | 45.9% | 1.32 | -12.5% | -2.13% | 13.17% | — | — | — / — / — | 82.1% (-11%) | active |
| 56 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11058.49 | +10.6% | 71 | 0.79 | 39.4% | 1.22 | -21.6% | -8.73% | 21.16% | — | — | — / — / — | 81.2% (-12%) | active |
| 57 | RS121006. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · only in up / chop markets | 15 min | $11040.94 | +10.4% | 36 | 0.4 | 50.0% | 1.46 | -10.9% | 1.71% | 8.56% | — | — | — / — / — | 89.4% (-5%) | active |
| 58 | S121028. Daily trend: new 20-day high · 5m | 5 min | $10971.13 | +9.7% | 14 | 0.16 | 28.6% | 1.39 | -21.6% | 9.71% | 0.0% | 14.3% | 35.7% | 35.7% / 0.0% / 21.4% | — | new idea (not added) |
| 59 | S120823. Bounce after a 7% drop · 5m | 5 min | $10938.73 | +9.4% | 25 | 0.28 | 52.0% | 1.43 | -12.6% | 20.7% | -9.37% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.6% (-16%) | active |
| 60 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10906.68 | +9.1% | 25 | 0.28 | 40.0% | 1.58 | -13.7% | 2.31% | 6.6% | 20.0% | 32.0% | 8.0% / 0.0% / 44.0% | 77.7% (-9%) | active |
| 61 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.38 | +8.3% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 62 | SK3. Short: stocks falling, coin turning down | 5 min | $10763.25 | +7.6% | 37 | 0.41 | 43.2% | 1.43 | -12.0% | -5.04% | 13.34% | — | — | — / — / — | 83.2% (-7%) | active |
| 63 | Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10749.26 | +7.5% | 23 | 0.26 | 52.2% | 1.46 | -9.9% | -2.77% | 10.55% | — | — | — / — / — | 73.8% (-8%) | new idea (not added) |
| 64 | N121012. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $10744.51 | +7.5% | 68 | 0.76 | 45.6% | 1.16 | -8.5% | 7.45% | 0.0% | 42.6% | 33.8% | 25.0% / 14.7% / 30.9% | 57.6% (-21%) | retired |
| 65 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10738.85 | +7.4% | 52 | 0.58 | 42.3% | 1.23 | -8.5% | 13.36% | -5.27% | 41.2% | 37.3% | 50.0% / 19.2% / 15.4% | 64.2% (-17%) | active |
| 66 | Q. Momentum burst | 5 min | $10706.54 | +7.1% | 302 | 3.36 | 44.0% | 1.06 | -22.9% | 16.32% | -7.96% | 38.3% | 40.3% | 34.2% / 6.6% / 38.2% | 47.9% (-41%) | active |
| 67 | S121019. Breakout 8-candle high, 2.9x volume, Bitcoin-up only, limit buys · 5m · up market · 1-hour chart | 5 min | $10636.80 | +6.4% | 36 | 0.4 | 38.9% | 1.27 | -10.7% | 6.37% | 0.0% | 33.3% | 25.0% | 16.7% / 0.0% / 41.7% | 60.1% (-16%) | new idea (not added) |
| 68 | S121013. Flush bounce: -23% in 3 days · 5m | 5 min | $10624.37 | +6.2% | 2 | 0.02 | 50.0% | 1.42 | -4.8% | 0.0% | 6.24% | 100.0% | 0.0% | 50.0% / 0.0% / 25.0% | — | new idea (not added) |
| 69 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10592.65 | +5.9% | 49 | 0.54 | 38.8% | 1.21 | -13.3% | 15.3% | -8.13% | 50.0% | 41.7% | 36.7% / 14.3% / 26.5% | 62.0% (-15%) | active |
| 70 | S121022. Short: Daily trend: new 20-day high, Bitcoin-up only · 15m | 15 min | $10588.29 | +5.9% | 12 | 0.13 | 50.0% | 1.71 | -4.8% | -3.41% | 9.62% | — | — | — / — / — | — | new idea (not added) |
| 71 | Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10528.53 | +5.3% | 42 | 0.47 | 59.5% | 1.24 | -5.9% | 4.85% | 0.42% | — | — | — / — / — | 74.0% (-9%) | new idea (not added) |
| 72 | D. Looser breakout | 15 min | $10526.58 | +5.3% | 181 | 2.01 | 42.0% | 1.06 | -30.9% | 22.75% | -14.25% | 31.8% | 40.2% | 31.9% / 4.4% / 19.2% | 37.3% (-40%) | active |
| 73 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10524.17 | +5.2% | 148 | 1.64 | 39.9% | 1.06 | -29.4% | 31.91% | -20.22% | 40.4% | 37.7% | 35.3% / 3.3% / 26.0% | 29.4% (-43%) | active |
| 74 | LA. Contest bot rules, limit buys | 15 min | $10520.78 | +5.2% | 157 | 1.74 | 36.3% | 1.06 | -31.4% | 38.84% | -24.22% | 33.1% | 39.6% | 27.8% / 3.8% / 22.8% | 28.6% (-43%) | active |
| 75 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10365.88 | +3.7% | 33 | 0.37 | 33.3% | 1.17 | -14.4% | 10.98% | -6.6% | 18.2% | 51.5% | 39.4% / 36.4% / 12.1% | 54.7% (-17%) | active |
| 76 | K. Current entries, wide exits | 15 min | $10341.90 | +3.4% | 122 | 1.36 | 36.9% | 1.04 | -32.2% | 32.99% | -22.23% | 27.0% | 39.3% | 27.4% / 1.6% / 26.6% | 32.6% (-43%) | active |
| 77 | E. Looser breakout, every 5 min | 5 min | $10281.19 | +2.8% | 189 | 2.1 | 39.2% | 1.03 | -31.5% | 25.56% | -18.12% | 35.6% | 34.6% | 29.8% / 5.8% / 20.4% | 30.1% (-42%) | active |
| 78 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10273.30 | +2.7% | 35 | 0.39 | 62.9% | 2.0 | -2.4% | -1.29% | 4.07% | — | — | — / — / — | 94.7% (-0%) | active |
| 79 | L. Current bot, only when Bitcoin is trending up | 15 min | $10252.22 | +2.5% | 73 | 0.81 | 37.0% | 1.05 | -26.9% | 18.41% | -13.42% | 26.8% | 45.1% | 26.0% / 9.6% / 24.7% | 36.4% (-30%) | active |
| 80 | LV7. Resistance break (3+ touches) · 1-hour chart | 15 min | $10248.80 | +2.5% | 91 | 1.01 | 29.7% | 1.04 | -24.9% | 22.09% | -16.06% | 33.7% | 39.3% | 36.3% / 7.7% / 26.4% | 35.6% (-33%) | active |
| 81 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10189.40 | +1.9% | 43 | 0.48 | 39.5% | 1.05 | -12.0% | 3.0% | -1.08% | — | — | — / — / — | 56.3% (-22%) | active |
| 82 | MD2. Short: contest rules upside down, down market only | 15 min | $10089.62 | +0.9% | 80 | 0.89 | 47.5% | 1.01 | -12.5% | 0.0% | 0.9% | — | — | — / — / — | 54.2% (-18%) | active |
| 83 | S120731. Bounce after a 8% drop · 5m | 5 min | $10066.04 | +0.7% | 35 | 0.39 | 42.9% | 1.02 | -11.5% | 3.32% | -2.58% | 42.9% | 45.7% | 34.3% / 34.3% / 25.7% | 45.8% (-20%) | active |
| 84 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.65 | +0.6% | 6 | 0.07 | 66.7% | 2.59 | -0.7% | 0.58% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 85 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10028.03 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 86 | TD1. Daily trend: new 20-day high | 15 min | $10018.23 | +0.2% | 18 | 0.2 | 33.3% | 1.01 | -18.9% | 0.18% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 87 | I. Volume spike | 5 min | $10011.78 | +0.1% | 60 | 0.67 | 40.0% | 1.0 | -11.8% | 9.39% | -8.48% | 40.7% | 45.8% | 41.7% / 43.3% / 5.0% | 35.2% (-30%) | retired |
| 88 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.32 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 89 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 90 | SC. Short: volume dump | 5 min | $9982.15 | -0.2% | 118 | 1.31 | 45.8% | 0.98 | -12.2% | -4.84% | 4.9% | — | — | — / — / — | 52.3% (-23%) | active |
| 91 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.46 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | — | — | — / — / — | — | active |
| 92 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9873.15 | -1.3% | 109 | 1.21 | 49.5% | 0.96 | -9.8% | -4.56% | 3.45% | — | — | — / — / — | 49.8% (-16%) | active |
| 93 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9842.29 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | — | — | — / — / — | — | active |
| 94 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.15 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.49% | 0.84% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 95 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9549.52 | -4.5% | 121 | 1.34 | 46.3% | 0.88 | -15.1% | -9.34% | 5.33% | — | — | — / — / — | 42.6% (-18%) | active |
| 96 | RS121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · only in up markets | 5 min | $9345.34 | -6.5% | 23 | 0.26 | 34.8% | 0.69 | -19.1% | -6.55% | 0.0% | — | — | — / — / — | 24.7% (-20%) | active |
| 97 | LV10. Short: Breakdown retest (2+ touches) · 1-hour chart | 15 min | $9260.68 | -7.4% | 114 | 1.27 | 41.2% | 0.89 | -22.7% | -15.18% | 9.18% | — | — | — / — / — | 40.9% (-32%) | active |
| 98 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9237.37 | -7.6% | 34 | 0.38 | 26.5% | 0.8 | -16.6% | 1.01% | -8.55% | 44.1% | 38.2% | 35.3% / 35.3% / 23.5% | 32.7% (-30%) | active |
| 99 | LV8. Short: Support break (down) (3+ touches) · 1-hour chart | 15 min | $9172.95 | -8.3% | 88 | 0.98 | 36.4% | 0.82 | -19.5% | -10.43% | 2.41% | — | — | — / — / — | 31.3% (-27%) | active |
| 100 | LV5. Triple-bottom neckline break · 1-hour chart | 15 min | $8873.92 | -11.3% | 89 | 0.99 | 33.7% | 0.83 | -30.0% | 14.56% | -22.54% | 35.6% | 40.2% | 33.0% / 4.4% / 30.8% | 12.6% (-42%) | active |
| 101 | LV6. Short: Triple-top neckline break (down) · 1-hour chart | 15 min | $8791.50 | -12.1% | 97 | 1.08 | 39.2% | 0.78 | -24.1% | -17.61% | 6.7% | — | — | — / — / — | 23.0% (-34%) | active |
| 102 | SR. Short: random entries (control) | 5 min | $8703.42 | -13.0% | 327 | 3.63 | 49.5% | 0.87 | -31.0% | -24.52% | 15.31% | — | — | — / — / — | 48.2% (-33%) | active |
| 103 | LV4. Short: Double top · 4-hour chart | 15 min | $8566.35 | -14.3% | 64 | 0.71 | 48.4% | 0.74 | -31.9% | -20.98% | 8.41% | — | — | — / — / — | 20.8% (-40%) | active |
| 104 | LV3. Double bottom · 4-hour chart | 15 min | $7188.29 | -28.1% | 68 | 0.76 | 32.4% | 0.62 | -36.6% | -6.1% | -23.45% | 11.9% | 34.3% | 7.2% / 0.0% / 14.5% | 2.3% (-56%) | active |
| 105 | L7. Random entries, limit buys (control) | 5 min | $6851.91 | -31.5% | 344 | 3.82 | 40.4% | 0.73 | -46.1% | -6.02% | -27.09% | 27.6% | 35.5% | 21.7% / 0.6% / 30.3% | 0.0% (-71%) | active |
| 106 | LV9. Breakout retest (2+ touches) · 1-hour chart | 15 min | $6527.63 | -34.7% | 115 | 1.28 | 23.5% | 0.62 | -44.4% | -5.88% | -30.65% | 32.7% | 40.7% | 29.3% / 0.9% / 25.9% | 0.0% (-65%) | active |
| 107 | LV1. Triple bottom · 1-hour chart | 15 min | $6114.61 | -38.9% | 123 | 1.37 | 24.4% | 0.55 | -47.7% | -12.96% | -29.75% | 36.1% | 41.0% | 23.2% / 0.8% / 29.6% | 0.1% (-66%) | active |
| 108 | Y. Random entries (control) | 5 min | $6097.88 | -39.0% | 347 | 3.86 | 38.0% | 0.65 | -47.3% | -9.4% | -32.7% | 28.8% | 32.6% | 23.7% / 1.1% / 26.0% | 0.0% (-71%) | active |
| 109 | Z. Random entries, quick exits (control) | 5 min | $4737.64 | -52.6% | 1178 | 13.09 | 26.1% | 0.59 | -52.7% | -32.95% | -29.34% | 25.6% | 30.6% | 17.9% / 0.5% / 21.0% | 0.0% (-90%) | active |
| 110 | A. Current bot | 15 min | $381.66 | -23.7% | 201 | 2.23 | 32.8% | 0.81 | -43.4% | 2.57% | -25.58% | 34.5% | 38.1% | 27.7% / 6.9% / 24.3% | 1.1% (-68%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.73% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 24 | 45.8% | +7.47% | +7.02% | +0.11% / +7.32% | 79.2% | 6.55 | +3.66% | +8.3% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 50 | 50.0% | +5.50% | +5.09% | +0.84% / +6.02% | 60.0% | 3.46 | +1.65% | +9.1% | wins raw and in its run |
| S121013. Flush bounce: -23% in 3 days · 5m | 3 | 66.7% | +4.34% | +3.86% | — / +3.86% | 66.7% | 2.86 | +1.50% | +6.2% | beats random, not enough to win |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.08% | +2.10% / +4.65% | 73.5% | 6.42 | +3.08% | +24.0% | wins raw and in its run |
| S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 48 | 35.4% | +3.22% | +2.80% | +3.69% / +2.65% | 50.0% | 1.69 | +1.96% | +11.0% | wins raw and in its run |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 342 | 12.0% | +3.17% | +2.72% | +1.97% / +3.55% | 56.1% | 2.47 | +2.40% | +39.2% | wins raw and in its run |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 419 | 12.4% | +2.42% | +1.97% | +0.81% / +3.28% | 56.3% | 2.19 | +2.12% | +40.8% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 422 | 12.3% | +2.33% | +1.89% | +0.80% / +3.11% | 56.2% | 2.15 | +2.11% | +41.8% | wins raw and in its run |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 422 | 12.3% | +2.33% | +1.88% | +0.79% / +3.09% | 56.2% | 2.15 | +2.10% | +41.6% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.87% | +1.16% / +3.01% | 67.6% | 3.27 | +1.89% | +14.3% | wins raw and in its run |
| R121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 321 | 13.7% | +2.22% | +1.77% | +1.54% / +1.95% | 57.9% | 2.03 | +1.88% | +33.8% | wins raw and in its run |
| LV4. Short: Double top · 4-hour chart | 266 | 24.1% | +2.07% | +1.59% | +1.13% / +2.69% | 59.0% | 1.69 | -0.60% | -14.3% | **hidden winner** |
| N121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 512 | 13.7% | +1.88% | +1.45% | +0.36% / +2.63% | 55.1% | 2.08 | +0.89% | +19.1% | wins raw and in its run |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 483 | 12.4% | +1.84% | +1.41% | +0.96% / +1.89% | 62.3% | 1.98 | +1.36% | +28.9% | wins raw and in its run |
| W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 142 | 73.9% | +1.67% | +1.27% | +0.66% / +2.98% | 57.0% | 1.67 | +0.76% | +16.4% | wins raw and in its run |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average unde | 125 | 9.6% | +1.75% | +1.25% | +2.72% / +0.20% | 54.4% | 1.42 | +3.50% | +18.0% | wins raw and in its run |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 51 | 66.7% | +1.57% | +1.19% | -0.66% / +3.28% | 35.3% | 1.37 | -0.46% | -7.6% | **hidden winner** |
| Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 252 | 9.1% | +1.62% | +1.19% | +0.69% / +2.88% | 57.5% | 1.93 | +0.65% | +7.5% | wins raw and in its run |
| N121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 606 | 11.9% | +1.60% | +1.14% | +0.42% / +2.84% | 57.4% | 1.55 | +0.69% | +15.0% | wins raw and in its run |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 88 | 33.0% | +1.50% | +1.11% | +1.11% / — | 39.8% | 1.54 | +1.57% | +11.9% | beats random, not enough to win |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 456 | 12.7% | +1.57% | +1.10% | +0.05% / +3.03% | 46.1% | 1.51 | +1.13% | +20.2% | wins raw and in its run |
| N121008. Short: early signs of a drop: S&P 500 over the last hour (ma | 641 | 12.5% | +1.53% | +1.08% | +0.51% / +2.25% | 58.5% | 1.56 | +1.24% | +28.5% | wins raw and in its run |
| TD1. Daily trend: new 20-day high | 44 | 40.9% | +1.44% | +1.04% | +1.04% / — | 38.6% | 1.26 | +0.47% | +0.2% | beats random, not enough to win |
| N121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 675 | 12.1% | +1.42% | +0.97% | +0.46% / +2.08% | 57.6% | 1.54 | +1.11% | +25.6% | wins raw and in its run |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 667 | 12.1% | +1.40% | +0.96% | +0.45% / +2.07% | 57.3% | 1.51 | +1.29% | +29.8% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3500 | 33.7% | -0.09% | -0.50% | -0.41% / -0.66% | 28.4% | 0.52 | -0.50% | -52.6% | beats random, not enough to win |
| Y. Random entries (control) | 1745 | 19.9% | -0.31% | -0.73% | -0.47% / -1.20% | 38.0% | 0.62 | -0.71% | -39.0% | no better than random |
| A. Current bot | 1424 | 14.1% | -0.46% | -1.16% | -0.91% / -1.86% | 31.2% | 0.5 | -0.80% | -23.7% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.0%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +1.15% / +3.76% | +2.10% / +4.67% | target 2R | +2.44% / +3.61% | +1.32% | +3.61% / +4.21% / +3.66% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.18% / +3.03% | target 2R, stop x2 | +2.47% / +4.26% | +1.32% | +3.48% / +5.03% / +4.26% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.06% / +0.85% | target 2R, stop x2 | +2.58% / +3.75% | +1.32% | +1.92% / +4.46% / +3.75% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.33% / +2.94% | -0.20% / +3.09% | target 1.5R, stop x2 | +0.32% / +2.72% | +0.08% | +0.60% / +3.02% / +2.72% |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.46% / +2.72% | +0.08% | +0.60% / +3.02% / +2.72% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.46% / +2.72% | +0.08% | +0.60% / +3.02% / +2.72% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.64% / — | +2.14% / — | hold 12h | +2.98% / — | — | — / — / — |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 62 | 68.9% | +1.51% / +2.51% | +1.06% / +1.68% | target 2R, stop x2 | +2.13% / +3.62% | -0.23% | +2.95% / +3.58% / +3.62% |
| SK3. Short: stocks falling, coin turning down | 39 | 68.2% | -0.33% / +3.71% | -0.93% / +3.03% | target 2R, 12h | +0.69% / +1.01% | -0.20% | +1.01% / -0.20% / +1.56% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | 67.5% | +1.38% / +2.61% | +1.72% / +2.60% | target 2R, stop x2 | +2.10% / +3.71% | +0.06% | +3.17% / +3.48% / +3.71% |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | 67.5% | +1.38% / +2.61% | +1.72% / +2.58% | target 2R, stop x2 | +2.10% / +3.68% | +0.06% | +3.14% / +3.45% / +3.68% |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | 66.7% | +1.38% / +1.93% | +1.77% / +2.55% | target 3R | +2.14% / +3.25% | -0.08% | +3.25% / +3.34% / +4.29% |
| S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m ·  | 29 | 66.7% | +0.53% / +3.90% | +0.77% / +2.55% | target 2R, stop x1.5 | +2.30% / +4.01% | +0.08% | +3.69% / +4.01% / +3.86% |
| N121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 71 | 66.0% | +0.73% / +2.39% | +0.31% / +1.55% | target 1.5R, stop x1.5 | +1.43% / +2.98% | -0.51% | +3.50% / +2.98% / +4.71% |
| Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 42 | 65.5% | +0.94% / +2.33% | +0.54% / +0.06% | target 2R | +1.40% / +1.63% | -0.38% | +1.63% / +1.57% / +2.53% |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | 65.4% | +4.56% / +3.39% | +2.21% / +2.06% | hold 24h | +4.22% / +1.64% | -0.29% | +1.64% / +2.41% / +0.12% |
| LV2. Short: Triple top · 1-hour chart | 107 | 64.9% | +0.63% / +1.42% | +0.56% / +1.38% | target 2R, stop x2 | +0.96% / +3.48% | +0.03% | +2.46% / +3.25% / +3.48% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 88 | 64.5% | +0.93% / +2.51% | +0.54% / +1.68% | target 3R, stop x1.5 | +0.90% / +3.58% | -0.23% | +2.95% / +3.58% / +3.62% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 49 | 63.6% | +2.05% / +0.02% | +1.33% / -0.17% | hold 12h | +2.63% / -0.64% | -0.65% | -0.64% / -0.34% / -0.46% |
| Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 25 | 63.6% | +0.03% / +5.21% | -0.18% / +4.57% | target 1R, stop x2 | -0.01% / +4.71% | +0.22% | +4.71% / +2.21% / +4.71% |
| A. Current bot | 202 | 45.6% | +0.35% / -2.37% | -0.28% / -2.02% | hold 12h, stop x2 | -0.10% / -2.31% | -1.20% | -2.41% / -2.30% / -2.31% |
| Z. Random entries, quick exits (control) | 1181 | 42.6% | +0.15% / -0.86% | -0.43% / -0.64% | hold 24h, stop x2 | -0.40% / -1.31% | -0.62% | -0.62% / -0.88% / -1.31% |
| Y. Random entries (control) | 350 | 41.3% | +0.36% / -0.98% | -0.39% / -1.26% | hold 24h, stop x1.5 | -0.12% / -1.51% | -0.55% | -1.44% / -1.51% / -1.34% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +6.33% | +2.85% | 46.2% | 23.1% | 9.6% | 16.1% | 23.4 |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +6.33% | +2.84% | 46.0% | 23.1% | 9.6% | 16.1% | 23.4 |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +6.63% | +2.93% | 45.3% | 19.2% | 9.6% | 13.3% | 22.8 |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 41 | +7.13% | +3.24% | 46.8% | 19.5% | 12.2% | 13.6% | 24.1 |
| R121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 44 | +5.69% | +2.55% | 44.9% | 9.1% | 6.8% | 19.2% | 20.5 |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 81 | +4.66% | +1.81% | 40.8% | 6.2% | 3.7% | 8.7% | 16.0 |
| R121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 60 | +4.56% | +1.86% | 42.3% | 15.0% | 5.0% | 10.3% | 17.5 |
| N121008. Short: early signs of a drop: S&P 500 over the last hour (ma | 80 | +4.71% | +1.77% | 39.6% | 6.2% | 3.8% | 8.7% | 16.0 |
| N121013. Contest rules, up market only · sweep: stop x0.75 | 65 | +5.86% | +1.39% | 24.2% | 10.8% | 3.1% | 7.1% | 6.7 |
| MD1. Contest rules, up market only | 65 | +5.86% | +1.38% | 24.0% | 10.8% | 3.1% | 7.1% | 6.7 |
| N121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.53% | +1.60% | 37.5% | 7.3% | 4.9% | 15.2% | 15.0 |
| N121014. Contest rules, up market only · sweep: stop x1.5 | 61 | +5.69% | +1.33% | 23.8% | 11.5% | 4.9% | 3.4% | 7.6 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 66 | +5.29% | +1.80% | 35.1% | 13.6% | 10.6% | 17.6% | 17.8 |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 35 | +9.77% | +3.22% | 35.4% | 22.9% | 2.9% | 5.3% | 7.6 |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 77 | +5.60% | +1.77% | 34.3% | 20.8% | 9.1% | 15.4% | 18.4 |
| N121016. Contest rules, up market only · sweep: time limit x2 | 53 | +6.37% | +1.44% | 23.7% | 11.3% | 3.8% | 12.5% | 8.1 |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | +6.45% | +3.86% | 59.9% | 8.8% | 2.9% | 0.0% | 31.2 |
| W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge  | 33 | +10.10% | +3.08% | 31.7% | 21.2% | 12.1% | 6.7% | 8.7 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | +4.30% | +1.41% | 35.9% | 11.6% | 3.5% | 10.0% | 11.6 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 58 | +6.86% | +1.94% | 29.3% | 24.1% | 20.7% | 24.0% | 25.6 |
| Y. Random entries (control) | 347 | +3.08% | -0.41% | -9.3% | 10.1% | 2.6% | 7.6% | 6.2 |
| Z. Random entries, quick exits (control) | 1178 | +1.49% | -0.19% | -5.6% | 0.8% | 0.0% | 0.6% | 1.8 |
| A. Current bot | 201 | +4.10% | -0.30% | 0.1% | 16.9% | 5.0% | 12.1% | 4.2 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (31); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R121003. Short: early signs of a drop: S&P 500 over the last hou | 4.19 | 11.5 | 2.37 | 0.788 | -0.3 | 5.59% | 30.8% | 53.8% | -2.8% | -2.43% | 9.3 days |
| N121001. Short: early signs of a drop: S&P 500 over the last hou | 4.16 | 10.95 | 2.5 | 0.777 | -0.36 | 6.65% | 33.0% | 61.5% | -2.24% | -1.65% | 14.1 days |
| N121004. Short: early signs of a drop: S&P 500 over the last hou | 4.1 | 10.32 | 2.35 | 0.766 | -0.36 | 6.16% | 36.3% | 53.8% | -3.09% | -3.05% | 11.0 days |
| N121002. Short: early signs of a drop: S&P 500 over the last hou | 3.96 | 9.67 | 2.32 | 0.733 | -0.37 | 6.41% | 34.1% | 53.8% | -3.31% | -1.83% | 14.1 days |
| R121005. Short: early signs of a drop: S&P 500 over the last hou | 3.66 | 8.36 | 2.34 | 0.664 | -0.27 | 4.78% | 34.1% | 46.2% | -2.51% | -3.34% | 16.9 days |
| N121008. Short: early signs of a drop: S&P 500 over the last hou | 3.12 | 5.87 | 2.24 | 0.538 | -0.3 | 4.29% | 50.5% | 69.2% | -4.15% | -7.9% | 51.8 days |
| N121013. Contest rules, up market only · sweep: stop x0.75 | 2.97 | 7.3 | 1.34 | 0.508 | 0.1 | 10.18% | 15.4% | 23.1% | -3.35% | -6.07% | 73.0 days |
| N121005. Short: early signs of a drop: S&P 500 over the last hou | 2.84 | 5.36 | 2.15 | 0.48 | -0.32 | 3.36% | 47.3% | 69.2% | -4.15% | -7.9% | 51.1 days |
| N121014. Contest rules, up market only · sweep: stop x1.5 | 2.68 | 6.43 | 1.25 | 0.44 | 0.06 | 8.79% | 16.5% | 23.1% | -3.35% | -3.7% | 73.0 days |
| N121016. Contest rules, up market only · sweep: time limit x2 | 2.48 | 6.08 | 1.16 | 0.393 | 0.13 | 9.62% | 15.4% | 23.1% | -3.8% | -6.4% | 73.0 days |
| N121009. Contest rules, up market only · sweep: breakout_lookbac | 2.43 | 4.83 | 0.98 | 0.392 | 0.14 | 8.36% | 17.6% | 23.1% | -3.38% | -6.73% | 71.1 days |
| N121011. Contest rules, up market only · sweep: vol_mult 2 -> 1. | 2.26 | 4.71 | 1.17 | 0.354 | 0.16 | 8.63% | 17.6% | 23.1% | -4.45% | -4.1% | 71.1 days |
| N121003. Short: early signs of a drop: S&P 500 over the last hou | 2.21 | 4.95 | 1.6 | 0.339 | -0.33 | 1.36% | 25.3% | 46.2% | -2.78% | -2.97% | 31.8 days |
| H121001. Contest rules, up market only · Asia, London, US evenin | 1.94 | 3.94 | 0.85 | 0.291 | 0.08 | 6.06% | 17.6% | 23.1% | -3.42% | -2.68% | 71.1 days |
| N121006. Short: early signs of a drop: S&P 500 over the last hou | 1.62 | 2.86 | 1.02 | 0.247 | -0.37 | -0.12% | 47.3% | 53.8% | -3.7% | -10.77% | 63.5 days |
| N121015. Contest rules, up market only · sweep: time limit x0.5 | 1.63 | 3.37 | 0.66 | 0.236 | 0.07 | 5.35% | 14.3% | 15.4% | -4.04% | -6.59% | 71.1 days |
| N121012. Contest rules, up market only · sweep: vol_mult 2 -> 2. | 1.22 | 1.98 | 0.4 | 0.193 | 0.09 | 3.97% | 17.6% | 23.1% | -4.0% | -2.31% | 73.0 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.16 | 11.0 | 2.51 | 0.156 | -0.37 | 6.66% | 33.0% | 61.5% | -2.24% | -1.65% | 14.1 days |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.68 | 7.92 | 1.93 | 0.123 | 0.13 | 9.31% | 31.9% | 53.8% | -3.56% | -2.73% | 23.7 days |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average | 3.22 | 5.45 | 2.1 | 0.11 | -0.13 | 3.73% | 24.2% | 53.8% | -5.23% | 0.0% | 11.2 days |
| Y. Random entries (control) | -4.67 | -5.39 | -3.49 | 0.0 | 0.49 | -8.38% | 42.9% | 7.7% | -7.03% | -12.27% | 76.2 days |
| Z. Random entries, quick exits (control) | -8.6 | -8.97 | -9.06 | 0.0 | 0.28 | -19.95% | 17.6% | 7.7% | -8.55% | -10.58% | 89.9 days |
| A. Current bot | -1.97 | -3.11 | -2.22 | 0.0 | 0.3 | -3.61% | 34.1% | 15.4% | -6.69% | -8.17% | 73.0 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| R121001 | +41.8% | 100% of 4 | yes | stop x0.75: +41.6% |
| N120912 | +29.8% | 100% of 3 | yes | time limit x2: +28.5% |
| MD1 | +27.9% | 100% of 8 | yes | breakout_lookback 20 -> 27: +34.0% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H121001 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| R121002 | N120912 | market: down or chop | $+1710.48 / $+1593.25 | yes |
| R121003 | N120816 | market: down or chop | $+1368.79 / $+1486.91 | no |
| R121005 | X120901 | market: down or chop | $+1748.94 / $+1530.02 | yes |
| R121006 | N120804 | market: down | $+2369.44 / $+2174.18 | yes |
