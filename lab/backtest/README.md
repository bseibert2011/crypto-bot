# Strategy lab: past-price test

Replayed 90.0 days of real Coinbase prices (2026-09-09 to 2026-12-08) on 94 coins. Every strategy started with $500 of play money under the contest bot's house rules, fees and slippage.
Also tested 55 brand-new strategy ideas today; the 10 best are listed as "new idea".


| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N120806. Short: daily downtrend, new 20-day low · sweep: time limit x2 | 15 min | $738.50 | +47.7% | 56 | 0.62 | 55.4% | 1.92 | -12.9% | 7.05% | 37.97% | — | — | — / — / — | 96.4% (+6%) | active |
| 2 | N120805. Short: daily downtrend, new 20-day low · sweep: time limit x0.5 | 15 min | $695.88 | +39.2% | 70 | 0.78 | 50.0% | 1.57 | -18.1% | 7.34% | 29.65% | — | — | — / — / — | 92.5% (-4%) | active |
| 3 | N120803. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 15 min | $693.30 | +38.7% | 41 | 0.46 | 48.8% | 1.71 | -13.2% | 7.0% | 29.59% | — | — | — / — / — | 90.8% (-8%) | retired |
| 4 | TD2. Short: daily downtrend, new 20-day low | 15 min | $679.23 | +35.9% | 56 | 0.62 | 51.8% | 1.62 | -13.0% | 6.72% | 27.3% | — | — | — / — / — | 91.8% (-6%) | active |
| 5 | R120802. Short: daily downtrend, new 20-day low · chop market only | 15 min | $554.45 | +10.9% | 21 | 0.23 | 52.4% | 1.6 | -8.2% | 6.72% | 3.91% | — | — | — / — / — | 82.6% (-7%) | retired |
| 6 | K120802. Short: big-swing signs: 10-year Treasury yield today -0.7% to +0.2% and S&P 500 today -0.4% to +0.3% · 15m | 15 min | $547.49 | +9.5% | 26 | 0.29 | 53.8% | 1.37 | -13.7% | -3.01% | 12.9% | — | — | — / — / — | 75.2% (-12%) | new idea (not added) |
| 7 | H120801. Short: daily downtrend, new 20-day low · Asia, US morning only | 15 min | $527.18 | +5.4% | 57 | 0.63 | 40.4% | 1.08 | -21.2% | 6.12% | -0.65% | — | — | — / — / — | 59.8% (-29%) | retired |
| 8 | N120801. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 15 min | $516.78 | +3.4% | 69 | 0.77 | 43.5% | 1.04 | -21.3% | 0.5% | 2.84% | — | — | — / — / — | 56.0% (-37%) | retired |
| 9 | R120806. Short: stocks falling, coin turning down · chop market only | 5 min | $511.91 | +2.4% | 8 | 0.09 | 62.5% | 1.64 | -4.2% | 4.5% | -2.03% | — | — | — / — / — | — | retired |
| 10 | FG2. Short: extreme greed (Fear & Greed over 80) | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | active |
| 11 | S120827. Short: Buy extreme fear (Fear & Greed under 20), Bitcoin-up only · 5m | 5 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 12 | S120832. Buy extreme fear (Fear & Greed under 27) · 15m · up/chop market | 15 min | $500.00 | +0.0% | 0 | 0.0 | — | — | 0.0% | 0.0% | 0.0% | — | — | — / — / — | — | new idea (not added) |
| 13 | K120801. Short: big-swing signs: yesterday's close vs the 20-day low +35.3% or more and 10-year Treasury yield to · 15m | 15 min | $495.86 | -0.8% | 53 | 0.59 | 39.6% | 0.88 | -25.9% | -7.16% | 6.81% | — | — | — / — / — | 36.4% (-41%) | new idea (not added) |
| 14 | S120831. Short: Follow stocks: Nasdaq +1.3% today · 15m · up/chop market | 15 min | $495.21 | -1.0% | 5 | 0.06 | 60.0% | 0.57 | -2.3% | -1.28% | 0.32% | — | — | — / — / — | — | new idea (not added) |
| 15 | R120805. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 · down market only | 5 min | $486.95 | -2.6% | 41 | 0.46 | 46.3% | 0.98 | -19.2% | 0.0% | -2.61% | — | — | — / — / — | 45.7% (-26%) | retired |
| 16 | A. Current bot | 15 min | $462.59 | -7.5% | 134 | 1.49 | 43.3% | 0.92 | -23.9% | -7.48% | 0.0% | 38.8% | 41.0% | 32.8% / 13.4% / 31.3% | 23.0% (-42%) | active |
| 17 | S120808. Buy extreme fear (Fear & Greed under 26), limit buys · 15m | 15 min | $430.70 | -13.9% | 34 | 0.38 | 38.2% | 0.72 | -24.4% | 0.0% | -13.86% | 45.5% | 39.4% | 25.7% / 2.9% / 37.1% | 25.0% (-37%) | new idea (not added) |
| 18 | G3. Grok exit on our best short: down market, 2.5x target | 15 min | $419.42 | -16.1% | 58 | 0.64 | 41.4% | 0.76 | -19.1% | 0.0% | -16.12% | — | — | — / — / — | 17.4% (-40%) | active |
| 19 | S120815. Short: Daily trend: new 20-day high · 5m | 5 min | $413.05 | -17.4% | 130 | 1.44 | 33.1% | 0.83 | -33.1% | -0.68% | -16.83% | — | — | — / — / — | 22.6% (-54%) | new idea (not added) |
| 20 | MD2. Short: contest rules upside down, down market only | 15 min | $397.16 | -20.6% | 102 | 1.13 | 35.3% | 0.73 | -31.7% | 0.0% | -20.57% | — | — | — / — / — | 19.2% (-49%) | active |
| 21 | N120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: stop x1.5 | 5 min | $380.89 | -23.8% | 87 | 0.97 | 41.4% | 0.72 | -29.1% | -20.1% | -4.65% | — | — | — / — / — | 14.0% (-49%) | active |
| 22 | SK3. Short: stocks falling, coin turning down | 5 min | $372.08 | -25.6% | 40 | 0.44 | 25.0% | 0.42 | -29.7% | -17.75% | -9.53% | — | — | — / — / — | 3.1% (-42%) | active |
| 23 | N120816. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R · sweep: time limit x2 | 5 min | $370.27 | -25.9% | 92 | 1.02 | 46.7% | 0.69 | -31.6% | -22.71% | -4.19% | — | — | — / — / — | 6.1% (-51%) | active |
| 24 | X120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 2R | 5 min | $355.14 | -29.0% | 100 | 1.11 | 47.0% | 0.65 | -32.8% | -25.46% | -4.72% | — | — | — / — / — | 3.7% (-52%) | active |
| 25 | S120830. Moving-average cross · 5m · chop market · Asia, London, US evening only | 5 min | $345.28 | -30.9% | 59 | 0.66 | 37.3% | 0.31 | -35.9% | -23.35% | -9.91% | 30.5% | 40.7% | 20.3% / 3.4% / 25.4% | 0.0% (-42%) | new idea (not added) |
| 26 | X120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R | 5 min | $337.69 | -32.5% | 89 | 0.99 | 38.2% | 0.61 | -36.5% | -27.25% | -7.17% | — | — | — / — / — | 3.9% (-55%) | active |
| 27 | SK1. Follow stocks: Nasdaq up, coin lagging | 5 min | $334.08 | -33.2% | 31 | 0.34 | 16.1% | 0.11 | -33.5% | -8.3% | -27.14% | 22.6% | 32.3% | 16.1% / 0.0% / 32.3% | 0.0% (-40%) | active |
| 28 | SK2. Follow stocks, futures fees | 5 min | $334.08 | -33.2% | 31 | 0.34 | 16.1% | 0.11 | -33.5% | -8.3% | -27.14% | 22.6% | 32.3% | 16.1% / 0.0% / 32.3% | 0.0% (-40%) | active |
| 29 | N120804. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m · exit: target 3R · sweep: time limit x2 | 5 min | $332.74 | -33.5% | 77 | 0.86 | 35.1% | 0.6 | -39.9% | -31.65% | -2.64% | — | — | — / — / — | 3.2% (-56%) | active |
| 30 | S120801. Strongest coins (top 8% by 7 days) · 15m · chop market | 15 min | $323.51 | -35.3% | 69 | 0.77 | 26.1% | 0.65 | -61.0% | -25.75% | -12.85% | 39.1% | 49.3% | 37.7% / 4.3% / 24.6% | 1.6% (-74%) | new idea (not added) |
| 31 | S120805. Short: Bounce after a 8% drop · 15m | 15 min | $320.82 | -35.8% | 108 | 1.2 | 36.1% | 0.69 | -37.5% | -22.65% | -17.05% | — | — | — / — / — | 6.0% (-70%) | new idea (not added) |
| 32 | S120820. Short: Momentum +2.9% in 5 candles · 15m | 15 min | $314.71 | -37.1% | 76 | 0.84 | 30.3% | 0.54 | -42.4% | -28.68% | -11.75% | — | — | — / — / — | 2.1% (-63%) | active |
| 33 | MD1. Contest rules, up market only | 15 min | $308.69 | -38.3% | 105 | 1.17 | 31.4% | 0.57 | -38.3% | -38.26% | 0.0% | 42.9% | 38.1% | 46.7% / 14.3% / 20.0% | 0.7% (-63%) | active |
| 34 | TD1. Daily trend: new 20-day high | 15 min | $306.14 | -38.8% | 34 | 0.38 | 11.8% | 0.41 | -45.4% | -36.35% | -3.81% | 11.8% | 23.5% | 20.6% / 0.0% / 5.9% | 0.7% (-63%) | active |
| 35 | T120801. Volume spike (5x), futures fees · up/chop market only · looser exits | 5 min | $279.76 | -44.0% | 73 | 0.81 | 23.3% | 0.34 | -44.0% | -41.43% | -4.48% | 42.5% | 41.1% | 38.4% / 30.1% / 24.7% | 0.1% (-59%) | active |
| 36 | G2. Grok: bounce after an 8% drop, 2.5x target, Alpaca fees | 5 min | $277.93 | -44.4% | 103 | 1.14 | 28.2% | 0.62 | -49.7% | -35.7% | -13.56% | 45.6% | 42.7% | 41.7% / 35.9% / 15.5% | 0.1% (-79%) | active |
| 37 | G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | 5 min | $277.93 | -44.4% | 103 | 1.14 | 28.2% | 0.62 | -49.7% | -35.7% | -13.56% | 45.6% | 42.7% | 41.7% / 35.9% / 15.5% | 0.1% (-79%) | active |
| 38 | R120803. Grok exit on volume spike (futures fees), 2.5x target · up/chop market only | 5 min | $274.45 | -45.1% | 58 | 0.64 | 20.7% | 0.32 | -45.7% | -44.64% | -0.84% | 43.1% | 46.6% | 41.4% / 24.1% / 25.9% | 0.0% (-59%) | active |
| 39 | FG1. Buy extreme fear (Fear & Greed under 20) | 15 min | $263.26 | -47.4% | 82 | 0.91 | 30.5% | 0.33 | -48.9% | 0.0% | -47.35% | 38.8% | 51.2% | 34.1% / 3.5% / 42.4% | 0.0% (-64%) | active |
| 40 | S120838. Buy the dip, RSI under 23, any trend · 15m | 15 min | $255.46 | -48.9% | 65 | 0.72 | 35.4% | 0.41 | -53.3% | -22.06% | -34.45% | 34.4% | 39.1% | 16.7% / 0.0% / 33.3% | 0.0% (-69%) | active |
| 41 | S120825. Bounce after a 4% drop, Bitcoin-up only · 15m | 15 min | $254.67 | -49.1% | 69 | 0.77 | 17.4% | 0.22 | -49.3% | -41.98% | -12.22% | 31.9% | 58.0% | 37.7% / 24.6% / 29.0% | 0.0% (-59%) | active |
| 42 | S120734. Momentum +2.7% in 2 candles · 5m | 5 min | $243.63 | -51.3% | 110 | 1.22 | 24.5% | 0.38 | -52.5% | -34.41% | -25.71% | 37.3% | 48.2% | 45.9% / 22.5% / 20.7% | 0.0% (-68%) | active |
| 43 | S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | 15 min | $241.80 | -51.6% | 96 | 1.07 | 26.0% | 0.38 | -55.8% | -45.93% | -10.56% | 39.6% | 44.8% | 42.7% / 33.3% / 18.8% | 0.0% (-71%) | active |
| 44 | M. Big breakouts | 5 min | $237.54 | -52.5% | 75 | 0.83 | 24.0% | 0.34 | -52.5% | -41.44% | -18.87% | 41.3% | 40.0% | 26.7% / 14.7% / 29.3% | 0.0% (-69%) | active |
| 45 | D120802. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $237.03 | -52.6% | 126 | 1.4 | 23.0% | 0.31 | -55.5% | -40.13% | -20.82% | — | — | — / — / — | 0.0% (-66%) | active |
| 46 | PF3. Contest rules, futures fees | 15 min | $231.99 | -53.6% | 159 | 1.77 | 30.8% | 0.5 | -53.6% | -52.89% | -1.52% | 40.3% | 38.4% | 40.3% / 13.2% / 23.3% | 0.0% (-80%) | active |
| 47 | ST1. Strongest coins (top 15% by 7 days) | 15 min | $224.36 | -55.1% | 173 | 1.92 | 37.6% | 0.48 | -55.7% | -55.13% | 0.0% | 51.4% | 39.3% | 45.7% / 0.6% / 38.2% | 0.0% (-80%) | active |
| 48 | G4. Grok exit on volume spike (futures fees), 2.5x target | 5 min | $222.48 | -55.5% | 100 | 1.11 | 24.0% | 0.37 | -57.6% | -44.64% | -19.62% | 44.4% | 43.4% | 42.6% / 30.7% / 18.8% | 0.0% (-73%) | active |
| 49 | S120823. Bounce after a 7% drop · 5m | 5 min | $219.35 | -56.1% | 95 | 1.06 | 23.2% | 0.47 | -60.2% | -35.54% | -31.94% | 37.9% | 31.6% | 45.3% / 28.4% / 18.9% | 0.0% (-84%) | active |
| 50 | LA. Contest bot rules, limit buys | 15 min | $213.21 | -57.4% | 149 | 1.66 | 31.5% | 0.45 | -57.4% | -57.36% | 0.0% | 40.9% | 37.6% | 36.2% / 13.4% / 26.2% | 0.0% (-81%) | active |
| 51 | D120801. Short: early signs of a drop: S&P 500 over the last hour (market open) +0.1% or more and price change over the · 5m | 5 min | $211.41 | -57.7% | 128 | 1.42 | 25.0% | 0.23 | -59.7% | -42.8% | -26.08% | — | — | — / — / — | 0.0% (-68%) | active |
| 52 | CF1. Short squeeze: crowded shorts | 15 min | $209.68 | -58.1% | 200 | 2.22 | 29.5% | 0.44 | -58.3% | -47.11% | -20.71% | 33.0% | 36.0% | 25.5% / 1.5% / 33.5% | 0.0% (-79%) | active |
| 53 | H. Moving-average cross | 15 min | $207.58 | -58.5% | 146 | 1.62 | 28.1% | 0.43 | -58.7% | -56.79% | -3.93% | 38.4% | 37.0% | 33.6% / 3.4% / 30.8% | 0.0% (-81%) | active |
| 54 | L4. Momentum +4.8% in 6 candles · 15m · limit buys lower | 15 min | $205.48 | -58.9% | 145 | 1.61 | 30.3% | 0.42 | -60.2% | -58.9% | 0.0% | 42.1% | 51.7% | 58.6% / 24.1% / 13.8% | 0.0% (-78%) | active |
| 55 | U. Bounce after a drop | 5 min | $203.84 | -59.2% | 171 | 1.9 | 31.6% | 0.41 | -59.2% | -59.23% | 0.0% | 54.4% | 39.8% | 39.8% / 28.7% / 20.5% | 0.0% (-79%) | active |
| 56 | F. Breakout, no filters | 15 min | $202.38 | -59.5% | 146 | 1.62 | 28.1% | 0.42 | -59.5% | -59.52% | 0.0% | 41.1% | 38.4% | 28.8% / 14.4% / 25.3% | 0.0% (-82%) | active |
| 57 | T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser exits | 5 min | $202.31 | -59.5% | 125 | 1.39 | 24.8% | 0.34 | -59.8% | -39.02% | -33.64% | 41.9% | 45.2% | 33.3% / 31.0% / 26.2% | 0.0% (-75%) | active |
| 58 | ST2. Short: weakest coins (bottom 15% by 7 days) | 15 min | $199.91 | -60.0% | 185 | 2.06 | 44.9% | 0.41 | -60.8% | -51.58% | -17.43% | — | — | — / — / — | 0.0% (-77%) | active |
| 59 | X. Moving-average cross, any trend | 5 min | $197.70 | -60.5% | 194 | 2.16 | 26.8% | 0.4 | -60.5% | -60.46% | 0.0% | 38.7% | 38.7% | 27.8% / 5.7% / 27.3% | 0.0% (-80%) | active |
| 60 | LB. Contest bot rules, limit buys 0.5% lower | 15 min | $197.46 | -60.5% | 134 | 1.49 | 25.4% | 0.39 | -60.5% | -60.51% | 0.0% | 41.0% | 39.6% | 36.6% / 11.9% / 26.1% | 0.0% (-81%) | active |
| 61 | L7. Random entries, limit buys (control) | 5 min | $197.33 | -60.5% | 202 | 2.24 | 28.7% | 0.39 | -60.8% | -57.79% | -6.51% | 36.1% | 28.7% | 30.7% / 0.5% / 23.3% | 0.0% (-80%) | active |
| 62 | S120731. Bounce after a 8% drop · 5m | 5 min | $194.65 | -61.1% | 137 | 1.52 | 27.0% | 0.39 | -61.8% | -50.26% | -21.74% | 51.1% | 40.9% | 39.4% / 38.0% / 15.3% | 0.0% (-82%) | active |
| 63 | R120801. Volume spike (5x), futures fees · up/chop market only | 5 min | $187.90 | -62.4% | 107 | 1.19 | 25.2% | 0.19 | -62.4% | -58.44% | -9.58% | 40.2% | 43.0% | 37.4% / 29.9% / 28.0% | 0.0% (-73%) | active |
| 64 | L5. Bounce after a 8% drop · 5m · limit buys | 5 min | $187.64 | -62.5% | 136 | 1.51 | 27.2% | 0.37 | -63.0% | -46.93% | -29.28% | 51.5% | 41.9% | 44.1% / 32.4% / 17.6% | 0.0% (-82%) | active |
| 65 | T120702. Momentum +4.8% in 6 candles · 15m · limit buys · looser exits | 15 min | $186.66 | -62.7% | 127 | 1.41 | 25.2% | 0.37 | -63.6% | -62.67% | 0.0% | 48.8% | 41.7% | 46.5% / 30.7% / 15.7% | 0.0% (-81%) | active |
| 66 | S120720. Volume spike +2.4% on 3.2x volume · 5m | 5 min | $185.46 | -62.9% | 106 | 1.18 | 18.9% | 0.35 | -62.9% | -62.91% | 0.0% | 48.1% | 33.0% | 40.6% / 29.2% / 23.6% | 0.0% (-83%) | active |
| 67 | L. Current bot, only when Bitcoin is trending up | 15 min | $184.26 | -63.1% | 111 | 1.23 | 26.1% | 0.29 | -63.8% | -51.63% | -23.82% | 35.1% | 45.9% | 27.9% / 13.5% / 36.0% | 0.0% (-78%) | active |
| 68 | L3. Momentum +4.8% in 6 candles · 15m · limit buys | 15 min | $184.17 | -63.2% | 138 | 1.53 | 26.8% | 0.36 | -64.1% | -63.17% | 0.0% | 42.0% | 50.0% | 47.1% / 34.1% / 10.1% | 0.0% (-81%) | active |
| 69 | Y. Random entries (control) | 5 min | $183.18 | -63.4% | 196 | 2.18 | 25.5% | 0.35 | -63.4% | -63.36% | 0.0% | 40.3% | 31.6% | 24.5% / 0.0% / 24.0% | 0.0% (-80%) | active |
| 70 | W. Buy the dip, any trend | 5 min | $181.96 | -63.6% | 197 | 2.19 | 28.9% | 0.35 | -64.3% | -62.74% | -2.34% | 34.5% | 38.1% | 25.9% / 0.0% / 26.4% | 0.0% (-80%) | active |
| 71 | K. Current entries, wide exits | 15 min | $180.97 | -63.8% | 123 | 1.37 | 22.8% | 0.34 | -63.8% | -56.52% | -16.77% | 42.3% | 34.1% | 38.2% / 5.7% / 28.5% | 0.0% (-82%) | active |
| 72 | SA. Short: contest rules upside down | 15 min | $180.02 | -64.0% | 185 | 2.06 | 32.4% | 0.34 | -64.0% | -55.7% | -18.72% | — | — | — / — / — | 0.0% (-79%) | active |
| 73 | PF2. Momentum (+4.8%/6 candles), futures fees | 15 min | $179.96 | -64.0% | 134 | 1.49 | 26.1% | 0.34 | -64.9% | -64.01% | 0.0% | 44.0% | 47.8% | 47.0% / 35.1% / 8.2% | 0.0% (-81%) | active |
| 74 | S120728. Momentum +4.8% in 6 candles · 15m | 15 min | $179.96 | -64.0% | 134 | 1.49 | 26.1% | 0.34 | -64.9% | -64.01% | 0.0% | 44.0% | 47.8% | 47.0% / 35.1% / 8.2% | 0.0% (-81%) | active |
| 75 | H120802. Current bot · US morning, US evening only | 15 min | $179.95 | -64.0% | 141 | 1.57 | 29.1% | 0.34 | -64.0% | -57.93% | -14.46% | 41.1% | 44.0% | 35.5% / 11.3% / 29.8% | 0.0% (-82%) | retired |
| 76 | D. Looser breakout | 15 min | $179.60 | -64.1% | 148 | 1.64 | 29.1% | 0.34 | -64.1% | -64.08% | 0.0% | 36.5% | 41.2% | 33.8% / 10.8% / 29.7% | 0.0% (-82%) | active |
| 77 | L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | 5 min | $177.66 | -64.5% | 158 | 1.76 | 27.8% | 0.33 | -64.5% | -51.15% | -27.27% | 44.3% | 43.7% | 39.9% / 19.0% / 30.4% | 0.0% (-81%) | active |
| 78 | E. Looser breakout, every 5 min | 5 min | $176.80 | -64.6% | 136 | 1.51 | 25.0% | 0.33 | -64.8% | -64.64% | 0.0% | 40.4% | 40.4% | 33.1% / 12.5% / 34.6% | 0.0% (-82%) | active |
| 79 | I. Volume spike | 5 min | $176.75 | -64.7% | 129 | 1.43 | 31.8% | 0.33 | -65.5% | -64.65% | 0.0% | 44.2% | 44.2% | 43.4% / 43.4% / 8.5% | 0.0% (-81%) | active |
| 80 | SR. Short: random entries (control) | 5 min | $171.04 | -65.8% | 204 | 2.27 | 29.9% | 0.3 | -66.9% | -62.75% | -8.18% | — | — | — / — / — | 0.0% (-79%) | active |
| 81 | B. Current bot, looks every 5 min | 5 min | $170.65 | -65.9% | 139 | 1.54 | 26.6% | 0.31 | -65.9% | -65.87% | 0.0% | 42.4% | 37.4% | 34.5% / 14.4% / 33.8% | 0.0% (-82%) | active |
| 82 | SC. Short: volume dump | 5 min | $168.01 | -66.4% | 164 | 1.82 | 34.1% | 0.3 | -66.8% | -66.4% | 0.0% | — | — | — / — / — | 0.0% (-80%) | active |
| 83 | Q. Momentum burst | 5 min | $166.62 | -66.7% | 170 | 1.89 | 29.4% | 0.29 | -66.7% | -66.68% | 0.0% | 42.9% | 44.1% | 39.4% / 17.6% / 33.5% | 0.0% (-81%) | active |
| 84 | L6. Bounce after a 8% drop · 5m · limit buys lower | 5 min | $165.79 | -66.8% | 126 | 1.4 | 23.0% | 0.29 | -67.7% | -41.67% | -43.16% | 45.2% | 43.7% | 50.8% / 22.2% / 21.4% | 0.0% (-83%) | active |
| 85 | SB. Short: breakdowns, any trend, every 5 min | 5 min | $154.05 | -69.2% | 194 | 2.16 | 27.3% | 0.25 | -69.2% | -67.62% | -4.85% | — | — | — / — / — | 0.0% (-81%) | active |
| 86 | CF2. Short: crowded longs | 15 min | $153.75 | -69.2% | 142 | 1.58 | 26.1% | 0.24 | -70.0% | -69.25% | 0.0% | — | — | — / — / — | 0.0% (-81%) | active |
| 87 | SD. Short: falling momentum | 5 min | $151.24 | -69.8% | 159 | 1.77 | 28.9% | 0.24 | -70.2% | -69.75% | 0.0% | — | — | — / — / — | 0.0% (-81%) | active |
| 88 | G. Buy the dip | 15 min | $150.94 | -69.8% | 135 | 1.5 | 24.4% | 0.23 | -69.9% | -69.45% | -1.17% | 38.5% | 37.8% | 25.9% / 0.0% / 35.6% | 0.0% (-82%) | active |
| 89 | J. Current entries, tight exits | 15 min | $149.75 | -70.0% | 170 | 1.89 | 23.5% | 0.23 | -70.0% | -70.05% | 0.0% | 51.2% | 32.4% | 32.9% / 13.5% / 29.4% | 0.0% (-81%) | active |
| 90 | L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | 5 min | $147.12 | -70.6% | 140 | 1.56 | 20.0% | 0.21 | -70.6% | -58.26% | -29.51% | 37.9% | 47.9% | 33.6% / 30.0% / 26.4% | 0.0% (-82%) | active |
| 91 | PF1. Volume spike (5x), futures fees | 5 min | $146.77 | -70.7% | 155 | 1.72 | 25.8% | 0.21 | -70.7% | -58.44% | -29.37% | 36.1% | 43.9% | 36.1% / 30.3% / 23.2% | 0.0% (-81%) | active |
| 92 | S120708. Volume spike +2.0% on 5.0x volume · 5m | 5 min | $146.77 | -70.7% | 155 | 1.72 | 25.8% | 0.21 | -70.7% | -58.44% | -29.37% | 36.1% | 43.9% | 36.1% / 30.3% / 23.2% | 0.0% (-81%) | active |
| 93 | N. Volume spike, tight exits | 5 min | $135.58 | -72.9% | 133 | 1.48 | 24.1% | 0.17 | -72.9% | -72.88% | 0.0% | 57.1% | 36.1% | 45.1% / 45.1% / 5.3% | 0.0% (-83%) | active |
| 94 | SE. Short: fade a spike | 5 min | $132.87 | -73.4% | 155 | 1.72 | 25.8% | 0.16 | -73.7% | -73.43% | 0.0% | — | — | — / — / — | 0.0% (-82%) | active |
| 95 | Z. Random entries, quick exits (control) | 5 min | $124.67 | -75.1% | 254 | 2.82 | 15.7% | 0.12 | -75.1% | -75.07% | 0.0% | 48.8% | 24.4% | 29.1% / 1.6% / 22.8% | 0.0% (-81%) | active |
| 96 | P. Fast breakout, no filters, every 5 min | 5 min | $115.28 | -76.9% | 228 | 2.53 | 16.2% | 0.08 | -76.9% | -76.94% | 0.0% | 46.9% | 24.1% | 31.1% / 6.1% / 25.9% | 0.0% (-82%) | active |

Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost or been stopped out anyway). The rest were about right.

Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = it fell first without that run-up (a cheaper price came soon after).

