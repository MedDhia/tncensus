from match import *
import heads as HD, pickle
MAP=json.load(open('realsector.json')) if os.path.exists('realsector.json') else {}
FORCE=json.load(open('force.json')) if os.path.exists('force.json') else {}   # tables given by hand: [rows, basis, date, table number, group, regime]
def docs():
    D=collections.defaultdict(lambda:collections.defaultdict(list))
    for f in sorted(glob.glob('pages/*.json')):
        k=os.path.basename(f)[:-9]; r=IDX.get(k); s=MAP.get(k,[r['sector'] if r else None])[0]
        if s: D[s][k].append(f)
    return D
def blocks(f):
    """tables of a page as printed: rows of one magnitude (hourly / monthly) between headings; ascending columns"""
    d=json.load(open(f)); h=f[:-4]+'head'; H=json.load(open(h)) if os.path.exists(h) else HD.heads(f)[1]
    V,Q=consensus(d); out=[]; F=FORCE.get(os.path.basename(f)[:-5])
    for r,basis,date,tno,*grp in F or []:
        i=np.arange(len(V))[slice(*[int(x) if x else None for x in r.split(':')])]; B,qb=V[i],Q[i]; rev=np.sign(np.diff(B,axis=1)).sum()<0
        if rev: B,qb=B[:,::-1],qb[:,::-1]
        out.append(dict(file=f,ids=i.tolist(),V=B,Q=qb,basis=basis,rev=bool(rev),dates=[date],group=grp[0] if grp else '',table=tno,regime=grp[1] if len(grp)>1 else '',supp='',hb='',text='',forced=1,tt=grp[2] if len(grp)>2 else ''))
    if F is not None: return out
    for t in H:
        a,b=t['rows'][0],t['rows'][-1]+1; A,q=V[a:b],Q[a:b]; ids=np.arange(a,b)
        med=np.array([np.median(r[r>0]) if (r>0).any() else 0 for r in A])
        for name,sel in (('monthly',med>=60),('hourly',(med>0)&(med<30)),('other',(med>=30)&(med<60))):
            if sel.sum()==0: continue
            B,qb,i=A[sel],q[sel],ids[sel]; n=(B>0).sum(1); m=int(np.median(n)) if len(n) else 0
            if B.shape[1]!=m and (n==m).mean()>.6 and d.get('src')=='text':
                g=n==m; B=np.array([r[r>0] for r in B[g]]); qb=np.full(B.shape,2); i=i[g]
            df=np.sign(np.diff(B,axis=1)); rev=df.sum()<0
            if rev: B,qb=B[:,::-1],qb[:,::-1]
            out.append(dict(file=f,ids=i.tolist(),V=B,Q=qb,basis=name,rev=bool(rev),dates=t['dates'],group=t['group'],table=t['table'],regime=t['regime'],supp=t['supp'],hb=t['basis'],text=t['text'][-300:]))
    return out
def cols_fit(T,B):
    """column offsets that lay the narrower of two tables on the wider one"""
    a,b=T.shape[1],B.shape[1]
    if a==b: return [(0,0,a)]
    if abs(a-b)>4: return []
    return [((o,0,b) if a>b else (0,o,a)) for o in range(abs(a-b)+1)]
def cover(bl,K,yr,avail):
    B=bl['V']; N=len(B); out=[]; i=0
    while i<N:
        best=None
        for k,(lab,T) in avail:
            if k[4]!=bl['basis'] and bl['basis']!='other': continue
            n=len(T)
            if i+n>N: continue
            for (to,bo,m) in cols_fit(T,B):
                if m<4: continue
                X=B[i:i+n,bo:bo+m]; s,h=link(T[:,to:to+m],X); gap=abs(int(k[2][:4])-yr) if k[2][:4].isdigit() else 30
                q=s+.003*n-.004*gap-.05*(B.shape[1]-m)
                if s>=.8 and (best is None or q>best[0]): best=(q,k,n,to,bo,m,s,h)
        if best: out.append((i,)+best[1:]); i+=best[2]
        else: i+=1
    return out
