"""stage C: chain a sector's texts outwards from its known grids; accept a table when a known grid explains it"""
from match import *
import heads as HD
TH=.8
def docs(sector):
    D=collections.defaultdict(list)
    for f in sorted(glob.glob('pages/*.json')):
        k=os.path.basename(f)[:-9]; r=IDX.get(k)
        if r and r['sector']==sector: D[k].append(f)
    return D
def tables(f):
    d=json.load(open(f)); h=f[:-4]+'head'
    H=json.load(open(h)) if os.path.exists(h) else HD.heads(f)[1]
    return d,H
def cover(V,Q,cands,date):
    """tile the rows of one printed table with known grids; returns [(row0,n,key,rev,off,score,link)] and uncovered rows"""
    out=[];i=0;N=len(V);miss=[]
    while i<N:
        b=None
        for k,(lab,T) in cands.items():
            n,m=T.shape
            if i+n>N or m>V.shape[1]: continue
            for off in range(V.shape[1]-m+1):
                for rev in (-1,1):
                    s,h=link(T,V[i:i+n,off:off+m][:,::rev]); gap=abs(int(k[2][:4])-date) if k[2][:4].isdigit() else 30
                    q=(round(s,2)+.002*n-.004*gap)
                    if s>=TH and (b is None or q>b[0]): b=(q,i,n,k,rev,off,s,h)
        if b: out.append(b[1:]); i+=b[2]
        else: miss.append(i); i+=1
    return out,miss
def run(sector,G,verbose=True):
    K={k:v for k,v in G.items() if k[0]==sector}; DD=docs(sector); done=set(); acc=[]
    order=sorted(DD,key=lambda k:IDX[k]['approved'] or IDX[k]['year'],reverse=True); bad=[]
    for k in order:
        r=IDX[k]; yr=int(r['year'])
        for f in DD[k]:
            d,H=tables(f); V,Q=consensus(d); prev=None
            for t in H:
                rows=t['rows']; A,Qa=V[rows[0]:rows[-1]+1],Q[rows[0]:rows[-1]+1]; o,miss=cover(A,Qa,K,yr)
                for (i,n,key,rev,off,s,h) in o:
                    lab,T=K[key]; m=T.shape[1]; B=A[i:i+n,off:off+m][:,::rev]; q=Qa[i:i+n,off:off+m][:,::rev]
                    dt=t['dates'][-1] if len(t['dates'])==1 else '?'+','.join(t['dates'])
                    nk=(sector,str(r['avenant'] or '?'),dt,str(t['table'] or '?'),key[4],t['group'] or key[5],t['regime'] or key[6]); base=nk; c=1
                    while nk in K: c+=1; nk=base[:3]+(base[3]+f'#{c}',)+base[4:]
                    exp=T*h[1] if h[0]=='x' else T+np.array([x if x is not None else np.nan for x in h[1]])[:,None]
                    off_=np.abs(B-exp)>.0021
                    if s>=.97 or s>=TH: K[nk]=(lab,np.where(off_|(q<2)&off_,np.nan,B))
                    acc.append(dict(file=f,rows=(rows[0]+i,n),key=nk,tmpl=key,rev=rev,off=off,score=round(float(s),3),link=h if h[0]=='x' else ('+',None),basis_h=t['basis'],bad=int(off_.sum()),dis=int((q<2).sum()),text=t['text']))
                if miss: bad.append((f,len(rows),A.shape[1],len(miss),t['dates'],t['basis'],t['group']))
    return acc,bad,K,order
if __name__=='__main__':
    G=known(); secs=sys.argv[1:] or sorted({k[0] for k in G}|{r['sector'] for r in IDX.values() if r['sector']})
    for s in secs:
        acc,bad,K,order=run(s,G)
        if not order: continue
        print(f'== {s}: {len(order)} texts, {len(acc)} tables matched, {sum(a["bad"] for a in acc)} odd cells, {len(bad)} not matched')
        for a in acc: print('  ',a['file'][6:-5],a['rows'],a['key'][1:],'<-',a['tmpl'][2],a['score'],(a['link'][0],round(a['link'][1],4) if a['link'][1] else ''),'odd',a['bad'],'dis',a['dis'],a['basis_h'] if a['basis_h']!=a['key'][4] else '')
        for b in bad: print('   ??',*b)
