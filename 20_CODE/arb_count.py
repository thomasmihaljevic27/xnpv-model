"""arb_count.py v1.1 -- salary arbitration eligibility counted from a player's professional games (CBA 2013, Section 12.1(a)).

ADOPTED (Thomas, 2026-12-29: "Yes, switch it"), in place of PuckPedia's `arbitration_eligible` mark. The mark is made when the
contract ends and appears to follow what the club then did with the player (STANDING_FLAGS, "PuckPedia's arbitration eligibility
mark"), so a trade valued before that day read something recorded after it. The count reads only seasons before the valuation.

THE RULE. eligible(nhl_id, season, t0, mark_rule) answers: is he eligible in control season `season`, as known at the start of
valuation season `t0`?
  need     4 / 3 / 2 / 1 professional seasons by his age (18-20 / 21 / 22-23 / 24+) on September 15 of the year he signed his
           entry-level contract (rfa_terminal_value.ARB_NEED, cba_age, signing_year)
  counted  a season from the signing year up to t0 - 1 with 10+ games (6, 9 and 7 in the short seasons, ARB_GP): NHL games
           alone at 18 and 19; NHL + AHL + ECHL games together from the season he is 20 by December 31
  ahead    every season from t0 up to the control season counts as played, as arb_eligible() has it
WHO CALLS IT: rfa_terminal_value (skaters' control seasons), contract_npv (goaltenders'), rights_values (goaltenders' rights) and
backtest (realized control seasons, where t0 is the season itself). Since v1.1 pick_curve.py and backtest's copies of its cost chain
call drafted_seasons(), the same count on the seasons those scripts carry (Thomas, 2026-12-29: "I believe this was an omission on
your part. The pics should have been adjusted."); until then they counted NHL games only.
ASSUMPTIONS. European loans are not counted. Where he has no signing year, birthdate or Elite Prospects id, the caller's rule from
the mark stands (`mark_rule`): 25 of the 596 readings behind the trades to March 2022.
DATA: NHL games from SOURCE_DIR/nhl_gamelogs.sqlite by NHL id from 2017-18 (its first season), before it the games column of the WAR
files (skaters by NHL id, goaltenders by name); AHL and ECHL games from OUTPUT_DIR/ep_out (its parent's in _extended_run),
joined on PuckPedia's Elite Prospects id, else ep_nhl_bridge.csv.
MEASURED BEFORE ADOPTION by 25_TESTS/arb_count_run.py, which patched these lines in memory (git 2db1f30).
"""
import glob
import os
import sqlite3
from pathlib import Path

import pandas as pd

SCRIPT_VERSION = "arb_count.py v1.1 (2026-12-29)"
FIRST_LOG_SEASON = 2017
_D = None


def _ep_folder():
    out = Path(os.environ["OUTPUT_DIR"]).resolve()
    for f in (out / "ep_out", out.parent / "ep_out"):
        if (f / "ep_cache").is_dir():
            return f
    raise FileNotFoundError(f"no ep_out/ep_cache in {out} or its parent: the AHL and ECHL games are needed to count seasons")


