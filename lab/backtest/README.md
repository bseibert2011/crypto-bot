# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-11 to 2026-12-10) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 63 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · down/chop market only | 5 min | $14105.54 | +41.1% | 52 | 0.58 | 59.6% | 2.24 | -9.2% | 4.31% | 35.22% | — | — | — / — / — | 99.2% (+14%) | active |
| 2 | N121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13868.55 | +38.7% | 78 | 0.87 | 60.3% | 1.79 | -13.2% | 2.62% | 35.14% | — | — | — / — / — | 99.4% (+16%) | retired |
| 3 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13801.96 | +38.0% | 81 | 0.9 | 59.3% | 1.78 | -13.9% | 1.95% | 35.38% | — | — | — / — / — | 99.4% (+20%) | active |
| 4 | N121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $13291.86 | +32.9% | 82 | 0.91 | 58.5% | 1.68 | -13.9% | 1.61% | 30.81% | — | — | — / — / — | 99.0% (+11%) | retired |
| 5 | N121008. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $13119.58 | +31.2% | 61 | 0.68 | 47.5% | 1.68 | -17.8% | -6.84% | 40.83% | — | — | — / — / — | 96.9% (+4%) | retired |
| 6 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $13103.47 | +31.0% | 75 | 0.83 | 54.7% | 1.65 | -16.6% | -1.49% | 33.01% | — | — | — / — / — | 97.3% (+6%) | active |
| 7 | N121005. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $13089.86 | +30.9% | 75 | 0.83 | 54.7% | 1.65 | -16.6% | -1.45% | 32.83% | — | — | — / — / — | 97.3% (+6%) | retired |
| 8 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12876.78 | +28.8% | 84 | 0.93 | 61.9% | 1.62 | -14.5% | 1.51% | 26.85% | — | — | — / — / — | 98.1% (+10%) | active |
| 9 | N121006. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $12830.60 | +28.3% | 75 | 0.83 | 53.3% | 1.55 | -17.2% | -2.11% | 31.06% | — | — | — / — / — | 96.4% (+5%) | retired |
| 10 | MD1. Contest rules, up market only | 15 min | $12791.06 | +27.9% | 65 | 0.72 | 43.1% | 1.63 | -11.8% | 27.91% | 0.0% | 40.0% | 36.9% | 27.7% / 10.8% / 23.1% | 91.2% (-5%) | active |
| 11 | N121009. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12533.34 | +25.3% | 85 | 0.94 | 61.2% | 1.55 | -14.7% | 1.31% | 23.71% | — | — | — / — / — | 97.2% (+6%) | retired |
| 12 | W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -0.3% or more | 5 min | $12437.62 | +24.4% | 35 | 0.39 | 54.3% | 2.27 | -4.9% | 15.89% | 7.32% | 41.2% | 44.1% | 45.7% / 22.9% / 20.0% | 98.0% (+5%) | active |
| 13 | RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $12400.41 | +24.0% | 34 | 0.38 | 73.5% | 5.91 | -4.8% | 2.17% | 21.37% | — | — | — / — / — | 100.0% (+13%) | active |
| 14 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $12343.20 | +23.4% | 57 | 0.63 | 45.6% | 1.58 | -19.0% | -13.28% | 42.34% | — | — | — / — / — | 92.1% (-4%) | active |
| 15 | W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge today -0.3% or more | 5 min | $12273.02 | +22.7% | 33 | 0.37 | 45.5% | 2.12 | -5.5% | 14.62% | 7.07% | 43.8% | 40.6% | 45.5% / 21.2% / 21.2% | 95.6% (+2%) | active |
| 16 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12222.14 | +22.2% | 65 | 0.72 | 50.8% | 1.5 | -16.6% | -5.01% | 28.66% | — | — | — / — / — | 93.8% (-2%) | active |
| 17 | N121011. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $12148.92 | +21.5% | 103 | 1.14 | 56.3% | 1.45 | -11.9% | -0.01% | 21.51% | — | — | — / — / — | 96.6% (+3%) | retired |
| 18 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $12025.64 | +20.3% | 78 | 0.87 | 47.4% | 1.46 | -17.5% | -2.91% | 23.86% | — | — | — / — / — | 93.4% (-3%) | active |
| 19 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $12004.71 | +20.1% | 97 | 1.08 | 46.4% | 1.32 | -13.5% | -6.72% | 28.69% | — | — | — / — / — | 91.2% (-5%) | active |
| 20 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $11995.37 | +19.9% | 74 | 0.82 | 48.6% | 1.36 | -11.1% | 3.3% | 16.13% | — | — | — / — / — | 90.3% (-7%) | active |
| 21 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11994.43 | +19.9% | 61 | 0.68 | 50.8% | 1.71 | -5.1% | 17.78% | 1.84% | 41.7% | 41.7% | 45.2% / 27.4% / 17.7% | 90.1% (-4%) | active |
| 22 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11993.53 | +19.9% | 54 | 0.6 | 40.7% | 1.63 | -5.4% | 18.16% | 1.5% | 47.2% | 32.1% | 49.1% / 25.5% / 16.4% | 89.6% (-5%) | active |
| 23 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11971.65 | +19.7% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 12.03% | 6.86% | 40.7% | 44.4% | 60.7% / 21.4% / 10.7% | 94.5% (-1%) | active |
| 24 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11958.42 | +19.6% | 89 | 0.99 | 40.4% | 1.24 | -19.7% | 38.01% | -13.35% | 35.6% | 46.0% | 41.6% / 33.7% / 15.7% | 60.3% (-31%) | active |
| 25 | N121007. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $11829.61 | +18.3% | 97 | 1.08 | 52.6% | 1.35 | -12.3% | -3.62% | 22.74% | — | — | — / — / — | 92.2% (-4%) | retired |
| 26 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11819.96 | +18.2% | 28 | 0.31 | 50.0% | 1.99 | -5.1% | 18.08% | 0.1% | 42.9% | 46.4% | 71.4% / 21.4% / 3.6% | 94.2% (-1%) | active |
| 27 | N121010. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11614.85 | +16.1% | 79 | 0.88 | 57.0% | 1.28 | -19.8% | -3.99% | 20.97% | — | — | — / — / — | 83.0% (-12%) | retired |
| 28 | U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.8% and Bitcoin ETF (IBIT) today -0.4% to +0. · 15m | 15 min | $11611.02 | +16.1% | 12 | 0.13 | 75.0% | 3.55 | -7.6% | 2.13% | 13.69% | — | — | — / — / — | — | new idea (not added) |
| 29 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11586.04 | +15.9% | 21 | 0.23 | 66.7% | 1.74 | -9.9% | 0.0% | 15.86% | — | — | — / — / — | 81.5% (-9%) | active |
| 30 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $11532.46 | +15.3% | 69 | 0.77 | 40.6% | 1.37 | -18.5% | -4.45% | 20.7% | — | — | — / — / — | 84.3% (-12%) | active |
| 31 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11528.86 | +15.3% | 106 | 1.18 | 50.9% | 1.28 | -22.0% | -7.68% | 24.88% | — | — | — / — / — | 91.8% (-6%) | active |
| 32 | N121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11510.85 | +15.1% | 72 | 0.8 | 55.6% | 1.25 | -20.2% | -12.7% | 31.86% | — | — | — / — / — | 82.0% (-11%) | retired |
| 33 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11506.02 | +15.1% | 34 | 0.38 | 52.9% | 1.89 | -6.0% | 17.23% | -1.85% | 41.2% | 47.1% | 52.9% / 23.5% / 11.8% | 92.3% (-2%) | active |
| 34 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $11503.62 | +15.0% | 69 | 0.77 | 40.6% | 1.35 | -19.0% | -4.9% | 20.97% | — | — | — / — / — | 84.5% (-12%) | active |
| 35 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11470.34 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 1.14% | 13.41% | — | — | — / — / — | 90.0% (-6%) | active |
| 36 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11470.34 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 1.14% | 13.41% | — | — | — / — / — | 90.0% (-6%) | active |
| 37 | M. Big breakouts | 5 min | $11466.97 | +14.7% | 47 | 0.52 | 40.4% | 1.36 | -19.1% | 33.57% | -14.15% | 26.7% | 37.8% | 27.7% / 8.5% / 10.6% | 70.5% (-18%) | active |
| 38 | H121001. Contest rules, up market only · Asia, London, US evening only | 15 min | $11466.13 | +14.7% | 58 | 0.64 | 48.3% | 1.41 | -7.3% | 14.66% | 0.0% | 32.8% | 39.7% | 31.0% / 5.2% / 24.1% | 78.5% (-13%) | retired |
| 39 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11432.59 | +14.3% | 34 | 0.38 | 67.6% | 3.25 | -3.9% | -1.14% | 15.65% | — | — | — / — / — | 99.6% (+6%) | active |
| 40 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11409.55 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.07% | 14.02% | — | — | — / — / — | 84.5% (-9%) | active |
| 41 | S121038. Buy the dip, RSI under 27 · 5m · 4-hour chart · breakeven after 1.5R | 5 min | $11338.30 | +13.4% | 43 | 0.48 | 48.8% | 2.14 | -12.2% | 16.99% | -3.09% | 21.4% | 14.3% | 20.9% / 0.0% / 11.6% | 76.9% (-6%) | new idea (not added) |
| 42 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11324.21 | +13.2% | 58 | 0.64 | 43.1% | 1.44 | -7.2% | 17.65% | -3.75% | 42.1% | 45.6% | 48.3% / 22.4% / 15.5% | 82.2% (-8%) | active |
| 43 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11280.75 | +12.8% | 49 | 0.54 | 38.8% | 1.35 | -7.4% | 18.08% | -4.47% | 35.4% | 47.9% | 59.2% / 22.4% / 8.2% | 78.1% (-12%) | active |
| 44 | S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 15 min | $11257.54 | +12.6% | 17 | 0.19 | 41.2% | 1.18 | -22.2% | 9.54% | 2.77% | 23.5% | 29.4% | 15.8% / 0.0% / 26.3% | — | new idea (not added) |
| 45 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11253.44 | +12.5% | 58 | 0.64 | 43.1% | 1.43 | -6.9% | 17.23% | -4.0% | 36.8% | 47.4% | 48.3% / 20.7% / 15.5% | 81.4% (-9%) | active |
| 46 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11186.65 | +11.9% | 29 | 0.32 | 51.7% | 1.68 | -6.1% | 13.55% | -1.48% | 37.9% | 34.5% | 55.2% / 24.1% / 10.3% | 86.9% (-6%) | active |
| 47 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11177.44 | +11.8% | 41 | 0.46 | 43.9% | 1.33 | -11.3% | 0.0% | 11.77% | — | — | — / — / — | 81.4% (-10%) | active |
| 48 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11154.67 | +11.6% | 28 | 0.31 | 50.0% | 1.36 | -12.4% | -8.95% | 22.52% | — | — | — / — / — | 80.2% (-13%) | active |
| 49 | S121024. Breakout 47-candle high, 1.7x volume, limit buys · 5m · up market · 4-hour chart | 5 min | $11153.57 | +11.5% | 28 | 0.31 | 39.3% | 1.38 | -15.9% | 11.54% | 0.0% | 35.7% | 35.7% | 32.1% / 14.3% / 32.1% | 59.3% (-27%) | new idea (not added) |
| 50 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11077.22 | +10.8% | 37 | 0.41 | 45.9% | 1.32 | -12.5% | -2.41% | 13.51% | — | — | — / — / — | 82.2% (-11%) | active |
| 51 | S121028. Daily trend: new 20-day high · 5m | 5 min | $10971.64 | +9.7% | 14 | 0.16 | 28.6% | 1.39 | -21.6% | 9.72% | 0.0% | 14.3% | 35.7% | 35.7% / 0.0% / 21.4% | — | new idea (not added) |
| 52 | R121003. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $10946.05 | +9.5% | 18 | 0.2 | 55.6% | 1.82 | -6.4% | 0.93% | 8.45% | — | — | — / — / — | — | retired |
| 53 | S120823. Bounce after a 7% drop · 5m | 5 min | $10939.85 | +9.4% | 25 | 0.28 | 52.0% | 1.43 | -12.6% | 20.71% | -9.37% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.6% (-16%) | active |
| 54 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10907.39 | +9.1% | 25 | 0.28 | 40.0% | 1.58 | -13.7% | 2.32% | 6.6% | 20.0% | 32.0% | 8.0% / 0.0% / 44.0% | 77.7% (-9%) | active |
| 55 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.60 | +8.4% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 56 | SK3. Short: stocks falling, coin turning down | 5 min | $10812.69 | +8.1% | 37 | 0.41 | 43.2% | 1.43 | -12.0% | -5.03% | 13.86% | — | — | — / — / — | 82.1% (-7%) | active |
| 57 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10740.30 | +7.4% | 52 | 0.58 | 42.3% | 1.23 | -8.5% | 14.06% | -5.84% | 41.2% | 37.3% | 50.0% / 19.2% / 15.4% | 64.3% (-17%) | active |
| 58 | S121014. Short: Flush bounce: -24% in 3 days · 15m · up market · breakeven after 0.75R | 15 min | $10732.39 | +7.3% | 7 | 0.08 | 71.4% | 2.81 | -8.9% | 7.32% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 59 | Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10728.99 | +7.3% | 23 | 0.26 | 52.2% | 1.46 | -9.9% | -2.76% | 10.34% | — | — | — / — / — | 73.8% (-8%) | new idea (not added) |
| 60 | Q. Momentum burst | 5 min | $10703.26 | +7.0% | 302 | 3.36 | 44.0% | 1.06 | -20.8% | 16.12% | -7.82% | 38.3% | 39.9% | 34.0% / 6.6% / 38.6% | 45.7% (-39%) | active |
| 61 | D121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 15m | 15 min | $10690.77 | +6.9% | 85 | 0.94 | 45.9% | 1.16 | -16.3% | -14.03% | 24.36% | — | — | — / — / — | 73.5% (-16%) | new idea (not added) |
| 62 | S121013. Flush bounce: -23% in 3 days · 5m | 5 min | $10650.15 | +6.5% | 2 | 0.02 | 50.0% | 1.42 | -4.1% | 0.0% | 6.5% | 100.0% | 0.0% | 50.0% / 0.0% / 25.0% | — | new idea (not added) |
| 63 | S121019. Breakout 8-candle high, 2.9x volume, Bitcoin-up only, limit buys · 5m · up market · 1-hour chart | 5 min | $10638.24 | +6.4% | 36 | 0.4 | 38.9% | 1.27 | -10.7% | 6.38% | 0.0% | 33.3% | 25.0% | 16.7% / 0.0% / 41.7% | 60.1% (-16%) | new idea (not added) |
| 64 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10594.05 | +5.9% | 49 | 0.54 | 38.8% | 1.21 | -13.3% | 15.35% | -8.16% | 50.0% | 41.7% | 36.7% / 14.3% / 26.5% | 62.1% (-15%) | active |
| 65 | D. Looser breakout | 15 min | $10592.19 | +5.9% | 180 | 2.0 | 42.2% | 1.07 | -30.9% | 22.6% | -13.6% | 31.5% | 40.4% | 31.9% / 4.4% / 19.2% | 38.8% (-39%) | active |
| 66 | LA. Contest bot rules, limit buys | 15 min | $10550.00 | +5.5% | 156 | 1.73 | 36.5% | 1.06 | -31.4% | 38.88% | -24.04% | 33.1% | 39.6% | 27.8% / 3.8% / 22.8% | 30.7% (-42%) | active |
| 67 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10530.38 | +5.3% | 148 | 1.64 | 39.9% | 1.06 | -29.5% | 32.2% | -20.35% | 40.4% | 37.7% | 34.9% / 3.4% / 26.2% | 29.4% (-43%) | active |
| 68 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $10418.36 | +4.2% | 107 | 1.19 | 50.5% | 1.14 | -7.9% | -1.56% | 5.84% | — | — | — / — / — | 68.7% (-11%) | active |
| 69 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10367.15 | +3.7% | 33 | 0.37 | 33.3% | 1.17 | -14.4% | 11.0% | -6.6% | 18.2% | 51.5% | 39.4% / 36.4% / 12.1% | 54.7% (-17%) | active |
| 70 | K. Current entries, wide exits | 15 min | $10358.56 | +3.6% | 122 | 1.36 | 36.9% | 1.04 | -32.2% | 32.42% | -21.78% | 27.3% | 38.8% | 27.4% / 1.6% / 26.6% | 32.8% (-43%) | active |
| 71 | E. Looser breakout, every 5 min | 5 min | $10328.65 | +3.3% | 189 | 2.1 | 39.2% | 1.03 | -31.5% | 25.4% | -17.63% | 35.3% | 34.8% | 29.8% / 5.8% / 20.4% | 30.2% (-42%) | active |
| 72 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10273.34 | +2.7% | 35 | 0.39 | 62.9% | 2.0 | -2.4% | -1.39% | 4.18% | — | — | — / — / — | 94.7% (-0%) | active |
| 73 | L. Current bot, only when Bitcoin is trending up | 15 min | $10253.91 | +2.5% | 73 | 0.81 | 37.0% | 1.05 | -26.9% | 18.42% | -13.41% | 26.8% | 45.1% | 26.0% / 9.6% / 24.7% | 36.4% (-30%) | active |
| 74 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10191.36 | +1.9% | 43 | 0.48 | 39.5% | 1.05 | -12.0% | 3.01% | -1.07% | — | — | — / — / — | 56.3% (-22%) | active |
| 75 | S120731. Bounce after a 8% drop · 5m | 5 min | $10067.42 | +0.7% | 35 | 0.39 | 42.9% | 1.03 | -11.5% | 3.33% | -2.57% | 42.9% | 45.7% | 34.3% / 34.3% / 25.7% | 45.8% (-20%) | active |
| 76 | MD2. Short: contest rules upside down, down market only | 15 min | $10062.10 | +0.6% | 80 | 0.89 | 47.5% | 1.01 | -12.5% | 0.0% | 0.62% | — | — | — / — / — | 54.2% (-18%) | active |
| 77 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.68 | +0.6% | 6 | 0.07 | 66.7% | 2.59 | -0.7% | 0.58% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 78 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $10050.21 | +0.5% | 119 | 1.32 | 46.2% | 1.01 | -11.6% | -6.03% | 6.95% | — | — | — / — / — | 57.3% (-15%) | active |
| 79 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10028.07 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 80 | TD1. Daily trend: new 20-day high | 15 min | $10018.58 | +0.2% | 18 | 0.2 | 33.3% | 1.01 | -18.9% | 0.19% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 81 | I. Volume spike | 5 min | $10014.35 | +0.1% | 60 | 0.67 | 40.0% | 1.0 | -11.8% | 9.41% | -8.47% | 40.7% | 45.8% | 41.7% / 43.3% / 5.0% | 35.2% (-29%) | active |
| 82 | R121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 · chop market only | 5 min | $10006.51 | +0.1% | 15 | 0.17 | 46.7% | 1.01 | -11.8% | -4.05% | 4.29% | — | — | — / — / — | — | retired |
| 83 | G6. Grok idea: flush bounce on 4-hour candles, skipping clear Bitcoin downtrends | 15 min | $10000.35 | +0.0% | 1 | 0.01 | 100.0% | — | -3.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 84 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 85 | SC. Short: volume dump | 5 min | $9966.40 | -0.3% | 119 | 1.32 | 45.4% | 0.98 | -12.0% | -4.8% | 4.69% | — | — | — / — / — | 54.2% (-23%) | active |
| 86 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $9920.68 | -0.8% | 35 | 0.39 | 40.0% | 0.97 | -12.4% | 2.84% | -3.53% | 42.9% | 48.6% | 37.1% / 34.3% / 22.9% | 40.6% (-22%) | active |
| 87 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.49 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.04% | — | — | — / — / — | — | active |
| 88 | U. Bounce after a drop | 5 min | $9888.33 | -1.1% | 161 | 1.79 | 39.8% | 0.99 | -21.4% | -1.36% | 0.25% | 46.6% | 38.5% | 34.6% / 26.5% / 25.3% | 50.8% (-35%) | active |
| 89 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9842.32 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | — | — | — / — / — | — | active |
| 90 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.47 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.16% | 0.5% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 91 | B. Current bot, looks every 5 min | 5 min | $9576.77 | -4.2% | 180 | 2.0 | 35.6% | 0.96 | -36.4% | 21.51% | -21.18% | 36.0% | 37.6% | 28.7% / 6.6% / 23.8% | 11.8% (-52%) | retired |
| 92 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $9509.22 | -4.9% | 26 | 0.29 | 34.6% | 0.76 | -17.4% | 5.61% | -9.96% | 50.0% | 42.3% | 34.6% / 23.1% / 30.8% | 30.5% (-21%) | retired |
| 93 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $9368.19 | -6.3% | 47 | 0.52 | 29.8% | 0.25 | -7.1% | -4.48% | -1.92% | 12.8% | 31.9% | 19.1% / 0.0% / 25.5% | 0.0% (-10%) | active |
| 94 | CF2. Short: crowded longs | 15 min | $9348.03 | -6.5% | 120 | 1.33 | 47.5% | 0.88 | -21.7% | -9.69% | 3.51% | — | — | — / — / — | 27.8% (-29%) | active |
| 95 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $9298.11 | -7.0% | 190 | 2.11 | 46.8% | 0.92 | -29.7% | -14.7% | 9.01% | — | — | — / — / — | 49.6% (-31%) | active |
| 96 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9238.68 | -7.6% | 34 | 0.38 | 26.5% | 0.8 | -16.6% | 1.01% | -8.54% | 44.1% | 38.2% | 35.3% / 35.3% / 23.5% | 32.7% (-30%) | active |
| 97 | PF3. Contest rules, futures fees | 15 min | $8917.93 | -10.8% | 167 | 1.86 | 34.7% | 0.9 | -39.1% | 27.4% | -30.0% | 32.1% | 41.2% | 26.8% / 5.4% / 23.8% | 6.3% (-56%) | active |
| 98 | SA. Short: contest rules upside down | 15 min | $8884.83 | -11.2% | 163 | 1.81 | 47.2% | 0.85 | -20.9% | -18.19% | 8.6% | — | — | — / — / — | 28.7% (-36%) | active |
| 99 | SR. Short: random entries (control) | 5 min | $8429.59 | -15.7% | 329 | 3.66 | 49.5% | 0.84 | -32.4% | -26.48% | 14.66% | — | — | — / — / — | 34.7% (-38%) | active |
| 100 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $7687.45 | -23.1% | 50 | 0.56 | 28.0% | 0.63 | -37.6% | -4.88% | -19.18% | 30.0% | 32.0% | 15.7% / 0.0% / 39.2% | 7.5% (-51%) | active |
| 101 | CF1. Short squeeze: crowded shorts | 15 min | $7597.81 | -24.0% | 239 | 2.66 | 41.4% | 0.75 | -40.7% | 3.15% | -26.34% | 36.0% | 32.2% | 18.6% / 0.4% / 25.6% | 2.8% (-54%) | active |
| 102 | SD. Short: falling momentum | 5 min | $7555.69 | -24.4% | 251 | 2.79 | 43.4% | 0.74 | -32.3% | -21.39% | -3.88% | — | — | — / — / — | 8.2% (-49%) | active |
| 103 | L7. Random entries, limit buys (control) | 5 min | $6540.46 | -34.6% | 344 | 3.82 | 39.5% | 0.7 | -46.0% | -11.26% | -26.3% | 27.7% | 35.4% | 22.0% / 0.6% / 30.3% | 0.0% (-72%) | active |
| 104 | Y. Random entries (control) | 5 min | $5978.78 | -40.2% | 348 | 3.87 | 37.4% | 0.64 | -46.8% | -12.27% | -31.85% | 28.9% | 32.7% | 23.1% / 1.1% / 26.6% | 0.1% (-71%) | active |
| 105 | Z. Random entries, quick exits (control) | 5 min | $4665.21 | -53.4% | 1176 | 13.07 | 26.1% | 0.59 | -53.4% | -34.14% | -29.16% | 25.8% | 30.6% | 17.8% / 0.5% / 20.9% | 0.0% (-90%) | active |
| 106 | A. Current bot | 15 min | $374.56 | -25.1% | 200 | 2.22 | 32.5% | 0.8 | -43.7% | 0.83% | -25.71% | 34.5% | 37.6% | 26.7% / 7.4% / 24.3% | 1.0% (-68%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.73% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 24 | 45.8% | +7.47% | +7.02% | +0.12% / +7.32% | 79.2% | 6.55 | +3.66% | +8.4% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 49 | 51.0% | +5.73% | +5.33% | +0.84% / +6.33% | 61.2% | 3.69 | +1.65% | +9.1% | wins raw and in its run |
| S121013. Flush bounce: -23% in 3 days · 5m | 3 | 66.7% | +4.34% | +3.86% | — / +3.86% | 66.7% | 2.86 | +1.51% | +6.5% | beats random, not enough to win |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +3.39% | +3.08% | +2.10% / +4.65% | 73.5% | 6.42 | +3.08% | +24.0% | wins raw and in its run |
| S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 47 | 36.2% | +3.43% | +3.01% | +3.69% / +2.89% | 51.1% | 1.75 | +1.96% | +12.6% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 422 | 12.3% | +2.33% | +1.89% | +0.69% / +3.15% | 56.2% | 2.15 | +2.11% | +41.1% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.87% | +1.16% / +3.01% | 67.6% | 3.27 | +1.89% | +14.3% | wins raw and in its run |
| R121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 80 | 18.8% | +2.18% | +1.70% | +1.70% / — | 58.8% | 2.13 | -0.07% | +0.1% | beats random, not enough to win |
| R121003. Short: early signs of a drop: S&P 500 over the last hour (ma | 94 | 19.1% | +1.94% | +1.47% | +1.47% / — | 59.6% | 1.91 | +1.30% | +9.5% | beats random, not enough to win |
| N121008. Short: early signs of a drop: S&P 500 over the last hour (ma | 544 | 11.2% | +1.78% | +1.32% | +0.23% / +3.71% | 46.7% | 1.58 | +1.49% | +31.2% | wins raw and in its run |
| W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 141 | 75.2% | +1.70% | +1.30% | +0.70% / +2.98% | 57.4% | 1.7 | +0.73% | +15.3% | wins raw and in its run |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average unde | 125 | 9.6% | +1.75% | +1.24% | +2.72% / +0.19% | 54.4% | 1.42 | +3.50% | +16.1% | wins raw and in its run |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 602 | 12.0% | +1.67% | +1.21% | +0.39% / +2.98% | 58.1% | 1.58 | +0.77% | +15.1% | wins raw and in its run |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 51 | 66.7% | +1.57% | +1.20% | -0.49% / +2.95% | 35.3% | 1.37 | -0.46% | -7.6% | **hidden winner** |
| Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 251 | 9.2% | +1.60% | +1.17% | +0.69% / +2.83% | 57.4% | 1.92 | +0.65% | +7.3% | wins raw and in its run |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 460 | 12.4% | +1.59% | +1.13% | -0.12% / +3.14% | 45.9% | 1.52 | +1.26% | +23.4% | wins raw and in its run |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 639 | 12.2% | +1.57% | +1.12% | +0.54% / +2.23% | 58.8% | 1.59 | +1.49% | +38.7% | wins raw and in its run |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 88 | 33.0% | +1.50% | +1.11% | +1.11% / — | 39.8% | 1.54 | +1.57% | +11.9% | beats random, not enough to win |
| TD1. Daily trend: new 20-day high | 44 | 40.9% | +1.44% | +1.05% | +1.05% / — | 38.6% | 1.26 | +0.47% | +0.2% | beats random, not enough to win |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 673 | 12.2% | +1.46% | +1.02% | +0.49% / +2.06% | 57.9% | 1.57 | +1.25% | +32.9% | wins raw and in its run |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 665 | 12.2% | +1.45% | +1.01% | +0.48% / +2.06% | 57.6% | 1.54 | +1.43% | +38.0% | wins raw and in its run |
| N121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 645 | 11.6% | +1.43% | +0.98% | -0.11% / +3.33% | 50.2% | 1.51 | +1.31% | +28.3% | wins raw and in its run |
| N121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 649 | 11.6% | +1.38% | +0.94% | -0.09% / +3.13% | 49.8% | 1.5 | +1.34% | +30.9% | wins raw and in its run |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 649 | 11.6% | +1.38% | +0.93% | -0.10% / +3.15% | 49.8% | 1.5 | +1.34% | +31.0% | wins raw and in its run |
| N121010. Short: early signs of a drop: S&P 500 over the last hour (ma | 681 | 11.6% | +1.29% | +0.84% | +0.04% / +2.56% | 55.5% | 1.44 | +0.68% | +16.1% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3507 | 33.5% | -0.09% | -0.50% | -0.42% / -0.66% | 28.3% | 0.52 | -0.50% | -53.4% | beats random, not enough to win |
| Y. Random entries (control) | 1751 | 19.9% | -0.32% | -0.73% | -0.48% / -1.19% | 38.0% | 0.61 | -0.74% | -40.2% | no better than random |
| A. Current bot | 1421 | 14.1% | -0.45% | -1.15% | -0.90% / -1.85% | 31.2% | 0.5 | -0.80% | -25.1% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 41.6%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +1.15% / +3.76% | +2.10% / +4.67% | target 2R | +2.44% / +3.61% | +1.32% | +3.61% / +4.21% / +3.66% |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.18% / +3.03% | target 2R, stop x2 | +2.47% / +4.26% | +1.32% | +3.48% / +5.03% / +4.26% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.06% / +0.85% | target 2R, stop x2 | +2.58% / +3.75% | +1.32% | +1.92% / +4.46% / +3.75% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.33% / +2.94% | -0.20% / +3.09% | target 1.5R, stop x2 | +0.32% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.46% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.46% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 28 | 70.4% | +2.64% / — | +2.15% / — | hold 12h | +2.98% / — | — | — / — / — |
| SK3. Short: stocks falling, coin turning down | 37 | 68.2% | -0.33% / +4.12% | -0.93% / +2.95% | target 2R, 12h | +0.69% / +1.16% | -0.11% | +1.16% / -0.11% / +1.85% |
| N121011. Short: early signs of a drop: S&P 500 over the last hour (ma | 105 | 67.6% | +0.56% / +2.79% | +0.29% / +1.46% | target 1R, stop x1.5 | +0.74% / +2.44% | -0.00% | +2.30% / +2.44% / +5.29% |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 54 | 67.5% | +1.06% / +2.86% | +1.42% / +2.92% | target 3R | +1.73% / +3.38% | +0.27% | +3.38% / +3.67% / +4.00% |
| S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m ·  | 29 | 66.7% | +0.53% / +3.90% | +0.77% / +2.55% | target 2R, stop x1.5 | +2.30% / +4.01% | +0.08% | +3.69% / +4.01% / +3.86% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | 66.1% | +0.43% / +3.22% | +0.64% / +1.97% | target 1.5R | +0.78% / +2.12% | +0.32% | +2.12% / +2.01% / +4.21% |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | 65.4% | +4.56% / +3.39% | +2.21% / +2.06% | hold 24h | +4.22% / +1.65% | -0.29% | +1.65% / +2.41% / +0.12% |
| N121007. Short: early signs of a drop: S&P 500 over the last hour (ma | 99 | 65.2% | +0.35% / +2.50% | +0.12% / +1.59% | target 1.5R, stop x1.5 | +0.78% / +3.13% | -0.32% | +3.62% / +3.13% / +4.84% |
| N121009. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | 65.0% | +0.43% / +3.44% | +0.60% / +1.59% | target 1.5R, stop x1.5 | +0.79% / +2.95% | +0.34% | +2.41% / +2.95% / +2.92% |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 77 | 64.8% | +0.63% / +2.86% | +0.60% / +2.92% | target 3R | +0.86% / +3.38% | +0.27% | +3.38% / +2.58% / +4.00% |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 71 | 64.4% | -0.17% / +1.57% | -0.33% / +3.12% | target 1R, stop x2 | +0.66% / +2.56% | +0.80% | +0.81% / +1.68% / +2.56% |
| N121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 77 | 64.2% | +0.63% / +2.21% | +0.54% / +2.96% | target 3R | +0.80% / +3.55% | +0.14% | +3.55% / +1.45% / +4.56% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 119 | 64.2% | +0.25% / +3.25% | -0.09% / +0.32% | target 3R | +0.60% / +3.47% | +0.39% | +3.47% / +3.27% / +3.51% |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 71 | 63.6% | -0.17% / +1.36% | -0.29% / +3.03% | target 1.5R, stop x1.5 | +0.96% / +2.48% | +0.70% | +2.00% / +2.48% / +2.32% |
| A. Current bot | 202 | 45.1% | +0.33% / -2.33% | -0.31% / -1.97% | hold 12h, stop x2 | -0.14% / -2.29% | -1.20% | -2.39% / -2.28% / -2.29% |
| Z. Random entries, quick exits (control) | 1178 | 42.8% | +0.17% / -0.85% | -0.42% / -0.65% | hold 24h, stop x2 | -0.38% / -1.31% | -0.63% | -0.89% / -0.85% / -1.31% |
| Y. Random entries (control) | 351 | 40.5% | +0.32% / -0.97% | -0.43% / -1.26% | hold 24h, stop x1.5 | -0.16% / -1.50% | -0.55% | -1.42% / -1.50% / -1.33% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 52 | +6.33% | +2.85% | 46.2% | 23.1% | 9.6% | 16.1% | 23.4 |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 78 | +4.83% | +2.03% | 44.1% | 6.4% | 3.8% | 10.6% | 17.5 |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 81 | +4.70% | +1.96% | 43.8% | 6.2% | 3.7% | 8.3% | 16.0 |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.57% | +1.75% | 40.5% | 7.3% | 4.9% | 14.6% | 15.0 |
| N121008. Short: early signs of a drop: S&P 500 over the last hour (ma | 61 | +6.64% | +2.26% | 34.9% | 21.3% | 14.8% | 13.8% | 22.2 |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 75 | +5.80% | +2.01% | 35.5% | 21.3% | 9.3% | 14.6% | 20.7 |
| N121005. Short: early signs of a drop: S&P 500 over the last hour (ma | 75 | +5.71% | +2.00% | 35.9% | 20.0% | 8.0% | 14.6% | 20.2 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | +4.43% | +1.62% | 37.7% | 10.7% | 3.6% | 9.6% | 16.0 |
| N121006. Short: early signs of a drop: S&P 500 over the last hour (ma | 75 | +6.00% | +2.03% | 34.6% | 18.7% | 9.3% | 12.5% | 20.7 |
| MD1. Contest rules, up market only | 65 | +5.86% | +1.38% | 24.0% | 10.8% | 3.1% | 7.1% | 6.7 |
| N121009. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | +4.31% | +1.45% | 34.7% | 11.8% | 3.5% | 15.4% | 15.0 |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 35 | +9.77% | +3.22% | 35.4% | 22.9% | 2.9% | 5.3% | 7.6 |
| RS121004. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | +6.45% | +3.86% | 59.9% | 8.8% | 2.9% | 0.0% | 31.2 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 57 | +6.94% | +2.08% | 30.0% | 24.6% | 21.1% | 23.1% | 19.7 |
| W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear gauge  | 33 | +10.10% | +3.08% | 31.7% | 21.2% | 12.1% | 6.7% | 8.7 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 65 | +5.29% | +1.71% | 32.3% | 13.8% | 10.8% | 18.2% | 17.7 |
| N121011. Short: early signs of a drop: S&P 500 over the last hour (ma | 103 | +3.89% | +1.14% | 31.8% | 6.8% | 2.9% | 1.7% | 8.3 |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 78 | +4.87% | +1.44% | 29.6% | 15.4% | 10.3% | 10.8% | 14.5 |
| X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 97 | +5.47% | +1.46% | 27.5% | 16.5% | 8.2% | 11.1% | 16.8 |
| S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 74 | +7.37% | +1.57% | 22.8% | 33.8% | 13.5% | 5.6% | 23.3 |
| Y. Random entries (control) | 348 | +3.07% | -0.44% | -10.2% | 9.5% | 2.3% | 7.7% | 6.2 |
| Z. Random entries, quick exits (control) | 1176 | +1.48% | -0.19% | -5.6% | 0.9% | 0.0% | 0.7% | 1.8 |
| A. Current bot | 200 | +4.07% | -0.31% | 0.0% | 16.0% | 5.0% | 13.8% | 4.2 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (25); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 4.1 | 10.84 | 2.51 | 0.613 | -0.37 | 6.54% | 33.0% | 61.5% | -2.24% | -1.65% | 14.1 days |
| N121004. Short: early signs of a drop: S&P 500 over the last hou | 4.09 | 8.37 | 2.68 | 0.598 | -0.3 | 6.86% | 49.5% | 69.2% | -3.71% | -6.42% | 22.1 days |
| W121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.68 | 7.92 | 1.93 | 0.508 | 0.13 | 9.31% | 31.9% | 53.8% | -3.56% | -2.73% | 23.7 days |
| N121001. Short: early signs of a drop: S&P 500 over the last hou | 3.6 | 7.19 | 2.48 | 0.492 | -0.31 | 5.34% | 48.4% | 69.2% | -3.76% | -6.58% | 23.1 days |
| W121003. Momentum +2.7% in 2 candles · 5m · only when VIX fear g | 3.48 | 7.79 | 1.7 | 0.464 | 0.12 | 8.68% | 30.8% | 53.8% | -3.07% | -2.76% | 23.7 days |
| N121008. Short: early signs of a drop: S&P 500 over the last hou | 3.05 | 5.96 | 1.84 | 0.375 | -0.39 | 3.93% | 50.5% | 69.2% | -3.76% | -10.61% | 28.1 days |
| N121005. Short: early signs of a drop: S&P 500 over the last hou | 2.98 | 6.08 | 2.0 | 0.36 | -0.39 | 3.84% | 42.9% | 76.9% | -3.81% | -9.85% | 45.8 days |
| N121009. Short: early signs of a drop: S&P 500 over the last hou | 2.92 | 5.8 | 2.1 | 0.347 | -0.3 | 3.58% | 45.1% | 61.5% | -3.81% | -7.84% | 26.3 days |
| N121006. Short: early signs of a drop: S&P 500 over the last hou | 2.72 | 5.36 | 1.83 | 0.309 | -0.39 | 3.16% | 45.1% | 69.2% | -3.81% | -10.5% | 46.4 days |
| N121011. Short: early signs of a drop: S&P 500 over the last hou | 2.62 | 4.87 | 1.9 | 0.295 | -0.3 | 2.5% | 40.7% | 61.5% | -3.69% | -5.49% | 31.8 days |
| R121003. Short: early signs of a drop: S&P 500 over the last hou | 2.59 | 6.01 | 1.04 | 0.271 | -0.03 | 2.6% | 14.3% | 23.1% | -1.71% | -1.53% | 37.8 days |
| N120912. Short: early signs of a drop: S&P 500 over the last hou | 4.09 | 8.18 | 2.7 | 0.219 | -0.29 | 6.82% | 49.5% | 69.2% | -3.76% | -6.51% | 23.0 days |
| N121007. Short: early signs of a drop: S&P 500 over the last hou | 2.02 | 3.93 | 1.43 | 0.193 | -0.35 | 1.05% | 37.4% | 53.8% | -3.69% | -5.27% | 36.9 days |
| H121001. Contest rules, up market only · Asia, London, US evenin | 1.94 | 3.95 | 0.85 | 0.175 | 0.08 | 6.07% | 17.6% | 23.1% | -3.42% | -2.68% | 71.0 days |
| N121010. Short: early signs of a drop: S&P 500 over the last hou | 1.81 | 3.26 | 1.13 | 0.169 | -0.32 | 0.77% | 44.0% | 53.8% | -3.81% | -10.59% | 46.5 days |
| N121002. Short: early signs of a drop: S&P 500 over the last hou | 1.65 | 2.87 | 1.14 | 0.152 | -0.35 | 0.13% | 47.3% | 53.8% | -3.76% | -10.53% | 64.0 days |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · | 3.52 | 8.0 | 1.66 | 0.123 | 0.03 | 6.51% | 26.4% | 61.5% | -2.2% | -1.45% | 22.1 days |
| X120901. Short: early signs of a drop: S&P 500 over the last hou | 3.28 | 6.54 | 2.3 | 0.11 | -0.28 | 4.64% | 47.3% | 61.5% | -3.81% | -7.71% | 25.5 days |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average | 2.91 | 4.9 | 2.1 | 0.104 | -0.12 | 3.34% | 23.1% | 46.2% | -5.23% | -0.1% | 11.2 days |
| S120734. Momentum +2.7% in 2 candles · 5m | 3.02 | 6.19 | 1.29 | 0.09 | 0.12 | 8.05% | 38.5% | 46.2% | -3.11% | -3.31% | 34.9 days |
| Y. Random entries (control) | -4.83 | -5.56 | -3.61 | 0.0 | 0.49 | -9.12% | 42.9% | 7.7% | -6.48% | -11.9% | 78.4 days |
| Z. Random entries, quick exits (control) | -8.83 | -9.18 | -9.1 | 0.0 | 0.28 | -20.54% | 17.6% | 7.7% | -7.3% | -12.59% | 90.0 days |
| A. Current bot | -2.1 | -3.3 | -2.23 | 0.0 | 0.3 | -4.19% | 34.1% | 15.4% | -6.74% | -8.23% | 72.9 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N120912 | +38.0% | 100% of 3 | yes | time limit x2: +38.7% |
| X121001 | +31.0% | 100% of 4 | yes | time limit x2: +31.2% |
| X120901 | +28.8% | 100% of 3 | yes | stop x0.75: +25.3% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H121001 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| R121001 | X121001 | market: down or chop | $+2559.22 / $+2403.95 | yes |
| R121002 | N120804 | market: chop | $+0.00 / $+2850.21 | no |
| R121003 | N120816 | market: chop | $+0.00 / $+1575.98 | no |
