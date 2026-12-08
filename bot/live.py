"""Always-on runner for a server (paper money).

- A full cycle 30 seconds after every 15-minute bar closes: the same decisions the GitHub run makes,
  but on time, every time.
- Between cycles, a stop check on open trades every 5 seconds, selling at the bid the moment price
  reaches the stop, the way a real-money bot would.
- New code pulled from GitHub is picked up by restarting right after a cycle (systemd starts it again).
- The books are saved to GitHub after every cycle and every stop sale, so the scoreboard and the daily
  market view keep working. A heartbeat (state/live.json) tells the GitHub run to stand aside; if this
  server stops for 40+ minutes, GitHub takes over again on its own.
"""
import json
import subprocess
import sys
import time
import traceback
from datetime import datetime, timedelta, timezone

from bot import run
from bot.data import market_data
from bot.ledger import Ledger
from bot.selfupdate import Watcher

CYCLE_DELAY_S = 30      # give the exchange time to publish the candle that just closed
STOP_CHECK_S = 5       # stop check on open trades every 5 seconds


def log(msg):
    print(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S}Z {msg}", flush=True)


def params():
    return json.loads((run.ROOT / "config" / "params.json").read_text())


def next_cycle_time(now):
    """30 seconds after the next 15-minute bar close (or this one, if that moment is still ahead)."""
    base = now.replace(minute=now.minute - now.minute % 15, second=0, microsecond=0)
    t = base + timedelta(seconds=CYCLE_DELAY_S)
    return t if t > now else t + timedelta(minutes=15)


def first_cycle_time(now):
    """On start: cycle straight away, unless a cycle already ran in the last 15 minutes (a restart to pick up new
    code), in which case wait for the next scheduled one so no extra off-schedule cycle happens."""
    hb = run._json(run.ROOT / "state" / "live.json", {})
    try:
        if now - datetime.fromisoformat(hb["last_cycle"]) < timedelta(minutes=15):
            return next_cycle_time(now)
    except (KeyError, ValueError, TypeError):
        pass
    return now


def check_stops(now, data, p):
    """Sell any open trade whose price (mid of bid/ask) is at or below its stop. Returns the sells."""
    path = run.ROOT / "state" / "ledger.json"
    if not path.exists():
        return []
    ledger = Ledger(run._json(path, None))
    if not ledger.positions:
        return []
    quotes = data.latest_quotes(sorted(ledger.positions))
    trades = []
    for sym, pos in list(ledger.positions.items()):
        q = quotes.get(sym) or {}
        if not (q.get("ap") and q.get("bp")):
            continue
        if (q["ap"] + q["bp"]) / 2 <= pos["stop"]:
            trades.append(ledger.sell(sym, q["bp"], "trail" if pos["trailing"] else "stop", now, p))
    if trades:
        run._append_csv(run.ROOT / "data" / "trades.csv", trades)
        path.write_text(json.dumps(ledger.to_dict(), indent=1))
    return trades


# ---------- GitHub sync
def git(*args):
    return subprocess.run(["git", "-C", str(run.ROOT), *args], capture_output=True, text=True)


def pull():
    """Bring in market view / settings changes. On a clash the server's books win."""
    if git("pull", "--rebase", "-X", "theirs", "-q").returncode:
        git("rebase", "--abort")
        log("pull failed; carrying on with local copy")


def copy_lab_results():
    """Put the strategy lab's latest scoreboard and trades (server-only files) where GitHub can see them."""
    try:
        src = run.ROOT / "lab" / "live"
        for name, dest in (("summary.json", "live-summary.json"), ("trades.csv", "live-trades.csv"),
                           ("after_exit.csv", "live-after-exit.csv"), ("entry_check.csv", "live-entry-check.csv")):
            if (src / name).exists():
                (run.ROOT / "lab" / dest).write_bytes((src / name).read_bytes())
    except OSError:
        pass


def save(message):
    copy_lab_results()
    git("add", "data", "state", "README.md")
    if (run.ROOT / "lab").is_dir():
        git("add", "lab")           # separate call: a missing folder must never stop the books being saved
    if git("diff", "--cached", "--quiet").returncode == 0:
        return True
    git("commit", "-qm", message)
    for i in range(5):
        if git("push", "-q").returncode == 0:
            return True
        pull()
        time.sleep(5 * (i + 1))
    log("push failed; will retry with the next save")
    return False


def do_cycle(data):
    pull()
    stamp = datetime.now(timezone.utc).replace(second=0, microsecond=0)
    summary, _ = run.cycle(stamp, data, params())
    if "error" not in summary:
        (run.ROOT / "state" / "live.json").write_text(
            json.dumps({"last_cycle": stamp.isoformat(), "runner": "server"}, indent=1))
    save(f"cycle {stamp:%Y-%m-%dT%H:%MZ} (server)")
    log(f"cycle: equity {summary.get('equity')} positions {summary.get('positions')} "
        f"signals {summary.get('signals')} trades {summary.get('trades')} {summary.get('error', '')}")


def main():
    data = market_data()
    next_cycle = first_cycle_time(datetime.now(timezone.utc))
    watcher = Watcher()
    log("live runner started")
    while True:
        now = datetime.now(timezone.utc)
        try:
            if now >= next_cycle:
                do_cycle(data)
                next_cycle = next_cycle_time(datetime.now(timezone.utc))
                if watcher.changed():                # new code pulled from GitHub: restart on it, between cycles
                    log("new code arrived; restarting to use it")
                    return 0
            else:
                sold = check_stops(now.replace(microsecond=0), data, params())
                if sold:
                    save(f"stop {now:%Y-%m-%dT%H:%MZ} (server)")
                    log("stop sale: " + ", ".join(f"{t['symbol']} {t['pnl']:+.2f}" for t in sold))
        except Exception:                            # never die on one bad call; systemd restarts us anyway
            log("error:\n" + traceback.format_exc())
            if now >= next_cycle:
                next_cycle = next_cycle_time(datetime.now(timezone.utc))
        wait = (next_cycle - datetime.now(timezone.utc)).total_seconds()
        time.sleep(max(1.0, min(STOP_CHECK_S, wait)))


if __name__ == "__main__":
    sys.exit(main())
