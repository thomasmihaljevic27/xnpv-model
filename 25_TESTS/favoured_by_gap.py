"""
favoured_by_gap.py - how often the favoured club had a net gain, by the size of the gap the models predicted (Findings, Table 1).

Reads OUTPUT_DIR/backtest_sides.csv (backtest.py) and prints; writes nothing. The favoured club is backtest.py's test A: one row
a trade, the club with the highest trade-day xNPV, kept where that is above zero. A net gain is a realized NPV above zero, so a
trade whose realized NPV is exactly zero counts as no gain (printed beside). Thirds are equal thirds of those trades by the gap.
Intervals: 4,000 resamples of trades within each group, seed 20261230. Dollars are at the 2025-26 cap ($95.5M).
"""
import os
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
b = pd.read_csv(Path(os.environ["OUTPUT_DIR"]) / "backtest_sides.csv", low_memory=False)
b = b[b["complete"].astype(bool)]
f = b.loc[b.groupby("trade_id")["net_M"].idxmax()]
f = f[f["net_M"] > 0].copy()
f["gap"] = f["net_M"] / 95.5 * 100                      # percent of the 2025-26 cap
f["gain"] = f["out_net_M"] > 0
f["zero"] = f["out_net_M"].abs() < 1e-9
f["third"] = pd.qcut(f["gap"], 3, labels=["smallest", "middle", "largest"])
rng = np.random.default_rng(20261230)


def line(name, g):
    h = g["gain"].to_numpy(float)
    m = [rng.choice(h, len(h)).mean() for _ in range(4000)]
    print(f"{name:9s} n={len(g)} gap {g['gap'].min():.4f} to {g['gap'].max():.4f} | gain {h.mean():.3f} "
          f"[{np.percentile(m, 2.5):.3f}, {np.percentile(m, 97.5):.3f}] | realized exactly zero {int(g['zero'].sum())}, "
          f"without them {g.loc[~g['zero'], 'gain'].mean():.3f}")


print("favoured_by_gap.py v1.0 (2026-12-30)")
line("all", f)
for k, g in f.groupby("third", observed=True):
    line(k, g)
print(f"gap below 0.5% of the cap: {(f['gap'] < 0.5).mean():.3f}; three-club trades among the zeros: {int((f['zero'] & (f['n_clubs'] > 2)).sum())}")
