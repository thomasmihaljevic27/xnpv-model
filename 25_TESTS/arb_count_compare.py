"""arb_count_compare.py (2026-12-29) -- trade-day values with arbitration eligibility counted from games beside the model's.

Read-only. After arb_count_run.py's runs into 30_OUTPUT/_trial_arb_count (count) and _trial_arb_tag (check).
Values are each contract season's share of its own cap, stated in percent of the salary cap (value_cap26_M / 2025-26 cap).
"""
import os
from pathlib import Path
import pandas as pd

R = Path(__file__).resolve().parents[1] / "30_OUTPUT"
M, C, T = R / "_model_2026-12-29", R / "_trial_arb_count", R / "_trial_arb_tag"
X = "_extended_run"
for f in ("traded_player_values", "rights_values", "page_2017_values", "trade_asset_values", "trade_sides"):
    a, b = (pd.read_csv(d / X / f"{f}.csv", low_memory=False) for d in (M, T))
    pd.testing.assert_frame_equal(a, b, check_exact=False, rtol=1e-9, atol=1e-6)   # GUARD: the runner alone changes nothing
print("check run: all five outputs equal the model's")
CAP = 95.5                                                              # the 2025-26 salary cap, $M
END = "2022-03-28"                                                      # the declared window's last day
a, b = (pd.read_csv(d / X / "trade_asset_values.csv", low_memory=False) for d in (M, C))
assert (a["asset_id"].values == b["asset_id"].values).all() and (a["source"].fillna("") == b["source"].fillna("")).all()
a["old"], a["new"] = 100 * a["value_2025_cap_M"] / CAP, 100 * b["value_2025_cap_M"] / CAP
a["d"] = a["new"] - a["old"]
pl = a[a["source"].astype(str).str.startswith("player model")]
rest = a.drop(pl.index)
assert (rest["d"].fillna(0).abs() < 1e-9).all()                          # GUARD: nothing but player values can move
nid = pd.concat([pd.read_csv(M / X / f"{f}.csv", low_memory=False)[["asset_id", "nhl_id"]] for f in ("traded_player_values", "page_2017_values")])
pl = pl.merge(nid.drop_duplicates("asset_id"), on="asset_id", how="left", validate="one_to_one")

# the first control season read for each player at each page, from the runner's record of its reads, and what the club did
import sys
sys.path.insert(0, str(R.parent / "20_CODE"))
from dotenv import load_dotenv
load_dotenv(R.parent / ".env")
import skater_forward_projection as sfp
pp = pd.read_excel(sfp.F_PP_CONTRACTS, usecols=["nhl_id", "contract_end", "expiry_status", "arbitration_eligible"])
pp["season"] = pp["contract_end"].astype(str).str[:4].astype(int) + 1
kept = pp.drop_duplicates(["nhl_id", "season"], keep=False).set_index(["nhl_id", "season"])["expiry_status"]
c = pd.concat([pd.read_csv(C / X / f"arb_count_calls_{f}.csv") for f in ("traded_player_values", "rights_values", "page_2017_values")])
c = c[c["season"] >= c["t0"]].sort_values("season").drop_duplicates(["nhl_id", "t0"])
c["later"] = [kept.get((n, s)) for n, s in zip(c["nhl_id"], c["season"])]
pl = pl.merge(c.rename(columns={"t0": "valuation_page"}), on=["nhl_id", "valuation_page"], how="left")
for lab, d in (("all trades to 2026", pl), ("declared window", pl[pl["trade_date"] <= END])):
    ctl, ch = d[d["mark"].notna()], d[d["d"].abs() > 1e-6]
    print(f"\n{lab}: players valued {len(d)}; with control seasons {len(ctl)}; value changes for {len(ch)} "
          f"(up {(ch.d > 0).sum()}, down {(ch.d < 0).sum()}); mean over those with control seasons {ctl.d.mean():+.3f}% of cap")
    if len(ch):
        print("  size of a change, % of cap:", ch.d.abs().describe(percentiles=[.5, .9]).round(2).to_dict())
    print("  mark's rule and the count at the first control season:\n" + pd.crosstab(ctl["mark"], ctl["used_in_count"]).to_string())
    print("  by what the club later did:\n" + ctl.assign(changed=ctl.d.abs() > 1e-6, later=ctl.later.fillna("not known"))
          .groupby("later").agg(players=("d", "size"), changed=("changed", "sum"), mean_change=("d", "mean"), old=("old", "mean")).round(3).to_string())
print("\nlargest changes, % of the cap:")
print(pl.reindex(pl.d.abs().sort_values(ascending=False).index).head(20)[
    ["trade_date", "name", "old", "new", "d", "mark", "used_in_count", "need", "pro_seasons", "later"]].round(2).to_string(index=False))
s, t = (pd.read_csv(d / X / "trade_sides.csv") for d in (M, C))
s["d"] = 100 * (t["net_M"] - s["net_M"]) / CAP
s["flip"] = (s["net_M"] * t["net_M"] < 0)
for lab, d in (("all trades to 2026", s), ("declared window", s[s["trade_date"] <= END])):
    g = d.groupby("trade_id")["d"].apply(lambda x: x.abs().max())
    print(f"\nclub sides, {lab}: trades {len(g)}; trade-day value moves in {(g > 1e-6).sum()}; by more than 1% of the cap in {(g > 1).sum()}; "
          f"the club ahead changes in {d.loc[d.flip, 'trade_id'].nunique()}; correlation {d.net_M.corr(t.loc[d.index, 'net_M']):.4f}")

# the Findings, once the back-tests and findings_refresh.py --from 11 have run on the trial folder
if (C / "findings_refresh_log.txt").exists() and "--findings" in sys.argv:
    p, q = (pd.read_csv(d / X / "backtest_sides.csv") for d in (M, C))
    w = p["trade_date"] <= END
    for y, lab in (("net_M", "trade-day value"), ("out_net_M", "realized value")):
        print(f"\nclub sides, declared window, {lab}: sides moved {int(((q[y] - p[y]).abs() > 1e-6)[w].sum())} of {int(w.sum())}, "
              f"largest {100 * (q[y] - p[y])[w].abs().max() / CAP:.2f}% of the cap, correlation {p.loc[w, y].corr(q.loc[w, y]):.4f}")
    k = ["rule", "term", "outcome"]
    o = pd.read_csv(M / "one_regression.csv").merge(pd.read_csv(C / "one_regression.csv"), on=k, suffixes=("", "_c"), validate="one_to_one")
    assert (o["n_trades"] == o["n_trades_c"]).all()
    o["cross"] = (o["p"] < 0.05) != (o["p_c"] < 0.05)
    print(f"\nthe regression: {len(o)} coefficients; largest move {(o.estimate_c - o.estimate).abs().max():.3f} $M, "
          f"largest in its own standard errors {((o.estimate_c - o.estimate).abs() / o.se).max():.2f}; "
          f"sign changes {int((o.estimate * o.estimate_c < 0).sum())}; cross the 5% level {int(o.cross.sum())}")
    print(o[o.cross | (o.p < 0.05)][k + ["estimate", "p", "estimate_c", "p_c", "cross"]].round(3).to_string(index=False))
