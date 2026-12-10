# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-11 to 2026-12-10) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 65 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13436.99 | +34.4% | 83 | 0.92 | 57.8% | 1.69 | -17.3% | -0.06% | 34.45% | — | — | — / — / — | 99.0% (+15%) | active |
| 2 | N121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13145.01 | +31.4% | 82 | 0.91 | 58.5% | 1.62 | -17.3% | -1.19% | 33.03% | — | — | — / — / — | 99.1% (+15%) | retired |
| 3 | N121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12956.04 | +29.6% | 84 | 0.93 | 57.1% | 1.6 | -17.4% | -1.19% | 31.12% | — | — | — / — / — | 99.2% (+10%) | retired |
| 4 | N121009. Contest rules, up market only · sweep: stop x0.75 | 15 min | $12955.00 | +29.6% | 67 | 0.74 | 44.8% | 1.66 | -11.7% | 29.55% | 0.0% | 38.8% | 37.3% | 29.9% / 10.4% / 22.4% | 92.2% (-4%) | retired |
| 5 | MD1. Contest rules, up market only | 15 min | $12920.96 | +29.2% | 67 | 0.74 | 44.8% | 1.65 | -11.7% | 29.21% | 0.0% | 38.8% | 37.3% | 29.9% / 10.4% / 22.4% | 91.9% (-5%) | active |
| 6 | W121004. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · only when VIX fear gauge today -1.1% or more | 5 min | $12757.94 | +27.6% | 36 | 0.4 | 55.6% | 2.45 | -4.7% | 19.73% | 6.55% | 42.9% | 40.0% | 47.2% / 22.2% / 19.4% | 98.5% (+8%) | active |
| 7 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12626.81 | +26.3% | 86 | 0.96 | 60.5% | 1.55 | -16.6% | 1.09% | 24.91% | — | — | — / — / — | 98.6% (+8%) | active |
| 8 | N121012. Contest rules, up market only · sweep: time limit x2 | 15 min | $12575.23 | +25.8% | 55 | 0.61 | 47.3% | 1.64 | -11.4% | 25.75% | 0.0% | 36.4% | 36.4% | 38.2% / 9.1% / 21.8% | 89.4% (-7%) | retired |
| 9 | N121010. Contest rules, up market only · sweep: stop x1.5 | 15 min | $12540.53 | +25.4% | 64 | 0.71 | 45.3% | 1.61 | -12.0% | 25.41% | 0.0% | 39.1% | 29.7% | 31.2% / 6.2% / 20.3% | 87.9% (-10%) | retired |
| 10 | H121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · London, US morning, US afternoon only | 5 min | $12466.75 | +24.7% | 48 | 0.53 | 54.2% | 2.14 | -8.2% | 24.16% | 0.41% | 42.6% | 42.6% | 50.0% / 25.0% / 14.6% | 96.5% (+3%) | retired |
| 11 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12311.04 | +23.1% | 66 | 0.73 | 51.5% | 1.54 | -18.6% | -6.38% | 31.5% | — | — | — / — / — | 94.5% (-1%) | active |
| 12 | N121005. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $12276.72 | +22.8% | 68 | 0.76 | 44.1% | 1.49 | -11.0% | 22.77% | 0.0% | 38.2% | 39.7% | 29.4% / 8.8% / 26.5% | 83.4% (-11%) | retired |
| 13 | N121013. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12250.50 | +22.5% | 87 | 0.97 | 59.8% | 1.47 | -16.8% | 0.62% | 21.74% | — | — | — / — / — | 97.0% (+5%) | retired |
| 14 | N121015. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $12190.48 | +21.9% | 106 | 1.18 | 57.5% | 1.44 | -14.2% | -0.19% | 22.14% | — | — | — / — / — | 97.8% (+4%) | retired |
| 15 | N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $12170.97 | +21.7% | 74 | 0.82 | 48.6% | 1.48 | -8.3% | 21.71% | 0.0% | 41.9% | 36.5% | 33.8% / 14.9% / 17.6% | 90.9% (-5%) | retired |
| 16 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $12031.22 | +20.3% | 62 | 0.69 | 51.6% | 1.71 | -5.1% | 17.79% | 2.14% | 41.0% | 41.0% | 46.0% / 27.0% / 17.5% | 90.5% (-5%) | active |
| 17 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $12001.20 | +20.0% | 74 | 0.82 | 48.6% | 1.36 | -11.1% | 3.81% | 15.61% | — | — | — / — / — | 90.3% (-7%) | active |
| 18 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11971.91 | +19.7% | 28 | 0.31 | 50.0% | 2.1 | -3.8% | 11.68% | 7.2% | 40.7% | 44.4% | 60.7% / 21.4% / 10.7% | 94.5% (-1%) | active |
| 19 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11926.00 | +19.3% | 58 | 0.64 | 43.1% | 1.46 | -20.5% | -13.56% | 37.97% | — | — | — / — / — | 90.1% (-6%) | active |
| 20 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11850.95 | +18.5% | 55 | 0.61 | 40.0% | 1.56 | -5.5% | 16.3% | 1.9% | 46.3% | 33.3% | 50.0% / 25.0% / 16.1% | 87.6% (-7%) | active |
| 21 | N121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11791.29 | +17.9% | 73 | 0.81 | 54.8% | 1.3 | -20.4% | -10.84% | 32.26% | — | — | — / — / — | 87.8% (-10%) | retired |
| 22 | R121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · up/chop market only | 5 min | $11737.88 | +17.4% | 35 | 0.39 | 54.3% | 2.17 | -4.4% | 17.79% | -0.35% | 40.0% | 37.1% | 51.4% / 17.1% / 20.0% | 93.8% (-1%) | retired |
| 23 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11722.40 | +17.2% | 29 | 0.32 | 48.3% | 1.89 | -5.2% | 16.75% | 0.4% | 41.4% | 48.3% | 72.4% / 20.7% / 3.4% | 92.3% (-2%) | active |
| 24 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11627.20 | +16.3% | 20 | 0.22 | 65.0% | 1.55 | -9.9% | 0.0% | 16.27% | — | — | — / — / — | 75.5% (-12%) | new idea (not added) |
| 25 | U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.8% and Bitcoin ETF (IBIT) today -0.4% to +0. · 15m | 15 min | $11585.49 | +15.8% | 12 | 0.13 | 75.0% | 3.55 | -7.6% | 2.37% | 13.17% | — | — | — / — / — | — | new idea (not added) |
| 26 | H121001. Contest rules, up market only · Asia, London, US evening only | 15 min | $11533.73 | +15.3% | 59 | 0.66 | 49.2% | 1.43 | -7.3% | 15.34% | 0.0% | 32.2% | 40.7% | 32.2% / 5.1% / 23.7% | 82.0% (-11%) | retired |
| 27 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11527.08 | +15.3% | 35 | 0.39 | 54.3% | 1.9 | -6.0% | 17.44% | -1.85% | 40.0% | 48.6% | 54.3% / 22.9% / 11.4% | 92.1% (-2%) | active |
| 28 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11522.26 | +15.2% | 108 | 1.2 | 50.9% | 1.27 | -21.9% | -6.87% | 23.72% | — | — | — / — / — | 92.2% (-3%) | active |
| 29 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $11517.64 | +15.2% | 91 | 1.01 | 39.6% | 1.19 | -20.1% | 35.02% | -14.7% | 34.8% | 44.9% | 42.9% / 33.0% / 15.4% | 56.3% (-34%) | active |
| 30 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11470.66 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 1.63% | 12.87% | — | — | — / — / — | 90.0% (-6%) | active |
| 31 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11470.66 | +14.7% | 37 | 0.41 | 51.4% | 1.44 | -12.3% | 1.63% | 12.87% | — | — | — / — / — | 90.0% (-6%) | active |
| 32 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11432.93 | +14.3% | 34 | 0.38 | 67.6% | 3.25 | -3.9% | -1.17% | 15.68% | — | — | — / — / — | 99.6% (+6%) | active |
| 33 | N121011. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $11413.97 | +14.1% | 95 | 1.06 | 44.2% | 1.33 | -11.8% | 14.14% | 0.0% | 36.8% | 32.6% | 28.4% / 7.4% / 22.1% | 74.7% (-15%) | retired |
| 34 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11409.90 | +14.1% | 80 | 0.89 | 46.2% | 1.31 | -20.4% | -6.39% | 21.89% | — | — | — / — / — | 90.2% (-6%) | active |
| 35 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11409.66 | +14.1% | 29 | 0.32 | 62.1% | 1.6 | -10.5% | 0.45% | 13.58% | — | — | — / — / — | 84.5% (-9%) | new idea (not added) |
| 36 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11350.17 | +13.5% | 59 | 0.66 | 44.1% | 1.45 | -7.2% | 17.91% | -3.74% | 41.4% | 46.6% | 49.2% / 22.0% / 15.3% | 83.1% (-9%) | active |
| 37 | S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 15 min | $11278.95 | +12.8% | 17 | 0.19 | 41.2% | 1.18 | -22.2% | 9.54% | 2.96% | 23.5% | 29.4% | 15.8% / 0.0% / 26.3% | — | new idea (not added) |
| 38 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11274.52 | +12.8% | 59 | 0.66 | 44.1% | 1.43 | -6.8% | 17.44% | -4.0% | 36.2% | 48.3% | 49.2% / 20.3% / 15.3% | 82.2% (-9%) | active |
| 39 | N121014. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11267.06 | +12.7% | 81 | 0.9 | 55.6% | 1.21 | -22.3% | -5.69% | 19.47% | — | — | — / — / — | 82.7% (-14%) | retired |
| 40 | S121038. Buy the dip, RSI under 27 · 5m · 4-hour chart · breakeven after 1.5R | 5 min | $11263.35 | +12.6% | 43 | 0.48 | 48.8% | 2.01 | -12.2% | 16.23% | -3.09% | 21.4% | 14.3% | 20.9% / 0.0% / 9.3% | 74.0% (-8%) | new idea (not added) |
| 41 | R121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · up/chop market only | 15 min | $11202.10 | +12.0% | 36 | 0.4 | 52.8% | 1.54 | -10.9% | 3.81% | 7.91% | — | — | — / — / — | 92.0% (-2%) | retired |
| 42 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11195.67 | +12.0% | 30 | 0.33 | 53.3% | 1.69 | -6.1% | 13.28% | -1.17% | 36.7% | 36.7% | 56.7% / 23.3% / 10.0% | 88.2% (-5%) | active |
| 43 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $11163.91 | +11.6% | 50 | 0.56 | 38.0% | 1.31 | -7.5% | 16.75% | -4.38% | 34.7% | 49.0% | 60.0% / 22.0% / 8.0% | 74.7% (-14%) | active |
| 44 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11154.97 | +11.6% | 28 | 0.31 | 50.0% | 1.36 | -12.4% | -8.81% | 22.33% | — | — | — / — / — | 80.2% (-13%) | active |
| 45 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $11152.40 | +11.5% | 41 | 0.46 | 43.9% | 1.33 | -11.3% | 0.0% | 11.52% | — | — | — / — / — | 81.4% (-10%) | active |
| 46 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11077.51 | +10.8% | 37 | 0.41 | 45.9% | 1.32 | -12.5% | -1.94% | 12.97% | — | — | — / — / — | 82.2% (-11%) | active |
| 47 | N121008. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $11041.82 | +10.4% | 70 | 0.78 | 47.1% | 1.23 | -8.3% | 10.42% | 0.0% | 41.4% | 34.3% | 27.1% / 14.3% / 30.0% | 60.7% (-20%) | retired |
| 48 | M. Big breakouts | 5 min | $11029.01 | +10.3% | 49 | 0.54 | 36.7% | 1.24 | -19.9% | 29.98% | -15.15% | 25.5% | 36.2% | 28.6% / 10.2% / 12.2% | 62.2% (-23%) | active |
| 49 | S121028. Daily trend: new 20-day high · 5m | 5 min | $10971.73 | +9.7% | 14 | 0.16 | 28.6% | 1.39 | -21.6% | 9.72% | 0.0% | 14.3% | 35.7% | 35.7% / 0.0% / 21.4% | — | new idea (not added) |
| 50 | Q. Momentum burst | 5 min | $10943.55 | +9.4% | 306 | 3.4 | 44.4% | 1.07 | -23.4% | 18.64% | -7.76% | 38.2% | 40.2% | 34.9% / 6.8% / 37.5% | 48.5% (-40%) | active |
| 51 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $10943.13 | +9.4% | 18 | 0.2 | 55.6% | 1.82 | -6.4% | 1.86% | 7.43% | — | — | — / — / — | — | retired |
| 52 | S120823. Bounce after a 7% drop · 5m | 5 min | $10939.76 | +9.4% | 25 | 0.28 | 52.0% | 1.43 | -12.6% | 20.71% | -9.37% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 65.6% (-16%) | active |
| 53 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10907.45 | +9.1% | 25 | 0.28 | 40.0% | 1.58 | -13.7% | 2.32% | 6.61% | 20.8% | 33.3% | 8.0% / 0.0% / 44.0% | 77.7% (-9%) | active |
| 54 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $10874.15 | +8.7% | 71 | 0.79 | 39.4% | 1.21 | -21.5% | -8.29% | 18.58% | — | — | — / — / — | 81.1% (-12%) | active |
| 55 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $10854.50 | +8.5% | 71 | 0.79 | 39.4% | 1.2 | -22.0% | -8.66% | 18.83% | — | — | — / — / — | 78.1% (-13%) | active |
| 56 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10835.56 | +8.4% | 11 | 0.12 | 72.7% | 2.47 | -8.8% | 0.0% | 8.35% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 57 | SK3. Short: stocks falling, coin turning down | 5 min | $10824.59 | +8.2% | 37 | 0.41 | 43.2% | 1.43 | -12.0% | -5.03% | 13.98% | — | — | — / — / — | 83.3% (-7%) | active |
| 58 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10760.01 | +7.6% | 53 | 0.59 | 43.4% | 1.24 | -8.4% | 13.9% | -5.53% | 40.4% | 38.5% | 50.9% / 18.9% / 15.1% | 66.8% (-15%) | active |
| 59 | D. Looser breakout | 15 min | $10739.40 | +7.4% | 182 | 2.02 | 42.9% | 1.08 | -30.8% | 24.1% | -13.46% | 31.1% | 40.6% | 32.6% / 4.3% / 19.0% | 41.5% (-36%) | active |
| 60 | S121014. Short: Flush bounce: -24% in 3 days · 15m · up market · breakeven after 0.75R | 15 min | $10732.40 | +7.3% | 7 | 0.08 | 71.4% | 2.81 | -8.9% | 7.32% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 61 | S121013. Flush bounce: -23% in 3 days · 5m | 5 min | $10729.78 | +7.3% | 2 | 0.02 | 50.0% | 1.42 | -4.0% | 0.0% | 7.3% | 100.0% | 0.0% | 50.0% / 0.0% / 25.0% | — | new idea (not added) |
| 62 | LA. Contest bot rules, limit buys | 15 min | $10693.63 | +6.9% | 158 | 1.76 | 37.3% | 1.07 | -31.3% | 39.17% | -23.16% | 32.7% | 39.7% | 28.7% / 3.8% / 22.5% | 34.8% (-40%) | active |
| 63 | Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10673.78 | +6.7% | 23 | 0.26 | 52.2% | 1.46 | -9.9% | -2.76% | 9.77% | — | — | — / — / — | 73.8% (-8%) | new idea (not added) |
| 64 | Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10651.34 | +6.5% | 42 | 0.47 | 61.9% | 1.33 | -5.9% | 4.86% | 1.58% | — | — | — / — / — | 80.6% (-8%) | new idea (not added) |
| 65 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10646.35 | +6.5% | 150 | 1.67 | 40.0% | 1.07 | -29.3% | 32.5% | -19.65% | 39.9% | 37.2% | 35.1% / 3.3% / 26.5% | 30.3% (-42%) | active |
| 66 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10631.79 | +6.3% | 50 | 0.56 | 40.0% | 1.22 | -13.3% | 15.73% | -8.13% | 49.0% | 42.9% | 38.0% / 14.0% / 26.0% | 63.6% (-16%) | active |
| 67 | E. Looser breakout, every 5 min | 5 min | $10567.87 | +5.7% | 191 | 2.12 | 39.8% | 1.05 | -31.1% | 27.69% | -17.24% | 34.9% | 34.9% | 30.6% / 5.7% / 20.2% | 34.8% (-43%) | active |
| 68 | K. Current entries, wide exits | 15 min | $10454.54 | +4.5% | 124 | 1.38 | 37.9% | 1.05 | -32.3% | 32.6% | -21.15% | 26.8% | 39.0% | 28.6% / 1.6% / 26.2% | 33.4% (-44%) | active |
| 69 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10273.68 | +2.7% | 35 | 0.39 | 62.9% | 2.0 | -2.4% | -1.41% | 4.21% | — | — | — / — / — | 94.7% (-0%) | active |
| 70 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10191.77 | +1.9% | 43 | 0.48 | 39.5% | 1.05 | -12.0% | 3.45% | -1.48% | — | — | — / — / — | 56.3% (-22%) | active |
| 71 | S120731. Bounce after a 8% drop · 5m | 5 min | $10067.33 | +0.7% | 35 | 0.39 | 42.9% | 1.03 | -11.5% | 3.33% | -2.57% | 42.9% | 45.7% | 34.3% / 34.3% / 25.7% | 45.8% (-20%) | active |
| 72 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10057.73 | +0.6% | 6 | 0.07 | 66.7% | 2.59 | -0.7% | 0.58% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 73 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10049.88 | +0.5% | 35 | 0.39 | 31.4% | 1.02 | -14.7% | 7.69% | -6.68% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 43.8% (-19%) | active |
| 74 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10028.09 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.28% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 75 | U. Bounce after a drop | 5 min | $10027.42 | +0.3% | 163 | 1.81 | 41.1% | 1.0 | -21.6% | -0.03% | 0.3% | 46.0% | 38.7% | 36.0% / 26.2% / 24.4% | 55.2% (-33%) | active |
| 76 | TD1. Daily trend: new 20-day high | 15 min | $10018.63 | +0.2% | 18 | 0.2 | 33.3% | 1.01 | -18.9% | 0.19% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 77 | L. Current bot, only when Bitcoin is trending up | 15 min | $10015.44 | +0.1% | 75 | 0.83 | 36.0% | 1.0 | -26.6% | 15.51% | -13.3% | 27.4% | 45.2% | 26.7% / 10.7% / 26.7% | 30.3% (-31%) | active |
| 78 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 79 | MD2. Short: contest rules upside down, down market only | 15 min | $9994.34 | -0.1% | 80 | 0.89 | 47.5% | 1.01 | -12.5% | 0.0% | -0.06% | — | — | — / — / — | 54.2% (-18%) | active |
| 80 | I. Volume spike | 5 min | $9958.66 | -0.4% | 62 | 0.69 | 38.7% | 0.99 | -11.9% | 8.85% | -8.51% | 39.3% | 45.9% | 43.5% / 41.9% / 4.8% | 32.6% (-30%) | active |
| 81 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $9920.58 | -0.8% | 35 | 0.39 | 40.0% | 0.97 | -12.4% | 2.84% | -3.53% | 42.9% | 48.6% | 37.1% / 34.3% / 22.9% | 40.6% (-22%) | active |
| 82 | SC. Short: volume dump | 5 min | $9914.17 | -0.9% | 119 | 1.32 | 45.4% | 0.98 | -12.0% | -4.79% | 4.13% | — | — | — / — / — | 54.2% (-23%) | active |
| 83 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9896.53 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.03% | — | — | — / — / — | — | active |
| 84 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9865.59 | -1.3% | 109 | 1.21 | 49.5% | 0.96 | -10.1% | -3.65% | 2.39% | — | — | — / — / — | 49.5% (-16%) | active |
| 85 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9864.68 | -1.4% | 120 | 1.33 | 45.8% | 0.96 | -13.0% | -7.69% | 6.86% | — | — | — / — / — | 49.5% (-17%) | active |
| 86 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9842.36 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.03% | -1.55% | — | — | — / — / — | — | active |
| 87 | B. Current bot, looks every 5 min | 5 min | $9692.97 | -3.1% | 182 | 2.02 | 36.3% | 0.97 | -36.2% | 22.44% | -20.84% | 35.6% | 37.8% | 29.5% / 6.6% / 23.5% | 14.1% (-51%) | active |
| 88 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9631.54 | -3.7% | 7 | 0.08 | 57.1% | 0.25 | -8.0% | -4.25% | 0.59% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 89 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $9508.99 | -4.9% | 26 | 0.29 | 34.6% | 0.76 | -17.4% | 5.6% | -9.96% | 50.0% | 42.3% | 34.6% / 23.1% / 30.8% | 30.5% (-21%) | active |
| 90 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $9470.18 | -5.3% | 89 | 0.99 | 30.3% | 0.92 | -22.0% | 4.8% | -9.63% | 50.0% | 42.0% | 40.4% / 28.1% / 15.7% | 23.8% (-37%) | active |
| 91 | CF2. Short: crowded longs | 15 min | $9419.82 | -5.8% | 122 | 1.36 | 46.7% | 0.89 | -20.7% | -9.07% | 3.6% | — | — | — / — / — | 27.9% (-31%) | active |
| 92 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $9279.98 | -7.2% | 49 | 0.54 | 28.6% | 0.23 | -7.2% | -5.45% | -1.85% | 12.2% | 30.6% | 18.4% / 0.0% / 28.6% | 0.1% (-11%) | active |
| 93 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9238.56 | -7.6% | 34 | 0.38 | 26.5% | 0.8 | -16.6% | 1.01% | -8.54% | 44.1% | 38.2% | 35.3% / 35.3% / 23.5% | 32.7% (-30%) | active |
| 94 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $9025.10 | -9.8% | 96 | 1.07 | 29.2% | 0.86 | -25.9% | -1.52% | -8.36% | 50.5% | 40.0% | 41.7% / 40.6% / 10.4% | 16.8% (-39%) | active |
| 95 | PF3. Contest rules, futures fees | 15 min | $9007.49 | -9.9% | 169 | 1.88 | 35.5% | 0.9 | -39.1% | 28.05% | -29.66% | 31.7% | 41.3% | 27.6% / 5.3% / 23.5% | 9.8% (-55%) | active |
| 96 | SA. Short: contest rules upside down | 15 min | $8846.80 | -11.5% | 163 | 1.81 | 47.2% | 0.85 | -20.9% | -17.65% | 7.42% | — | — | — / — / — | 28.7% (-36%) | active |
| 97 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $8810.29 | -11.9% | 192 | 2.13 | 46.4% | 0.87 | -29.3% | -18.23% | 7.74% | — | — | — / — / — | 41.1% (-34%) | active |
| 98 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $8661.82 | -13.4% | 90 | 1.0 | 28.9% | 0.79 | -28.3% | -7.07% | -6.8% | 49.4% | 39.3% | 40.0% / 35.6% / 14.4% | 10.7% (-43%) | active |
| 99 | F. Breakout, no filters | 15 min | $8654.15 | -13.5% | 184 | 2.04 | 39.7% | 0.86 | -31.1% | 7.13% | -19.22% | 30.2% | 37.4% | 24.2% / 4.3% / 21.5% | 13.2% (-47%) | retired |
| 100 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $8628.74 | -13.7% | 99 | 1.1 | 27.3% | 0.8 | -29.4% | -6.03% | -8.18% | 50.0% | 38.8% | 41.4% / 42.4% / 8.1% | 10.3% (-44%) | retired |
| 101 | SR. Short: random entries (control) | 5 min | $8600.14 | -14.0% | 327 | 3.63 | 49.5% | 0.85 | -32.0% | -24.41% | 13.78% | — | — | — / — / — | 40.3% (-35%) | active |
| 102 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $7821.97 | -21.8% | 51 | 0.57 | 33.3% | 0.62 | -36.1% | -2.74% | -19.57% | 29.4% | 31.4% | 9.6% / 0.0% / 36.5% | 6.3% (-46%) | active |
| 103 | SD. Short: falling momentum | 5 min | $7686.38 | -23.1% | 253 | 2.81 | 43.1% | 0.76 | -32.6% | -19.49% | -4.52% | — | — | — / — / — | 8.9% (-50%) | active |
| 104 | CF1. Short squeeze: crowded shorts | 15 min | $7596.11 | -24.0% | 239 | 2.66 | 41.4% | 0.75 | -40.7% | 2.92% | -26.2% | 36.0% | 32.2% | 18.7% / 0.4% / 25.7% | 2.8% (-54%) | active |
| 105 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $7016.55 | -29.8% | 302 | 3.36 | 42.7% | 0.67 | -40.8% | -35.71% | 9.14% | — | — | — / — / — | 6.3% (-51%) | active |
| 106 | L7. Random entries, limit buys (control) | 5 min | $6651.26 | -33.5% | 344 | 3.82 | 40.1% | 0.71 | -45.4% | -10.26% | -25.88% | 27.9% | 35.0% | 22.3% / 0.6% / 29.8% | 0.0% (-72%) | active |
| 107 | Y. Random entries (control) | 5 min | $6198.35 | -38.0% | 347 | 3.86 | 38.0% | 0.66 | -46.5% | -9.38% | -31.6% | 29.2% | 32.7% | 24.1% / 1.1% / 26.1% | 0.2% (-69%) | active |
| 108 | Z. Random entries, quick exits (control) | 5 min | $4581.26 | -54.2% | 1176 | 13.07 | 25.8% | 0.58 | -54.7% | -34.7% | -29.85% | 25.5% | 30.3% | 17.9% / 0.5% / 20.9% | 0.0% (-91%) | active |
| 109 | A. Current bot | 15 min | $382.71 | -23.5% | 202 | 2.24 | 33.2% | 0.81 | -43.4% | 2.14% | -25.06% | 34.2% | 37.7% | 27.5% / 7.4% / 24.0% | 2.2% (-68%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.74% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 24 | 45.8% | +7.47% | +7.02% | +0.12% / +7.32% | 79.2% | 6.55 | +3.66% | +8.4% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 49 | 51.0% | +5.73% | +5.33% | +0.84% / +6.33% | 61.2% | 3.69 | +1.65% | +9.1% | wins raw and in its run |
| S121013. Flush bounce: -23% in 3 days · 5m | 3 | 66.7% | +4.34% | +3.86% | — / +3.86% | 66.7% | 2.87 | +1.51% | +7.3% | beats random, not enough to win |
| S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 47 | 36.2% | +3.43% | +3.01% | +3.69% / +2.90% | 51.1% | 1.75 | +1.96% | +12.8% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.87% | +1.16% / +3.01% | 67.6% | 3.27 | +1.89% | +14.3% | wins raw and in its run |
| R121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 90 | 20.0% | +1.93% | +1.46% | +1.46% / — | 58.9% | 1.89 | +1.30% | +9.4% | beats random, not enough to win |
| W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 141 | 76.6% | +1.72% | +1.31% | +0.75% / +2.96% | 57.4% | 1.7 | +0.74% | +15.2% | wins raw and in its run |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average unde | 125 | 9.6% | +1.75% | +1.24% | +2.72% / +0.19% | 54.4% | 1.42 | +3.50% | +15.8% | wins raw and in its run |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 604 | 12.1% | +1.68% | +1.22% | +0.41% / +2.98% | 57.9% | 1.59 | +0.85% | +17.9% | wins raw and in its run |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 51 | 66.7% | +1.57% | +1.20% | -0.49% / +2.95% | 35.3% | 1.37 | -0.46% | -7.6% | **hidden winner** |
| Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 249 | 9.2% | +1.61% | +1.18% | +0.69% / +2.92% | 57.4% | 1.93 | +0.65% | +6.7% | wins raw and in its run |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 456 | 12.7% | +1.57% | +1.11% | -0.17% / +3.14% | 46.1% | 1.51 | +1.15% | +19.3% | wins raw and in its run |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 638 | 12.9% | +1.54% | +1.10% | +0.50% / +2.23% | 58.6% | 1.57 | +1.34% | +31.4% | wins raw and in its run |
| TD1. Daily trend: new 20-day high | 44 | 40.9% | +1.44% | +1.05% | +1.05% / — | 38.6% | 1.26 | +0.47% | +0.2% | beats random, not enough to win |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 673 | 12.5% | +1.45% | +1.00% | +0.47% / +2.06% | 57.8% | 1.56 | +1.20% | +29.6% | wins raw and in its run |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 665 | 12.5% | +1.43% | +0.99% | +0.46% / +2.06% | 57.4% | 1.53 | +1.39% | +34.4% | wins raw and in its run |
| N121014. Short: early signs of a drop: S&P 500 over the last hour (ma | 685 | 11.8% | +1.29% | +0.84% | +0.05% / +2.56% | 55.6% | 1.45 | +0.64% | +12.7% | wins raw and in its run |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 516 | 13.8% | +1.21% | +0.76% | -0.27% / +2.44% | 48.3% | 1.41 | +0.61% | +8.7% | wins raw and in its run |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 104 | 28.8% | +1.16% | +0.76% | +0.76% / — | 40.4% | 1.38 | +1.53% | +12.0% | beats random, not enough to win |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 509 | 13.0% | +1.19% | +0.73% | -0.07% / +2.05% | 49.1% | 1.35 | +1.14% | +23.1% | wins raw and in its run |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 515 | 13.8% | +1.18% | +0.73% | -0.31% / +2.44% | 48.3% | 1.39 | +0.59% | +8.5% | wins raw and in its run |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 734 | 11.9% | +1.16% | +0.72% | +0.16% / +1.84% | 55.7% | 1.43 | +0.93% | +22.5% | wins raw and in its run |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 726 | 11.8% | +1.15% | +0.71% | +0.14% / +1.85% | 55.6% | 1.41 | +1.08% | +26.3% | wins raw and in its run |
| SK3. Short: stocks falling, coin turning down | 418 | 8.9% | +1.14% | +0.71% | -0.78% / +2.21% | 47.4% | 1.51 | +0.89% | +8.2% | wins raw and in its run |
| R121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 153 | 22.9% | +1.07% | +0.68% | +0.68% / — | 37.3% | 1.36 | +1.93% | +17.4% | beats random, not enough to win |
| Z. Random entries, quick exits (control) | 3504 | 33.6% | -0.09% | -0.50% | -0.41% / -0.66% | 28.3% | 0.52 | -0.51% | -54.2% | beats random, not enough to win |
| Y. Random entries (control) | 1752 | 19.8% | -0.32% | -0.74% | -0.49% / -1.19% | 37.9% | 0.61 | -0.70% | -38.0% | no better than random |
| A. Current bot | 1443 | 14.0% | -0.52% | -1.22% | -0.97% / -1.94% | 30.7% | 0.49 | -0.78% | -23.5% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.0%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.18% / +3.03% | target 2R, stop x2 | +2.47% / +4.26% | +1.32% | +3.48% / +5.03% / +4.26% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.06% / +0.85% | target 2R, stop x2 | +2.58% / +3.75% | +1.32% | +1.92% / +4.46% / +3.75% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.33% / +2.94% | -0.20% / +3.09% | target 1.5R, stop x2 | +0.32% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.57% / — | +1.92% / — | hold 12h | +2.90% / — | — | — / — / — |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.46% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +2.94% | +0.74% / +3.09% | target 1.5R, stop x2 | +0.46% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| SK3. Short: stocks falling, coin turning down | 37 | 68.2% | -0.33% / +4.17% | -0.93% / +3.03% | target 2R, 12h | +0.69% / +1.22% | -0.13% | +1.22% / -0.13% / +1.84% |
| N121015. Short: early signs of a drop: S&P 500 over the last hour (ma | 107 | 67.1% | +0.71% / +2.88% | +0.33% / +1.46% | target 1R, stop x1.5 | +0.90% / +2.47% | -0.02% | +2.33% / +2.47% / +5.41% |
| S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m ·  | 29 | 66.7% | +0.43% / +3.76% | +0.83% / +2.37% | target 2R, stop x1.5 | +2.20% / +3.99% | +0.30% | +3.70% / +3.99% / +3.86% |
| Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 44 | 66.7% | +1.07% / +2.16% | +0.68% / +0.10% | target 1R, stop x1.5 | +1.52% / +1.24% | -0.38% | +1.40% / +1.24% / +2.15% |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | 65.4% | +4.80% / +3.11% | +2.61% / +1.54% | hold 24h | +4.75% / +1.15% | -0.62% | +1.15% / +1.63% / -0.16% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 88 | 65.1% | +0.54% / +3.21% | +0.58% / +1.97% | target 1R, stop x1.5 | +0.90% / +1.93% | +0.32% | +2.05% / +1.93% / +4.16% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 50 | 64.4% | +2.01% / +0.02% | +1.16% / -0.17% | hold 12h | +2.58% / -0.64% | -0.65% | -0.64% / -0.34% / -0.46% |
| R121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 36 | 63.6% | -0.08% / — | +1.26% / — | target 2R, stop x1.5 | +2.08% / — | — | — / — / — |
| Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 25 | 63.6% | +0.03% / +4.76% | -0.18% / +4.57% | target 1R, stop x2 | -0.01% / +4.27% | +0.22% | +4.27% / +2.21% / +4.27% |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 89 | 63.5% | +0.54% / +3.43% | +0.54% / +1.59% | target 1.5R, stop x1.5 | +1.10% / +2.87% | +0.34% | +2.33% / +2.87% / +2.84% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 120 | 63.1% | +0.33% / +3.31% | -0.12% / +0.31% | target 1.5R, stop x1.5 | +0.75% / +3.28% | +0.39% | +2.49% / +3.28% / +3.56% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 63.0% | +2.25% / — | +1.53% / — | hold 12h | +2.27% / — | — | — / — / — |
| S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 76 | 62.0% | +0.09% / +1.73% | +0.98% / +0.84% | target 3R, stop x1.5 | +2.23% / +2.75% | -0.53% | +0.84% / +2.75% / +3.09% |
| S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour c | 22 | 61.5% | -2.27% / +1.70% | -3.16% / +2.81% | hold 1h | +0.17% / +0.24% | +0.76% | +0.24% / +0.24% / +0.24% |
| A. Current bot | 204 | 45.9% | +0.35% / -2.38% | -0.22% / -2.06% | hold 12h, stop x1.5 | -0.10% / -2.39% | -1.31% | -2.44% / -2.39% / -3.51% |
| Z. Random entries, quick exits (control) | 1179 | 42.7% | +0.13% / -0.80% | -0.45% / -0.64% | hold 24h, stop x2 | -0.41% / -1.27% | -0.59% | -0.59% / -0.80% / -1.27% |
| Y. Random entries (control) | 350 | 41.3% | +0.38% / -0.97% | -0.37% / -1.24% | hold 24h, stop x1.5 | -0.09% / -1.50% | -0.59% | -1.43% / -1.50% / -1.33% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 83 | +4.66% | +1.91% | 45.0% | 6.0% | 3.6% | 8.3% | 16.0 |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.71% | +1.87% | 43.9% | 6.1% | 3.7% | 8.3% | 16.0 |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | +4.52% | +1.70% | 41.7% | 7.1% | 4.8% | 14.6% | 15.0 |
| N121009. Contest rules, up market only · sweep: stop x0.75 | 67 | +5.90% | +1.43% | 24.6% | 11.9% | 3.0% | 6.7% | 5.6 |
| MD1. Contest rules, up market only | 67 | +5.90% | +1.42% | 24.4% | 11.9% | 3.0% | 6.7% | 5.6 |
| W121004. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 36 | +10.11% | +3.50% | 37.0% | 22.2% | 2.8% | 5.0% | 8.7 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | +4.41% | +1.58% | 38.8% | 11.6% | 3.5% | 9.6% | 16.0 |
| N121012. Contest rules, up market only · sweep: time limit x2 | 55 | +6.41% | +1.48% | 24.2% | 12.7% | 3.6% | 11.5% | 6.8 |
| N121010. Contest rules, up market only · sweep: stop x1.5 | 64 | +5.59% | +1.20% | 21.9% | 12.5% | 4.7% | 3.4% | 6.8 |
| H121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 48 | +8.93% | +2.30% | 28.6% | 33.3% | 4.2% | 3.8% | 5.9 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 66 | +5.29% | +1.80% | 35.1% | 13.6% | 10.6% | 17.6% | 17.7 |
| N121005. Contest rules, up market only · sweep: breakout_lookback 20  | 68 | +5.68% | +1.07% | 19.6% | 13.2% | 2.9% | 3.3% | 4.8 |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | +4.29% | +1.40% | 35.7% | 11.5% | 3.4% | 15.4% | 15.0 |
| N121015. Short: early signs of a drop: S&P 500 over the last hour (ma | 106 | +3.92% | +1.16% | 33.2% | 8.5% | 2.8% | 1.6% | 8.8 |
| N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 74 | +5.47% | +1.11% | 20.7% | 16.2% | 2.7% | 5.6% | 6.8 |
| BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 62 | +7.77% | +1.54% | 23.5% | 33.9% | 4.8% | 6.2% | 5.4 |
| S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 74 | +7.37% | +1.57% | 22.8% | 33.8% | 13.5% | 5.6% | 23.3 |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | +6.53% | +2.40% | 36.7% | 21.4% | 14.3% | 7.1% | 2.5 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 58 | +6.88% | +1.97% | 29.6% | 24.1% | 20.7% | 24.0% | 19.7 |
| S120734. Momentum +2.7% in 2 candles · 5m | 55 | +8.69% | +1.60% | 21.3% | 29.1% | 18.2% | 4.5% | 5.4 |
| Y. Random entries (control) | 347 | +3.12% | -0.40% | -8.4% | 10.1% | 2.6% | 7.6% | 6.2 |
| Z. Random entries, quick exits (control) | 1176 | +1.48% | -0.20% | -6.8% | 0.9% | 0.0% | 0.7% | 1.8 |
| A. Current bot | 202 | +4.10% | -0.28% | 0.6% | 16.8% | 5.0% | 13.4% | 4.2 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (30); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W121004. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.99 | 8.93 | 2.15 | 0.471 | 0.13 | 10.17% | 31.9% | 53.8% | -3.47% | -2.64% | 23.8 days |
| H121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.85 | 8.46 | 1.77 | 0.439 | 0.1 | 8.9% | 40.7% | 53.8% | -3.02% | -3.15% | 38.5 days |
| N121004. Short: early signs of a drop: S&P 500 over the last hou | 3.44 | 6.69 | 2.46 | 0.356 | -0.3 | 5.15% | 50.5% | 69.2% | -3.66% | -7.73% | 48.0 days |
| R121002. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.4 | 7.55 | 1.43 | 0.341 | 0.06 | 6.32% | 26.4% | 23.1% | -2.03% | -1.0% | 55.7 days |
| N121001. Short: early signs of a drop: S&P 500 over the last hou | 3.25 | 6.36 | 2.37 | 0.319 | -0.31 | 4.53% | 48.4% | 69.2% | -3.66% | -7.89% | 45.4 days |
| N121009. Contest rules, up market only · sweep: stop x0.75 | 3.13 | 7.67 | 1.43 | 0.279 | 0.1 | 10.45% | 16.5% | 23.1% | -3.29% | -6.01% | 72.8 days |
| N121005. Contest rules, up market only · sweep: breakout_lookbac | 2.74 | 5.63 | 1.07 | 0.225 | 0.14 | 9.18% | 18.7% | 23.1% | -3.31% | -6.52% | 70.9 days |
| N121015. Short: early signs of a drop: S&P 500 over the last hou | 2.59 | 4.73 | 1.95 | 0.211 | -0.31 | 2.47% | 42.9% | 61.5% | -3.74% | -6.23% | 31.8 days |
| N121013. Short: early signs of a drop: S&P 500 over the last hou | 2.59 | 4.95 | 1.98 | 0.206 | -0.3 | 2.78% | 45.1% | 61.5% | -3.66% | -7.89% | 45.2 days |
| N121010. Contest rules, up market only · sweep: stop x1.5 | 2.66 | 6.56 | 1.15 | 0.196 | 0.06 | 8.85% | 15.4% | 23.1% | -3.29% | -6.23% | 72.8 days |
| N121012. Contest rules, up market only · sweep: time limit x2 | 2.63 | 6.44 | 1.25 | 0.19 | 0.13 | 9.95% | 16.5% | 23.1% | -3.74% | -6.41% | 72.8 days |
| N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1. | 2.53 | 5.29 | 1.27 | 0.189 | 0.16 | 9.25% | 18.7% | 23.1% | -4.44% | -4.02% | 70.9 days |
| N120912. Short: early signs of a drop: S&P 500 over the last hou | 3.71 | 7.32 | 2.6 | 0.187 | -0.3 | 5.92% | 50.5% | 69.2% | -3.66% | -7.73% | 45.2 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 2.59 | 5.99 | 1.04 | 0.187 | -0.03 | 2.59% | 14.3% | 23.1% | -1.71% | -1.53% | 37.7 days |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · | 3.52 | 8.0 | 1.66 | 0.146 | 0.03 | 6.51% | 26.4% | 61.5% | -2.2% | -1.45% | 22.1 days |
| R121003. Short: Moving-average cross, any trend, Bitcoin-up only | 1.86 | 3.05 | 1.38 | 0.125 | -0.11 | 2.38% | 31.9% | 46.2% | -4.09% | -2.35% | 31.2 days |
| N121002. Short: early signs of a drop: S&P 500 over the last hou | 1.91 | 3.38 | 1.26 | 0.124 | -0.35 | 0.91% | 48.4% | 53.8% | -3.71% | -10.38% | 61.3 days |
| H121001. Contest rules, up market only · Asia, London, US evenin | 2.03 | 4.12 | 0.89 | 0.124 | 0.08 | 6.24% | 18.7% | 23.1% | -3.39% | -2.67% | 70.9 days |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average | 2.86 | 4.81 | 2.1 | 0.116 | -0.12 | 3.27% | 23.1% | 46.2% | -5.23% | -0.32% | 11.0 days |
| BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.05 | 6.2 | 1.37 | 0.108 | 0.12 | 8.08% | 45.1% | 38.5% | -3.12% | -2.21% | 48.8 days |
| Y. Random entries (control) | -4.51 | -5.26 | -3.37 | 0.0 | 0.5 | -7.9% | 42.9% | 7.7% | -6.86% | -11.97% | 76.0 days |
| Z. Random entries, quick exits (control) | -8.78 | -9.09 | -9.44 | 0.0 | 0.28 | -21.09% | 15.4% | 7.7% | -8.24% | -13.66% | 89.9 days |
| A. Current bot | -1.94 | -3.06 | -2.17 | 0.0 | 0.3 | -3.58% | 35.2% | 15.4% | -6.69% | -8.16% | 72.8 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N120912 | +34.4% | 100% of 3 | yes | time limit x2: +31.4% |
| MD1 | +29.2% | 100% of 8 | yes | breakout_lookback 20 -> 27: +35.3% |
| X120901 | +26.3% | 100% of 3 | yes | stop x0.75: +22.5% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H121001 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H121002 | BE1 | London (2-8 AM ET), US morning (8 AM-12 PM ET), US afternoon (12-4 PM ET) | $+166.07 / $+342.26 | no |
| R121001 | N120816 | market: chop | $+0.00 / $+1933.66 | no |
| R121002 | BE1 | market: up or chop | $+0.00 / $+342.26 | no |
| R121003 | S121015 | market: up or chop | $+0.00 / $+823.72 | no |
