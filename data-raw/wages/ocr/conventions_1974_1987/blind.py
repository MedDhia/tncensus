import sys,pickle,random,collections,numpy as np,cv2; sys.path.insert(0,'o74')
from typed import T
R3=pickle.load(open('o74/res3.pkl','rb')); RR=pickle.load(open('o74/res.pkl','rb')); random.seed(1983)
A=[]
for (k,t),(V,S,tt,_) in R3.items():
    if k<'fr_1983' or '1987_057_027' in k: continue
    n=len(tt['box'][0])-len(V[0])
    for i,r in enumerate(V):
        for j,v in enumerate(r):
            if not isinstance(v,str): A.append((k,tt,i,j+n,v))
B=[]
P=collections.defaultdict(list)
for (k,t),(V,S,tt,_) in RR.items():
    for i,r in enumerate(V): P[k].append((r,tt,i))
for s,t in T.items():
    for g in t['grids']:
        if 'split' in g: continue
        k=f"{t['pdf']}_{g['page']:03d}"
        for r in g['rows']:
            m=1000 if g['basis']=='monthly' else 1
            v=[None if x=='-' else round(float(x.strip('*~'))*m,2) for x in r.cells('m' if m>1 else 'h')]
            best=(0,)
            for ro,tt,i in P.get(k,[]):
                for off in range(-3,4):
                    n=sum(1 for j,x in enumerate(v) if x is not None and 0<=j+off<len(ro) and ro[j+off] in (x,round(x)))
                    if n>best[0]: best=(n,tt,i,off,len(ro))
            if best[0]>=.4*len(v):
                for j,x in enumerate(v):
                    if x is not None and 0<=j+best[3]<best[4]: B.append((k,best[1],best[2],j+best[3],x))
print(len(A),len(B)); S=random.sample(A,60)+random.sample(B,40); G={};E=[]
for n,(k,tt,i,j,v) in enumerate(S):
    g=G.setdefault(k,cv2.imread(f'o74/r/{k}.g.png',0)); b=tt['box'][i][j]; H=tt['H']
    q=g[max(0,b[1]-6):b[3]+6,max(0,b[0]-int(.8*H)):b[2]+int(.8*H)]; q=cv2.resize(q,(230,min(75,int(q.shape[0]*230/q.shape[1]))),interpolation=cv2.INTER_AREA)
    q=cv2.copyMakeBorder(q,14,75-q.shape[0],3,3,cv2.BORDER_CONSTANT,value=225); cv2.putText(q,str(n),(2,11),0,.4,0,1); E.append(q)
cv2.imwrite('o74/B.png',np.vstack([np.hstack(E[i:i+10]) for i in range(0,100,10)])); pickle.dump([(s[0],s[2],s[3],s[4]) for s in S],open('o74/B.pkl','wb'))
