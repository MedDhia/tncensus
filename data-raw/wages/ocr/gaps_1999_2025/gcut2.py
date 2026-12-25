"""guided cutter: key:page:rot:M  (M = echelon columns) — finds M equal columns whose borders are rules or white, rows by digit bands"""
import sys,concurrent.futures as cf; sys.path[:0]=['../gap','../ocr']
from rcut7 import *
def bands(c,x0,x1,ya,yb):
    p=(c[int(ya)+3:int(yb)-2,int(x0):int(x1)]<150).sum(1).astype(float)
    if len(p)<16: return []
    lo,hi=np.percentile(p,12),np.percentile(p,85); th=max(6,.004*(x1-x0),lo+.18*(hi-lo)); o=p>th; r=[]; st=None
    for i,v in enumerate(np.r_[o,False]):
        if v and st is None: st=i
        if not v and st is not None:
            if r and st-r[-1][1]<=2: r[-1][1]=i
            else: r.append([st,i])
            st=None
    return [(ya+3+a,ya+3+b) for a,b in r if 13<=b-a<=90]
def dsk(g):
    b=(g<150).astype(np.uint8); s=cv2.resize(b*255,None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA).astype(np.float32); h,w=s.shape
    def sc(a):
        p=cv2.warpAffine(s,np.float32([[1,0,0],[a,1,-a*w/2]]),(w,h)).sum(1); return float((np.diff(p)**2).sum())
    a=max(np.arange(-.06,.0601,.002),key=sc); a=max(np.arange(a-.002,a+.0021,.0004),key=sc)
    h,w=g.shape; M=cv2.getRotationMatrix2D((w/2,h/2),np.degrees(np.arctan(-a)),1); return cv2.warpAffine(g,M,(w,h),borderValue=255,flags=cv2.INTER_CUBIC),a
def comps(q):
    b=(q<150).astype(np.uint8); h,v=lines(b,90); er=h|v
    d=cv2.morphologyEx(cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((1,15),np.uint8)),cv2.MORPH_OPEN,np.ones((1,400),np.uint8))
    m=cv2.dilate(h|v|d,np.ones((61,9),np.uint8)); n,_,st,_=cv2.connectedComponentsWithStats(m,8)
    T=[tuple(int(z) for z in s[:4]) for s in st[1:] if s[2]>900 and s[3]>180]
    return b,er,h|d,sorted(T,key=lambda t:t[1])
def combM(c,b,er,x,w,B,M):
    """x0,pitch of M columns: borders white (or a rule) in the digit rows, ink inside"""
    P=np.zeros(w); G=np.zeros(w); ng=0
    for a,z in B: P+=(c[int(a):int(z),x:x+w]<150).sum(0)>0
    P/=len(B)
    for (a,z),(a2,z2) in zip(B,B[1:]):
        if not 4<a2-z<120: continue
        k=b[int(z)+2:int(a2)-1,x:x+w]; k=k[k.mean(1)<.35]
        if len(k): G+=k.mean(0); ng+=1
    G=cv2.dilate((G/max(1,ng)).astype(np.float32).reshape(1,-1),np.ones((1,5),np.uint8))[0]; f=np.percentile(G,50)
    E=np.where(G>f+.22,1.,np.where(P<.12,.85,0)).astype(np.float32); E=cv2.blur(E.reshape(1,-1),(3,1))[0]
    cum=np.r_[0,np.cumsum(P>.35)].astype(float); best=(-1e9,)
    for pit in np.arange(100,min(420,w/M+1),6.):
        D=np.arange(int(.8*pit),int(1.22*pit),2); S=E.astype(float).copy(); BK=[]
        for k in range(M):
            N=np.full(w,-1e9); K=np.zeros(w,int)
            for d in D:
                v=np.full(w,-1e9); ink=(cum[d:w]-cum[:w-d])/d; v[d:]=S[:w-d]-3*((d-pit)/pit)**2-np.where(ink<.12,1.5,0); u=v>N; N[u]=v[u]; K[u]=d
            S=N+E; BK.append(K)
        x1=int(S.argmax()); sc=S[x1]/(M+1)
        if sc>best[0]:
            t=[x1]
            for K in BK[::-1]: t.append(t[-1]-int(K[t[-1]]))
            best=(sc,t[::-1])
    return best
