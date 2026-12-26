"""label columns of tables side by side: python3 lab4.py out.png page page ..."""
import cv2,json,sys,numpy as np
I=[]
for p in sys.argv[2:]:
    im=cv2.imread(f'pages/vfr-{p}.png',0); d=json.load(open(f'pages/vfr-{p}.json')); H=d['H']; y=d['ys']; c=d['cols']
    a=im[max(0,int(y[0]-7*H)):int(y[-1]+2*H), 0:int(c[1][1]+.5*H)]
    ink=(a<128).mean(0); nz=np.where(ink>.004)[0]; a=a[:,max(0,nz[0]-5):]
    k=560/a.shape[0]; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)[:,:700]
    a=cv2.copyMakeBorder(a,22,580-22-a.shape[0]+22,4,8,cv2.BORDER_CONSTANT,value=255); cv2.putText(a,p,(3,15),0,.5,0,1); a[:,-2:]=0; I.append(a)
cv2.imwrite('v/'+sys.argv[1],np.hstack(I)); print(np.hstack(I).shape)
