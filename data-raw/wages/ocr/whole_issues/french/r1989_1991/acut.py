"""cut a table again inside a band of the page: levels the lines, finds the right edges of n evenly spaced columns.
python3 acut.py <vdoc> <page> y0~y1:ncols:nrows[:xmin] ...   (y, x in the 1500-px view; one output page per band: page, page+300, ...)"""
import sys,json,cv2,os,numpy as np
from pages import crops,rec,own,cellimgs
def level(b):
    k=255-b; best=(0,0)
    s=cv2.resize(k,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); h,w=s.shape
    for a in np.arange(-.022,.0221,.001):
        M=np.float32([[1,0,0],[a,1,-a*w/2]]); p=cv2.warpAffine(s,M,(w,h)).sum(1).astype(float); q=np.square(np.diff(p)).sum()
        if q>best[0]: best=(q,a)
    return best[1]
def fill(ys,nr):
    """a row missed between two others: put it halfway"""
    while len(ys)<nr and len(ys)>3:
        d=np.diff(ys); m=np.median(d); i=int(np.argmax(d/np.maximum(m,1)))
        if not 1.75<d[i]/m<2.25: break
        ys.insert(i+1,(ys[i]+ys[i+1])/2)
    return ys
def grid(W,n,H,x1,xn,full,ys):
    """x of the first right edge and pitch of n evenly spaced columns, near the ends given: words' right edges, and little ink in the gaps"""
    r=np.array([w[0]+w[2] for w in W],float); best=(-1e9,x1,(xn-x1)/(n-1))
    h=.42*H; pr=np.mean([(255.-full[int(y-h):int(y+h)]).mean(0) for y in ys],0); g=max(3,int(.3*H)); pr=np.convolve(pr,np.ones(g)/g,'same'); m=pr[int(x1):int(xn)].mean(); pr=pr/m; k0=np.arange(n)
    for a in np.arange(x1-.7*H,x1+.7*H,1.):
        for z in np.arange(xn-.7*H,xn+.7*H,1.):
            p=(z-a)/(n-1); k=np.round((r-a)/p); e=np.abs(r-a-k*p); s=(np.exp(-(e/(.3*H))**2)*((k>=0)&(k<n))).sum()/(n*len(ys)) if len(r) else 0
            q=pr[np.clip((a+k0*p+.22*H).astype(int),0,len(pr)-1)].mean(); s=s-q
            if s>best[0]: best=(s,a,p)
    return best
def band(im,d,y0,y1,n,nr,x1,xn,fr=.985):
    H=d['H']; b=im[int(y0):int(y1)].copy(); a=level(b); h,w=b.shape; M=np.float32([[1,-a,a*(y0+y1)/2],[a,1,-a*w/2]]); full=cv2.warpAffine(im,M,(im.shape[1],im.shape[0]),borderValue=255,flags=cv2.INTER_CUBIC); b=full[int(y0):int(y1)]
    ws,ims=crops(b); W=[(x,y+y0,ww,hh) for (x,y,ww,hh) in ws if ww>1.2*hh and .5*H<hh<1.9*H and x+ww>x1-1.2*H and x<xn]
    c=sorted(w[1]+w[3]/2 for w in W); cl=[[c[0]]]
    for q in c[1:]:
        if q-np.mean(cl[-1][-8:])<.5*H: cl[-1].append(q)
        else: cl.append([q])
    cl=sorted(cl,key=len,reverse=True)[:nr]; ys=sorted(float(np.median(k)) for k in cl); ys=fill(ys,nr); W=[w for w in W if min(abs(w[1]+w[3]/2-y) for y in ys)<.5*H]
    s,x0,p=grid(W,n,H,x1,xn,full,ys); cw=min(fr*p,6.2*H); pad=.12*H
    L=dict(ys=ys,cols=[(max(0.,float(x0+k*p-cw+pad)),float(x0+k*p+pad)) for k in range(n)],H=H); C=cellimgs(full,L); fl=[i for w in C for i in w]; A=rec(fl); B=own(fl); K=lambda x:[x[i*n:(i+1)*n] for i in range(len(C))]
    o=dict(d,ys=ys,cols=L['cols'],pp=K([t.replace(' ','') for t,_ in A]),own=K([s for s,_ in B]),conf=K([round(c,3) for _,c in B]))
    print('   slope',round(float(a),3),'rows',[round(y) for y in ys],'min/row',len(cl[-1]),'x0',round(x0),'pitch',round(p,1),'edges',round(s,2)); return o,full
if __name__=='__main__':
    v,p=sys.argv[1],int(sys.argv[2]); f=f'pages/{v}_{p:03d}'; iss,pg=v.split('-')[1:3],p; src=f'../ocr/pages/i_fr_{iss[0]}_{iss[1]}_{p:03d}' if v.startswith('vfr') else f'../ocr/pages/i_ar_{iss[0]}_{iss[1]}_{p:03d}'
    d=json.load(open(src+'.json')); im=cv2.imread(src+'.png',0); S=max(im.shape)/1500
    for n,b in enumerate(sys.argv[3:]):
        q=b.split(':'); y0,y1=[float(t)*S for t in q[0].split('~')]; x=[float(t)*S for t in q[3].split('~')]; o,full=band(im,d,y0,y1,int(q[1]),int(q[2]),*x,*[float(t) for t in q[4:5]]); g=f'pages/{v}_{p+300*n:03d}'
        for e in('.json','.png','.head'):
            if os.path.lexists(g+e): os.remove(g+e)
        json.dump(o,open(g+'.json','w')); cv2.imwrite(g+'.png',full,[cv2.IMWRITE_PNG_COMPRESSION,4])
        ag=np.mean([str(a).replace('.','').replace(',','').lstrip('0')==str(b).lstrip('0') for r,s in zip(o['pp'],o['own']) for a,b in zip(r,s)]); print(g,'agree',round(float(ag),3)); print('    ',o['own'][0]); print('    ',o['own'][-1])
