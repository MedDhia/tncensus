"""page with detected rows (index) and columns drawn: python3 ov.py <vdoc> page ..."""
import json,cv2,sys,os
v=sys.argv[1]
for p in sys.argv[2:]:
    f=f'pages/{v}_{int(p):03d}'; d=json.load(open(f+'.json')); im=cv2.cvtColor(cv2.imread(f+'.png',0),cv2.COLOR_GRAY2BGR)
    for i,y in enumerate(d['ys']): y=int(y); cv2.line(im,(0,y),(im.shape[1],y),(0,0,255),1); cv2.putText(im,str(i),(3,y),0,1.0,(255,0,0),2)
    for a,b in d['cols']: cv2.line(im,(int(a),0),(int(a),im.shape[0]),(0,160,0),1); cv2.line(im,(int(b),0),(int(b),im.shape[0]),(0,160,0),1)
    s=min(1,1500/max(im.shape)); cv2.imwrite(f'v/ov_{p}.png',cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)); print(p,len(d['ys']),len(d['cols']),im.shape)
