# The 2-year check

730 days of 15-minute Coinbase prices (2024-12-08 to 2026-12-08), 32 coins, same engine, fees and slippage as the daily 90-day test, split into four 6-month periods. Each period starts fresh with $500 (otherwise the house rules end a strategy for good after one bad stretch). A strategy holds up only if it made money in 3 of the 4 periods, with a profit factor of 1.1+ over all of them and 50+ trades. Nothing goes to the contest bot without passing this.

| Strategy | 90-day test | Average per 6 months | Trades | Profit factor | Period 1 | Period 2 | Period 3 | Period 4 | Holds up |
|---|---|---|---|---|---|---|---|---|---|
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | +46.7% | +11.5% | 568 | 1.12 | +21.1% (163) | -4.9% (134) | +1.4% (130) | +28.4% (141) | **yes** |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | +39.8% | +7.7% | 598 | 1.08 | +9.4% (175) | -10.6% (142) | +9.7% (136) | +22.4% (145) | no |
| G3. Grok exit on our best short: down market, 2.5x target | +18.7% | +5.9% | 318 | 1.08 | +7.6% (73) | -21.2% (76) | +32.7% (89) | +4.3% (80) | no |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | +22.0% | +3.3% | 238 | 1.07 | -21.9% (77) | +3.1% (51) | -8.3% (44) | +40.1% (66) | no |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | +13.7% | +0.7% | 277 | 1.01 | +6.6% (87) | -18.9% (74) | -8.4% (47) | +23.4% (69) | no |
| G4. Grok exit on volume spike (futures fees), 2.5x target | +11.3% | -4.1% | 376 | 0.94 | -12.9% (107) | -6.7% (100) | -18.6% (80) | +21.8% (89) | no |
| D120801. Short: early signs of a drop: S&P 500 over the last hour (ma | +23.5% | -7.4% | 846 | 0.89 | -2.0% (238) | -15.5% (184) | -18.2% (213) | +6.1% (211) | no |
| R120801. Volume spike (5x), futures fees · up/chop market only | +16.6% | -8.4% | 349 | 0.83 | -10.9% (111) | -16.4% (93) | -12.9% (60) | +6.7% (85) | no |
| MD2. Short: contest rules upside down, down market only | +29.9% | -10.4% | 536 | 0.85 | -13.3% (98) | -36.6% (137) | +5.2% (163) | +3.1% (138) | no |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | +14.5% | -11.4% | 240 | 0.84 | -21.1% (93) | -18.7% (59) | -11.7% (27) | +6.0% (61) | no |
| TD2. Short: daily downtrend, new 20-day low | +21.4% | -15.7% | 310 | 0.77 | -22.7% (59) | -42.8% (81) | +8.2% (85) | -5.5% (85) | no |
| D120802. Short: early signs of a drop: S&P 500 over the last hour (ma | +13.6% | -20.2% | 951 | 0.74 | -23.8% (273) | -18.2% (213) | -34.0% (239) | -5.0% (226) | no |
| A. Current bot | -23.6% | -25.1% | 486 | 0.67 | -27.9% (102) | -23.7% (116) | -31.7% (98) | -17.2% (170) | no |
| Y. Random entries (control) | -47.5% | -47.4% | 1334 | 0.58 | -52.0% (256) | -42.9% (350) | -49.2% (309) | -45.4% (419) | no |
| Z. Random entries, quick exits (control) | -56.6% | -62.0% | 2041 | 0.37 | -58.7% (444) | -57.9% (567) | -67.0% (485) | -64.3% (545) | no |

Periods: 1 = 2024-12-08 to 2025-06-09, 2 = 2025-06-09 to 2025-12-08, 3 = 2025-12-08 to 2026-06-09, 4 = 2026-06-09 to 2026-12-08

Each period: return on $500 and (closed trades). Today's coin list is used for the whole 2 years, so coins that died earlier are missing, which flatters buying strategies.
