"""stata_karl_comments.py -- the Stata pack for the numbers in "Valuing Players" v1.5 the supervisor asked to see
(v1.0, 2026-12-14).

ASKED (Thomas, 2026-12-14, with the supervisor's comments on "Valuing Players" v1.5): "any other numbers stuff should be
ready to show him in stata, just make a new codebook and dataset that shows the results". The comments ask to see the
data behind Table 6, the regressions behind the goaltender paragraphs, the calculation behind the 58.3%, the meaning of
sigma, why the equation's coefficients are a hundredth of the table's, what Table 12 shows, a graph of Table 11, the
weights and percentages of Table 13, and a regression of each season's cap hit on that season's forecast (his own
proposal); and they ask for the profession's in-sample ways of comparing models in place of out-of-sample RMSE.

WHAT IT WRITES (OUTPUT_DIR/stata_karl_comments/; the codebook, 40_DOCS/Stata_Karl_Comments.md, is
25_TESTS/stata_karl_comments_template.md with each {{KEY}} filled from the CSVs, and the do-file is its ```stata blocks
in order, so the two cannot differ)
  skater_forecast_pairs.csv, gv_team_seasons.csv, price_line_skaters.csv, price_line_goalies.csv, goalie_age_rows.csv,
  goalie_play_rows.csv      copies of the CSVs already sent (OUTPUT_DIR/stata_karl/), checked equal to OUTPUT_DIR/stata/
  gv_player_seasons.csv     Table 9: each player-season of the Game Value check, its trailing WAR, its forecast and its
                            GV-adj, the same season and one further (gv_investigation_f.py's samples, built by its code)
  control_decisions.csv     Table 13: each qualify-or-walk decision on a skater contract ending 2018-19 to 2024-25
                            (rfa_terminal_value.TerminalValuer's calibration, row by row)
  contract_seasons.csv      one row per season of each price-line contract, with the forecast for that season dated at
                            the signing (price_line_spec_tests.window_forecasts, the forecasts behind Table 12's
                            whole-term rows)
  karl_comments.do          the codebook's commands
  expected.json, log.txt    what each command should print, computed as Stata computes it (stata_expected.py)

GUARDS: every figure the document prints that a command reproduces is checked against the document's own numbers file
(30_OUTPUT/model_doc/numbers.json) or the locked constants; the first season of contract_seasons.csv equals the price
line's forecast row by row; the control table's rates equal the engine's to 1e-12.

HOW TO RUN (repo root; the build needs GAMELOG_DB, the PuckPedia export and WAR_with_age.csv, about 40 minutes):
    python 25_TESTS/stata_karl_comments.py --build      # the three new CSVs, then everything below
    python 25_TESTS/stata_karl_comments.py              # expected figures and the do-file from the CSVs (a minute)
"""
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "20_CODE"))
sys.path.insert(0, str(ROOT / "25_TESTS"))
from dotenv import load_dotenv

load_dotenv(ROOT / ".env")
import numpy as np
import pandas as pd
from scipy import stats

import stata_expected as SE

SCRIPT_VERSION = "stata_karl_comments.py v1.0 (2026-12-14)"
OUT_ROOT = Path(os.environ["OUTPUT_DIR"])
OUT = OUT_ROOT / "stata_karl_comments"
SENT = OUT_ROOT / "stata_karl"                 # the folder already sent (karl_bundle.py)
LIVE = OUT_ROOT / "stata"
BOOK = ROOT / "40_DOCS" / "Stata_Karl_Comments.md"
TEMPLATE = ROOT / "25_TESTS" / "stata_karl_comments_template.md"
COPIES = ["skater_forecast_pairs.csv", "gv_team_seasons.csv", "price_line_skaters.csv", "price_line_goalies.csv",
          "goalie_age_rows.csv", "goalie_play_rows.csv"]
CAP25_M = 95.5                                  # the 2025-26 cap, $M (the CSVs' money unit)
LOG = []


