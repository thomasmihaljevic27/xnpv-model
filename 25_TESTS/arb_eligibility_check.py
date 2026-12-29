"""Can arbitration eligibility (CBA 12.1(a)) be counted from games instead of taken from PuckPedia's mark?

Read-only; changes nothing. Thomas, 2026-12-29, on "Valuing Players": "we have the ages of the players and the AHL data
and the puckpedia tags which reads to me like we can model this better?"

For every skater contract with a mark, the CBA count at the contract's last season is compared with the mark.
  need   4 / 3 / 2 / 1 professional seasons by signing age 18-20 / 21 / 22-23 / 24+ (age on September 15)
  season 10+ NHL games at any age; at 20+, 10+ games in NHL, AHL and ECHL together
  short seasons pro-rated as in rfa_terminal_value (6, 9 and 7 games)
ASSUMPTIONS: games come from the Elite Prospects cache (ep_cache), joined on PuckPedia's Elite Prospects id; a season
counts only from the entry-level signing year on (his first contract); European loans are not counted.
"""
import glob, os, sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parents[1] / ".env")
import skater_forward_projection as sfp                                   # noqa: E402
from rfa_terminal_value import ARB_NEED, ARB_GP, cba_age, signing_year    # noqa: E402
from skater_forward_projection import SkaterProjector                     # noqa: E402

cache = Path(os.environ["OUTPUT_DIR"]) / "ep_out" / "ep_cache"
games = []
for lg in ("ahl", "echl"):
    for f in glob.glob(str(cache / f"skaters_{lg}_*.csv")):
        d = pd.read_csv(f, usecols=["ep_player_id", "gp", "season"])
        d["lg"] = lg
        games.append(d)
g = pd.concat(games, ignore_index=True)
g["z"] = g["season"].str[:4].astype(int)
g["gp"] = pd.to_numeric(g["gp"], errors="coerce").fillna(0)
g = g.groupby(["ep_player_id", "z", "lg"], as_index=False)["gp"].sum()
wide = g.pivot_table(index=["ep_player_id", "z"], columns="lg", values="gp", aggfunc="sum", fill_value=0)
by_player = {p: d.droplevel(0) for p, d in wide.groupby(level=0)}
print("minor-league player-seasons:", {lg: int((g.lg == lg).sum()) for lg in ("ahl", "echl")})

# NHL games: the season table the forecast reads, reached from the contract id through the spine (as _arb_history does)
sp = SkaterProjector()
key = {int(c): sp.forecaster.career_of.get(n) for c, n in sp.spine.groupby("contract_id")["nk"].first().items()}
nhl_gp = {k: d.groupby("syr")["GP"].sum() for k, d in sp.forecaster.table.groupby("career_key")}

pp = pd.read_excel(sfp.F_PP_CONTRACTS)
pp = pp[(pp["position"].astype(str) != "Goaltender") & (~pp["position"].astype(str).str.upper().eq("G"))]
# one row a contract in this export: `season` is its first, `contract_end` its last
assert pp["contract_id"].is_unique or pp.groupby("contract_id")["contract_end"].nunique().max() == 1
last = (pp.drop_duplicates("contract_id")
        .dropna(subset=["arbitration_eligible", "eliteprospects_id", "birthdate"]))
last["end"] = last["contract_end"].astype(str).str[:4].astype(int)
last = last[last["end"].between(2018, 2025) & last["expiry_status"].isin(["RFA", "UFA no QO"])]

rows, no_games, no_sign = [], 0, 0
for r in last.itertuples():
    ck = key.get(int(r.contract_id))
    if ck is None:                      # the contract is not one the model values
        no_games += 1
        continue
    d = by_player.get(int(r.eliteprospects_id))
    d = d if d is not None else wide.iloc[0:0].droplevel(0)
    top = nhl_gp.get(ck, pd.Series(dtype=float))
    sy = signing_year(r.nhl_id)
    if sy is None:
        no_sign += 1
        continue
    age = cba_age(r.birthdate, sy)
    need = ARB_NEED(age)
    pro = {"nhl": 0, "all": 0}
    for z in sorted(set(d.index) | set(top.index)):
        if z < sy or z > r.end:
            continue
        floor = ARB_GP.get(z, 10)
        nhl = float(top.get(z, 0))
        x = d.loc[z] if z in d.index else {}
        every = nhl + x.get("ahl", 0) + x.get("echl", 0)
        old_enough = z - pd.Timestamp(r.birthdate).year >= 20      # 20 by December 31 of the season's first year
        pro["nhl"] += int(nhl >= floor)
        pro["all"] += int((every if old_enough else nhl) >= floor)
    rows.append({"contract_id": r.contract_id, "status": r.expiry_status, "level": r.contract_level, "name": f"{r.first_name} {r.last_name}", "age": age, "need": need, "sy": sy, "n": pro["all"], "length": r.length, "flag": int(r.arbitration_eligible), "end": r.end,
                 "nhl_only": int(pro["nhl"] >= need), "with_minors": int(pro["all"] >= need)})

o = pd.DataFrame(rows)
print(f"contracts ending 2018-19 to 2025-26, restricted: {len(last):,}; counted {len(o):,} "
      f"(not in the model {no_games}, no signing year {no_sign})")
print(f"marked eligible: {o.flag.mean():.1%}")
bad = o[o.with_minors != o.flag]
print("disagreements by signing age (rows: what the count says):")
print(pd.crosstab(bad.with_minors, bad.age.clip(18, 25)).to_string())
print("short by / over by (count minus need):", (bad.n - bad.need).value_counts().sort_index().to_dict())
for c in ("nhl_only", "with_minors"):
    agree = (o[c] == o.flag).mean()
    print(f"{c:12s} agrees {agree:.1%}; count says eligible, mark says not: {int(((o[c] == 1) & (o.flag == 0)).sum())}; "
          f"mark says eligible, count says not: {int(((o[c] == 0) & (o.flag == 1)).sum())}")

# PuckPedia's mark can follow the expiry label (a club that did not qualify him), so each label and contract level apart
for by in ("status", "level"):
    for k, d in o.groupby(by):
        print(f"{by} {k}: {len(d):,} contracts, marked eligible {d.flag.mean():.1%}, count with minors agrees {(d.with_minors == d.flag).mean():.1%} "
              f"(count yes, mark no {int(((d.with_minors == 1) & (d.flag == 0)).sum())}; mark yes, count no {int(((d.with_minors == 0) & (d.flag == 1)).sum())})")
