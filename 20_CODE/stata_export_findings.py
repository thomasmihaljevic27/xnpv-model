"""
stata_export_findings.py -- the regressions and tests the Findings chapter (40_DOCS/Findings.docx) reports, as ONE flat CSV for
Stata, and a do-file with the figure each command should print (v2.0, 2026-12-30; Thomas: "go ahead with the stata file and
codebook"). v1.5 and earlier (git, before 2026-12-30) also carried what the chapter no longer has: the cap hit and reputation
checks on the clause, the group averages, the sellers, the price regressions and Game Value; and were in $M.

ROWS: one per club side of every complete trade, 2017-07-01 to 2026-03-13 (the extended run's backtest_sides.csv).
UNITS: every value is a share of the 2025-26 salary cap, in percent ($M / 95.5 x 100), so the commands print the chapter's figures.
SAMPLES, each a yes/no column:
  in_table1                 both clubs' rows (three in a three-club trade) of the 517 trades to 2022-03-28 with neither gap exactly zero
                            (favoured_by_gap.py's rule); gap_third 1 to 3, equal thirds by the favoured club's trade-day xNPV
  in_main_regression        the 560 two-club trades of Tables 4 and A1; in_regression_after_2022 the 357 of Table 5
  one_row_per_trade         1 on the row the regressions read: the first club alphabetically
  in_trend_test             one row for each of the 567 trades to 2022-03-28 (Change over time)
COLUMNS main_<characteristic>: one_regression.py's 22 terms (main player rule), the club's side less the other club's.
NOT COVERED: Table 2 (one row an asset, not a club) and the intervals that resample trades (Table 1).

CHECKS (the run stops on any difference): the CSV, read back, gives every coefficient and standard error of one_regression.csv and
one_regression_replication.csv, the trend slopes of trend_both.csv, and the slope and share on all 567 trades of
backtest_results.csv. The do-file's figures are computed as Stata computes them (stata_expected.OLS: p-values on t; the chapter's use
the normal, so a third decimal can differ).

OUTPUTS: OUTPUT_DIR/stata/findings_data.csv, findings_walkthrough.do, stata_export_findings_log.txt
Run from the repo root after one_regression.py, one_regression_replication.py and trend_both.py. The guide: 40_DOCS/Stata_Findings_Codebook.md
"""
import importlib.util
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "20_CODE"))
import stata_expected as SE                                                  # noqa: E402

OUTPUT_DIR = Path(os.environ["OUTPUT_DIR"])
EXT, OUT = OUTPUT_DIR / "_extended_run", OUTPUT_DIR / "stata"
SCRIPT_VERSION = "stata_export_findings.py v2.0 (2026-12-30)"
DECLARED_END, CAP, TOL = "2022-03-28", 95.5, 1e-9
PCT = 100 / CAP                                                              # $M at the 2025-26 cap -> percent of it
RULE = "main player rule"
NICE = {"t_futures": "sold_for_just_picks", "t_deadline_buyer": "higher_at_deadline", "t_other_buyer": "higher_earlier_in_season",
        "t_rental": "got_rental", "m_retained": "retained_salary", "t_single": "got_one_for_two_or_more", "t_dump": "took_cap_dump",
        "t_newgm": "new_gm_sold_old_contract", "m_rfa": "got_final_year_rfa", "t_late": "got_only_late_picks",
        "age28": "age_28_31", "age32": "age_32_plus", "defence": "defenceman", "goalie": "goalie", "main_clause": "clause",
        "ufa": "signed_as_ufa", "left2": "two_seasons_left", "left3": "three_plus_seasons_left", "top10": "former_top10_pick",
        "last_war": "war_most_recent_season", "gp_share_last": "games_played_share", "recv": "got_a_player"}
NICE = {k: "main_" + v for k, v in NICE.items()}
assert all(len(v) <= 32 for v in NICE.values()) and len(set(NICE.values())) == len(NICE)
YS = [("tradeday_xnpv", "net_M", "trade-day grade"), ("realized_npv", "out_net_M", "realized value, WAR"),
      ("realized_npv_played_only", "real_net_M", "realized value, seasons played")]
SHOW = ["main_clause", "main_age_28_31", "main_former_top10_pick"]           # the findings
LOG, DO = [], []


def log(s=""):
    print(s)
    LOG.append(s)


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "25_TESTS" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def eq(a, b, what):
    assert abs(float(a) - float(b)) < TOL, f"{what}: {a} against {b}"


def pfmt(p):
    return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"


def do(comment, cmd, fig):
    DO.extend([f"* {comment}", cmd, f"*   expect: {fig}", ""])


