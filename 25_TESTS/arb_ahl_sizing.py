"""arb_ahl_sizing.py v1.0 (2026-12-21) -- SIZING ONLY, no model change: how many of the pick curve's control seasons would be
arbitration-eligible sooner if AHL games counted as CBA 12.1(a) counts them, and a rough effect on the star value.

WHY: Karl's comment on Figure 1 of Valuing Draft Picks; Thomas: "yes look into the AHL". pick_curve.py counts a professional
year as a season of 10+ NHL games because its data had no AHL games, so eligibility comes later than in fact.
RULE AS SIZED: a year of professional experience = 10+ NHL games (pro-rated in 2012-13, 2019-20, 2020-21), or at age 20+
(CBA age on September 15 of that season) 10+ NHL plus AHL games from his entry-level signing year on (the proxy for
"under a contract"); ECHL games tried as well. AHL games: Elite Prospects (30_OUTPUT/ep_out/ep_prospects.db, scraped
2026-09-28), linked by draft year and overall pick. ROUGH COST: a newly eligible season charged the higher of its
qualifying offer and its realized market value (the model would use forecasted WAR, and the next qualifying offer would
compound on it, which this ignores); the star value refitted through zero on all 2,322 rows (the model drops the six
deceased: 18.274 here against its 18.288).
Run from the repo root: python 25_TESTS/arb_ahl_sizing.py
"""
# Sizing only (no model change): how many control seasons would be arbitration-eligible earlier if AHL games counted
# as CBA 12.1(a) counts them (10+ professional games in a season at age 20+, under contract; 10+ NHL games at 18-19).
import sys, os, sqlite3, pandas as pd
sys.path.insert(0, '20_CODE')
from dotenv import load_dotenv; load_dotenv('.env')
import rfa_terminal_value as rtv
OUT=os.environ['OUTPUT_DIR']
S=pd.read_csv(f'{OUT}/pick_curve_seasons.csv'); Pl=pd.read_csv(f'{OUT}/pick_curve_players.csv')
L=pd.read_csv(f'{OUT}/draft_pick_linkage.csv',parse_dates=['birthDate'])
E=pd.read_csv(f'{OUT}/elc_signing_dates.csv').dropna(subset=['draftYear','signing_year'])
SIGNED={(int(a),int(b)):int(c) for a,b,c in zip(E.draftYear,E.pick,E.signing_year)}
con=sqlite3.connect(f'{OUT}/ep_out/ep_prospects.db')
ds=pd.read_sql("select draft_year, draft_overall, ep_player_id from ep_draft_selections",con)
EPID={(int(a),int(b)):str(int(c)) for a,b,c in zip(ds.draft_year,ds.draft_overall,ds.ep_player_id) if pd.notna(c)}
ahl=pd.read_sql("select ep_player_id, season, league, gp from ep_skater_seasons where league in ('ahl','echl') union all "
                "select ep_player_id, season, league, gp from ep_goalie_seasons where league in ('ahl','echl')",con)
ahl['syr']=ahl.season.str[:4].astype(int); ahl['ep_player_id']=pd.to_numeric(ahl.ep_player_id,errors='coerce').astype('Int64').astype(str)
ahl['gp']=pd.to_numeric(ahl.gp,errors='coerce').fillna(0)
AG={lg:g.groupby(['ep_player_id','syr']).gp.sum().to_dict() for lg,g in ahl.groupby('league')}
ARB_GP={2012:6,2019:9,2020:7}
rows=[]; nolink=0
for (dy,pk),g in S.groupby(['draftYear','pick']):
    lk=L[(L.draftYear==dy)&(L.overallPickNumber==pk)]
    if lk.empty or pd.isna(lk.birthDate.iloc[0]): continue
    bd=lk.birthDate.iloc[0]; nhl=dict(zip(g.season,g.gp)); first=int(g.season.min())
    sy=SIGNED.get((dy,pk)); age=rtv.cba_age(bd, sy if sy is not None else first)
    need=4 if age<=20 else 3 if age==21 else 2 if age<=23 else 1
    ep=EPID.get((dy,pk)); nolink+= ep is None
    start_contract = sy if sy is not None else first
    def pro_count(y, leagues):
        n=0
        for z in range(dy, y):
            thr=ARB_GP.get(z,10); ng=nhl.get(z,0)
            if ng>=thr: n+=1; continue
            if ep is None or z<start_contract: continue
            if rtv.cba_age(bd, z) < 20: continue          # at 18-19 only NHL games count
            minor=sum(AG[lg].get((ep,z),0) for lg in leagues)
            if ng+minor>=thr: n+=1
        return n
    for _,r in g[~g.in_entry_level].iterrows():
        y=int(r.season)
        m=pro_count(y,[]); a=pro_count(y,['ahl']); ae=pro_count(y,['ahl','echl'])
        rows.append(dict(draftYear=dy,pick=pk,season=y,need=need,model_elig=bool(r.arb_eligible),nhl_elig=m>=need,
                         ahl_elig=a>=need,ahl_echl_elig=ae>=need,cost=r.cost_share,cost_qo=r.cost_qo_share,value=r.value_share,ep=ep is not None))
