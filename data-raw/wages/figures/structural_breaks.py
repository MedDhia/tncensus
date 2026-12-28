"""Dates of the breaks in wage inequality (least-squares segments of the growth rates, block bootstrap). Prints the results;
reads wage_inequality.csv, so run wage_inequality.py first.

Run from the repository root, after build.py. Needs pandas, pyarrow and matplotlib.
"""
import pandas as pd,numpy as np
rng=np.random.default_rng(1)
S='data-raw/wages/figures/'
t=pd.read_csv(S+'wage_inequality.csv',index_col='year')
d=pd.read_parquet('inst/extdata/wages/wage_panel.parquet'); d=d[d.wage_entry.notna()]
c=d[d.year.between(1976,2024)&d.wage_step10.notna()]; k=c.groupby('job_id').year.nunique(); x=c[c.job_id.isin(k[k==49].index)]
W=x.pivot(index='job_id',columns='year',values='wage_entry'); sec=x.groupby('job_id').sector.first()
def cost(y):
    n=len(y); a=np.r_[0,np.cumsum(y)]; b=np.r_[0,np.cumsum(y*y)]
    i,j=np.meshgrid(range(n+1),range(n+1),indexing='ij'); m=np.maximum(j-i,1); return b[j]-b[i]-(a[j]-a[i])**2/m
def seg(y,K,h):
    n=len(y);C=cost(y); D=np.full((K+2,n+1),np.inf);D[0,0]=0;P={}
    for s in range(1,K+2):
        for j in range(s*h,n+1):
            i=np.arange((s-1)*h,j-h+1); v=D[s-1,i]+C[i,j]; q=v.argmin(); D[s,j]=v[q];P[s,j]=i[q]
    out=[]
    for m in range(K+1):
        b=[];j=n
        for s in range(m+1,1,-1): j=P[s,j]; b.append(j)
        out.append((D[m+1,n],b[::-1]))
    return out
def pick(y,K=5,h=4):
    n=len(y); r=seg(y,min(K,n//h-1),h); 
    bic=[np.log(max(s,1e-12)/n)+(2*m+1)*np.log(n)/n for m,(s,b) in enumerate(r)]
    lwz=[np.log(max(s,1e-12)/(n-2*m-1))+(2*m+1)*.299*np.log(n)**2.1/n for m,(s,b) in enumerate(r)]
    return r,int(np.argmin(bic)),int(np.argmin(lwz))
def rep(name,s,h=4):
    g=(np.log(s).diff()*100).dropna(); y=g.values; yr=g.index.values
    r,mb,ml=pick(y,h=h); print(f'\n== {name} h={h}: BIC {mb} {[int(yr[i]) for i in r[mb][1]]} | LWZ {ml} {[int(yr[i]) for i in r[ml][1]]}')
    b=[0]+r[ml][1]+[len(y)]; fit=np.zeros(len(y))
    for i,j in zip(b,b[1:]): fit[i:j]=y[i:j].mean(); print(f'   {yr[i]}-{yr[j-1]}: {y[i:j].mean():+.2f} %/yr')
    # sup test of 1 break vs none, circular block bootstrap (block 3) of demeaned growth
    f=lambda y:1-seg(y,1,h)[1][0]/seg(y,1,h)[0][0]; o=f(y); e=y-y.mean(); n=len(y)
    bs=[f(np.concatenate([np.roll(e,-q)[:3] for q in rng.integers(0,n,n//3+1)])[:n]) for _ in range(999)]
    print('   no-break test p=',round((1+sum(v>=o for v in bs))/1000,3))
    # date uncertainty
    e=y-fit; L=[]
    for _ in range(500):
        z=fit+np.concatenate([np.roll(e,-q)[:2] for q in rng.integers(0,n,n//2+1)])[:n]; L.append(seg(z,ml,h)[ml][1])
    if ml: L=np.array(L); print('   90% range of dates',[(int(yr[int(np.quantile(L[:,m],.05))]),int(yr[int(np.quantile(L[:,m],.95))])) for m in range(ml)])
for h in (4,6):
    for n,s in (('P90/P10',t.p90_p10),('Seniority 1+premium',1+t.seniority_step10_pct/100),('Real P10',t.real_p10),('Real median',t.real_p50),('Real P90',t.real_p90)): rep(n,s,h)
rep('P90/P10 from 1983',t.p90_p10.loc[1983:]); rep('Seniority from 1983',(1+t.seniority_step10_pct/100).loc[1983:]); rep('Insurance 1996-2021',t.insurance_ratio.loc[1996:2021])
# how raises were shared: elasticity of raises: dlog w = g - tilt; use slope of raise in dinars on wage
print('\nperiod: jobs raise share')
def share(W,a,b):
    dw=W[b]-W[a]; w=W[a]; s=np.polyfit(w,dw,1)[0]; g=dw.mean()/w.mean(); p=np.log(W).quantile([.1,.5,.9])
    return dict(years=f'{a}-{b}',proportional=round(s/g,2),r2=round(np.corrcoef(w,dw)[0,1]**2,2),raise10=round((dw/w)[w<=w.quantile(.1)].mean()*100),raise90=round((dw/w)[w>=w.quantile(.9)].mean()*100))
P=[(1976,1983),(1983,1988),(1988,1993),(1993,2003),(2003,2014),(2014,2019),(2019,2024)]
print(pd.DataFrame([share(W,*p) for p in P]))
lw=np.log(W); 
print('variance: total within between'); 
for y in(1976,1983,1993,2003,2014,2024):
    l=lw[y]; m=l.groupby(sec).transform('mean'); print(y,round(l.var(ddof=0),4),round(((l-m)**2).mean(),4),round(((m-l.mean())**2).mean(),4))
print('leave one sector out, 1983 P90/P10', [tuple(round(f(W[~W.index.isin(sec[sec==s].index)]),2) for f in(lambda q:q[1983].quantile(.9)/q[1983].quantile(.1),)) for s in sec.unique()])
# all matched jobs incl. banks, etc.
V=d.pivot(index='job_id',columns='year',values='wage_entry')
for a,b in((1983,1996),(1996,2007),(2012,2021),(1996,2021)):
    q=V[[a,b]].dropna(); s=q.index.to_series().map(d.groupby('job_id').sector.first()); r=q.quantile(.9)/q.quantile(.1); no=q[~s.isin(['banks','insurance'])]; r2=no.quantile(.9)/no.quantile(.1); 
    l=np.log(q); v=lambda y:(lambda m:round(((m-l[y].mean())**2).mean(),4))(l[y].groupby(s).transform('mean')); print(a,b,len(q),s.nunique(),r.round(2).tolist(),'ex fin',r2.round(2).tolist(),'between',v(a),v(b),'total',l.var(ddof=0).round(4).tolist())
# robustness: 1976-83 with only jobs whose 1976-dated tables, and only decree arithmetic
new=x[(x.year==1976)&(x.grid_date>='1976')].job_id; print('jobs with 1976 table',len(new)); q=W.loc[new]; print((q.quantile(.9)/q.quantile(.1))[[1976,1980,1983,1993,2003,2024]].round(2).to_dict())
