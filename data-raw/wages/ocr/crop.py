import cv2,json,numpy as np,sys
from heads import split
def strip(tid,W=900,H=190,back=13,extra=0):
    p,r=tid.split(':'); r=int(r); f=f'pages/{p}.json'; d=json.load(open(f)); im=cv2.imread(f[:-4]+'png',0); S=split(d); n=next(i for i,q in enumerate(S) if q[0]<=r<=q[-1])
    top=0 if n==0 else int(d['ys'][S[n-1][-1]]+1.2*d['H']); y=int(d['ys'][S[n][0]]-1.5*d['H']); 
    if extra: top,y=max(0,y-int(extra*d['H'])),y+int(2*d['H'])
    c=im[max(top,y-int(back*d['H'])):y]
    c=cv2.resize(c,None,fx=W/c.shape[1],fy=W/c.shape[1],interpolation=cv2.INTER_AREA)[-H:]
    b=np.full((22,W),225,np.uint8); cv2.putText(b,tid,(3,16),0,.5,0,1); return np.vstack([b,c])
def sheet(tiles,out,W=900,H=1850):
    cols=[];cur=[];h=0
    for t in tiles:
        if h+len(t)>H: cols.append(cur);cur=[];h=0
        cur.append(t);h+=len(t)
    cols.append(cur); cols=[np.vstack(c+[np.full((H-sum(map(len,c)),W),255,np.uint8)]) for c in cols]
    for i in range(0,len(cols),2): cv2.imwrite(f'{out}_{i//2}.png',np.hstack(cols[i:i+2]))
    print((len(cols)+1)//2,'sheets')
if __name__=='__main__': sheet([strip(t) for t in sys.argv[2:]],sys.argv[1])
