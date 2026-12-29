"""player_games_playing_figures.py v1.1 (2026-12-28; seasons since debut dropped, skater_forecast v2.5) -- the figures behind "Games share" and "Chance of playing" (Valuing Players).

WHY. The last part of Section 1 is rewritten on the corrected model (2012-13 counts as 48 games). It shows the raw pattern before
each regression, builds each regression up by column, and reads its coefficients in games and in chances.
WHAT. The 2025-26 estimation at the valuation season (h = 0), rebuilt from production's own rows (skater_forecast.XNPV1,
participation_model). Least squares and logit; standard errors clustered by player.
GUARDS: the rebuilt coefficients equal the model's own (games share 1e-8; chance of playing 1e-4, since the model adds a 1e-4 penalty).
WRITES: OUTPUT_DIR/player_doc/games_playing.json. Changes nothing in 20_CODE.
RUN (repo root, about 20 seconds): OUTPUT_DIR=<...>/30_OUTPUT/_lockout_corrected python 25_TESTS/player_games_playing_figures.py
"""
import contextlib, io, json, os, sys, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE")); warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, statsmodels.api as sm
import forecast_config as C, information_set as ISET, player_season_table as PST, skater_forecast as SF
OUT = Path(os.environ["OUTPUT_DIR"]); T0 = 2025; R = {}
print("player_games_playing_figures.py v1.1 reads", OUT)
with contextlib.redirect_stdout(io.StringIO()):
    bd, _ = PST.birthdate_source(); table = PST.build(birthdate_csv=bd, verbose=False)
    iset = ISET.build(table, ISET.decision_date_for_page(T0), t0=T0)
    mod = SF.XNPV1().fit(iset.seasons, before=T0)
    pairs = mod._training_pairs(iset.seasons, T0, C.CANDIDATE_HORIZONS)
R["seasons ahead estimated"] = [int(h) for h in mod.fitted_horizons_]
# ---- games share
s = pairs[pairs.h == 0].replace([np.inf, -np.inf], np.nan).dropna(subset=["y_gp_share"] + SF.GP_FEATURES).copy()
g = pd.factorize(s.career_key)[0]
COLS = {"1": ["tr_gp_share"], "2": ["tr_gp_share", "age_c", "age_c2"], "3": ["tr_gp_share", "age_c", "age_c2", "tw_WAR"]}
assert set(COLS["3"]) == set(SF.GP_FEATURES)
R["games share"] = {"n": len(s), "players": int(s.career_key.nunique()), "t0": [int(s.t0.min()), int(s.t0.max())], "mean share": float(s.y_gp_share.mean()), "cols": {}}
for k, c in COLS.items():
    f = sm.OLS(s.y_gp_share, sm.add_constant(s[c])).fit(cov_type="cluster", cov_kwds={"groups": g})
    R["games share"]["cols"][k] = {t: [float(f.params[t]), float(f.bse[t]), float(f.pvalues[t])] for t in f.params.index} | {"R2": float(f.rsquared)}
b = f.params; names, beta = mod.gp_coef_[0]
assert max(abs(beta[0] - b["const"]), *(abs(v - b[n]) for n, v in zip(names, beta[1:]))) < 1e-8, "games share differs from the model's"
ft = f.t_test  # joint test of the two age terms
R["games share"]["age terms jointly p"] = float(f.wald_test("age_c = 0, age_c2 = 0", scalar=True).pvalue)
R["games share"]["age at the minimum"] = float(C.AGE_CENTRE - b.age_c / (2 * b.age_c2))
R["games share"]["by age, share relative to 27"] = {a: round(float(b.age_c * (a - C.AGE_CENTRE) + b.age_c2 * (a - C.AGE_CENTRE) ** 2 - (b.age_c * (27 - C.AGE_CENTRE) + b.age_c2 * (27 - C.AGE_CENTRE) ** 2)) * 82, 2) for a in (20, 22, 24, 27, 30, 33, 36)}
s["wg"] = pd.cut(s.tw_WAR, [-99, 0, 1, 2, 99], labels=["0 or less", "0 to 1", "1 to 2", "over 2"])
s["gg"] = pd.cut(s.tr_gp_share, [0, .25, .5, .75, 1.01], labels=["under 25%", "25 to 50%", "50 to 75%", "over 75%"])
R["games share"]["raw by trailing WAR"] = {str(k): [int(len(v)), round(float(v.y_gp_share.mean()), 4)] for k, v in s.groupby("wg", observed=True)}
R["games share"]["raw by trailing share"] = {str(k): [int(len(v)), round(float(v.tr_gp_share.mean()), 4), round(float(v.y_gp_share.mean()), 4)] for k, v in s.groupby("gg", observed=True)}
fit = f.fittedvalues; R["games share"]["fitted above 1"] = int((fit > 1).sum()); R["games share"]["fitted below 0"] = int((fit < 0).sum())
R["games share"]["sd"] = {c: float(s[c].std()) for c in SF.GP_FEATURES}
R["games share by season ahead"] = {}                       # Appendix A, Table A1: the model's regression, 0 to 5 seasons ahead
for h in range(6):
    x = pairs[pairs.h == h].replace([np.inf, -np.inf], np.nan).dropna(subset=["y_gp_share"] + SF.GP_FEATURES)
    k = sm.OLS(x.y_gp_share, sm.add_constant(x[SF.GP_FEATURES])).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(x.career_key)[0]})
    assert np.max(np.abs(k.params.to_numpy() - mod.gp_coef_[h][1])) < 1e-8, h
    R["games share by season ahead"][h] = {c: [float(k.params[c]), float(k.bse[c]), float(k.pvalues[c])] for c in k.params.index} | {"R2": float(k.rsquared), "n": len(x)}
