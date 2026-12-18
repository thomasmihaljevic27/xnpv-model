"""
traded_pick_values.py -- what each traded draft pick was worth when it was traded.

SPECIFICATION: 00_STATE/MODEL_DIRECTIVES.md directive 6 (decided 2026-10-09).
  value = STAR VALUE x Bacon's star probability for the pick's slot,
  with the slot known as follows:
  * THE NEXT DRAFT'S PICK, traded during or after that draft's regular season
    (at least one regular-season game played before the trade date): the slot
    the original team's place in the standings on the trade date gives
    [meeting 2026-10-09: "assume whatever position that draft pick was the
    moment we agreed to the trade"]. Standings by points percentage (two points
    a win, one for an overtime or shootout loss; ties by more wins, then team
    code), worst first; slot = (round - 1) x teams in that draft + place.
    NOT MODELLED: the lottery, playoff results reordering playoff teams,
    compensatory or forfeited picks. Once the regular season is over, the
    standings on the trade date are the final standings.
  * THE NEXT DRAFT'S PICK traded before that season's first game, and ANY LATER
    DRAFT'S PICK: the average star chance over the round's slots for that
    draft's number of teams [meeting 2026-10-09: "take the average value of a
    draft pick in that round"].
  * A PICK TRADED DURING ITS OWN DRAFT (between the draft's first and last day):
    its actual slot, which is known on the draft floor (v1.1; v1.0 treated a draft
    as over once its first day had passed and left 155 such picks unvalued).
  "The next draft" is the first draft whose last day is on or after the trade date (draft
  dates from the cached NHL draft records: the 2020 draft was in October and the
  2021 draft in late July, so picks for them were still being traded after July 1).
  * STAR VALUE (v1.2, Thomas 2026-10-09): one value for every year, pick_curve.py's
    main star value (all eleven drafts), with its sensitivity (without 2015 and 2016)
    beside it. v1.0-v1.1 used a trade-season scale, retired. Trades from 2017-07-01 (the
    trade study's period; trade season = the season starting July 1 on or before).
  * CONDITIONAL picks (trades.db is_conditional) are valued as if unconditional
    and flagged; resolving them (met or not) is a separate, owed step.

INPUTS: OUTPUT_DIR/pick_curve_scales.csv (pick_curve.py), SOURCE_DIR/trades.db,
SOURCE_DIR/games.csv (regular-season results, 2017-18 on), SOURCE_DIR/
draft_slot_baseline.csv, OUTPUT_DIR/draft_raw/draft_YYYY.json (draft dates and
teams per round, cached by draft_pick_linkage.py).
OUTPUTS: OUTPUT_DIR/traded_pick_values.csv, OUTPUT_DIR/traded_pick_values_log.txt.

Run from the repo root:  python 20_CODE/traded_pick_values.py
"""

import json
import os
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv

SCRIPT_VERSION = "traded_pick_values.py v1.3 (2026-12-18)"
load_dotenv()
SOURCE_DIR, OUTPUT_DIR = Path(os.environ["SOURCE_DIR"]), Path(os.environ["OUTPUT_DIR"])
LOG = []


def log(s=""):
    print(s)
    LOG.append(str(s))


log(SCRIPT_VERSION)
F = {"scales": OUTPUT_DIR / "pick_curve_scales.csv", "trades": Path(os.environ.get("XNPV_TRADES_DB") or SOURCE_DIR / "trades.db"),   # as trade_page.ledger_path()
     "games": SOURCE_DIR / "games.csv", "bacon": SOURCE_DIR / "draft_slot_baseline.csv"}
for k, p in F.items():
    log(f"  input {k}: {p.resolve()}  (modified {pd.Timestamp(p.stat().st_mtime, unit='s'):%Y-%m-%d %H:%M})")
curve_log = (OUTPUT_DIR / "pick_curve_log.txt").read_text(encoding="utf-8").splitlines()[0]
log(f"  scales from: {curve_log}")

