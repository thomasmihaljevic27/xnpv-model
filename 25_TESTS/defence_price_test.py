"""defence_price_test.py v1.0 (2026-12-28) -- is a defenceman paid more per win, or a flat amount more? Report only.

WHY. The adopted market value regression gives defencemen their own price per forecasted win and shares one intercept. The four-way
comparison was queued 2026-10-02 (WORK_QUEUE, parked item 5: one line, intercept only, slope only, both) and parked until the model was
complete. A regression with an interaction and no main effect is also the first thing an econometrician asks about.
READS: OUTPUT_DIR/player_doc/pricing_rows.csv (player_pricing_figures.py: the locked 2,336 contracts), traded_player_values.csv.
DOES: 1. the four regressions, with and without contract length, on the forecast (Tobit, errors clustered by player; Wald, AIC, BIC).
      2. the plain averages: forwards and defencemen with the same forecast and length.
      3. size: what the intercept version would do to each traded skater's contract seasons (contract seasons only, no control seasons,
         no retained salary, whole seasons), on the model's own forecast, chance of playing, floor and discount.
RUN (repo root): OUTPUT_DIR=<...>/30_OUTPUT/_model_2026-12-28 python 25_TESTS/defence_price_test.py   (under a minute)
"""
import contextlib, io, os, sys, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE")); warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
from scipy import stats
import skater_forecast as SF, skater_forward_projection as SFP, skater_value_engine as SVE, xnpv1_price_line as XPL
OUT = Path(os.environ["OUTPUT_DIR"]); print("defence_price_test.py v1.0 (2026-12-28) reads", OUT)
src = (Path(__file__).parent / "player_pricing_figures.py").read_text(encoding="utf-8"); exec(src[src.index("def tobit("):src.index("cell = lambda")])
d = pd.read_csv(OUT / "player_doc" / "pricing_rows.csv"); assert len(d) == SFP.XNPV1_RATE["n"]
w, D, T = d.xwar_signed.to_numpy(), d.is_d.to_numpy(float), d.length.to_numpy(float)
for lab, tt in (("with contract length (the model's form)", [T]), ("without contract length", [])):
    print("\n" + lab); base = None
    for nm, ex in (("one regression", []), ("intercept only", [D]), ("price per win only (adopted)", [D * w]), ("both", [D, D * w])):
        f = tobit(d.cap_pct, d.floor_pct, np.column_stack([w] + ex + tt), d.nk); base = base or f
        s = "  ".join(f"{n} {f['b'][j]:+.3f} ({f['V'][j, j] ** .5:.3f}) p {2 * stats.norm.sf(abs(f['b'][j]) / f['V'][j, j] ** .5):.3g}" for j, n in list(enumerate(["alpha", "win"] + (["D"] if nm in ("intercept only", "both") else []) + (["D x win"] if "win" in nm or nm == "both" else []) + (["years"] if tt else [])))[1:])
        print(f"  {nm:<30} AIC {f['aic'] - base['aic']:+8.1f}  BIC {f['bic'] - base['bic']:+8.1f}  sigma {f['sigma']:.3f} | {s}")
        if tt and nm == "intercept only": FI = f
        if tt and nm == "price per win only (adopted)": FS = f
print("\nplain averages, % of the cap (contracts)")
d["g"] = pd.cut(d.xwar_signed, [-99, 0, .5, 1, 2, 99], right=False, labels=["<0", "0-0.5", "0.5-1", "1-2", "2+"]).astype(str)
d["l"] = pd.cut(d.length, [0, 1, 2, 5, 9], labels=["1", "2", "3-5", "6-8"]).astype(str); d["pct"] = 100 * d.cap_pct
for g in ["<0", "0-0.5", "0.5-1", "1-2", "2+"]:
    print(f"  {g:<8}" + " | ".join(f"{l} yr: F {a.pct.mean():.2f} ({len(a)}) D {b.pct.mean():.2f} ({len(b)})" for l in ["1", "2", "3-5", "6-8"] for a, b in [[d[(d.g == g) & (d.l == l) & (d.is_d == k)] for k in (0, 1)]]))
# ---- size on the traded skaters: each remaining contract season at both regressions' prices
with contextlib.redirect_stdout(io.StringIO()):
    fc = SF.ContractForecaster(); sp = SFP.SkaterProjector()
t = pd.read_csv(OUT / "traded_player_values.csv"); t = t[t.n_contract_seasons.fillna(0) > 0]
key = sp.spine.drop_duplicates("player_id").set_index("player_id")["nk"]; rows = []
bI, bS = FI["b"], FS["b"]
for r in t.itertuples():
    nk = key.get(r.player_id); n, pg = int(r.n_contract_seasons), int(r.valuation_page)
    g = None if nk is None else fc.forecast(nk, pg, n - 1)
    if g is None: continue
    dd = float(str(nk).endswith("|D")); cap = SFP.CAP_CEILING[pg]; lo = 100 * SVE.LEAGUE_MIN_SALARY[pg] / cap; ch = 0.0; base = 0.0
    for k in range(n):
        x, s_ = float(g.iloc[k].war_if_plays), SF.war_if_plays_sd(k)
        new = SFP.expected_floored_value(bI[0] + bI[1] * x + bI[2] * dd + bI[3] * n, bI[1] * s_, lo); old = SFP.expected_floored_value(bS[0] + (bS[1] + bS[2] * dd) * x + bS[3] * n, (bS[1] + bS[2] * dd) * s_, lo)
        ch += float(g.iloc[k].p_play) * (new - old) / 1.03 ** 0; base += float(g.iloc[k].p_play) * old     # cap growth and discount both 3%: they cancel on the value side
    rows.append((r.player_name, r.trade_date, dd, n, base, ch, 100 * r.npv_contract / cap))
z = pd.DataFrame(rows, columns=["player", "date", "D", "seasons", "value", "change", "npv_contract"]); print(f"\ntraded skaters priced: {len(z)} of {len(t)}; change in contract value, % of the cap")
for k, n_ in ((0, "forwards"), (1, "defencemen")):
    q = z[z.D == k]; print(f"  {n_:<11} n {len(q)}  mean {q.change.mean():+.2f}  middle 80% {q.change.quantile(.1):+.2f} to {q.change.quantile(.9):+.2f}  mean contract xNPV today {q.npv_contract.mean():+.2f}")
print(z.reindex(z.change.abs().sort_values(ascending=False).index).head(8).round(2).to_string(index=False)); print(z[z.player.isin(["Max Pacioretty", "Tomas Tatar"])].round(2).to_string(index=False))
