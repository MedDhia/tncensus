"""strip.py out width [key:page:ti:r0-r1 ...|auto]  row strips (raw deskewed) with ids"""
import sys,cv2,json,numpy as np
W=int(sys.argv[2]); S=[]
for a in sys.argv[3:]:
    k,p,ti,rr=a.split(':'); f=f'../gap/r/{k}_{int(p):03d}'; d=json.load(open(f+'.gj')); g=cv2.imread(f+'.g.png',0); t=d['tabs'][int(ti)]; H=t['H']
    r0,r1=(map(int,rr.split('-')) if '-' in rr else (int(rr),int(rr)))
    for r in range(r0,r1+1):
        y=t['ys'][r]; im=g[int(y-1.0*H):int(y+1.0*H),int(t['cols'][0][0])-15:int(t['cols'][-1][1])+15]; im=cv2.resize(im,(W,int(im.shape[0]*W/im.shape[1])),interpolation=cv2.INTER_AREA)
        h=np.full((14,W),255,np.uint8); cv2.putText(h,f'{k}:{p}:{ti} r{r}',(2,11),0,.38,0,1); S+=[h,im]
cv2.imwrite(sys.argv[1],np.vstack(S))
