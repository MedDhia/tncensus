"""hand-guided cut: key|page|rot|M|x0|x1|y0|y1|n  (deskewed px of the .g.png); several tables of one page after each other; writes .gj (replaces the old one, kept in r1/)"""
import sys; sys.path[:0]=['../gap','../ocr']
from gcut2 import *
import shutil
def snap(E,x,d):
    a=max(0,int(x-d)); s=E[a:int(x+d)]; 
    if not len(s): return x
    w=np.abs(np.arange(len(s))+a-x)/d; return a+int((s-.35*w).argmax())
def one(job):
    key,p,rot,T=job; cv2.setNumThreads(1)
    q,sk=dsk(np.ascontiguousarray(np.rot90(render(key+'.pdf',p,DPI),rot//90))); b,er,hh,_=comps(q); c=q.copy(); c[cv2.dilate(er,np.ones((3,3),np.uint8))>0]=255; tabs=[]; inf=[]
    for M,x0,x1,Y0,H0 in T:
        P=(x1-x0)/M; dy=(Y0[-1]-Y0[0])/(len(Y0)-1); ink=(c<150)
        r=ink[:,int(x0+.2*P):int(x1-.2*P)].sum(1).astype(float); Y=[]
        for y in Y0:
            a=int(y-.35*dy); s=r[a:int(y+.35*dy)]; Y.append(a+float((s*np.arange(len(s))).sum()/max(1,s.sum())))
        g=np.zeros(q.shape[1]); f=np.zeros(q.shape[1])
        for y in Y: g+=ink[int(y-.2*dy):int(y+.2*dy)].any(0)
        for u,v in zip(Y,Y[1:]): m=(u+v)/2; f+=b[int(m-.12*dy):int(m+.12*dy)].mean(0)
        E=np.where(f/len(Y)>.35,1.,0)+np.where(g/len(Y)<.12,.6,0); E=cv2.blur(E.reshape(1,-1).astype(np.float32),(5,1))[0]
        X=[snap(E,x0+j*P,.16*P) for j in range(M+1)]; H=min(.62*dy,48) if len(sys.argv)<3 else 0
        _,_,st,_=cv2.connectedComponentsWithStats((c[int(Y[0]-.5*dy):int(Y[-1]+.5*dy),int(X[0]):int(X[-1])]<150).astype(np.uint8),8); hs=[v[3] for v in st[1:] if 14<=v[3]<=60 and v[2]<=1.1*v[3]]; H=H0 or 1.08*float(np.median(hs))
        pp=[];ow=[]
        for y in Y:
            ims=[]
            for j in range(M):
                im=c[max(0,int(y-.8*H)):int(y+.8*H),int(X[j])+4:int(X[j+1])-3].copy(); k=(im<150).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(k,8)
                for t in range(1,n):
                    sx,sy,sw,sh,sa=st[t]
                    if (sx<=6 or sx+sw>=im.shape[1]-6) and sw<=7 and (sx<=1 or sx+sw>=im.shape[1]-1 or sh<.4*H) : im[lab==t]=255; k[lab==t]=0
                m=int(.35*H); cc=np.flatnonzero(k.sum(0)); im=cv2.copyMakeBorder(im,0,0,m,m,cv2.BORDER_CONSTANT,value=255); ims.append(im[:,cc[0]:cc[-1]+2*m+1] if len(cc)>8 else np.full((int(1.6*H),60),255,np.uint8))
            pp.append([t.replace(' ','') for t,_ in rec(ims)]); ow.append([t for t,_ in own(ims)])
        tabs.append(dict(at=[int(x0),int(Y0[0])],ys=Y,H=H,cols=[(X[j],X[j+1]) for j in range(M)],pp=pp,own=ow)); z_=lambda v:re.sub(r'\D','',v).lstrip('0')
        inf.append((len(Y),M,round(H),round(float(np.mean([z_(u)==v.lstrip('0') for f,g in zip(pp,ow) for u,v in zip(f,g)])),3)))
    o=f'../gap/r/{key}_{p:03d}'
    if os.path.exists(o+'.gj'): shutil.copy(o+'.gj',f'../gap/r1/{key}_{p:03d}.gj')
    json.dump(dict(pdf=key+'.pdf',page=p,rot=rot,skew=float(sk),dpi=DPI,shape=q.shape,tabs=tabs),open(o+'.gj','w')); cv2.imwrite(o+'.g.png',q); return key,p,inf
if __name__=='__main__':
    J={}
    for l in open(sys.argv[1]):
        l,_,hh=l.strip().partition('#'); k,p,rot,M,x0,x1,*y=l.split('|')
        y=list(np.linspace(float(y[0]),float(y[1]),int(y[2]))) if len(y)==3 else [float(v) for v in y[0].split(',')]
        J.setdefault((k,int(p),int(rot)),[]).append((int(M),float(x0),float(x1),y,float(hh or 0)))
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one,[(*k,v) for k,v in J.items()]): print(*r,flush=True)
