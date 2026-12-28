"""goalie_standard_regressions.py v1.0 (2026-12-28) -- the goaltender choices under standard in-sample tests. Report only; changes nothing.

WHY. Karl on the goaltender section: "Scrap this approach and use standard econometric approaches" (the pull chosen by cross-validation) and
"Show the regression result" for the age term, the chance of playing and the market value regression.
DOES, on the live goaltender forecaster (contract_npv's, through goalie_value_engine._projector):
  1. season WAR on trailing WAR (goaltender-seasons of 20+ games with a trailing value: the rows the pull was chosen on), least squares,
     errors clustered by goaltender; Wald tests of the model's weight (0.40) and of weight and intercept together (0.40; 0.60 x the league average).
  2. the same with age, then age squared; and the model's own age term (forecast error on age).
  3. the market value regression (Tobit, clustered) on the locked 333 contracts: length alone added; the forecast with the age term instead; age beside it.
GUARD: 3's adopted form equals contract_npv.GOALIE_RATE. (The chance of playing is printed from play_models with statsmodels' errors, clustered.)
RUN (repo root): OUTPUT_DIR=<...>/30_OUTPUT/_model_2026-12-28 python 25_TESTS/goalie_standard_regressions.py   (about a minute)
"""
import contextlib, io, os, sys, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE")); warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
with contextlib.redirect_stdout(io.StringIO()):
    import goalie_value_engine as GVE, xnpv1_price_line as XPL, contract_source as CS, forecast_config as FC
    from skater_forward_projection import league_min_path
    CN, GP, nn = GVE._projector()
print("goalie_standard_regressions.py v1.0 (2026-12-28) reads", os.environ["OUTPUT_DIR"])
src = (Path(__file__).parent / "player_pricing_figures.py").read_text(encoding="utf-8"); exec(src[src.index("def tobit("):src.index("cell = lambda")])
rows = []
for (n, y) in GP.lut.index:
    if GP._gp(n, y) < GP.AGE_MIN_GP: continue
    tr, a = GP._trail(n, y), GP.age(n, y)
    if pd.isna(tr): continue
    rows.append((n, int(y), float(GP._get(n, y)), float(tr), np.nan if a is None else a - FC.AGE_CENTRE))
d = pd.DataFrame(rows, columns=["g", "y", "war", "tr", "age"]).dropna(subset=["war"]); avg = CN.GOALIE_LEAGUE_AVG
def ols(y, X, g): return sm.OLS(y, sm.add_constant(X)).fit(cov_type="cluster", cov_kwds=dict(groups=pd.factorize(g)[0]), use_t=False)
def show(m, names): print("     " + "  ".join(f"{n} {b:+.3f} ({s:.3f}) p {p:.3g}" for n, b, s, p in zip(["const"] + names, m.params, m.bse, m.pvalues)), f" n {int(m.nobs)} R2 {m.rsquared:.3f} AIC {m.aic:.1f} BIC {m.bic:.1f}")
print(f"\n1. season WAR on trailing WAR; {len(d)} goaltender-seasons, {d.g.nunique()} goaltenders, {d.y.min()}-{d.y.max()}; the league average the model uses {avg}")
for lab, e in (("all", d), ("before 2018-19", d[d.y < 2018]), ("before 2017-18", d[d.y < 2017])):
    m = ols(e.war.to_numpy(), e[["tr"]].to_numpy(), e.g); print("  ", lab); show(m, ["trailing"])
    w1 = m.wald_test(np.array([[0, 1.]]), use_f=False) if False else (m.params[1] - .4) / m.bse[1]
    v = m.params - np.array([.6 * avg, .4]); J = float(v @ np.linalg.solve(m.cov_params(), v))
    print(f"      weight = 0.40: p {2 * stats.norm.sf(abs(w1)):.3f}; weight 0.40 and intercept {.6 * avg:.3f} together: p {stats.chi2.sf(J, 2):.3f}")
