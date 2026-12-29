from odd import *
U=json.load(open('unseen.json')); XX={tid(x):x for X in fam.values() for x in X}; W,H=230,60; T=[]
ser={}
for f,X in fam.items():
    for x in X: ser[tid(x)]=sorted(X,key=lambda q:q['date'])
U.sort(); 
for n,(t,i,j) in enumerate(U):
    x=XX[t]; c=cell(x,i,j); s=min(40/c.shape[0],220/c.shape[1]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    b=np.full((H,W),255,np.uint8); b[18:18+c.shape[0],4:4+c.shape[1]]=c; cv2.putText(b,f"{n} {x['F'][i,j]:.3f} {x['S'][i,j]}",(3,13),0,.45,0,1); b[-1]=150; b[:,-1]=150; T.append(b)
    r=x['F'][i]; print(n,t,i,j,'val',r[j],'state',x['S'][i,j],'| neighbours in time',[(q['date'][:4],float(q['F'][i,j])) for q in ser[t] if q['F'].shape[1]>j and i<len(q['F'])])
while len(T)%7: T.append(np.full((H,W),255,np.uint8))
cv2.imwrite('unseen.png',np.vstack([np.hstack(T[k:k+7]) for k in range(0,len(T),7)]))
