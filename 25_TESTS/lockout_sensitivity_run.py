"""v2.2 (2026-12-29): the four back-tests (steps 4, 5, 9, 10) run at the same time, after both trade chains.

v2.1 (2026-12-28): --folder NAME runs the same chain into OUTPUT_DIR/NAME instead (first use: seasons since debut dropped from the games
share, into _model_2026-12-28, seeded from _lockout_corrected, which stays as the model before it).

v2.0 (2026-12-23, Thomas: "just use the correct model"): the correction is the model, so the switch is gone. This now runs the
chain as the model stands into OUTPUT_DIR/_lockout_corrected (argument: corrected; with --restore-clauses the clauses are restored
between steps 10 and 11). "off" and "on", the two runs described below, reproduce from git ffe3c34.

lockout_sensitivity_run.py v1.1 (2026-12-23) -- the whole chain behind the Findings with 2012-13 on its 48-game schedule,
beside the same chain as the model stands, on the same machine and inputs.

WHY (Thomas, 2026-12-23: "Yes, test it"). The player forecast counts the 48-game 2012-13 season as 82 games (STANDING_FLAGS,
"The lockout season"). This shows what the correction does to the Findings before anyone decides to adopt it. SENSITIVITY ONLY.

WHAT IT RUNS, in OUTPUT_DIR/_lockout_off (the model) or OUTPUT_DIR/_lockout_on (XNPV_LOCKOUT_SCHEDULE=48): dashboard_refresh.py
(the contract side), then findings_refresh.STEPS unchanged, each with the environment findings_refresh gives it. The declared
window's steps 2-5 and the extended trades' steps 6-10 read nothing of each other's, so they run side by side; steps 11 on wait
for both. A step fails as in findings_refresh (exit code, Traceback, AssertionError) and stops everything after it.
NEEDS: the two folders, each a copy of 30_OUTPUT's top-level files and of draft_raw, ep_out, capwages_*, goalie_bios_raw, model_doc.
Run from the repo root:  python 25_TESTS/lockout_sensitivity_run.py off    (and: on)   [--from N to resume at step N, N >= 11]
--restore-clauses (v1.1), for a machine without the five CapWages pages fetched on the laptop on 2026-11-19 (this desktop): fills
those players' clauses from the record (sessions/2026-11-19.md: Hossa and Berglund with a clause; Schlemko, Cole Schneider and
Oleksy without) in clause_fill.csv and in backtest.py's own flag for them (g_clause, line 1354: the club received a player with a
clause), then resumes at step 11. No asset's value or outcome reads a clause; backtest_results*.csv's clause row (C6) stays as run.
groups_any and who_overpaid_any recompute the flag on every side and stop if it differs. Use with --from 11.
Writes <folder>/lockout_run_log.txt and one full log a step in <folder>/lockout_step_logs/."""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
which = sys.argv[1]
assert which == "corrected", "off and on reproduce from git ffe3c34"
start = int(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else 1
LIVE = REPO / "30_OUTPUT" / (sys.argv[sys.argv.index("--folder") + 1] if "--folder" in sys.argv else f"_lockout_{which}")
os.environ["OUTPUT_DIR"] = str(LIVE)                 # before findings_refresh reads it; load_dotenv does not override it
os.environ.pop("XNPV_LOCKOUT_SCHEDULE", None)
sys.path.insert(0, str(REPO / "20_CODE"))
import findings_refresh as FR                        # noqa: E402
assert FR.LIVE == LIVE.resolve(), (FR.LIVE, LIVE)
(LIVE / "lockout_step_logs").mkdir(exist_ok=True)
T0 = time.time()


def say(s):
    print(s, flush=True)
    with open(LIVE / "lockout_run_log.txt", "a", encoding="utf-8") as f:
        f.write(s + "\n")


def run(n, step):
    label, script, extra, folder, env = step
    e = {k: v for k, v in os.environ.items() if k not in FR.CLEARED}
    e.update({"OUTPUT_DIR": str(folder), "PYTHONIOENCODING": "utf-8", "OMP_NUM_THREADS": "3", "OPENBLAS_NUM_THREADS": "3"})
    e.update(env)
    s0 = time.time()
    p = subprocess.run([sys.executable, "-u", str(REPO / script), *extra], cwd=REPO, env=e, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    (LIVE / "lockout_step_logs" / f"{n:02d}.txt").write_text(out, encoding="utf-8")
    ok = p.returncode == 0 and "Traceback" not in out and "AssertionError" not in out
    say(f"[{which}] {n:>2} {label:<36} {'ok' if ok else 'FAILED'} {time.time() - s0:5.0f}s  (at {(time.time() - T0) / 60:.1f} min)")
    if not ok:
        say(out[-2500:])
    return ok


def lane(ns):
    return all(run(n, FR.STEPS[n - 1]) for n in ns)   # stops at the first failure


RECORDED = {"Marián Hossa": 1.0, "Patrik Berglund": 1.0, "David Schlemko": 0.0, "Cole Schneider": 0.0, "Steve Oleksy": 0.0}


def restore_clauses(folder):
    import pandas as pd
    f = folder / "clause_fill.csv"
    c = pd.read_csv(f, dtype=str, keep_default_na=False)          # as text, so nothing else in the file changes
    m = c["name"].isin(RECORDED) & (c["source"] == "unknown (no CapWages page)")
    assert sorted(c.loc[m, "name"]) == sorted(RECORDED), sorted(c.loc[m, "name"])
    c.loc[m, "clause"] = c.loc[m, "name"].map(lambda n: str(RECORDED[n]))
    c.loc[m, "source"] = "CapWages page"
    c.to_csv(f, index=False, encoding="utf-8")
    a = pd.read_csv(folder / "trade_asset_values.csv", dtype=str, keep_default_na=False).set_index("asset_id")
    got = {(a.at[i, "trade_id"], a.at[i, "acquiring_team"]) for i in c.loc[m & (c["clause"] == "1.0"), "asset_id"]}
    for g in sorted(folder.glob("backtest_sides*.csv")):
        d = pd.read_csv(g, dtype=str, keep_default_na=False)
        k = [(t, x) in got for t, x in zip(d["trade_id"], d["club"])]
        n = int((pd.Series(k) & (d["g_clause"] == "False")).sum())
        d.loc[k, "g_clause"] = "True"
        d.to_csv(g, index=False, encoding="utf-8")
        say(f"    clauses restored in {folder.name}/{g.name}: {n} side(s) flagged, {sorted(got)}")


if __name__ == "__main__":
    say(f"lockout_sensitivity_run.py v2.2, {which}, into {LIVE.name}, from step {start}")
    if start == 1:
        dash = ("contract side", "20_CODE/dashboard_refresh.py", ["--no-open", "--allow-behind"], LIVE, {})
        if not ("--skip-contract" in sys.argv or run(0, dash)) or not lane([1]):   # --skip-contract: step 0 already passed in this folder
            sys.exit(1)
        with ThreadPoolExecutor(2) as ex:
            if not all(list(ex.map(lane, [(2, 3), (6, 7, 8)]))):
                sys.exit(1)
        with ThreadPoolExecutor(4) as ex:                 # each writes its own suffix or folder and reads none of the others
            if not all(list(ex.map(lane, [(4,), (5,), (9,), (10,)]))):
                sys.exit(1)
        if "--restore-clauses" in sys.argv:
            for fo in (LIVE, LIVE / "_extended_run"):
                restore_clauses(fo)
    if not lane(range(max(start, 11), len(FR.STEPS) + 1)):
        sys.exit(1)
    say(f"[{which}] all steps passed in {(time.time() - T0) / 60:.1f} min")
