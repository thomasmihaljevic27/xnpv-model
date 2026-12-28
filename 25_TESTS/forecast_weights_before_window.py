"""forecast_weights_before_window.py -- would the 50/30/20 and 65/35 weights have been supported before the trades valued?

WHY (2026-12-28, the review of "Valuing Players"). The weights were chosen on the 2015-16 to 2021-22 valuation seasons, which
overlap the trades (2017-18 on), so the chapter's "no information from later seasons affects the forecast" is not true of them.
This fits Table 3's regressions (1), (3) and (4) on valuation seasons whose outcomes were complete before each trade season.
TEST ONLY: nothing in 20_CODE changes and no setting is chosen here.

INPUT: forecast_standard_regressions_rows.csv (OUTPUT_DIR), that script's own rows: weighted by games, clustered by player.
  before 2017-18: valuation seasons 2010-11 to 2016-17; then each later trade season's own set, up to 2021-22.
GUARD: on all rows it must return Table 3's recorded coefficients (forecast_standard_regressions.csv).
Also: what the intercept of regression (4) does to the starting level, by group of own rate (Table 2's groups).
Run: python 25_TESTS/forecast_weights_before_window.py   (seconds). Writes forecast_weights_before_window.csv.
"""
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parent))
from forecast_standard_regressions import wls            # the same estimator as Table 3

load_dotenv()
OUT = Path(os.environ["OUTPUT_DIR"])
D = pd.read_csv(OUT / "forecast_standard_regressions_rows.csv")
D = D[D.war82_0.notna()].copy()
D["net"] = D.war82_0 - D.aging_step
LAG, TWO = ["war82_lag1", "war82_lag2", "war82_lag3"], ["own_rate", "comps_level"]
SHARES = "0.3*war82_lag1 - 0.5*war82_lag2 = 0, 0.2*war82_lag2 - 0.3*war82_lag3 = 0"


def fit(d):
    a = d.dropna(subset=LAG)
    m, _ = wls(a, "war82_0", LAG, True, "gp_0")
    s = d.dropna(subset=TWO + ["aging_step"])
    n, _ = wls(s, "net", TWO, False, "gp_0")
    k, _ = wls(s, "net", TWO, True, "gp_0")
    sh = m.params[LAG] / m.params[LAG].sum()
    p = lambda q, h: float(q.wald_test(h, scalar=True).pvalue)
    return dict(n1=len(a), w1=sh.iloc[0], w2=sh.iloc[1], w3=sh.iloc[2], p_shares=p(m, SHARES), n3=len(s), own=n.params["own_rate"],
                own_se=n.bse["own_rate"], comps=n.params["comps_level"], comps_se=n.bse["comps_level"],
                p_blend=p(n, "own_rate = 0.65, comps_level = 0.35"), const4=k.params["const"], p_const4=k.pvalues["const"],
                own4=k.params["own_rate"], comps4=k.params["comps_level"], p_blend4=p(k, "own_rate = 0.65, comps_level = 0.35"))


print("forecast_weights_before_window.py v1.0; rows from", OUT)
rec = pd.read_csv(OUT / "forecast_standard_regressions.csv").set_index(["regression", "term"])["coef"]
al = fit(D)
b2 = "B2. Own rate and comparable players, no intercept (the model's form)"
assert abs(al["own"] - rec[(b2, "own_rate")]) < 1e-9 and abs(al["comps"] - rec[(b2, "comps_level")]) < 1e-9, "GUARD FAILED: not Table 3"
rows = [dict(sample="all, 2010-11 to 2021-22 (Table 3)", **al)]
for t in range(2017, 2022):
    rows.append(dict(sample=f"completed before {t}-{(t + 1) % 100}: 2010-11 to {t - 1}-{t % 100}", **fit(D[D.season < t])))
R = pd.DataFrame(rows)
R.to_csv(OUT / "forecast_weights_before_window.csv", index=False)
for r in rows:
    print(f"\n{r['sample']}\n  three seasons {100*r['w1']:.1f}/{100*r['w2']:.1f}/{100*r['w3']:.1f} (n {r['n1']:,}), 50/30/20 p = {r['p_shares']:.3f}"
          f"\n  no intercept: own {r['own']:.3f} ({r['own_se']:.3f}), comparable players {r['comps']:.3f} ({r['comps_se']:.3f}) (n {r['n3']:,}), 65/35 p = {r['p_blend']:.3f}"
          f"\n  intercept {r['const4']:+.3f} [p {r['p_const4']:.3f}]: own {r['own4']:.3f}, comparable players {r['comps4']:.3f}, 65/35 p = {r['p_blend4']:.3f}")
s = D.dropna(subset=TWO + ["aging_step"]).copy()
s["model"] = 0.65 * s.own_rate + 0.35 * s.comps_level + s.aging_step
s["reg4"] = al["const4"] + al["own4"] * s.own_rate + al["comps4"] * s.comps_level + s.aging_step
s["g"] = pd.cut(s.own_rate, [-99, 0, 1, 2, 3, 99], labels=["below 0", "0 to 1", "1 to 2", "2 to 3", "3 or more"], right=False)
av = lambda q, c: np.average(q[c], weights=q.gp_0)
print("\nmean WAR per 82, by own rate: observed / the model / with regression (4)'s intercept")
for g, q in s.groupby("g", observed=True):
    print(f"  {g:9s} n {len(q):5,}: {av(q,'war82_0'):+.3f} / {av(q,'model'):+.3f} / {av(q,'reg4'):+.3f}")
d = (s.reg4 - s.model).abs()
print(f"  the intercept moves the starting level by {d.mean():.3f} on average, {d.quantile(.95):.3f} at the 95th percentile, {d.max():.3f} at most")
rm = lambda c: float(np.sqrt(np.average((s.war82_0 - s[c]) ** 2, weights=s.gp_0)))
print(f"  RMSE: model {rm('model'):.4f}, with the intercept {rm('reg4'):.4f}")