def main():
    log(SCRIPT_VERSION)
    OR, RP = load("one_regression"), load("one_regression_replication")
    OR.log = lambda s="": None
    log(f"  on {OR.SCRIPT_VERSION}")
    key = ["trade_id", "club"]
    ys = [y for y, _, _ in YS]

    # ---- the rows, in percent of the 2025-26 cap ----
    s = pd.read_csv(EXT / "backtest_sides.csv", low_memory=False)
    s = s[s["complete"].astype(bool)].sort_values(key).reset_index(drop=True)
    d = s[key + ["trade_date"]].copy()
    for y, c, _ in YS:
        d[y] = s[c] * PCT
    dt = pd.to_datetime(d["trade_date"])
    d["season"] = np.where(dt.dt.month >= 7, dt.dt.year, dt.dt.year - 1)      # trend_both.py's season: July 1 starts one
    win = d["trade_date"] <= DECLARED_END
    g = d.groupby("trade_id")
    size = {y: d[y].abs().groupby(d["trade_id"]).transform("max") for y in ys[:2]}
    d["favoured_club"] = (d.index.isin(g["tradeday_xnpv"].idxmax()) & (d["tradeday_xnpv"] > 0)).astype(int)
    d["had_net_gain"] = (d["realized_npv"] > 0).astype(int)
    # Table 1: the window's trades with neither gap exactly zero, in equal thirds by the favoured club's trade-day xNPV
    t1 = win & (size["tradeday_xnpv"] > 1e-9) & (size["realized_npv"] > 1e-9)
    d["in_table1"] = t1.astype(int)
    fav = d[t1 & (d["favoured_club"] == 1)].set_index("trade_id")["tradeday_xnpv"]
    d["gap_third"] = d["trade_id"].map(pd.qcut(fav, 3, labels=[1, 2, 3]).astype(int)).where(t1)
    # Change over time: the size of the gap, one row a trade
    d["gap_tradeday"], d["gap_realized"] = size["tradeday_xnpv"], size["realized_npv"]
    d["in_trend_test"] = (win & ~d["trade_id"].duplicated()).astype(int)
    d["one_row_per_trade"] = ((g["club"].transform("size") == 2) & ~d["trade_id"].duplicated()).astype(int)

    # ---- the regressions' variables, both windows ----
    A, B, t, f, k, _ = OR.frame()
    Aa, Ba, _ = RP.pick(t, k, after=True)
    cols = [c for c in OR.P5[RULE] if c not in OR.DUP[RULE] and c != OR.BELOW[RULE]] + OR.PC[RULE] + ["recv"]
    assert set(cols) == set(NICE) and len(cols) == 22
    parts = []
    for a, b, flag in ((A, B, "in_main_regression"), (Aa, Ba, "in_regression_after_2022")):
        for x, z in ((a, b), (b, a)):
            r = pd.DataFrame({NICE[c]: x[c].astype(float).values - z[c].astype(float).values for c in cols})
            parts.append(r.assign(trade_id=x.index, club=x["club"].values, **{flag: 1}))
    n0 = len(d)
    d = d.merge(pd.concat(parts, ignore_index=True), on=key, how="left", validate="one_to_one")
    flags = ["in_main_regression", "in_regression_after_2022"]
    d[flags] = d[flags].fillna(0).astype(int)
    assert len(d) == n0 and d[flags[0]].sum() == 2 * len(A) and d[flags[1]].sum() == 2 * len(Aa)
    OUT.mkdir(exist_ok=True)
    first = key + ["trade_date", "season"] + ys + ["in_table1", "gap_third", "favoured_club", "had_net_gain"] + flags + \
        ["one_row_per_trade", "in_trend_test", "gap_tradeday", "gap_realized"]
    names = [NICE[c] for c in cols]
    d[first + names].to_csv(OUT / "findings_data.csv", index=False)
    D = pd.read_csv(OUT / "findings_data.csv")                               # every check reads the CSV as written
    log(f"  wrote findings_data.csv: {len(D):,} rows, {D.shape[1]} variables, {D['trade_id'].nunique():,} trades")

    # ================= checks, and the do-file =================
    DO.extend([f"* findings_walkthrough.do -- written by {SCRIPT_VERSION}",
               "* The tests in the Findings chapter, from findings_data.csv. Values are in percent of the 2025-26 salary cap.",
               "* Each expected figure is computed as Stata computes it; the chapter's p-values use the normal distribution,",
               "* so a third decimal can differ.", "",
               "* Change this to the folder that holds the CSV:",
               'cd "C:\\Users\\thoma\\Desktop\\xNPV\\30_OUTPUT\\stata"', 'import delimited using "findings_data.csv", clear', ""])
    br = pd.read_csv(OUTPUT_DIR / "backtest_results.csv")
    br = br[br["group"].astype(str) == "all complete trades"].set_index("test")["estimate"]
    w = D[D["trade_date"] <= DECLARED_END]
    eq(SE.OLS(w["realized_npv"], w[["tradeday_xnpv"]], ["tradeday_xnpv"]).coef("tradeday_xnpv"),
       br[[x for x in br.index if x.startswith("A. slope")][0]], "slope, 567 trades")
    eq(w.loc[w["favoured_club"] == 1, "had_net_gain"].mean(), br[[x for x in br.index if x.startswith("A. share")][0]], "share, 567")
    log("  check 1: the slope and the favoured club's share on all 567 trades equal backtest_results.csv (PASS)")
    T = D[D["in_table1"] == 1]
    F = T[T["favoured_club"] == 1]
    do("1. Table 1: the favoured club had a net gain, all trades", "mean had_net_gain if in_table1 == 1 & favoured_club == 1",
       f"{F['had_net_gain'].mean():.3f}; {len(F)} trades")
    do("1. Table 1: the same, by third of the predicted gap", "mean had_net_gain if in_table1 == 1 & favoured_club == 1, over(gap_third)",
       "; ".join(f"third {int(i)}: {x['had_net_gain'].mean():.3f} ({len(x)} trades)" for i, x in F.groupby("gap_third")))
    for lab, cond, x in [("all trades", "", T)] + [(f"third {i}", f" & gap_third == {i}", T[T["gap_third"] == i]) for i in (1, 2, 3)]:
        o = SE.OLS(x["realized_npv"], x[["tradeday_xnpv"]], ["tradeday_xnpv"])
        eq(o.r2, np.corrcoef(x["tradeday_xnpv"], x["realized_npv"])[0, 1] ** 2, f"R-squared, {lab}")   # both average zero
        do(f"1. Table 1: slope and R-squared, {lab}", f"regress realized_npv tradeday_xnpv if in_table1 == 1{cond}, noconstant",
           f"slope {o.coef('tradeday_xnpv'):.3f}; R-squared {o.r2:.3f}")

    def regressions(flag, ref, n, head, show_ys):
        R = D[(D[flag] == 1) & (D["one_row_per_trade"] == 1)]
        assert len(R) == n == R["trade_id"].nunique()
        ref = ref[ref["rule"] == RULE]
        done = 0
        for y, _, lab in YS:
            rr = ref[ref["outcome"] == lab].set_index("col")
            use = [NICE[c] for c in rr.index]
            o = SE.OLS(R[y], R[use], use, robust=True)
            for c in rr.index:
                eq(o.coef(NICE[c]), rr.at[c, "estimate"] * PCT, f"{flag} {y} {c}")
                eq(o.sei(NICE[c]), rr.at[c, "se"] * PCT, f"{flag} {y} {c} se")
                done += 1
            if y in show_ys:
                do(f"{head}: {y}", f"regress {y} {' '.join(use)} if {flag} == 1 & one_row_per_trade == 1, noconstant vce(robust)",
                   "; ".join(f"{x} {o.coef(x):+.2f} (se {o.sei(x):.2f}, {pfmt(o.pval(x))})" for x in SHOW) + f"; R-squared {o.r2:.3f}")
        return R, done

    R, n1 = regressions("in_main_regression", pd.read_csv(OUTPUT_DIR / "one_regression.csv"), len(A), "2. Tables 4 and A1", ys)
    for y in ys[:2]:
        o = SE.OLS(R[y], R[names], names, robust=True, const=True)
        do(f"3. The same with an intercept: {y}", f"regress {y} {' '.join(names)} if in_main_regression == 1 & one_row_per_trade == 1, vce(robust)",
           f"_cons {o.coef('_cons'):+.2f} ({pfmt(o.pval('_cons'))})")
    _, n2 = regressions("in_regression_after_2022", pd.read_csv(OUTPUT_DIR / "one_regression_replication.csv"), len(Aa),
                        "4. Table 5, the trades after March 2022", ys[:2])
    log(f"  check 2: {n1} + {n2} coefficients and standard errors equal one_regression.csv and one_regression_replication.csv (PASS)")
    tb = pd.read_csv(OUTPUT_DIR / "trend_both.csv")
    tb = tb[tb["scope"] == "declared window"].set_index("value")
    G = D[D["in_trend_test"] == 1]
    assert len(G) == 567
    for y, lab in (("gap_tradeday", "trade-day grade"), ("gap_realized", "realized value, WAR")):
        o = SE.OLS(G[y], G[["season"]], ["season"], robust=True, const=True)
        assert abs(o.coef("season") - tb.at[lab, "slope"] * PCT) < 1e-7 and abs(o.sei("season") - tb.at[lab, "se"] * PCT) < 1e-7, lab
        do(f"5. Change over time: {y}", f"regress {y} season if in_trend_test == 1, vce(robust)",
           f"season {o.coef('season'):+.3f} ({pfmt(o.pval('season'))})")
    log("  check 3: the trend slopes and standard errors equal trend_both.csv (PASS)")
    cmds = sum(x.startswith(("regress", "mean")) for x in DO)
    log(f"  wrote findings_walkthrough.do ({cmds} commands)")
    (OUT / "findings_walkthrough.do").write_text("\n".join(DO), encoding="utf-8")
    (OUT / "stata_export_findings_log.txt").write_text("\n".join(LOG), encoding="utf-8")
    # the guide must hold every command of the do-file
    guide = (ROOT / "40_DOCS" / "Stata_Findings_Codebook.md").read_text(encoding="utf-8")
    missing = [x for x in DO if x.startswith(("regress", "mean")) and x not in guide]
    print(f"  commands missing from the guide: {len(missing)}")
    if missing:
        sys.exit("Stopped: update 40_DOCS/Stata_Findings_Codebook.md")


if __name__ == "__main__":
    main()
