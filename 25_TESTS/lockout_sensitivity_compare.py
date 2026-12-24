"""lockout_sensitivity_compare.py v1.1 (2026-12-23) -- the old model (_lockout_off) beside the corrected one (_lockout_corrected): what moved.
GUARD: the run with the switch off must give the Findings' own figures back (30_OUTPUT/findings_doc/numbers.json, the laptop's
560-trade run); the largest gap is printed and a gap above 0.005 (the chapter prints two decimals) is listed.
A FINDING is significant at 5% with the same sign on trade day and on realized value (WAR), the main player rule (PROJECT_STATE).
Coefficients are in $M at the 2025-26 cap; shares divide by $95.5M. Writes nothing. python 25_TESTS/lockout_sensitivity_compare.py"""
import json
from pathlib import Path
import pandas as pd
R = Path(__file__).resolve().parents[1] / "30_OUTPUT"
CAP = 95.5
ld = lambda p: json.loads(p.read_text(encoding="utf-8"))
ref = ld(R / "findings_doc" / "numbers.json")
off, on = (ld(R / f"_lockout_{k}" / "findings_doc" / "numbers.json") for k in ("off", "corrected"))


def flat(x, p=""):
    if isinstance(x, dict):
        return {k2: v2 for k, v in x.items() for k2, v2 in flat(v, f"{p}/{k}").items()}
    if isinstance(x, list):
        return {k2: v2 for i, v in enumerate(x) for k2, v2 in flat(v, f"{p}[{i}]").items()}
    return {p: x}


a, b = flat(ref), flat(off)
num = [k for k in a if isinstance(a[k], (int, float)) and isinstance(b.get(k), (int, float))]
gap = sorted(((abs(a[k] - b[k]), k) for k in num), reverse=True)
print(f"GUARD, switch off against the chapter's figures: {len(num)} of {len([k for k in a if isinstance(a[k], (int, float))])} compared; "
      f"largest gap {gap[0][0]:.4f} ({gap[0][1]}); above 0.005: {sum(g > .005 for g, _ in gap)}")
for g, k in gap[:12]:
    if g > .005:
        print(f"    {k}: chapter {a[k]:.4f}, off {b[k]:.4f}")
print("trades in the regression: chapter", ref["reg_n"], "off", off["reg_n"], "on", on["reg_n"])

rows = []
for rule in off["reg"]:
    for v in off["reg"][rule]:
        for m in ("trade-day grade", "realized value, WAR"):
            o, n = off["reg"][rule][v][m], on["reg"][rule][v][m]
            rows.append([rule, off["reg"][rule][v]["term"], v, m, 100 * o[0] / CAP, o[2], 100 * n[0] / CAP, n[2]])
T = pd.DataFrame(rows, columns=["rule", "term", "v", "measure", "off", "p_off", "on", "p_on"])
M = T[T.rule == "main player rule"]
W = M.pivot(index=["v", "term"], columns="measure", values=["off", "p_off", "on", "p_on"])




F = {}
for s in ("off", "on"):
    d, r = "trade-day grade", "realized value, WAR"
    F[s] = [t for (v, t), w in W.iterrows() if w[(f"p_{s}", d)] < .05 and w[(f"p_{s}", r)] < .05 and w[(s, d)] * w[(s, r)] > 0]
print("\nFINDINGS (both regressions, 5%, same sign)\n  off:", F["off"], "\n  on: ", F["on"])
print("\nMain player rule, % of the cap a club [p]")
for (v, t), w in W.iterrows():
    x = "  ".join(f"{m.split(',')[0]:<16} {w[('off', m)]:+.2f} [{w[('p_off', m)]:.3f}] -> {w[('on', m)]:+.2f} [{w[('p_on', m)]:.3f}]"
                  for m in ("trade-day grade", "realized value, WAR"))
    print(f"  {t:<48}{x}")
flip = T[(T.p_off < .05) != (T.p_on < .05)]
print("\nCoefficients that cross the 5% line, either rule:", len(flip))
print(flip.round(3).to_string(index=False) if len(flip) else "")
print("\nSection 2: accuracy (off -> on)")
for k in ("s2",):
    fo, fn = flat(off[k]), flat(on[k])
    for q in fo:
        if isinstance(fo[q], (int, float)):
            print(f"  {q:<34}{fo[q]:>10.4f} {fn[q]:>10.4f}")
K = ["asset_id", "asset_type", "name", "trade_date", "value_2025_cap_M"]
A, B = (pd.read_csv(R / f"_lockout_{k}" / "trade_asset_values.csv")[K] for k in ("off", "corrected"))
# a retained-salary row shares its asset_id with the traded player: asset type and name are part of the key
X = A.merge(B, on=K[:-1], suffixes=("", "_on"), how="outer", indicator=True, validate="1:1")
assert (X._merge == "both").all(), "the two runs value different assets"
X["d"] = 100 * (X.value_2025_cap_M_on - X.value_2025_cap_M) / CAP
print("\nTraded assets, July 2017 to March 2022: change in value, % of the cap")
print(X.groupby("asset_type").d.agg(assets="size", mean="mean", mean_size=lambda s: s.abs().mean(), low="min", high="max").round(3).to_string())
print(X.reindex(X.d.abs().sort_values(ascending=False).index)[["name", "trade_date", "value_2025_cap_M", "value_2025_cap_M_on", "d"]].head(10).round(2).to_string(index=False))
print(X[X.name.str.contains("Pacioretty|Tatar|Suzuki|Boqvist", na=False)][["name", "trade_date", "value_2025_cap_M", "value_2025_cap_M_on", "d"]].round(3).to_string(index=False))

fa, fb = flat(off), flat(on)
q = [k for k in fa if isinstance(fa[k], float) and isinstance(fb.get(k), float)]
print(f"\nFigures of the Findings file, off -> on: {len(q)} decimals, {sum(round(fa[k], 2) != round(fb[k], 2) for k in q)} differ at two decimals; "
      f"largest move {max(abs(fa[k] - fb[k]) for k in q):.3f}")
print("  p-values are not separated here; signs that change on a figure above 0.05 in size:",
      sum(fa[k] * fb[k] < 0 and max(abs(fa[k]), abs(fb[k])) > .05 for k in q))
print("\nClause checks (Findings, Section 3): $M [p], off -> on")
for k in off["clause_checks"]:
    for m in ("trade-day grade", "realized value, WAR"):
        o, n = off["clause_checks"][k][m], on["clause_checks"][k][m]
        print(f"  {k:<40}{m:<22}{o[0]:+.2f} [{o[-1]:.3f}] -> {n[0]:+.2f} [{n[-1]:.3f}]")
for k in ("off", "on"):
    t = (R / f"_lockout_{k}" / "pick_curve_log.txt").read_text(encoding="utf-8")
    print(k, "star value ($M):", t.split("main, all eleven drafts:")[1].split("\n")[0].strip())
