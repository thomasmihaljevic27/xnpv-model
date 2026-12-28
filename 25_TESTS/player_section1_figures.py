"""player_section1_figures.py v1.1 (2026-12-28) -- the figures in Section 1 of "Valuing Players" (his own rate to aging).

WHY. Section 1 is rewritten (Thomas, 2026-12-28: "Start Section 1") on the corrected model (2012-13 counts as 48 games). The
worked example, the raw pattern and the aging figure came from October to December runs of the model before the correction.
READS, through production's own functions: the forecast at the 2018-19 and 2025-26 valuation seasons
(skater_forecast.ContractForecaster), and OUTPUT_DIR/forecast_standard_regressions_rows.csv (run that script first).
WRITES: OUTPUT_DIR/player_doc/section1.json, and prints every figure. The aging figure in the document is
model_doc_figures.py's: its data are the corrected model's (league curve within 0.0005, Pacioretty's path the same). Changes nothing in 20_CODE.
GUARDS: the starting level rebuilt from its parts equals the forecast's own rate.
RUN (repo root, under a minute): OUTPUT_DIR=<...>/30_OUTPUT/_lockout_corrected python 25_TESTS/player_section1_figures.py
"""
import contextlib, io, json, os, sys, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import aging_curve as AC
import forecast_config as C
import skater_forecast as SF

OUT = Path(os.environ["OUTPUT_DIR"]); (OUT / "player_doc").mkdir(exist_ok=True)
print("player_section1_figures.py v1.1 (2026-12-28) reads", OUT)
with contextlib.redirect_stdout(io.StringIO()):
    fc = SF.ContractForecaster()
    m, iset, p, a = fc.page(2018)
    m25 = fc.page(2025)[0]
R = {}
for nm in ("Max Pacioretty", "Tomas Tatar"):
    ck = AC.career_key(nm); ck = ck if ck in a.index else [k for k in a.index if str(k).startswith(ck)][0]
    row = a.loc[ck]; g = int(row.last_lag); al = int(row.age_last)
    cn, path = m._path(ck, row["pos"], float(al), g)
    start = SF.K_OWN * row.own_82 + (1 - SF.K_OWN) * cn + path[g]
    assert abs(start - float(p.loc[(ck, 0), "rate_82"])) < 1e-9, "GUARD: start"
    t = fc.table[(fc.table.career_key == ck) & fc.table.syr.between(2015, 2017)].sort_values("syr")
    M = m.curve_; P = M.players[ck]; ss = P["seasons"]
    idx = next(q for q, z in enumerate(ss) if z["age"] == al)
    lo = idx if not P["adjacent"].get(al, False) else max(0, idx - (AC.WIN - 1))
    mu, sd = M.stats[P["pos"]]
    tv = ((AC._profile(ss[lo: idx + 1], P["sm"][al]) - mu) / sd) * np.sqrt(M.fw)
    cand, wt = M._weights(tv, P["pos"], al, exclude=ck)
    lv = M.Lser[cand, al - M.AMIN]; ok = ~np.isnan(lv); o = np.argsort(-wt)[:5]
    R[nm] = dict(seasons=[(int(z.syr), int(z.GP), round(float(z.WAR_82), 3)) for z in t.itertuples()], own=float(row.own_82),
                 comps=float(cn), step=float(path[g]), start=float(start), age_last=al, gap=g,
                 candidates_other=int((M.names[cand] != ck).sum()), himself_in_pool=int((M.names[cand] == ck).sum()),
                 weight_sum=float(wt[ok].sum()), league=float(M.glevel[("D" if P["pos"] == "D" else "F", al)]),
                 weighted_mean=float((wt[ok] * lv[ok]).sum() / wt[ok].sum()),
                 top=[(str(M.names[cand[i]]), round(float(wt[i]), 3), round(float(lv[i]), 3)) for i in o],
                 path=[(al + g + k, round(float(p.loc[(ck, k), "rate_82"]), 3)) for k in range(6) if (ck, k) in p.index])
    print("\n" + nm); [print("  ", k, v) for k, v in R[nm].items()]
for lab, mm in (("2018-19", m), ("2025-26", m25)):
    c = mm.curve_
    R["curve " + lab] = dict(careers=len(c.players), departures=int(c.n_imputed), bandwidth={k: round(float(v), 3) for k, v in c.h_by_pos.items()},
        **{q: {int(k[1]) + 1: round(float(v), 3) for k, v in sorted(c.gdelta.items()) if k[0] == q and 19 <= k[1] <= 37} for q in "FD"})
    print("\ncurve", lab, R["curve " + lab])
# leaving the NHL (v1.1): the level and the next change of the players who left and of those who stayed, 2025-26 estimation.
# "level" and "change" are the curve's own: 50/30/20 averages of WAR per 82, seasons of 20+ games; a departure's next season is 0 WAR.
L = []
for ck, P in m25.curve_.players.items():
    ss = P["seasons"]
    for i, s in enumerate(ss):
        g = s["age"]
        if i + 1 < len(ss) and ss[i + 1]["age"] - g == 1:
            L.append((P["pos"], g + 1, "stayed", P["sm"][g], P["sm"][g + 1] - P["sm"][g]))
        elif (ck, g) in m25.curve_.imputed_:
            L.append((P["pos"], g + 1, "left", P["sm"][g], m25.curve_.imputed_[(ck, g)]))
L = pd.DataFrame(L, columns=["pos", "age", "what", "level", "change"]); left = L[L.what == "left"]
R["leaving"] = dict(left=len(left), left_level=float(left.level.mean()), stayed_level=float(L[L.what == "stayed"].level.mean()))
for lab, lo, hi in (("to 27", 0, 27), ("28 to 32", 28, 32), ("33 and over", 33, 60)):
    q = L[L.age.between(lo, hi)]
    R["leaving"][lab] = dict(with_departures=float(q.change.mean()), stayed_only=float(q[q.what == "stayed"].change.mean()), left=int((q.what == "left").sum()), n=len(q))
print("\nleaving", R["leaving"])
# the raw pattern: next to what they had done, by own rate (games-weighted, seasons played)
d = pd.read_csv(OUT / "forecast_standard_regressions_rows.csv").dropna(subset=["war82_0", "own_rate", "comps_level"])
av = lambda q, c: float(np.average(q[c], weights=q.gp_0))
R["pattern"] = []
for lab, q in d.groupby(pd.cut(d.own_rate, [-99, 0, 1, 2, 3, 99], right=False, labels=["below 0", "0 to 1", "1 to 2", "2 to 3", "3 or more"]), observed=True):
    R["pattern"].append((str(lab), len(q), round(av(q, "own_rate"), 2), round(av(q, "comps_level"), 2), round(av(q, "war82_0"), 2)))
print("\nraw pattern (own rate; n; own; comparable players; then did)"); [print("  ", x) for x in R["pattern"]]
print("   rows", len(d), "players", d.career_key.nunique(), "| next season below own rate, own >= 3:", round(float((d[d.own_rate >= 3].war82_0 < d[d.own_rate >= 3].own_rate).mean()), 3))
# season-to-season correlation
t = fc.table[["career_key", "syr", "GP", "WAR_82"]]; q = t[t.GP >= 20]; j = q.merge(q.assign(syr=q.syr - 1), on=["career_key", "syr"], suffixes=("", "_n"))
R["corr"] = dict(pairs=len(j), r=float(j.WAR_82.corr(j.WAR_82_n)), first=int(j.syr.min()), last=int(j.syr.max()) + 1); print("\ncorrelation", R["corr"])
(OUT / "player_doc" / "section1.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
