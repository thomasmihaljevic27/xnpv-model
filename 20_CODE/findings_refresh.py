"""findings_refresh.py -- every step behind the Findings figures, in order, one command.

WHY (Thomas, 2026-12-18): valuing the four trades that were left out moves every Findings figure, and about twenty
scripts in three folders feed numbers.json, with no single runner. This runs them in the order their inputs need and stops
at the first step that fails, as trade_refresh.py does.

THE STEPS (each script's own docstring says what it writes):
  Declared window, OUTPUT_DIR (the live folder):
    1  trade_refresh.py                   the draft, prospect and trade-valuation chain (it also builds trades_extended.db)
    2  trade_sides.py                     each club's side of each trade
    3  clause_fill.py                     each traded player's clause (the back-test's clause group reads it; v1.1)
    4  backtest.py                        outcomes and the protocol's tests (about 10 minutes)
    5  backtest.py, Game Value (gv_adj)   still read by groups_clustered, who_overpaid_checks and backtest_cuts_more
  Extended trades, OUTPUT_DIR/_extended_run, XNPV_TRADES_DB = OUTPUT_DIR/trades_extended.db (CLAUDE.md, "The extended trades"):
    6  trade_refresh.py --output-dir _extended_run
    7  trade_sides.py
    8  clause_fill.py
    9  backtest.py
    10 backtest.py, Game Value (gv_adj)
    11 25_TESTS/backtest_cuts.py, XNPV_CUTS_SCOPE=all   (its reference guard pins the declared window's groups: a change to
                                                          the declared trades stops here until the guard is re-pinned)
    12 25_TESTS/backtest_cuts_more.py
    13 25_TESTS/groups_clustered.py
  The findings scripts, OUTPUT_DIR (each finds _extended_run under it itself):
    14 groups_any  15 one_regression  16 one_regression_replication  17 top10_swap  18 top10_replication
    19 clause_disguise  20 trend_both  21 who_overpaid  22 who_overpaid_checks  23 played_out_trades  24 defence_checks
    25 20_CODE/stata_export_findings.py   (stata/findings_data.csv, which findings_numbers reads)
    26 25_TESTS/findings_numbers.py       (findings_doc/numbers.json, which findings_doc.js reads)

NOT RUN: dashboard_refresh.py (run it first whenever the contract side changed); the Game Value raw run, the flip-stop and
original-term sensitivities (no Findings figure reads them); findings_doc.js (Thomas's Findings.docx carries tracked edits:
the builder is updated from his copy before any build).

Run from the repo root:   python 20_CODE/findings_refresh.py            (about an hour)
                          python 20_CODE/findings_refresh.py --from 11  (resume at step 11 after fixing what stopped it)
                          python 20_CODE/findings_refresh.py --list     (print the steps and exit)
Writes OUTPUT_DIR/findings_refresh_log.txt (each step's version line, time and result; the full output of a failed step).
"""

import argparse
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

SCRIPT_VERSION = "findings_refresh.py v1.1 (2026-12-18)"   # v1.1: clause_fill.py before each back-test
REPO = Path(__file__).resolve().parent.parent
load_dotenv(REPO / ".env")
LIVE = Path(os.environ["OUTPUT_DIR"]).resolve()
EXT = LIVE / "_extended_run"
EXT_DB = LIVE / "trades_extended.db"

