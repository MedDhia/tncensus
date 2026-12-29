from exp import *
import collections
def exp1(t,i,j):
    x=XX[t]; X=ser[t]; k=next(n for n,q in enumerate(X) if q is x); out=[]
    for q in (X[k-1] if k else None, X[k+1] if k+1<len(X) else None):
        if q is None or len(q['F'])!=len(x['F']): continue
        n=min(q['F'].shape[1],x['F'].shape[1])
        if j>=n: continue
        d=np.round(x['F'][i,:n]-q['F'][i,:n],3); m,c=collections.Counter(d.tolist()).most_common(1)[0]
        if c<.8*n: continue
        out.append(round(float(q['F'][i,j]+m),3))
    return out
O=[];R=collections.Counter()
for t,x in XX.items():
    F=x['F']
    for i in range(len(F)):
        for j in range(F.shape[1]):
            if x['S'][i,j] in 'eE': continue
            a=[v for v in exp1(t,i,j)]
            if not a: continue
            v=F[i,j]
            if all(abs(v-e)>.0005 and abs(v-e)<.0031 for e in a) and len(set(a))==1:
                O.append((t,i,j,float(v),a[0],len(a),str(x['S'][i,j]),float(x['P'][i,j]),float(x['O'][i,j])))

print(len(O)); print(collections.Counter((round(abs(o[3]-o[4]),3),o[6],o[5]) for o in O)); print(collections.Counter(('exp is a reading' if o[4] in (o[7],o[8]) else 'no',o[6]) for o in O)); json.dump(O,open('ones.json','w'))
