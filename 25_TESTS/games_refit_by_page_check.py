"""games_refit_by_page_check.py -- does re-estimating the games share and the chance of playing for each valuation season matter?
(Thomas, 2026-12-29: "I am skeptical it actually matters".) TEST ONLY. python 25_TESTS/games_refit_by_page_check.py PAGE OUTDIR writes pg_PAGE.pkl:
each skater's forecasts from his own page's regressions (s0, p0) and from the 2025-26 page's (s1, p1), zero to five seasons ahead."""
import sys,os; R=os.path.abspath('.'); os.environ['OUTPUT_DIR']=R+'/30_OUTPUT/_model_2026-12-29b'
sys.path[:0]=[R+'/20_CODE',R+'/25_TESTS']
from dotenv import load_dotenv; load_dotenv('.env')
import numpy as np,pandas as pd,pickle
import forecast_config as C, information_set as I, player_season_table as P, skater_forecast as SF
t0=int(sys.argv[1]); bd,_=P.birthdate_source(); T=P.build(birthdate_csv=bd,verbose=False)
def fit(t):
    v=I.build(T,I.decision_date_for_page(t),t0=t); return v,SF.XNPV1().fit(v.seasons,before=t)
v,m=fit(t0); _,z=fit(2025)
a=m._signed_anchor_frame(v); subs=pd.DataFrame({'career_key':a.index.to_numpy()}); pa=m._page_anchors(v,subs); pr=m.predict(v,subs,list(range(6))).set_index(['career_key','h'])
o=[]
for h in range(6):
    r=pr.xs(h,level='h').reindex(pa.index)
    s1=SF._apply(z.gp_coef_[h],pa[SF.GP_FEATURES],pa['tr_gp_share']); s1=np.clip(np.asarray(s1,float),0,1)
    p1=z._p_play(pa,subs,h)
    o.append(pd.DataFrame(dict(t0=t0,h=h,k=pa.index,rate=r.rate_82.to_numpy(),s0=r.gp_share.to_numpy(),s1=s1,p0=r.p_play.to_numpy(),p1=np.asarray(p1,float))))
pd.concat(o).to_pickle(sys.argv[2]+f'/pg_{t0}.pkl')
print(t0,'games share h0',np.round(m.gp_coef_[0],4) if not isinstance(m.gp_coef_[0],tuple) else m.gp_coef_[0],flush=True)
