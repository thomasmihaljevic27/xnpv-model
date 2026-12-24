"""lockout_own_share_check.py v1.0 (2026-12-23) -- does 65% of his own rate still give the lowest error once 2012-13 is on 48 games?

"Valuing Players" says 65% (skater_forecast.K_OWN) gives the lowest RMSE at the starting level among shares of 30% to 100%, with 70%
slightly lower on season WAR. This scores the same shares on the same pages, rows and weights as model_choices_current.py (its
start_parts and rate_from are imported), and nothing else. TEST ONLY. Arguments: old (2012-13 as 82 games) or new (the model).
GUARD: "old" must give the figures recorded before the correction back (1.1506 start, 1.3569 one to five ahead, 0.8054 season WAR, 40,510 rows).
Run from the repo root: python 25_TESTS/lockout_own_share_check.py old    (and: new)"""
import sys
from pathlib import Path
which = sys.argv[1]; assert which in ("old", "new")
for d in ("20_CODE", "25_TESTS"):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / d))
import numpy as np
import pandas as pd
import forecast_config as C
if which == "old":                      # before any other module reads them
    C.PRORATION.pop(2012); C.SEASON_LEN.pop(2012)
    import skater_value_engine as SVE; SVE.PRORATION.pop(2012)
import model_choices_current as M
from model_choices_current import FTA, ISET, PST, SF, HS, KGRID, PAGES, RECORDED, rate_from, start_parts

bd, _ = PST.birthdate_source()
table = PST.build(birthdate_csv=bd, verbose=False)
res = table.groupby(["career_key", "syr"]).agg(GP=("GP", "sum"), y=("WAR_82", "first"), war=("WAR", "sum"))
last, rows = int(table["syr"].max()), []
for t0 in PAGES:
    iset = ISET.build(table, ISET.decision_date_for_page(t0), t0=t0)
    mod = SF.XNPV1().fit(iset.seasons, before=t0)
    subs = pd.DataFrame({"career_key": mod._signed_anchor_frame(iset).index.to_numpy()})
    pr = mod.predict(iset, subs, list(HS)).set_index(["career_key", "h"])
    pa = mod._page_anchors(iset, subs)
    parts = start_parts(mod, pa)
    R = {k: rate_from(parts, k=k) for k in KGRID}
    for h in HS:
        if t0 + h > last:
            continue
        ph = pr.xs(h, level="h").reindex(pa.index)
        rr = res.reindex(pd.MultiIndex.from_arrays([pa.index, np.full(len(pa), t0 + h)]))
        d = pd.DataFrame({"h": h, "gp": rr["GP"].fillna(0).to_numpy(), "y": rr["y"].to_numpy(), "war": rr["war"].fillna(0).to_numpy(),
                          "ps": ph["p_play"].to_numpy() * ph["gp_share"].to_numpy(), "base": ph["rate_82"].to_numpy()})
        for k in KGRID:
            d[f"k{k:.2f}"] = np.asarray(R[k][h], float)
        rows.append(d)
D = pd.concat(rows, ignore_index=True)


def score(c):
    e = (D[c] - D["y"]).to_numpy(); ok = (D["gp"] > 0).to_numpy() & np.isfinite(e); h0 = (D["h"] == 0).to_numpy(); w = np.where(ok, D["gp"], 0.0)
    return (FTA.wrmse(e[ok & h0], w[ok & h0]), FTA.wrmse(e[ok & ~h0], w[ok & ~h0]), float(np.sqrt(np.nanmean((D["ps"] * D[c] - D["war"]) ** 2))))


b = score("base")
print(which, "rows", len(D), "build: start %.4f, one to five ahead %.4f, season WAR %.4f" % b)
assert max(abs(x - y) for x, y in zip(b, score("k0.65"))) < 1e-9, "the 65% rebuild is not the build"
if which == "old":
    assert len(D) == RECORDED["rows"] and [round(x, 4) for x in b] == [1.1506, 1.3569, 0.8054], "GUARD FAILED"
    print("GUARD against the recorded figures: PASS")
T = pd.DataFrame({f"{k:.0%}": score(f"k{k:.2f}") for k in KGRID}, index=["start", "one to five ahead", "season WAR"]).T
print(T.round(5).to_string()); print("lowest:", T.idxmin().to_dict())
