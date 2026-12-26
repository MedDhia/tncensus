"""for a list of cells: value now, and the values foretold by the same row at the other dates (usual raise of the row)"""
import json,sys,pickle,collections,numpy as np
from apply import *
D,fam=values(); V={}; FAM={}
for f,X in fam.items():
    for x in X: V[tid(x)]=x; FAM[tid(x)]=X
def pred(t,r,j):
    x=V[t]; w=x['W']; out=[]
    for y in FAM[t]:
        if y is x or y['W'].shape!=w.shape: continue
        d=np.round(w[r]-y['W'][r],3); ok=(w[r]>0)&(y['W'][r]>0); ok[j]=False
        if not ok.any(): continue
        c=collections.Counter(d[ok]).most_common(1)[0]; out.append((round(float(y['W'][r,j]+c[0]),3),c[1],str(y['date'])[:4]))
    return out
if __name__=='__main__':
    L=json.load(open(sys.argv[1]))
    for n,q in enumerate(L):
        t,r,j=(q[0],q[1],q[2]) if sys.argv[1].startswith('doubt') else (q[1],q[2],q[3])
        w=V[t]['W'][r]; p=pred(t,r,j); g=q[5] if sys.argv[1].startswith('doubt') else q[4]
        a=[x[0] for x in p if x[1]>=4]
        if a and all(abs(x-g)<.0005 for x in a): continue
        print(n,t[4:],r,j,'now',g,'row',w[max(0,j-1)],w[min(j+1,len(w)-1)],'pred',p[:4])