def log(s=""):
    print(s, flush=True)
    LOG.append(s)


def md5(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


# =============================== the build (the three new CSVs) ========================================================
def build_gv():
    """Table 9: gv_investigation_f's same-season and next-season samples, built by its own functions."""
    import gv_investigation_f as G
    G.log = lambda s="": None
    spine, gv = G.load_inputs()
    G.guard(spine, gv)                          # the recorded 60/40 checks come back (it stops otherwise)
    d = G.attach_measures(spine, gv).reset_index(drop=True)
    d["row"] = np.arange(len(d))
    need = [c for c, _ in G.MEASURES]
    same = d.merge(gv, on=["nhl_id", "season_start"], how="inner").dropna(subset=need + [o for o, _ in G.OUTCOMES])
    gn = gv.assign(season_start=gv["season_start"] - 1).rename(columns={o: o + "_n" for o, _ in G.OUTCOMES})
    nxt = d.merge(gn, on=["nhl_id", "season_start"], how="inner").dropna(
        subset=[c for c, _ in G.NEXT] + [o + "_n" for o, _ in G.OUTCOMES])
    assert same["row"].is_unique and nxt["row"].is_unique
    rows = sorted(set(same["row"]) | set(nxt["row"]))
    o = d.loc[rows, ["row", "player_id", "season_start", "position", "tw502", "wip0", "wip1"]].copy()
    o = o.merge(same[["row", "gv_adj_wins"]], on="row", how="left").merge(nxt[["row", "gv_adj_wins_n"]], on="row", how="left")
    o["same_season"] = o["row"].isin(set(same["row"])).astype(int)
    o["next_season"] = o["row"].isin(set(nxt["row"])).astype(int)
    out = pd.DataFrame({"player_id": pd.factorize(o["player_id"])[0] + 1, "season": o["season_start"].astype(int),
                        "defence": o["position"].astype(str).str.startswith("D").astype(int),
                        "war_trail": o["tw502"], "war_fcst": o["wip0"], "war_fcst_next": o["wip1"],
                        "gv_adj": o["gv_adj_wins"], "gv_adj_next": o["gv_adj_wins_n"],
                        "same_season": o["same_season"], "next_season": o["next_season"]})
    out.to_csv(OUT / "gv_player_seasons.csv", index=False)
    log(f"  gv_player_seasons.csv: {len(out):,} rows ({len(same):,} same season, {len(nxt):,} one season further)")


def build_control():
    """Table 13: TerminalValuer._calibrate_qualify_rates, one row per decision (its loop, copied line for line, and its
    rates required back)."""
    import forecast_config as FC
    import rfa_terminal_value as RTV
    tv = RTV.TerminalValuer(RTV.SkaterProjector())
    sp = tv.sp
    last = sp.spine.sort_values("season_start").groupby("contract_id").tail(1)
    elig = last[last["season_start"].between(2018, 2024) & last["pp_expiry"].isin(["RFA", "UFA no QO"])]
    tbl = sp.forecaster.table
    played = set(map(tuple, tbl.loc[tbl["GP"] >= FC.PARTICIPATION_GP, ["career_key", "syr"]].to_numpy()))
    rows = []
    for _, r in elig.iterrows():
        t_dec = int(r["season_start"]) + 1
        f = sp.forecaster.forecast(r["nk"], t_dec, 0)
        a = np.nan if f is None else float(f.iloc[0]["war_if_plays"])
        b = "negative" if pd.isna(a) else RTV._anchor_bucket(a)
        ck = sp.forecaster.career_of.get(r["nk"])
        rows.append({"player": r["nk"], "final_season": int(r["season_start"]), "war_fcst": a,
                     "fcst_group": {"negative": 1, "fringe": 2, "regular": 3, "star": 4}[b],
                     "qualified": int(r["pp_expiry"] == "RFA"),
                     "played_final": int((ck, t_dec - 1) in played), "played_next": int((ck, t_dec) in played)})
    o = pd.DataFrame(rows)
    names = {1: "negative", 2: "fringe", 3: "regular", 4: "star"}
    for g, b in names.items():
        x = o[o["fcst_group"] == g]
        q = x[(x["qualified"] == 1) & (x["played_final"] == 1)]
        assert abs(x["qualified"].mean() - tv.qualify_p[b]) < 1e-12 and len(x) == tv.qualify_n[b], b
        assert abs(q["played_next"].mean() - tv.plays_given_q[b]) < 1e-12 and len(q) == tv.plays_given_q_n[b], b
    o.to_csv(OUT / "control_decisions.csv", index=False)
    log(f"  control_decisions.csv: {len(o):,} decisions; the four groups' rates equal the engine's (PASS)")


def build_contract_seasons():
    """Each price-line contract's seasons, with the signing-dated forecast for each (term_average_price_line.py's
    build), in the row order of price_line_skaters.csv."""
    import skater_forecast as SF
    import skater_value_engine as SVE
    import xnpv1_price_line as XPL
    from price_line_spec_tests import window_forecasts
    sk = XPL.stage3_sample()
    assert len(sk) == XPL.SAMPLE_N and XPL.fingerprint(sk) == XPL.SAMPLE_FINGERPRINT
    quiet, XPL.log = XPL.log, (lambda s="": None)
    try:
        fc = SF.ContractForecaster()
        d, fp, free, tin = XPL.run(sk, fc, SVE.CAP_CEILING[2025])
    finally:
        XPL.log = quiet
    d = d.reset_index(drop=True)
    L = d["length"].astype(int).to_numpy()
    wip, pp, gap = window_forecasts(d, fc, int(L.max()))
    pid = pd.factorize(d["nk"])[0] + 1          # stata_export_players' player_num, in the same row order
    rows = []
    for i in range(len(d)):
        for j in range(L[i]):
            rows.append({"contract": i + 1, "player_id": pid[i], "season_of_contract": j + 1,
                         "first_season": int(d.at[i, "start_yr"]), "term": int(L[i]), "defence": int(d.at[i, "is_d"]),
                         "cap_hit": float(d.at[i, "cap_pct"]) * CAP25_M, "league_min": float(d.at[i, "floor_pct"]) * CAP25_M,
                         "war_fcst_season": wip[i, j], "p_play_season": pp[i, j]})
    o = pd.DataFrame(rows)
    o["cap_hit_grown"] = o["cap_hit"] / 1.03 ** (o["season_of_contract"] - 1)
    o["league_min_grown"] = o["league_min"] / 1.03 ** (o["season_of_contract"] - 1)
    P = pd.read_csv(LIVE / "price_line_skaters.csv")
    f1 = o[o["season_of_contract"] == 1].reset_index(drop=True)
    assert len(f1) == len(P) and (f1["player_id"].to_numpy() == P["player_id"].to_numpy()).all()
    assert np.max(np.abs(f1["war_fcst_season"] - P["war_fcst"])) < 1e-9 and np.max(np.abs(f1["cap_hit"] - P["cap_hit"])) < 1e-9
    o.to_csv(OUT / "contract_seasons.csv", index=False)
    log(f"  contract_seasons.csv: {len(o):,} contract-seasons of {len(d):,} contracts; the first season equals "
        f"price_line_skaters.csv row by row (PASS)")


# =============================== the expected figures ==================================================================
def tobit(R, y, lo, cols, names, cluster=None, scale=100.0):
    """tobit y X, ll(lo), with y and lo in $M at the 2025-26 cap; reported in percent of the cap (scale 100)."""
    X = np.column_stack([np.asarray(c, float) for c in cols])
    return SE.Tobit(R[y] / CAP25_M, X, names, R[lo] / CAP25_M, scale, cluster=cluster)


def cells(m, names, fmt="{:.4f}"):
    return ", ".join(f"{n} {fmt.format(m.coef(n))} ({fmt.format(m.sei(n))})" for n in names)


def ic(m):
    k = len(m.names) + 1                         # the coefficients and sigma, as estat ic counts them
    return -2 * m.ll + 2 * k, -2 * m.ll + k * np.log(m.n)


def expected():
    E = SE.Expected()
    N = json.loads((OUT_ROOT / "model_doc" / "numbers.json").read_text(encoding="utf-8"))
    H = N["heavy"]
    import skater_forward_projection as SFP
    import skater_value_engine as SVE
    import contract_npv as CN

    def check(label, got, want, tol):
        ok = abs(got - want) <= tol
        log(f"    {'PASS' if ok else 'FAIL'} {label}: {got:.6f} against the document's {want:.6f}")
        assert ok, label

    # ---- Table 6 and Table 7, built up; Tables A1 and A2 -------------------------------------------------------------
    log("\nTABLE 6 / TABLE 7 / APPENDIX A (skater_forecast_pairs.csv)")
    P = pd.read_csv(OUT / "skater_forecast_pairs.csv")
    gcols = [["gp_share_trail"], ["gp_share_trail", "seasons_since_debut"],
             ["gp_share_trail", "seasons_since_debut", "age_minus27", "age_minus27_sq"],
             ["gp_share_trail", "seasons_since_debut", "age_minus27", "age_minus27_sq", "war_trail"]]
    docmap = {"gp_share_trail": "tr_gp_share", "seasons_since_debut": "exp_seasons", "age_minus27": "age_c",
              "age_minus27_sq": "age_c2", "war_trail": "tw_WAR", "_cons": "intercept"}
    for h in range(6):
        x = P[(P["seasons_ahead"] == h) & (P["season"] < 2025)]
        specs = gcols if h == 0 else gcols[-1:]
        for i, cols in enumerate(specs):
            s = x.dropna(subset=["gp_share"] + cols)
            m = SE.OLS(s["gp_share"], s[cols], cols, cluster=s["player_id"], const=True)
            key = f"T6_{i + 1}" if h == 0 else f"A1_{h}"
            E.add(key, cells(m, cols + ["_cons"]) + f"; R2 {m.r2:.4f}; N {m.n:,}")
            docspec = list(H["games_share"]["by_h"][str(h)].values())[i if h == 0 else -1]
            for n in cols + ["_cons"]:
                check(f"{key} {n}", m.coef(n), docspec["terms"][docmap[n]]["b"], 1e-8)
            check(f"{key} R2", m.r2, docspec["r2"], 1e-10)
            log(f"  {key}: {E.v[key]}")
    pcols = [["age_minus27_season"], ["age_minus27_season", "war_trail", "gp_share_trail", "defence"],
             ["age_minus27_season", "war_trail", "gp_share_trail", "defence", "under_contract", "pre_2018"]]
    for h in range(6):
        x = P[(P["seasons_ahead"] == h) & (P["season"] < 2025)]
        specs = pcols if h == 0 else pcols[-1:]
        for i, cols in enumerate(specs):
            s = x.dropna(subset=["played"] + cols)
            s = s.loc[:, ~s.columns.duplicated()]
            m = SE.Logit(s["played"], s[cols], cols, cluster=s["player_id"])
            key = f"T7_{i + 1}" if h == 0 else f"A2_{h}"
            E.add(key, ", ".join(f"{n} {m.coef(n):.4f}" for n in cols + ["_cons"]) + f"; pseudo R2 {m.pr2:.4f}; N {m.n:,}")
            log(f"  {key}: {E.v[key]}")

    # ---- the 58.3% ----------------------------------------------------------------------------------------------------
    log("\nGAME VALUE")
    G = pd.read_csv(OUT / "gv_team_seasons.csv")
    m = SE.OLS(G["goal_diff_gv_games"], G[["game_value"]], ["game_value"], const=True)
    E.add("GV_TEAM", f"game_value {m.coef('game_value'):.4f} ({m.sei('game_value'):.4f}); R-squared {m.r2:.4f}; N {m.n}")
    check("team Game Value R-squared (58.3%)", round(m.r2, 3), 0.583, 1e-9)
    log(f"  {E.v['GV_TEAM']}")
    # ---- Table 9 ------------------------------------------------------------------------------------------------------
    V = pd.read_csv(OUT / "gv_player_seasons.csv")
    GV = N["gv"]
    s = V[V["same_season"] == 1]
    nx = V[V["next_season"] == 1]
    assert len(s) == GV["n"] and len(nx) == GV["n_next"], (len(s), len(nx))
    for key, frame, tr, fcst, y, doc in (("T9_ALL", s, "war_trail", "war_fcst", "gv_adj", GV["all"]),
                                         ("T9_F", s[s["defence"] == 0], "war_trail", "war_fcst", "gv_adj", GV["F"]),
                                         ("T9_D", s[s["defence"] == 1], "war_trail", "war_fcst", "gv_adj", GV["D"]),
                                         ("T9_NEXT", nx, "war_trail", "war_fcst_next", "gv_adj_next", GV["next"])):
        rt, rf = np.corrcoef(frame[tr], frame[y])[0, 1], np.corrcoef(frame[fcst], frame[y])[0, 1]
        check(f"{key} trailing", round(rt, 3), doc["trailing"][0], 1e-9)
        check(f"{key} forecast", round(rf, 3), doc["forecast"][0], 1e-9)
        E.add(key, f"trailing WAR {rt:.4f}, forecast {rf:.4f} (N {len(frame):,})")
        log(f"  {key}: {E.v[key]}")

    # ---- Table 10 in percent of the cap; sigma; Table 11; Table 12 with AIC and BIC ----------------------------------
    log("\nPRICE LINE (price_line_skaters.csv, percent of the 2025-26 cap)")
    R = pd.read_csv(OUT / "price_line_skaters.csv")
    w, dd, yrs = R["war_fcst"], R["war_fcst"] * R["defence"], R["term"]
    base, bn = [w, dd, yrs], ["war_fcst", "c.war_fcst#c.defence", "term"]
    tin = tobit(R, "cap_hit", "league_min", base, bn)
    tcl = tobit(R, "cap_hit", "league_min", base, bn, cluster=R["player_id"])
    lk = SFP.XNPV1_RATE
    for n, k in (("_cons", "alpha"), ("war_fcst", "beta"), ("c.war_fcst#c.defence", "beta_d_add"), ("term", "gamma_term")):
        # the lock's own tolerance (skater_value_engine.TOL_NEW_COEF, in cap shares), in percent
        check(f"Table 10 {n} (percent) against the lock x 100", tin.coef(n), lk[k] * 100, SVE.TOL_NEW_COEF * 100)
    E.add("T10_ADOPTED", cells(tcl, bn + ["_cons"]) + f"; sigma {tin.sigma:.4f}; log-likelihood {tin.ll:,.2f}; "
          f"N {tin.n:,}, {tin.n_cens} left-censored")
    t_w = tobit(R, "cap_hit", "league_min", [w], ["war_fcst"])
    t_wd = tobit(R, "cap_hit", "league_min", [w, dd], ["war_fcst", "c.war_fcst#c.defence"])
    for key, m in (("T10_W", t_w), ("T10_WD", t_wd)):
        E.add(key, ", ".join(f"{n} {m.coef(n):.4f}" for n in m.names[1:] + ["_cons"]) + f"; sigma {m.sigma:.4f}; "
              f"log-likelihood {m.ll:,.2f}")
    for key, small, big in (("LR_DEF", t_w, t_wd), ("LR_TERM", t_wd, tin)):
        lr, p = SE.lrtest(small, big, 1)
        E.add(key, f"LR chi2(1) = {lr:.2f}, " + ("p < 0.0001" if p < 5e-5 else f"p = {p:.4f}"))
    for k_ in ("T10_W", "T10_WD", "T10_ADOPTED", "LR_DEF", "LR_TERM"):
        log(f"  {k_}: {E.v[k_]}")

    # Table 11: the mean censored expectation by term, for the line with and without term
    def ey(m, cols):
        X = np.column_stack([np.ones(len(R))] + [np.asarray(c, float) for c in cols])
        mu, lo, sg = X @ m.b, R["league_min"].to_numpy() / CAP25_M * 100, m.sigma
        z = (lo - mu) / sg
        return lo * stats.norm.cdf(z) + mu * (1 - stats.norm.cdf(z)) + sg * stats.norm.pdf(z)
    R["cap_pct"] = R["cap_hit"] / CAP25_M * 100
    R["e_free"], R["e_in"] = ey(t_wd, [w, dd]), ey(tin, base)
    by = R.groupby("term")[["cap_pct", "e_free", "e_in"]].mean()
    for row in H["price_line"]["by_term"]:
        t_ = row["years"]
        for col, k in (("cap_pct", "observed"), ("e_free", "term_free"), ("e_in", "term_in")):
            check(f"Table 11 term {t_} {col}", round(by.loc[t_, col], 2), round(row[k] / CAP25_M * 100, 2), 1e-9)
    E.add("T11", "; ".join(f"{t_}: {r.cap_pct:.2f} / {r.e_free:.2f} / {r.e_in:.2f}" for t_, r in by.iterrows()))
    log(f"  Table 11 (observed / without term / adopted, percent): {E.v['T11']}")

    # Table 12's forms: log-likelihood, LR against the adopted line, AIC and BIC
    late, rfa = R["start_2022plus"], R["rfa"]
    forms = [("Adopted price line", [], []),
             ("Term premium only from 0 WAR", [R["term_war0plus"]], ["term_war0plus"]),
             ("Term premium by forecast group", [R["term_war0to1"], R["term_war1to2"], R["term_war2plus"]],
              ["term_war0to1", "term_war1to2", "term_war2plus"]),
             ("Term times forecast", [yrs * w], ["c.term#c.war_fcst"]),
             ("Separate line for RFAs", [rfa, rfa * w, rfa * dd, rfa * yrs],
              ["rfa", "c.rfa#c.war_fcst", "c.rfa#c.war_fcst#c.defence", "c.rfa#c.term"]),
             ("Forecast squared", [w * w], ["c.war_fcst#c.war_fcst"]),
             ("Bend at one win", [R["war_fcst_over1"]], ["war_fcst_over1"]),
             ("Separate line from 2022-23", [late, late * w, late * dd, late * yrs],
              ["start_2022plus", "c.start_2022plus#c.war_fcst", "c.start_2022plus#c.war_fcst#c.defence",
               "c.start_2022plus#c.term"])]
    rows12 = []
    for lab, cols, names in forms:
        m = tin if not cols else tobit(R, "cap_hit", "league_min", base + cols, bn + names)
        aic, bic = ic(m)
        lr, p = SE.lrtest(tin, m, len(cols)) if cols else (np.nan, np.nan)
        rows12.append((lab, m.ll, lr, p, aic, bic, len(cols)))
    for lab, col in (("Term average of the forecast", "war_fcst_term_avg"),
                     ("Term average x chance of playing", "war_exp_term_avg")):
        m = tobit(R, "cap_hit", "league_min", [R[col], R[col] * R["defence"], yrs], [col, f"c.{col}#c.defence", "term"])
        aic, bic = ic(m)
        rows12.append((lab, m.ll, np.nan, np.nan, aic, bic, 0))
    best_aic, best_bic = min(r[4] for r in rows12), min(r[5] for r in rows12)
    T12 = []
    for lab, ll, lr, p, aic, bic, q in rows12:
        T12.append({"form": lab, "ll": f"{ll:,.2f}", "lr": "" if np.isnan(lr) else f"{lr:.2f} ({q})",
                    "p": "" if np.isnan(p) else ("< 0.0001" if p < 5e-5 else f"{p:.4f}"),
                    "aic": f"{aic:,.2f}", "bic": f"{bic:,.2f}",
                    "best": ("AIC " if aic == best_aic else "") + ("BIC" if bic == best_bic else "")})
        log(f"  {lab:36s} ll {ll:10,.2f}  LR {T12[-1]['lr']:>10s} p {T12[-1]['p']:>8s}  AIC {aic:10,.2f}  BIC {bic:10,.2f}"
            f"  {T12[-1]['best']}")
    E.add("T12", json.dumps(T12))

    # ---- the supervisor's own regression: each season's cap hit on that season's forecast ---------------------------
    log("\nEACH SEASON'S CAP HIT ON THAT SEASON'S FORECAST (contract_seasons.csv)")
    S = pd.read_csv(OUT / "contract_seasons.csv")
    ws, ds = S["war_fcst_season"], S["war_fcst_season"] * S["defence"]
    for key, cols, names in (("KS_1", [ws, ds], ["war_fcst_season", "c.war_fcst_season#c.defence"]),
                             ("KS_2", [ws, ds, S["term"]], ["war_fcst_season", "c.war_fcst_season#c.defence", "term"])):
        m = tobit(S, "cap_hit_grown", "league_min_grown", cols, names, cluster=S["player_id"])
        E.add(key, cells(m, names + ["_cons"]) + f"; sigma {m.sigma:.4f}; N {m.n:,} contract-seasons, "
              f"{S['contract'].nunique():,} contracts, {m.n_cens:,} left-censored")
        log(f"  {key}: {E.v[key]}")
    first = S[S["season_of_contract"] == 1]
    E.add("KS_ROWS", f"{len(S):,} contract-seasons; mean forecast {S['war_fcst_season'].mean():.3f} WAR over all seasons, "
          f"{first['war_fcst_season'].mean():.3f} in the first")

    # ---- Table 13 ----------------------------------------------------------------------------------------------------
    log("\nTABLE 13 (control_decisions.csv)")
    C_ = pd.read_csv(OUT / "control_decisions.csv")
    ctl = H["control"]
    t13 = []
    for g, b in ((4, "star"), (3, "regular"), (2, "fringe"), (1, "negative")):
        x = C_[C_["fcst_group"] == g]
        q = x[(x["qualified"] == 1) & (x["played_final"] == 1)]
        check(f"Table 13 {b} qualified", x["qualified"].mean(), ctl["qualify_p"][b], 1e-12)
        check(f"Table 13 {b} played if qualified", q["played_next"].mean(), ctl["plays_given_q"][b], 1e-12)
        t13.append(f"{g}: {len(x):,} decisions, qualified {x['qualified'].mean():.4f}, played if qualified "
                   f"{q['played_next'].mean():.4f} (of {len(q):,}), weight {x['qualified'].mean() * q['played_next'].mean():.4f}")
    E.add("T13", "; ".join(t13))
    log("  " + "\n  ".join(t13))

    # ---- goaltenders --------------------------------------------------------------------------------------------------
    log("\nGOALTENDERS")
    A = pd.read_csv(OUT / "goalie_age_rows.csv")
    a = A[A["season"] < 2025]
    m = SE.OLS(a["war_minus_fcst"], a[["age_minus27"]], ["age_minus27"], const=True)
    E.add("G_AGE", cells(m, ["age_minus27", "_cons"]) + f"; p {m.pval('age_minus27'):.4f}; N {m.n}")
    log(f"  age term: {E.v['G_AGE']}")
    Q = pd.read_csv(OUT / "goalie_play_rows.csv")
    gp = ["age_minus27_season", "war_fcst", "gp_share_recent"]
    q = Q[(Q["seasons_ahead"] == 0) & (Q["season"] < 2025)]
    m = SE.Logit(q["played"], q[gp], gp)
    E.add("G_PLAY", ", ".join(f"{n} {m.coef(n):.4f}" for n in gp + ["_cons"]) + f"; N {m.n:,}")
    log(f"  chance of playing: {E.v['G_PLAY']}")
    Gl = pd.read_csv(OUT / "price_line_goalies.csv")
    gin = tobit(Gl, "cap_hit", "league_min", [Gl["war_fcst"], Gl["term"]], ["war_fcst", "term"])
    gfr = tobit(Gl, "cap_hit", "league_min", [Gl["war_fcst"]], ["war_fcst"])
    check("goalie price line per win (percent) against the lock x 100", gin.coef("war_fcst"), CN.GOALIE_RATE["beta"] * 100, 1e-5)
    lr, p = SE.lrtest(gfr, gin, 1)
    E.add("G_PRICE", cells(gin, ["war_fcst", "term", "_cons"]) + f"; sigma {gin.sigma:.4f}; N {gin.n}, "
          f"{gin.n_cens} left-censored; term LR chi2(1) = {lr:.2f}")
    log(f"  price line: {E.v['G_PRICE']}")
    return E


# =============================== the do-file, from the codebook ========================================================
def write_do(E):
    """The codebook is the template with every {{KEY}} filled; the do-file is its ```stata blocks, in order."""
    T12 = json.loads(E.v["T12"])
    E.v["T12_TABLE"] = "\n".join(
        ["| Form | Log-likelihood | LR against the adopted line | p | AIC | BIC | Lowest |", "|---|---|---|---|---|---|---|"]
        + [f"| {r['form']} | {r['ll']} | {r['lr']} | {r['p']} | {r['aic']} | {r['bic']} | {r['best']} |" for r in T12])
    text = TEMPLATE.read_text(encoding="utf-8")
    missing = [k for k in re.findall(r"\{\{(\w+)\}\}", text) if k not in E.v]
    assert not missing, f"the codebook names figures that were not computed: {missing}"
    text = re.sub(r"\{\{(\w+)\}\}", lambda m_: E.v[m_.group(1)], text)
    BOOK.write_text(text, encoding="utf-8")
    shutil.copy(BOOK, OUT / "Stata_Karl_Comments.md")
    blocks = [b for b in re.findall(r"```stata\n(.*?)```", text, flags=re.S)
              if not b.startswith("cd ")]                      # the cd placeholder: the header says to cd first
    head = [f"* karl_comments.do -- the commands of Stata_Karl_Comments.md, in order ({SCRIPT_VERSION})",
            "* Put this file and the CSVs in one folder, cd to it, then: do karl_comments.do",
            "* Written in Python, not run in Stata. What each block should print is in the codebook.", ""]
    (OUT / "karl_comments.do").write_text("\n".join(head) + "\n" + "\n".join(b.rstrip() + "\n" for b in blocks),
                                          encoding="utf-8")
    log(f"\n  {BOOK.name}: filled ({len(E.v)} figures); karl_comments.do: {len(blocks)} blocks from it")


def main():
    log(SCRIPT_VERSION)
    OUT.mkdir(exist_ok=True)
    for f in COPIES:
        assert md5(SENT / f) == md5(LIVE / f), f"{f}: the copy sent differs from the live export"
        shutil.copy(SENT / f, OUT / f)
    log(f"  {len(COPIES)} CSVs copied from the folder already sent (each equal to the live export: PASS)")
    if "--build" in sys.argv:
        log("\nBUILD")
        build_contract_seasons()
        build_control()
        build_gv()
    E = expected()
    E.write(OUT / "expected.json")
    write_do(E)
    (OUT / "log.txt").write_text("\n".join(LOG) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