def _load():
    """Games a season by player: {'nhl': {nhl_id: {season: games}}, 'minor': {ep_id: {season: games}}, 'bd': .., 'ep': ..}"""
    import skater_forward_projection as sfp
    from contract_source import read_goalie_war
    from player_season_table import norm_name
    src, ep_dir, nhl, minor = Path(os.environ["SOURCE_DIR"]), _ep_folder(), {}, {}
    con = sqlite3.connect(src / "nhl_gamelogs.sqlite")
    for t in ("skater_games", "goalie_games"):                      # regular season only (game_type 2)
        q = pd.read_sql(f"select s.player_id p, cast(substr(g.season,1,4) as int) z, count(distinct g.game_id) n from {t} s "
                        "join games g using(game_id) where g.game_type = 2 group by 1, 2", con)
        for p, z, n in q.itertuples(index=False):
            d = nhl.setdefault(int(p), {})
            d[int(z)] = d.get(int(z), 0) + int(n)
    con.close()
    pp = pd.read_excel(sfp.F_PP_CONTRACTS, usecols=["nhl_id", "first_name", "last_name", "position", "eliteprospects_id", "birthdate"])
    # before the logs: the WAR files' games (a goaltender by name, his id from the PuckPedia export)
    w = pd.read_csv(Path(os.environ["OUTPUT_DIR"]) / "WAR_with_age.csv", usecols=["Season", "GP", "nhl_id"]).dropna()
    rows = [(int(p), 2000 + int(str(s)[:2]), g) for s, g, p in w[["Season", "GP", "nhl_id"]].itertuples(index=False)]
    pg = pp[pp["position"].astype(str).str.upper().str.startswith("G")].drop_duplicates("nhl_id")
    gid = {norm_name(f"{a} {b}"): int(i) for a, b, i in zip(pg["first_name"], pg["last_name"], pg["nhl_id"])}
    gw = read_goalie_war(src / "Goalies_WAR.csv", usecols=["Goalie", "Season", "GP"])
    rows += [(gid[norm_name(a)], 2000 + int(str(s)[:2]), g) for a, s, g in gw[["Goalie", "Season", "GP"]].itertuples(index=False)
             if norm_name(a) in gid]
    for p, z, g in rows:
        if z < FIRST_LOG_SEASON:
            d = nhl.setdefault(p, {})
            d[z] = d.get(z, 0) + float(g)
    files = [f for lg in ("ahl", "echl") for f in glob.glob(str(ep_dir / "ep_cache" / f"*_{lg}_*.csv"))]
    assert len(files) >= 80, f"{len(files)} AHL and ECHL season files in {ep_dir}; skaters and goaltenders, 2006-07 on, are 80"
    for f in files:
        d = pd.read_csv(f, usecols=["ep_player_id", "gp", "season"])
        d["gp"] = pd.to_numeric(d["gp"], errors="coerce").fillna(0)
        for p, g, s in d.dropna(subset=["ep_player_id"])[["ep_player_id", "gp", "season"]].itertuples(index=False):
            m = minor.setdefault(int(p), {})
            m[int(s[:4])] = m.get(int(s[:4]), 0) + g
    br = pd.read_csv(ep_dir / "ep_nhl_bridge.csv").dropna(subset=["nhl_id_final"])
    ep = {int(a): int(b) for a, b in zip(br["nhl_id_final"], br["ep_player_id"])}
    ep.update({int(a): int(b) for a, b in zip(pp["nhl_id"], pp["eliteprospects_id"]) if pd.notna(b)})
    bd = {int(a): pd.Timestamp(b) for a, b in zip(pp["nhl_id"], pp["birthdate"]) if pd.notna(b)}
    return {"nhl": nhl, "minor": minor, "bd": bd, "ep": ep}


def pro_seasons(nhl_id, season, t0):
    """(seasons he needs, seasons he has by `season` as known at t0), or None when they cannot be counted."""
    global _D
    from rfa_terminal_value import ARB_GP, ARB_NEED, cba_age, signing_year
    if nhl_id is None or pd.isna(nhl_id):
        return None
    if _D is None:
        _D = _load()
    nid, season, t0 = int(nhl_id), int(season), int(t0)
    sy, bd, ep = signing_year(nid), _D["bd"].get(nid), _D["ep"].get(nid)
    if sy is None or bd is None or ep is None:
        return None
    nhl, minor = _D["nhl"].get(nid, {}), _D["minor"].get(ep, {})
    have = sum(1 for z in range(sy, t0)
               if nhl.get(z, 0) + (minor.get(z, 0) if z - bd.year >= 20 else 0) >= ARB_GP.get(z, 10))
    return ARB_NEED(cba_age(bd, sy)), have + max(0, season - t0)


def drafted_seasons(gp_by_season, before, nhl_id, birth, signed):
    """v1.1: a drafted (or undrafted) player's professional seasons before season `before`, for the pick curve's cost chain.
    gp_by_season: {start year: NHL games} as the caller holds them (the WAR files). The rule is pro_seasons': AHL and ECHL games are
    added from the year he signed, in seasons he is 20 or older by December 31. Without a signing year, birthdate or Elite Prospects
    id his NHL games alone are counted, as before v1.1."""
    global _D
    from rfa_terminal_value import ARB_GP
    minor = {}
    if not any(x is None or pd.isna(x) for x in (nhl_id, birth, signed)):
        if _D is None:
            _D = _load()
        ep = _D["ep"].get(int(nhl_id))
        if ep is not None:
            by = pd.Timestamp(birth).year
            minor = {z: g for z, g in _D["minor"].get(ep, {}).items() if z >= int(signed) and z - by >= 20}
    nhl = {int(z): float(g) for z, g in dict(gp_by_season).items()}
    return sum(1 for z in set(nhl) | set(minor)
               if z < before and nhl.get(z, 0) + minor.get(z, 0) >= ARB_GP.get(z, 10))


def eligible(nhl_id, season, t0, mark_rule):
    """The rule in force. mark_rule is what PuckPedia's mark gives, used only for a player who cannot be counted."""
    c = pro_seasons(nhl_id, season, t0)
    return bool(mark_rule) if c is None else c[1] >= c[0]
