from odd import *
import random
random.seed(20261225); P=[]
for f,X in fam.items():
    for x in X:
        if x['text'] or x['drop'] or x['doc'] in('ar-2014-0022','ar-2022-0034','ar-2022-0026'): continue
        P+= [(x,r,j) for r in range(x['F'].shape[0]) for j in range(x['F'].shape[1])]
S=random.sample(P,300); print(len(P)); T=[]
W,H=200,46
for n,(x,r,j) in enumerate(S):
    c=cell(x,r,j); s=min(28/c.shape[0],190/c.shape[1]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    b=np.full((H,W),255,np.uint8); b[17:17+c.shape[0],4:4+c.shape[1]]=c; cv2.putText(b,f"{n} {x['F'][r,j]:.3f}",(3,12),0,.45,0,1); b[-1]=150; b[:,-1]=150; T.append(b)
R=[np.hstack(T[k:k+8]) for k in range(0,296,8)]
cv2.imwrite('s0.png',np.vstack(R[:19])); cv2.imwrite('s1.png',np.vstack(R[19:]))
