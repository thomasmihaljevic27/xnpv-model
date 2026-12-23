"""forecast_standard_regressions.py -- do ordinary regressions support the forecast's weights?

WHY (Thomas, 2026-12-23: "Yes, go ahead"). "Valuing Players" defended 50/30/20 and the 65/35 blend by out-of-sample
RMSE, which Karl asked to have taken out ("It is not standard in the economics literature"). This script asks the same
questions with in-sample regressions and tests on the coefficients. TEST ONLY: nothing in 20_CODE changes, no setting is
chosen here, and the settings tested were locked before it was written (MODEL_DIRECTIVES directive 1).

WHAT IT ESTIMATES. One row is a skater in a valuation season t0 in which he played. The outcome is his WAR per 82 games in
t0; each row is weighted by his games in t0 (the weight the forecast's own scoring uses); standard errors are clustered by
player.
  A  The three seasons. Outcome on his WAR per 82 one, two and three seasons before, each a season of 10 or more games
     (players with all three). The three coefficients as shares of their sum are compared with 50/30/20 by a Wald test.
     ASSUMPTION: plain rates; the model also multiplies each weight by the season's games, so A is repeated on players
     with 60 or more games in all three, where the games weighting hardly matters.
  B  The blend. Outcome LESS the aging step the model adds, on his own rate (50/30/20, games-weighted) and his comparable
     players' level (league average mixed in at weight ten), exactly as skater_forecast builds them:
       B1 own rate alone, with an intercept; B2 both, no intercept (the model's form); B3 both, with an intercept.
     Wald test that the coefficients are 0.65 and 0.35.
     R-squared is 1 - SSR/SST around the weighted mean for every column, so B2 can be compared with B1 and B3 (Stata and
     statsmodels print an uncentred R-squared when there is no intercept).
  C  The departed seasons in the aging curve. Mean of actual less forecast WAR per 82, one to five seasons ahead, in
     seasons played, with the departed seasons filled in (the model) and without them, by age at the valuation season.

SAMPLE. Valuation seasons 2010-11 (the first with three WAR seasons before it; WAR starts in 2007-08) to 2021-22, the last
development page (forecast_config.DEV_PAGES). 2022-23 to 2025-26 are reserved and NOT used as valuation seasons. C's
outcomes one to five seasons ahead run to 2024-25, as in the development scoring.
NOTE. The settings were first chosen on the 2015-16 to 2021-22 valuation seasons, which are inside this sample, so this is
support for the settings on the data at hand, not a fresh confirmation.

GUARD. The rebuilt starting level gives the recorded RMSE of 1.1506 on 2015-16 to 2021-22; the script stops otherwise.

HOW TO RUN (repo root; under a minute):
    python 25_TESTS/forecast_standard_regressions.py
Writes 30_OUTPUT/forecast_standard_regressions.csv (every coefficient), forecast_standard_regressions_rows.csv (the rows,
for Stata) and forecast_standard_regressions_log.txt.
"""
import contextlib
import io
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import statsmodels.api as sm

import forecast_config as C

SCRIPT_VERSION = "forecast_standard_regressions.py v1.0 (2026-12-23)"
FIRST_PAGE = C.FIRST_SOURCE_SEASON + 3               # three seasons of WAR before it
PAGES = list(range(FIRST_PAGE, max(C.DEV_PAGES) + 1))
LAST_OUTCOME = 2024                                  # the last season the 2025-26 estimation reads
HS = (0, 1, 2, 3, 4, 5)
RECORDED_START_RMSE = 1.1506
LOG = []
_TABLE = None


def log(s=""):
    print(s)
    LOG.append(str(s))


def _init(table):
    global _TABLE
    _TABLE = table


