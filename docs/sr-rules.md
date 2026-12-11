# Support, resistance and trend lines: Brandon's rules (2026-12-11)

Brandon gave these rules for the support and resistance test. The lab draws its lines with them (bot/lab/sr.py), tests
every way of trading them (bot/lab/srgrid.py, lab/srgrid/README.md) and reports today's lines with every pivot used
(lab/srgrid/levels-now.md).

## The rules

1. **Pivots.** A swing high's high is higher than the highs of the N candles before AND after it; a swing low the same
   with lows. N = 5 on daily charts, 3 intraday, 2 weekly.
2. **Support and resistance zones.** Group swing lows (support) or swing highs (resistance) within a tolerance of each
   other: 0.5 x ATR(14), or 1% of price without an ATR. Valid with 2+ touches (3+ = strong). Zones, not single lines.
   Strength by touches, volume at the touches, how recent, and whether it held on a closing basis. Role reversal: a
   close beyond a level by more than the tolerance for 2+ candles makes broken resistance support (and vice versa).
   Flag round numbers and all-time / 52-week highs and lows.
3. **Trend lines.** Uptrend: 2+ rising swing lows, under the candles. Downtrend: 2+ falling swing highs, over them.
   Valid only if no candle CLOSES through it between the anchors (wicks allowed). 2 touches tentative, 3+ confirmed.
   Reject lines steeper than ~60 degrees. Log scale for crypto. Broken when price closes beyond it by more than the
   tolerance.
4. **Output.** Each line: type, anchor points (date/price), current projected price, touches, strength, status. Then
   the nearest support below, nearest resistance above and the trend direction.
5. **Honesty.** Never invent prices; say so when there are fewer than ~50 candles; analysis, not financial advice.

## How the lab reads the parts that need a number

- **60 degrees:** measured the way a chart program frames the candles: the history filling a window twice as wide as
  it is tall, top to bottom = highest high to lowest low on a log scale.
- **A touch of a trend line after its anchors:** a candle whose low (uptrend) or high (downtrend) comes within the
  tolerance of the line and closes on the right side of it, at least 3 candles after the previous touch.
- **Strength of a zone:** strong = 3+ touches and held on a closing basis; moderate = held; weak = a close went through
  it by more than the tolerance between its first and last touch.
- **52-week high/low:** the highest high and lowest low of the history given (200 candles; a year only on daily data).
- **Trading the lines** (the lab's entries): bounce off a support zone, break of a resistance zone (2 closes beyond it,
  the rule's own confirmation), retest of a flipped zone, bounce off a confirmed uptrend line, break of a downtrend
  line. Lines drawn on the 1-hour, 4-hour or daily chart; entries on the 1-hour chart; long and short.
