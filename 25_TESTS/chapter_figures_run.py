"""chapter_figures_run.py v1.0 (2026-12-23) -- every script behind the printed figures of Valuing Draft Picks and Valuing
Prospects (and the model figures Valuing Players reads), in the order their inputs need, in one output folder.

WHY (Thomas, 2026-12-23: "just use the correct numbers"): correcting the lockout season moves the star value, so each test and
figure those chapters print has to be made again on the corrected model. No single runner existed.
Run after the dashboard chain, trade_refresh.py and trade_sides.py have written the folder:
    python 25_TESTS/chapter_figures_run.py FOLDER            (FOLDER under 30_OUTPUT, e.g. _lockout_corrected)
    ... --only NAME [NAME ...]                                (just these scripts, in this order)
    ... --from-stage N                                        (resume at stage N)
Scripts in one stage read nothing of each other's and run side by side, three at a time; a stage waits for the one before. Stops after
a stage in which a script fails. Logs: FOLDER/chapter_figure_logs/NAME.txt. Adopts nothing and prices nothing itself.
NOT RUN, their files in FOLDER kept: top_pick_control_look (only its actual cap hits are read, which no model setting moves) and
pick_star_and_rights_checks (it reads the October first-look rows, not the model)."""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "30_OUTPUT" / sys.argv[1]
assert (OUT / "trade_sides.csv").exists(), f"{OUT}: run the chain first"
LOGS = OUT / "chapter_figure_logs"; LOGS.mkdir(exist_ok=True)
STAGES = [
    ["term_average_price_line", "forecast_term_audit", "prospect_age_form_look", "prospect_fade_rules", "nhl_arrival_timing",
     "pick_slot_persistence", "pick_elc_term_check", "pick_group6_check"],
    ["defence_terms_look", "prospect_age_discount_look", "xnpv1_price_line", "draft_window_count"],
    ["prospect_doc_figures"],
    ["model_doc_figures"],
    ["pick_doc_figures", "prospect_table_coefs", "prospect_production_pattern", "pick_npv_figures"],
]

TEED = ("pick_elc_term_check", "pick_group6_check", "draft_window_count")


def run(name):
    t = time.time()
    e = {k: v for k, v in os.environ.items() if not k.startswith("XNPV_")}
    e.update(OUTPUT_DIR=str(OUT), PYTHONIOENCODING="utf-8", OMP_NUM_THREADS="2", OPENBLAS_NUM_THREADS="2",
             HTTPS_PROXY="http://127.0.0.1:9", HTTP_PROXY="http://127.0.0.1:9")   # no page is fetched: saved copies only
    p = subprocess.run([sys.executable, "-u", str(next(d / f"{name}.py" for d in (REPO / "25_TESTS", REPO / "20_CODE") if (d / f"{name}.py").exists()))], cwd=REPO, env=e, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    (LOGS / f"{name}.txt").write_text(out, encoding="utf-8")
    if name in TEED and p.returncode == 0:                  # these only print; pick_doc_figures.py reads the saved printout
        (OUT / f"{name}_log.txt").write_text(p.stdout, encoding="utf-8")
    ok = p.returncode == 0 and "Traceback" not in out and "GUARD FAILED" not in out
    print(f"{name:<32} {'ok' if ok else 'FAILED'} {time.time() - t:5.0f}s" + ("" if ok else "\n" + out[-1500:]), flush=True)
    return ok


only = sys.argv[sys.argv.index("--only") + 1:] if "--only" in sys.argv else None
first = int(sys.argv[sys.argv.index("--from-stage") + 1]) if "--from-stage" in sys.argv else 1   # 1-based
for stage in ([[n] for n in only] if only else STAGES[first - 1:]):
    with ThreadPoolExecutor(3) as ex:
        if not all(list(ex.map(run, stage))):
            sys.exit(1)
print("all figure scripts passed")
