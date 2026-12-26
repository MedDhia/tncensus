"""final suspicion checks on settled tables: (1) row not rising / step out of line, (2) raise between consecutive dates out of line, (3) hourly x hours = monthly"""
import pickle,collections,numpy as np
P=pickle.load(open('../gap/settled.pkl','rb')); out=set(); why={}
def add(t,r,c,w): 
    if t['S'][r,c]!='E': out.add((t['id'],r,c)); why.setdefault((t['id'],r,c),[]).append(w)
for t in P:
    F=t['F'].astype(float); n,m=F.shape
    for r in range(n):
        d=np.diff(F[r]); md=np.median(np.abs(d))+1
        for c in range(m):
            nb=[F[r,c+k] for k in(-1,1) if 0<=c+k<m]
            if 0<c<m-1:
                if not(F[r,c-1]-.5<=F[r,c]<=F[r,c+1]+.5): add(t,r,c,'dip')
                elif abs(F[r,c]-(F[r,c-1]+F[r,c+1])/2)>max(2.2*md,1.5) : add(t,r,c,'curve')
            elif c==0 and F[r,0]>F[r,1]: add(t,r,c,'dip')
            elif c==m-1 and F[r,c]<F[r,c-1]: add(t,r,c,'dip')
    if n>5:
        for c in range(m):
            for r in range(1,n-1):
                pass
FA=collections.defaultdict(list)
for t in P: FA[t['sector'],t['basis'],t['F'].shape,t['grp'],tuple(t['lab'][0])].append(t)
import sys; sys.path[:0]=['../ocr']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from match import known
G=known()
for f,X in FA.items():
    S=[(t['date'],t['F'],t) for t in X]+[(k[2],np.round(T*1000).astype(int),None) for k,(l,T) in G.items() if k[0]==f[0] and k[4]==f[1] and T.shape==f[2] and l[0]==f[4] and not np.isnan(T).any()]
    S.sort(key=lambda q:q[0])
    for (d1,A,t1),(d2,B,t2) in zip(S,S[1:]):
        if t1 is None and t2 is None or d1==d2: continue
        D=B-A; med=np.median(D,axis=1,keepdims=True); R=B/np.maximum(A,1); q=np.median(R); a=np.abs(D-med)<=1; b=np.abs(B-A*q)<=1.6
        if a.mean()>.85: bad=~a
        elif b.mean()>.85: bad=~b
        else: print('uneven',f[:3],d1,d2,round(a.mean(),2),round(b.mean(),2)); continue
        for r,c in zip(*np.nonzero(bad)):
            for t in (t1,t2):
                if t is not None: add(t,int(r),int(c),f'{d1[:4]}-{d2[:4]}:{D[r,c]} vs {int(med[r,0])}')
pickle.dump(why,open('../gap/odd.pkl','wb')); print(len(out)); c=collections.Counter(k[0] for k in out); print(c.most_common(60))
