"""tick.py out width key:page ... deskewed page with coordinate ticks (full-res px /100)"""
import sys,cv2,numpy as np
P=[];W=int(sys.argv[2])
for a in sys.argv[3:]:
    k,p=a.split(':'); g=cv2.imread(f'../gap/r/{k}_{int(p):03d}.g.png',0); d=g<150; ys=np.flatnonzero(d.sum(1)>40); y0,y1=ys[0],ys[-1]; f=W/g.shape[1]
    s=cv2.resize(g[y0:y1],None,fx=f,fy=f,interpolation=cv2.INTER_AREA); s=cv2.copyMakeBorder(s,30,0,40,0,cv2.BORDER_CONSTANT,value=255)
    for x in range(0,g.shape[1],200): X=int(x*f)+40; cv2.line(s,(X,22),(X,29),0,1); cv2.putText(s,str(x//100),(X-6,20),0,.38,0,1)
    for y in range(y0-y0%100+100,y1,100): Y=int((y-y0)*f)+30; cv2.line(s,(32,Y),(39,Y),0,1); cv2.putText(s,str(y//100),(4,Y+4),0,.38,0,1)
    cv2.putText(s,a,(300,10),0,.4,0,1); P.append(s)
cv2.imwrite(sys.argv[1],np.vstack(P))
