"""arb_count_run.py v1.0 (2026-12-29) -- runs one script of the trade chain with arbitration eligibility counted from games.

ADOPTED the same day (Thomas: "Yes, switch it"): the count is 20_CODE/arb_count.py. This runner reproduces its trial, and "tag" the old model,
only from git 2db1f30. SENSITIVITY ONLY; the model is not changed (Thomas, 2026-12-29: "Measure it"). PuckPedia's eligibility mark appears to follow
what the club later did with the player (arb_eligibility_check.py), so it may let a trade-day value see the outcome. This
runner leaves 20_CODE as it is: it loads the four files that read the mark, adds one line after each place it is read, and
runs the script named on the command line on them.
    python 25_TESTS/arb_count_run.py {count|tag} 20_CODE/traded_player_values.py
  count  eligible once his professional seasons reach the CBA 12.1(a) need (4 / 3 / 2 / 1 by signing age 18-20 / 21 / 22-23 /
         24+). A season before the valuation season counts with 10+ games (6, 9 and 7 in the short seasons): NHL games at
         18-19, NHL + AHL + ECHL games from the season he is 20 by December 31. Seasons from the valuation season on count as
         played, as rfa_terminal_value.arb_eligible has it. Nothing dated on or after the valuation season is read.
  tag    the model's own rule, through the same added lines (the check that the runner changes nothing by itself)
ASSUMPTIONS: NHL games from nhl_gamelogs.sqlite by NHL id (before 2017-18, the WAR files' games); AHL and ECHL games from the Elite Prospects cache (skaters and
goaltenders), joined on PuckPedia's Elite Prospects id, else ep_nhl_bridge.csv; seasons count from the entry-level signing
year (elc_signing_dates.csv). European loans are not counted. No signing year, birthdate or Elite Prospects id: the mark stays.
Set OUTPUT_DIR to a copy of the model's output folder, never to the model's own. Writes OUTPUT_DIR/arb_count_calls_<script>.csv.
"""
import glob, importlib.abc, importlib.util, os, sqlite3, sys
from pathlib import Path
import pandas as pd

CODE = Path(__file__).resolve().parents[1] / "20_CODE"
MODE, TARGET = sys.argv[1], Path(sys.argv[2]).resolve()
assert MODE in ("count", "tag")
OUT = Path(os.environ["OUTPUT_DIR"]).resolve()
EP = OUT / "ep_out" if (OUT / "ep_out" / "ep_cache").exists() else OUT.parent / "ep_out"      # the extended run reads its parent's
assert any(p.startswith("_trial_arb") for p in OUT.parts), OUT       # GUARD: never the model's own outputs
sys.path.insert(0, str(CODE))
from dotenv import load_dotenv                                         # noqa: E402
load_dotenv(CODE.parent / ".env")

# (text to find, line added after it); each must be found exactly once
ADD = {
    "rfa_terminal_value": [("                elig = flag == 1 or j >= 2\n",
        "            elig = _ARB(crows.iloc[0].get('nhl_id'), season, valuation_season, elig)\n")],
    "contract_npv": [("elig = (arb_eligible(season, t0, need, obs_gp) if flag is None else flag == 1 or j >= 2)\n",
        "                    elig = _ARB(lrows.iloc[0].get('nhl_id'), season, t0, elig)\n")],
    "rights_values": [("elig = arb_eligible(season, t0, need, obs_gp) if flag is None else (flag == 1 or j >= 2)\n",
        "        elig = _ARB(crows.iloc[0].get('nhl_id'), season, t0, elig)\n")],
    "backtest": [("                    elig = flag == 1 or j >= 2\n",
        "                elig = _ARB(nhl_id, z, z, elig)\n"),
                 ("                    need is not None and RTV.arb_eligible(z, NOW, need, obs))\n",
        "                elig = _ARB(nhl_id, z, NOW, elig)\n")],
}