# (label, script, extra arguments, folder, extra environment)
X = {"OUTPUT_DIR": str(EXT), "XNPV_TRADES_DB": str(EXT_DB)}
STEPS = [
    ("trade chain, declared window", "20_CODE/trade_refresh.py", [], LIVE, {}),
    ("club sides", "20_CODE/trade_sides.py", [], LIVE, {}),
    ("clauses", "20_CODE/clause_fill.py", [], LIVE, {}),
    ("back-test", "20_CODE/backtest.py", [], LIVE, {}),
    ("back-test, Game Value", "20_CODE/backtest.py", [], LIVE, {"XNPV_OUTCOME_METRIC": "gv_adj"}),
    ("trade chain, extended trades", "20_CODE/trade_refresh.py", ["--output-dir", str(EXT)], LIVE,
     {"XNPV_TRADES_DB": str(EXT_DB)}),
    ("club sides, extended", "20_CODE/trade_sides.py", [], EXT, X),
    ("clauses, extended", "20_CODE/clause_fill.py", [], EXT, X),
    ("back-test, extended", "20_CODE/backtest.py", [], EXT, X),
    ("back-test, extended, Game Value", "20_CODE/backtest.py", [], EXT, dict(X, XNPV_OUTCOME_METRIC="gv_adj")),
    ("the cuts, all trades", "25_TESTS/backtest_cuts.py", [], EXT, dict(X, XNPV_CUTS_SCOPE="all")),
    ("more cuts", "25_TESTS/backtest_cuts_more.py", [], EXT, X),
    ("groups, clustered", "25_TESTS/groups_clustered.py", [], EXT, X),
    ("groups, any player", "25_TESTS/groups_any.py", [], LIVE, {}),
    ("the regression", "25_TESTS/one_regression.py", [], LIVE, {}),
    ("the regression after March 2022", "25_TESTS/one_regression_replication.py", [], LIVE, {}),
    ("former top-10 pick", "25_TESTS/top10_swap.py", [], LIVE, {}),
    ("former top-10 pick, after March 2022", "25_TESTS/top10_replication.py", [], LIVE, {}),
    ("the contract clause", "25_TESTS/clause_disguise.py", [], LIVE, {}),
    ("change over time", "25_TESTS/trend_both.py", [], LIVE, {}),
    ("who overpaid", "25_TESTS/who_overpaid.py", [], LIVE, {}),
    ("who overpaid, checks", "25_TESTS/who_overpaid_checks.py", [], LIVE, {}),
    ("fully played-out trades", "25_TESTS/played_out_trades.py", [], LIVE, {}),
    ("defencemen", "25_TESTS/defence_checks.py", [], LIVE, {}),
    ("Stata findings data", "20_CODE/stata_export_findings.py", [], LIVE, {}),
    ("the Findings figures", "25_TESTS/findings_numbers.py", [], LIVE, {}),
]
# A variable set in the shell for another run must not leak into these steps (CLAUDE.md: remove it afterwards)
CLEARED = ("XNPV_OUTCOME_METRIC", "XNPV_CUTS_SCOPE", "XNPV_TRADES_DB", "XNPV_TERM_BASIS", "XNPV_STOP_AT_FLIP")


def main():
    ap = argparse.ArgumentParser(description="Run every step behind the Findings figures.")
    ap.add_argument("--from", dest="start", type=int, default=1, help="first step to run (1-based)")
    ap.add_argument("--list", action="store_true", help="print the steps and exit")
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(errors="replace")
    except AttributeError:
        pass
    if args.list:
        for n, (label, script, extra, folder, env) in enumerate(STEPS, 1):
            print(f"{n:>2}  {label:<38} {script} {' '.join(extra)}  [{folder}]"
                  + "".join(f" {k}={v}" for k, v in env.items() if k != "OUTPUT_DIR"))
        return 0
    LIVE.mkdir(parents=True, exist_ok=True)
    logf = open(LIVE / "findings_refresh_log.txt", "a", encoding="utf-8")

    def say(s):
        print(s, flush=True)
        logf.write(s + "\n")
        logf.flush()

    t0 = time.time()
    say(f"{SCRIPT_VERSION}   started {datetime.now():%Y-%m-%d %H:%M:%S}   live folder: {LIVE}")
    leaked = [k for k in CLEARED if k in os.environ]
    if leaked:
        say(f"  cleared from this run's environment: {', '.join(leaked)}")
    for n, (label, script, extra, folder, env) in enumerate(STEPS, 1):
        if n < args.start:
            continue
        e = {k: v for k, v in os.environ.items() if k not in CLEARED}
        e.update({"OUTPUT_DIR": str(folder), "PYTHONIOENCODING": "utf-8"})
        e.update(env)
        say(f"\n[{n}/{len(STEPS)}] {label}: {script} {' '.join(extra)}  (folder {folder})")
        s0 = time.time()
        proc = subprocess.run([sys.executable, "-u", str(REPO / script), *extra], cwd=REPO, env=e,
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        out = (proc.stdout or "") + (proc.stderr or "")
        first = next((ln.strip() for ln in out.splitlines() if ln.strip()), "(no output)")
        if proc.returncode != 0 or "Traceback" in out or "AssertionError" in out:
            say(f"  FAILED after {time.time() - s0:.0f}s (exit {proc.returncode}). Its output:\n{out[-6000:]}")
            say(f"\nStopped at step {n}. After fixing it: python 20_CODE/findings_refresh.py --from {n}")
            return 1
        say(f"  ok  {time.time() - s0:>5.0f}s   {first[:110]}")
    say(f"\nAll steps passed in {(time.time() - t0) / 60:.1f} min. The Findings figures: {LIVE / 'findings_doc' / 'numbers.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
