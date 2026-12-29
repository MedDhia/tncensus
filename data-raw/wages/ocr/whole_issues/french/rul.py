import sys,cv2,os
for a in sys.argv[1:]:
    v,p=a.rsplit(':',1); q=v.split('-'); im=cv2.imread(f"../ocr/pages/i_{v[1:3]}_{q[1]}_{q[2]}_{int(p):03d}.png",0)
    s=1500/max(im.shape); im=cv2.cvtColor(cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),cv2.COLOR_GRAY2BGR)
    for x in range(0,im.shape[1],50):
        cv2.line(im,(x,0),(x,im.shape[0]),(120,200,120) if x%100 else (60,60,255),1)
        if x%100==0:
            for y in(12,im.shape[0]-6): cv2.putText(im,str(x),(x+2,y),0,.4,(0,0,255),1)
    for y in range(0,im.shape[0],100): cv2.putText(im,str(y),(0,y+4),0,.4,(255,0,0),1); cv2.line(im,(0,y),(im.shape[1],y),(255,200,150),1)
    cv2.imwrite(f'v/r_{q[1]}_{q[2]}_{int(p):03d}.png',im); print(f'v/r_{q[1]}_{q[2]}_{int(p):03d}.png',im.shape)
