"""
last_season_war.py - Findings' main regression with the main player's most recent season's WAR in place of his 50/30/20 trailing
WAR, with and without trailing WAR above the forecast (Thomas, 2026-12-30). Prints only. Run from the repo root with OUTPUT_DIR on
the model in force. ly = WAR in the season before the valuation page (0 if none); ly10 = the same, 0 under 10 games.
Percent of the 2025-26 cap; columns: trade-day xNPV | realized NPV | seasons played. GUARD: trailing WAR rebuilt here equals the regression's.
"""
import sys,os,importlib.util
from pathlib import Path
import numpy as np,pandas as pd,statsmodels.api as sm
R=Path.cwd(); sys.path.insert(0,str(R/'20_CODE'))
s=importlib.util.spec_from_file_location('one_regression',R/'25_TESTS/one_regression.py'); OR=importlib.util.module_from_spec(s); s.loader.exec_module(OR)
A,B,t,f,key,WO=OR.frame()
import backtest as BT
E=OR.EXT
a=pd.read_csv(E/'backtest_assets.csv').drop_duplicates('asset_id').set_index('asset_id')
p17=pd.read_csv(E/'page_2017_values.csv').drop_duplicates('asset_id').set_index('asset_id')
m=f.sort_values('cap_hit',ascending=False,kind='stable').drop_duplicates(key).copy()
sp=m.asset_id.map(a.war_spelling).fillna(m.asset_id.map(p17.war_name)).fillna(m.asset_id.map(a.name)); pg=m.asset_id.map(a.valuation_page).astype(int)
tr,ly,ly10,gp=[],[],[],[]
for n,al,g,p in zip(sp,m.asset_id.map(a['name']),m.goalie,pg):
    x=BT.seasons_for(n,bool(g),al); tr.append(BT.trailing_total(x,p)); w=float(x.loc[p-1,'WAR']) if p-1 in x.index else 0.; k=float(x.loc[p-1,'GP']) if p-1 in x.index else 0.
    ly.append(w); ly10.append(w if k>=10 else 0.); gp.append(k)
m['tr'],m['ly'],m['ly10'],m['gp']=np.nan_to_num(tr),ly,ly10,gp
m=m.set_index(key)
d=t.set_index(key); j=d[d.recv==1].index
gap=(m.tr.reindex(j)-d.trailing_war.reindex(j)).abs(); print('GUARD trailing rebuilt: max diff',gap.max(),'n',len(j)); print(m.loc[gap[gap>1e-6].index].head() if (gap>1e-6).any() else 'PASS')
for c in('ly','ly10'): t[c]=np.where(t.recv==1,m[c].reindex(pd.MultiIndex.from_frame(t[key])).values,0.)
print('main players with <10 GP last season',(m.gp.reindex(j)<10).sum(),'of',len(j),'| corr last-season v trailing',round(np.corrcoef(m.ly.reindex(j),m.tr.reindex(j))[0,1],3))
rule='main player rule'
base=[c for c in OR.P5[rule] if c not in OR.DUP[rule] and c!=OR.BELOW[rule]]+OR.PC[rule]+['recv']
n=t.groupby('trade_id').club.transform('size'); two=t[(n==2)&~t.unknown.astype(bool)].sort_values(key)
def fit(w,cols):
    a_=w.groupby('trade_id').nth(0).set_index('trade_id'); b_=w.groupby('trade_id').nth(1).set_index('trade_id'); b_=b_.reindex(a_.index); ok=b_.club.notna(); a_,b_=a_[ok],b_[ok]
    X=a_[cols].astype(float)-b_[cols].astype(float); X=X[[c for c in cols if c in('trailing_war','rep_gap','gp_share_last','ly','ly10') or (X[c]!=0).sum()>=5]]
    return {y:sm.OLS(a_[y].astype(float)/.955,X).fit(cov_type='HC1') for y in('net_M','out_net_M','real_net_M')}
V={'published':base,'no gap':[c for c in base if c!='rep_gap'],
 'last season for trailing, no gap':[('ly' if c=='trailing_war' else c) for c in base if c!='rep_gap'],
 'last season 10+GP, no gap':[('ly10' if c=='trailing_war' else c) for c in base if c!='rep_gap'],
 'last season AND trailing, no gap':[c for c in base if c!='rep_gap']+['ly'],
 'last season for trailing, gap kept':[('ly' if c=='trailing_war' else c) for c in base]}
for lab,w in(('to 2022-03-28',two[two.trade_date<=OR.DECLARED_END]),('after',two[two.trade_date>OR.DECLARED_END])):
    for v,cols in V.items():
        r=fit(w,cols); print('\n##',lab,'|',v,'n',int(r['net_M'].nobs),'vars',len(r['net_M'].params),'R2 %.3f %.3f'%(r['net_M'].rsquared,r['out_net_M'].rsquared))
        for k in('main_clause','age28','top10','defence','recv','trailing_war','ly','ly10','rep_gap','gp_share_last'):
            if k in r['net_M'].params: print(f'   {k:14s}',' | '.join(f"{r[y].params[k]:+.2f} ({r[y].bse[k]:.2f}) p={r[y].pvalues[k]:.3f}" for y in r))
        P={y:r[y].pvalues for y in r}; print('   meets rule:',[k for k in P['net_M'].index if P['net_M'][k]<.05 and P['out_net_M'][k]<.05 and np.sign(r['net_M'].params[k])==np.sign(r['out_net_M'].params[k])])
# ---- the specification Findings uses since 2026-12-30 (Thomas: "Make the swap"): last season's WAR, no trailing WAR variables ----
import json
FINAL=V['last season for trailing, no gap']; out={}
for lab,w in(('main',two[two.trade_date<=OR.DECLARED_END]),('after',two[two.trade_date>OR.DECLARED_END])):
    r=fit(w,FINAL); out[lab]={'n':int(r['net_M'].nobs),'r2':{y:float(r[y].rsquared) for y in r},'terms':{k:{y:[float(r[y].params[k]),float(r[y].bse[k]),float(r[y].pvalues[k])] for y in r} for k in r['net_M'].params.index}}
w=two[two.trade_date<=OR.DECLARED_END].assign(const_a=0.); first=w.groupby('trade_id').cumcount()==0; w.loc[first,'const_a']=1.   # 1 for the first club, 0 for the second: an intercept
r=fit(w,FINAL+['const_a']); out['intercept_p']={y:float(r[y].pvalues['const_a']) for y in r}
P=t[(t["name"].isin(['Max Pacioretty','Tomas Tatar']))&t.trade_date.between('2018-09-01','2018-09-30')]; out['example']=P.assign(gp=[float(m.gp[tuple(x)]) for x in P[key].values])[['trade_id','club','name','trailing_war','ly','gp']].values.tolist() if len(P) else []
print('\nFINAL',json.dumps({k:out[k] for k in('intercept_p','example')},default=str))
for k,v in out['main']['terms'].items(): print(f'{k:18s}',' | '.join('%+.2f (%.2f) [%.3f]'%tuple(x) for x in v.values()))
print({k:out[k]['r2'] for k in('main','after')})
if len(sys.argv)>1: Path(sys.argv[1]).write_text(json.dumps(out,default=str),encoding='utf-8')