def page(t0):
    """One valuation season: the pieces of each player's starting level, his forecasts with and without the departed
    seasons, and what he did. Everything is built by production's own functions from seasons before t0."""
    with contextlib.redirect_stdout(io.StringIO()):
        import information_set as ISET
        import model_choices_current as M
        import skater_forecast as SF
        iset = ISET.build(_TABLE, ISET.decision_date_for_page(t0), t0=t0)
        mod = SF.XNPV1().fit(iset.seasons, before=t0)
        a = mod._signed_anchor_frame(iset)
        pa = mod._page_anchors(iset, pd.DataFrame({"career_key": a.index.to_numpy()}))
        own, comps, step, _, _ = M.start_parts(mod, pa)
        base = {h: mod._rate(pa, h) for h in HS}
        keep = mod.curve_
        mod.curve_, mod._paths = M.departure_curve(str(SF.war_age_path()), t0, impute=False), {}
        none = {h: mod._rate(pa, h) for h in HS}
        mod.curve_, mod._paths = keep, {}
    res = _TABLE.groupby(["career_key", "syr"]).agg(GP=("GP", "sum"), y=("WAR_82", "first")).reset_index()
    out = pd.DataFrame({"season": t0, "career_key": pa.index, "position": pa["pos"].to_numpy(),
                        "age": pa["age"].to_numpy(float), "own_rate": own, "comps_level": comps, "aging_step": step})
    for h in HS:
        out[f"fcst_{h}"], out[f"fcst_nodep_{h}"] = base[h], none[h]
        r = res[(res["syr"] == t0 + h) & (res["syr"] <= LAST_OUTCOME)].set_index("career_key")
        out[f"war82_{h}"] = out["career_key"].map(r["y"]).to_numpy(float)
        out[f"gp_{h}"] = out["career_key"].map(r["GP"]).to_numpy(float)
    for lag in (1, 2, 3):
        r = res[(res["syr"] == t0 - lag) & (res["GP"] >= 10)].set_index("career_key")     # 10 games: C.MIN_GP's line
        out[f"war82_lag{lag}"] = out["career_key"].map(r["y"]).to_numpy(float)
        out[f"gp_lag{lag}"] = out["career_key"].map(r["GP"]).to_numpy(float)
    return out


def wls(d, y, xs, const, w):
    X = sm.add_constant(d[xs]) if const else d[xs]
    m = sm.WLS(d[y], X, weights=d[w]).fit(cov_type="cluster",
                                          cov_kwds={"groups": d["career_key"].astype("category").cat.codes})
    yb = np.average(d[y], weights=d[w])
    r2 = 1 - (d[w] * (d[y] - m.fittedvalues) ** 2).sum() / (d[w] * (d[y] - yb) ** 2).sum()
    return m, float(r2)


def report(rows, name, d, y, xs, const=True, w="gp_0", tests=()):
    m, r2 = wls(d, y, xs, const, w)
    log(f"\n{name}\n  {len(d):,} player-seasons, {d.career_key.nunique():,} players, R-squared {r2:.4f}")
    for k in m.params.index:
        log(f"    {k:12s} {m.params[k]:+.4f} ({m.bse[k]:.4f}) [{m.pvalues[k]:.4f}]")
        rows.append({"regression": name, "term": k, "coef": m.params[k], "se": m.bse[k], "p": m.pvalues[k],
                     "n": len(d), "players": d.career_key.nunique(), "r2_centred": r2})
    for label, h0 in tests:
        p = float(m.wald_test(h0, scalar=True).pvalue)
        log(f"    test, {label}: p = {p:.4f}")
        rows.append({"regression": name, "term": f"test: {label}", "p": p, "n": len(d)})
    return m


