# The 2-year check

730 days of 15-minute Coinbase prices (2024-12-08 to 2026-12-08), 94 coins, same engine, fees and slippage as the daily 90-day test, split into four 6-month periods. Each period starts fresh with $500 (otherwise the house rules end a strategy for good after one bad stretch). A strategy holds up only if it made money in 3 of the 4 periods, with a profit factor of 1.1+ over all of them and 50+ trades. Nothing goes to the contest bot without passing this.

| Strategy | 90-day test | Average per 6 months | Trades | Profit factor | Period 1 | Period 2 | Period 3 | Period 4 | Holds up |
|---|---|---|---|---|---|---|---|---|---|
| A. Current bot | -22.8% | -23.8% | 471 | 0.7 | -30.9% (88) | -18.5% (137) | -21.3% (125) | -24.6% (121) | no |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | +45.6% | -40.3% | 555 | 0.65 | -38.6% (138) | -47.2% (140) | -29.6% (138) | -45.6% (139) | no |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | +39.0% | -44.5% | 610 | 0.61 | -45.0% (141) | -47.0% (152) | -36.9% (158) | -49.3% (159) | no |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | +44.3% | -46.0% | 620 | 0.59 | -49.5% (144) | -47.2% (162) | -43.9% (150) | -43.5% (164) | no |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | +22.0% | -46.8% | 458 | 0.49 | -62.0% (136) | -55.3% (105) | -37.8% (107) | -32.1% (110) | no |
| TD2. Short: daily downtrend, new 20-day low | +21.3% | -49.1% | 402 | 0.47 | -54.6% (79) | -62.4% (91) | -39.4% (112) | -40.0% (120) | no |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | +33.6% | -49.9% | 604 | 0.55 | -45.9% (144) | -49.2% (156) | -50.6% (147) | -53.8% (157) | no |
| G3. Grok exit on our best short: down market, 2.5x target | +18.4% | -50.0% | 455 | 0.5 | -39.2% (100) | -48.8% (112) | -51.8% (130) | -60.1% (113) | no |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | +14.8% | -51.3% | 362 | 0.53 | -47.8% (86) | -53.4% (89) | -47.6% (97) | -56.4% (90) | no |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | +27.1% | -51.4% | 632 | 0.53 | -52.5% (147) | -48.6% (170) | -55.0% (144) | -49.5% (171) | no |
| MD2. Short: contest rules upside down, down market only | +29.5% | -63.6% | 600 | 0.32 | -57.5% (127) | -65.5% (170) | -62.5% (161) | -68.7% (142) | no |
| R120801. Volume spike (5x), futures fees · up/chop market only | +16.6% | -64.0% | 623 | 0.32 | -65.5% (162) | -53.1% (160) | -68.4% (151) | -69.1% (150) | no |
| Y. Random entries (control) | -48.3% | -66.6% | 788 | 0.3 | -67.0% (168) | -59.3% (235) | -70.0% (188) | -70.2% (197) | no |
| D120801. Short: early signs of a drop: S&P 500 over the last hour (ma | +13.8% | -72.6% | 721 | 0.18 | -71.2% (177) | -72.9% (188) | -73.0% (181) | -73.5% (175) | no |
| Z. Random entries, quick exits (control) | -56.5% | -76.8% | 849 | 0.08 | -76.6% (186) | -77.3% (207) | -76.6% (239) | -76.8% (217) | no |

Periods: 1 = 2024-12-08 to 2025-06-09, 2 = 2025-06-09 to 2025-12-08, 3 = 2025-12-08 to 2026-06-09, 4 = 2026-06-09 to 2026-12-08

Each period: return on $500 and (closed trades). Today's coin list is used for the whole 2 years, so coins that died earlier are missing, which flatters buying strategies.
