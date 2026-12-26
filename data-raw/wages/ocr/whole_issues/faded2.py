"""vote for every cell of a faded table: own readings and the neighbouring dates plus the row's constant raise; salt works also by month = 208 x hour"""
from faded import *
import collections
Q=lambda v:round(float(v),3)
def vote(c):
    best=max(c,key=lambda v:(sum(w for u,w in c.items() if abs(u-v)<.0011),c[v])); return best,sum(w for u,w in c.items() if abs(u-best)<.0011)
E={};R=[]; weak=[]
def put(x,V,sup):
    for i in range(len(V)):
        for j in range(V.shape[1]):
            v=Q(V[i,j]); k=f'{tid(x)}|{i}|{j}'; same=abs(v-x['O'][i,j])<.0006 or abs(v-x['P'][i,j])<.0006
            if abs(v-x['W'][i,j])>.0006 or not same or x['bad'][i,j]: E[k]=v
            if not same: R.append(k)
            if sup is not None and sup[i,j]<2.5: weak.append(k)
S_='var-1999-060-054_'
for a,b,c in (('061','064','067'),('062','065','068')):
    G=[(X[f'{S_}{p}:0'],X[f'{S_}{p}:1'],o) for p,o in ((a,-.072),(b,0),(c,.07))]; n,m=G[0][0]['W'].shape; V=np.zeros((n,m)); U=np.zeros((n,m))
    for i in range(n):
        for j in range(m):
            C=collections.Counter()
            for h,mo,o in G:
                for M,w in (('O',1.1),('P',.9)):
                    if h[M][i,j]>0: C[Q(h[M][i,j]-o)]+=w
                    v=mo[M][i,j]/208
                    if v>0 and abs(v-round(v,3))<1e-6: C[Q(v-o)]+=w
            V[i,j],U[i,j]=vote(C)
    for i in range(3 if a=='061' else 0,n):
        st=collections.Counter(np.round(np.diff(V[i]),3)).most_common(1)[0][0]; b0=collections.Counter(np.round(V[i]-st*np.arange(m),3)).most_common(1)[0]; N=b0[0]+st*np.arange(m); print('row',i,'step',st,'start',b0,'changed',int((abs(N-V[i])>.0006).sum())); V[i]=N
    print('steps not constant',[(i,np.unique(np.round(np.diff(V[i]),3)).tolist()) for i in range(n) if len(np.unique(np.round(np.diff(V[i]),3)))>1])
    for h,mo,o in G: put(h,V+o,U); put(mo,(V+o)*208,None)
def refs(t,rs,n=None):
    x=X[t]; P=[]
    for r in [r for r in rs if X[r]['W'].shape==x['W'].shape]: p,info=fit(x,[(r,X[r]['W'])]); P.append(p); print(t,r,[(q[2],q[3]) for q in info])
    V=np.zeros(x['W'].shape); U=V.copy()
    for i in range(V.shape[0]):
        for j in range(V.shape[1]):
            C=collections.Counter({Q(p[i,j]):0 for p in P}); 
            for p in P: C[Q(p[i,j])]+=1.2
            for M,w in (('O',1.1),('P',.9)): 
                if x[M][i,j]>0: C[Q(x[M][i,j])]+=w
            V[i,j],U[i,j]=vote(C)
    put(x,V,U); show(x,V,'v/fad_'+t[-5:].replace(':','_')+'.png'); return V

P_='var-1999-059-027_'; L_='var-1999-059-057_'
VV={t:refs(t,r) for t,r in ((P_+'029:0',[P_+'030:0',P_+'031:0']),(P_+'029:1',[P_+'030:1',P_+'031:1']),(P_+'329:0',[P_+'030:12',P_+'031:13']),(L_+'059:0',[L_+'060:0',L_+'061:0']))}
agree=[]
for t in {k.split('|')[0] for k in E}:
    x=X[t]
    for i,j in np.argwhere((x['O']==x['P'])&(x['O']>0)):
        k=f'{t}|{i}|{j}'
        if k in E and abs(E[k]-x['O'][i,j])>.0006: agree.append((k,float(x['O'][i,j]),E[k]))
print('readers agree on another value',len(agree)); [print(*a) for a in sorted(agree)]
print(len(E),'cells set',len(R),'by the vote alone',len(weak),'weak',weak[:60]); json.dump((E,R,weak),open('faded.json','w'))
def spots(keys,out):
    T=[]
    for k in keys:
        t,i,j=k.split('|'); i,j=int(i),int(j); x=X[t]; d=json.load(open(x['file'])); im=cv2.imread(x['file'][:-4]+'png',0); C=cellimgs(im,dict(d,ys=[d['ys'][x['ids'][i]]]))[0]; c=C[j if not x['rev'] else len(d['cols'])-1-j]; c=cv2.resize(c,(150,40)); t2=np.full((62,160),255,np.uint8); t2[18:58,2:152]=c; cv2.putText(t2,f'{E.get(k,0):.3f}',(3,13),0,.45,0,1); T.append(t2)
    while len(T)%9: T.append(np.full((62,160),255,np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(T[q:q+9]) for q in range(0,len(T),9)]))
if __name__=='__main__':
    ag=[a[0] for a in sorted(agree) if any(p in a[0] for p in ('_061','_062','_067','_068','_065:1'))]; print(ag); spots(ag,'v/A.png')
    rng=np.random.default_rng(1); w=[k for k in R if any(p in k for p in ('_061','_062','_067','_068','_063','_065'))]; spots(list(rng.choice(w,63,replace=False)),'v/B.png')
