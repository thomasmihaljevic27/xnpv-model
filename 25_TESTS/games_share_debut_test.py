"""games_share_debut_test.py v1.1 (2026-12-28) -- does "NHL seasons since his debut" still belong in the games share?

WHY. With 2012-13 on its 48-game schedule the term is not statistically significant in 10 of 13 seasons ahead (3 of 13 before; STANDING_FLAGS,
"The lockout season"). The rule agreed on 2026-10-21 (MODEL_DIRECTIVES, "The forecast audit decided"): a term goes if it is not
statistically significant AND dropping it does not worsen the forecast on the 2015-16 to 2021-22 valuation seasons. The first half is known; this is
the second half. DECIDED the same day (Thomas: "Drop it"; skater_forecast v2.5), so v1.1 adds the term back to
the build to compare; v1.0, which took it out, is in git at 791c22b and gives the same figures.
WHAT. Each valuation season's model as built (without the term), and the same with the games share re-estimated with it. Season WAR = chance of playing x WAR per 82
x games share, compared with his WAR (0 if he did not play), valuation season to five ahead. p: the share of 2,000 redraws of players
in which the version's summed squared error is not below the other's (one-sided), as in forecast_term_audit.py.
GUARD: 40,510 rows and a season-WAR error of 0.8068 with the term (forecast_term_audit, corrected model, before the drop).
RUN (repo root, about a minute): OUTPUT_DIR=<...>/30_OUTPUT/_lockout_corrected python 25_TESTS/games_share_debut_test.py
"""
import contextlib, io, sys, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE")); warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import forecast_config as C, information_set as ISET, player_season_table as PST, skater_forecast as SF
print("games_share_debut_test.py v1.1"); HS = list(range(6)); assert "exp_seasons" not in SF.GP_FEATURES; ADD = ["tr_gp_share", "exp_seasons", "age_c", "tw_WAR", "age_c2"]
quiet = lambda: contextlib.redirect_stdout(io.StringIO())
with quiet():
    bd, _ = PST.birthdate_source(); table = PST.build(birthdate_csv=bd, verbose=False)
last = int(table.syr.max()); res = table.groupby(["career_key", "syr"]).agg(GP=("GP", "sum"), war=("WAR", "sum"), share=("gp_share", "first")); F = []
for t0 in C.DEV_PAGES:
    with quiet():
        iset = ISET.build(table, ISET.decision_date_for_page(t0), t0=t0); m = SF.XNPV1().fit(iset.seasons, before=t0)
        a = m._signed_anchor_frame(iset); subs = pd.DataFrame({"career_key": a.index.to_numpy()})
        pr = m.predict(iset, subs, HS).set_index(["career_key", "h"]); pa = m._page_anchors(iset, subs); P = m._training_pairs(iset.seasons, t0, C.CANDIDATE_HORIZONS)
    for h in HS:
        if t0 + h > last: continue
        z = P[P.h == h].dropna(subset=["y_gp_share"] + ADD); alt = np.clip(SF._apply(SF._ols(z[ADD], z.y_gp_share), pa[ADD], pa.tr_gp_share), 0, 1)
        q = pr.xs(h, level="h").reindex(pa.index); r = res.reindex(pd.MultiIndex.from_arrays([pa.index, np.full(len(pa), t0 + h)])); gp = np.nan_to_num(r.GP.to_numpy())
        F.append(pd.DataFrame({"k": pa.index, "t0": t0, "h": h, "gp": gp, "sh": np.where(gp > 0, r.share.to_numpy(), np.nan), "war": np.where(gp > 0, r.war.to_numpy(), 0.0),
                               "rate": q.rate_82.to_numpy(), "p": q.p_play.to_numpy(), "s1": q.gp_share.to_numpy(), "s0": alt}))
D = pd.concat(F, ignore_index=True); e = {i: (D.p * D.rate * D[f"s{i}"] - D.war) ** 2 for i in (0, 1)}; u = {i: (D[f"s{i}"] - D.sh) ** 2 for i in (0, 1)}
rm = lambda x: float(np.sqrt(np.nanmean(x)))
print(f"rows {len(D):,}; season WAR error: with the term {rm(e[0]):.4f}, as built without it {rm(e[1]):.4f}; games share {rm(u[0]):.4f}, {rm(u[1]):.4f}")
assert len(D) == 40510 and round(rm(e[0]), 4) == 0.8068, "GUARD: not the recorded model"
code, _ = pd.factorize(D.k); rng = np.random.default_rng(20261228); n = code.max() + 1
W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)])
for nm, x in (("season WAR", e), ("games share", u)):
    dif = np.bincount(code, weights=np.nan_to_num(x[1] - x[0]), minlength=n); t = W @ dif
    print(f"  {nm}: p that dropping it worsens the forecast {np.mean(t <= 0):.4f}; p that dropping it improves it {np.mean(t >= 0):.4f}")
for h in HS: print(f"  +{h}: season WAR {rm(e[0][D.h == h]):.4f} with, {rm(e[1][D.h == h]):.4f} without")
print("  change in the forecast of season WAR from dropping it: mean size", round(float((D.p * D.rate * (D.s1 - D.s0)).abs().mean()), 4), "largest", round(float((D.p * D.rate * (D.s1 - D.s0)).abs().max()), 3))
y = D[D.gp > 0]; print("chance of playing, mean forecast and share who played by season ahead:", {h: (round(float(D[D.h == h].p.mean()), 3), round(float((D[D.h == h].gp > 0).mean()), 3)) for h in HS})
print("games share, mean forecast and actual among those who played:", {h: (round(float(y[y.h == h].s1.mean()), 3), round(float(y[y.h == h].sh.mean()), 3)) for h in HS})
