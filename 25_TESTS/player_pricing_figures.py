"""player_pricing_figures.py v1.4 (2026-12-29)
v1.3: R-squared for every regression and form.
v1.4: the single restricted free agent dummy, and how far it would move market values.
player_pricing_figures.py v1.2 (2026-12-29)
v1.2: adds the tests the document reports in place of AIC and BIC (see the note above them in the code).
player_pricing_figures.py v1.1 (2026-12-28) -- the figures in Section 2 of "Valuing Players" (the market value of a season).

v1.1: reads which form is locked and measures everything on it: a defenceman's own price per win (beta_d_add), or, where
skater_forward_projection.XNPV1_RATE carries alpha_d_add, a flat amount for a defenceman. The figure's lines stop at the data.

WHY. Section 2 is rewritten on Karl's comments: why the first season's forecast and not every season's, why contract length is in the
regression, what sigma is, a graph in place of the contract-length table, and the profession's own model comparisons (AIC, BIC and a
test of the added terms) in place of out-of-sample RMSE. The recorded tests (price_line_spec_tests.py, term_average_price_line.py) ran on
earlier forecasts, so everything here is measured again on today's model.
READS, through production's own functions: the locked contract sample and its signing-dated forecasts (xnpv1_price_line.run).
FITS: the same left-censored (Tobit) regression as production (xnpv1_price_line.fit_censored). Standard errors are clustered by player
(sandwich, numerical derivatives); the added terms of each alternative are tested jointly by a Wald test on that covariance.
WRITES: OUTPUT_DIR/player_doc/pricing.json, pricing_rows.csv, fig_market_value.png and fig_contract_length.png. Changes nothing in 20_CODE.
GUARDS: the sample is the locked one; the adopted regression equals the locked constants that price the model, within the lock's tolerance.
RUN (repo root): OUTPUT_DIR=<...>/30_OUTPUT/_model_2026-12-28 python 25_TESTS/player_pricing_figures.py     (about 1 minute)
"""
import contextlib, io, json, os, sys, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
from scipy import stats
import skater_forecast as SF
import skater_forward_projection as SFP
import skater_value_engine as SVE
import xnpv1_price_line as XPL

OUT = Path(os.environ["OUTPUT_DIR"]); DOC = OUT / "player_doc"; DOC.mkdir(exist_ok=True)
print("player_pricing_figures.py v1.4 (2026-12-29) reads", OUT, "| skater_forecast", SF.SCRIPT_VERSION)
R = {}
# ---------------------------------------------------------------- the sample, step by step (stage3_sample's own screens, in order)
raw = pd.read_excel(SVE.F_CONTRACT_XLSX)
import contract_source as CS
raw["start_yr"] = CS.contract_terms(raw)["first_yr"]; raw["posgrp"] = raw["position"].map(SVE.POSGRP)
steps = [("every contract in the export", len(raw))]
q = raw[raw["start_yr"].between(2018, 2025)]; steps.append(("first season 2018-19 to 2025-26", len(q)))
q = q[q["posgrp"].notna() & (q["posgrp"] != "G")]; steps.append(("skaters", len(q)))
q = q[(q["contract_level"] == "standard_level") & q["signing_status"].astype(str).isin(["UFA", "RFA"])]; steps.append(("past the entry level", len(q)))
sk = XPL.stage3_sample(); steps.append(("a season of 10+ games in one of the two before", len(sk)))
with contextlib.redirect_stdout(io.StringIO()):
    fc = SF.ContractForecaster(); d, fp, free, tin = XPL.run(sk, fc, SFP.CAP_CEILING[2025])
steps.append(("a forecast at the signing", len(d))); R["sample"] = steps
assert fp == SFP.XNPV1_RATE["rows_fingerprint"], "GUARD: not the locked rows"
d = d.reset_index(drop=True); w = d.xwar_signed.to_numpy(float); D = d.is_d.to_numpy(float); T = d.length.to_numpy(float)
cens = (d.cap_pct <= d.floor_pct + 1e-12).to_numpy()
R["counts"] = dict(n=len(d), players=int(d.nk.nunique()), at_minimum=int(cens.sum()), defence=int(D.sum()), rfa=int((d.signing_status.astype(str) == "RFA").sum()),
                   signed_a_season_early=int((d.sign_h > 0).sum()), mean_term=float(T.mean()), aav_covered=float(d.aav.sum() / sk.aav.sum()))
