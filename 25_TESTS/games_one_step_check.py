"""games_one_step_check.py -- can the games share and the chance of playing be one regression? (Thomas, 2026-12-29)
TEST ONLY. One page a run: python 25_TESTS/games_one_step_check.py PAGE OUTDIR (repo root; pages 2015-2021 write one_PAGE.pkl).
One step = share of the season's games, a missed season counted as 0, on the chance of playing's own terms. Also prints h, the
median distance between comparable player-seasons, by position. Scores: games_one_step_scores.py OUTDIR."""
import sys,os,warnings; R=os.path.abspath('.'); os.environ['OUTPUT_DIR']=R+'/30_OUTPUT/_model_2026-12-29b'
sys.path[:0]=[R+'/20_CODE',R+'/25_TESTS']
from dotenv import load_dotenv; load_dotenv('.env')
import numpy as np, pandas as pd, statsmodels.api as sm
import forecast_config as C, information_set as I, player_season_table as P, skater_forecast as SF, participation_model as PM
t0=int(sys.argv[1]); out=sys.argv[2]
bd,_=P.birthdate_source(); T=P.build(birthdate_csv=bd,verbose=False)
isv=I.build(T,I.decision_date_for_page(t0),t0=t0); m=SF.XNPV1().fit(isv.seasons,before=t0)
cur=[v for v in vars(m).values() if hasattr(v,'h_by_pos')]
print(t0,'h by position',[c.h_by_pos for c in cur][:1],flush=True)
if t0>2021: sys.exit()
a=m._signed_anchor_frame(isv); subs=pd.DataFrame({'career_key':a.index.to_numpy()}); H=range(6)
pr=m.predict(isv,subs,list(H)).set_index(['career_key','h']); pa=m._page_anchors(isv,subs); part=m.part_
g=isv.seasons.groupby(['career_key','syr']).gp_share.first(); full=T.groupby(['career_key','syr']).agg(GP=('GP','sum'),war=('WAR','sum'))
allA=SF._anchors(isv.seasons[isv.seasons.GP>=C.MIN_GP],m.N_SEASONS); F=[]
for h in H:
    if t0+h>int(T.syr.max()): continue
    use=part.used_[h]
    d=part._rows(allA[allA.t0+h<t0],h).replace([np.inf,-np.inf],np.nan).dropna(subset=part.features)
    y=g.reindex(pd.MultiIndex.from_arrays([d.career_key,d.season])).fillna(0.).clip(0,1).to_numpy()   # a season not played counts as a share of 0
    q=part._rows(pa.reset_index(),h); r={}
    for nm,c in (('ols',use),('ols2',use+['age_sq'])):
        b=sm.OLS(y,sm.add_constant(d[c].to_numpy(float),has_constant='add')).fit().params
        r[nm]=np.clip(sm.add_constant(q[c].to_numpy(float),has_constant='add')@b,0,1)
    X=sm.add_constant(d[use].to_numpy(float),has_constant='add')
    with warnings.catch_warnings():
        warnings.simplefilter('ignore'); b=sm.GLM(y,X,family=sm.families.Binomial()).fit().params
    r['logit']=1/(1+np.exp(-np.clip(sm.add_constant(q[use].to_numpy(float),has_constant='add')@b,-30,30)))
    ph=pr.xs(h,level='h').reindex(pa.index); o=full.reindex(pd.MultiIndex.from_arrays([pa.index,np.full(len(pa),t0+h)]))
    F.append(pd.DataFrame(dict(career_key=pa.index,t0=t0,h=h,rate=ph.rate_82.to_numpy(),s=ph.gp_share.to_numpy(),p=ph.p_play.to_numpy(),gp=np.nan_to_num(o.GP),war=np.nan_to_num(o.war),level=pa.tw_WAR.to_numpy(float),**r)))
pd.concat(F).to_pickle(f'{out}/one_{t0}.pkl')
