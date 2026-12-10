# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-11 to 2026-12-10) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 66 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13347.84 | +33.5% | 81 | 0.9 | 59.3% | 1.66 | -14.6% | 3.43% | 29.06% | — | — | — / — / — | 99.2% (+15%) | active |
| 2 | N121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13146.27 | +31.5% | 78 | 0.87 | 60.3% | 1.62 | -14.6% | 2.51% | 28.24% | — | — | — / — / — | 98.8% (+10%) | retired |
| 3 | N121009. Contest rules, up market only · sweep: stop x0.75 | 15 min | $12956.32 | +29.6% | 67 | 0.74 | 43.3% | 1.66 | -11.8% | 29.56% | 0.0% | 38.8% | 37.3% | 28.4% / 10.4% / 22.4% | 91.8% (-4%) | retired |
| 4 | MD1. Contest rules, up market only | 15 min | $12920.76 | +29.2% | 67 | 0.74 | 43.3% | 1.64 | -11.8% | 29.21% | 0.0% | 38.8% | 37.3% | 28.4% / 10.4% / 22.4% | 91.6% (-4%) | active |
| 5 | N121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12863.54 | +28.6% | 82 | 0.91 | 58.5% | 1.57 | -14.7% | 2.82% | 25.11% | — | — | — / — / — | 98.0% (+6%) | retired |
| 6 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12751.58 | +27.5% | 84 | 0.93 | 60.7% | 1.56 | -13.8% | 3.97% | 22.65% | — | — | — / — / — | 97.5% (+6%) | active |
| 7 | N121010. Contest rules, up market only · sweep: stop x1.5 | 15 min | $12610.28 | +26.1% | 64 | 0.71 | 43.8% | 1.63 | -12.1% | 26.1% | 0.0% | 39.1% | 29.7% | 29.7% / 6.2% / 20.3% | 88.3% (-9%) | retired |
| 8 | N121012. Contest rules, up market only · sweep: time limit x2 | 15 min | $12534.26 | +25.3% | 55 | 0.61 | 47.3% | 1.62 | -10.9% | 25.34% | 0.0% | 36.4% | 36.4% | 36.4% / 9.1% / 21.8% | 89.1% (-8%) | retired |
| 9 | N121005. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $12369.06 | +23.7% | 68 | 0.76 | 42.6% | 1.52 | -10.6% | 23.69% | 0.0% | 38.2% | 39.7% | 27.9% / 8.8% / 26.5% | 84.5% (-9%) | retired |
| 10 | N121013. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12317.38 | +23.2% | 85 | 0.94 | 60.0% | 1.47 | -13.9% | 3.57% | 18.93% | — | — | — / — / — | 95.9% (+2%) | retired |
| 11 | N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $12235.56 | +22.4% | 74 | 0.82 | 47.3% | 1.49 | -7.9% | 22.36% | 0.0% | 41.9% | 36.5% | 32.4% / 14.9% / 17.6% | 91.6% (-4%) | retired |
| 12 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12142.18 | +21.4% | 65 | 0.72 | 50.8% | 1.47 | -18.5% | -6.55% | 29.93% | — | — | — / — / — | 93.6% (-2%) | active |
| 13 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11934.87 | +19.4% | 28 | 0.31 | 50.0% | 2.09 | -3.8% | 10.71% | 7.8% | 40.7% | 44.4% | 60.7% / 21.4% / 10.7% | 93.3% (-2%) | active |
| 14 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11881.62 | +18.8% | 57 | 0.63 | 45.6% | 1.44 | -20.5% | -13.62% | 37.56% | — | — | — / — / — | 87.4% (-8%) | active |
| 15 | N121015. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $11848.97 | +18.5% | 103 | 1.14 | 58.3% | 1.37 | -12.4% | 0.35% | 18.08% | — | — | — / — / — | 95.1% (+0%) | retired |
| 16 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $11691.79 | +16.9% | 73 | 0.81 | 49.3% | 1.3 | -11.6% | 4.13% | 12.28% | — | — | — / — / — | 87.0% (-10%) | active |
| 17 | U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.8% and Bitcoin ETF (IBIT) today -0.4% to +0. · 15m | 15 min | $11687.13 | +16.9% | 12 | 0.13 | 75.0% | 3.48 | -7.6% | 3.26% | 13.18% | — | — | — / — / — | — | new idea (not added) |
| 18 | H121001. Contest rules, up market only · Asia, London, US evening only | 15 min | $11641.29 | +16.4% | 60 | 0.67 | 46.7% | 1.46 | -7.5% | 16.41% | 0.0% | 31.7% | 40.0% | 31.7% / 5.0% / 23.3% | 80.7% (-12%) | retired |
| 19 | N121011. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $11562.38 | +15.6% | 95 | 1.06 | 44.2% | 1.36 | -11.1% | 15.62% | 0.0% | 36.8% | 32.6% | 27.4% / 7.4% / 22.1% | 77.1% (-15%) | retired |
| 20 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11533.84 | +15.3% | 62 | 0.69 | 50.0% | 1.5 | -7.2% | 16.82% | -1.27% | 41.0% | 41.0% | 46.8% / 27.4% / 16.1% | 84.1% (-9%) | active |
| 21 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11528.95 | +15.3% | 20 | 0.22 | 60.0% | 1.42 | -10.3% | 0.0% | 15.29% | — | — | — / — / — | 71.8% (-13%) | new idea (not added) |
| 22 | R121003. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · up/chop market only | 5 min | $11526.81 | +15.3% | 35 | 0.39 | 54.3% | 1.94 | -5.0% | 16.82% | -1.33% | 40.0% | 37.1% | 51.4% / 17.1% / 20.0% | 89.7% (-4%) | retired |
| 23 | H121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $11523.45 | +15.2% | 43 | 0.48 | 53.5% | 1.51 | -10.0% | 5.31% | 9.42% | — | — | — / — / — | 89.8% (-5%) | retired |
| 24 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11510.55 | +15.1% | 29 | 0.32 | 48.3% | 1.77 | -5.2% | 14.86% | 0.21% | 41.4% | 48.3% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 25 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 3.22% | 11.47% | — | — | — / — / — | 90.3% (-5%) | active |
| 26 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 3.22% | 11.47% | — | — | — / — / — | 90.3% (-5%) | active |
| 27 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11461.73 | +14.6% | 55 | 0.61 | 40.0% | 1.44 | -7.1% | 14.42% | 0.17% | 46.3% | 33.3% | 50.9% / 25.5% / 14.5% | 78.6% (-11%) | active |
| 28 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11436.71 | +14.4% | 29 | 0.32 | 62.1% | 1.61 | -10.5% | 2.06% | 12.05% | — | — | — / — / — | 84.8% (-8%) | new idea (not added) |
| 29 | N121014. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11388.82 | +13.9% | 79 | 0.88 | 55.7% | 1.22 | -20.8% | -2.94% | 17.34% | — | — | — / — / — | 80.8% (-14%) | retired |
| 30 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11348.37 | +13.5% | 78 | 0.87 | 47.4% | 1.28 | -19.1% | -5.43% | 20.0% | — | — | — / — / — | 87.3% (-8%) | active |
| 31 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11335.40 | +13.3% | 35 | 0.39 | 54.3% | 1.74 | -7.2% | 16.18% | -2.43% | 40.0% | 48.6% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 32 | N121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11308.65 | +13.1% | 72 | 0.8 | 54.2% | 1.21 | -21.7% | -11.19% | 27.33% | — | — | — / — / — | 80.1% (-12%) | retired |
| 33 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11197.42 | +12.0% | 106 | 1.18 | 50.9% | 1.2 | -24.0% | -9.74% | 24.05% | — | — | — / — / — | 89.8% (-6%) | active |
| 34 | M. Big breakouts | 5 min | $11193.99 | +11.9% | 48 | 0.53 | 37.5% | 1.31 | -19.4% | 31.68% | -14.99% | 25.5% | 36.2% | 28.6% / 10.2% / 12.2% | 65.5% (-22%) | active |
| 35 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11183.54 | +11.8% | 28 | 0.31 | 50.0% | 1.37 | -12.4% | -7.8% | 21.29% | — | — | — / — / — | 81.0% (-12%) | active |
| 36 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11116.51 | +11.2% | 37 | 0.41 | 45.9% | 1.33 | -12.5% | -0.27% | 11.47% | — | — | — / — / — | 82.8% (-11%) | active |
| 37 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11112.10 | +11.1% | 59 | 0.66 | 44.1% | 1.37 | -7.9% | 16.18% | -4.35% | 36.2% | 48.3% | 49.2% / 20.3% / 15.3% | 78.8% (-11%) | active |
| 38 | S121038. Buy the dip, RSI under 27 · 5m · 4-hour chart · breakeven after 1.5R | 5 min | $11086.58 | +10.9% | 44 | 0.49 | 50.0% | 1.76 | -12.8% | 15.06% | -3.65% | 20.9% | 14.0% | 20.5% / 0.0% / 9.1% | 67.2% (-10%) | new idea (not added) |
| 39 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11065.74 | +10.7% | 59 | 0.66 | 44.1% | 1.34 | -9.1% | 15.05% | -3.82% | 42.1% | 45.6% | 49.2% / 22.0% / 15.3% | 77.7% (-12%) | active |
| 40 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11057.08 | +10.6% | 30 | 0.33 | 50.0% | 1.59 | -6.0% | 11.66% | -0.97% | 36.7% | 36.7% | 56.7% / 23.3% / 10.0% | 85.4% (-6%) | active |
| 41 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $10990.45 | +9.9% | 50 | 0.56 | 38.0% | 1.26 | -8.0% | 14.86% | -4.32% | 34.7% | 49.0% | 60.0% / 22.0% / 8.0% | 68.8% (-15%) | active |
| 42 | S121028. Daily trend: new 20-day high · 5m | 5 min | $10986.52 | +9.9% | 14 | 0.16 | 28.6% | 1.4 | -21.5% | 9.87% | 0.0% | 14.3% | 35.7% | 35.7% / 0.0% / 21.4% | — | new idea (not added) |
| 43 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $10980.60 | +9.8% | 91 | 1.01 | 37.4% | 1.12 | -23.1% | 32.23% | -16.96% | 35.2% | 44.3% | 42.9% / 33.0% / 15.4% | 46.0% (-39%) | active |
| 44 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $10964.10 | +9.6% | 43 | 0.48 | 44.2% | 1.26 | -12.8% | 0.0% | 9.64% | — | — | — / — / — | 77.5% (-13%) | active |
| 45 | R121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $10918.14 | +9.2% | 18 | 0.2 | 55.6% | 1.75 | -7.1% | 1.74% | 7.31% | — | — | — / — / — | — | retired |
| 46 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · up/chop market only | 5 min | $10871.42 | +8.7% | 43 | 0.48 | 58.1% | 1.34 | -13.8% | 3.97% | 4.57% | — | — | — / — / — | 81.8% (-8%) | retired |
| 47 | S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 15 min | $10836.51 | +8.4% | 17 | 0.19 | 41.2% | 1.08 | -24.6% | 9.69% | -1.21% | 23.5% | 29.4% | 15.8% / 0.0% / 26.3% | — | new idea (not added) |
| 48 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $10831.33 | +8.3% | 69 | 0.77 | 40.6% | 1.18 | -20.3% | -6.64% | 16.01% | — | — | — / — / — | 72.6% (-18%) | active |
| 49 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $10807.92 | +8.1% | 69 | 0.77 | 40.6% | 1.18 | -19.8% | -6.79% | 15.95% | — | — | — / — / — | 74.5% (-17%) | active |
| 50 | SK3. Short: stocks falling, coin turning down | 5 min | $10805.78 | +8.1% | 37 | 0.41 | 43.2% | 1.42 | -12.2% | -5.24% | 14.03% | — | — | — / — / — | 81.0% (-8%) | active |
| 51 | N121008. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $10796.01 | +8.0% | 70 | 0.78 | 44.3% | 1.17 | -8.8% | 7.96% | 0.0% | 41.4% | 34.3% | 25.7% / 14.3% / 30.0% | 58.3% (-22%) | retired |
| 52 | S121013. Flush bounce: -23% in 3 days · 5m | 5 min | $10786.00 | +7.9% | 2 | 0.02 | 50.0% | 1.41 | -3.3% | 0.0% | 7.86% | 100.0% | 0.0% | 50.0% / 0.0% / 25.0% | — | new idea (not added) |
| 53 | S121014. Short: Flush bounce: -24% in 3 days · 15m · up market · breakeven after 0.75R | 15 min | $10748.04 | +7.5% | 7 | 0.08 | 85.7% | 2.85 | -8.8% | 7.48% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 54 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10737.66 | +7.4% | 25 | 0.28 | 40.0% | 1.43 | -15.2% | 2.42% | 4.84% | 21.7% | 34.8% | 8.0% / 0.0% / 44.0% | 73.2% (-10%) | active |
| 55 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10694.50 | +6.9% | 53 | 0.59 | 41.5% | 1.22 | -9.2% | 12.27% | -4.75% | 41.2% | 37.3% | 50.9% / 18.9% / 15.1% | 63.4% (-16%) | active |
| 56 | Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10593.72 | +5.9% | 45 | 0.5 | 60.0% | 1.24 | -6.0% | 3.76% | 2.1% | — | — | — / — / — | 73.8% (-9%) | new idea (not added) |
| 57 | S121022. Short: Daily trend: new 20-day high, Bitcoin-up only · 15m | 15 min | $10593.52 | +5.9% | 12 | 0.13 | 50.0% | 1.72 | -4.7% | -2.08% | 8.19% | — | — | — / — / — | — | new idea (not added) |
| 58 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10546.68 | +5.5% | 50 | 0.56 | 40.0% | 1.19 | -13.7% | 14.78% | -8.11% | 50.0% | 41.7% | 38.0% / 14.0% / 26.0% | 59.7% (-17%) | active |
| 59 | S120823. Bounce after a 7% drop · 5m | 5 min | $10535.25 | +5.3% | 25 | 0.28 | 44.0% | 1.21 | -14.8% | 18.57% | -11.14% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 56.8% (-20%) | active |
| 60 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10299.05 | +3.0% | 35 | 0.39 | 62.9% | 2.14 | -2.3% | -1.28% | 4.33% | — | — | — / — / — | 96.0% (+0%) | active |
| 61 | LA. Contest bot rules, limit buys | 15 min | $10225.78 | +2.3% | 158 | 1.76 | 36.7% | 1.02 | -34.5% | 36.08% | -24.85% | 32.3% | 40.0% | 27.8% / 3.8% / 22.2% | 23.8% (-46%) | active |
| 62 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10169.90 | +1.7% | 43 | 0.48 | 39.5% | 1.04 | -13.8% | 4.32% | -2.51% | — | — | — / — / — | 52.1% (-23%) | active |
| 63 | K. Current entries, wide exits | 15 min | $10144.69 | +1.4% | 124 | 1.38 | 37.1% | 1.01 | -34.3% | 30.3% | -22.15% | 26.8% | 39.0% | 28.0% / 1.6% / 26.4% | 28.0% (-47%) | active |
| 64 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10063.71 | +0.6% | 6 | 0.07 | 66.7% | 2.86 | -0.7% | 0.64% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 65 | TD1. Daily trend: new 20-day high | 15 min | $10033.40 | +0.3% | 18 | 0.2 | 33.3% | 1.01 | -18.8% | 0.33% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 66 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10031.20 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.31% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 67 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10013.70 | +0.1% | 35 | 0.39 | 28.6% | 1.01 | -14.7% | 7.94% | -7.23% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 68 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10004.27 | +0.0% | 149 | 1.66 | 40.3% | 1.01 | -32.9% | 30.37% | -23.26% | 39.5% | 37.4% | 34.7% / 3.3% / 26.7% | 20.5% (-49%) | active |
| 69 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 70 | D. Looser breakout | 15 min | $9995.39 | -0.1% | 182 | 2.02 | 41.2% | 1.01 | -33.9% | 22.02% | -18.09% | 32.2% | 38.9% | 32.4% / 4.4% / 18.7% | 29.2% (-43%) | active |
| 71 | Q. Momentum burst | 5 min | $9980.04 | -0.2% | 299 | 3.32 | 43.8% | 1.0 | -28.5% | 16.81% | -14.56% | 37.2% | 41.2% | 34.6% / 7.0% / 37.5% | 29.5% (-47%) | active |
| 72 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9899.34 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.01% | — | — | — / — / — | — | active |
| 73 | L. Current bot, only when Bitcoin is trending up | 15 min | $9885.68 | -1.1% | 75 | 0.83 | 36.0% | 0.98 | -27.5% | 14.88% | -13.95% | 27.4% | 45.2% | 26.7% / 10.7% / 26.7% | 28.4% (-33%) | active |
| 74 | MD2. Short: contest rules upside down, down market only | 15 min | $9879.56 | -1.2% | 79 | 0.88 | 46.8% | 0.99 | -14.1% | 0.0% | -1.2% | — | — | — / — / — | 53.0% (-19%) | active |
| 75 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9876.08 | -1.2% | 105 | 1.17 | 49.5% | 0.96 | -10.6% | -3.24% | 2.07% | — | — | — / — / — | 45.4% (-17%) | active |
| 76 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9843.91 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.02% | -1.54% | — | — | — / — / — | — | active |
| 77 | S120731. Bounce after a 8% drop · 5m | 5 min | $9723.09 | -2.8% | 35 | 0.39 | 40.0% | 0.91 | -13.5% | 1.4% | -4.12% | 42.9% | 45.7% | 34.3% / 34.3% / 25.7% | 38.0% (-23%) | active |
| 78 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $9594.07 | -4.1% | 35 | 0.39 | 37.1% | 0.87 | -14.1% | 0.91% | -4.93% | 42.9% | 48.6% | 37.1% / 34.3% / 22.9% | 33.5% (-25%) | active |
| 79 | E. Looser breakout, every 5 min | 5 min | $9583.64 | -4.2% | 191 | 2.12 | 39.3% | 0.97 | -35.1% | 22.98% | -22.07% | 34.6% | 34.0% | 30.4% / 5.8% / 19.9% | 19.3% (-50%) | active |
| 80 | B. Current bot, looks every 5 min | 5 min | $9390.75 | -6.1% | 181 | 2.01 | 33.7% | 0.94 | -38.3% | 21.51% | -22.72% | 35.2% | 38.0% | 29.1% / 6.6% / 23.6% | 9.3% (-54%) | active |
| 81 | SC. Short: volume dump | 5 min | $9333.58 | -6.7% | 120 | 1.33 | 45.0% | 0.89 | -17.1% | -6.8% | 0.14% | — | — | — / — / — | 35.5% (-28%) | active |
| 82 | I. Volume spike | 5 min | $9324.72 | -6.8% | 62 | 0.69 | 37.1% | 0.87 | -14.9% | 4.68% | -10.92% | 39.3% | 45.9% | 43.5% / 41.9% / 4.8% | 21.3% (-35%) | active |
| 83 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $9315.70 | -6.8% | 49 | 0.54 | 28.6% | 0.24 | -6.8% | -5.21% | -1.73% | 12.2% | 30.6% | 18.4% / 0.0% / 28.6% | 0.1% (-11%) | active |
| 84 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9280.55 | -7.2% | 117 | 1.3 | 43.6% | 0.82 | -17.8% | -7.38% | 0.2% | — | — | — / — / — | 36.6% (-21%) | active |
| 85 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $9263.72 | -7.4% | 26 | 0.29 | 30.8% | 0.67 | -19.1% | 4.36% | -11.24% | 50.0% | 42.3% | 34.6% / 23.1% / 30.8% | 23.4% (-23%) | active |
| 86 | U. Bounce after a drop | 5 min | $9238.62 | -7.6% | 163 | 1.81 | 40.5% | 0.92 | -27.0% | -3.22% | -4.54% | 46.0% | 38.7% | 36.0% / 26.2% / 24.4% | 38.3% (-41%) | active |
| 87 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $9031.66 | -9.7% | 89 | 0.99 | 30.3% | 0.85 | -24.7% | 2.74% | -12.09% | 49.4% | 42.5% | 40.4% / 28.1% / 15.7% | 18.1% (-39%) | active |
| 88 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9006.29 | -9.9% | 34 | 0.38 | 26.5% | 0.75 | -17.7% | -1.0% | -9.02% | 42.4% | 39.4% | 35.3% / 35.3% / 23.5% | 26.4% (-33%) | active |
| 89 | CF2. Short: crowded longs | 15 min | $8935.43 | -10.7% | 121 | 1.34 | 47.1% | 0.81 | -24.1% | -12.3% | 1.89% | — | — | — / — / — | 21.6% (-33%) | active |
| 90 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $8718.99 | -12.8% | 96 | 1.07 | 29.2% | 0.82 | -28.5% | -3.01% | -10.1% | 49.5% | 40.9% | 41.7% / 40.6% / 10.4% | 12.8% (-42%) | active |
| 91 | PF3. Contest rules, futures fees | 15 min | $8671.89 | -13.3% | 168 | 1.87 | 34.5% | 0.87 | -41.6% | 25.16% | -30.71% | 31.3% | 41.6% | 27.2% / 5.3% / 23.7% | 4.8% (-59%) | active |
| 92 | SA. Short: contest rules upside down | 15 min | $8494.78 | -15.1% | 163 | 1.81 | 46.0% | 0.8 | -21.4% | -17.16% | 2.55% | — | — | — / — / — | 21.7% (-37%) | active |
| 93 | F. Breakout, no filters | 15 min | $8464.23 | -15.4% | 183 | 2.03 | 38.3% | 0.84 | -34.5% | 9.97% | -23.03% | 29.8% | 36.5% | 24.0% / 4.4% / 20.8% | 8.7% (-54%) | active |
| 94 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $8274.67 | -17.2% | 189 | 2.1 | 46.0% | 0.81 | -31.4% | -19.94% | 3.36% | — | — | — / — / — | 31.2% (-38%) | active |
| 95 | SR. Short: random entries (control) | 5 min | $8262.01 | -17.4% | 329 | 3.66 | 51.4% | 0.82 | -29.9% | -24.35% | 9.21% | — | — | — / — / — | 27.0% (-40%) | active |
| 96 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $8252.85 | -17.5% | 99 | 1.1 | 27.3% | 0.76 | -32.0% | -7.71% | -10.57% | 49.0% | 39.6% | 41.4% / 42.4% / 8.1% | 6.4% (-47%) | active |
| 97 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $8250.73 | -17.5% | 90 | 1.0 | 28.9% | 0.74 | -30.9% | -8.69% | -9.64% | 48.9% | 39.8% | 40.0% / 35.6% / 14.4% | 7.3% (-45%) | active |
| 98 | N. Volume spike, tight exits | 5 min | $7887.39 | -21.1% | 73 | 0.81 | 39.7% | 0.54 | -23.7% | -3.47% | -18.29% | 56.9% | 34.7% | 42.5% / 45.2% / 4.1% | 1.1% (-41%) | retired |
| 99 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $7809.32 | -21.9% | 52 | 0.58 | 36.5% | 0.63 | -37.9% | -1.01% | -21.11% | 30.8% | 28.8% | 9.4% / 0.0% / 35.8% | 5.5% (-47%) | active |
| 100 | H. Moving-average cross | 15 min | $7250.17 | -27.5% | 162 | 1.8 | 35.2% | 0.71 | -42.9% | -1.92% | -26.08% | 30.6% | 31.2% | 21.3% / 3.0% / 25.6% | 1.3% (-62%) | retired |
| 101 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $6929.30 | -30.7% | 185 | 2.06 | 31.9% | 0.72 | -44.9% | -6.05% | -26.25% | 43.6% | 37.6% | 38.0% / 1.6% / 34.2% | 1.0% (-69%) | active |
| 102 | CF1. Short squeeze: crowded shorts | 15 min | $6899.39 | -31.0% | 239 | 2.66 | 40.6% | 0.69 | -45.2% | 1.66% | -32.13% | 34.7% | 32.2% | 18.2% / 0.4% / 26.0% | 0.4% (-60%) | active |
| 103 | SD. Short: falling momentum | 5 min | $6891.72 | -31.1% | 250 | 2.78 | 42.0% | 0.68 | -35.5% | -21.9% | -11.76% | — | — | — / — / — | 2.3% (-57%) | active |
| 104 | X. Moving-average cross, any trend | 5 min | $6633.55 | -33.7% | 316 | 3.51 | 35.8% | 0.71 | -46.7% | -10.77% | -25.65% | 29.4% | 36.7% | 16.9% / 2.2% / 22.9% | 0.6% (-69%) | retired |
| 105 | L7. Random entries, limit buys (control) | 5 min | $6618.98 | -33.8% | 346 | 3.84 | 40.8% | 0.71 | -46.1% | -10.0% | -26.45% | 26.8% | 35.0% | 21.2% / 0.6% / 30.1% | 0.0% (-71%) | retired |
| 106 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $6322.46 | -36.8% | 303 | 3.37 | 42.2% | 0.6 | -44.4% | -38.7% | 3.14% | — | — | — / — / — | 1.6% (-58%) | active |
| 107 | Y. Random entries (control) | 5 min | $5962.79 | -40.4% | 349 | 3.88 | 38.1% | 0.65 | -48.9% | -10.89% | -33.09% | 28.0% | 32.9% | 23.0% / 1.1% / 26.4% | 0.0% (-73%) | active |
| 108 | Z. Random entries, quick exits (control) | 5 min | $3975.56 | -60.2% | 1138 | 12.64 | 24.7% | 0.53 | -61.3% | -42.22% | -31.19% | 26.4% | 29.4% | 18.5% / 0.5% / 19.3% | 0.0% (-93%) | active |
| 109 | A. Current bot | 15 min | $378.04 | -24.4% | 201 | 2.23 | 32.3% | 0.8 | -43.3% | -0.38% | -24.1% | 34.0% | 38.0% | 26.6% / 7.4% / 24.1% | 0.9% (-67%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.81% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 49 | 51.0% | +5.73% | +5.16% | +0.90% / +6.12% | 61.2% | 3.47 | +1.46% | +7.4% | wins raw and in its run |
| S121013. Flush bounce: -23% in 3 days · 5m | 3 | 66.7% | +4.34% | +3.83% | — / +3.83% | 66.7% | 2.84 | +1.47% | +7.9% | beats random, not enough to win |
| S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 47 | 36.2% | +3.38% | +2.78% | +3.76% / +2.61% | 51.1% | 1.67 | +1.68% | +8.4% | wins raw and in its run |
| R121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 94 | 19.1% | +1.94% | +1.39% | +1.39% / — | 59.6% | 1.84 | +1.27% | +9.2% | beats random, not enough to win |
| W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 141 | 75.2% | +1.72% | +1.26% | +0.71% / +2.87% | 57.4% | 1.66 | +0.66% | +12.0% | wins raw and in its run |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average unde | 124 | 9.7% | +1.81% | +1.26% | +2.71% / +0.21% | 55.6% | 1.43 | +3.37% | +16.9% | wins raw and in its run |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 599 | 12.0% | +1.73% | +1.17% | +0.35% / +2.97% | 57.9% | 1.56 | +0.76% | +13.1% | wins raw and in its run |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 459 | 12.4% | +1.61% | +1.03% | -0.21% / +3.05% | 46.0% | 1.46 | +1.08% | +18.8% | wins raw and in its run |
| TD1. Daily trend: new 20-day high | 44 | 40.9% | +1.44% | +1.03% | +1.03% / — | 38.6% | 1.26 | +0.50% | +0.3% | beats random, not enough to win |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 637 | 12.2% | +1.58% | +1.02% | +0.45% / +2.11% | 58.9% | 1.52 | +1.36% | +31.5% | wins raw and in its run |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 51 | 66.7% | +1.57% | +0.96% | -0.82% / +2.82% | 35.3% | 1.28 | -0.70% | -9.9% | **hidden winner** |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 672 | 12.2% | +1.48% | +0.92% | +0.41% / +1.94% | 58.0% | 1.5 | +1.14% | +28.6% | wins raw and in its run |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 664 | 12.2% | +1.47% | +0.91% | +0.40% / +1.93% | 57.5% | 1.48 | +1.36% | +33.5% | wins raw and in its run |
| N121014. Short: early signs of a drop: S&P 500 over the last hour (ma | 678 | 11.7% | +1.32% | +0.78% | -0.02% / +2.54% | 55.5% | 1.4 | +0.63% | +13.9% | wins raw and in its run |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 514 | 13.4% | +1.28% | +0.72% | -0.28% / +2.35% | 48.4% | 1.38 | +0.52% | +8.1% | wins raw and in its run |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 513 | 13.5% | +1.25% | +0.69% | -0.32% / +2.34% | 48.5% | 1.36 | +0.50% | +8.3% | wins raw and in its run |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 510 | 12.7% | +1.23% | +0.66% | -0.13% / +1.95% | 49.4% | 1.31 | +1.08% | +21.4% | wins raw and in its run |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 104 | 28.8% | +1.16% | +0.65% | +0.65% / — | 38.5% | 1.32 | +1.39% | +10.6% | beats random, not enough to win |
| SK3. Short: stocks falling, coin turning down | 418 | 8.9% | +1.14% | +0.63% | -0.85% / +2.11% | 46.7% | 1.44 | +0.85% | +8.1% | wins raw and in its run |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 83 | 44.6% | +1.23% | +0.62% | +6.19% / -4.31% | 50.6% | 1.12 | +1.85% | +15.1% | beats random, not enough to win |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 730 | 11.6% | +1.16% | +0.62% | +0.06% / +1.72% | 55.5% | 1.35 | +0.90% | +23.2% | wins raw and in its run |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 722 | 11.6% | +1.16% | +0.61% | +0.05% / +1.73% | 55.3% | 1.34 | +1.08% | +27.5% | wins raw and in its run |
| UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 6 | 100.0% | +0.77% | +0.55% | +0.55% / — | 66.7% | 3.33 | +0.54% | +0.6% | beats random, not enough to win |
| R121003. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 153 | 22.9% | +1.07% | +0.51% | +0.51% / — | 43.1% | 1.26 | +1.71% | +15.3% | beats random, not enough to win |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 550 | 14.2% | +1.05% | +0.50% | -0.20% / +1.66% | 49.6% | 1.26 | +0.71% | +13.5% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3504 | 32.5% | -0.08% | -0.58% | -0.49% / -0.76% | 27.3% | 0.47 | -0.62% | -60.2% | beats random, not enough to win |
| Y. Random entries (control) | 1757 | 19.9% | -0.30% | -0.81% | -0.52% / -1.33% | 36.8% | 0.59 | -0.76% | -40.4% | no better than random |
| A. Current bot | 1443 | 13.9% | -0.53% | -1.23% | -0.97% / -1.97% | 30.6% | 0.48 | -0.81% | -24.4% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.9%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.11% / +0.86% | target 2R, stop x2 | +2.59% / +3.75% | +1.32% | +1.92% / +4.46% / +3.75% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.33% / +2.94% | -0.16% / +3.10% | target 1.5R, stop x2 | +0.32% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.57% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +2.94% | +0.78% / +3.10% | target 1.5R, stop x2 | +0.46% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +2.94% | +0.78% / +3.10% | target 1.5R, stop x2 | +0.46% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| SK3. Short: stocks falling, coin turning down | 37 | 68.2% | -0.33% / +4.12% | -0.95% / +2.97% | target 2R, 12h | +0.69% / +1.16% | -0.11% | +1.16% / -0.11% / +1.85% |
| N121015. Short: early signs of a drop: S&P 500 over the last hour (ma | 104 | 68.1% | +0.64% / +2.84% | +0.27% / +1.32% | target 1R, stop x1.5 | +0.88% / +2.47% | -0.02% | +2.33% / +2.47% / +5.39% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | 66.7% | +0.54% / +3.16% | +0.63% / +1.85% | target 1.5R | +0.94% / +2.05% | +0.32% | +2.05% / +1.94% / +4.14% |
| S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m ·  | 29 | 66.7% | +0.43% / +3.76% | +0.87% / +2.37% | target 2R, stop x1.5 | +2.20% / +3.99% | +0.30% | +3.70% / +3.99% / +3.86% |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | 65.6% | +0.54% / +3.38% | +0.58% / +1.42% | target 2R | +0.93% / +2.33% | +0.34% | +2.33% / +2.87% / +2.84% |
| Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 47 | 65.6% | +1.13% / +2.24% | +0.53% / -0.07% | target 1R, stop x1.5 | +1.87% / +1.37% | -0.38% | +1.49% / +1.37% / +2.31% |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | 65.4% | +4.80% / +2.96% | +2.41% / +1.55% | hold 24h | +4.75% / +1.15% | -0.62% | +1.15% / +1.48% / -0.16% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 118 | 64.6% | +0.32% / +3.26% | -0.16% / +0.09% | target 3R | +0.68% / +3.44% | +0.39% | +3.44% / +3.28% / +3.56% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 50 | 64.4% | +2.01% / -0.03% | +0.90% / -0.16% | hold 12h | +2.58% / -0.64% | -0.65% | -0.64% / -0.34% / -0.46% |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 80 | 63.5% | -0.28% / +3.33% | +0.20% / +1.81% | target 1.5R, stop x1.5 | +0.95% / +2.95% | +0.44% | +2.02% / +2.95% / +2.68% |
| S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 75 | 63.3% | +0.81% / +1.72% | +0.98% / +0.73% | target 3R, stop x1.5 | +2.74% / +2.83% | -0.54% | +0.83% / +2.83% / +3.13% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 63.0% | +2.25% / — | +1.39% / — | hold 12h | +2.27% / — | — | — / — / — |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 71 | 63.0% | -0.16% / +1.40% | -0.47% / +2.73% | target 1R, stop x2 | +0.68% / +2.38% | +0.71% | +0.68% / +1.39% / +2.38% |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | 62.7% | +0.57% / +3.16% | +0.98% / +1.40% | target 1.5R, stop x1.5 | +0.85% / +2.60% | +0.28% | +2.12% / +2.60% / +2.90% |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 71 | 62.2% | -0.16% / +1.20% | -0.44% / +2.72% | target 1.5R, stop x1.5 | +0.98% / +2.28% | +0.67% | +1.93% / +2.28% / +2.04% |
| A. Current bot | 203 | 45.2% | +0.34% / -2.51% | -0.24% / -2.19% | hold 12h, stop x1.5 | -0.13% / -2.48% | -1.30% | -2.54% / -2.48% / -3.62% |
| Z. Random entries, quick exits (control) | 1140 | 44.0% | +0.20% / -0.80% | -0.53% / -0.84% | hold 24h, stop x2 | -0.34% / -1.27% | -0.60% | -0.93% / -1.31% / -1.27% |
| Y. Random entries (control) | 352 | 41.7% | +0.34% / -0.93% | -0.43% / -1.30% | hold 24h, stop x1.5 | -0.13% / -1.49% | -0.60% | -1.41% / -1.49% / -1.32% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 81 | +4.74% | +2.02% | 44.7% | 6.2% | 3.7% | 8.3% | 16.0 |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 78 | +4.80% | +2.04% | 44.6% | 6.4% | 3.8% | 10.6% | 17.5 |
| N121009. Contest rules, up market only · sweep: stop x0.75 | 67 | +5.93% | +1.45% | 24.9% | 11.9% | 3.0% | 6.9% | 5.6 |
| MD1. Contest rules, up market only | 67 | +5.93% | +1.44% | 24.7% | 11.9% | 3.0% | 6.9% | 5.6 |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.60% | +1.80% | 41.3% | 7.3% | 4.9% | 14.6% | 15.0 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | +4.50% | +1.72% | 39.3% | 10.7% | 3.6% | 9.8% | 16.0 |
| N121010. Contest rules, up market only · sweep: stop x1.5 | 64 | +5.62% | +1.22% | 22.2% | 12.5% | 4.7% | 3.6% | 6.8 |
| N121012. Contest rules, up market only · sweep: time limit x2 | 55 | +6.44% | +1.50% | 24.5% | 12.7% | 3.6% | 11.5% | 6.8 |
| N121005. Contest rules, up market only · sweep: breakout_lookback 20  | 68 | +5.71% | +1.09% | 19.9% | 13.2% | 2.9% | 3.4% | 5.1 |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | +4.37% | +1.53% | 36.2% | 11.8% | 4.7% | 15.7% | 15.9 |
| N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 74 | +5.50% | +1.13% | 21.0% | 16.2% | 2.7% | 5.7% | 6.8 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 65 | +5.44% | +1.86% | 34.3% | 13.8% | 10.8% | 18.2% | 17.8 |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | +6.53% | +2.40% | 36.7% | 21.4% | 14.3% | 7.1% | 2.5 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 57 | +7.00% | +2.07% | 29.6% | 24.6% | 19.3% | 26.9% | 19.7 |
| N121015. Short: early signs of a drop: S&P 500 over the last hour (ma | 103 | +3.92% | +1.20% | 32.9% | 7.8% | 1.9% | 1.7% | 8.4 |
| S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15 | 73 | +7.54% | +1.65% | 23.3% | 35.6% | 13.7% | 5.6% | 23.3 |
| H121001. Contest rules, up market only · Asia, London, US evening onl | 60 | +5.13% | +1.02% | 20.3% | 10.0% | 3.3% | 7.1% | 7.6 |
| N121011. Contest rules, up market only · sweep: time limit x0.5 | 95 | +3.99% | +0.65% | 16.7% | 11.6% | 0.0% | 7.1% | 5.0 |
| BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 62 | +7.77% | +1.54% | 23.5% | 33.9% | 6.5% | 6.5% | 5.4 |
| S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour c | 20 | +9.75% | +2.22% | 22.7% | 15.0% | 0.0% | 0.0% | 11.2 |
| Y. Random entries (control) | 349 | +3.12% | -0.38% | -8.0% | 10.0% | 2.6% | 8.3% | 6.8 |
| Z. Random entries, quick exits (control) | 1138 | +1.50% | -0.16% | -3.3% | 0.8% | 0.1% | 0.7% | 1.7 |
| A. Current bot | 201 | +4.07% | -0.32% | -0.2% | 15.9% | 5.0% | 13.8% | 4.2 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (29); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121004. Short: early signs of a drop: S&P 500 over the last hou | 3.47 | 6.75 | 2.39 | 0.444 | -0.28 | 5.73% | 49.5% | 69.2% | -4.09% | -7.16% | 43.2 days |
| N121001. Short: early signs of a drop: S&P 500 over the last hou | 3.29 | 6.29 | 2.22 | 0.406 | -0.27 | 5.04% | 48.4% | 69.2% | -4.1% | -7.25% | 22.3 days |
| N121009. Contest rules, up market only · sweep: stop x0.75 | 3.1 | 7.64 | 1.43 | 0.353 | 0.1 | 10.35% | 16.5% | 23.1% | -3.32% | -6.07% | 72.3 days |
| R121003. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.0 | 6.11 | 1.27 | 0.342 | 0.06 | 5.67% | 27.5% | 30.8% | -2.56% | -1.91% | 55.2 days |
| N121005. Contest rules, up market only · sweep: breakout_lookbac | 2.84 | 5.86 | 1.12 | 0.311 | 0.14 | 9.3% | 17.6% | 23.1% | -3.29% | -6.26% | 70.5 days |
| N121013. Short: early signs of a drop: S&P 500 over the last hou | 2.74 | 5.13 | 1.86 | 0.299 | -0.28 | 3.57% | 45.1% | 61.5% | -4.1% | -7.25% | 22.3 days |
| N121010. Contest rules, up market only · sweep: stop x1.5 | 2.71 | 6.7 | 1.19 | 0.273 | 0.06 | 9.04% | 16.5% | 23.1% | -3.32% | -6.26% | 72.3 days |
| N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1. | 2.61 | 5.48 | 1.31 | 0.265 | 0.16 | 9.25% | 18.7% | 23.1% | -4.39% | -3.72% | 70.5 days |
| N121012. Contest rules, up market only · sweep: time limit x2 | 2.59 | 6.14 | 1.25 | 0.252 | 0.12 | 9.7% | 15.4% | 23.1% | -4.48% | -6.16% | 72.3 days |
| H121002. Short: early signs of a drop: S&P 500 over the last hou | 2.4 | 4.54 | 1.31 | 0.239 | -0.19 | 2.31% | 36.3% | 46.2% | -3.11% | -2.94% | 26.0 days |
| R121002. Short: early signs of a drop: S&P 500 over the last hou | 2.46 | 5.4 | 0.99 | 0.234 | -0.03 | 2.52% | 14.3% | 23.1% | -1.72% | -1.29% | 37.2 days |
| N121015. Short: early signs of a drop: S&P 500 over the last hou | 2.26 | 4.1 | 1.69 | 0.22 | -0.29 | 2.08% | 40.7% | 53.8% | -4.16% | -6.17% | 33.8 days |
| H121001. Contest rules, up market only · Asia, London, US evenin | 2.13 | 4.26 | 0.95 | 0.189 | 0.08 | 6.51% | 17.6% | 23.1% | -3.96% | -2.61% | 70.5 days |
| N121011. Contest rules, up market only · sweep: time limit x0.5 | 1.95 | 4.13 | 0.85 | 0.158 | 0.06 | 6.04% | 15.4% | 23.1% | -3.92% | -6.2% | 70.5 days |
| N121014. Short: early signs of a drop: S&P 500 over the last hou | 1.58 | 2.78 | 1.01 | 0.131 | -0.32 | 0.47% | 42.9% | 53.8% | -4.09% | -10.71% | 61.7 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 1.54 | 2.6 | 1.0 | 0.129 | -0.06 | 2.16% | 24.2% | 38.5% | -4.09% | -7.16% | 41.0 days |
| N121002. Short: early signs of a drop: S&P 500 over the last hou | 1.44 | 2.4 | 1.1 | 0.12 | -0.34 | 0.11% | 49.5% | 53.8% | -5.31% | -12.34% | 69.3 days |
| N120912. Short: early signs of a drop: S&P 500 over the last hou | 3.69 | 7.18 | 2.49 | 0.119 | -0.27 | 6.27% | 49.5% | 69.2% | -4.09% | -7.16% | 22.3 days |
| N121008. Contest rules, up market only · sweep: vol_mult 2 -> 2. | 1.28 | 2.07 | 0.41 | 0.108 | 0.09 | 3.96% | 17.6% | 23.1% | -3.92% | -2.17% | 72.3 days |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average | 3.07 | 5.16 | 2.06 | 0.089 | -0.13 | 3.58% | 24.2% | 53.8% | -5.19% | 0.0% | 10.6 days |
| Y. Random entries (control) | -4.94 | -5.71 | -3.66 | 0.0 | 0.49 | -9.76% | 40.7% | 7.7% | -6.48% | -12.38% | 77.9 days |
| Z. Random entries, quick exits (control) | -10.58 | -10.33 | -10.95 | 0.0 | 0.25 | -26.44% | 13.2% | 7.7% | -8.59% | -14.51% | 89.5 days |
| A. Current bot | -2.05 | -3.23 | -2.26 | 0.0 | 0.3 | -4.24% | 34.1% | 15.4% | -6.67% | -8.14% | 72.3 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N120912 | +33.5% | 100% of 3 | yes | time limit x2: +31.5% |
| MD1 | +29.2% | 100% of 8 | yes | breakout_lookback 20 -> 27: +35.7% |
| X120901 | +27.5% | 100% of 3 | yes | stop x0.75: +23.2% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H121001 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H121002 | N120816 | US morning (8 AM-12 PM ET) | $+730.93 / $+1787.72 | no |
| R121001 | X120901 | market: up or chop | $+0.00 / $+1835.52 | no |
| R121002 | N120816 | market: chop | $+0.00 / $+1787.72 | no |
| R121003 | BE1 | market: up or chop | $+0.00 / $+170.67 | no |
