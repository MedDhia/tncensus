import sys,pickle; sys.path[:0]=['../gap','../ocr']
from gm import *
P=pickle.load(open('../gap/plan.pkl','rb')); G=known(); EYE=json.load(open('../gap/eye.json')) if os.path.exists('../gap/eye.json') else {}
def I(x): return int(round(x*1000)) if x==x else 0
FA=collections.defaultdict(list)
for t in P: t['W']=np.array([[I(v) for v in r] for r in t['V']]); t['ok']=t['Q']==2; FA[t['sector'],t['basis'],t['W'].shape,t['grp']].append(t)
for t in P:
    for r,row in enumerate(EYE.get(t['id'],{}).items()):
        k,v=row; a,b=map(int,k.split(',')); t['W'][a,b]=v; t['ok'][a,b]=True; t.setdefault('eye',set()).add((a,b))
KN=[(k,np.array([[I(v) for v in r] for r in T])) for k,(l,T) in G.items()]
def sib(t):
    out=[(x['W'],x['ok'],x['date']) for x in FA[t['sector'],t['basis'],t['W'].shape,t['grp']] if x is not t]
    for k,T in KN:
        if k[0]==t['sector'] and k[4]==t['basis'] and T.shape==t['W'].shape: out.append((T,T>0,k[2]))
    y=lambda d:int(d[:4])*12+int(d[5:7])
    return sorted(out,key=lambda q:abs(y(q[2])-y(t['date'])))[:8]
def preds(t):
    """votes for each cell from the siblings"""
    n,m=t['W'].shape; V=[[collections.Counter() for _ in range(m)] for _ in range(n)]
    for T,o,d in sib(t):
        b=o&t['ok']&(T>0)
        if b.sum()>20:
            f=np.median(t['W'][b]/T[b])
            for _ in range(3):
                e=np.abs(t['W']-T*f)<=1.5
                if (e&b).sum()>10: f=np.median((t['W']/np.where(T>0,T,1))[e&b])
            if (e&b).sum()/b.sum()>.8:
                for r in range(n):
                    for c in range(m):
                        if T[r,c]>0: V[r][c]['f',int(round(T[r,c]*f))]+=1
        for r in range(n):
            x=[int(v) for v in (t['W'][r]-T[r])[b[r]]]
            if len(x)<4: continue
            k,q=collections.Counter(x).most_common(1)[0]
            if q>=.6*len(x):
                for c in range(m):
                    if T[r,c]>0: V[r][c]['a',int(T[r,c]+k)]+=1
    # monthly / hourly partner on the same page
    pt=next((x for x in P if x['key']==t['key'] and x['page']==t['page'] and x['basis']!=t['basis'] and x['W'].shape==t['W'].shape),None)
    if pt is not None:
        b=pt['ok']&t['ok']; K=np.median(t['W'][b]/pt['W'][b]) if b.sum()>20 else None
        K={True:lambda v:round(v*2)/2}.get(t['basis']=='monthly',lambda v:v)(K) if K else None
        if K and t['basis']=='hourly':
            Ki=round(1/K,1); g=np.abs(np.round(pt['W']/Ki)-t['W'])<=1
            if (g&b).sum()/b.sum()>.9:
                for r in range(n):
                    for c in range(m):
                        if pt['ok'][r,c]: V[r][c]['h',int(np.floor(pt['W'][r,c]/Ki+.5))]+=1
        elif K:
            g=np.abs(pt['W']*K-t['W'])<=.6*K+1
            if (g&b).sum()/b.sum()>.9: t['near']=pt['W']*K; t['nk']=.6*K+1; t['nok']=pt['ok']
    return V
def run():
    for t in P:
        t['pv']=preds(t); n,m=t['W'].shape; S=np.full((n,m),' ',dtype=object); F=t['W'].copy()
        for r in range(n):
            for c in range(m):
                v=collections.Counter()
                for (k,x),q in t['pv'][r][c].items(): v[x]+=q
                a,b=t['own'][r][c],t['pp'][r][c]; best=v.most_common(1)[0] if v else (0,0)
                nr=t.get('near') is not None and t['nok'][r,c]
                if (r,c) in t.get('eye',()): S[r,c]='E'; continue
                sub=lambda u,w:len(u)==len(w)-1 and any(w[:i]+w[i+1:]==u for i in range(len(w)))
                u=[x for x in v if v[x]>=4 and all(k=='a' for (k,y) in t['pv'][r][c] if y==x)]
                if len(u)==1 and a and sub(a,str(u[0])) and str(u[0]) not in (a,b): F[r,c]=u[0]; S[r,c]='A'; continue
                if t['Q'][r,c]==2:
                    S[r,c]='2'
                    if best[1]>=1 and not any(abs(x-F[r,c])<=1 for x in v) and best[1]>=(2 if len(v)>1 else 1): S[r,c]='X'
                    if nr and abs(t['near'][r,c]-F[r,c])>t['nk']: S[r,c]='X'
                    continue
                cd=[int(q) for q in (a,b) if q]; h=[x for x in v if x in cd]
                if h: F[r,c]=max(h,key=lambda x:v[x]); S[r,c]='A'
                elif best[1]>=2 and v and len([1 for x in v if v[x]==best[1]])==1 : F[r,c]=best[0]; S[r,c]='p'
                elif nr and a and abs(t['near'][r,c]-int(a))<=t['nk']: S[r,c]='N'; F[r,c]=int(a)
                else: S[r,c]='?'
        t['F']=F; t['S']=S
if __name__=='__main__':
    run(); 
    for t in P: t['W']=np.where(np.isin(t['S'],['A','p','N','2','E']),t['F'],t['W']); t['ok']=np.isin(t['S'],['A','2','E','N','p'])
    run(); pickle.dump(P,open('../gap/settled.pkl','wb'))
    tot=collections.Counter()
    for t in P:
        c=collections.Counter(t['S'].ravel()); tot+=c
        if len(sys.argv)>1 and c['?']+c['X']+c['p']>0: print(t['id'],t['sector'][:14],t['date'],t['W'].shape,dict(c))
    print(tot)
