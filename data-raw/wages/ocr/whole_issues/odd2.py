from odd import *
S=[];SQ=set()
for a,b,i in rowlist:
    n=min(a['F'].shape[1],b['F'].shape[1]); A,B=a['F'][i,:n],b['F'][i,:n]; d=B-A; m=abs(np.median(d))
    for j in range(n):
        nb=[d[k] for k in (j-2,j-1,j+1,j+2) if 0<=k<n]; lo,hi=min(nb),max(nb)
        if d[j]<lo-.12*m or d[j]>hi+.12*m:
            for x in (a,b):
                q=(tid(x),i,j)
                if q not in SQ and x['S'][i,j] not in 'tE' and x['bad'][i,j] and '|'.join(map(str,q)) not in SEEN: SQ.add(q); S.append((q,x))
print(len(rowlist),len(S)); T=[];idx=[]
W,H=230,60
for n,((t,i,j),x) in enumerate(S[:280]):
    c=cell(x,i,j); s=min(40/c.shape[0],170/c.shape[1]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    b=np.full((H,W),255,np.uint8); b[18:18+c.shape[0],4:4+c.shape[1]]=c; cv2.putText(b,f"{n} {x['F'][i,j]:.3f} {x['S'][i,j]}",(3,13),0,.45,0,1); b[-1]=150; b[:,-1]=150; T.append(b); idx.append((n,t,i,j,float(x['F'][i,j]),str(x['S'][i,j])))
while len(T)%7: T.append(np.full((H,W),255,np.uint8))
R=[np.hstack(T[k:k+7]) for k in range(0,len(T),7)]
for p in range(0,len(R),20): cv2.imwrite(f'oddb_{p//20}.png',np.vstack(R[p:p+20]))
json.dump(idx,open('oddb.json','w')); import collections; print(collections.Counter(q[1] for q in idx))
