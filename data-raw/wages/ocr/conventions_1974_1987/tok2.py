"""token cutter: key:page:rot[:M]  finds numbers, chains them into rows, aligns columns; reads every cell twice -> o74/r/<key>_<page>.gj (+ .g.png)"""
import sys,concurrent.futures as cf; sys.path[:0]=['../gap','../ocr']
from gcut2 import *
import collections
R='../o74/r/'
FILL=int(os.environ.get('FILL','0'))
def dsk(g):
    b=(g<150).astype(np.uint8); s=cv2.resize(b*255,None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA).astype(np.float32); h,w=s.shape
    def sc(a):
        p=cv2.warpAffine(s,np.float32([[1,0,0],[a,1,-a*w/2]]),(w,h)).sum(1); return float((np.diff(p)**2).sum())
    a=max(np.arange(-.14,.1401,.002),key=sc); a=max(np.arange(a-.002,a+.0021,.0004),key=sc)
    h,w=g.shape; M=cv2.getRotationMatrix2D((w/2,h/2),np.degrees(np.arctan(-a)),1); return cv2.warpAffine(g,M,(w,h),borderValue=255,flags=cv2.INTER_CUBIC),a
def tokens(q):
    b=(q<150).astype(np.uint8); h,v=lines(b,90); er=cv2.dilate(h|v,np.ones((3,3),np.uint8)); c=q.copy(); c[er>0]=255; k=(c<150).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(k,8); s=st[1:]; g=(s[:,3]>=16)&(s[:,3]<=60)&(s[:,2]<=60)&(s[:,2]>=4); H=float(np.median(s[g][:,3]))
    d=[i+1 for i in range(len(s)) if .65*H<=s[i,3]<=1.5*H and s[i,2]<=4.5*H and s[i,2]>=3]
    d.sort(key=lambda i:st[i,0]); used=set(); T=[]
    cy={i:st[i,1]+st[i,3]/2 for i in d}
    import bisect; xs=[st[i,0] for i in d]
    for a,i in enumerate(d):
        if i in used: continue
        used.add(i); t=[i]; r=st[i,0]+st[i,2]
        while 1:
            nx=None
            for bb in range(bisect.bisect_left(xs,r-.35*H),bisect.bisect_right(xs,r+.75*H)):
                j=d[bb]
                if j in used or abs(cy[j]-cy[t[-1]])>.35*H: continue
                nx=j; break
            if nx is None: break
            used.add(nx); t.append(nx); r=max(r,st[nx,0]+st[nx,2])
        x0=min(st[j,0] for j in t); T.append((x0,min(st[j,1] for j in t),r,max(st[j,1]+st[j,3] for j in t)))
    return c,H,T
def rows(T,H):
    W=[t for t in T if 1.5*H<=t[2]-t[0]<=7.5*H]; W.sort(); C=[((t[0]+t[2])/2,(t[1]+t[3])/2) for t in W]; used=set(); R_=[]
    for i in range(len(W)):
        if i in used: continue
        used.add(i); ch=[i]
        while 1:
            l=ch[-1]; best=None
            for j in range(l+1,len(W)):
                if W[j][0]-W[l][2]>15*H: break
                if j in used or W[j][0]<W[l][2]: continue
                dy=abs(C[j][1]-C[l][1]); 
                if dy>.5*H: continue
                best=j; break
            if best is None: break
            used.add(best); ch.append(best)
        if len(ch)>=5 and np.median([W[b_][0]-W[a_][2] for a_,b_ in zip(ch,ch[1:])])>.9*H: R_.append([W[j] for j in ch])
    return R_
