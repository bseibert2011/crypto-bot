"""Rebuilds README.md as a live scoreboard Brandon can open on his phone."""
import csv
from datetime import datetime
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")


def _money(x):
    return f"-${abs(x):,.2f}" if x < 0 else f"${x:,.2f}"


def _rows(path):
    if not path.exists():
        return []
    with path.open() as f:
        return list(csv.DictReader(f))


def write_scoreboard(root, ledger, prices, p, now, view):
    start = p["start_cash"]
    eq = ledger.equity(prices)
    tradable = ledger.tradable(prices)
    sells = [r for r in _rows(root / "data" / "trades.csv") if r.get("side") == "sell"]
    wins = [r for r in sells if float(r["pnl"]) > 0]
    pnl_total = sum(float(r["pnl"]) for r in sells)
    local = now.astimezone(ET).strftime("%b %d, %I:%M %p ET")
    lines = [
        "# Claude's Crypto Bot - Scoreboard",
        "",
        f"_Paper money. Updated every 15 minutes. Last update: {local}_",
        "",
        "| | |",
        "|---|---|",
        f"| **Total value** | **{_money(eq)}** ({(eq / start - 1) * 100:+.1f}% vs {_money(start)} start) |",
        f"| Vault (locked profit) | {_money(ledger.vault)} |",
        f"| Trading money | {_money(tradable)} (stops opening trades if total value falls to {_money(p['floor'])}) |",
        f"| Cash | {_money(ledger.cash)} |",
        f"| Closed trades | {len(sells)} ({len(wins)} wins, "
        f"{(len(wins) / len(sells) * 100 if sells else 0):.0f}% win rate), net {_money(pnl_total)} |",
    ]
    if view.get("mode") == "risk_off":
        lines.append(f"| Market mode | Risk-off today: {view.get('note', '')} |")
    lines += ["", "## Open trades", ""]
    if ledger.positions:
        lines += ["| Coin | Entry | Now | Gain | Stop | Opened |", "|---|---|---|---|---|---|"]
        for s, pos in ledger.positions.items():
            cur = prices.get(s, pos["entry"])
            opened = datetime.fromisoformat(pos["opened"]).astimezone(ET).strftime("%b %d %I:%M %p")
            stop_note = " (trailing)" if pos["trailing"] else ""
            lines.append(f"| {s} | {pos['entry']:.6g} | {cur:.6g} | {(cur / pos['entry'] - 1) * 100:+.1f}% "
                         f"| {pos['stop']:.6g}{stop_note} | {opened} |")
    else:
        lines.append("None right now - waiting for a breakout.")
    lines += ["", "## Last 15 closed trades", ""]
    if sells:
        lines += ["| Closed | Coin | Result | Why it closed | Held |", "|---|---|---|---|---|"]
        for r in reversed(sells[-15:]):
            when = datetime.fromisoformat(r["ts"]).astimezone(ET).strftime("%b %d %I:%M %p")
            lines.append(f"| {when} | {r['symbol']} | {_money(float(r['pnl']))} ({float(r['pnl_pct']) * 100:+.1f}%) "
                         f"| {r['reason']} | {float(r['held_hours']):.1f}h |")
    else:
        lines.append("No closed trades yet.")
    curve = _rows(root / "data" / "equity.csv")
    if len(curve) >= 2:
        step = max(1, len(curve) // 40)
        pts = curve[::step][-40:]
        labels = ", ".join(f'"{datetime.fromisoformat(r["ts"]).astimezone(ET).strftime("%m/%d %Hh")}"' for r in pts)
        vals = [float(r["equity"]) for r in pts]
        lo, hi = min(vals + [start]) * 0.98, max(vals + [start]) * 1.02
        lines += ["", "## Total value over time", "", "```mermaid", "xychart-beta",
                  f"  x-axis [{labels}]", f'  y-axis "USD" {lo:.0f} --> {hi:.0f}',
                  f"  line [{', '.join(f'{v:.2f}' for v in vals)}]", "```"]
    lines += ["", "---", "Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes "
              "to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged "
              "on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.", ""]
    (root / "README.md").write_text("\n".join(lines))