def main():
    log(SCRIPT_VERSION)
    assert not set(PAGES) & set(C.CONFIRMATORY_PAGES), "a reserved valuation season is in the sample"
    import player_season_table as PST
    with contextlib.redirect_stdout(io.StringIO()):
        bd, _ = PST.birthdate_source()               # written once here, before the workers start
        table = PST.build(birthdate_csv=bd, verbose=False)
    with ProcessPoolExecutor(max_workers=6, initializer=_init, initargs=(table,)) as ex:
        D = pd.concat(list(ex.map(page, PAGES)), ignore_index=True)
    C.record_inspection("forecast_standard_regressions.py", "forecast page", PAGES,
                        "in-sample regressions on the locked forecast weights (Thomas 2026-12-23)")
    log(f"valuation seasons {PAGES[0]}-{PAGES[-1]}, {len(D):,} player-pages")

    g = D[D.season.isin(C.DEV_PAGES) & D.war82_0.notna() & D.fcst_0.notna()]
    got = float(np.sqrt((g.gp_0 * (g.war82_0 - g.fcst_0) ** 2).sum() / g.gp_0.sum()))
    log(f"guard: starting level RMSE on the development pages {got:.4f} (recorded {RECORDED_START_RMSE})")
    if round(got, 4) != RECORDED_START_RMSE:
        raise SystemExit("GUARD FAILED: the rebuilt starting level is not the recorded model")

    rows, d = [], D[D.war82_0.notna()].copy()
    lags = ["war82_lag1", "war82_lag2", "war82_lag3"]
    same = [("shares are 50/30/20", "0.3*war82_lag1 - 0.5*war82_lag2 = 0, 0.2*war82_lag2 - 0.3*war82_lag3 = 0")]
    for name, s in (("A. Three seasons, each 10 or more games", d.dropna(subset=lags)),
                    ("A. Three seasons, each 60 or more games",
                     d[(d.gp_lag1 >= 60) & (d.gp_lag2 >= 60) & (d.gp_lag3 >= 60)])):
        m = report(rows, name, s, "war82_0", lags, tests=same)
        sh = m.params[lags] / m.params[lags].sum()
        log("    shares: " + " / ".join(f"{100 * v:.1f}%" for v in sh))
        rows += [{"regression": name, "term": f"share: {k}", "coef": v, "n": len(s)} for k, v in sh.items()]

    s = d.dropna(subset=["own_rate", "comps_level", "aging_step"]).copy()
    s["war82_less_aging"] = s.war82_0 - s.aging_step
    locked = [("own 0.65, comparable players 0.35", "own_rate = 0.65, comps_level = 0.35")]
    report(rows, "B1. Own rate alone", s, "war82_less_aging", ["own_rate"])
    report(rows, "B2. Own rate and comparable players, no intercept (the model's form)", s, "war82_less_aging",
           ["own_rate", "comps_level"], const=False, tests=locked)
    report(rows, "B3. Own rate and comparable players, with an intercept", s, "war82_less_aging",
           ["own_rate", "comps_level"], tests=locked)

    log("\nC. Mean of actual less forecast WAR per 82, one to five seasons ahead, seasons played (positive: forecast too low)")
    L = [pd.DataFrame({"career_key": q.career_key, "age": q.age, "w": q[f"gp_{h}"],
                       "with": q[f"war82_{h}"] - q[f"fcst_{h}"], "without": q[f"war82_{h}"] - q[f"fcst_nodep_{h}"]})
         for h in HS[1:] for q in [D[D[f"war82_{h}"].notna() & D[f"fcst_{h}"].notna()]]]
    E = pd.concat(L, ignore_index=True)
    E["one"] = 1.0
    for lab, q in (("all ages", E), ("under 28", E[E.age < 28]), ("28 to 32", E[(E.age >= 28) & (E.age < 33)]),
                   ("33 and over", E[E.age >= 33])):
        parts = []
        for c in ("with", "without"):
            m, _ = wls(q, c, ["one"], False, "w")
            parts.append(f"{c} departures {m.params.iloc[0]:+.3f} ({m.bse.iloc[0]:.3f}) [{m.pvalues.iloc[0]:.3f}]")
            rows.append({"regression": f"C. Mean error, {lab}", "term": f"{c} departures", "coef": m.params.iloc[0],
                         "se": m.bse.iloc[0], "p": m.pvalues.iloc[0], "n": len(q), "players": q.career_key.nunique()})
        log(f"  {lab:12s} {len(q):6,} player-seasons: " + "; ".join(parts))

    pd.DataFrame(rows).to_csv(C.out_path("forecast_standard_regressions.csv"), index=False)
    D.to_csv(C.out_path("forecast_standard_regressions_rows.csv"), index=False)
    p = C.out_path("forecast_standard_regressions_log.txt")
    p.write_text("\n".join(LOG) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
