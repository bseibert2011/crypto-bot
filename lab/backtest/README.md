# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-11 to 2026-12-10) on 39 coins. Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.
Also tested 64 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120912. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13327.90 | +33.3% | 81 | 0.9 | 59.3% | 1.66 | -14.6% | 2.68% | 29.8% | — | — | — / — / — | 99.2% (+15%) | active |
| 2 | N121004. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x2 | 5 min | $13127.83 | +31.3% | 78 | 0.87 | 60.3% | 1.62 | -14.6% | 1.77% | 28.99% | — | — | — / — / — | 98.8% (+10%) | retired |
| 3 | N121009. Contest rules, up market only · sweep: stop x0.75 | 15 min | $12956.91 | +29.6% | 67 | 0.74 | 43.3% | 1.66 | -11.8% | 29.57% | 0.0% | 38.8% | 37.3% | 29.9% / 10.4% / 22.4% | 91.5% (-5%) | retired |
| 4 | MD1. Contest rules, up market only | 15 min | $12921.26 | +29.2% | 67 | 0.74 | 43.3% | 1.65 | -11.8% | 29.21% | 0.0% | 38.8% | 37.3% | 29.9% / 10.4% / 22.4% | 91.4% (-5%) | active |
| 5 | N121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12845.10 | +28.4% | 82 | 0.91 | 58.5% | 1.57 | -14.7% | 2.08% | 25.84% | — | — | — / — / — | 98.0% (+6%) | retired |
| 6 | X120901. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 | 5 min | $12733.14 | +27.3% | 84 | 0.93 | 60.7% | 1.56 | -13.8% | 3.97% | 22.47% | — | — | — / — / — | 97.5% (+6%) | active |
| 7 | X121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $12586.72 | +25.9% | 75 | 0.83 | 53.3% | 1.49 | -18.9% | -2.24% | 28.75% | — | — | — / — / — | 96.2% (+2%) | active |
| 8 | N121012. Contest rules, up market only · sweep: time limit x2 | 15 min | $12477.64 | +24.8% | 55 | 0.61 | 47.3% | 1.6 | -11.0% | 24.78% | 0.0% | 36.4% | 36.4% | 38.2% / 9.1% / 21.8% | 88.9% (-8%) | retired |
| 9 | N121010. Contest rules, up market only · sweep: stop x1.5 | 15 min | $12451.36 | +24.5% | 64 | 0.71 | 43.8% | 1.59 | -12.2% | 24.51% | 0.0% | 39.1% | 29.7% | 31.2% / 6.2% / 20.3% | 87.9% (-9%) | retired |
| 10 | N121013. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x0.75 | 5 min | $12299.28 | +23.0% | 85 | 0.94 | 60.0% | 1.47 | -13.9% | 3.57% | 18.76% | — | — | — / — / — | 95.9% (+2%) | retired |
| 11 | N121005. Contest rules, up market only · sweep: breakout_lookback 20 -> 15 | 15 min | $12194.78 | +21.9% | 68 | 0.76 | 42.6% | 1.48 | -10.8% | 21.95% | 0.0% | 38.2% | 39.7% | 29.4% / 8.8% / 26.5% | 84.1% (-10%) | retired |
| 12 | N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 15 min | $12158.94 | +21.6% | 74 | 0.82 | 47.3% | 1.48 | -8.0% | 21.59% | 0.0% | 41.9% | 36.5% | 33.8% / 14.9% / 17.6% | 91.4% (-5%) | retired |
| 13 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $12139.58 | +21.4% | 65 | 0.72 | 50.8% | 1.47 | -18.5% | -6.77% | 30.22% | — | — | — / — / — | 93.6% (-2%) | active |
| 14 | W120901. Grok exit on volume spike (futures fees), 2.5x target · only when VIX fear gauge today -1.6% or more | 5 min | $11934.87 | +19.4% | 28 | 0.31 | 50.0% | 2.09 | -3.8% | 11.27% | 7.26% | 40.7% | 44.4% | 60.7% / 21.4% / 10.7% | 93.3% (-2%) | active |
| 15 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $11879.02 | +18.8% | 57 | 0.63 | 45.6% | 1.44 | -20.5% | -13.83% | 37.85% | — | — | — / — / — | 87.4% (-8%) | active |
| 16 | N121015. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: time limit x0.5 | 5 min | $11869.84 | +18.7% | 103 | 1.14 | 58.3% | 1.37 | -12.4% | 0.35% | 18.28% | — | — | — / — / — | 95.1% (+0%) | retired |
| 17 | BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R | 5 min | $11593.67 | +15.9% | 62 | 0.69 | 50.0% | 1.5 | -7.2% | 16.82% | -0.76% | 41.0% | 41.0% | 46.0% / 27.0% / 17.5% | 84.1% (-9%) | active |
| 18 | U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average under -8.8% and Bitcoin ETF (IBIT) today -0.4% to +0. · 15m | 15 min | $11543.17 | +15.4% | 12 | 0.13 | 75.0% | 3.48 | -7.6% | 2.45% | 12.68% | — | — | — / — / — | — | new idea (not added) |
| 19 | S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour chart · breakeven after 0.75R | 5 min | $11539.20 | +15.4% | 20 | 0.22 | 60.0% | 1.42 | -10.3% | 0.0% | 15.39% | — | — | — / — / — | 71.8% (-13%) | active |
| 20 | R121003. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · up/chop market only | 5 min | $11526.81 | +15.3% | 35 | 0.39 | 54.3% | 1.94 | -5.0% | 16.82% | -1.33% | 40.0% | 37.1% | 51.4% / 17.1% / 20.0% | 89.7% (-4%) | retired |
| 21 | H121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · US morning only | 5 min | $11523.45 | +15.2% | 43 | 0.48 | 53.5% | 1.51 | -10.0% | 4.54% | 10.23% | — | — | — / — / — | 89.8% (-5%) | retired |
| 22 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $11521.55 | +15.2% | 55 | 0.61 | 40.0% | 1.44 | -7.1% | 14.8% | 0.36% | 46.3% | 33.3% | 50.0% / 25.0% / 16.1% | 78.6% (-11%) | active |
| 23 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $11510.55 | +15.1% | 29 | 0.32 | 48.3% | 1.77 | -5.2% | 15.42% | -0.27% | 41.4% | 48.3% | 72.4% / 20.7% / 3.4% | 90.1% (-4%) | active |
| 24 | TD2. Short: daily downtrend, new 20-day low | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 1.78% | 13.04% | — | — | — / — / — | 90.3% (-5%) | active |
| 25 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $11505.31 | +15.1% | 37 | 0.41 | 51.4% | 1.45 | -12.3% | 1.78% | 13.04% | — | — | — / — / — | 90.3% (-5%) | active |
| 26 | N121011. Contest rules, up market only · sweep: time limit x0.5 | 15 min | $11504.96 | +15.1% | 95 | 1.06 | 44.2% | 1.35 | -11.2% | 15.05% | 0.0% | 36.8% | 32.6% | 28.4% / 7.4% / 22.1% | 76.1% (-15%) | retired |
| 27 | X121003. Short: Moving-average cross, any trend, Bitcoin-up only · 15m · exit: target 3R, stop x1.5 | 15 min | $11480.31 | +14.8% | 97 | 1.08 | 46.4% | 1.22 | -16.3% | -8.98% | 26.12% | — | — | — / — / — | 83.7% (-12%) | active |
| 28 | H121001. Contest rules, up market only · Asia, London, US evening only | 15 min | $11471.52 | +14.7% | 59 | 0.66 | 45.8% | 1.41 | -7.5% | 14.72% | 0.0% | 32.2% | 40.7% | 32.2% / 5.1% / 23.7% | 80.8% (-12%) | retired |
| 29 | S121015. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $11469.41 | +14.7% | 74 | 0.82 | 48.6% | 1.25 | -11.7% | 0.73% | 13.86% | — | — | — / — / — | 85.6% (-12%) | active |
| 30 | RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · exit: target 3R, stop x2 | 15 min | $11457.17 | +14.6% | 34 | 0.38 | 67.6% | 3.32 | -3.9% | -1.05% | 15.78% | — | — | — / — / — | 99.7% (+7%) | active |
| 31 | S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m · US morning, US evening only | 5 min | $11436.71 | +14.4% | 29 | 0.32 | 62.1% | 1.61 | -10.5% | 0.7% | 13.57% | — | — | — / — / — | 84.8% (-8%) | active |
| 32 | N121014. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11403.53 | +14.0% | 79 | 0.88 | 55.7% | 1.22 | -20.8% | -2.94% | 17.49% | — | — | — / — / — | 80.8% (-14%) | retired |
| 33 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $11346.77 | +13.5% | 78 | 0.87 | 47.4% | 1.28 | -19.1% | -5.43% | 19.98% | — | — | — / — / — | 87.3% (-8%) | active |
| 34 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $11335.40 | +13.3% | 35 | 0.39 | 54.3% | 1.74 | -7.2% | 16.18% | -2.43% | 40.0% | 48.6% | 54.3% / 22.9% / 11.4% | 88.7% (-5%) | active |
| 35 | N121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · sweep: stop x1.5 | 5 min | $11323.36 | +13.2% | 72 | 0.8 | 54.2% | 1.21 | -21.7% | -11.93% | 28.58% | — | — | — / — / — | 80.1% (-12%) | retired |
| 36 | S121038. Buy the dip, RSI under 27 · 5m · 4-hour chart · breakeven after 1.5R | 5 min | $11218.84 | +12.2% | 43 | 0.48 | 51.2% | 1.93 | -12.7% | 16.38% | -3.6% | 21.4% | 14.3% | 20.9% / 0.0% / 9.3% | 73.0% (-8%) | new idea (not added) |
| 37 | S120929. Short: Daily trend: new 20-day high · 15m | 15 min | $11183.54 | +11.8% | 28 | 0.31 | 50.0% | 1.37 | -12.4% | -8.8% | 22.62% | — | — | — / — / — | 81.0% (-12%) | active |
| 38 | W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P 500 today -0.0% or more | 15 min | $11178.07 | +11.8% | 108 | 1.2 | 50.9% | 1.2 | -24.0% | -9.74% | 23.84% | — | — | — / — / — | 90.0% (-6%) | active |
| 39 | M. Big breakouts | 5 min | $11172.71 | +11.7% | 49 | 0.54 | 36.7% | 1.27 | -19.6% | 31.68% | -15.15% | 25.5% | 36.2% | 28.6% / 10.2% / 12.2% | 64.2% (-23%) | active |
| 40 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $11116.51 | +11.2% | 37 | 0.41 | 45.9% | 1.33 | -12.5% | -1.91% | 13.33% | — | — | — / — / — | 82.8% (-11%) | active |
| 41 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $11112.10 | +11.1% | 59 | 0.66 | 44.1% | 1.37 | -7.9% | 16.18% | -4.35% | 36.2% | 48.3% | 49.2% / 20.3% / 15.3% | 78.8% (-11%) | active |
| 42 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $11065.74 | +10.7% | 59 | 0.66 | 44.1% | 1.34 | -9.1% | 15.3% | -4.02% | 41.4% | 46.6% | 49.2% / 22.0% / 15.3% | 77.7% (-12%) | active |
| 43 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $11057.08 | +10.6% | 30 | 0.33 | 50.0% | 1.59 | -6.0% | 12.22% | -1.47% | 36.7% | 36.7% | 56.7% / 23.3% / 10.0% | 85.4% (-6%) | active |
| 44 | S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 15 min | $11006.12 | +10.1% | 17 | 0.19 | 41.2% | 1.08 | -24.6% | 9.69% | 0.33% | 23.5% | 29.4% | 15.8% / 0.0% / 26.3% | — | new idea (not added) |
| 45 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $10990.45 | +9.9% | 50 | 0.56 | 38.0% | 1.26 | -8.0% | 15.42% | -4.78% | 34.7% | 49.0% | 60.0% / 22.0% / 8.0% | 68.8% (-15%) | active |
| 46 | S121028. Daily trend: new 20-day high · 5m | 5 min | $10986.52 | +9.9% | 14 | 0.16 | 28.6% | 1.4 | -21.5% | 9.87% | 0.0% | 14.3% | 35.7% | 35.7% / 0.0% / 21.4% | — | new idea (not added) |
| 47 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $10980.60 | +9.8% | 91 | 1.01 | 37.4% | 1.12 | -23.1% | 32.23% | -16.96% | 34.8% | 44.9% | 42.9% / 33.0% / 15.4% | 46.0% (-39%) | active |
| 48 | R121002. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 · chop market only | 5 min | $10918.14 | +9.2% | 18 | 0.2 | 55.6% | 1.75 | -7.1% | 1.5% | 7.57% | — | — | — / — / — | — | retired |
| 49 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $10891.55 | +8.9% | 44 | 0.49 | 43.2% | 1.21 | -13.2% | 0.0% | 8.92% | — | — | — / — / — | 73.7% (-14%) | active |
| 50 | R121001. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 1.5R, stop x1.5 · up/chop market only | 5 min | $10871.42 | +8.7% | 43 | 0.48 | 58.1% | 1.34 | -13.8% | 3.97% | 4.57% | — | — | — / — / — | 81.8% (-8%) | retired |
| 51 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $10829.73 | +8.3% | 69 | 0.77 | 40.6% | 1.18 | -20.3% | -6.64% | 16.0% | — | — | — / — / — | 72.6% (-18%) | active |
| 52 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $10806.32 | +8.1% | 69 | 0.77 | 40.6% | 1.18 | -19.8% | -6.79% | 15.93% | — | — | — / — / — | 74.5% (-17%) | active |
| 53 | SK3. Short: stocks falling, coin turning down | 5 min | $10805.78 | +8.1% | 37 | 0.41 | 43.2% | 1.42 | -12.2% | -5.24% | 14.03% | — | — | — / — / — | 81.0% (-8%) | active |
| 54 | RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days · 4-hour chart | 15 min | $10756.08 | +7.6% | 11 | 0.12 | 72.7% | 2.17 | -8.9% | 0.01% | 7.55% | 0.0% | 0.0% | 0.0% / 0.0% / 9.1% | — | active |
| 55 | S121014. Short: Flush bounce: -24% in 3 days · 15m · up market · breakeven after 0.75R | 15 min | $10748.04 | +7.5% | 7 | 0.08 | 85.7% | 2.85 | -8.8% | 7.48% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 56 | N121008. Contest rules, up market only · sweep: vol_mult 2 -> 2.66 | 15 min | $10744.23 | +7.4% | 70 | 0.78 | 44.3% | 1.16 | -8.8% | 7.44% | 0.0% | 41.4% | 34.3% | 27.1% / 14.3% / 30.0% | 57.1% (-22%) | retired |
| 57 | G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held up to 4 days | 15 min | $10737.66 | +7.4% | 25 | 0.28 | 40.0% | 1.43 | -15.2% | 2.42% | 4.84% | 20.8% | 33.3% | 8.0% / 0.0% / 44.0% | 73.2% (-10%) | active |
| 58 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $10694.50 | +6.9% | 53 | 0.59 | 41.5% | 1.22 | -9.2% | 12.84% | -5.22% | 40.4% | 38.5% | 50.9% / 18.9% / 15.1% | 63.4% (-16%) | active |
| 59 | S121013. Flush bounce: -23% in 3 days · 5m | 5 min | $10674.02 | +6.7% | 2 | 0.02 | 50.0% | 1.41 | -4.0% | 0.0% | 6.74% | 100.0% | 0.0% | 50.0% / 0.0% / 25.0% | — | new idea (not added) |
| 60 | S121022. Short: Daily trend: new 20-day high, Bitcoin-up only · 15m | 15 min | $10593.52 | +5.9% | 12 | 0.13 | 50.0% | 1.72 | -4.7% | -2.64% | 8.81% | — | — | — / — / — | — | new idea (not added) |
| 61 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $10546.68 | +5.5% | 50 | 0.56 | 40.0% | 1.19 | -13.7% | 14.78% | -8.11% | 49.0% | 42.9% | 38.0% / 14.0% / 26.0% | 59.7% (-17%) | active |
| 62 | S120823. Bounce after a 7% drop · 5m | 5 min | $10535.25 | +5.3% | 25 | 0.28 | 44.0% | 1.21 | -14.8% | 18.57% | -11.14% | 40.0% | 28.0% | 32.0% / 24.0% / 40.0% | 56.8% (-20%) | active |
| 63 | Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $10518.69 | +5.2% | 42 | 0.47 | 61.9% | 1.25 | -6.0% | 3.76% | 1.37% | — | — | — / — / — | 76.1% (-9%) | new idea (not added) |
| 64 | Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC) 2 to 3 and S&P 500 over the last hour (market  · 5m | 5 min | $10415.10 | +4.2% | 23 | 0.26 | 52.2% | 1.21 | -9.7% | -2.78% | 7.13% | — | — | — / — / — | 61.6% (-10%) | new idea (not added) |
| 65 | UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $10299.05 | +3.0% | 35 | 0.39 | 62.9% | 2.14 | -2.3% | -1.28% | 4.33% | — | — | — / — / — | 96.0% (+0%) | active |
| 66 | S121024. Breakout 47-candle high, 1.7x volume, limit buys · 5m · up market · 4-hour chart | 5 min | $10263.51 | +2.6% | 28 | 0.31 | 39.3% | 1.09 | -14.6% | 2.64% | 0.0% | 35.7% | 35.7% | 32.1% / 17.9% / 25.0% | 60.2% (-27%) | new idea (not added) |
| 67 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $10169.90 | +1.7% | 43 | 0.48 | 39.5% | 1.04 | -13.8% | 3.73% | -1.96% | — | — | — / — / — | 52.1% (-23%) | active |
| 68 | LA. Contest bot rules, limit buys | 15 min | $10149.58 | +1.5% | 158 | 1.76 | 36.7% | 1.02 | -34.5% | 37.11% | -25.98% | 32.7% | 39.7% | 28.7% / 3.8% / 22.5% | 23.2% (-46%) | active |
| 69 | D. Looser breakout | 15 min | $10086.48 | +0.9% | 182 | 2.02 | 41.2% | 1.01 | -34.1% | 22.31% | -17.53% | 31.1% | 40.6% | 32.6% / 4.3% / 19.0% | 31.1% (-42%) | active |
| 70 | UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10063.71 | +0.6% | 6 | 0.07 | 66.7% | 2.86 | -0.7% | 0.64% | 0.0% | 33.3% | 33.3% | 50.0% / 0.0% / 0.0% | — | active |
| 71 | K. Current entries, wide exits | 15 min | $10034.93 | +0.3% | 124 | 1.38 | 37.1% | 1.01 | -34.4% | 31.04% | -23.42% | 26.8% | 39.0% | 28.6% / 1.6% / 26.2% | 27.3% (-47%) | active |
| 72 | TD1. Daily trend: new 20-day high | 15 min | $10033.40 | +0.3% | 18 | 0.2 | 33.3% | 1.01 | -18.8% | 0.33% | 0.0% | 16.7% | 5.6% | 27.8% / 0.0% / 16.7% | — | active |
| 73 | UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $10031.20 | +0.3% | 3 | 0.03 | 100.0% | — | -0.4% | 0.31% | 0.0% | 33.3% | 0.0% | 0.0% / 0.0% / 0.0% | — | active |
| 74 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $10015.18 | +0.1% | 150 | 1.67 | 40.0% | 1.0 | -32.9% | 30.32% | -23.15% | 39.9% | 37.2% | 35.1% / 3.3% / 26.5% | 16.9% (-49%) | active |
| 75 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $10013.70 | +0.1% | 35 | 0.39 | 28.6% | 1.01 | -14.7% | 7.94% | -7.23% | 17.1% | 48.6% | 37.1% / 40.0% / 11.4% | 41.6% (-20%) | active |
| 76 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $10000.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 77 | Q. Momentum burst | 5 min | $9978.76 | -0.2% | 301 | 3.34 | 43.9% | 1.0 | -28.4% | 16.47% | -14.32% | 37.2% | 41.2% | 34.8% / 7.0% / 37.4% | 30.6% (-48%) | active |
| 78 | UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9899.34 | -1.0% | 6 | 0.07 | 0.0% | 0.0 | -1.2% | 0.0% | -1.01% | — | — | — / — / — | — | active |
| 79 | E. Looser breakout, every 5 min | 5 min | $9895.97 | -1.0% | 191 | 2.12 | 39.3% | 0.99 | -34.7% | 25.45% | -21.12% | 34.9% | 34.9% | 30.6% / 5.7% / 20.2% | 21.3% (-49%) | active |
| 80 | L. Current bot, only when Bitcoin is trending up | 15 min | $9885.68 | -1.1% | 75 | 0.83 | 36.0% | 0.98 | -27.5% | 14.88% | -13.95% | 27.4% | 45.2% | 26.7% / 10.7% / 26.7% | 28.4% (-33%) | active |
| 81 | UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% rise | 15 min | $9843.91 | -1.6% | 6 | 0.07 | 16.7% | 0.08 | -2.4% | -0.02% | -1.54% | — | — | — / — / — | — | active |
| 82 | MD2. Short: contest rules upside down, down market only | 15 min | $9812.52 | -1.9% | 80 | 0.89 | 46.2% | 0.96 | -14.1% | 0.0% | -1.87% | — | — | — / — / — | 46.4% (-20%) | active |
| 83 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9789.70 | -2.1% | 107 | 1.19 | 48.6% | 0.94 | -10.6% | -3.24% | 1.18% | — | — | — / — / — | 40.5% (-18%) | active |
| 84 | S120731. Bounce after a 8% drop · 5m | 5 min | $9723.09 | -2.8% | 35 | 0.39 | 40.0% | 0.91 | -13.5% | 1.4% | -4.12% | 42.9% | 45.7% | 34.3% / 34.3% / 25.7% | 38.0% (-23%) | active |
| 85 | RS121001. Momentum +2.7% in 2 candles · 5m · stop to breakeven after +1R · 4-hour chart · only in chop markets | 5 min | $9604.03 | -4.0% | 7 | 0.08 | 42.9% | 0.2 | -7.8% | -3.94% | -0.02% | 14.3% | 0.0% | 14.3% / 0.0% / 0.0% | — | active |
| 86 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $9594.07 | -4.1% | 35 | 0.39 | 37.1% | 0.87 | -14.1% | 0.91% | -4.93% | 42.9% | 48.6% | 37.1% / 34.3% / 22.9% | 33.5% (-25%) | active |
| 87 | B. Current bot, looks every 5 min | 5 min | $9358.49 | -6.4% | 182 | 2.02 | 34.1% | 0.94 | -38.4% | 20.89% | -22.59% | 35.6% | 37.8% | 29.5% / 6.6% / 23.5% | 10.5% (-54%) | active |
| 88 | I. Volume spike | 5 min | $9324.72 | -6.8% | 62 | 0.69 | 37.1% | 0.87 | -14.9% | 4.68% | -10.92% | 39.3% | 45.9% | 43.5% / 41.9% / 4.8% | 21.3% (-35%) | active |
| 89 | UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | 15 min | $9315.70 | -6.8% | 49 | 0.54 | 28.6% | 0.24 | -6.8% | -5.21% | -1.73% | 12.2% | 30.6% | 18.4% / 0.0% / 28.6% | 0.1% (-11%) | active |
| 90 | SC. Short: volume dump | 5 min | $9311.17 | -6.9% | 119 | 1.32 | 44.5% | 0.87 | -16.9% | -8.04% | 1.26% | — | — | — / — / — | 35.0% (-29%) | active |
| 91 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $9263.72 | -7.4% | 26 | 0.29 | 30.8% | 0.67 | -19.1% | 4.36% | -11.24% | 50.0% | 42.3% | 34.6% / 23.1% / 30.8% | 23.4% (-23%) | active |
| 92 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $9259.39 | -7.4% | 118 | 1.31 | 43.2% | 0.82 | -17.8% | -7.38% | -0.03% | — | — | — / — / — | 38.2% (-21%) | active |
| 93 | U. Bounce after a drop | 5 min | $9236.43 | -7.6% | 163 | 1.81 | 40.5% | 0.92 | -27.0% | -3.22% | -4.56% | 46.0% | 38.7% | 36.0% / 26.2% / 24.4% | 38.3% (-41%) | active |
| 94 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $9031.66 | -9.7% | 89 | 0.99 | 30.3% | 0.85 | -24.7% | 2.74% | -12.09% | 49.4% | 42.5% | 40.4% / 28.1% / 15.7% | 18.1% (-39%) | retired |
| 95 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $9006.29 | -9.9% | 34 | 0.38 | 26.5% | 0.75 | -17.7% | -1.0% | -9.02% | 42.4% | 39.4% | 35.3% / 35.3% / 23.5% | 26.4% (-33%) | active |
| 96 | CF2. Short: crowded longs | 15 min | $8935.43 | -10.7% | 121 | 1.34 | 47.1% | 0.81 | -24.1% | -12.3% | 1.89% | — | — | — / — / — | 21.6% (-33%) | active |
| 97 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $8718.99 | -12.8% | 96 | 1.07 | 29.2% | 0.82 | -28.5% | -3.01% | -10.1% | 50.0% | 40.4% | 41.7% / 40.6% / 10.4% | 12.8% (-42%) | retired |
| 98 | PF3. Contest rules, futures fees | 15 min | $8639.13 | -13.6% | 169 | 1.88 | 34.9% | 0.87 | -41.6% | 26.47% | -31.69% | 31.7% | 41.3% | 27.6% / 5.3% / 23.5% | 4.8% (-59%) | active |
| 99 | SA. Short: contest rules upside down | 15 min | $8481.65 | -15.2% | 163 | 1.81 | 46.0% | 0.8 | -21.5% | -17.92% | 3.34% | — | — | — / — / — | 20.4% (-39%) | active |
| 100 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $8285.73 | -17.1% | 191 | 2.12 | 46.1% | 0.81 | -30.9% | -20.41% | 4.11% | — | — | — / — / — | 30.8% (-39%) | active |
| 101 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $8252.85 | -17.5% | 99 | 1.1 | 27.3% | 0.76 | -32.0% | -7.71% | -10.57% | 50.0% | 38.8% | 41.4% / 42.4% / 8.1% | 6.4% (-47%) | retired |
| 102 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $8250.73 | -17.5% | 90 | 1.0 | 28.9% | 0.74 | -30.9% | -8.69% | -9.64% | 49.4% | 39.3% | 40.0% / 35.6% / 14.4% | 7.3% (-45%) | retired |
| 103 | SR. Short: random entries (control) | 5 min | $8185.21 | -18.1% | 327 | 3.63 | 51.4% | 0.81 | -30.4% | -25.92% | 10.49% | — | — | — / — / — | 27.0% (-41%) | active |
| 104 | F. Breakout, no filters | 15 min | $8148.08 | -18.5% | 184 | 2.04 | 39.1% | 0.81 | -34.8% | 6.71% | -23.64% | 30.2% | 37.4% | 24.2% / 4.3% / 21.5% | 7.2% (-53%) | retired |
| 105 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $7488.13 | -25.1% | 51 | 0.57 | 27.5% | 0.6 | -39.5% | -4.58% | -21.52% | 29.4% | 31.4% | 17.3% / 0.0% / 38.5% | 5.5% (-52%) | active |
| 106 | SD. Short: falling momentum | 5 min | $6908.89 | -30.9% | 249 | 2.77 | 42.2% | 0.68 | -36.0% | -22.78% | -10.53% | — | — | — / — / — | 2.2% (-58%) | active |
| 107 | CF1. Short squeeze: crowded shorts | 15 min | $6861.14 | -31.4% | 239 | 2.66 | 41.0% | 0.68 | -45.2% | 2.23% | -32.89% | 35.2% | 32.2% | 18.7% / 0.4% / 26.1% | 0.3% (-60%) | active |
| 108 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $6668.98 | -33.3% | 186 | 2.07 | 31.7% | 0.69 | -44.6% | -9.85% | -26.03% | 42.9% | 37.5% | 36.0% / 1.6% / 36.5% | 0.3% (-70%) | active |
| 109 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $6455.75 | -35.4% | 304 | 3.38 | 42.1% | 0.61 | -43.4% | -37.91% | 3.97% | — | — | — / — / — | 1.5% (-58%) | active |
| 110 | Y. Random entries (control) | 5 min | $5895.40 | -41.0% | 347 | 3.86 | 37.8% | 0.64 | -48.9% | -11.47% | -33.41% | 28.9% | 32.9% | 24.1% / 1.1% / 26.1% | 0.2% (-72%) | active |
| 111 | Z. Random entries, quick exits (control) | 5 min | $4078.79 | -59.2% | 1140 | 12.67 | 24.5% | 0.54 | -61.2% | -40.76% | -31.15% | 25.9% | 29.9% | 18.1% / 0.5% / 19.2% | 0.0% (-93%) | active |
| 112 | A. Current bot | 15 min | $382.54 | -23.5% | 202 | 2.24 | 33.2% | 0.81 | -43.4% | 1.85% | -24.88% | 34.2% | 37.7% | 27.5% / 7.4% / 24.0% | 2.2% (-68%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Every signal, no account rules (raw signal test)

Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run actually traded. Learn / check = first 60 / last 30 days. Random signals (Y) make -0.83% a trade: an idea needs clearly more. **Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version with more room.

| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| RS121003. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 24 | 45.8% | +7.47% | +6.90% | +0.14% / +7.19% | 79.2% | 6.15 | +3.51% | +7.6% | beats random, not enough to win |
| G5. Grok idea: flush bounce, -15% in 3 days, 2.5x target, held u | 49 | 51.0% | +5.73% | +5.16% | +0.90% / +6.12% | 61.2% | 3.47 | +1.46% | +7.4% | wins raw and in its run |
| S121013. Flush bounce: -23% in 3 days · 5m | 3 | 66.7% | +4.34% | +3.83% | — / +3.83% | 66.7% | 2.84 | +1.47% | +6.7% | beats random, not enough to win |
| S121011. Flush bounce: -16% in 3 days, Bitcoin-up only · 15m | 47 | 36.2% | +3.43% | +2.84% | +3.76% / +2.67% | 51.1% | 1.69 | +1.68% | +10.1% | wins raw and in its run |
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 100.0% | +2.18% | +1.90% | +1.21% / +3.02% | 67.6% | 3.34 | +1.92% | +14.6% | wins raw and in its run |
| R121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 94 | 19.1% | +1.94% | +1.39% | +1.39% / — | 59.6% | 1.84 | +1.27% | +9.2% | beats random, not enough to win |
| W120903. Short: weakest coins (bottom 15% by 7 days) · only when S&P  | 141 | 76.6% | +1.72% | +1.26% | +0.71% / +2.87% | 57.4% | 1.66 | +0.64% | +11.8% | wins raw and in its run |
| U121001. Short: 1.5R-in-a-week signs: coin vs its 50-day average unde | 125 | 9.6% | +1.75% | +1.20% | +2.71% / +0.12% | 55.2% | 1.4 | +3.37% | +15.4% | wins raw and in its run |
| N121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 602 | 12.0% | +1.70% | +1.14% | +0.35% / +2.85% | 57.6% | 1.54 | +0.76% | +13.2% | wins raw and in its run |
| Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 250 | 9.2% | +1.62% | +1.11% | +0.60% / +2.85% | 57.6% | 1.85 | +0.34% | +4.2% | wins raw and in its run |
| TD1. Daily trend: new 20-day high | 44 | 40.9% | +1.44% | +1.03% | +1.03% / — | 38.6% | 1.26 | +0.50% | +0.3% | beats random, not enough to win |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 460 | 12.4% | +1.59% | +1.02% | -0.21% / +3.00% | 45.9% | 1.46 | +1.08% | +18.8% | wins raw and in its run |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 638 | 12.2% | +1.58% | +1.01% | +0.45% / +2.08% | 58.8% | 1.51 | +1.36% | +31.3% | wins raw and in its run |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 51 | 66.7% | +1.57% | +0.96% | -0.82% / +2.82% | 35.3% | 1.28 | -0.70% | -9.9% | **hidden winner** |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 673 | 12.2% | +1.47% | +0.91% | +0.41% / +1.91% | 57.9% | 1.5 | +1.14% | +28.4% | wins raw and in its run |
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 665 | 12.2% | +1.46% | +0.90% | +0.40% / +1.90% | 57.4% | 1.47 | +1.36% | +33.3% | wins raw and in its run |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 649 | 11.6% | +1.39% | +0.84% | -0.17% / +3.00% | 49.5% | 1.43 | +1.23% | +25.9% | wins raw and in its run |
| N121014. Short: early signs of a drop: S&P 500 over the last hour (ma | 681 | 11.6% | +1.30% | +0.76% | -0.02% / +2.43% | 55.2% | 1.39 | +0.63% | +14.0% | wins raw and in its run |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 515 | 13.4% | +1.27% | +0.71% | -0.28% / +2.31% | 48.3% | 1.37 | +0.52% | +8.1% | wins raw and in its run |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 514 | 13.4% | +1.24% | +0.68% | -0.32% / +2.31% | 48.4% | 1.35 | +0.50% | +8.3% | wins raw and in its run |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 511 | 12.7% | +1.22% | +0.65% | -0.13% / +1.92% | 49.3% | 1.3 | +1.08% | +21.4% | wins raw and in its run |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 104 | 28.8% | +1.16% | +0.65% | +0.65% / — | 38.5% | 1.32 | +1.39% | +10.6% | beats random, not enough to win |
| SK3. Short: stocks falling, coin turning down | 418 | 8.9% | +1.14% | +0.63% | -0.85% / +2.11% | 46.7% | 1.44 | +0.85% | +8.1% | wins raw and in its run |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 731 | 11.6% | +1.16% | +0.61% | +0.06% / +1.70% | 55.4% | 1.35 | +0.90% | +23.0% | wins raw and in its run |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 723 | 11.6% | +1.15% | +0.60% | +0.05% / +1.71% | 55.2% | 1.33 | +1.08% | +27.3% | wins raw and in its run |
| Z. Random entries, quick exits (control) | 3501 | 32.6% | -0.09% | -0.58% | -0.49% / -0.76% | 27.1% | 0.47 | -0.62% | -59.2% | beats random, not enough to win |
| Y. Random entries (control) | 1752 | 19.8% | -0.32% | -0.83% | -0.57% / -1.31% | 36.5% | 0.58 | -0.78% | -41.0% | no better than random |
| A. Current bot | 1443 | 14.0% | -0.52% | -1.22% | -0.97% / -1.94% | 30.7% | 0.49 | -0.78% | -23.5% | no better than random |

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 42.2%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| RS121002. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | 34 | 84.2% | +1.15% / +3.76% | +1.23% / +3.04% | target 2R, stop x2 | +2.47% / +4.26% | +1.32% | +3.48% / +5.03% / +4.26% |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | 35 | 80.0% | +1.30% / +3.76% | +0.11% / +0.86% | target 2R, stop x2 | +2.59% / +3.75% | +1.32% | +1.92% / +4.46% / +3.75% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 72.2% | +0.33% / +2.94% | -0.16% / +3.10% | target 1.5R, stop x2 | +0.32% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 29 | 71.4% | +2.57% / — | +1.62% / — | hold 12h | +2.90% / — | — | — / — / — |
| TD2. Short: daily downtrend, new 20-day low | 37 | 70.6% | +0.45% / +2.94% | +0.78% / +3.10% | target 1.5R, stop x2 | +0.46% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 37 | 70.6% | +0.45% / +2.94% | +0.78% / +3.10% | target 1.5R, stop x2 | +0.46% / +2.73% | +0.08% | +0.60% / +3.02% / +2.73% |
| SK3. Short: stocks falling, coin turning down | 37 | 68.2% | -0.33% / +4.12% | -0.95% / +2.97% | target 2R, 12h | +0.69% / +1.16% | -0.11% | +1.16% / -0.11% / +1.85% |
| N121015. Short: early signs of a drop: S&P 500 over the last hour (ma | 104 | 68.1% | +0.64% / +2.87% | +0.27% / +1.32% | target 1R, stop x1.5 | +0.88% / +2.48% | -0.02% | +2.33% / +2.48% / +5.41% |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 86 | 66.7% | +0.54% / +3.20% | +0.63% / +1.85% | target 1.5R | +0.94% / +2.06% | +0.32% | +2.06% / +1.95% / +4.16% |
| S121029. Short: Daily trend: new 20-day high, Bitcoin-up only · 5m ·  | 29 | 66.7% | +0.43% / +3.76% | +0.87% / +2.37% | target 2R, stop x1.5 | +2.20% / +3.99% | +0.30% | +3.70% / +3.99% / +3.86% |
| Q121001. Short: 1.5R-in-a-day signs: 10-year Treasury yield today -0. | 44 | 66.7% | +1.07% / +2.20% | +0.59% / -0.07% | target 1R, stop x1.5 | +1.52% / +1.29% | -0.38% | +1.45% / +1.29% / +2.21% |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | 65.6% | +0.54% / +3.42% | +0.58% / +1.42% | target 2R | +0.93% / +2.34% | +0.34% | +2.34% / +2.88% / +2.85% |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 77 | 65.5% | +0.74% / +2.88% | +0.51% / +2.76% | target 3R | +0.98% / +3.35% | +0.27% | +3.35% / +2.53% / +3.97% |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | 65.4% | +4.80% / +3.08% | +2.41% / +1.55% | hold 24h | +4.75% / +1.15% | -0.62% | +1.15% / +1.60% / -0.16% |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 118 | 64.6% | +0.32% / +3.29% | -0.16% / +0.08% | target 3R | +0.69% / +3.44% | +0.39% | +3.44% / +3.28% / +3.57% |
| G4. Grok exit on volume spike (futures fees), 2.5x target | 50 | 64.4% | +2.01% / +0.02% | +0.90% / -0.16% | hold 12h | +2.58% / -0.64% | -0.65% | -0.64% / -0.34% / -0.46% |
| Q121002. Short: 1.5R-in-a-day signs: day of the week (0 = Monday, UTC | 25 | 63.6% | +0.03% / +4.78% | -0.33% / +3.55% | target 1R, stop x2 | -0.01% / +4.28% | +0.22% | +4.28% / +2.21% / +4.28% |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 80 | 63.5% | -0.28% / +3.33% | +0.20% / +1.81% | target 1.5R, stop x1.5 | +0.95% / +2.99% | +0.44% | +2.03% / +2.99% / +2.71% |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | 30 | 63.0% | +2.25% / — | +1.39% / — | hold 12h | +2.27% / — | — | — / — / — |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 71 | 63.0% | -0.16% / +1.40% | -0.47% / +2.73% | target 1R, stop x2 | +0.68% / +2.42% | +0.71% | +0.68% / +1.43% / +2.42% |
| A. Current bot | 204 | 45.9% | +0.35% / -2.40% | -0.22% / -2.06% | hold 12h, stop x1.5 | -0.10% / -2.39% | -1.31% | -2.45% / -2.39% / -3.52% |
| Z. Random entries, quick exits (control) | 1142 | 43.1% | +0.17% / -0.82% | -0.52% / -0.84% | hold 24h, stop x2 | -0.37% / -1.27% | -0.60% | -0.60% / -0.59% / -1.27% |
| Y. Random entries (control) | 350 | 41.3% | +0.38% / -0.95% | -0.45% / -1.33% | hold 24h, stop x1.5 | -0.09% / -1.51% | -0.59% | -1.43% / -1.51% / -1.34% |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N120912. Short: early signs of a drop: S&P 500 over the last hour (ma | 81 | +4.74% | +2.02% | 44.7% | 6.2% | 3.7% | 8.3% | 16.0 |
| N121004. Short: early signs of a drop: S&P 500 over the last hour (ma | 78 | +4.80% | +2.04% | 44.6% | 6.4% | 3.8% | 10.6% | 17.5 |
| N121009. Contest rules, up market only · sweep: stop x0.75 | 67 | +5.90% | +1.43% | 24.6% | 11.9% | 3.0% | 6.9% | 5.6 |
| MD1. Contest rules, up market only | 67 | +5.90% | +1.42% | 24.4% | 11.9% | 3.0% | 6.9% | 5.6 |
| N121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 82 | +4.60% | +1.80% | 41.3% | 7.3% | 4.9% | 14.6% | 15.0 |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | 84 | +4.50% | +1.72% | 39.3% | 10.7% | 3.6% | 9.8% | 16.0 |
| X121001. Short: early signs of a drop: S&P 500 over the last hour (ma | 75 | +5.90% | +2.08% | 36.2% | 21.3% | 10.7% | 15.0% | 22.2 |
| N121012. Contest rules, up market only · sweep: time limit x2 | 55 | +6.41% | +1.48% | 24.2% | 12.7% | 3.6% | 11.5% | 6.8 |
| N121010. Contest rules, up market only · sweep: stop x1.5 | 64 | +5.59% | +1.20% | 21.9% | 12.5% | 4.7% | 3.6% | 6.8 |
| N121013. Short: early signs of a drop: S&P 500 over the last hour (ma | 85 | +4.37% | +1.53% | 36.2% | 11.8% | 4.7% | 15.7% | 15.9 |
| N121005. Contest rules, up market only · sweep: breakout_lookback 20  | 68 | +5.68% | +1.07% | 19.6% | 13.2% | 2.9% | 3.4% | 4.8 |
| N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1.5 | 74 | +5.47% | +1.11% | 20.7% | 16.2% | 2.7% | 5.7% | 6.8 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 65 | +5.44% | +1.86% | 34.3% | 13.8% | 10.8% | 18.2% | 17.8 |
| W120901. Grok exit on volume spike (futures fees), 2.5x target · only | 28 | +6.53% | +2.40% | 36.7% | 21.4% | 14.3% | 7.1% | 2.5 |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 57 | +7.00% | +2.07% | 29.6% | 24.6% | 19.3% | 26.9% | 19.7 |
| N121015. Short: early signs of a drop: S&P 500 over the last hour (ma | 103 | +3.92% | +1.20% | 32.9% | 7.8% | 1.9% | 1.7% | 8.4 |
| BE1. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 62 | +7.77% | +1.54% | 23.5% | 33.9% | 6.5% | 6.5% | 5.4 |
| S121036. Short: Bounce after a 10% drop · 5m · down market · 1-hour c | 20 | +9.75% | +2.22% | 22.7% | 15.0% | 0.0% | 0.0% | 11.2 |
| R121003. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | 35 | +8.63% | +2.18% | 28.4% | 37.1% | 5.7% | 10.5% | 5.8 |
| H121002. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | +5.15% | +1.76% | 34.1% | 11.6% | 9.3% | 13.0% | 10.7 |
| Y. Random entries (control) | 347 | +3.12% | -0.40% | -8.4% | 10.1% | 2.9% | 7.6% | 6.2 |
| Z. Random entries, quick exits (control) | 1140 | +1.50% | -0.15% | -2.9% | 0.8% | 0.1% | 0.7% | 1.7 |
| A. Current bot | 202 | +4.10% | -0.28% | 0.6% | 16.8% | 5.0% | 13.4% | 4.2 |

## Big-firm scorecard

What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero (firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were tried today (29); 0.95+ counts. Beta: how much it just follows Bitcoin (-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.

| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N121004. Short: early signs of a drop: S&P 500 over the last hou | 3.46 | 6.71 | 2.39 | 0.502 | -0.27 | 5.54% | 49.5% | 69.2% | -4.09% | -7.16% | 43.2 days |
| N121001. Short: early signs of a drop: S&P 500 over the last hou | 3.28 | 6.26 | 2.22 | 0.463 | -0.27 | 4.85% | 48.4% | 69.2% | -4.1% | -7.25% | 22.3 days |
| N121009. Contest rules, up market only · sweep: stop x0.75 | 3.09 | 7.62 | 1.4 | 0.416 | 0.09 | 10.4% | 16.5% | 23.1% | -3.34% | -6.07% | 72.7 days |
| R121003. Momentum +2.7% in 2 candles · 5m · stop to breakeven af | 3.0 | 6.11 | 1.27 | 0.402 | 0.06 | 5.71% | 27.5% | 30.8% | -2.56% | -1.91% | 55.6 days |
| N121013. Short: early signs of a drop: S&P 500 over the last hou | 2.72 | 5.09 | 1.86 | 0.35 | -0.27 | 3.38% | 45.1% | 61.5% | -4.1% | -7.25% | 22.3 days |
| N121005. Contest rules, up market only · sweep: breakout_lookbac | 2.71 | 5.43 | 1.09 | 0.344 | 0.14 | 8.89% | 17.6% | 23.1% | -3.31% | -6.35% | 70.9 days |
| X121001. Short: early signs of a drop: S&P 500 over the last hou | 2.57 | 4.91 | 1.81 | 0.32 | -0.37 | 2.91% | 42.9% | 69.2% | -4.12% | -11.23% | 46.5 days |
| N121010. Contest rules, up market only · sweep: stop x1.5 | 2.6 | 6.29 | 1.16 | 0.31 | 0.06 | 8.62% | 16.5% | 23.1% | -3.34% | -6.34% | 72.7 days |
| N121007. Contest rules, up market only · sweep: vol_mult 2 -> 1. | 2.52 | 5.27 | 1.28 | 0.304 | 0.16 | 9.12% | 18.7% | 23.1% | -4.41% | -3.75% | 70.9 days |
| N121012. Contest rules, up market only · sweep: time limit x2 | 2.54 | 6.0 | 1.22 | 0.298 | 0.12 | 9.62% | 15.4% | 23.1% | -4.49% | -6.18% | 72.7 days |
| H121002. Short: early signs of a drop: S&P 500 over the last hou | 2.4 | 4.54 | 1.31 | 0.289 | -0.19 | 2.22% | 36.3% | 46.2% | -3.11% | -2.94% | 26.0 days |
| R121002. Short: early signs of a drop: S&P 500 over the last hou | 2.46 | 5.4 | 0.99 | 0.287 | -0.03 | 2.51% | 14.3% | 23.1% | -1.72% | -1.29% | 37.6 days |
| N121015. Short: early signs of a drop: S&P 500 over the last hou | 2.28 | 4.14 | 1.69 | 0.271 | -0.29 | 1.98% | 40.7% | 53.8% | -4.16% | -6.17% | 33.8 days |
| H121001. Contest rules, up market only · Asia, London, US evenin | 1.93 | 3.83 | 0.85 | 0.203 | 0.08 | 6.06% | 17.6% | 23.1% | -4.01% | -2.6% | 70.9 days |
| X121003. Short: Moving-average cross, any trend, Bitcoin-up only | 1.74 | 2.75 | 1.12 | 0.196 | -0.38 | -0.32% | 45.1% | 46.2% | -6.39% | -7.93% | 63.9 days |
| N121011. Contest rules, up market only · sweep: time limit x0.5 | 1.88 | 3.98 | 0.82 | 0.191 | 0.06 | 5.9% | 15.4% | 23.1% | -3.94% | -6.23% | 70.9 days |
| N121014. Short: early signs of a drop: S&P 500 over the last hou | 1.59 | 2.8 | 1.01 | 0.167 | -0.32 | 0.33% | 42.9% | 53.8% | -4.09% | -10.71% | 61.7 days |
| R121001. Short: early signs of a drop: S&P 500 over the last hou | 1.54 | 2.6 | 1.0 | 0.162 | -0.06 | 2.12% | 24.2% | 38.5% | -4.09% | -7.16% | 41.4 days |
| N121002. Short: early signs of a drop: S&P 500 over the last hou | 1.46 | 2.42 | 1.1 | 0.154 | -0.34 | -0.05% | 49.5% | 53.8% | -5.31% | -12.34% | 69.3 days |
| N120912. Short: early signs of a drop: S&P 500 over the last hou | 3.67 | 7.14 | 2.49 | 0.132 | -0.27 | 6.08% | 49.5% | 69.2% | -4.09% | -7.16% | 22.3 days |
| Y. Random entries (control) | -5.03 | -5.78 | -3.76 | 0.0 | 0.48 | -9.9% | 40.7% | 7.7% | -6.55% | -12.49% | 78.2 days |
| Z. Random entries, quick exits (control) | -10.61 | -10.4 | -10.85 | 0.0 | 0.24 | -25.57% | 12.1% | 7.7% | -8.6% | -12.54% | 89.9 days |
| A. Current bot | -1.95 | -3.07 | -2.17 | 0.0 | 0.3 | -3.66% | 35.2% | 15.4% | -6.69% | -8.16% | 72.7 days |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| N120912 | +33.3% | 100% of 3 | yes | time limit x2: +31.3% |
| MD1 | +29.2% | 100% of 8 | yes | breakout_lookback 20 -> 27: +35.6% |
| X120901 | +27.3% | 100% of 3 | yes | stop x0.75: +23.0% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H121001 | MD1 | Asia (7 PM-2 AM ET), London (2-8 AM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| H121002 | N120816 | US morning (8 AM-12 PM ET) | $+730.93 / $+1787.72 | no |
| R121001 | X120901 | market: up or chop | $+0.00 / $+1835.52 | no |
| R121002 | N120816 | market: chop | $+0.00 / $+1787.72 | no |
| R121003 | BE1 | market: up or chop | $+0.00 / $+170.67 | no |