# ---------------------------------------------------------------- the average forecast over the contract, and every season of it
A, AP, rows = [], [], []
for i, r in d.iterrows():
    h, L = int(r.sign_h), int(r.length); g = fc.forecast(r.nk, int(r.sign_page), h + L - 1).iloc[h:h + L]
    A.append(float(g.war_if_plays.mean())); AP.append(float((g.war_if_plays * g.p_play).mean()))
    assert len(g) == L and abs(float(g.iloc[0].war_if_plays) - r.xwar_signed) < 1e-9, "GUARD: first season"
    for k in range(L):      # Karl's version: the cap hit over that season's cap, the cap growing 3% a year from the first season
        rows.append((r.nk, r.cap_pct / 1.03 ** k, r.floor_pct, float(g.iloc[k].war_if_plays), r.is_d, L, k, cens[i]))
A, AP = np.array(A), np.array(AP); S = pd.DataFrame(rows, columns=["nk", "y", "lo", "w", "D", "T", "k", "cens"])


def tobit(y, lo, X, who, cz=None):
    """Left-censored ML in percent of the cap; coefficients, clustered covariance, log-likelihood (cap-share units), AIC, BIC."""
    X = np.asarray(X, float); y, lo = np.asarray(y, float), np.asarray(lo, float); c = (y <= lo + 1e-12) if cz is None else cz
    f = XPL.fit_censored(np.where(c, lo, y), X, lo); assert f["converged"], "GUARD: did not converge"
    Z = np.column_stack([np.ones(len(y)), X]); p = np.append(f["coef"] * 100, np.log(f["sigma"] * 100)); k = len(p)
    def ll(p):
        m, s = Z @ p[:-1], np.exp(p[-1]); return np.where(c, stats.norm.logcdf((100 * lo - m) / s), stats.norm.logpdf((100 * y - m) / s) - np.log(s))
    e = np.diag(np.maximum(np.abs(p) * 1e-4, 1e-5)); s_ = np.diag(e)
    sc = np.column_stack([(ll(p + e[j]) - ll(p - e[j])) / (2 * s_[j]) for j in range(k)])
    H = np.array([[(ll(p + e[i] + e[j]).sum() - ll(p + e[i] - e[j]).sum() - ll(p - e[i] + e[j]).sum() + ll(p - e[i] - e[j]).sum()) / (4 * s_[i] * s_[j]) for j in range(k)] for i in range(k)])
    G = pd.DataFrame(sc).groupby(np.asarray(who)).sum().to_numpy(); m = len(G); B = np.linalg.inv(-H); V = B @ (G.T @ G) @ B * m / (m - 1)
    L = float(ll(p).sum() + (~c).sum() * np.log(100)); return dict(b=p[:-1], V=V[:-1, :-1], sigma=float(np.exp(p[-1])), ll=L, aic=2 * k - 2 * L, bic=k * np.log(len(y)) - 2 * L, n=len(y), k=k)
