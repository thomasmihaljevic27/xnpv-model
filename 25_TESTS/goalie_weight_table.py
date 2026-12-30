"""goalie_weight_table.py v1.0 (2026-12-29) -- Table A4 of Valuing Players: the forecast error at each weight on a goaltender's trailing WAR.

The forecast is weight x trailing WAR + (1 - weight) x LEAGUE_AVG, as in goalie_value_engine.py, before the age term. The rows are those of
its estimate_lambda(): seasons of 20 or more games with an earlier NHL season (928, 183 goaltenders). Nothing is estimated on the rows, so
the RMSE is over all of them at once (estimate_lambda averages the same squared errors over player folds; both are lowest at 40%).
Prints both samples: every season, and the seasons through 2021-22 (the trades' window). Set OUTPUT_DIR to the model folder first."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
from dotenv import load_dotenv                       # noqa: E402
load_dotenv(Path(__file__).resolve().parents[1] / ".env")
import numpy as np                                   # noqa: E402
import goalie_value_engine as G                      # noqa: E402

lut, gp = G.goalie_war_lut(True)                     # season WAR, short seasons prorated
rows = []
for k in lut.index:                                  # k = (goaltender, season start)
    if gp.get(k, 0) >= 20:
        trailing, _ = G.cascade(k[0], k[1], lut, True)
        if trailing is not None:
            rows.append((k[0], k[1], trailing, float(lut.loc[k])))
name, yr, t, a = map(np.array, zip(*rows))
assert len(rows) == 928 and len(set(name)) == 183, (len(rows), len(set(name)))
for label, m in (("all seasons", yr < 9999), ("through 2021-22", yr <= 2021)):
    r = {round(w, 2): float(np.sqrt(((w * t[m] + (1 - w) * G.LEAGUE_AVG - a[m]) ** 2).mean())) for w in np.arange(0, 1.001, 0.05)}
    print(f"{label}: {int(m.sum())} seasons, lowest at {min(r, key=r.get):.0%}")
    print("   " + "  ".join(f"{w:.0%} {v:.3f}" for w, v in r.items()))