# ---- drafts: first day and teams per round, from the cached NHL draft records -------------------
DRAFT_DAY, DRAFT_END, TEAMS, SLOT_BY_ORIGIN = {}, {}, {}, {}
for f in sorted((OUTPUT_DIR / "draft_raw").glob("draft_*.json")):
    rows = json.loads(f.read_text(encoding="utf-8"))["data"]
    y = int(f.stem.split("_")[1])
    DRAFT_DAY[y] = pd.Timestamp(min(r["draftDate"] for r in rows))
    DRAFT_END[y] = pd.Timestamp(max(r["draftDate"] for r in rows))
    TEAMS[y] = sum(1 for r in rows if r["roundNumber"] == 1)
    # v1.3 (2026-12-18; Thomas: "What's the issue with the pick?"): the selection made with each original team's pick,
    # keyed (draft, round, original team) on the first club in the NHL record's teamPickHistory ("TOR-UTA-TBL-SEA-PHI").
    # A key held twice (two picks of one origin in one round) is dropped, never guessed.
    for r in rows:
        hist = str(r.get("teamPickHistory") or "")
        k = (y, int(r["roundNumber"]), hist.split("-")[0])
        if hist:
            SLOT_BY_ORIGIN[k] = None if k in SLOT_BY_ORIGIN else int(r["overallPickNumber"])
LAST_KNOWN = max(DRAFT_DAY)


def draft_day(y):
    return DRAFT_DAY.get(y, pd.Timestamp(y, 6, 26))   # drafts beyond the cache: late June (only for ordering)


def draft_end(y):
    return DRAFT_END.get(y, pd.Timestamp(y, 6, 27))


def teams(y):
    return TEAMS.get(y, TEAMS[LAST_KNOWN])           # 32 from 2021


bacon = pd.read_csv(F["bacon"]).set_index("draft_pick")["p_star"]

FILLED = []


def actual_slot(r):
    """The selection made with the pick: the ledger's pick_number, or, where the ledger has none and the draft has been
    held (the ledger is CapFriendly's 2024 archive, so it cannot know the 2025 draft), the NHL draft record's selection
    for that draft, round and original team. A conditional pick is filled only as conveyed in the ledger's record; each
    fill is logged for checking against the trade's condition (2022-02-19 ARI-TOR: Arizona kept the 2025 2nd)."""
    if pd.notna(r.pick_number):
        return r.pick_number
    k = (int(r.pick_year), int(r.pick_round), str(r.pick_original_team))
    slot = SLOT_BY_ORIGIN.get(k)
    if slot is not None:
        FILLED.append(f"{r.trade_date} {k[0]} round {k[1]} ({k[2]}): overall {slot}"
                      + (" [conditional]" if r.is_conditional else ""))
    return slot


def round_average(y, rnd):
    n = teams(y)
    slots = range((rnd - 1) * n + 1, rnd * n + 1)
    return float(np.mean([bacon[s] for s in slots if s in bacon.index]))


# ---- standings on a date ------------------------------------------------------------------------
games = pd.read_csv(F["games"])
games = games[games["game_type"] == 2].copy()
games["date"] = pd.to_datetime(games["game_date"])


def standings(season_label, on):
    """Teams of one regular season ranked worst first by points percentage, from games before `on`."""
    g = games[(games["season"] == season_label) & (games["date"] < on)]
    if g.empty:
        return None
    rec = {}
    for r in g.itertuples():
        home_won = r.home_score > r.away_score
        for team, won in ((r.home_team, home_won), (r.away_team, not home_won)):
            w, l, otl = rec.get(team, (0, 0, 0))
            if won:
                w += 1
            elif r.last_period in ("OT", "SO"):
                otl += 1
            else:
                l += 1
            rec[team] = (w, l, otl)
    t = pd.DataFrame([(k, *v) for k, v in rec.items()], columns=["team", "w", "l", "otl"])
    t["gp"] = t["w"] + t["l"] + t["otl"]
    t["pts_pct"] = (2 * t["w"] + t["otl"]) / (2 * t["gp"])
    t = t.sort_values(["pts_pct", "w", "team"], ascending=[True, True, True]).reset_index(drop=True)
    t["place"] = t.index + 1
    return t.set_index("team")


# ---- the traded picks -------------------------------------------------------------------------------
scales = pd.read_csv(F["scales"])
STAR_MAIN = float(scales.loc[scales["scale_kind"] == "main", "scale_M"].iloc[0])
STAR_SENS = float(scales.loc[scales["scale_kind"] == "sensitivity", "scale_M"].iloc[0])
log(f"  star value: main {STAR_MAIN:.2f}, sensitivity (without 2015 and 2016) {STAR_SENS:.2f}")
con = sqlite3.connect(F["trades"])
p = pd.read_sql("select a.asset_id, a.trade_id, a.pick_year, a.pick_round, a.pick_original_team, a.pick_number, "
                "a.is_conditional, a.raw_text, t.trade_date from trade_assets a join trades t using(trade_id) "
                "where a.asset_type = 'pick'", con)
