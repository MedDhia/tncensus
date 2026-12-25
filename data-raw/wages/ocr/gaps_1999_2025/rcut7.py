"""cutter for fully ruled tables: cells are the boxes between ruling lines. rcut.py key:page[:rot] ..."""
import sys,concurrent.futures as cf; sys.path.insert(0,'../ocr')
from pages import *
from concurrent.futures import ProcessPoolExecutor
DPI=450
def lines(b,L):
    h=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,L),np.uint8)); v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((L,1),np.uint8)); return h,v
def runs(a,gap=3):
    i=np.flatnonzero(a); 
    if not len(i): return []
    s=np.split(i,np.flatnonzero(np.diff(i)>gap)+1); return [float(x.mean()) for x in s]
def deskewl(g):
    b=(g<150).astype(np.uint8); s=cv2.resize(b,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); best=(0,0); h,w=s.shape
    for a in np.arange(-.03,.0301,.0015):
        M=np.float32([[1,0,0],[a,1,-a*w/2]]); p=cv2.warpAffine(s,M,(w,h)).sum(1).astype(float); k=(p**2).sum()
        if k>best[0]: best=(k,a)
    a=-best[1]; h,w=g.shape; M=cv2.getRotationMatrix2D((w/2,h/2),np.degrees(np.arctan(a)),1)
    return cv2.warpAffine(g,M,(w,h),borderValue=255,flags=cv2.INTER_CUBIC),a
def comb(xs,wt):
    '''equally spaced columns: the widest comb nearly all of whose teeth are candidate lines'''
    X=np.array(xs); best=None
    for i in range(len(X)):
        for j in range(i+1,len(X)):
            for st in (1,2,3):
                w=(X[j]-X[i])/st
                if not 110<=w<=420: continue
                k=0; pos=X[i]; hit=[X[i]]; miss=0; seq=[X[i]]
                while True:
                    n=pos+w; d=np.abs(X-n)
                    if n>X[-1]+8: break
                    if d.min()<=7: pos=float(X[d.argmin()]); hit.append(pos); seq.append(pos)
                    else:
                        miss+=1; pos=n; seq.append(n)
                        if miss>.2*len(seq)+1: break
                while len(seq) and seq[-1] not in hit: seq.pop()
                if len(seq)<4: continue
                sc=(seq[-1]-seq[0])*(1-1.5*(len(seq)-len(hit))/len(seq))+60*sum(wt[int(np.abs(X-h).argmin())] for h in hit)
                if best is None or sc>best[0]: best=(sc,seq)
    return best[1] if best else list(xs)
def bands(c,x0,x1,ya,yb):
    '''text rows between two solid rules'''
    p=(c[int(ya)+3:int(yb)-2,int(x0):int(x1)]<150).sum(1); o=p>max(6,.004*(x1-x0)); r=[]; st=None
    for i,v in enumerate(np.r_[o,False]):
        if v and st is None: st=i
        if not v and st is not None:
            if r and st-r[-1][1]<=2: r[-1][1]=i
            else: r.append([st,i])
            st=None
    return [(ya+3+a,ya+3+b) for a,b in r if 13<=b-a<=90]
