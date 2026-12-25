from dates import *
TF=json.load(open('fixtables.json')) if os.path.exists('fixtables.json') else {}
RT=json.load(open('fixroots.json'))
def tid(x): return f"{x['file'][6:-5]}:{x['ids'][0]}"
def final(D=None):
    D=D or load()
    for k,X in D.items():
        L,ds,p=resolve(k,X)
        for x in X:
            if x['bl'].get('forced'): x['date']=x['bl']['dates'][0]
            if 'date' not in x:
                r=[q for q in x['bl']['dates'] if q in L]
                if len(r)==1: x['date']=r[0]
            if tid(x) in TF: x['date']=TF[tid(x)]
    # several known tables of the same shape in one round: match by rank of the wage level
    cls=collections.defaultdict(list)
    for g,(l,T) in G.items(): cls[(g[0],g[4],len(l))].append((g[2],float(np.nanmedian(T)),g))
    for (s,doc),X in D.items():
        by=collections.defaultdict(list)
        for x in X:
            if not x['bl'].get('forced'): by[(x.get('date'),x['key'][4],len(x['V']))].append(x)
        for (d,b,n),A in by.items():
            c=cls[(s,b,n)]; 
            if not c: continue
            e=min(q[0] for q in c); c=sorted(q[1:] for q in c if q[0]==e)
            if len(c)<2: continue
            if len(c)==len(A):
                for x,(m,g) in zip(sorted(A,key=lambda x:np.median(x['V'][x['V']>0])),c): x['root']=g; x['rank']=1
            elif all(tid(x) in RT for x in A):
                for x in A: x['root']=next(g for g in G if g[0]==s and g[3]==RT[tid(x)])
            elif len(A)==1 and s in('cleaning_products','cafes_restaurants'): A[0]['group']=''   # one table for the whole trade
            else: x0=[x.__setitem__('ambig',len(c)) for x in A]
    return D
if __name__=='__main__':
    D=final(); U=[(k,x) for k,X in D.items() for x in X if not x.get('date')]
    print('undated',len(U)); [print(k,tid(x),x['V'].shape,x['key'][4],x['tier'],np.median(x['V']),x['bl']['table']) for k,x in U]
    A=[(k[1],tid(x),x['root'][3:],x['ambig']) for k,X in D.items() for x in X if x.get('ambig')]; print('AMBIG',len(A)); [print(a) for a in A[:60]]
    # duplicates and order over time in each family
    F=collections.defaultdict(list)
    for (s,d),X in D.items():
        for x in X:
            if x.get('date'): F[(s,)+x['root'][3:]].append((x['date'],d,tid(x),x))
    for k,v in F.items():
        by=collections.defaultdict(list); [by[a[0]].append(a) for a in v]
        g=G.get((k[0],)+tuple())
        for d,a in by.items():
            if len(a)>1: 
                same=all(x[3]['V'].shape==a[0][3]['V'].shape and (np.abs(x[3]['V']-a[0][3]['V'])<.002).mean()>.95 for x in a); print('dup',k,d,[(x[1],x[2],float(np.median(x[3]['V']))) for x in a],'SAME' if same else '')
        m=sorted((d,float(np.median(np.concatenate([x[3]['V'][:, :min(8,x[3]['V'].shape[1])].ravel() for x in a])))) for d,a in by.items())
        # known grids of that family
        for (p,u),(q,w) in zip(m,m[1:]):
            if w<u: print('DROP',k,p,round(u,3),q,round(w,3))

    print('INCOMPLETE')
    for (s,d),X in sorted(D.items()):
        f=collections.defaultdict(set); [f[x['root'][3:]].add(x.get('date')) for x in X]; u=set().union(*f.values())
        gaps={k[0]:sorted(str(q) for q in u-v) for k,v in f.items() if u-v}; e=min(g[2] for g in G if g[0]==s); kn={g[3:] for g in G if g[0]==s and g[2]==max(q[2] for q in G if q[0]==s)}; 
        n=len({(k[1],) for k in kn}); lab=collections.Counter(k[1:] for k in kn); have=collections.Counter(k[1:] for k in f)
        lack=[k for k in lab if lab[k]>have.get(k,0)]
        if gaps or lack or len(u)not in(1,2,3): print(d,s,sorted(map(str,u)),'gaps',gaps,'lack',lack)