Stress test: the strategy's own trades redrawn at random 1,000 times and replayed on $500 with its bet size: the chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).

Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.

## Entries and exits, judged separately

Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the exit did. Random entries (Y, Z) manage 54.1%: an entry needs clearly more to have an edge.

Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the unseen check days (last 30). An exit only counts if it also wins on the check days.

Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and shown on the check days (Grok's lab says stops are too tight; this checks it on our data).

Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs (learn / check days). Random entries show what no skill looks like; clearly below them means the strategy picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.

| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |
|---|---|---|---|---|---|---|---|---|
| R120802. Short: daily downtrend, new 20-day low · chop market only | 21 | 80.0% | +1.48% / — | +1.71% / — | target 1.5R | -0.10% / — | — | — / — / — |
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 58 | 68.4% | +2.08% / +5.23% | +0.68% / +5.12% | target 1.5R, stop x1.5 | +0.76% / +2.75% | -0.78% | +0.77% / +2.75% / +3.84% |
| S120815. Short: Daily trend: new 20-day high · 5m | 132 | 66.0% | +1.66% / +2.77% | -0.97% / +0.11% | target 3R, stop x2 | +0.70% / +1.08% | -2.00% | -0.02% / +0.49% / +1.08% |
| R120805. Short: early signs of a drop: S&P 500 over the last hour (ma | 43 | 64.9% | +6.61% / +2.54% | +0.44% / -0.18% | hold 24h, stop x2 | +4.45% / +0.81% | -1.19% | +0.21% / +0.80% / +0.81% |
| K120801. Short: big-swing signs: yesterday's close vs the 20-day low  | 55 | 64.6% | +1.28% / +8.02% | +0.01% / -1.08% | target 3R | +0.77% / +2.05% | +0.32% | +2.05% / +2.64% / +6.54% |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 89 | 64.4% | +2.21% / +2.54% | -1.10% / -0.18% | hold 24h | +0.19% / +0.21% | -1.19% | +0.21% / +0.80% / +0.81% |
| TD2. Short: daily downtrend, new 20-day low | 58 | 63.9% | +1.08% / +4.71% | +0.41% / +4.77% | target 3R, stop x1.5 | -0.05% / +3.07% | -0.70% | +1.57% / +3.07% / +2.61% |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 91 | 63.6% | +2.29% / +2.54% | -1.69% / -0.12% | hold 24h, stop x1.5 | +0.22% / +0.15% | -1.15% | +0.39% / +0.15% / +0.37% |
| K120802. Short: big-swing signs: 10-year Treasury yield today -0.7% t | 28 | 63.2% | +2.68% / +2.58% | -0.22% / +7.98% | target 3R, stop x2 | +1.60% / +6.23% | +0.03% | +6.79% / +4.84% / +6.23% |
| G3. Grok exit on our best short: down market, 2.5x target | 60 | 62.2% | +2.03% / +2.94% | -1.86% / -0.43% | hold 24h, stop x1.5 | +0.02% / +0.82% | -0.78% | +0.46% / +0.82% / +1.07% |
| Z. Random entries, quick exits (control) | 254 | 61.2% | +1.43% / — | -1.78% / — | target 3R, stop x2 | +1.16% / — | — | — / — / — |
| MD2. Short: contest rules upside down, down market only | 104 | 60.5% | -0.12% / +4.10% | -1.75% / -0.19% | target 1R | -1.25% / -1.15% | -1.35% | -1.15% / -0.01% / +1.81% |
| N120801. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 71 | 60.0% | +0.77% / +2.90% | -0.20% / +0.91% | target 3R, stop x2 | -0.30% / +0.87% | -1.09% | +0.40% / -0.69% / +0.87% |
| S120805. Short: Bounce after a 8% drop · 15m | 109 | 60.0% | +2.85% / +7.45% | -0.85% / -1.85% | target 3R, stop x2 | +1.67% / -0.17% | -1.45% | +0.54% / +0.31% / -0.17% |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 73 | 59.6% | +1.21% / +3.89% | +0.01% / +4.01% | target 1R, stop x2 | +0.51% / +1.23% | -1.08% | +1.17% / -0.02% / +1.23% |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | 79 | 59.1% | +1.00% / +2.01% | -2.11% / -0.08% | hold 24h, stop x1.5 | -0.81% / -0.29% | -1.47% | -0.03% / -0.29% / -0.23% |
| ST1. Strongest coins (top 15% by 7 days) | 173 | 58.8% | +0.19% / — | -1.97% / — | target 2R, stop x2 | -1.41% / — | — | — / — / — |
| P. Fast breakout, no filters, every 5 min | 228 | 58.6% | +1.41% / — | -2.00% / — | target 3R, stop x2 | -0.01% / — | — | — / — / — |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 102 | 58.3% | +1.25% / +2.22% | -1.35% / -0.02% | target 1R, stop x2 | -0.62% / +0.52% | -1.33% | +0.17% / -0.06% / +0.52% |
| MD1. Contest rules, up market only | 105 | 57.0% | +0.34% / — | -1.43% / — | target 3R, stop x2 | -0.93% / — | — | — / — / — |
| A. Current bot | 134 | 50.9% | +0.36% / — | -0.26% / — | target 3R, stop x1.5 | +0.09% / — | — | — / — / — |
| Y. Random entries (control) | 196 | 47.0% | +0.29% / — | -2.01% / — | target 3R, stop x2 | -1.21% / — | — | — / — / — |

## Every sale reviewed: best and worst price while holding

Best while held = the average best price reached while the trade was open; kept = the move captured at the exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see the columns of the main table.

| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |
|---|---|---|---|---|---|---|---|---|
| N120806. Short: daily downtrend, new 20-day low · sweep: time limit x | 56 | +16.06% | +7.47% | 48.3% | 16.1% | 5.4% | 9.7% | 24.6 |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | 70 | +14.19% | +6.18% | 44.9% | 15.7% | 4.3% | 14.3% | 16.4 |
| N120803. Short: daily downtrend, new 20-day low · sweep: stop x1.5 | 41 | +19.12% | +9.19% | 49.1% | 12.2% | 7.3% | 10.0% | 33.2 |
| TD2. Short: daily downtrend, new 20-day low | 56 | +15.74% | +6.98% | 45.9% | 14.3% | 7.1% | 13.8% | 34.7 |
| R120802. Short: daily downtrend, new 20-day low · chop market only | 21 | +10.73% | +4.91% | 45.9% | 19.0% | 9.5% | 18.2% | 17.7 |
| K120802. Short: big-swing signs: 10-year Treasury yield today -0.7% t | 26 | +7.42% | +3.46% | 48.8% | 19.2% | 11.5% | 7.1% | 24.4 |
| H120801. Short: daily downtrend, new 20-day low · Asia, US morning on | 57 | +13.17% | +4.78% | 37.4% | 15.8% | 12.3% | 8.7% | 24.8 |
| N120801. Short: daily downtrend, new 20-day low · sweep: stop x0.75 | 69 | +12.89% | +4.40% | 36.4% | 20.3% | 11.6% | 20.0% | 16.7 |
| K120801. Short: big-swing signs: yesterday's close vs the 20-day low  | 53 | +9.25% | +2.60% | 28.9% | 32.1% | 24.5% | 0.0% | 15.7 |
| R120805. Short: early signs of a drop: S&P 500 over the last hour (ma | 41 | +7.21% | +2.29% | 34.5% | 22.0% | 14.6% | 5.3% | 11.8 |
| A. Current bot | 134 | +5.37% | +0.24% | 10.3% | 24.6% | 3.7% | 17.2% | 4.2 |
| S120808. Buy extreme fear (Fear & Greed under 26), limit buys · 15m | 34 | +7.19% | +0.36% | 5.0% | 35.3% | 11.8% | 30.8% | 5.1 |
| G3. Grok exit on our best short: down market, 2.5x target | 58 | +7.04% | +1.67% | 26.9% | 24.1% | 19.0% | 4.2% | 8.0 |
| S120815. Short: Daily trend: new 20-day high · 5m | 130 | +7.61% | +2.47% | 34.8% | 16.9% | 15.4% | 16.3% | 7.9 |
| MD2. Short: contest rules upside down, down market only | 102 | +7.13% | +2.02% | 30.7% | 22.5% | 11.8% | 2.8% | 8.7 |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | 87 | +6.75% | +1.64% | 25.6% | 25.3% | 19.5% | 11.1% | 15.8 |
| SK3. Short: stocks falling, coin turning down | 40 | +4.39% | +0.22% | 10.5% | 7.5% | 5.0% | 10.0% | 4.2 |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | 92 | +5.11% | +1.46% | 31.2% | 10.9% | 8.7% | 18.6% | 8.8 |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | 100 | +4.96% | +1.39% | 30.4% | 14.0% | 9.0% | 12.8% | 9.3 |
| S120830. Moving-average cross · 5m · chop market · Asia, London, US e | 59 | +4.86% | -0.57% | -5.9% | 23.7% | 6.8% | 18.2% | 7.1 |
| Y. Random entries (control) | 196 | +3.65% | -0.23% | -3.3% | 14.3% | 10.2% | 6.0% | 5.2 |
| Z. Random entries, quick exits (control) | 254 | +2.01% | +0.05% | 7.0% | 2.8% | 1.2% | 2.5% | 1.7 |

## Settings sweep

The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a changed version join the lab. A setting that only works on its own is usually luck.

| Strategy | Its return | Changed versions making money | Robust | Best change |
|---|---|---|---|---|
| TD2 | +35.9% | 100% of 4 | yes | time limit x2: +47.7% |

## Trading-hours and market-mood tests

Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).

| Version | Of | Hours | Last 30 days: this / all day | Kept |
|---|---|---|---|---|
| H120801 | TD2 | Asia (7 PM-2 AM ET), US morning (8 AM-12 PM ET) | $+45.55 / $+158.37 | no |
| H120802 | A | US morning (8 AM-12 PM ET), US evening (4-7 PM ET) | $+0.00 / $+0.00 | no |
| R120802 | TD2 | market: chop | $+0.00 / $+158.37 | no |
| R120805 | N120802 | market: down | $-11.10 / $-6.89 | no |
| R120806 | SK3 | market: chop | $+0.00 / $+2.51 | no |
