import json,cv2,sys,numpy as np
from pred import *
def cell(t,r,j,W=420,Hh=120):
    x=V[t]; p,r0=t.rsplit(':',1); p=p if t.startswith('v') else p
    im=cv2.imread(f'pages/{p}.png',0); d=json.load(open(f'pages/{p}.json')); ids=x['ids']; y=d['ys'][ids[r]]; H=d['H']; a,b=d['cols'][j]; c=im[max(0,int(y-H)):int(y+H),max(0,int(a-.6*H)):int(b+.8*H)]
    c=cv2.resize(c,None,fx=Hh/c.shape[0],fy=Hh/c.shape[0],interpolation=cv2.INTER_CUBIC)[:,:W]; o=np.full((Hh+18,W),255,np.uint8); o[18:18+c.shape[0],:c.shape[1]]=c; return o
def sheet(L,f,k=4):
    I=[]
    for n,(t,r,j,lab) in enumerate(L):
        c=cell(t,r,j); cv2.putText(c,f'{n} {lab}',(2,13),0,.45,0,1); I.append(c)
    while len(I)%k: I.append(np.full_like(I[0],255))
    cv2.imwrite(f,np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]))
if __name__=='__main__':
    O=json.load(open('odd.json')); L=[]
    for n in map(int,sys.argv[1:]): q=O[n]; p=pred(q[1],q[2],q[3]); L.append((q[1],q[2],q[3],f"[{n}] {V[q[1]]['W'][q[2],q[3]]:.3f} pred {p[0][0] if p else ''}"))
    sheet(L,'v/z.png')