e = d.dropna(subset=["age"]); print("\n2. with age")
for nm, c in (("trailing", ["tr"]), ("+ age", ["tr", "age"]), ("+ age squared", ["tr", "age", "age2"])):
    e = e.assign(age2=e.age ** 2); print("  ", nm); show(ols(e.war.to_numpy(), e[c].to_numpy(), e.g), c)
print("   the model's age term: forecast error on age"); show(ols((e.war - .4 * e.tr - .6 * avg).to_numpy(), e[["age"]].to_numpy(), e.g), ["age"])
raw = pd.read_excel(GVE.F_CONTRACT_XLSX); raw["start_yr"] = CS.contract_terms(raw)["first_yr"]
k = raw[(raw.position == "Goaltender") & (raw.contract_level == "standard_level") & raw.start_yr.between(2015, 2025)].copy()
k["g"] = CS.war_full_name(k, k.first_name.astype(str) + " " + k.last_name.astype(str)).map(nn); k["cap"] = k.start_yr.map(lambda y: GVE.ceiling_for(int(y))[0])
k["cp"], k["fl"] = k.aav / k.cap, k.start_yr.map(league_min_path) / k.cap; k["bd"] = pd.to_datetime(k.birthdate, errors="coerce"); k["length"] = pd.to_numeric(k.length, errors="coerce"); X = []
for r in k.assign(signed=pd.to_datetime(k.signing_date, errors="coerce")).itertuples():
    pg, ok = XPL.signing_page(r.signed); h = None if pg is None else int(r.start_yr) - int(pg)
    if not ok or h is None or h < 0: X.append((np.nan,) * 3); continue
    a0 = None if pd.isna(r.bd) else int(pg) - r.bd.year - ((9, 15) < (r.bd.month, r.bd.day)); f, s = GP.forecast(r.g, int(pg), h, a0)
    X.append((np.nan,) * 3 if f is None or s == "stale_anchor" else (GP.shrunk_projection(r.g, int(pg))[0], f[h][1], np.nan if a0 is None else a0 + h - FC.AGE_CENTRE))
k[["x", "xa", "age"]] = X; k = k[np.isfinite(k.x) & k.cp.notna() & k.length.notna()]; print(f"\n3. market value regression, % of the cap: {len(k)} contracts, {k.g.nunique()} goaltenders, {int((k.cp <= k.fl + 1e-12).sum())} at the minimum, ages known {int(k.age.notna().sum())}")
def tb(c, z=k): return tobit(z.cp, z.fl, np.column_stack([z[q] for q in c]), z.g)
def st(nm, c, f, b): print(f"   {nm:<34} " + "  ".join(f"{n} {f['b'][j]:+.3f} ({f['V'][j, j] ** .5:.3f}) p {2 * stats.norm.sf(abs(f['b'][j]) / f['V'][j, j] ** .5):.3g}" for j, n in enumerate(["const"] + c)) + f"  sigma {f['sigma']:.3f}  AIC {f['aic'] - b['aic']:+.1f}  BIC {f['bic'] - b['bic']:+.1f}")
b = tb(["x", "length"]); gap = max(abs(b["b"][0] / 100 - CN.GOALIE_RATE["alpha"]), abs(b["b"][1] / 100 - CN.GOALIE_RATE["beta"]), abs(b["b"][2] / 100 - CN.GOALIE_RATE["gamma_term"])); print(f"   guard, the lock: largest gap {gap:.1e}"); assert gap < 1e-5
st("record alone", ["x"], tb(["x"]), b); st("record and length (adopted)", ["x", "length"], b, b); z = k[k.age.notna()]; bz = tb(["x", "length"], z); print(f"   on the {len(z)} with an age:"); st("record and length", ["x", "length"], bz, bz); st("forecast with age term, length", ["xa", "length"], tb(["xa", "length"], z), bz); st("record, length and age", ["x", "length", "age"], tb(["x", "length", "age"], z), bz)
print("\n4. chance of playing, valuation season, page 2025"); m = GP.play_models(2025); print("  ", {h: np.round(c, 3).tolist() + [round(q, 3)] for h, (c, q) in list(m.items())[:6]})
