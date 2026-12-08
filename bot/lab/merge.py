"""Save the daily job's decisions on top of the newest lab files.

The daily job runs for about 40 minutes. Meanwhile other jobs (the idea panel, the Grok feed check, Claude's reviews)
may change lab/strategies.json and lab/changes.json, and a plain git push then fails and the day's results are lost
(happened 2026-12-08). So the job writes its decisions to a small file, and the save step re-applies them to the
newest files from GitHub:

    python -m bot.lab.merge /tmp/out/pending.json

Additions are skipped if the id or an identical strategy is already there or the lab is full; retirements only apply
to strategies that are still active.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def diff(before, after, changes):
    """What the daily job decided: strategies added and retired, plus its change log lines."""
    b = {s["id"]: s for s in before}
    adds = [s for s in after if s.get("status", "active") == "active" and b.get(s["id"], {}).get("status", "x") != "active"]
    retires = [{k: s.get(k) for k in ("id", "retired_at", "reason")} for s in after
               if s.get("status") == "retired" and b.get(s["id"], {}).get("status", "active") == "active" and s["id"] in b]
    return {"add": adds, "retire": retires, "changes": changes}


def apply(pending, doc, log, max_active):
    from bot.lab.manage import fingerprint
    strategies = doc["strategies"]
    by = {s["id"]: s for s in strategies}
    prints = {fingerprint(s) for s in strategies if s.get("status", "active") == "active"}
    done = set()
    for r in pending["retire"]:
        s = by.get(r["id"])
        if s and s.get("status", "active") == "active":
            s.update(status="retired", retired_at=r.get("retired_at"), reason=r.get("reason"))
            done.add(r["id"])
    for s in pending["add"]:
        active = sum(1 for x in strategies if x.get("status", "active") == "active")
        if s["id"] in by or fingerprint(s) in prints or active >= max_active:
            continue
        strategies.append(s)
        by[s["id"]] = s
        prints.add(fingerprint(s))
        done.add(s["id"])
    log = log + [c for c in pending["changes"] if c.get("id") in done]
    return doc, log[-500:], sorted(done)


def main():
    from bot.lab.manage import MAX_ACTIVE
    pending = json.loads(Path(sys.argv[1]).read_text())
    lab = ROOT / "lab"
    doc = json.loads((lab / "strategies.json").read_text())
    try:
        log = json.loads((lab / "changes.json").read_text())
    except (OSError, ValueError):
        log = []
    doc, log, done = apply(pending, doc, log, MAX_ACTIVE)
    (lab / "strategies.json").write_text(json.dumps(doc, indent=1))
    (lab / "changes.json").write_text(json.dumps(log, indent=1))
    print(f"merged {len(done)} of the daily job's decisions: {', '.join(done) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
