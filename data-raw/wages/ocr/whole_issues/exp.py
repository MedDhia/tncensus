from odd import *
import csv
def load(): return json.load(open('unseen.json'))
XX={tid(x):x for X in fam.values() for x in X}; ser={}
for f,X in fam.items():
    for x in X: ser[tid(x)]=sorted(X,key=lambda q:q['date'])
KG=collections.defaultdict(list) if 'collections' in globals() else None
def exp(t,i,j):
    x=XX[t]; out=[]
    X=ser[t]; k=next(n for n,q in enumerate(X) if q is x)
    for q in (X[k-1] if k else None, X[k+1] if k+1<len(X) else None):
        if q is None or len(q['F'])!=len(x['F']): out.append(None); continue
        n=min(q['F'].shape[1],x['F'].shape[1]); d=x['F'][i,:n]-q['F'][i,:n]; out.append(round(float(q['F'][i,j]+np.median(d)),3) if j<n else None)
    return out
if __name__=='__main__':
    U=sorted(map(tuple,load()))
    for n,(t,i,j) in enumerate(U):
        x=XX[t]; print(n,t,i,j,x['F'][i,j],x['S'][i,j],'P/O',float(x['P'][i,j]) if j<x['P'].shape[1] else '',float(x['O'][i,j]),'exp from prev,next',exp(t,i,j))
