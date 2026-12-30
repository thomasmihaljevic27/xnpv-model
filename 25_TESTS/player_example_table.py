"""player_example_table.py v1.0 (2026-12-30) -- Table 9 of "Valuing Players": Pacioretty and Tatar, season by season at their trade
(2018-09-10), from the production engine as traded_player_values.py calls it. Report only.
GUARD: each total equals traded_player_values.csv.   Run: OUTPUT_DIR=<model folder> python 25_TESTS/player_example_table.py
"""
import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
import pandas as pd, contract_npv as CN, skater_forward_projection as SFP
v = pd.read_csv(Path(os.environ["OUTPUT_DIR"]) / "traded_player_values.csv", low_memory=False)
q = v[v.player_name.str.contains("Pacioretty|Tatar", na=False) & (v.trade_date.astype(str) == "2018-09-10")]; assert len(q) == 2, len(q)
eng = CN.NPVEngine(); cap = SFP.CAP_CEILING[2018]; pd.set_option("display.width", 250, "display.max_columns", 60)
for r in q.itertuples():
    date = pd.Timestamp(r.trade_date); pid = int(r.player_id); mine = eng.sp.spine[eng.sp.spine.player_id == pid]
    for c in mine.contract_id.unique():        # an extension signed on the trade date is left out, as in traded_player_values.py v1.4
        if pd.notna(eng.sp.signed.get(int(c))) and date <= eng.sp.signed[int(c)] <= pd.Timestamp(r.as_of): eng.sp.signed[int(c)] = pd.NaT
    d, s = eng.npv(pid, 2018, pd.Timestamp(r.as_of), first_season_share=r.season_share, retained_pct=r.retained_pct)
    assert abs(s["npv_total"] - r.npv_total) < 1, ("GUARD", s["npv_total"], r.npv_total)
    print("\n" + r.player_name, "total %.3f%%" % (100 * s["npv_total"] / cap), "without contract length %.3f%%" % (100 * s["npv_total_term_free"] / cap)); print(pd.DataFrame(d).to_string())
