"""re-read rows of a cut page with the column borders moved: key page tab r0 r1 dx"""
import sys; sys.path[:0]=['../gap','../ocr']
from gcut2 import *
k,p,ti,r0,r1,dx=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
f=f'../gap/r/{k}_{p:03d}'; d=json.load(open(f+'.gj')); q=cv2.imread(f+'.g.png',0); b,er,hh,_=comps(q); c=q.copy(); c[cv2.dilate(er,np.ones((3,3),np.uint8))>0]=255; t=d['tabs'][ti]; H=t['H']; ch=0
for r in range(r0,r1+1):
    y=t['ys'][r]; ims=[]
    for l,rr in t['cols']:
        im=c[int(y-.8*H):int(y+.8*H),l+dx+4:rr+dx-3].copy(); kk=(im<150).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(kk,8)
        for u in range(1,n):
            sx,sy,sw,sh,sa=st[u]
            if (sx<=1 or sx+sw>=im.shape[1]-1) and sw<=9: im[lab==u]=255; kk[lab==u]=0
        m=int(.35*H); cc=np.flatnonzero(kk.sum(0)); im=cv2.copyMakeBorder(im,0,0,m,m,cv2.BORDER_CONSTANT,value=255); ims.append(im[:,cc[0]:cc[-1]+2*m+1] if len(cc)>8 else np.full((int(1.6*H),60),255,np.uint8))
    A=[v.replace(' ','') for v,_ in rec(ims)]; O=[v for v,_ in own(ims)]; ch+=sum(u!=v for u,v in zip(O,t['own'][r])); t['pp'][r]=A; t['own'][r]=O; print(r,' '.join(O))
json.dump(d,open(f+'.gj','w')); print('changed',ch)
