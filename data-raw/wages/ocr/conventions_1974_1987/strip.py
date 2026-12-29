import pickle,numpy as np,cv2,sys
R=pickle.load(open('o74/res.pkl','rb')); out=[];n=0
def pred(V):
    # neighbour prediction
    P=[]
    for j in range(len(V)):
        L=[k for k in range(len(V)) if k!=j and V[k]]; L.sort(key=lambda k:abs(k-j)); L=sorted(L[:4]); 
        P.append(float(np.polyval(np.polyfit(L,[V[k] for k in L],1),j)) if len(L)>=2 else None)
    return P
S_=[]
for (k,ti),(V,S,t,rot) in sorted(R.items()):
    if k<'fr_1983': continue
    g=None
    for i in range(len(V)):
        P=pred(V[i]); bad=[]
        for j,s in enumerate(S[i]):
            v=V[i][j]
            if s in 'M?l' or v is None: bad.append(j)
            elif s in 'Da' and P[j] and abs(v-P[j])>max(2.2,.006*v): bad.append(j)
        if not bad: continue
        n+=len(bad)
        if g is None: g=cv2.imread(f'o74/r/{k}.g.png',0)
        H=t['H']; b=t['box'][i]; x0=max(0,b[0][0]-int(6*H)); x1=b[-1][2]+10; y0=max(0,min(q[1] for q in b)-6); y1=max(q[3] for q in b)+6
        c=g[y0:y1,x0:x1]; f=1270/c.shape[1]; c=cv2.resize(c,(1270,int(c.shape[0]*f)),interpolation=cv2.INTER_AREA)
        z=np.full((17,1270),255,np.uint8); cv2.putText(z,f'{k[3:]}.{ti}r{i}',(0,12),0,.36,0,1)
        for j in range(len(b)):
            x=int((b[j][0]-x0)*f); m='*' if j in bad else ''
            cv2.putText(z,m+(str(V[i][j]) if V[i][j] else '?')+(S[i][j] if j in bad else ''),(max(x-4,70 if j==0 else 0),13),0,.4 if j in bad else .33,0,1)
        S_.append(np.vstack([z,c,np.full((4,1270),200,np.uint8)]))
print(len(S_),n)
pg=[];cur=[];h=0
for s in S_:
    if h+s.shape[0]>1500: pg.append(np.vstack(cur)); cur=[];h=0
    cur.append(s);h+=s.shape[0]
pg.append(np.vstack(cur)); print(len(pg))
for a in range(0,len(pg),2):
    q=pg[a:a+2]; m=max(x.shape[0] for x in q); cv2.imwrite(f'o74/S{a//2}.png',np.hstack([cv2.copyMakeBorder(x,0,m-x.shape[0],0,10,cv2.BORDER_CONSTANT,value=255) for x in q]))
