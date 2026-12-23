"""lockout_season_sizing.py v1.0 (2026-12-23) -- SIZING ONLY, in memory; writes nothing and changes nothing in 20_CODE.
The skater forecast with 2012-13 put on its 48-game schedule (as 2019-20 and 2020-21 already are), next to the model's.
ASSUMPTIONS: contract seasons only; 1.75% of the cap a win for every skater; the league-minimum floor, the control seasons, the
defenceman term, the re-estimation of the market value regression and in-season proration are left out; traded players joined by lower-case name (384 of 490).
Run from the repo root, about 30 seconds: python 25_TESTS/lockout_season_sizing.py"""
import sys,io,contextlib,warnings,time; warnings.filterwarnings('ignore')
from pathlib import Path
sys.path[:0]=[str(Path(__file__).resolve().parents[1]/'20_CODE')]
import numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor
def run(a):
    t0,fix=a
    with contextlib.redirect_stdout(io.StringIO()):
        import forecast_config as C
        if fix: C.PRORATION={**C.PRORATION,2012:82/48}; C.SEASON_LEN={**C.SEASON_LEN,2012:48}
        else: C.PRORATION={2019:82/70,2020:82/56}; C.SEASON_LEN={2019:70,2020:56}
        import player_season_table as PST, information_set as I, skater_forecast as SF
        t=PST.build(birthdate_csv=C.out_path('xnpv1_birthdates.csv'),verbose=False)
        s=I.build(t,I.decision_date_for_page(t0),t0=t0); m=SF.XNPV1().fit(s.seasons,before=t0)
        k=m._signed_anchor_frame(s); subs=pd.DataFrame({'career_key':k.index.to_numpy()})
        f=m.predict(s,subs,[h for h in range(8) if h in m.fitted_horizons_])
    f['page']=t0; f['fix']=fix; f['w']=f.rate_82*f.gp_share; f['ew']=f.w*f.p_play; return f
if __name__=='__main__':
    t=time.time(); J=[(p,x) for p in range(2017,2025) for x in (False,True)]
    with ProcessPoolExecutor(6) as ex: F=pd.concat(list(ex.map(run,J)))
    A=F[~F.fix].merge(F[F.fix],on=['career_key','h','page'],suffixes=('','_n'))
    pub=pd.read_csv('30_OUTPUT/xnpv1_forecasts.csv'); c=A.merge(pub,on=['career_key','h','page'],suffixes=('','_pub'))
    print('guard: unpatched forecast vs the saved one, largest gap in WAR',float((c.w-c.war_if_plays).abs().max()),len(c))
    A['d']=A.ew_n-A.ew; A['dg']=A.gp_share_n-A.gp_share
    print('mean change, games share'); print(A.pivot_table(index='page',columns='h',values='dg').round(3).to_string())
    print('mean change, chance x WAR'); print(A.pivot_table(index='page',columns='h',values='d').round(3).to_string())
    T=pd.read_csv('30_OUTPUT/traded_player_values.csv',encoding='utf-8',encoding_errors='replace'); T=T[T.status.eq('ok')&T.n_contract_seasons.notna()].copy()
    T['k']=T.player_name.str.lower().str.strip(); n0=len(T); rows=[]
    ix={g:q.set_index('h') for g,q in A.groupby(['career_key','page'])}
    pos=None
    for r in T.itertuples():
        q=ix.get((r.k,int(r.valuation_page)))
        if q is None: continue
        q=q[q.index<r.n_contract_seasons]; rows.append((r.player_name,r.trade_date,int(r.valuation_page),int(r.n_contract_seasons),1.75*q.d.sum(),r.npv_total/1e6))
    R=pd.DataFrame(rows,columns=['player','date','page','n','dpct','npv_m'])
    print(f'traded players matched {len(R)} of {n0}; change in contract value, % of cap (1.75% per win, floor ignored): mean {R.dpct.mean():+.3f}, mean size {R.dpct.abs().mean():.3f}, 90th pct {R.dpct.abs().quantile(.9):.3f}, max {R.dpct.abs().max():.3f}')
    print(R.groupby(R.n.clip(upper=5)).dpct.agg(['size','mean','min','max']).round(3).to_string())
    print(R.groupby('page').dpct.agg(['size','mean','min','max']).round(3).to_string())
    print(R.reindex(R.dpct.abs().sort_values(ascending=False).index).head(8).round(2).to_string()); print(R[R.player.str.contains('Pacioretty|Tatar|Boqvist')].round(3).to_string()); print(round(time.time()-t),'s')
