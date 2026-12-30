"""games_one_step_scores.py -- scores games_one_step_check.py's files (its OUTDIR as the argument), and checks the league-minimum
adjustment on what players delivered. ASSUMPTION: every season priced as a forward's with one year left, 2018-19 minimum (0.82%)."""
import sys,glob,numpy as np,pandas as pd
sys.path.insert(0,'20_CODE')
from scipy.stats import norm
D=pd.concat([pd.read_pickle(f) for f in glob.glob(sys.argv[1]+'/one_*.pkl')],ignore_index=True)
D['two']=D.p*D.s; act=D.war; print(len(D),D.career_key.nunique(), 'rows missing',D[['rate','two','ols','logit']].isna().sum().to_dict())
D=D.dropna(subset=['rate','two','ols','logit']); act=D.war
E={k:D[k]*D.rate-act for k in ('two','ols','ols2','logit')}
rng=np.random.default_rng(1); ids=D.career_key.factorize()[0]; n=ids.max()+1; W=rng.multinomial(n,np.ones(n)/n,2000)
for k,e in E.items():
    s=np.bincount(ids,e**2,n)-np.bincount(ids,E['two']**2,n)
    print(f'{k:6} season WAR RMSE {np.sqrt((e**2).mean()):.4f}  bias {e.mean():+.4f}  below the two-step in {int((W@s<0).sum())}/2000 |', ' '.join(f'+{h}:{np.sqrt((e[D.h==h]**2).mean()):.4f}' for h in range(6)))
A,B,G,F=-.643,1.928,.869,.82
def V(w,avg,h):
    mu=A+B*w+G
    if not avg: return np.maximum(mu,F)
    sd=np.array([.6768,.7560,.8040,.8472,.8678,.8961])[h]*1.2533*B; d=(F-mu)/sd; return F*norm.cdf(d)+mu*norm.sf(d)+sd*norm.pdf(d)
h=D.h.to_numpy(); pl=(D.gp>0).to_numpy()
real=pl*V(act,False,h)
D['chance of playing']=pd.cut(D.p,[0,.25,.5,.75,.9,1])
for avg in (True,False):
    D['two-step']=D.p*V(D.rate*D.s,avg,h); D['one-step']=V(D.rate*D.ols,avg,h); D['delivered']=real
    print('\nmarket value of a season, % of cap, one-year term, average over forecast errors' if avg else '\nplain floor')
    print(D.groupby('chance of playing',observed=True)[['two-step','one-step','delivered']].mean().round(2).assign(n=D.groupby('chance of playing',observed=True).size()).to_string())
    print('all',D[['two-step','one-step','delivered']].mean().round(3).to_dict())
    for lab,m in (('0',D.h==0),('0-2',D.h<=2)): print(lab,D[m][['two-step','one-step','delivered']].mean().round(3).to_dict())
# the floor question on players who played: is the plain value too low near the minimum?
P=D[pl&(D.h==0)].copy(); hh=np.zeros(len(P),int); w=P.rate*P.s
P['plain']=V(w,False,hh); P['averaged']=V(w,True,hh); P['delivered']=V(P.war,False,hh); P['line']=A+B*w+G; P['fw']=pd.cut(w,[-9,0,.5,1,2,9]); P['err']=P.war-w
print(P.groupby('fw',observed=True)[['line','plain','averaged','delivered','err']].mean().round(2).assign(n=P.groupby('fw',observed=True).size(),better=P.groupby('fw',observed=True).err.apply(lambda x:(x>0).mean().round(2))).to_string())
for a,b in ((-9,.5),(.5,9)):
    q=P[(w>a)&(w<=b)]; print(a,b,len(q),{c:round(float((q.delivered-q[c]).mean()),3) for c in ('plain','averaged')},'se',round(float((q.delivered-q.plain).groupby(q.career_key).mean().sem()),3))
mu=lambda x:A+B*x+G
for x in (0,.5,2):
    s=.8482; print(x,'better',round(max(mu(x+s),F),2),'as forecast',round(mu(x),2),'worse',round(max(mu(x-s),F),2),'raw worse',round(mu(x-s),2),'average of two',round((max(mu(x+s),F)+max(mu(x-s),F))/2,2))