def cut(a):
    key,p,rot,M,out=a; cv2.setNumThreads(1)
    try:
        G=render(key+'.pdf',p,DPI); best=None
        if FILL: 
            kk=np.ones((1,FILL),np.uint8); G=cv2.dilate(cv2.erode(G,kk),kk)
        for ro in ([rot] if rot>=0 else [0,270,90]):
            q_,sk_=dsk(np.ascontiguousarray(np.rot90(G,ro//90))); c_,H_,T_=tokens(q_); RR_=[r for r in rows(T_,H_) if len(r)>=8]; n=sum(1.75*H_<t[2]-t[0] for r in RR_ for t in r)
            if ro==90 and best and best[0]>60 : n=0
            if best is None or n>best[0]: best=(n,q_,sk_,c_,H_,T_,rows(T_,H_),ro)
        _,q,sk,c,H,T,RR,rot=best
        if not RR: return key,p,'no rows',len(T)
        RR.sort(key=lambda r:np.mean([t[1] for t in r])); tabs=[]; grp=[]
        # group rows that share column centres
        for r in RR:
            X=np.array([(t[0]+t[2])/2 for t in r]); hit=None
            for g in grp:
                Z=g['X']; m=np.mean([np.abs(Z-x).min()<1.6*H for x in X])
                if m>=.7 and np.mean([t[1] for t in r])-g['y']<16*H: hit=g; break
            if hit is None: hit=dict(X=X,rs=[]); grp.append(hit)
            hit['rs'].append(r); hit['y']=np.mean([t[1] for t in r])
            if len(X)>len(hit['X']): hit['X']=X
        inf=[]
        for g in grp:
            if len(g['rs'])<2: continue
            m=M or collections.Counter(len(r) for r in g['rs']).most_common(1)[0][0]
            full=[r for r in g['rs'] if len(r)>=m]
            if not full: continue
            Xc=np.median([[(t[0]+t[2])/2 for t in r[-m:]] for r in full],0); pit=np.median(np.diff(Xc))
            boxes=[];Y=[]
            for r in g['rs']:
                row=[None]*m
                for t in r:
                    x=(t[0]+t[2])/2; j=int(np.abs(Xc-x).argmin())
                    if abs(Xc[j]-x)<.42*pit: row[j]=t
                if sum(t is not None for t in row)>=.5*m: boxes.append(row); Y.append(float(np.mean([(t[1]+t[3])/2 for t in row if t])))
            # columns drift: fill a missing cell from the row's neighbours
            pp=[];ow=[];bx=[]
            for row,y in zip(boxes,Y):
                ims=[];bb=[]
                for j,t in enumerate(row):
                    if t is None:
                        w=np.median([u[2]-u[0] for u in row if u]); nb=min((k for k in range(m) if row[k]),key=lambda k:abs(k-j)); yc=(row[nb][1]+row[nb][3])/2; t=(Xc[j]-w/2,yc-H/2,Xc[j]+w/2,yc+H/2)
                    pad=int(.35*H); y0,y1=int(max(0,t[1]-.3*H)),int(t[3]+.38*H); x0,x1=int(max(0,t[0]-.25*H)),int(t[2]+.25*H)
                    im=c[y0:y1,x0:x1].copy(); im=cv2.copyMakeBorder(im,0,0,pad,pad,cv2.BORDER_CONSTANT,value=255); ims.append(im); bb.append([x0,y0,x1,y1])
                pp.append([t.replace(' ','') for t,_ in rec(ims)]); ow.append([t for t,_ in own(ims)]); bx.append(bb)
            kp=[i for i,f in enumerate(pp) if np.mean(['-' in u or '/' in u or len(re.sub(r'\D','',u))<3 for u in f])<.4]; pp,ow,bx,Y=[[z[i] for i in kp] for z in (pp,ow,bx,Y)]
            if len(Y)<2: continue
            z_=lambda v:re.sub(r'\D','',v).lstrip('0'); ag=[[z_(u)==v.lstrip('0') for u,v in zip(f,h)] for f,h in zip(pp,ow)]
            tabs.append(dict(ys=Y,H=H,pp=pp,own=ow,box=bx)); inf.append((len(Y),m,round(float(np.mean(ag)),3)))
        json.dump(dict(pdf=key+'.pdf',page=p,rot=rot,skew=float(sk),dpi=DPI,shape=q.shape,tabs=tabs),open(out+'.gj','w')); cv2.imwrite(out+'.g.png',q)
        return key,p,inf
    except Exception:
        import traceback; return key,p,traceback.format_exc()[-500:]
if __name__=='__main__':
    J=[]
    for a in sys.argv[1:]:
        k,p,r,*M=a.split(':'); J.append((k,int(p),int(r),int(M[0]) if M else 0,R+f'{k}_{int(p):03d}'))
    with ProcessPoolExecutor(4) as ex:
        for f in cf.as_completed([ex.submit(cut,j) for j in J]): print(*f.result(),flush=True)