class Count:
    def __init__(self):
        self.calls, self.ready = {}, False

    def load(self):
        import skater_forward_projection as sfp
        from rfa_terminal_value import ARB_NEED, ARB_GP, cba_age, signing_year
        self.need, self.floor, self.age, self.sy = ARB_NEED, ARB_GP, cba_age, signing_year
        con = sqlite3.connect(Path(os.environ["SOURCE_DIR"]) / "nhl_gamelogs.sqlite")
        self.nhl = {}
        for t in ("skater_games", "goalie_games"):
            q = pd.read_sql(f"select s.player_id p, cast(substr(g.season,1,4) as int) z, count(distinct g.game_id) n from {t} s "
                            "join games g using(game_id) where g.game_type = 2 group by 1, 2", con)
            for p, z, n in q.itertuples(index=False):
                self.nhl.setdefault(int(p), {})[int(z)] = self.nhl.get(int(p), {}).get(int(z), 0) + int(n)
        # before 2017-18 (the logs' first season): the games column of the WAR files, skaters by NHL id, goaltenders by name
        w = pd.read_csv(OUT / "WAR_with_age.csv", usecols=["Season", "GP", "nhl_id"]).dropna()
        w = [(int(p), 2000 + int(str(s)[:2]), g) for s, g, p in w[["Season", "GP", "nhl_id"]].itertuples(index=False)]
        from contract_source import read_goalie_war
        from player_season_table import norm_name
        pg = pd.read_excel(sfp.F_PP_CONTRACTS, usecols=["nhl_id", "first_name", "last_name", "position"])
        pg = pg[pg["position"].astype(str).str.upper().str.startswith("G")].drop_duplicates("nhl_id")
        gid = {norm_name(f"{a} {b}"): int(i) for a, b, i in zip(pg["first_name"], pg["last_name"], pg["nhl_id"])}
        gw = read_goalie_war(Path(os.environ["SOURCE_DIR"]) / "Goalies_WAR.csv", usecols=["Goalie", "Season", "GP"])
        w += [(gid[norm_name(a)], 2000 + int(str(s)[:2]), g) for a, s, g in gw[["Goalie", "Season", "GP"]].itertuples(index=False)
              if norm_name(a) in gid]
        for p, z, g in w:
            if z < 2017:
                self.nhl.setdefault(p, {})[z] = self.nhl.get(p, {}).get(z, 0) + float(g)
        self.minor = {}
        for f in glob.glob(str(EP / "ep_cache" / "*_ahl_*.csv")) + glob.glob(str(EP / "ep_cache" / "*_echl_*.csv")):
            d = pd.read_csv(f, usecols=["ep_player_id", "gp", "season"])
            d["gp"] = pd.to_numeric(d["gp"], errors="coerce").fillna(0)
            for p, g, s in d.dropna(subset=["ep_player_id"])[["ep_player_id", "gp", "season"]].itertuples(index=False):
                m = self.minor.setdefault(int(p), {})
                m[int(s[:4])] = m.get(int(s[:4]), 0) + g
        pp = pd.read_excel(sfp.F_PP_CONTRACTS, usecols=["nhl_id", "eliteprospects_id", "birthdate"])
        self.bd = {int(a): pd.Timestamp(b) for a, b in zip(pp["nhl_id"], pp["birthdate"]) if pd.notna(b)}
        br = pd.read_csv(EP / "ep_nhl_bridge.csv").dropna(subset=["nhl_id_final"])
        self.ep = {int(a): int(b) for a, b in zip(br["nhl_id_final"], br["ep_player_id"])}
        self.ep.update({int(a): int(b) for a, b in zip(pp["nhl_id"], pp["eliteprospects_id"]) if pd.notna(b)})
        self.ready = True

    def __call__(self, nid, season, t0, tag):
        tag, season, t0 = bool(tag), int(season), int(t0)
        if not self.ready:
            self.load()
        n = need = sy = None
        nid = None if nid is None or pd.isna(nid) else int(nid)
        if nid is not None:
            sy, bd, ep = self.sy(nid), self.bd.get(nid), self.ep.get(nid)
            if sy is not None and bd is not None and ep is not None:
                need, nhl, low = self.need(self.age(bd, sy)), self.nhl.get(nid, {}), self.minor.get(ep, {})
                n = max(0, season - t0) + sum(
                    1 for z in range(sy, t0)
                    if nhl.get(z, 0) + (low.get(z, 0) if z - bd.year >= 20 else 0) >= self.floor.get(z, 10))
        elig = tag if n is None else n >= need
        self.calls[(nid, season, t0, tag)] = (sy, need, n, elig)
        return tag if MODE == "tag" else elig


ARB = Count()


def patched(name, path):
    s = Path(path).read_text(encoding="utf-8")
    for old, new in ADD.get(name, []):
        assert s.count(old) == 1, (name, s.count(old), old)              # GUARD: the line the model runs, found once
        s = s.replace(old, old + new)
    return compile(s, str(path), "exec")


class Finder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, name, path=None, target=None):
        return importlib.util.spec_from_file_location(name, CODE / f"{name}.py", loader=self) if name in ADD else None

    def create_module(self, spec):
        return None

    def exec_module(self, m):
        m.__dict__["_ARB"] = ARB
        exec(patched(m.__name__, m.__file__), m.__dict__)


sys.meta_path.insert(0, Finder())
sys.argv = [str(TARGET)] + sys.argv[3:]
main = sys.modules["__main__"].__dict__
main.update({"__file__": str(TARGET), "_ARB": ARB})
main.pop("__doc__", None)
print(f"arb_count_run.py v1.0: eligibility from {'games' if MODE == 'count' else 'the mark (check run)'}")
exec(patched(TARGET.stem, TARGET), main)
c = pd.DataFrame([(*k, *v) for k, v in ARB.calls.items()],
                 columns=["nhl_id", "season", "t0", "mark", "signing_year", "need", "pro_seasons", "used_in_count"])
c.to_csv(OUT / f"arb_count_calls_{TARGET.stem}.csv", index=False)
print(f"eligibility read {len(c)} ways; countable {c['pro_seasons'].notna().sum()}; differs from the mark's rule {(c['mark'] != c['used_in_count']).sum()}")
