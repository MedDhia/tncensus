"""give every table its effective date: read in the heading, checked/filled by order of the wage level within a family"""
import pickle,collections,re,json,os,numpy as np
from match import IDX,known
from asm2 import MAP
G=known()
FIX=json.load(open('fixdates.json')) if os.path.exists('fixdates.json') else {}
def load(R=None):
    R=R or pickle.load(open('asm2.pkl','rb')); par={}
    D=collections.OrderedDict()
    for s,a in R.items():
        for x in a:
            if x['tier']=='none': continue
            par[x['key']]=x['tmpl']; D.setdefault((s,x['doc']),[]).append(x)
    def root(k):
        while k not in G: k=par[k]
        return k
    for X in D.values():
        for x in X: x['root']=root(x['key'])
    return D
def resolve(k,X):
    s,doc=k; ap=IDX[doc]['approved'] or IDX[doc]['year']+'-06-30'; ap=(MAP.get(doc) or [0,0,ap])[2] or ap; y=int(ap[:4])
    ok=lambda d:y-3<=int(d[:4])<=y+3
    ds=collections.Counter(d for x in X for d in x['bl']['dates'] if ok(d))
    if doc in FIX: ds=collections.Counter({d:9 for d in FIX[doc]})
    fam=collections.OrderedDict()
    for x in X: fam.setdefault((x['key'][4],len(x['V']),x['root'][3] if False else (x['root'][5],x['root'][6])),[]).append(x)
    # split families whose levels are not proportional copies: same position modulo
    L=sorted(ds); out=[];prob=[]
    for f,T in fam.items():
        n=len(T)
        if not L: prob.append((f,n,'no dates')); continue
        if n%len(L): prob.append((f,n,'count vs dates',L)); continue
        m=n//len(L)   # m tables of this shape per date
        # try both print orders (all tables of a date together / all dates of a table together)
        best=None
        for name,idx in (('bydate',[[i*m+j for i in range(len(L))] for j in range(m)]),('bytable',[[j*len(L)+i for i in range(len(L))] for j in range(m)])):
            for desc in (0,1):
                sc=0
                for g in idx:
                    med=[np.median(T[i]['V'][T[i]['V']>0]) for i in g]; o=g[::-1] if desc else g
                    med=[np.median(T[i]['V'][T[i]['V']>0]) for i in o]
                    if any(b<a for a,b in zip(med,med[1:])): sc-=5
                    for i,d in zip(o,L):
                        r=[q for q in T[i]['bl']['dates'] if ok(q)]
                        if r: sc+=1 if d in r else -2
                if best is None or sc>best[0]: best=(sc,name,desc,idx)
        sc,name,desc,idx=best; read=sum(1 for x in T if any(ok(q) for q in x['bl']['dates']))
        for j,g in enumerate(idx):
            for i,d in zip(g[::-1] if desc else g,L): T[i]['date']=d; T[i]['slot']=j
        if sc<read or (len(L)==1 and read==0): prob.append((f,n,'conflict',sc,read,name,[x['bl']['dates'] for x in T]))
    return L,ds,prob
if __name__=='__main__':
    D=load(); C=collections.Counter()
    for k,X in sorted(D.items(),key=lambda z:(z[0][0],z[0][1])):
        L,ds,p=resolve(k,X); nb=sum(1 for x in X if 'date' in x); C['tables']+=len(X); C['dated']+=nb; C['docs']+=1; C['clean docs']+=not p
        rd=IDX[k[1]]['approved']
        if p or len(L)>3 or (min(ds.values() or [0])<max(ds.values() or [0])/3): print(k[0],k[1],rd,'dates',dict(ds)); [print('     ',*q) for q in p]
    print(C)
