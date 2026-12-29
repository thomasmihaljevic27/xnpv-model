"""Every figure in the Goaltenders section of "Valuing Players", from the live goaltender code (contract_npv.GoalieProjector).

Read-only. 2026-12-29: the section's earlier figures predate the lockout correction of 2026-12-23 (they used a 65% pull and the
2026-10-21 market value lock). Run with OUTPUT_DIR on the current model's folder:  30_OUTPUT/_model_2026-12-29
Parts: persistence; the forecast's regressions (standard errors clustered by goaltender); age; chance of playing; market value
(left-censored, clustered); qualifying shares.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "20_CODE"))
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

import goalie_value_engine as GVE
import contract_npv as CN
import contract_source as CS
import forecast_config as FC
import xnpv1_price_line as XPL
from skater_forward_projection import league_min_path


_, GP, nn = GVE._projector()
L, A = CN.LAMBDA_G, CN.GOALIE_LEAGUE_AVG
print(f"pull: keeps {1 - L:.2f} of the record, league average {A:.3f}; intercept implied {L * A:.4f}; age centre {FC.AGE_CENTRE}")

# ---- persistence: seasons of 20+ games
g = {(n, y): GP._get(n, y) for (n, y) in GP.lut.index if GP._gp(n, y) >= 20}
pairs = pd.DataFrame([(n, w, g[(n, y + 1)]) for (n, y), w in g.items() if (n, y + 1) in g], columns=["n", "a", "b"])
tr = pd.DataFrame([(n, y, GP._trail(n, y), w) for (n, y), w in g.items()], columns=["n", "y", "t", "w"]).dropna()
print(f"persistence: season to next r={np.corrcoef(pairs.a, pairs.b)[0, 1]:.3f} ({len(pairs)} pairs, {pairs.n.nunique()} goaltenders); "
      f"50/30/20 to next r={np.corrcoef(tr.t, tr.w)[0, 1]:.3f} ({len(tr)})")


def ols(y, X, who):
    return sm.OLS(y, sm.add_constant(X)).fit(cov_type="cluster", cov_kwds={"groups": who})


def show(f, names, label):
    print(f"  {label}: n={int(f.nobs)} R2={f.rsquared:.3f}  " + "; ".join(f"{n} {b:.4f} ({s:.4f}) [{p:.3f}]" for n, b, s, p in zip(names, f.params, f.bse, f.pvalues)))


# ---- the forecast's regressions, seasons before 2025-26 (the estimation the 2025-26 valuation uses)
rows = []
for (n, y), w in g.items():
    a, t = GP.age(n, y), GP._trail(n, y)
    l = [GP._get(n, y - k) for k in (1, 2, 3)]
    if y < 2025 and a is not None and pd.notna(t):
        rows.append((n, y, w, t, l[0], l[1], l[2], a - FC.AGE_CENTRE))
R = pd.DataFrame(rows, columns=["n", "y", "w", "t", "l1", "l2", "l3", "age"])
print("forecast regressions (seasons of 20+ games before 2025-26):")
d3 = R.dropna(subset=["l1", "l2", "l3"])
f1 = ols(d3.w, d3[["l1", "l2", "l3"]], d3.n); show(f1, ["const", "t-1", "t-2", "t-3"], "(1) three seasons")
s = f1.params[1:].sum(); print("     shares of the three:", (f1.params[1:] / s).round(3).tolist(), "p of 50/30/20 shape:",
                              round(float(f1.f_test("0.3*l1 = 0.5*l2, 0.2*l2 = 0.3*l3").pvalue), 3))
f2 = ols(R.w, R[["t"]], R.n); show(f2, ["const", "average"], "(2) average alone")
print(f"     test of the model's weights (slope {1 - L:.2f}, intercept {L * A:.3f}): p={float(f2.f_test(f'const = {L * A}, t = {1 - L}').pvalue):.3f}")
f3 = ols(R.w, R[["t", "age"]], R.n); show(f3, ["const", "average", "age"], "(3) average and age")
print(f"     test of 0.40/{L * A:.3f}: p={float(f3.f_test(f'const = {L * A}, t = {1 - L}').pvalue):.3f}")
f4 = ols(R.w, R.assign(age2=R.age ** 2)[["t", "age", "age2"]], R.n); show(f4, ["const", "average", "age", "age2"], "(4) with age squared")
c0, c1, n = GP.age_coef(2025)
resid = R.w - ((1 - L) * R.t + L * A)
fa = ols(resid, R[["age"]], R.n); show(fa, ["const", "age"], f"model's age term (engine: c0={c0:.4f} c1={c1:.4f} n={n})")
assert abs(fa.params.iloc[1] - c1) < 1e-8 and int(fa.nobs) == n, "GUARD: these are not the rows the engine's age term is fitted on"

# ---- chance of playing, 2025-26 estimation: the engine's rows, rebuilt
by = {}
for (nm, y) in GP.lut.index:
    by.setdefault(int(y), []).append(nm)


def play_rows(t0):
    out = []
    for tp in range(GP.PLAY_FIRST_PAGE, t0):
        for nm in by.get(tp - 1, []):
            t, a = GP._trail(nm, tp), GP.age(nm, tp - 1)
            if pd.isna(t) or a is None:
                continue
            pw, gs = (1 - L) * t + L * A, GP.games_share(nm, tp - 1)
            for h in range(0, t0 - tp):
                out.append((nm, h, a + 1 + h - FC.AGE_CENTRE, pw, gs, float(GP._gp(nm, tp + h) >= FC.PARTICIPATION_GP)))
    return pd.DataFrame(out, columns=["n", "h", "age", "pw", "gs", "y"])


P = play_rows(2025)
engine = GP.play_models(2025)
print(f"chance of playing, 2025-26 estimation (seasons ahead fitted: 0-{max(engine)}):")
for h in range(6):
    x = P[P.h == h]
    m = sm.Logit(x.y, sm.add_constant(x[["age", "pw", "gs"]])).fit(disp=0, cov_type="cluster", cov_kwds={"groups": x.n})
    assert np.allclose(m.params.values, engine[h][0], atol=1e-5), "GUARD: not the engine's regression"
    x2 = x.assign(age2=x.age ** 2)
    m2 = sm.Logit(x2.y, sm.add_constant(x2[["age", "age2", "pw", "gs"]])).fit(disp=0, cov_type="cluster", cov_kwds={"groups": x2.n})
    print(f"  h={h}: n={int(m.nobs)} pseudoR2={m.prsquared:.3f} " + "; ".join(f"{k} {m.params[k]:.4f} ({m.bse[k]:.4f}) [{m.pvalues[k]:.3f}]" for k in m.params.index)
          + f" | age squared p={m2.pvalues['age2']:.3f}")
cal = {0: [], 5: []}
for t0 in range(2015, 2022):
    mod = GP.play_models(t0)
    for nm in by.get(t0 - 1, []):
        t, a = GP._trail(nm, t0), GP.age(nm, t0 - 1)
        if pd.isna(t) or a is None:
            continue
        for h in (0, 5):
            if t0 + h > 2025 or h not in mod:
                continue
            c = mod[h][0]
            p = 1 / (1 + np.exp(-(c[0] + c[1] * (a + 1 + h - FC.AGE_CENTRE) + c[2] * ((1 - L) * t + L * A) + c[3] * GP.games_share(nm, t0 - 1))))
            cal[h].append((p, float(GP._gp(nm, t0 + h) >= FC.PARTICIPATION_GP)))
for h, v in cal.items():
    v = np.array(v)
    print(f"  valuation seasons 2015-16 to 2021-22, {h} seasons ahead: forecast {v[:, 0].mean():.3f}, played {v[:, 1].mean():.3f} (n={len(v)})")

# ---- market value: the sample, then the left-censored regression with standard errors clustered by goaltender
raw = pd.read_excel(GVE.F_CONTRACT_XLSX)
raw["start_yr"] = CS.contract_terms(raw)["first_yr"]
d = raw[(raw["position"] == "Goaltender") & (raw["contract_level"] == "standard_level") & raw["start_yr"].between(2015, 2025)].copy()
print(f"market value sample: standard-level goaltender contracts starting 2015-16 to 2025-26: {len(d)}")
d["nname"] = CS.war_full_name(d, d["first_name"].astype(str) + " " + d["last_name"].astype(str)).map(nn)
cap = d["start_yr"].map(lambda y: GVE.ceiling_for(int(y))[0])
d["y"], d["lo"] = d["aav"] / cap, d["start_yr"].map(league_min_path) / cap
d["signed"] = pd.to_datetime(d["signing_date"], errors="coerce")
d["bd"] = pd.to_datetime(d["birthdate"], errors="coerce")
d["T"] = pd.to_numeric(d["length"], errors="coerce")
x, adj, why = [], [], []
for r in d.itertuples():
    page, ok = XPL.signing_page(r.signed)
    h = None if page is None else int(r.start_yr) - int(page)
    xi = ai = np.nan
    if not ok or h is None or h < 0:
        why.append("no signing page")
    else:
        a0 = None if pd.isna(r.bd) else int(page) - r.bd.year - ((9, 15) < (r.bd.month, r.bd.day))
        fc, src = GP.forecast(r.nname, int(page), h, a0)
        if fc is None:
            why.append("no forecast at the signing")
        elif src == "stale_anchor":
            why.append("no season in the year before the signing")
        else:
            why.append("")
            xi = GP.shrunk_projection(r.nname, int(page))[0]
            ai = fc[h][1] - xi                                  # the age term at the contract's first season
    x.append(xi); adj.append(ai)
d["x"], d["adj"] = x, adj
print("  left out:", pd.Series([w for w in why if w]).value_counts().to_dict())
d = d[np.isfinite(d["x"]) & d["y"].notna() & d["T"].notna()].reset_index(drop=True)
print(f"  estimation sample: {len(d)} contracts, {d.nname.nunique()} goaltenders, {int((d.y <= d.lo + 1e-12).sum())} at the minimum")


def tobit(cols):
    X = d[cols].to_numpy(float); y, lo = d.y.to_numpy(), d.lo.to_numpy(); c = y <= lo + 1e-12
    f = XPL.fit_censored(y, X, lo); assert f["converged"]
    Z = np.column_stack([np.ones(len(y)), X]); p = np.append(f["coef"] * 100, np.log(f["sigma"] * 100)); k = len(p)

    def ll(p):
        m, s = Z @ p[:-1], np.exp(p[-1])
        return np.where(c, stats.norm.logcdf((100 * lo - m) / s), stats.norm.logpdf((100 * y - m) / s) - np.log(s))
    e = np.diag(np.maximum(np.abs(p) * 1e-4, 1e-5)); h_ = np.diag(e)
    sc = np.column_stack([(ll(p + e[j]) - ll(p - e[j])) / (2 * h_[j]) for j in range(k)])
    H = np.array([[(ll(p + e[i] + e[j]).sum() - ll(p + e[i] - e[j]).sum() - ll(p - e[i] + e[j]).sum() + ll(p - e[i] - e[j]).sum())
                   / (4 * h_[i] * h_[j]) for j in range(k)] for i in range(k)])
    G = pd.DataFrame(sc).groupby(d.nname.to_numpy()).sum().to_numpy(); m = len(G); B = np.linalg.inv(-H)
    V = B @ (G.T @ G) @ B * m / (m - 1)
    b, se = p[:-1], np.sqrt(np.diag(V))[:-1]
    mu = Z @ b / 100; s = f["sigma"]
    z = (lo - mu) / s
    ey = lo * stats.norm.cdf(z) + mu * stats.norm.sf(z) + s * stats.norm.pdf(z)
    r2 = np.corrcoef(y, ey)[0, 1] ** 2      # as Table 6: squared correlation with the predicted cap hit
    print(f"  {cols}: R2={r2:.3f} " + "; ".join(f"{n} {bb / 100:.5f} ({ss / 100:.5f}) [{2 * stats.norm.sf(abs(bb / ss)):.3f}]"
                                            for n, bb, ss in zip(["const"] + cols, b, se)))
    return f


m = tobit(["x", "T"])
assert np.allclose(m["coef"], [CN.GOALIE_RATE[k] for k in ("alpha", "beta", "gamma_term")], atol=1e-8), "GUARD: not the locked regression"
tobit(["x"]); tobit(["x", "adj", "T"])

# ---- qualifying shares
eng = CN.NPVEngine()
print(f"control seasons: qualified {eng.g_qualify_p:.4f}, played if qualified {eng.g_plays_given_q:.4f}, weight {eng.g_control_weight:.4f}, "
      f"decisions {eng.g_control_n}")
last = eng.gp_spine.sort_values("season_start").groupby("contract_id").tail(1)
el = last[last["season_start"].between(2018, 2024) & last["pp_expiry"].isin(["RFA", "UFA no QO"])].copy()
el = el[[GP._gp(n, int(s)) >= 1 for n, s in zip(el.nname, el.season_start)]]
el["pw"] = [np.nan if pd.isna(GP._trail(n, int(s) + 1)) else (1 - L) * GP._trail(n, int(s) + 1) + L * A for n, s in zip(el.nname, el.season_start)]
el["grp"] = pd.cut(el.pw, [-99, 1.5, 2.0, 2.5, 99], labels=["below 1.5", "1.5-2", "2-2.5", "2.5+"])
el["q"] = el.pp_expiry == "RFA"
ct = pd.crosstab(el.grp, el.q)
print(ct.to_string(), "\n", f"chi-squared p={stats.chi2_contingency(ct)[1]:.3f} on {int(ct.values.sum())} decisions")

# ---- skaters, the same two correlations, for the comparison (seasons of 20+ games, the forecast's season table)
t = eng.sp.forecaster.table.groupby(["career_key", "syr"], as_index=False)[["WAR", "GP"]].sum()
allw = {(k, int(y)): w for k, y, w in t[["career_key", "syr", "WAR"]].itertuples(index=False)}
sk = {(k, int(y)): w for k, y, w, gp in t[["career_key", "syr", "WAR", "GP"]].itertuples(index=False) if gp >= 20}
a = np.array([(w, sk[(k, y + 1)]) for (k, y), w in sk.items() if (k, y + 1) in sk])
b = []
for (k, y), w in sk.items():
    l = [allw.get((k, y - j)) for j in (1, 2, 3)]
    if l[0] is None:
        continue
    tw = (0.5 * l[0] + 0.3 * l[1] + 0.2 * l[2]) if l[1] is not None and l[2] is not None else (0.625 * l[0] + 0.375 * l[1]) if l[1] is not None else l[0]
    b.append((tw, w))
b = np.array(b)
print(f"skaters persistence: season to next r={np.corrcoef(a[:, 0], a[:, 1])[0, 1]:.3f} ({len(a)} pairs); 50/30/20 to next r={np.corrcoef(b[:, 0], b[:, 1])[0, 1]:.3f} ({len(b)})")

# ---- counts and worked values the text quotes
print(f"forecast regression: {R.n.nunique()} goaltenders, seasons {R.y.min()} to {R.y.max()}; chance of playing h=0: {P[P.h == 0].n.nunique()} goaltenders, share played {P[P.h == 0].y.mean():.3f}; data seasons {GP.lut.index.get_level_values(1).min()} to {GP.lut.index.get_level_values(1).max()}")
model = lambda t, a: (1 - L) * t + L * A + c0 + c1 * (a - FC.AGE_CENTRE)
for a in (22, 27, 36):
    t = R.t.mean()
    sq = f4.params.iloc[0] + f4.params["t"] * t + f4.params["age"] * (a - FC.AGE_CENTRE) + f4.params["age2"] * (a - FC.AGE_CENTRE) ** 2
    print(f"  age {a}, average record {t:.2f}: model {model(t, a):.2f}, with age squared {sq:.2f}")
h0 = engine[0][0]
for a, pw, gs in ((27, 2.0, .5), (27, 2.0, .1), (35, 2.0, .5), (35, 2.0, .1), (27, 1.5, .5)):
    z = h0[0] + h0[1] * (a - FC.AGE_CENTRE) + h0[2] * pw + h0[3] * gs
    print(f"  chance: age {a}, forecast {pw}, games share {gs}: {1 / (1 + np.exp(-z)):.3f}")
