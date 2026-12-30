"""
favoured_by_gap.py - Table 1 of Findings: does trade-day xNPV predict realized NPV, for all trades and by the size of the
predicted gap?

Reads OUTPUT_DIR/backtest_sides.csv (backtest.py) and prints; writes nothing.
Sample (Thomas, 2026-12-30: "removing trades where the gap was exactly 0"): complete trades, less those whose predicted gap is
exactly zero (no favoured club) and those whose realized gap is exactly zero (no club gained). The favoured club is backtest.py's
test A: the club with the highest trade-day xNPV. Thirds are equal thirds of the trades left, by the favoured club's trade-day xNPV.
Slope: realized on trade-day xNPV, no intercept, each club's side a row. R-squared: the squared correlation, same rows.
Intervals: 2,000 resamples of trades within each group, seed 20261230. Dollars are at the 2025-26 cap ($95.5M).
v1.1 (2026-12-30): R-squared and the slope by group, the zero trades left out. v1.0 counted a realized zero as no gain (57.5%).
"""
import os
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
b = pd.read_csv(Path(os.environ["OUTPUT_DIR"]) / "backtest_sides.csv", low_memory=False)
b = b[b["complete"].astype(bool)]
f = b.loc[b.groupby("trade_id")["net_M"].idxmax()].set_index("trade_id")
no_pred = f["net_M"].abs() < 1e-9
big = b.assign(a=b["out_net_M"].abs()).groupby("trade_id")["a"].max()        # zero for every club, three-club trades included
no_real = big.reindex(f.index) < 1e-9
print("favoured_by_gap.py v1.1 (2026-12-30)")
print(f"complete trades {len(f)}; predicted gap zero {int(no_pred.sum())}; realized gap zero {int(no_real.sum())}; either {int((no_pred | no_real).sum())}")
f = f[~(no_pred | no_real)].copy()
f["gap"] = f["net_M"] / 95.5 * 100
f["third"] = pd.qcut(f["gap"], 3, labels=["smallest", "middle", "largest"])
rows = {t: g[["net_M", "out_net_M"]].to_numpy() for t, g in b[b["trade_id"].isin(f.index)].groupby("trade_id")}
rng = np.random.default_rng(20261230)


def stats(ids):
    d = np.concatenate([rows[t] for t in ids])
    x, y = d[:, 0], d[:, 1]
    return np.mean([won[t] for t in ids]), (x * y).sum() / (x * x).sum(), np.corrcoef(x, y)[0, 1] ** 2


won = (f["out_net_M"] > 0).to_dict()
for name, g in [("all", f)] + list(f.groupby("third", observed=True)):
    ids = np.array(g.index)
    est = stats(ids)
    bt = np.array([stats(rng.choice(ids, len(ids))) for _ in range(2000)])
    lo, hi = np.percentile(bt, [2.5, 97.5], axis=0)
    p = [min(1.0, 2 * min((bt[:, k] <= n).mean(), (bt[:, k] >= n).mean())) for k, n in ((0, 0.5), (1, 0.0))]
    print(f"{name:9s} n={len(g)} gap {g['gap'].min():.4f} to {g['gap'].max():.4f} | gain {est[0]:.3f} [{lo[0]:.3f}, {hi[0]:.3f}] p={p[0]:.3f} | "
          f"slope {est[1]:.3f} [{lo[1]:.3f}, {hi[1]:.3f}] p={p[1]:.3f} | R2 {est[2]:.3f} [{lo[2]:.3f}, {hi[2]:.3f}]")
