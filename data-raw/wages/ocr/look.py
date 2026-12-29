import cv2,json,sys,numpy as np
out=[]
for a in sys.argv[2:]:
    p,r0,r1=a.split(':'); r0,r1=int(r0),int(r1); d=json.load(open(f'pages/{p}.json')); im=cv2.imread(f'pages/{p}.png',0); H=d['H']; c=im[max(0,int(d['ys'][r0]-1.2*H)):int(d['ys'][min(r1,len(d['ys'])-1)]+1.2*H)]
    x0=int(min(c0 for c0,_ in d['cols'])-2*H); x1=int(max(c1 for _,c1 in d['cols'])+9*H); c=c[:,max(0,x0):x1]; W=1800; c=cv2.resize(c,None,fx=W/c.shape[1],fy=W/c.shape[1],interpolation=cv2.INTER_AREA)
    b=np.full((18,W),220,np.uint8); cv2.putText(b,a,(3,14),0,.45,0,1); out+=[b,c]
cv2.imwrite(sys.argv[1],np.vstack(out))
