"""rowimg.py out tid r0 r1 : strip of the page with the rows of a table"""
import sys,json,cv2,numpy as np
from zoom import V
def strip(t,a,b):
    x=V[t]; p=t.rsplit(':',1)[0]; im=cv2.imread(f'pages/{p}.png',0); d=json.load(open(f'pages/{p}.json')); y=[d['ys'][i] for i in x['ids'][a:b+1]]; H=d['H']
    return im[int(max(0,min(y)-1.5*H)):int(max(y)+1.5*H),max(0,int(d['cols'][0][0]-3*H)):int(d['cols'][-1][1]+2*H)]
if __name__=='__main__':
    S=[]; W=1900
    for a in sys.argv[2:]:
        t,r0,r1=a.split(','); c=strip(t,int(r0),int(r1)); c=cv2.resize(c,(W,int(c.shape[0]*W/c.shape[1])),interpolation=cv2.INTER_AREA); h=np.full((18,W),255,np.uint8); cv2.putText(h,a,(2,13),0,.45,0,1); S+=[h,c]
    cv2.imwrite(sys.argv[1],np.vstack(S))