R=pd.DataFrame(rows)
print('post-entry-level NHL seasons:',len(R),'players:',R.groupby(['draftYear','pick']).ngroups,'without an EP id:',nolink)
print('model flag agrees with NHL-only count:', (R.model_elig==R.nhl_elig).mean().round(4), ' (model also needs a forecast)')
for col in ('ahl_elig','ahl_echl_elig'):
    f=R[(~R.nhl_elig)&R[col]]
    print(f'{col}: seasons newly eligible {len(f)} of {(~R.nhl_elig).sum()} not eligible now; players {f.groupby(["draftYear","pick"]).ngroups}')
f=R[(~R.nhl_elig)&R.ahl_elig]
print('newly eligible by pick range:', f.assign(r=pd.cut(f.pick,[0,10,32,64,224])).groupby('r',observed=True).size().to_dict())
print('their seasons: market value above the qualifying offer in', int((f.value>f.cost_qo).sum()), 'of', len(f))
print('  sum of (market value - QO) where positive, % of cap summed:', round(100*(f.value-f.cost_qo).clip(lower=0).sum(),1),
      ' | all post-ELC cost now:', round(100*R.cost.sum(),1))
R.to_csv(os.path.join(os.environ.get('TEMP','.'),'ahl_sizing.csv'),index=False)
# Rough star-value effect: newly eligible seasons charged max(QO, realized market value) instead of QO (realized WAR stands in
# for the forecast the model would use: a rough proxy, labelled so)
import numpy as np, statsmodels.api as sm
src=os.environ['SOURCE_DIR']
b=pd.read_csv(f'{src}/draft_slot_baseline.csv').set_index('draft_pick')['p_star']
Pl2=Pl.copy()
dead=set()
try:
    import deceased_draftees as DD
except Exception: DD=None
CAP25M=18.288385237036074/0.1915014
f['extra']=(f.value-f.cost_qo).clip(lower=0)
adj=f.groupby(['draftYear','pick']).extra.sum()*CAP25M*1e6
Pl2['adj']=[adj.get((a,c),0.0) for a,c in zip(Pl2.draftYear,Pl2.pick)]
Pl2['p']=Pl2.pick.map(b)
def fit(y): 
    m=sm.OLS(y.values, Pl2['p'].values).fit(cov_type='HC1'); return m.params[0]
print('rows',len(Pl2),'base star value refit ($M):',round(fit(Pl2.surplus),3),'(model 18.288; the model drops the deceased)')
print('rough star value with AHL eligibility ($M):',round(fit(Pl2.surplus-Pl2.adj),3))
b0,b1=fit(Pl2.surplus),fit(Pl2.surplus-Pl2.adj)
print(f'star value: {b0/1e6:.3f} -> {b1/1e6:.3f} $M ({100*(b1/b0-1):+.1f}%); as % of cap {100*b0/1e6/CAP25M:.2f} -> {100*b1/1e6/CAP25M:.2f}')
print('players with any adjustment:',int((Pl2.adj>0).sum()),' total adjustment $M:',round(Pl2.adj.sum()/1e6,1),' total NPV $M:',round(Pl2.surplus.sum()/1e6,1))