def run(s,DD,G):
    K={k:v for k,v in G.items() if k[0]==s}; res=[]; order=sorted(DD,key=lambda k:IDX[k]['approved'] or IDX[k]['year'],reverse=True)
    for doc in order:
        r=IDX[doc]; yr=int(r['year']); av=str(MAP.get(doc,[0,r['avenant']])[1] or r['avenant'] or '?')
        for f in DD[doc]:
            for bl in blocks(f):
                c=cover(bl,K,yr,list(K.items())) if not bl.get('forced') else []; used=set(); tier='link'
                if not c:   # same rows and columns as a known grid of the same pay basis
                    same=[k for k,(l,T) in K.items() if T.shape==bl['V'].shape and k[4]==bl['basis']]; same=[k for k in same if k[5]==bl['group']] or same; same=[k for k in same if bl.get('tt') and k[3]==bl['tt'] and k in G and k[1][:1]!='x'] or same
                    if same: k=min(same,key=lambda k:abs(int(k[2][:4])-yr) if k[2][:4].isdigit() else 99); c=[(0,k,len(bl['V']),0,0,bl['V'].shape[1],0,None)]; tier='shape'
                rows=[]
                for (i,k,n,to,bo,m,sc,h) in c:
                    B=bl['V'][i:i+n]; q=bl['Q'][i:i+n]; lab,T=K[k]; used|=set(range(i,i+n)); full=(to==0 and bo==0 and T.shape==B.shape)
                    odd=np.zeros(B.shape,bool)
                    if h:
                        TT=T[:,to:to+m]; E=TT*h[1] if h[0]=='x' else TT+np.array([x if x is not None else np.nan for x in h[1]])[:,None]
                        odd[:,bo:bo+m]=~(np.abs(B[:,bo:bo+m]-E)<=.0021)
                    dt=bl['dates'][0] if len(bl['dates'])==1 else '?'+','.join(bl['dates'])
                    nk=[s,av,dt,str(bl['table'] or '?'),bl['basis'] if bl['basis']!='other' else k[4],bl['group'] or k[5],bl['regime'] or k[6]]; t0=nk[3]; j=1
                    while tuple(nk) in K: j+=1; nk[3]=f'{t0}#{j}'
                    nk=tuple(nk); K[nk]=(lab,np.where(odd&(q<2),np.nan,B))
                    res.append(dict(doc=doc,file=f,ids=bl['ids'][i:i+n],key=nk,tmpl=k,tier=tier,full=full,fit=(to,bo,m),score=round(float(sc),3),link=None if not h else h[1] if h[0]=='x' else '+',odd=odd,V=B,Q=q,rev=bl['rev'],bl={x:bl[x] for x in('dates','group','table','regime','supp','hb','text','forced') if x in bl}))
                miss=[bl['ids'][i] for i in range(len(bl['V'])) if i not in used]
                if miss: res.append(dict(doc=doc,file=f,tier='none',ids=miss,shape=bl['V'].shape,basis=bl['basis'],bl=bl))
    return res
def one(s):
    try: return s,run(s,D_[s],G_)
    except Exception as e:
        import traceback; return s,traceback.format_exc()
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    G_=known(); D_=docs(); S=sys.argv[1:] or sorted(D_,key=lambda s:-len(D_[s]))
    D_={k:dict(v) for k,v in D_.items()}
    with ProcessPoolExecutor(3) as ex: R=dict(ex.map(one,S))
    if len(sys.argv)<2: pickle.dump(R,open('asm2.pkl','wb'))
    T=collections.Counter()
    for s in sorted(R):
        a=R[s]
        if isinstance(a,str): print(s,a); continue
        L=[x for x in a if x['tier']=='link']; Z=[x for x in a if x['tier']=='shape']; N=[x for x in a if x['tier']=='none']
        c=dict(link=len(L),shape=len(Z),none=len(N),odd=sum(int(x['odd'].sum()) for x in L),dis=sum(int((x['Q']<2).sum()) for x in L+Z),cells=sum(x['V'].size for x in L+Z)); T.update(c); print(s,c,'none:',' '.join(f"{x['doc'][3:]}:{len(x['ids'])}/{x['shape'][0]}x{x['shape'][1]}{x['basis'][0]}" for x in N[:7]))
    print(T)