cell = lambda f, j: [float(f["b"][j]), float(f["V"][j, j] ** .5), float(2 * stats.norm.sf(abs(f["b"][j]) / f["V"][j, j] ** .5))]
pack = lambda f, names: dict({n: cell(f, j) for j, n in enumerate(["intercept"] + names)}, sigma=f["sigma"], ll=f["ll"], aic=f["aic"], bic=f["bic"], n=f["n"])
fit = lambda *cols: tobit(d.cap_pct, d.floor_pct, np.column_stack(cols), d.nk)
# ---------------------------------------------------------------- the build-up
FLAT = abs(SFP.XNPV1_RATE.get("alpha_d_add", 0.0)) > 0; R["form"] = "a flat amount for a defenceman" if FLAT else "a price per win for a defenceman"
DV = (lambda x: D) if FLAT else (lambda x: D * x)
N = ["forecast", "defenceman" if FLAT else "forecast x defence", "years"]
M1, M2, M3 = fit(w), fit(w, DV(w)), fit(w, DV(w), T); R["build-up"] = {"1": pack(M1, N[:1]), "2": pack(M2, N[:2]), "3": pack(M3, N)}
R["both defence terms"] = pack(fit(w, D, D * w, T), ["forecast", "defenceman", "forecast x defence", "years"])
gap = max(abs(M3["b"][j] / 100 - SFP.XNPV1_RATE[n]) for j, n in enumerate(("alpha", "beta", "alpha_d_add" if FLAT else "beta_d_add", "gamma_term")))
assert gap <= SVE.TOL_NEW_COEF, f"GUARD: the adopted regression is not the locked one ({gap:.1e})"; R["gap to the lock"] = gap
# ---------------------------------------------------------------- the alternatives, by the standard tests
below, rfa, late = (w < 0) * 1.0, (d.signing_status.astype(str) == "RFA").to_numpy(float), (d.start_yr >= 2022).to_numpy(float)
R["alternatives"] = {}
for nm, ex in (("own premium below replacement", [T * below]), ("premium x forecast", [T * w]), ("squared forecast", [w * w]), ("bend at one win", [np.maximum(w - 1, 0)]),
               (("price per win for a defenceman", [D * w]) if FLAT else ("defenceman dummy", [D])), ("restricted free agents apart", [rfa, rfa * w, rfa * DV(w), rfa * T]), ("restricted free agent dummy", [rfa]), ("2022-23 on apart", [late, late * w, late * DV(w), late * T])):
    f = fit(w, DV(w), T, *ex); j = np.arange(4, 4 + len(ex)); b = f["b"][j]; W = float(b @ np.linalg.solve(f["V"][np.ix_(j, j)], b))
    R["alternatives"][nm] = dict(terms=len(ex), added=[cell(f, x) for x in j], wald_p=float(stats.chi2.sf(W, len(ex))), lr=2 * (f["ll"] - M3["ll"]), lr_p=float(stats.chi2.sf(2 * (f["ll"] - M3["ll"]), len(ex))),
                                 d_aic=f["aic"] - M3["aic"], d_bic=f["bic"] - M3["bic"], coef=[float(x) for x in f["b"]], sigma=f["sigma"])
for nm, x in (("average over the contract", A), ("average x chance of playing", AP)):
    f = fit(x, DV(x), T); R["alternatives"][nm] = dict(pack(f, N), d_aic=f["aic"] - M3["aic"], d_bic=f["bic"] - M3["bic"])
# v1.2: tests with no information criterion (Thomas, 2026-12-29). A form that replaces the forecast is tested by putting the other
# forecast beside the model's own and testing each coefficient; a jointly significant addition is judged by how far it moves market values.
for nm, x in (("average over the contract", A), ("average x chance of playing", AP)):
    f = fit(w, DV(w), T, x); R["alternatives"][nm]["beside"] = dict(added=cell(f, 4), first_season=cell(f, 1), sigma=f["sigma"])
