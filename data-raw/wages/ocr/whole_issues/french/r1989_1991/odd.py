import pickle,numpy as np,json,cv2,sys,io,contextlib,re,os
from final import tid
from grid import clean
D,fam=pickle.load(open('values.pkl','rb')); RL=json.load(open('relat.json'))
src=open('doubt.py').read(); exec(src[src.index('CI={}'):src.index('W,HH=')])
SEEN={**json.load(open('auto2.json')),**json.load(open('eye.json'))}; SEEN2=json.load(open('odd_ok.json')) if os.path.exists('odd_ok.json') else {}
L=[];rowlist=[];nolink=[]
for f,X in fam.items():
    X=sorted([x for x in X if x['doc'] not in('ar-2014-0022','ar-2022-0034')],key=lambda x:x['date'])
    for a,b in zip(X,X[1:]):
        n=min(a['F'].shape[1],b['F'].shape[1]); A,B=a['F'][:,:n],b['F'][:,:n]; d=B-A; r=np.median(B/A); bad=np.abs(d-A*(r-1))>.0011+2e-6*B
        for i in range(len(A)):
            if not bad[i].any(): continue
            m=np.median(d[i]); o=[j for j in range(n) if abs(d[i,j]-m)>.0011+1e-9]
            if not o: continue
            rb=np.where(bad[i])[0]
            if len(rb)<=max(2,.3*n) and len(rb)<len(o): o=list(rb)
            if len(o)<=max(2,n*.35): L+=[(a,b,i,j) for j in o]
            else: rowlist.append((a,b,i))
        k=sum(1 for q in rowlist if q[0] is a and q[1] is b)
        if k: nolink.append((tid(b),k,len(A)))
if __name__=='__main__':
    S=[];SQ=set()
    for a,b,i,j in L:
        for x in (a,b):
            q=(tid(x),i,int(j))
            if q not in SQ and x['S'][i,j] not in 'tE' and x['bad'][i,j+(len(x['drop']) and 0)] and '|'.join(map(str,q)) not in SEEN: SQ.add(q); S.append((q,x))
    print(len(L),'odd transitions',len(S),'cells; rows without rule',len(rowlist)); 
    S=[s for s in S if '|'.join(map(str,s[0])) not in SEEN2]
    W,H=230,60; T=[]; idx=[]
    for n,((t,i,j),x) in enumerate(S):
        c=cell(x,i,j+(len(x['drop']) and 0)); s=min(40/c.shape[0],170/c.shape[1]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
        b=np.full((H,W),255,np.uint8); b[18:18+c.shape[0],4:4+c.shape[1]]=c; cv2.putText(b,f"{n} {x['F'][i,j]:.3f} {x['S'][i,j]}",(3,13),0,.45,0,1); b[-1]=150; b[:,-1]=150; T.append(b); idx.append((n,t,i,j,float(x['F'][i,j]),x['S'][i,j]))
    while len(T)%7: T.append(np.full((H,W),255,np.uint8))
    R=[np.hstack(T[k:k+7]) for k in range(0,len(T),7)]; P=20
    for p in range(0,len(R),P): cv2.imwrite(f'odd_{p//P}.png',np.vstack(R[p:p+P]))
    json.dump(idx,open('odd.json','w')); print(len(S),'shown',(len(R)+P-1)//P,'sheets'); 
