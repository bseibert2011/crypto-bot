"""Every sale reviewed against the best and worst price while the trade was open (Brandon, 2026-12-08: "a coin was
bought for $1 and sold for $1.50 but while holding it went to $3 - is that tracked? same for the lows. We need to
know if we are buying too early, too late, selling too early, selling too late").

Per closed trade (longs and shorts alike, measured in the direction of the trade):
  peak       the best price while held, as a move from the entry (the $3 in the example: +200%)
  low        the worst price while held (how much heat the trade took)
  kept       the move actually captured at the exit (the $1.50: +50%), so kept / peak = 25% of the best move
  risk       entry to the first stop, so moves can be compared in "R" (risk units) across coins

Verdicts (the other two - sold too early, bought too late / too early - come from bot/afterexit.py and
bot/entrycheck.py, which watch the price after the sale and around the buy):
  sold too late      the trade was up 1R or more at its best, but gave back more than half of that before the exit
  winner dipped      a winning trade first went down 0.75R or more (the stop nearly took it: entry early or stop tight)
  loser was up first a losing trade had been up 1R or more (a profit turned into a loss)
"""
from datetime import timedelta

from bot.lab.engine import parse


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def one(sell):
    """Review of one closed trade, or None if it lacks the numbers."""
    entry, price, stop = _f(sell.get("entry")), _f(sell.get("price")), _f(sell.get("first_stop"))
    peak, low = _f(sell.get("mfe")), _f(sell.get("mae"))
    if not entry or not price or peak is None or low is None:
        return None
    short = sell.get("side") == "cover"
    kept = entry / price - 1 if short else price / entry - 1          # the move captured, before costs
    risk = abs(stop / entry - 1) if stop else 0.05
    risk = max(risk, 0.005)
    pnl = _f(sell.get("pnl")) or 0.0
    up_r, low_r, kept_r = peak / risk, low / risk, kept / risk
    return {"peak_pct": round(peak * 100, 2), "low_pct": round(low * 100, 2), "kept_pct": round(kept * 100, 2),
            "peak_r": round(up_r, 2), "low_r": round(low_r, 2), "kept_r": round(kept_r, 2),
            "kept_of_peak_pct": round(kept / peak * 100, 1) if peak > 0 else None,
            "sold_too_late": up_r >= 1 and kept < peak / 2,
            "winner_dipped": pnl > 0 and low_r <= -0.75,
            "loser_was_up": pnl <= 0 and up_r >= 1,
            "win": pnl > 0}


def hours_to_peak(sell, bars, times=None):
    """Hours from the entry to the best price while held, from the candles between entry and exit."""
    try:
        t1 = parse(sell["ts"])
        t0 = t1 - timedelta(hours=float(sell.get("held_hours") or 0))
    except (KeyError, ValueError, TypeError):
        return None
    ts = times if times is not None else [parse(b["t"]) for b in bars]
    inside = [(t, b) for t, b in zip(ts, bars) if t0 <= t < t1]
    if not inside:
        return None
    short = sell.get("side") == "cover"
    best = min(inside, key=lambda x: x[1]["l"]) if short else max(inside, key=lambda x: x[1]["h"])
    return round((best[0] - t0).total_seconds() / 3600, 1)


def _med(xs):
    xs = sorted(x for x in xs if x is not None)
    return xs[len(xs) // 2] if xs else None


def summarize(rows, peak_hours=()):
    rows = [r for r in rows if r]
    n = len(rows)
    if not n:
        return {"reviewed": 0}
    pct = lambda k: round(sum(1 for r in rows if r[k]) / n * 100, 1)
    peaks = [r for r in rows if r["peak_pct"] > 0]
    wins = [r for r in rows if r["win"]]
    return {"reviewed": n,
            "avg_peak_pct": round(sum(r["peak_pct"] for r in rows) / n, 2),
            "avg_kept_pct": round(sum(r["kept_pct"] for r in rows) / n, 2),
            "kept_of_peak_pct": round(sum(r["kept_pct"] for r in peaks) / sum(r["peak_pct"] for r in peaks) * 100, 1) if peaks else None,
            "sold_too_late_pct": pct("sold_too_late"),
            "loser_was_up_pct": pct("loser_was_up"),
            "winner_dipped_pct": round(sum(1 for r in wins if r["winner_dipped"]) / len(wins) * 100, 1) if wins else None,
            "median_winner_low_r": _med([r["low_r"] for r in wins]),
            "median_peak_r": _med([r["peak_r"] for r in rows]),
            "median_hours_to_peak": _med(list(peak_hours))}
