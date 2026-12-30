"""player_chapter_checks.py v1.0 (2026-12-30) -- figures in Section 2 and Appendix B of "Valuing Players" that no other script holds.
1. Two groups at once: restricted free agents, and players whose clubs let them go (labelled UFA no QO or UFA-Group6).
2. The move from the interaction of contract length and forecast. 3. The correlation of errors across a player's consecutive contracts.
4. The cap hits of comparable groups. Report only. READS OUTPUT_DIR/player_doc/pricing_rows.csv, pricing.json.
GUARD: the plain regression gives back the lock.   Run: OUTPUT_DIR=<model folder> python 25_TESTS/player_chapter_checks.py (seconds)
"""
import json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
import numpy as np, pandas as pd
from scipy import stats
import skater_forward_projection as SFP, skater_value_engine as SVE, xnpv1_price_line as XPL
src = (Path(__file__).parent / "player_pricing_figures.py").read_text(encoding="utf-8"); exec(src[src.index("def tobit("):src.index("cell = lambda")])
O = Path(os.environ["OUTPUT_DIR"]) / "player_doc"; d = pd.read_csv(O / "pricing_rows.csv", low_memory=False); R = json.loads((O / "pricing.json").read_text(encoding="utf-8"))
w, D, T = d.xwar_signed.to_numpy(float), d.is_d.to_numpy(float), d.length.to_numpy(float); st = d.signing_status.astype(str)
print("player_chapter_checks.py v1.0", O, len(d)); print(st.value_counts(dropna=False).to_string())
fit = lambda *c: tobit(d.cap_pct, d.floor_pct, np.column_stack(c), d.nk)
se = lambda f, j: f"{f['b'][j]:+.3f} ({f['V'][j, j]**.5:.3f}) p={2*stats.norm.sf(abs(f['b'][j])/f['V'][j, j]**.5):.4f}"
def ev(f, *c):
    m = np.column_stack([np.ones(len(d)), *c]) @ f["b"]; l = 100 * d.floor_pct.to_numpy(); s = f["sigma"]
    return l * stats.norm.cdf((l - m) / s) + m * stats.norm.sf((l - m) / s) + s * stats.norm.pdf((l - m) / s)
r2 = lambda e: np.corrcoef(100 * d.cap_pct, e)[0, 1] ** 2
M = fit(w, D, T); assert abs(M["b"][1] / 100 - SFP.XNPV1_RATE["beta"]) < SVE.TOL_NEW_COEF, "GUARD: not the lock"
e0 = ev(M, w, D, T); rfa = (st == "RFA").to_numpy(float); go = st.isin(["UFA no QO", "UFA-Group6"]).to_numpy(float)   # the two contracts with no label stay in the base
for lab, cols in (("RFA alone", [rfa]), ("let go alone", [go]), ("both", [rfa, go])):
    f = fit(w, D, T, *cols); e = ev(f, w, D, T, *cols); j = np.arange(4, 4 + len(cols)); b = f["b"][j]; W = b @ np.linalg.solve(f["V"][np.ix_(j, j)], b)
    base = (rfa + go) == 0
    print(f"{lab:14s}", *[se(f, x) for x in j], f"joint p={stats.chi2.sf(W, len(j)):.5f} R2={r2(e):.4f} | mean move: RFA {(e-e0)[rfa==1].mean():+.3f} let go {(e-e0)[go==1].mean():+.3f} UFA {(e-e0)[base].mean():+.3f}")
    print("               coefficients", f["b"].round(3))
f = fit(w, D, T, T * w); e = ev(f, w, D, T, T * w); print("length x forecast: mean move", np.abs(e - e0).mean().round(4), "| below 0 separate:", round(R["own premium: mean move of a contract"], 4), "| long and strong (w>=2,T>=6)", (e - e0)[(w >= 2) & (T >= 6)].mean().round(3))
q = d.assign(res=100 * d.cap_pct - e0).sort_values(["nk", "start_yr"]); q["prev"] = q.groupby("nk").res.shift(); q = q.dropna(subset=["prev"]); print("consecutive pairs", len(q), "corr", round(np.corrcoef(q.res, q.prev)[0, 1], 4))
print("groups:", {k: R["by forecast"][k] for k in ("below 0", "2 or more")}, {k: v for k, v in R["by forecast and position"].items() if k.startswith("0.5")}, {k: v for k, v in R["by forecast and length"].items() if k.startswith("0.5")})
for t in ("1", "8"): x = R["by length"][t]; print("length", t, "paid", round(x[1], 3), "without length", round(x[2], 3), "gap", round(x[2] - x[1], 3))