def cutg(a):
    key,p,rot,M,out=a; cv2.setNumThreads(1); Ms=M
    try:
        q,sk=dsk(np.ascontiguousarray(np.rot90(render(key+'.pdf',p,DPI),rot//90))); b,er,hh,T=comps(q)
        c=q.copy(); c[cv2.dilate(er,np.ones((3,3),np.uint8))>0]=255; tabs=[]; inf=[]
        for ti,(x,y,w,h) in enumerate(T):
            M=Ms[min(ti,len(Ms)-1)]
            ys=[y+t for t in runs(hh[y:y+h,x:x+w].sum(1)>.35*w,4)]
            if len(ys)<2: ys=[y,y+h]
            B=[z for i in range(len(ys)-1) for z in bands(c,x+.03*w,x+.7*w,ys[i],ys[i+1])]
            if len(B)<3: continue
            Hm=float(np.median([z-a_ for a_,z in B])); B=[z for z in B if .5*Hm<z[1]-z[0]<1.7*Hm]
            r=combM(c,b,er,x,w,B[2:] if len(B)>5 else B,M)
            if r[0]<.45: inf.append(('no comb',len(B),w,h)); continue
            X=[x+t for t in r[1]]
            pp=[];ow=[];Y=[]
            for a_,z in B:
                yc=(a_+z)/2; ims=[]
                for j in range(M):
                    l,rr=int(X[j])+5,int(X[j+1])-4; im=c[max(0,int(yc-.85*Hm)):int(yc+.85*Hm),l:rr].copy(); k=(im<150).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(k,8)
                    for t in range(1,n):
                        sx,sy,sw,sh,sa=st[t]; edge=sx<=12 or sx+sw>=im.shape[1]-12
                        if edge and sw<=9 and (sh<.7*Hm or sx<=2 or sx+sw>=im.shape[1]-2) and not (sh<.3*Hm and sy+sh/2>.95*Hm and sx>6 and sx+sw<im.shape[1]-6): im[lab==t]=255; k[lab==t]=0
                    m=int(.35*Hm); cc=np.flatnonzero(k.sum(0)); im=cv2.copyMakeBorder(im,0,0,m,m,cv2.BORDER_CONSTANT,value=255)
                    ims.append(im[:,cc[0]:cc[-1]+2*m+1] if len(cc)>8 else np.full((int(1.7*Hm),60),255,np.uint8))
                A=[t.replace(' ','') for t,_ in rec(ims)]; O=[t for t,_ in own(ims)]
                if sum(len(o)>=4 for o in O)>=.6*M: pp.append(A); ow.append(O); Y.append(yc)
            if len(Y)<2: continue
            tabs.append(dict(at=[x,y],ys=Y,H=Hm,cols=[(X[j],X[j+1]) for j in range(M)],pp=pp,own=ow))
            z_=lambda v:re.sub(r'\D','',v).lstrip('0'); inf.append((round(float(r[0]),2),len(Y),M,round(float(np.mean([z_(u)==v.lstrip('0') for f,g in zip(pp,ow) for u,v in zip(f,g)])),3)))
        json.dump(dict(pdf=key+'.pdf',page=p,rot=rot,skew=float(sk),dpi=DPI,shape=q.shape,tabs=tabs),open(out+'.gj','w')); cv2.imwrite(out+'.g.png',q)
        return key,p,inf
    except Exception as e:
        import traceback; return key,p,traceback.format_exc()[-400:]
if __name__=='__main__':
    J=[]
    for a in sys.argv[1:]:
        k,p,r,M=a.split(':'); o=f'../gap/r/{k}_{int(p):03d}'
        if not os.path.exists(o+'.gj'): J.append((k,int(p),int(r),[int(z) for z in M.split(',')],o))
    with ProcessPoolExecutor(4) as ex:
        for f in cf.as_completed([ex.submit(cutg,j) for j in J]): print(*f.result(),flush=True)
