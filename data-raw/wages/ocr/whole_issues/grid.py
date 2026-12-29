"""lattice: rows and columns of a numeric table, then one crop per cell"""
from ocr import *
NARROW=1.35
def deskew(q):
    b,_,v=clean(q); ws,H=words(b,v)
    if len(ws)<30: return q,0
    P=np.array([(x+w/2,y+h/2) for x,y,w,h in ws if w>1.3*h]); 
    if len(P)<30: return q,0
    # slope maximising row alignment
    best=(-1,0)
    for a in np.arange(-.03,.0301,.001):
        r=np.sort(P[:,1]-a*P[:,0]); s=np.sum(np.diff(r)<.12*H)
        if s>best[0]: best=(s,a)
    a=best[1]
    if abs(a)<.0015: return q,0
    h,w=q.shape; M=cv2.getRotationMatrix2D((w/2,h/2),np.degrees(np.arctan(a)),1)
    return cv2.warpAffine(q,M,(w,h),borderValue=255,flags=cv2.INTER_LINEAR),a
def cluster(v,tol):
    v=sorted(v); out=[[v[0]]]
    for x in v[1:]:
        if x-np.mean(out[-1][-8:])<tol: out[-1].append(x)
        else: out.append([x])
    return out
def orient(f,p,rots=(0,90,270)):
    g=render(f,p); C=[]
    for r in rots:
        q=np.ascontiguousarray(np.rot90(g,r//90)); ws,ims=crops(q)
        wide=[i for i,w in enumerate(ws) if NARROW*w[3]<w[2]<6*w[3]]; pick=wide[::max(1,len(wide)//50)]
        n=sum(bool(re.match(r'^\d{0,4}[.,]?\d{3}$',t.replace(' ','')))*s for t,s in rec([ims[i] for i in pick]))/max(1,len(pick))*len(wide) if pick else 0
        C.append((n,r))
    n,r=max(C); return n,r,np.ascontiguousarray(np.rot90(g,r//90))
ISN=re.compile(r'^\d{1,3}[.,]?\d{3}[.,]?\d{0,3}$|^\d{1,3}[.,]\d{2,3}$|^\d{3}$')
def lattice(q):
    """list of tables: dict(rows=[y], cols=[(x0,x1)], cells=[[crop box]])"""
    q,a=deskew(q); ws,ims=crops(q)
    if not ws: return q,[]
    R=[(*w,t.replace(' ','')) for w,(t,s) in zip(ws,rec(ims))]; H=np.median([w[3] for w in R])
    N=[w for w in R if ISN.match(w[4]) and w[2]>min(1.4,NARROW+.05)*w[3]]
    if len(N)<12: return q,[]
    rows=[c for c in cluster([w[1]+w[3]/2 for w in N],.6*H) if len(c)>=3]
    if not rows: return q,[]
    ys=[float(np.median(c)) for c in rows]
    # vertical blocks: a gap much larger than the usual row step, or heading text between, starts a new table
    # columns from full-width words
    W=np.median([w[2] for w in N]); full=[w for w in N if w[2]>.8*W and min(abs(w[1]+w[3]/2-y) for y in ys)<.5*H]
    cols=[]
    for c in cluster([w[0]+w[2]/2 for w in full],.55*W):
        if len(c)<max(2,.25*len(ys)): continue
        m=np.median(c); mem=[w for w in full if abs(w[0]+w[2]/2-m)<.6*W]
        cols.append((float(np.percentile([w[0] for w in mem],3)),float(np.percentile([w[0]+w[2] for w in mem],97))))
    return q,dict(ys=ys,cols=cols,H=float(H),W=float(W),R=R,skew=a)
def cellimgs(q,L):
    _,h,v=clean(q); ln=cv2.dilate(h|v,np.ones((3,3),np.uint8)); g=q.copy(); g[ln>0]=255
    H=L['H']; out=[]
    for y in L['ys']:
        row=[]
        for i,(x0,x1) in enumerate(L['cols']):
            a=x0-.35*H; b=x1+.35*H
            if i: a=max(a,(L['cols'][i-1][1]+x0)/2)
            if i+1<len(L['cols']): b=min(b,(L['cols'][i+1][0]+x1)/2)
            row.append(g[max(0,int(y-.85*H)):int(y+.85*H),max(0,int(a)):int(b)])
        out.append(row)
    return out
