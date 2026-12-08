# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 32 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 51 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $728.23 | +45.6% | 59 | 0.66 | 52.5% | 1.97 | -11.8% | 15.06% | 26.59% | — | — | — / — / — | 98.8% (+17%) | active |
| 2 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $721.33 | +44.3% | 70 | 0.78 | 58.6% | 1.9 | -12.9% | 11.48% | 29.41% | — | — | — / — / — | 99.2% (+18%) | active |
| 3 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $694.89 | +39.0% | 75 | 0.83 | 52.0% | 1.79 | -13.7% | 9.57% | 26.84% | — | — | — / — / — | 97.8% (+8%) | active |
| 4 | N120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x0.75 | 5 min | $672.72 | +34.5% | 79 | 0.88 | 48.1% | 1.61 | -13.7% | 11.47% | 20.69% | — | — | — / — / — | 97.3% (+5%) | retired |
| 5 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $667.93 | +33.6% | 78 | 0.87 | 48.7% | 1.62 | -13.7% | 11.47% | 19.83% | — | — | — / — / — | 97.4% (+6%) | active |
| 6 | N120814. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x1.5 | 5 min | $648.55 | +29.7% | 81 | 0.9 | 50.6% | 1.55 | -14.5% | 5.2% | 23.3% | — | — | — / — / — | 97.7% (+5%) | retired |
| 7 | MD2. Short: contest rules upside down, down market only | 15 min | $647.49 | +29.5% | 79 | 0.88 | 60.8% | 1.84 | -7.5% | 0.0% | 29.5% | — | — | — / — / — | 98.7% (+8%) | active |
| 8 | N120809. Short: contest rules upside down, down market only · sweep: stop x0.75 | 15 min | $647.49 | +29.5% | 79 | 0.88 | 60.8% | 1.84 | -7.5% | 0.0% | 29.5% | — | — | — / — / — | 98.7% (+8%) | retired |
| 9 | N120810. Short: contest rules upside down, down market only · sweep: stop x1.5 | 15 min | $646.20 | +29.2% | 79 | 0.88 | 60.8% | 1.83 | -7.5% | 0.0% | 29.24% | — | — | — / — / — | 98.6% (+8%) | retired |
| 10 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $635.57 | +27.1% | 81 | 0.9 | 50.6% | 1.51 | -14.3% | 4.62% | 21.5% | — | — | — / — / — | 97.1% (+4%) | active |
| 11 | H120802. Short: contest rules upside down, down market only · London only | 15 min | $622.20 | +24.4% | 53 | 0.59 | 60.4% | 1.87 | -6.6% | 0.0% | 24.44% | — | — | — / — / — | 96.8% (+3%) | retired |
| 12 | N120805. Short: contest rules upside down, down market only · sweep: breakout_lookback 20 -> 15 | 15 min | $618.46 | +23.7% | 81 | 0.9 | 51.9% | 1.48 | -11.2% | 0.0% | 23.69% | — | — | — / — / — | 92.0% (-4%) | retired |
| 13 | N120812. Short: contest rules upside down, down market only · sweep: time limit x2 | 15 min | $618.06 | +23.6% | 58 | 0.64 | 56.9% | 1.62 | -9.6% | 0.0% | 23.61% | — | — | — / — / — | 94.8% (-1%) | retired |
| 14 | N120811. Short: contest rules upside down, down market only · sweep: time limit x0.5 | 15 min | $617.14 | +23.4% | 122 | 1.36 | 52.5% | 1.54 | -11.2% | 0.0% | 23.43% | — | — | — / — / — | 97.6% (+3%) | retired |
| 15 | N120813. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: stop x0.75 | 5 min | $615.02 | +23.0% | 84 | 0.93 | 48.8% | 1.39 | -14.3% | 4.62% | 17.57% | — | — | — / — / — | 93.0% (-3%) | retired |
| 16 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $609.86 | +22.0% | 39 | 0.43 | 43.6% | 1.74 | -4.3% | 15.44% | 5.66% | 46.2% | 46.2% | 46.2% / 33.3% / 15.4% | 94.2% (-1%) | active |
| 17 | TD2. Short: daily downtrend, new 20-day low | 15 min | $606.37 | +21.3% | 46 | 0.51 | 50.0% | 1.57 | -13.6% | -2.38% | 24.22% | — | — | — / — / — | 91.8% (-4%) | active |
| 18 | H120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · US morning only | 5 min | $605.07 | +21.0% | 52 | 0.58 | 51.9% | 1.56 | -7.6% | 12.11% | 7.95% | — | — | — / — / — | 92.7% (-4%) | retired |
| 19 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $591.96 | +18.4% | 50 | 0.56 | 42.0% | 1.35 | -10.5% | 0.0% | 18.39% | — | — | — / — / — | 84.7% (-10%) | active |
| 20 | N120806. Short: contest rules upside down, down market only · sweep: breakout_lookback 20 -> 27 | 15 min | $586.56 | +17.3% | 80 | 0.89 | 53.8% | 1.42 | -10.4% | 0.0% | 17.31% | — | — | — / — / — | 89.8% (-4%) | retired |
| 21 | N120807. Short: contest rules upside down, down market only · sweep: vol_mult 2 -> 1.5 | 15 min | $585.64 | +17.1% | 84 | 0.93 | 56.0% | 1.39 | -9.8% | 0.0% | 17.13% | — | — | — / — / — | 88.3% (-5%) | retired |
| 22 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $583.13 | +16.6% | 53 | 0.59 | 39.6% | 1.48 | -8.6% | 13.91% | 2.38% | 47.2% | 32.1% | 52.8% / 24.5% / 17.0% | 84.7% (-9%) | active |
| 23 | R120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · chop market only | 5 min | $577.66 | +15.5% | 19 | 0.21 | 57.9% | 2.3 | -4.2% | 12.78% | 2.44% | — | — | — / — / — | — | retired |
| 24 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $574.17 | +14.8% | 55 | 0.61 | 32.7% | 1.17 | -18.5% | 23.69% | -7.16% | 47.3% | 40.0% | 40.4% / 35.1% / 19.3% | 58.7% (-30%) | active |
| 25 | H120803. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · US morning only | 5 min | $569.78 | +14.0% | 53 | 0.59 | 50.9% | 1.36 | -7.4% | 7.96% | 5.56% | — | — | — / — / — | 85.1% (-9%) | retired |
| 26 | N120803. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x0.5 | 5 min | $569.33 | +13.9% | 97 | 1.08 | 48.5% | 1.24 | -15.9% | -4.67% | 19.45% | — | — | — / — / — | 83.0% (-10%) | retired |
| 27 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $568.97 | +13.8% | 109 | 1.21 | 53.2% | 1.43 | -7.3% | 1.26% | 12.38% | — | — | — / — / — | 91.7% (-4%) | active |
| 28 | D120805. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $568.97 | +13.8% | 109 | 1.21 | 53.2% | 1.43 | -7.3% | 1.26% | 12.38% | — | — | — / — / — | 91.7% (-4%) | new idea (not added) |
| 29 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $568.71 | +13.7% | 45 | 0.5 | 42.2% | 1.45 | -7.6% | 9.76% | 3.63% | 40.0% | 35.6% | 53.3% / 22.2% / 17.8% | 78.1% (-11%) | active |
| 30 | R120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · chop market only | 5 min | $567.34 | +13.5% | 20 | 0.22 | 60.0% | 2.05 | -4.1% | 8.23% | 4.84% | — | — | — / — / — | 94.7% (-0%) | retired |
| 31 | N120808. Short: contest rules upside down, down market only · sweep: vol_mult 2 -> 2.66 | 15 min | $567.15 | +13.4% | 73 | 0.81 | 53.4% | 1.32 | -9.9% | 0.0% | 13.43% | — | — | — / — / — | 86.5% (-7%) | retired |
| 32 | N120815. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x0.5 | 5 min | $565.48 | +13.1% | 97 | 1.08 | 50.5% | 1.23 | -15.7% | -6.7% | 21.22% | — | — | — / — / — | 84.1% (-9%) | retired |
| 33 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $556.97 | +11.4% | 55 | 0.61 | 34.5% | 1.22 | -9.4% | 15.44% | -3.5% | 43.6% | 43.6% | 50.0% / 26.8% / 14.3% | 73.3% (-17%) | active |
| 34 | PF1. Volume spike (5x), futures fees | 5 min | $551.98 | +10.4% | 86 | 0.96 | 39.5% | 1.19 | -10.0% | 13.91% | -3.09% | 40.7% | 38.4% | 52.3% / 25.6% / 15.1% | 71.0% (-16%) | active |
| 35 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $543.58 | +8.7% | 109 | 1.21 | 35.8% | 1.11 | -18.5% | 8.35% | 0.33% | 41.7% | 42.6% | 51.4% / 37.6% / 3.7% | 67.4% (-26%) | active |
| 36 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $540.16 | +8.0% | 46 | 0.51 | 39.1% | 1.16 | -17.3% | -9.93% | 19.94% | — | — | — / — / — | 67.4% (-22%) | active |
| 37 | G2. Grok: bounce after an 8% drop, 2.5x target, Alpaca fees | 5 min | $535.35 | +7.1% | 55 | 0.61 | 32.7% | 1.06 | -20.6% | 17.81% | -9.12% | 47.3% | 40.0% | 40.4% / 35.1% / 19.3% | 46.6% (-36%) | active |
| 38 | SA. Short: contest rules upside down | 15 min | $535.22 | +7.0% | 183 | 2.03 | 53.0% | 1.08 | -20.3% | -9.42% | 18.18% | — | — | — / — / — | 77.2% (-18%) | active |
| 39 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $530.19 | +6.0% | 80 | 0.89 | 37.5% | 1.11 | -16.6% | 14.47% | -7.37% | 48.8% | 36.2% | 43.8% / 20.0% / 27.5% | 51.6% (-22%) | active |
| 40 | SK3. Short: stocks falling, coin turning down | 5 min | $525.70 | +5.1% | 41 | 0.46 | 51.2% | 1.21 | -11.8% | -3.2% | 8.62% | — | — | — / — / — | 69.9% (-12%) | active |
| 41 | S120819. Short: Buy the dip, RSI under 24, any trend · 5m | 5 min | $520.65 | +4.1% | 138 | 1.53 | 26.1% | 1.07 | -24.4% | -3.06% | 7.42% | — | — | — / — / — | 68.8% (-21%) | new idea (not added) |
| 42 | S120815. Short: Daily trend: new 20-day high · 5m | 5 min | $520.55 | +4.1% | 66 | 0.73 | 30.3% | 1.09 | -10.3% | -5.8% | 10.52% | — | — | — / — / — | 63.0% (-18%) | new idea (not added) |
| 43 | S120817. Short: Moving-average cross, any trend, Bitcoin-up only · 15m | 15 min | $520.19 | +4.0% | 196 | 2.18 | 35.2% | 1.04 | -12.5% | 4.39% | -0.34% | — | — | — / — / — | 55.1% (-29%) | new idea (not added) |
| 44 | S120826. Short: Volume spike +5.5% on 2.6x volume · 15m | 15 min | $519.77 | +4.0% | 11 | 0.12 | 54.5% | 1.72 | -7.8% | -3.14% | 7.32% | — | — | — / — / — | — | new idea (not added) |
| 45 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $519.73 | +4.0% | 108 | 1.2 | 36.1% | 1.04 | -19.8% | 3.52% | 0.41% | 43.5% | 43.5% | 53.2% / 35.8% / 5.5% | 53.7% (-28%) | active |
| 46 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $517.28 | +3.5% | 86 | 0.96 | 39.5% | 1.06 | -14.2% | 11.1% | -6.88% | 43.0% | 39.5% | 46.5% / 26.7% / 20.9% | 52.6% (-22%) | active |
| 47 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $513.49 | +2.7% | 118 | 1.31 | 50.0% | 1.08 | -11.3% | -5.01% | 8.11% | — | — | — / — / — | 65.5% (-13%) | active |
| 48 | S120823. Bounce after a 7% drop · 5m | 5 min | $509.07 | +1.8% | 31 | 0.34 | 48.4% | 1.06 | -17.4% | 17.0% | -12.98% | 35.5% | 12.9% | 35.5% / 16.1% / 29.0% | 47.1% (-24%) | active |
| 49 | S120801. Strongest coins (top 8% by 7 days) · 15m · chop market | 15 min | $505.49 | +1.1% | 52 | 0.58 | 38.5% | 1.02 | -25.6% | 10.28% | -8.32% | 40.4% | 40.4% | 30.8% / 0.0% / 46.2% | 41.9% (-36%) | new idea (not added) |
| 50 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $502.20 | +0.4% | 86 | 0.96 | 39.5% | 1.01 | -15.0% | 7.9% | -6.91% | 40.7% | 38.4% | 52.3% / 25.6% / 15.1% | 45.1% (-25%) | active |
| 51 | S120831. Short: Follow stocks: Nasdaq +1.3% today · 15m · up/chop market | 15 min | $502.08 | +0.4% | 7 | 0.08 | 28.6% | 1.15 | -2.0% | 0.42% | -0.0% | — | — | — / — / — | — | new idea (not added) |
| 52 | S120806. Short: Breakout 10-candle high, 2.3x volume · 15m | 15 min | $500.31 | +0.1% | 208 | 2.31 | 27.9% | 0.98 | -31.2% | -20.1% | 25.23% | — | — | — / — / — | 60.3% (-26%) | new idea (not added) |
| 53 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 54 | S120827. Short: Buy extreme fear (Fear & Greed under 20), Bitcoin-up only · 5m | 5 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 55 | S120832. Buy extreme fear (Fear & Greed under 27) · 15m · up/chop market | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 56 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $488.77 | -2.2% | 49 | 0.54 | 38.8% | 0.95 | -17.5% | 2.68% | -4.8% | 26.5% | 51.0% | 42.9% / 38.8% / 10.2% | 39.4% (-27%) | active |
| 57 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $488.10 | -2.4% | 109 | 1.21 | 34.9% | 0.97 | -23.5% | 0.23% | -2.61% | 41.7% | 42.6% | 51.4% / 37.6% / 3.7% | 43.3% (-35%) | active |
| 58 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $484.43 | -3.1% | 70 | 0.78 | 37.1% | 0.94 | -17.5% | 7.75% | -10.08% | 41.4% | 38.6% | 45.7% / 24.3% / 21.4% | 35.8% (-28%) | active |
| 59 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $483.75 | -3.2% | 42 | 0.47 | 38.1% | 0.89 | -14.0% | -5.66% | 2.56% | 40.5% | 35.7% | 52.4% / 19.0% / 19.0% | 38.5% (-20%) | active |
| 60 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $482.14 | -3.6% | 43 | 0.48 | 46.5% | 0.89 | -14.6% | 2.91% | -6.3% | 53.5% | 39.5% | 58.1% / 20.9% / 16.3% | 33.4% (-25%) | active |
| 61 | S120731. Bounce after a 8% drop · 5m | 5 min | $480.64 | -3.9% | 59 | 0.66 | 44.1% | 0.91 | -14.1% | 0.56% | -4.41% | 47.5% | 42.4% | 40.7% / 35.6% / 18.6% | 33.9% (-27%) | active |
| 62 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $471.31 | -5.7% | 59 | 0.66 | 42.4% | 0.87 | -14.8% | 2.0% | -7.58% | 47.5% | 42.4% | 40.7% / 33.9% / 20.3% | 28.9% (-29%) | active |
| 63 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $470.08 | -6.0% | 227 | 2.52 | 45.8% | 0.94 | -30.7% | -20.08% | 17.64% | — | — | — / — / — | 60.6% (-29%) | active |
| 64 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $467.02 | -6.6% | 118 | 1.31 | 38.1% | 0.94 | -27.4% | 1.29% | -7.78% | 37.6% | 38.5% | 46.6% / 30.5% / 13.6% | 30.2% (-55%) | active |
| 65 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $466.67 | -6.7% | 101 | 1.12 | 33.7% | 0.91 | -21.2% | -0.15% | -6.52% | 39.6% | 45.5% | 50.0% / 35.3% / 6.9% | 33.4% (-37%) | active |
| 66 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $462.74 | -7.5% | 65 | 0.72 | 36.9% | 0.91 | -26.4% | 9.72% | -15.65% | 31.2% | 45.3% | 24.6% / 0.0% / 30.8% | 26.9% (-45%) | active |
| 67 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $457.53 | -8.5% | 64 | 0.71 | 34.4% | 0.82 | -24.0% | 1.69% | -10.02% | 42.2% | 40.6% | 53.8% / 24.6% / 12.3% | 21.8% (-32%) | active |
| 68 | CF2. Short: crowded longs | 15 min | $440.62 | -11.9% | 115 | 1.28 | 42.6% | 0.81 | -24.5% | -12.37% | 0.56% | — | — | — / — / — | 24.5% (-33%) | active |
| 69 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $438.41 | -12.3% | 104 | 1.16 | 30.8% | 0.84 | -23.4% | -7.04% | -5.68% | 40.4% | 45.2% | 51.4% / 31.4% / 10.5% | 22.4% (-41%) | active |
| 70 | SR. Short: random entries (control) | 5 min | $426.80 | -14.6% | 330 | 3.67 | 48.8% | 0.85 | -35.4% | -30.15% | 22.2% | — | — | — / — / — | 40.9% (-35%) | active |
| 71 | MD1. Contest rules, up market only | 15 min | $425.90 | -14.8% | 82 | 0.91 | 42.7% | 0.75 | -23.6% | -14.82% | 0.0% | 30.5% | 37.8% | 28.0% / 11.0% / 31.7% | 10.7% (-37%) | active |
| 72 | SC. Short: volume dump | 5 min | $408.08 | -18.4% | 176 | 1.96 | 46.6% | 0.78 | -27.6% | -23.96% | 7.33% | — | — | — / — / — | 19.3% (-40%) | active |
| 73 | TD1. Daily trend: new 20-day high | 15 min | $407.60 | -18.5% | 22 | 0.24 | 27.3% | 0.53 | -30.8% | -18.48% | 0.0% | 13.6% | 18.2% | 22.7% / 0.0% / 22.7% | 9.7% (-36%) | active |
| 74 | SK2. Follow stocks, futures fees | 5 min | $389.50 | -22.1% | 28 | 0.31 | 21.4% | 0.12 | -22.7% | -7.65% | -15.65% | 21.4% | 21.4% | 14.3% / 0.0% / 17.9% | 0.0% (-28%) | active |
| 75 | U. Bounce after a drop | 5 min | $388.81 | -22.2% | 195 | 2.17 | 41.5% | 0.78 | -27.0% | -10.23% | -13.38% | 45.6% | 33.8% | 43.6% / 22.1% / 23.6% | 8.0% (-53%) | active |
| 76 | A. Current bot | 15 min | $385.83 | -22.8% | 123 | 1.37 | 42.3% | 0.71 | -31.1% | -22.14% | -0.9% | 31.7% | 39.8% | 27.6% / 9.8% / 27.6% | 1.9% (-48%) | active |
| 77 | I. Volume spike | 5 min | $378.84 | -24.2% | 101 | 1.12 | 36.6% | 0.71 | -34.8% | -14.21% | -11.68% | 46.5% | 37.6% | 48.5% / 46.5% / 4.0% | 4.6% (-54%) | active |
| 78 | M. Big breakouts | 5 min | $376.39 | -24.7% | 53 | 0.59 | 24.5% | 0.57 | -36.0% | -10.7% | -15.7% | 18.9% | 41.5% | 26.4% / 9.4% / 28.3% | 1.8% (-46%) | active |
| 79 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $372.43 | -25.5% | 28 | 0.31 | 14.3% | 0.08 | -26.0% | -8.53% | -18.57% | 21.4% | 21.4% | 14.3% / 0.0% / 17.9% | 0.0% (-31%) | active |
| 80 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $358.06 | -28.4% | 172 | 1.91 | 36.6% | 0.73 | -44.3% | -10.58% | -19.91% | 35.9% | 37.1% | 30.5% / 3.4% / 31.0% | 0.7% (-64%) | active |
| 81 | SD. Short: falling momentum | 5 min | $355.72 | -28.9% | 315 | 3.5 | 43.2% | 0.76 | -37.6% | -29.57% | 1.01% | — | — | — / — / — | 7.0% (-58%) | active |
| 82 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $355.34 | -28.9% | 321 | 3.57 | 44.9% | 0.73 | -39.0% | -32.17% | 4.77% | — | — | — / — / — | 8.0% (-50%) | active |
| 83 | N. Volume spike, tight exits | 5 min | $353.98 | -29.2% | 109 | 1.21 | 40.4% | 0.61 | -35.4% | -14.97% | -16.74% | 55.0% | 33.9% | 46.8% / 46.8% / 3.7% | 1.1% (-52%) | active |
| 84 | K. Current entries, wide exits | 15 min | $352.51 | -29.5% | 142 | 1.58 | 32.4% | 0.72 | -43.1% | -3.03% | -27.3% | 29.3% | 45.0% | 29.4% / 3.5% / 30.8% | 1.0% (-63%) | active |
| 85 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $349.72 | -30.1% | 67 | 0.74 | 29.9% | 0.47 | -33.2% | 0.0% | -30.06% | 38.8% | 46.3% | 22.9% / 2.9% / 44.3% | 0.9% (-44%) | active |
| 86 | L. Current bot, only when Bitcoin is trending up | 15 min | $348.10 | -30.4% | 83 | 0.92 | 33.7% | 0.54 | -39.6% | -17.03% | -16.09% | 26.5% | 38.6% | 24.1% / 8.4% / 30.1% | 0.2% (-51%) | active |
| 87 | PF3. Contest rules, futures fees | 15 min | $338.35 | -32.3% | 195 | 2.17 | 37.9% | 0.69 | -43.0% | -9.27% | -25.41% | 29.0% | 39.9% | 26.2% / 7.2% / 26.7% | 0.0% (-64%) | active |
| 88 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $318.40 | -36.3% | 231 | 2.57 | 35.1% | 0.7 | -37.0% | -22.89% | -17.42% | 46.3% | 35.5% | 28.3% / 1.7% / 46.8% | 0.2% (-72%) | active |
| 89 | B. Current bot, looks every 5 min | 5 min | $316.82 | -36.6% | 204 | 2.27 | 31.4% | 0.68 | -46.1% | -10.84% | -28.93% | 34.2% | 38.6% | 27.0% / 7.4% / 27.9% | 0.2% (-73%) | active |
| 90 | SE. Short: fade a spike | 5 min | $315.43 | -36.9% | 174 | 1.93 | 40.2% | 0.57 | -40.9% | -30.52% | -9.2% | — | — | — / — / — | 0.2% (-58%) | active |
| 91 | D. Looser breakout | 15 min | $286.46 | -42.7% | 208 | 2.31 | 32.2% | 0.61 | -45.2% | -22.9% | -25.69% | 33.0% | 42.2% | 29.2% / 7.2% / 32.5% | 0.1% (-74%) | active |
| 92 | CF1. Short squeeze: crowded shorts | 15 min | $286.00 | -42.8% | 290 | 3.22 | 36.2% | 0.62 | -48.3% | -10.66% | -35.97% | 34.4% | 37.2% | 17.4% / 1.4% / 31.1% | 0.0% (-72%) | active |
| 93 | LA. Contest bot rules, limit buys | 15 min | $283.63 | -43.3% | 195 | 2.17 | 34.9% | 0.6 | -48.4% | -17.99% | -30.83% | 32.1% | 38.9% | 26.2% / 5.6% / 29.2% | 0.0% (-73%) | active |
| 94 | L7. Random entries, limit buys (control) | 5 min | $281.29 | -43.7% | 326 | 3.62 | 36.2% | 0.63 | -46.8% | -19.36% | -30.23% | 32.5% | 34.4% | 22.4% / 1.2% / 31.9% | 0.0% (-75%) | active |
| 95 | Q. Momentum burst | 5 min | $266.71 | -46.7% | 269 | 2.99 | 37.9% | 0.59 | -47.4% | -37.68% | -14.41% | 37.2% | 40.9% | 36.4% / 5.2% / 33.1% | 0.0% (-74%) | active |
| 96 | Y. Random entries (control) | 5 min | $258.72 | -48.3% | 320 | 3.56 | 37.8% | 0.57 | -49.1% | -25.25% | -30.78% | 31.6% | 32.5% | 17.5% / 0.9% / 29.4% | 0.0% (-76%) | active |
| 97 | X. Moving-average cross, any trend | 5 min | $257.41 | -48.5% | 296 | 3.29 | 35.1% | 0.57 | -48.8% | -32.8% | -23.39% | 35.5% | 34.5% | 20.9% / 2.7% / 26.0% | 0.0% (-75%) | active |
| 98 | G. Buy the dip | 15 min | $256.84 | -48.6% | 168 | 1.87 | 31.0% | 0.49 | -50.6% | -28.45% | -28.21% | 30.7% | 35.5% | 21.2% / 0.0% / 27.1% | 0.0% (-72%) | active |
| 99 | E. Looser breakout, every 5 min | 5 min | $256.13 | -48.8% | 211 | 2.34 | 30.3% | 0.56 | -48.8% | -23.67% | -32.89% | 33.2% | 39.3% | 27.0% / 7.1% / 28.4% | 0.0% (-78%) | active |
| 100 | H. Moving-average cross | 15 min | $251.29 | -49.7% | 178 | 1.98 | 35.4% | 0.47 | -50.7% | -33.8% | -24.08% | 32.4% | 34.1% | 25.7% / 3.9% / 22.9% | 0.1% (-70%) | active |
| 101 | W. Buy the dip, any trend | 5 min | $247.69 | -50.5% | 299 | 3.32 | 37.1% | 0.54 | -50.5% | -34.05% | -24.89% | 26.4% | 36.5% | 21.1% / 0.0% / 29.8% | 0.0% (-76%) | active |
| 102 | F. Breakout, no filters | 15 min | $242.69 | -51.5% | 219 | 2.43 | 34.7% | 0.52 | -56.2% | -25.96% | -34.44% | 32.3% | 36.9% | 23.6% / 6.4% / 26.8% | 0.0% (-78%) | active |
| 103 | J. Current entries, tight exits | 15 min | $236.69 | -52.7% | 298 | 3.31 | 31.9% | 0.51 | -53.3% | -43.54% | -16.15% | 35.6% | 34.6% | 26.8% / 6.4% / 28.5% | 0.0% (-78%) | active |
| 104 | Z. Random entries, quick exits (control) | 5 min | $217.55 | -56.5% | 580 | 6.44 | 27.6% | 0.46 | -56.5% | -56.49% | 0.0% | 34.5% | 29.3% | 20.5% / 0.3% / 21.2% | 0.0% (-76%) | active |
| 105 | P. Fast breakout, no filters, every 5 min | 5 min | $202.54 | -59.5% | 473 | 5.26 | 30.4% | 0.41 | -59.5% | -59.49% | 0.0% | 39.1% | 29.8% | 27.9% / 3.6% / 24.3% | 0.0% (-76%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 48.2%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

| Strategy | Entries | Went up 1R first | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|
| N120811. Short: contest rules upside down, down market only · sweep:  | 124 | 71.4% | +0.13% / +0.63% | hold 24h | +1.70% / +1.17% | +0.05% | +1.17% / +1.35% / +1.41% |
| S120823. Bounce after a 7% drop · 5m | 31 | 66.7% | +0.79% / -2.73% | target 1.5R, stop x2 | +3.10% / -1.13% | +0.69% | -2.77% / -2.77% / -1.13% |
| TD1. Daily trend: new 20-day high | 22 | 66.7% | -2.64% / — | hold 1h | -0.61% / — | — | — / — / — |
| N120806. Short: contest rules upside down, down market only · sweep:  | 82 | 64.7% | +1.08% / +0.42% | target 3R, stop x2 | +2.48% / +1.33% | -0.00% | +0.34% / +0.06% / +1.33% |
| H120802. Short: contest rules upside down, down market only · London  | 55 | 64.5% | +1.21% / +1.08% | target 3R, stop x2 | +2.35% / +1.10% | -0.58% | +1.83% / +1.53% / +1.10% |
| MD2. Short: contest rules upside down, down market only | 80 | 64.4% | +0.41% / +1.13% | hold 24h | +1.83% / +1.12% | +0.20% | +1.12% / +1.27% / +1.85% |
| N120809. Short: contest rules upside down, down market only · sweep:  | 80 | 64.4% | +0.41% / +1.13% | hold 24h | +1.83% / +1.12% | +0.20% | +1.12% / +1.27% / +1.85% |
| N120810. Short: contest rules upside down, down market only · sweep:  | 80 | 64.4% | +0.38% / +1.13% | hold 24h | +1.80% / +1.12% | +0.20% | +1.12% / +1.27% / +1.86% |
| N120807. Short: contest rules upside down, down market only · sweep:  | 86 | 64.0% | +0.74% / +0.44% | target 3R, stop x2 | +2.47% / +1.80% | +0.14% | +0.29% / +0.59% / +1.80% |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | 39 | 63.9% | +1.77% / — | target 3R | +2.09% / — | — | — / — / — |
| N120812. Short: contest rules upside down, down market only · sweep:  | 59 | 61.1% | -0.19% / +1.48% | hold 24h | +0.50% / +0.92% | -0.02% | +0.92% / +1.16% / -0.35% |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 77 | 60.8% | +0.50% / +3.98% | target 1.5R, stop x1.5 | +0.86% / +3.35% | +0.10% | +1.89% / +3.35% / +1.99% |
| N120805. Short: contest rules upside down, down market only · sweep:  | 82 | 60.0% | -0.06% / +0.98% | target 3R, stop x2 | +0.50% / +2.44% | +0.01% | +2.02% / +2.36% / +2.44% |
| R120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 20 | 60.0% | +1.77% / — | target 3R | +2.09% / — | — | — / — / — |
| PF2. Momentum (+4.8%/6 candles), futures fees | 109 | 59.8% | +0.13% / +1.01% | target 3R, stop x1.5 | +1.40% / +1.56% | +0.27% | +1.33% / +1.56% / +0.54% |
| S120728. Momentum +4.8% in 6 candles · 15m | 109 | 59.8% | -0.27% / +0.61% | target 3R, stop x1.5 | +1.00% / +1.16% | -0.13% | +0.93% / +1.16% / +0.14% |
| N120815. Short: early signs of a drop: S&P 500 over the last hour (ma | 99 | 59.7% | -0.20% / +2.06% | target 1.5R, stop x2 | +0.64% / +4.63% | +0.90% | +0.90% / +4.76% / +4.63% |
| TD2. Short: daily downtrend, new 20-day low | 48 | 59.3% | -0.00% / +3.28% | target 1R, stop x1.5 | -0.10% / +2.61% | -0.01% | +1.77% / +2.61% / +3.45% |
| N120814. Short: early signs of a drop: S&P 500 over the last hour (ma | 83 | 58.9% | +0.47% / +2.71% | target 1.5R, stop x1.5 | +0.76% / +3.49% | +1.03% | +4.33% / +3.49% / +4.80% |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 83 | 58.9% | +0.38% / +2.63% | target 1.5R, stop x2 | +0.78% / +4.46% | +1.10% | +4.13% / +4.54% / +4.46% |
| Z. Random entries, quick exits (control) | 580 | 50.4% | -0.60% / — | target 3R, stop x2 | -0.00% / — | — | — / — / — |
| A. Current bot | 123 | 49.4% | -0.68% / — | hold 24h | -0.36% / — | — | — / — / — |
| Y. Random entries (control) | 320 | 46.0% | -0.80% / -1.51% | target 3R, stop x2 | -0.36% / -2.66% | -0.83% | -1.64% / -0.92% / -2.66% |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| X120804 | +33.6% | 100% of 4 | yes | time limit x2: +45.6% |
| MD2 | +29.5% | 100% of 8 | yes | stop x0.75: +29.5% |
| X120801 | +27.1% | 100% of 4 | yes | time limit x2: +44.3% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120801 | X120804 | US morning (8 AM-12 PM ET) | $+55.50 / $+137.25 | no |
| H120802 | MD2 | London (2-8 AM ET) | $+81.24 / $+128.54 | no |
| H120803 | X120801 | US morning (8 AM-12 PM ET) | $+37.06 / $+99.18 | no |
| R120802 | X120804 | market: chop | $+0.00 / $+137.25 | no |
| R120804 | X120801 | market: chop | $+0.00 / $+99.18 | no |
| R120805 | G1 | market: up | $+0.00 / $-33.58 | yes |
