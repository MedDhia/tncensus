"""stage B: identify each page table by comparing it with known grids of the sector"""
import csv,json,glob,re,os,sys,collections,statistics
import numpy as np
W='/home/user/tncensus/data-raw/wages/'; sys.path.insert(0,W); sys.dont_write_bytecode=True
import jort_titles as J
IDX={r['key']:dict(r,**J.parse(r['title'])) for r in csv.DictReader(open(W+'csv/jort_text_index.csv'))}
if os.path.exists('vdocs.json'): IDX.update(json.load(open('vdocs.json')))
z=lambda v:re.sub(r'\D','',v).lstrip('0')
def known():
    G=collections.OrderedDict()
    for r in csv.DictReader(open(W+'csv/wage_grids.csv')):
        k=(r['sector'],r['avenant'],r['effective_date'],r['table_no'],r['pay_basis'],r['staff_group'],r['regime_hours'])
        G.setdefault(k,collections.OrderedDict()).setdefault((r['category'],r['subcategory']),[]).append(float(r['value']) if r['value'] else np.nan)
    G={k:(list(g),np.array(list(g.values()))) for k,g in G.items() if len({len(x) for x in g.values()})==1}
    for x in extras():
        V,Q=consensus(json.load(open(x['file']))); T=V[x['rows']]
        if np.sign(np.diff(T,axis=1)).sum()<0: T=T[:,::-1]
        G[xkey(x)]=([tuple(l) for l in x['labels']],T)
    return G
def extras(): return json.load(open('extra.json')) if os.path.exists('extra.json') else []
def xkey(x): return (x['sector'],'x'+x['av'],x['date'],'x'+x['tno'],x['basis'],x['grp'],x['reg'])
def consensus(d):
    """value in millimes and trust: 2 both readers agree, 1 only the trained reader, 0 nothing"""
    V=[];Q=[]
    for a,b in zip(d['pp'],d['own']):
        v=[];q=[]
        for x,y in zip(a,b):
            x=z(x); v.append(int(y or x or 0)); q.append(2 if x==y.lstrip('0') and x else 1)
        V.append(v);Q.append(q)
    V=np.array(V,float)/1000
    if d.get('half'): V=halves(V)
    return V,np.array(Q)
def halves(V):
    V=np.array(V,float); h=(V>2)&(V<10); V[h]/=10; return V   # hourly wages printed with half a millime: 0,6575
def link(A,B):
    """share of cells of B explained by A: common factor, or one amount per row; NaN skipped"""
    ok=~np.isnan(A)&(B>0)&(A>0)
    if ok.sum()<6: return 0,None
    f=np.median((B/np.where(A>0,A,np.nan))[ok]); a=np.abs(B-A*f)<=.0016+.0006*0; s1=(a&ok).sum()/ok.sum()
    dif=B-A; c=[]
    m=np.zeros_like(ok)
    for i in range(len(A)):
        x=[round(v,3) for v,o in zip(dif[i],ok[i]) if o]
        if not x: c.append(None); continue
        k=collections.Counter(x).most_common(1)[0]; c.append(k[0]); m[i]=np.abs(dif[i]-k[0])<=.0011
        if k[1]<2: m[i]=False
    s2=(m&ok).sum()/ok.sum()
    return (s1,('x',float(f))) if s1>=s2 else (s2,('+',c))
def match(d,sector,G):
    V,Q=consensus(d); out=[]
    for k,(lab,T) in G.items():
        if k[0]!=sector: continue
        n,m=T.shape
        for off in range(0,V.shape[1]-m+1):
            for i in range(0,len(V)-n+1):
                for rev in (1,-1):
                    B=V[i:i+n,off:off+m][:,::rev]; s,h=link(T,B); 
                    if s>.35: out.append((round(s,3),k,i,off,rev,h))
    return sorted(out,key=lambda x:-x[0])
if __name__=='__main__':
    G=known()
    for f in sorted(glob.glob('pages/*.json')):
        d=json.load(open(f)); k=d['pdf'][:-4]; r=IDX[k]; V,Q=consensus(d); print(f,r['sector'],r['avenant'],r['approved'],V.shape,'agree',round((Q==2).mean(),3))
        for x in match(d,r['sector'],G)[:4]: print('   ',x[0],x[1][1:],x[2:5],str(x[5])[:70])