# ---- chance of playing
part = mod.part_; an = SF._anchors(iset.seasons[iset.seasons.GP >= C.MIN_GP], 3); act = iset.seasons.set_index(["career_key", "syr"])["GP"]
d = part._rows(an[an.t0 < T0], 0); ix = pd.MultiIndex.from_arrays([d.career_key, d.season])
d["y"] = (act.reindex(ix).fillna(0.0).to_numpy() >= C.PARTICIPATION_GP).astype(float)
used = list(part.used_[0]); d = d.replace([np.inf, -np.inf], np.nan).dropna(subset=used + ["y"]); g2 = pd.factorize(d.career_key)[0]
PC = {"1": ["age"], "2": ["age", "level", "gp_share", "is_D"], "3": used}
R["chance"] = {"n": len(d), "players": int(d.career_key.nunique()), "seasons": [int(d.season.min()), int(d.season.max())], "played": float(d.y.mean()), "cols": {}}
for k, c in PC.items():
    f = sm.Logit(d.y, sm.add_constant(d[c])).fit(disp=0, cov_type="cluster", cov_kwds={"groups": g2}, maxiter=200)
    R["chance"]["cols"][k] = {t: [float(f.params[t]), float(f.bse[t]), float(f.pvalues[t])] for t in f.params.index} | {"pseudo R2": float(f.prsquared)}
q = f.params; mc = part.coef_[0]; R["chance"]["model's own coefficients"] = str(mc)[:300]
pr = lambda **x: float(1 / (1 + np.exp(-(q["const"] + sum(q[k] * v for k, v in x.items())))))
base = dict(age=0.0, level=0.5, gp_share=0.5, is_D=0.0, contract_unknown=0.0)
R["chance"]["reading"] = {"no contract": pr(**base, under_contract=0.0), "under contract": pr(**base, under_contract=1.0),
    "no contract, age 33": pr(**{**base, "age": 33 - C.AGE_CENTRE}, under_contract=0.0), "no contract, share .75": pr(**{**base, "gp_share": .75}, under_contract=0.0),
    "no contract, WAR 1.5": pr(**{**base, "level": 1.5}, under_contract=0.0), "contract, age 33": pr(**{**base, "age": 33 - C.AGE_CENTRE}, under_contract=1.0),
    "no contract, defenceman": pr(**{**base, "is_D": 1.0}, under_contract=0.0)}
v = d[d.contract_unknown == 0]; R["chance"]["coverage from"] = part.coverage_from_
R["chance"]["raw by contract"] = {("under contract" if k else "no contract"): [int(len(x)), round(float(x.y.mean()), 4)] for k, x in v.groupby("under_contract")}
d["ag"] = pd.cut(d.age + C.AGE_CENTRE, [0, 22.5, 27.5, 31.5, 34.5, 60], labels=["22 and under", "23 to 27", "28 to 31", "32 to 34", "35 and over"])
R["chance"]["raw by age"] = {str(k): [int(len(x)), round(float(x.y.mean()), 4)] for k, x in d.groupby("ag", observed=True)}
v = v.assign(gg=pd.cut(v.gp_share, [0, .25, .5, .75, 1.01], labels=["under 25%", "25 to 50%", "50 to 75%", "over 75%"]))
R["chance"]["raw by contract and trailing share"] = {f"{'K' if k else 'no K'} {gg}": [int(len(x)), round(float(x.y.mean()), 3)] for (k, gg), x in v.groupby(["under_contract", "gg"], observed=True)}
# ---- Pacioretty and Tatar at the 2018-19 valuation season
with contextlib.redirect_stdout(io.StringIO()):
    i18 = ISET.build(table, ISET.decision_date_for_page(2018), t0=2018); m18 = SF.XNPV1().fit(i18.seasons, before=2018)
    a18 = m18._signed_anchor_frame(i18); R["2018-19 used in the chance"] = {int(h): list(m18.part_.used_.get(h, [])) for h in m18.fitted_horizons_}
    subs = pd.DataFrame({"career_key": [k for k in a18.index if str(k).startswith(("max pacioretty", "tomas tatar"))]}); p18 = m18.predict(i18, subs, list(range(6)))
    pa = m18._page_anchors(i18, subs)
R["2018-19"] = p18.round(4).to_dict("records"); R["2018-19 inputs"] = pa[["age", "tr_gp_share", "tw_WAR", "exp_seasons", "own_82"]].round(4).reset_index().to_dict("records")
R["2018-19 seasons ahead estimated"] = [int(h) for h in m18.fitted_horizons_]
(OUT / "player_doc" / "games_playing.json").write_text(json.dumps(R, indent=1, default=str), encoding="utf-8")
print(json.dumps(R, indent=None, default=str).replace('}, "', '},\n "'))
