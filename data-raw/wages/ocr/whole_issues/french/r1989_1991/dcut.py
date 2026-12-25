"""cut from coordinates as displayed in two.py sheets. lines of dcuts.txt: <vdoc-short> <page> <L|R> <P|W> band [band..]; band = y0~y1:nrows:x1~xn*ncols[:fr]  (even right edges)  or y0~y1:nrows:b0,b1,...,bn (rules between columns)
P portrait (shown 1:1, right page starts 1060), W landscape (shown at .8541, right page starts 1508)"""
import sys,json,cv2,os,re,io,contextlib,numpy as np
from acut import *
def bandx(im,d,y0,y1,nr,B,inset=.13):
    H=d['H']; b=im[int(y0):int(y1)].copy(); a=level(b); h,w=b.shape; M=np.float32([[1,-a,a*(y0+y1)/2],[a,1,-a*w/2]]); full=cv2.warpAffine(im,M,(im.shape[1],im.shape[0]),borderValue=255,flags=cv2.INTER_CUBIC); b=full[int(y0):int(y1)]
    # follow each rule: darkest thin column near the given place, else as given
    ink=(255.-b).mean(0); k=max(2,int(.12*H)); s=np.convolve(ink,np.ones(k)/k,'same'); C=[]
    for x in B:
        if inset<0: C.append(x); continue
        lo,hi=int(max(0,x-.45*H)),int(min(len(s),x+.45*H)); C.append(lo+int(np.argmax(s[lo:hi])) if s[lo:hi].max()>1.7*np.median(s) else x)
    ws,ims=crops(b); W=[(x,y+y0,ww,hh) for (x,y,ww,hh) in ws if ww>1.0*hh and .5*H<hh<1.9*H and x>C[0]-.7*H and x+ww<C[-1]+1.5*H]; c=sorted(q[1]+q[3]/2 for q in W); cl=[[c[0]]]
    for q in c[1:]:
        if q-np.mean(cl[-1][-8:])<.5*H: cl[-1].append(q)
        else: cl.append([q])
    cl=sorted(cl,key=len,reverse=True)[:nr]; ys=sorted(float(np.median(q)) for q in cl); ys=fill(ys,nr); m=max(0,inset)*H
    if inset>.3:   # dotted rules: find each mark in the white strip above and below the row, wipe it from the row
        g=full.copy(); w=int(.22*H)
        for i,y in enumerate(ys):
            st=np.vstack([full[int(y-1.15*H):int(y-.62*H)],full[int(y+.62*H):int(y+1.15*H)]]); p=(255.-st).mean(0); p=np.convolve(p,np.ones(5)/5,'same')
            for c in C:
                lo,hi=int(max(0,c-.7*H)),int(min(len(p),c+.7*H)); j=lo+int(np.argmax(p[lo:hi]))
                if p[lo:hi].max()>25: g[int(y-.7*H):int(y+.7*H),max(0,j-w):j+w+1]=255
        full=g; m=0
    L=dict(ys=ys,cols=[(float(p+m),float(q-m)) for p,q in zip(C,C[1:])],H=H); X=cellimgs(full,L); n=len(L['cols']); fl=[i for w in X for i in w]; A=rec(fl); O=own(fl); K=lambda x:[x[i*n:(i+1)*n] for i in range(len(X))]
    print('  rows',len(ys),[round(y) for y in ys],'min/row',len(cl[-1])); return dict(d,ys=ys,cols=L['cols'],pp=K([t.replace(' ','') for t,_ in A]),own=K([s for s,_ in O]),conf=K([round(c,3) for _,c in O])),full
def one(l):
    cv2.setNumThreads(1); t=l.split(); v='vfr-'+t[0]; p=int(t[1]); q=v.split('-'); src=f'../ocr/pages/i_fr_{q[1]}_{q[2]}_{p:03d}'; d=json.load(open(src+'.json')); im=cv2.imread(src+'.png',0); S=max(im.shape)/1500; k,off={'P':(1,1060),'W':(.8541,1508)}[t[3]] if t[3][0]!='K' else map(float,t[3][1:].split(',')); off=off if t[2]=='R' else 0
    X=lambda x:(float(x)/k-off)*S; Y=lambda y:float(y)/k*S; out=[]
    for n,b in enumerate(t[4:]):
        z=b.split(':'); y0,y1=map(Y,z[0].split('~')); nr=int(z[1]); g=f'pages/{v}_{p+300*n:03d}'; bf=io.StringIO()
        with contextlib.redirect_stdout(bf):
            if '*' in z[2]: a,nc=z[2].split('*'); x1,xn=map(X,a.split('~')); o,full=band(im,d,y0,y1,int(nc),nr,x1,xn,*[float(u) for u in z[3:4]])
            else:
                if '/' in z[2]: a,nc=z[2].split('/'); q=[float(u) for u in a.split('~')]; z[2]=','.join(str(u) for u in np.linspace(*q,int(nc)+1))
                o,full=bandx(im,d,y0,y1,nr,[X(x) for x in z[2].split(',')],*[float(u) for u in z[3:4]])
        for e in('.json','.png','.head'):
            if os.path.lexists(g+e): os.remove(g+e)
        json.dump(o,open(g+'.json','w')); cv2.imwrite(g+'.png',full,[cv2.IMWRITE_PNG_COMPRESSION,4]); N=lambda a:re.sub(r'\D','',str(a)).lstrip('0')
        ag=np.mean([N(a)==N(c) for r,s in zip(o['pp'],o['own']) for a,c in zip(r,s)]); out.append(f"{g} rows {len(o['ys'])}/{nr} cols {len(o['cols'])} agree {ag:.3f} {bf.getvalue().strip()[:150]}\n    {o['own'][0]}\n    {o['own'][-1]}")
    return '\n'.join(out)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    done=set(open('dcuts.done').read().split('\n')) if os.path.exists('dcuts.done') else set(); J=[l.strip() for l in open('dcuts.txt') if l.strip() and (l.strip() not in done or 'all' in sys.argv)]
    with ProcessPoolExecutor(3) as ex:
        for l,r in zip(J,ex.map(one,J)): print(r,flush=True); open('dcuts.done','a').write(l+'\n')