f = tobit(S.y, S.lo, np.column_stack([S.w, S.D if FLAT else S.D * S.w, S["T"]]), S.nk, S.cens.to_numpy()); R["every season, cap +3%"] = pack(f, N)
one = R["alternatives"]["own premium below replacement"]; c1 = np.array(one["coef"])
e3 = lambda b, X, s: (lambda m, l: l * stats.norm.cdf((l - m) / s) + m * stats.norm.sf((l - m) / s) + s * stats.norm.pdf((l - m) / s))(X @ b, 100 * d.floor_pct.to_numpy())
X3 = np.column_stack([np.ones(len(d)), w, DV(w), T]); p3 = e3(M3["b"], X3, M3["sigma"]); p1 = e3(c1, np.column_stack([X3, T * below]), one["sigma"])
R["own premium: mean move of a contract"] = float(np.abs(p1 - p3).mean())
ra = R["alternatives"]["restricted free agents apart"]; p4 = e3(np.array(ra["coef"]), np.column_stack([X3, rfa, rfa * w, rfa * DV(w), rfa * T]), ra["sigma"])
R["restricted free agents: mean move of a contract"] = dict(restricted=float(np.abs(p4 - p3)[rfa == 1].mean()), others=float(np.abs(p4 - p3)[rfa == 0].mean()), every=float(np.abs(p4 - p3).mean()))
# v1.4 (2026-12-29; Thomas: "Yes, explain it"): the one-term split, quoted in Section 2. "others": how far the market value of a
# contract not signed by a restricted free agent would rise with the term estimated, the cost of leaving it out.
rd = R["alternatives"]["restricted free agent dummy"]; p5 = e3(np.array(rd["coef"]), np.column_stack([X3, rfa]), rd["sigma"])
R["restricted free agent dummy: mean move"] = dict(restricted=float((p5 - p3)[rfa == 1].mean()), others=float((p5 - p3)[rfa == 0].mean()))
# ---------------------------------------------------------------- raw patterns
d["grp"] = pd.cut(d.xwar_signed, [-99, 0, .5, 1, 2, 99], right=False, labels=["below 0", "0 to 0.5", "0.5 to 1", "1 to 2", "2 or more"])
d["len"] = pd.cut(d.length, [0, 2, 5, 9], labels=["1-2", "3-5", "6-8"]); d["pct"] = 100 * d.cap_pct; d["fit3"] = p3; d["fit2"] = e3(M2["b"], X3[:, :3], M2["sigma"])
R["by forecast"] = {str(g): [len(x), float(x.pct.mean()), float(x.fit3.mean())] for g, x in d.groupby("grp", observed=True)}
R["by forecast and length"] = {f"{g} | {l}": [len(x), float(x.pct.mean())] for (g, l), x in d.groupby(["grp", "len"], observed=True)}
R["by length"] = {int(t): [len(x), float(x.pct.mean()), float(x.fit2.mean()), float(x.fit3.mean()), float(x.xwar_signed.mean())] for t, x in d.groupby("length")}
R["by forecast and position"] = {f"{g} | {'defence' if k else 'forward'}": [len(x), float(x.pct.mean()), float(x.length.mean())] for (g, k), x in d.groupby(["grp", "is_d"], observed=True)}
R["1 to 2 wins by position"] = {("defence" if k else "forward"): [len(x), float(x.pct.mean())] for k, x in d[d.grp == "1 to 2"].groupby("is_d")}
# ---------------------------------------------------------------- R-squared (v1.3; Thomas, 2026-12-29: "there's no R^2")
# For a Tobit: the squared correlation between each contract's cap hit and the cap hit the regression expects, allowing for the
# league minimum (Wooldridge's measure; the same definition the Findings chapter uses). Every regression and form is measured on
# the same contracts.
r2 = lambda b, *cols: float(np.corrcoef(d.pct, e3(np.asarray(b), np.column_stack([np.ones(len(d)), *cols[1:]]), cols[0]))[0, 1] ** 2)
R["r2"] = {"1": r2(M1["b"], M1["sigma"], w), "2": r2(M2["b"], M2["sigma"], w, DV(w)), "3": r2(M3["b"], M3["sigma"], w, DV(w), T)}
for nm, ex in (("own premium below replacement", [T * below]), ("premium x forecast", [T * w]), ("squared forecast", [w * w]), ("bend at one win", [np.maximum(w - 1, 0)]),
               (("price per win for a defenceman", [D * w]) if FLAT else ("defenceman dummy", [D])), ("restricted free agents apart", [rfa, rfa * w, rfa * DV(w), rfa * T]), ("restricted free agent dummy", [rfa]), ("2022-23 on apart", [late, late * w, late * DV(w), late * T])):
    R["r2"][nm] = r2(R["alternatives"][nm]["coef"], R["alternatives"][nm]["sigma"], w, DV(w), T, *ex)
for nm, x in (("average over the contract", A), ("average x chance of playing", AP)):
    f = fit(x, DV(x), T); R["r2"][nm] = r2(f["b"], f["sigma"], x, DV(x), T)