MODE='A'
def tables(q):
    b=(q<150).astype(np.uint8); h,v=lines(b,90); er=h|v; d=cv2.morphologyEx(cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((1,15),np.uint8)),cv2.MORPH_OPEN,np.ones((1,320),np.uint8)); h=h|d
    if MODE=='B': e=cv2.morphologyEx(cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((21,1),np.uint8)),cv2.MORPH_OPEN,np.ones((200,1),np.uint8)); v=v|e; m=cv2.dilate(h|v,np.ones((5,5),np.uint8)); n,_,st,_=cv2.connectedComponentsWithStats(m,8); T=[]
    for x,y,w,hh,a in st[1:]:
        if w<600 or hh<150: continue
        V=v[y:y+hh,x:x+w]; Hh=h[y:y+hh,x:x+w]
        xs=runs(cv2.dilate(V,np.ones((1,3),np.uint8)).sum(0)>.35*hh,6); ys=runs(Hh.sum(1)>.35*w,4)
        sol=runs(cv2.dilate(lines(b,90)[1][y:y+hh,x:x+w],np.ones((1,3),np.uint8)).sum(0)>.35*hh,6); wt=[int(any(abs(a-z)<6 for z in sol)) for a in xs]
        if len(ys)>=3 and MODE=='B':
            W_=q.copy(); W_[cv2.dilate(er,np.ones((3,3),np.uint8))>0]=255; BB=[z for i in range(len(ys)-1) for z in bands(W_,x+.05*w,x+.95*w,y+ys[i],y+ys[i+1])]
            if len(BB)>=3:
                M_=np.zeros(w); 
                for a_,b_ in BB[len(BB)//4:]: M_+=(W_[int(a_):int(b_),x:x+w]<150).sum(0)>0
                f_=M_<=.12*len(BB); r_=np.flatnonzero(np.diff(np.r_[0,f_.astype(int),0])); g_=[(a_+b_)/2 for a_,b_ in zip(r_[::2],r_[1::2]) if 14<=b_-a_<=200]
                for z in g_:
                    if not xs or min(abs(z-t) for t in xs)>10: xs.append(z); wt.append(0)
                o_=np.argsort(xs); xs=[xs[i] for i in o_]; wt=[wt[i] for i in o_]
        if len(xs)>=4 and len(ys)>=3: xs=[z-x for z in comb([x+c for c in xs],wt)]; T.append((x,y,w,hh,[x+c for c in xs],[y+c for c in ys]))
    return b,er,sorted(T,key=lambda t:(t[1],t[0]))
OKN=re.compile(r'^\d{0,4}[.,:;]?\d{3}$')
def cut1(a):
    key,p,rot,out=a; cv2.setNumThreads(1)
    try:
        g=render(key+'.pdf',p,DPI); best=None
        for r in ((0,90,270) if rot is None else (rot,)):
            q,sk=deskewl(np.ascontiguousarray(np.rot90(g,r//90))); b,ln,T=tables(q)
            if not T: continue
            c=q.copy(); c[cv2.dilate(ln,np.ones((3,3),np.uint8))>0]=255
            S=[]
            for (x,y,w,h,xs,ys) in T:
                Y=[z for i in range(len(ys)-1) for z in bands(c,xs[0],xs[-1],ys[i],ys[i+1])]
                if not Y: continue
                Hm=float(np.median([b_-a_ for a_,b_ in Y]))
                for i in range(len(Y)):
                    for j in range(len(xs)-1):
                        y0,y1,x0,x1=int(Y[i][0])-6,int(Y[i][1])+6,int(xs[j])+6,int(xs[j+1])-5
                        if y1-y0<14 or x1-x0<20 or y1-y0>160: continue
                        HH=Hm; yc=(Y[i][0]+Y[i][1])/2; y0=int(yc-.85*HH); y1=int(yc+.85*HH); im=c[max(0,y0):y1,x0:x1].copy()
                        k=(im<150).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(k,8)
                        for z in range(1,n):
                            sx,sy,sw,sh,sa=st[z]
                            if (sx<=5 or sx+sw>=im.shape[1]-5) and sw<=9 or (sx<=16 or sx+sw>=im.shape[1]-16) and sw<=9 and sh<.75*HH and sa<.16*HH*HH and not(.0<sy+sh/2-.85*HH<.75*HH and sh<.35*HH) or sh<=.12*HH and sw>.5*HH: im[lab==z]=255; k[lab==z]=0
                        if k.sum()<40: continue
                        cc=np.flatnonzero(k.sum(0)>0); m=int(.35*HH)
                        im=cv2.copyMakeBorder(im,0,0,m,m,cv2.BORDER_CONSTANT,value=255)
                        S.append(((x,y),i,j,im[:,cc[0]:cc[-1]+2*m+1],yc,x0,x1))
            pick=S[::max(1,len(S)//50)]; f=np.mean([bool(OKN.match(t.replace(' ','')))*s for t,s in rec([s[3] for s in pick])]) if pick else 0
            if best is None or f*len(S)>best[0]: best=(f*len(S),r,q,T,S,sk)
        if not best: return key,p,'no table'
        _,r,q,T,S,sk=best
        ims=[]
        for s in S:   # digits to about 30 px
            ims.append(s[3])
        A=[t.replace(' ','') for t,_ in rec(ims)]; B=[t for t,_ in own(ims)]
        rows=collections.defaultdict(dict)
        for s,x,y in zip(S,A,B): rows[(s[0],s[1])][s[2]]=(x,y,s[4],s[5],s[6])
        out_=[]; 
        for (t,i),R in sorted(rows.items(),key=lambda z:(z[0][0][1],z[0][0][0],z[0][1])):
            good={j:v for j,v in R.items() if OKN.match(v[0]) or re.fullmatch(r'\d{4,7}',v[1])}
            if len(good)>=3: out_.append((t,i,good))
        if not out_: return key,p,'no rows'
        tabs=[]
        for t in dict.fromkeys(o[0] for o in out_):
            R=[o for o in out_ if o[0]==t]; cnt=collections.Counter(j for o in R for j in o[2]); js=sorted(j for j,n in cnt.items() if n>=.3*len(R))
            tabs.append(dict(at=[int(z) for z in t],ys=[list(o[2].values())[0][2] for o in R],cols=[next((o[2][j][3],o[2][j][4]) for o in R if j in o[2]) for j in js],pp=[[o[2].get(j,('',''))[0] for j in js] for o in R],own=[[o[2].get(j,('',''))[1] for j in js] for o in R]))
        json.dump(dict(pdf=key+'.pdf',page=p,rot=r,skew=float(sk),dpi=DPI,shape=q.shape,tabs=tabs),open(out+'.'+MODE,'w')); cv2.imwrite(out+'.r.png',q)
        z=lambda v:re.sub(r'\D','',v).lstrip('0')
        return key,p,r,MODE,[(len(t['ys']),len(t['cols']),round(float(np.mean([z(x)==y.lstrip('0') for u,v in zip(t['pp'],t['own']) for x,y in zip(u,v)])),3)) for t in tabs]
    except Exception as e:
        import traceback; return key,p,traceback.format_exc()[-300:]
def tablesA(q):
    b=(q<150).astype(np.uint8); h,v=lines(b,90); d=cv2.morphologyEx(cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((1,15),np.uint8)),cv2.MORPH_OPEN,np.ones((1,320),np.uint8)); h=h|d; m=cv2.dilate(h|v,np.ones((5,5),np.uint8)); n,_,st,_=cv2.connectedComponentsWithStats(m,8); T=[]
    for x,y,w,hh,a in st[1:]:
        if w<600 or hh<150: continue
        V=v[y:y+hh,x:x+w]; Hh=h[y:y+hh,x:x+w]
        xs=runs(cv2.dilate(V,np.ones((1,3),np.uint8)).sum(0)>.35*hh,6); ys=runs(Hh.sum(1)>.35*w,4)
        if len(xs)>=4 and len(ys)>=3: T.append((x,y,w,hh,[x+c for c in xs],[y+c for c in ys]))
    return b,h|v,sorted(T,key=lambda t:(t[1],t[0]))
OKN=re.compile(r'^\d{0,4}[.,:;]?\d{3}$')
def cutA(a):
    key,p,rot,out=a; cv2.setNumThreads(1)
    try:
        g=render(key+'.pdf',p,DPI); best=None
        for r in ((0,90,270) if rot is None else (rot,)):
            q,sk=deskewl(np.ascontiguousarray(np.rot90(g,r//90))); b,ln,T=tablesA(q)
            if not T: continue
            c=q.copy(); c[cv2.dilate(ln,np.ones((3,3),np.uint8))>0]=255
            S=[]
            for (x,y,w,h,xs,ys) in T:
                for i in range(len(ys)-1):
                    for j in range(len(xs)-1):
                        y0,y1,x0,x1=int(ys[i])+4,int(ys[i+1])-3,int(xs[j])+4,int(xs[j+1])-3
                        if y1-y0<14 or x1-x0<20 or y1-y0>160: continue
                        im=c[y0:y1,x0:x1]; k=im<150
                        if k.sum()<40: continue
                        rr=np.flatnonzero(k.sum(1)>0); cc=np.flatnonzero(k.sum(0)>0); pad=6
                        S.append(((x,y),i,j,im[max(0,rr[0]-pad):rr[-1]+pad,max(0,cc[0]-8):cc[-1]+9],(y0+y1)/2,x0,x1))
            pick=S[::max(1,len(S)//50)]; f=np.mean([bool(OKN.match(t.replace(' ','')))*s for t,s in rec([s[3] for s in pick])]) if pick else 0
            if best is None or f*len(S)>best[0]: best=(f*len(S),r,q,T,S,sk)
        if not best: return key,p,'no table'
        _,r,q,T,S,sk=best
        ims=[]
        for s in S:   # digits to about 30 px
            im=s[3]; ims.append(cv2.copyMakeBorder(im,4,4,6,6,cv2.BORDER_CONSTANT,value=255))
        A=[t.replace(' ','') for t,_ in rec(ims)]; B=[t for t,_ in own(ims)]
        rows=collections.defaultdict(dict)
        for s,x,y in zip(S,A,B): rows[(s[0],s[1])][s[2]]=(x,y,s[4],s[5],s[6])
        out_=[]; 
        for (t,i),R in sorted(rows.items(),key=lambda z:(z[0][0][1],z[0][0][0],z[0][1])):
            good={j:v for j,v in R.items() if OKN.match(v[0]) or re.fullmatch(r'\d{4,7}',v[1])}
            if len(good)>=3: out_.append((t,i,good))
        if not out_: return key,p,'no rows'
        tabs=[]
        for t in dict.fromkeys(o[0] for o in out_):
            R=[o for o in out_ if o[0]==t]; cnt=collections.Counter(j for o in R for j in o[2]); js=sorted(j for j,n in cnt.items() if n>=.3*len(R))
            tabs.append(dict(at=[int(z) for z in t],ys=[list(o[2].values())[0][2] for o in R],cols=[next((o[2][j][3],o[2][j][4]) for o in R if j in o[2]) for j in js],pp=[[o[2].get(j,('',''))[0] for j in js] for o in R],own=[[o[2].get(j,('',''))[1] for j in js] for o in R]))
        json.dump(dict(pdf=key+'.pdf',page=p,rot=r,skew=float(sk),dpi=DPI,shape=q.shape,tabs=tabs),open(out+'.A','w')); cv2.imwrite(out+'.r.png',q)
        z=lambda v:re.sub(r'\D','',v).lstrip('0')
        return key,p,r,[(len(t['ys']),len(t['cols']),round(float(np.mean([z(x)==y.lstrip('0') for u,v in zip(t['pp'],t['own']) for x,y in zip(u,v)])),3)) for t in tabs]
    except Exception as e:
        import traceback; return key,p,traceback.format_exc()[-300:]
def cutp(a):
    global MODE
    z=lambda v:re.sub(r'\D','',v).lstrip('0'); R=[]
    for MODE in 'AB':
        x=(cutA if MODE=='A' else cut1)(a); f=a[3]+'.'+MODE
        if os.path.exists(f):
            T=json.load(open(f))['tabs']; g=[(z(p)==o.lstrip('0') and len(z(p))>=4,1) for t in T for u,v in zip(t['pp'],t['own']) for p,o in zip(u,v)]; n=sum(q[0] for q in g); R.append((n,f,x,n/len(g)))
            if MODE=='A' and n>60 and n/len(g)>.85: break
    if not R: return a[0],a[1],'nothing',x
    n,f,x,q=max(R); os.replace(f,a[3]+'.rj'); return (*x,'agree cells',n)
if __name__=='__main__':
    J=[]
    for a in sys.argv[1:]:
        z=a.split(':'); o=f'../gap/r/{z[0]}_{int(z[1]):03d}'; pj=f'pages/{z[0]}_{int(z[1]):03d}.json'
        if os.path.exists(o+".rj"): continue
        J.append((z[0],int(z[1]),int(z[2]) if len(z)>2 else json.load(open(pj))['rot'] if os.path.exists(pj) else None,o))
    os.makedirs('../gap/r',exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        for x in (f.result() for f in cf.as_completed([ex.submit(cutp,j) for j in J])): print(*x,flush=True)
