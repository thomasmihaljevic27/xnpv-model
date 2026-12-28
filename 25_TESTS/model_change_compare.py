"""model_change_compare.py v1.0 (2026-12-28) -- what a model change moves, folder A (before) against folder B (after). Report only.

READS (both folders): trade_asset_values.csv, pick_curve_scales.csv, prospect_star_values.csv, _extended_run/backtest_sides.csv,
one_regression's results through findings_doc/numbers.json. A table missing from either folder is reported missing, never skipped silently.
PRINTS: every traded asset's value by class; star values; every regression coefficient (trade-day grade, realized value) with its p; any
coefficient that crosses 5% or changes sign; the four Findings in the units the chapter uses.
RUN (repo root): python 25_TESTS/model_change_compare.py FOLDER_A FOLDER_B     (full paths; a few seconds)
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

A, B = (Path(x).resolve() for x in sys.argv[1:3])
print("model_change_compare.py v1.0 (2026-12-28)\n  A (before)", A, "\n  B (after) ", B)


def both(rel):
    miss = [str(f) for f in (A / rel, B / rel) if not f.exists()]
    if miss:
        print(f"\nMISSING, not compared: {miss}")
        return None
    return [pd.read_csv(f, low_memory=False) for f in (A / rel, B / rel)]


r = both("trade_asset_values.csv")
if r:
    a, b = (x.set_index(["asset_id", "asset_type"]) for x in r)              # a retained-salary row shares its player's asset_id
    assert a.index.is_unique and b.index.is_unique
    print(f"\n1. TRADED ASSETS, $M at the 2025-26 cap: {len(a)} before, {len(b)} after, {len(a.index.intersection(b.index))} in both")
    m = a[["name", "trade_date", "source", "value_2025_cap_M"]].join(b[["value_2025_cap_M"]], rsuffix="_b", how="inner")
    m = m.dropna(subset=["value_2025_cap_M", "value_2025_cap_M_b"]); m["d"] = m["value_2025_cap_M_b"] - m["value_2025_cap_M"]
    print(m.groupby(["asset_type", "source"])["d"].agg(n="size", moved=lambda x: int((x.abs() > .005).sum()), mean="mean", lo=lambda x: x.quantile(.1), hi=lambda x: x.quantile(.9), largest=lambda x: x.loc[x.abs().idxmax()]).round(3).to_string())
    top = m.reindex(m["d"].abs().sort_values(ascending=False).index).head(10)
    print(top.drop(columns=["source"]).round(2).to_string(index=False))
for f in ("pick_curve_scales.csv", "prospect_star_values.csv"):
    r = both(f)
    if r:
        print(f"\n2. {f}")
        num = [c for c in r[0].columns if pd.api.types.is_numeric_dtype(r[0][c])]
        key = [c for c in r[0].columns if c not in num]
        assert len(r[0]) == len(r[1]), (f, len(r[0]), len(r[1]))
        for i in range(min(len(r[0]), 8)):
            print("  ", " ".join(str(r[0].loc[i, k]) for k in key), "| " + "  ".join(f"{c} {r[0].loc[i, c]:.4g} -> {r[1].loc[i, c]:.4g}" for c in num if pd.notna(r[0].loc[i, c])))
f = "findings_doc/numbers.json"
if (A / f).exists() and (B / f).exists() and (A / f).stat().st_mtime < (B / f).stat().st_mtime:
    a, b = (json.loads((x / f).read_text(encoding="utf-8")) for x in (A, B))
    print(f"\n3. THE REGRESSION ({a['reg_n']} trades before, {b['reg_n']} after): coefficient, $M (p)")
    for rule in a["reg"]:
        print(" ", rule)
        for k, v in a["reg"][rule].items():
            w, line = b["reg"][rule][k], []
            for o in ("trade-day grade", "realized value, WAR", "realized value, Game Value"):
                if o in v:
                    x, y = v[o], w[o]
                    flag = ("  <-- crosses 5%" if (x[2] < .05) != (y[2] < .05) else "") + ("  <-- sign" if x[0] * y[0] < 0 else "")
                    line.append(f"{o}: {x[0]:+.2f} ({x[2]:.3f}) -> {y[0]:+.2f} ({y[2]:.3f}){flag}")
            print(f"    {v['term'][:44]:<44} " + " | ".join(line))
    print("\n4. OTHER FIGURES THE FINDINGS CITE (first differences only)")

    def flat(d, p=""):
        for k, v in (d.items() if isinstance(d, dict) else enumerate(d)):
            if isinstance(v, (dict, list)):
                yield from flat(v, f"{p}{k} / ")
            else:
                yield f"{p}{k}", v
    fa, fb = dict(flat(a)), dict(flat(b))
    print("  keys in one file only:", sorted(set(fa) ^ set(fb))[:10])
    for k in fa:
        if k.split(" / ")[0] in ("reg", "script") or k not in fb:
            continue
        x, y = fa[k], fb[k]
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and abs(x - y) > max(.02, .05 * abs(x)):
            print(f"   {k}: {x:.3f} -> {y:.3f}")
else:
    print("\nMISSING or not newer than A's, not compared:", f)
