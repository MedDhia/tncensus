"""dates by level: the tables of one shape in an agreement, in order of the wage level, take the agreement's dates in order -> fixtables.json"""
import json,collections,numpy as np,re
from dates import load,FIX
D=load(); TF={}; tid=lambda x:f"{x['file'][6:-5]}:{x['ids'][0]}"
for (s,doc),X in D.items():
    C=collections.defaultdict(list)
    for x in X:
        if not x['bl'].get('forced'): C[(x['key'][4],len(x['V']),x['V'].shape[1])].append(x)
    L=FIX[doc]
    for c,A in C.items():
        n=len(A); sc=[sum(np.sign(A[i]['V']-A[j]['V']).mean() for j in range(n) if j!=i) for i in range(n)]; A=[A[i] for i in np.argsort(sc)]
        if len(A)==len(L):
            for x,d in zip(A,L):
                TF[tid(x)]=d; r=[q for q in x['bl']['dates'] if q in L]
                if r and d not in r: print('HEADING SAYS',tid(x),c,r,'rank says',d)
        elif len(L)==1:
            for x in A: TF[tid(x)]=L[0]
        else: print('COUNT',s,doc,c,len(A),L,[(tid(x)[12:],round(float(np.median(x['V'])),3),x['bl']['dates'],x['root'][3:6]) for x in A])
json.dump(TF,open('fixtables.json','w'),indent=0); print(len(TF))
