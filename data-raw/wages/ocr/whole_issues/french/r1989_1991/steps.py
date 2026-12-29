"""cells that break an even run of steps along the row while a value one digit away would not; readers agreeing or not"""
import json,numpy as np
from pred import *
S=[]; EY=json.load(open('eye.json'))
for t,x in V.items():
    w=x['W']; n=w.shape[1]
    if n<5: continue
    for r in range(len(w)):
        a=w[r]; d=np.diff(a); s=np.median(d)
        if s<=0: continue
        for j in range(n):
            e=[]
            if 0<j<n-1 and abs(a[j+1]-a[j-1]-2*s)<.25*s: e=(a[j-1]+a[j+1])/2
            elif j==0 and abs(a[2]-a[1]-s)<.1*s: e=2*a[1]-a[2]
            elif j==n-1 and abs(a[-2]-a[-3]-s)<.1*s: e=2*a[-2]-a[-3]
            else: continue
            if abs(a[j]-e)<max(.12*s,.0021): continue
            k=f'{t}|{r}|{j}'
            if k in EY: continue
            # one digit away
            m=str(int(round(a[j]*1000))); best=None
            for i in range(len(m)):
                for c in '0123456789':
                    v=int(m[:i]+c+m[i+1:])/1000
                    if abs(v-e)<max(.06*s,.0011) and (best is None or abs(v-e)<abs(best-e)): best=v
            if best is not None: S.append((t,r,j,round(float(a[j]),3),best,round(float(e),3)))
json.dump(S,open('steps.json','w')); print(len(S)); import collections; print(collections.Counter(q[0] for q in S).most_common(15))
