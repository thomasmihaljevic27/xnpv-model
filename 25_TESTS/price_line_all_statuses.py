"""
price_line_all_statuses.py v1.0 (2026-12-30) -- the market value regression with the contracts its sample leaves out by label.
Thomas, on the 437 standard contracts of 2018-19 to 2025-26 whose signing status is neither "UFA" nor "RFA" (not qualified, Group 6,
or blank): "any reason we can't include them?" Report only: nothing in the model changes and no output is written.
Same screens as xnpv1_price_line.py otherwise (a 10+ game season in either of the two seasons before; a forecast at the signing).
GUARD: without them, the refit gives back the lock (skater_forward_projection.XNPV1_RATE).
Run: OUTPUT_DIR on the model in force; python 25_TESTS/price_line_all_statuses.py
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "20_CODE"))
import contract_source as CS, skater_value_engine as SVE, skater_forward_projection as SFP, xnpv1_price_line as X, skater_forecast as SF

raw = pd.read_excel(SVE.F_CONTRACT_XLSX)
raw["start_yr"] = CS.contract_terms(raw)["first_yr"]; raw["posgrp"] = raw["position"].map(SVE.POSGRP)
raw["nk"] = CS.war_full_name(raw, raw["first_name"].astype(str) + " " + raw["last_name"].astype(str)).map(SVE.norm_name) + "|" + raw["posgrp"].astype(str)
lut = SVE.build_skater_war_lookup(exclude_merged=False, prorate=False)
a = raw[(raw["contract_level"] == "standard_level") & (raw["posgrp"] != "G") & raw["start_yr"].between(2018, 2025)].copy()
a["st"] = a["signing_status"].fillna("blank").replace({"UFA Group 6": "Group 6", "UFA-Group6": "Group 6"})
a["recent"] = [SVE.has_recent_season(k, s, lut) for k, s in zip(a["nk"], a["start_yr"])]
a["cap_pct"] = a["aav"] / a["start_yr"].map(SVE.CAP_CEILING); a["is_d"] = (a["posgrp"] == "D").astype(float)
a["floor_pct"] = a["start_yr"].map(SVE.LEAGUE_MIN_SALARY) / a["start_yr"].map(SVE.CAP_CEILING)
print("all standard contracts", a["st"].value_counts().to_dict())
a = a[a["recent"] & a["cap_pct"].notna()].copy()
print("with a recent season   ", a["st"].value_counts().to_dict())
fc = SF.ContractForecaster(); x = []; s0 = []
for nk, yr, sg in zip(a["nk"], a["start_yr"], pd.to_datetime(a["signing_date"], errors="coerce")):
    page, ok = X.signing_page(sg); h = None if page is None else int(yr) - page
    g = fc.forecast(nk, page, h) if ok and h is not None and h >= 0 else None
    f0 = fc.forecast(nk, int(yr), 0)
    x.append(np.nan if g is None or f0 is None else float(g.iloc[h]["war_if_plays"]))
a["w"] = x; a = a[a["w"].notna()].copy(); a["add"] = (~a["st"].isin(["UFA", "RFA"])).astype(float)
print("with a forecast        ", a["st"].value_counts().to_dict())

def fit(d, extra=()):
    Z = np.column_stack([X.design(d, "w", True)] + [d[c].to_numpy(float) for c in extra])
    r = X.fit_censored(d["cap_pct"], Z, d["floor_pct"]); b = r["coef"] * 100; s = r["sigma"] * 100
    y, lo = d["cap_pct"].to_numpy(float) * 100, d["floor_pct"].to_numpy(float) * 100
    M = np.column_stack([np.ones(len(d)), Z]); c = y <= lo + 1e-12
    def ll(p):
        m = M @ p[:-1]; q = np.exp(p[-1])
        return np.where(c, stats.norm.logcdf((lo - m) / q), stats.norm.logpdf((y - m) / q) - np.log(q))
    p = np.append(b, np.log(s)); K = len(p); e = np.eye(K) * 1e-4
    S = np.column_stack([(ll(p + e[i]) - ll(p - e[i])) / 2e-4 for i in range(K)])
    H = np.array([[(ll(p+e[i]+e[j]).sum() - ll(p+e[i]-e[j]).sum() - ll(p-e[i]+e[j]).sum() + ll(p-e[i]-e[j]).sum()) / 4e-8 for j in range(K)] for i in range(K)])
    g = pd.DataFrame(S).groupby(d["nk"].to_numpy()).sum().to_numpy(); Hi = np.linalg.inv(H); n = len(g)
    se = np.sqrt(np.diag(Hi @ (g.T @ g) @ Hi) * n / (n - 1))
    mu = M @ b; z = (lo - mu) / s; ex = lo * stats.norm.cdf(z) + mu * (1 - stats.norm.cdf(z)) + s * stats.norm.pdf(z)
    return b, se[:-1], s, np.corrcoef(y, ex)[0, 1] ** 2, r["converged"], ex
N = ["intercept", "forecasted WAR", "defenceman", "contract length"]
show = lambda t, d, f, n=N: print(f"\n{t}: n {len(d)}, players {d['nk'].nunique()}, at minimum {int((d.cap_pct <= d.floor_pct + 1e-12).sum())}, sigma {f[2]:.3f}, R2 {f[3]:.3f}, converged {f[4]}\n  " + "; ".join(f"{k} {b:+.3f} ({se:.3f}) p={2*stats.norm.sf(abs(b/se)):.3f}" for k, b, se in zip(n, f[0], f[1])))
base = a[a["add"] == 0]; F0 = fit(base); show("AS NOW", base, F0)
L = SFP.XNPV1_RATE; gap = max(abs(F0[0][0]/100 - L["alpha"]), abs(F0[0][1]/100 - L["beta"]), abs(F0[0][3]/100 - L["gamma_term"]))
print(f"  guard: the lock, n {L['n']}, largest gap {gap:.1e}: {'PASS' if gap < 1e-6 and L['n'] == len(base) else 'FAILED'}")
F1 = fit(a); show("ALL STATUSES", a, F1)
show("ALL STATUSES + a dummy for the added contracts", a, fit(a, ["add"]), N + ["added contract"])
for s in ("UFA no QO", "Group 6", "blank"):
    a["one"] = (a["st"] == s).astype(float); d = a[(a["add"] == 0) | (a["st"] == s)]
    if d["one"].sum() >= 15: show(f"  + only {s} ({int(d['one'].sum())})", d, fit(d, ["one"]), N + [s])
d = a[a["add"] == 1]
print(f"\nadded contracts: forecast {d.w.mean():.2f} WAR, length {d.length.mean():.2f}, cap hit {d.cap_pct.mean()*100:.2f}%, the regression as now expects {X.expected_cap_line(dict(alpha=F0[0][0]/100, alpha_d_add=F0[0][2]/100, beta=F0[0][1]/100, beta_d_add=0, gamma_term=F0[0][3]/100, sigma=F0[2]/100), d, 'w').mean()*100:.2f}%")
print("\nmarket value of a forward's season, percent of the cap, now -> with them")
for w, t in ((0, 1), (0.5, 2), (1.238, 1), (1.33, 3), (2, 4), (3, 8)):
    v = [f[0][0] + f[0][1] * w + f[0][3] * t for f in (F0, F1)]; print(f"  {w} WAR, {t} yr: {v[0]:.2f} -> {v[1]:.2f} ({v[1]-v[0]:+.2f})")
mv = lambda f: f[0][0] + f[0][1]*a.w + f[0][2]*a.is_d + f[0][3]*a.length
print("change over all contracts: mean abs", round((mv(F1)-mv(F0)).abs().mean(), 3), "largest", round((mv(F1)-mv(F0)).abs().max(), 3))