assert abs(R["r2"]["3"] - np.corrcoef(d.pct, d.fit3)[0, 1] ** 2) < 1e-12, "GUARD: R-squared"
# ---------------------------------------------------------------- Pacioretty at the trade (1.24 WAR, one season left, 2018-19)
m, iset, p, a = fc.page(2018); ck = [k for k in a.index if str(k).startswith("max pacioretty")][0]; x = float(p.loc[(ck, 0), "war_if_plays"])
rt = SFP.XNPV1_RATE; mu = 100 * (rt["alpha"] + rt["beta"] * x + rt["gamma_term"]); cap = SFP.CAP_CEILING[2018]; lo = 100 * SVE.LEAGUE_MIN_SALARY[2018] / cap; sd = 100 * rt["beta"] * SF.war_if_plays_sd(0)
R["Pacioretty"] = dict(war=x, market_value=mu, with_floor=SFP.expected_floored_value(mu, sd, lo), minimum=lo, cap=cap, cap_hit=100 * 4.5e6 / cap)
R["floor examples"] = {f"{v:g} WAR, 1 year": [100 * (rt["alpha"] + rt["beta"] * v + rt["gamma_term"]), float(SFP.expected_floored_value(100 * (rt["alpha"] + rt["beta"] * v + rt["gamma_term"]), sd, lo))] for v in (-.5, 0, .5, 1, 2)}
R["mae"] = SF.WAR_IF_PLAYS_MAE
# why the contracts with no forecast at the signing have none: the seasons of 10+ games completed by then
gone = sk[~sk.set_index(["nk", "start_yr", "cap_pct"]).index.isin(d.set_index(["nk", "start_yr", "cap_pct"]).index)].copy(); print("\nno forecast at the signing:", len(gone)); print(gone[[c for c in ("nk", "start_yr", "signing_date", "length", "signing_status") if c in gone]].head(12).to_string(index=False))
d.drop(columns=["why"]).to_csv(DOC / "pricing_rows.csv", index=False); (DOC / "pricing.json").write_text(json.dumps(R, indent=1, default=float), encoding="utf-8")
for k, v in R.items(): print("\n" + k); [print("   ", a_, b_) for a_, b_ in v.items()] if isinstance(v, dict) else print("   ", v)
# ---------------------------------------------------------------- the two figures
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "Calibri", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
BL, OR, GR = "#1f6fc0", "#e08a1e", "#555555"
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.1), dpi=220, sharey=True, sharex=True); g_ = np.linspace(-1.2, 5, 200); lo25 = 100 * SVE.LEAGUE_MIN_SALARY[2025] / SFP.CAP_CEILING[2025]
for x_, isd, t_ in ((ax[0], 0, "Forwards"), (ax[1], 1, "Defencemen")):
    q = d[d.is_d == isd]; g_ = np.linspace(q.xwar_signed.min(), q.xwar_signed.max(), 200); x_.scatter(q.xwar_signed, q.pct, s=6, color="#9aa5b1", alpha=.45, lw=0)
    for L_, col in ((1, BL), (3, OR), (6, "#2b2b2b")):
        y_ = np.maximum(M3["b"][0] + M3["b"][1] * g_ + M3["b"][2] * isd * (1 if FLAT else g_) + M3["b"][3] * L_, lo25); x_.plot(g_, y_, color=col, lw=1.6, label=f"{L_} year" + ("s" if L_ > 1 else ""))
    x_.set_title(t_, loc="left", fontsize=10); x_.set_xlabel("Forecasted WAR in the contract's first season")
ax[0].set_ylabel("Cap hit (% of the salary cap)"); ax[0].legend(frameon=False, title="Contract length", fontsize=9, title_fontsize=9); ax[0].set_ylim(0, 17); fig.tight_layout(); fig.savefig(DOC / "fig_market_value.png"); plt.close(fig)
fig, ax = plt.subplots(figsize=(5.6, 3.0), dpi=220); L = R["by length"]; k = list(L)
ax.bar(k, [L[t][1] for t in k], color="#c9d3dd", width=.62, label="Average cap hit"); ax.plot(k, [L[t][3] for t in k], color=BL, marker="o", ms=4, lw=1.6, label="Regression (3), with contract length"); ax.plot(k, [L[t][2] for t in k], color=OR, marker="o", ms=4, lw=1.6, ls="--", label="Regression (2), without it")
ax.set_xlabel("Contract length (years)"); ax.set_ylabel("% of the salary cap"); ax.set_xticks(k); ax.legend(frameon=False, fontsize=9); fig.tight_layout(); fig.savefig(DOC / "fig_contract_length.png"); plt.close(fig)
print("\nwritten:", DOC / "pricing.json", "and two figures")
