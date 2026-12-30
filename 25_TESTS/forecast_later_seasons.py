"""
forecast_later_seasons.py v1.0 (2026-12-30) -- how close the finished skater forecast comes, on the seasons its settings were chosen on
(valuation seasons 2015-16 to 2021-22) and on the seasons after them (2022-23 to 2025-26). Report only; decides nothing.
For Valuing Players: the chapter says the later seasons were set aside to check the finished forecast and never gave the result.
Valuation season only. Season WAR given that he played; the average absolute error is floor_spread_measure.py's own measure.
GUARD: 2015-2021 gives back skater_forecast.WAR_IF_PLAYS_MAE[0].   Run: OUTPUT_DIR on the model in force.
"""
import contextlib, io, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "20_CODE"))
import numpy as np, pandas as pd
import forecast_config as C, information_set as ISET, player_season_table as PST, skater_forecast as SF
with contextlib.redirect_stdout(io.StringIO()):
    table = PST.build(birthdate_csv=PST.birthdate_source()[0], verbose=False)
res = table.groupby(["career_key", "syr"]).agg(GP=("GP", "sum"), war=("WAR", "sum")); out = []
for t0 in range(2015, 2026):
    with contextlib.redirect_stdout(io.StringIO()):
        s = ISET.build(table, ISET.decision_date_for_page(t0), t0=t0); m = SF.XNPV1().fit(s.seasons, before=t0); a = m._signed_anchor_frame(s)
        p = m.predict(s, pd.DataFrame({"career_key": a.index.to_numpy()}), [0]).set_index("career_key").reindex(a.index)
    r = res.reindex(pd.MultiIndex.from_arrays([a.index, np.full(len(a), t0)]))
    if t0 == 2015: print([c for c in p.columns])
    out.append(pd.DataFrame(dict(t=t0, f=(p.rate_82 * p.gp_share).to_numpy(), p=p.filter(regex="^p_|play").iloc[:, 0].to_numpy(float), gp=np.nan_to_num(r.GP.to_numpy()), war=r.war.to_numpy())))
D = pd.concat(out); D["played"] = (D.gp >= C.PARTICIPATION_GP).astype(float); mae = {}
for lab, q in (("2015-16 to 2021-22", D[D.t <= 2021]), ("2022-23 to 2025-26", D[D.t >= 2022])):
    x = q[(q.played == 1) & q.war.notna() & q.f.notna()]; mae[lab] = (x.f - x.war).abs().mean()
    print(f"{lab}: {len(x):,} seasons played, average absolute error {mae[lab]:.4f} WAR, correlation {np.corrcoef(x.f, x.war)[0,1]:.3f} (squared {np.corrcoef(x.f, x.war)[0,1]**2:.3f}), "
          f"average forecast {x.f.mean():.3f} delivered {x.war.mean():.3f}; chance of playing {q.p.mean():.3f} played {q.played.mean():.3f} (n {len(q):,})")
g = abs(mae["2015-16 to 2021-22"] - SF.WAR_IF_PLAYS_MAE[0]); print(f"guard: gap {g:.1e} {'PASS' if g < 1e-4 else 'FAILED'}")
