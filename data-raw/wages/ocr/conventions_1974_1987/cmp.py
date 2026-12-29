import sys,pickle,collections; sys.path.insert(0,'o74')
from typed import *
RR=pickle.load(open('o74/res.pkl','rb')); P=collections.defaultdict(list)
for (k,t),(V,S,_,_) in RR.items():
    for r,s in zip(V,S): P[k].append((r,s))
tot=eq=mis=0;nr=0
for s,t in T.items():
    for gi,g in enumerate(t['grids']):
        lab=g.get('lab')
        for i,r in enumerate(g['rows']):
            c=[None if x=='-' else x for x in r.cells('m' if g['basis']=='monthly' else 'h')]
            v=[None if x is None else round(float(x.strip('*~'))*(1000 if g['basis']=='monthly' else 1),2) for x in c]
            segs=[(g['page'],v)] if 'split' not in g else [(g['page'],v[:15]),(g['split'][1],v[15:])]
            for p,vv in segs:
                key=f"{t['pdf']}_{p:03d}"; best=(-1,None,0)
                for ro,so in P.get(key,[]):
                    for off in range(-3,4):
                        n=sum(1 for j,x in enumerate(vv) if x is not None and 0<=j+off<len(ro) and ro[j+off] in (x,round(x),x*10,round(x*1000)))
                        if n>best[0]: best=(n,(ro,so),off)
                m=len([x for x in vv if x is not None]); 
                if best[1] is None or best[0]<.5*m: nr+=1; print('NO',s,gi,i,p,best[0],m); continue
                ro,so=best[1];off=best[2]
                for j,x in enumerate(vv):
                    if x is None: continue
                    tot+=1; y=ro[j+off] if 0<=j+off<len(ro) else None
                    if y in (x,round(x),x*10,round(x*1000)): eq+=1
                    elif y is not None and so[j+off] in 'ALa' : mis+=1; print('MIS',s,gi,i,j+1,'typed',c[j if p==g['page'] else j+15],'ocr',y,so[j+off])
print(tot,eq,mis,nr)