p["date"] = pd.to_datetime(p["trade_date"])
p["trade_season"] = np.where(p["date"].dt.month >= 7, p["date"].dt.year, p["date"].dt.year - 1)
p = p[p["date"] >= "2017-07-01"].copy()
log(f"\npicks traded from 2017-07-01 present in trades.db: {len(p)} "
    f"(trades.db ends {pd.read_sql('select max(trade_date) m from trades', con)['m'][0]})")

cache = {}
out = []
for r in p.itertuples():
    day = r.date.normalize()
    nxt = min(y for y in list(DRAFT_DAY) + [LAST_KNOWN + k for k in range(1, 6)] if draft_end(y) >= day)
    y, rnd = int(r.pick_year), int(r.pick_round)
    method, slot, place, star = None, None, None, None
    if y < nxt:
        method = "draft already held"                 # the pick was used before the trade; not valued
    elif y == nxt and draft_day(y) <= day and pd.notna(r.pick_number):
        slot = int(r.pick_number)
        star = float(bacon[slot])
        method = "actual slot (traded during the draft)"
    elif y == nxt:
        key = (int(f"{y - 1}{y}"), day)                 # games.csv stores the season as 20172018
        if key not in cache:
            cache[key] = standings(*key)
        st = cache[key]
        if st is None:
            method = "round average (before the season's first game)"
        elif r.pick_original_team not in st.index:
            method = "round average (original team not in the standings)"
        else:
            place = int(st.loc[r.pick_original_team, "place"])
            slot = (rnd - 1) * teams(y) + place
            star = float(bacon[slot])
            method = "slot on the trade date"
    else:
        method = "round average (a later draft)"
    if method.startswith("round average"):
        star = round_average(y, rnd)
    out.append({"asset_id": r.asset_id, "trade_id": r.trade_id, "trade_date": r.trade_date,
                "trade_season": r.trade_season, "pick_year": y, "pick_round": rnd,
                "original_team": r.pick_original_team, "conditional": bool(r.is_conditional),
                "method": method, "standings_place": place, "projected_slot": slot,
                "actual_slot": actual_slot(r), "star_chance": star,
                "value_M": None if star is None else STAR_MAIN * star,
                "value_sensitivity_M": None if star is None else STAR_SENS * star})
v = pd.DataFrame(out)

log(f"\nSELECTIONS FILLED FROM THE NHL DRAFT RECORDS (no pick_number in the ledger): {len(FILLED)}")
for line in FILLED:
    log("  " + line)

log("\nHOW EACH PICK WAS VALUED")
g = v.groupby("method").agg(picks=("asset_id", "size"), value_M=("value_M", "sum"),
                            sensitivity_M=("value_sensitivity_M", "sum"))
log(g.round(1).to_string())
vv = v[v["value_M"].notna()]
log(f"  total: ${vv['value_M'].sum():,.1f}M; sensitivity ${vv['value_sensitivity_M'].sum():,.1f}M "
    f"({100 * (vv['value_sensitivity_M'].sum() / vv['value_M'].sum() - 1):+.1f}%); conditional picks among them: "
    f"{int(vv['conditional'].sum())}")
log("\nBY ROUND (mean $M a pick)")
log(vv.groupby("pick_round")["value_M"].agg(["size", "mean", "min", "max"]).round(2).to_string())

slot = v[v["method"] == "slot on the trade date"]
if len(slot):
    gap = (slot["projected_slot"] - slot["actual_slot"]).abs()
    log(f"\nPROJECTED AGAINST ACTUAL SLOT ({len(slot)} picks valued on the trade-date standings): "
        f"median miss {gap.median():.0f} slots, mean {gap.mean():.1f}; within 3 slots: {int((gap <= 3).sum())}")
    first = slot[slot["pick_round"] == 1]
    if len(first):
        fg = (first["projected_slot"] - first["actual_slot"]).abs()
        log(f"  first-round picks ({len(first)}): median miss {fg.median():.0f}, largest {fg.max():.0f}")

v.to_csv(OUTPUT_DIR / "traded_pick_values.csv", index=False)
(OUTPUT_DIR / "traded_pick_values_log.txt").write_text("\n".join(LOG), encoding="utf-8")
log(f"\nwrote traded_pick_values.csv and its log in {OUTPUT_DIR}")
