"""cut a page again where columns were missed: one file per block, page number +300 for the second block (python3 fixpage.py <vdoc> <page> r0-r1:ncols[,r0-r1:ncols])"""
import sys,json,cv2,os,numpy as np
from pages import crops,rec,own,cellimgs,ISN
def cut(d,im,ids,want,ends=None):
    H=d['H']; ys=[d['ys'][i] if isinstance(i,int) else i for i in ids]; y0,y1=max(0,int(min(ys)-1.2*H)),int(max(ys)+1.2*H); ws,ims=crops(im[y0:y1])
    R=[(x,y+y0,w,h,t.replace(' ','')) for (x,y,w,h),(t,s) in zip(ws,rec(ims))]
    N=[w for w in R if ISN.match(w[4]) and w[2]>1.3*w[3] and min(abs(w[1]+w[3]/2-y) for y in ys)<.55*H]
    if ends and len(N)<5: N=[(0,0,4.2*H,H,'')]
    c=sorted(w[0]+w[2]/2 for w in N); W=np.median([w[2] for w in N]); cl=[[c[0]]]
    for x in c[1:]:
        if x-cl[-1][-1]<.35*W: cl[-1].append(x)
        else: cl.append([x])
    x=[np.median(k) for k in cl if len(k)>=max(2,.2*len(ys))]; P=np.median(np.diff(x)) if len(x)>1 else 1; f=x[:1]
    for a,b in zip(x,x[1:]): n=max(1,round((b-a)/P)); f+=[a+(b-a)*k/n for k in range(1,n+1)]
    if ends: f=list(np.linspace(ends[0],ends[1],want))
    w2=np.percentile([w[2] for w in N],80)/2+.1*H
    if ends: w2=max(w2,.46*(f[1]-f[0]))
    L=dict(ys=ys,cols=[(float(m-w2),float(m+w2)) for m in f],H=H); C=cellimgs(im,L); fl=[i for w in C for i in w]; m=len(f); A=rec(fl); B=own(fl); k=lambda x:[x[i*m:(i+1)*m] for i in range(len(C))]
    print('  cols',m,'wanted',want); return dict(d,ys=ys,cols=L['cols'],pp=k([t.replace(' ','') for t,_ in A]),own=k([s for s,_ in B]),conf=k([round(c,3) for _,c in B]))
def rows(r,d,S):
    """'0-6&+446&+507' detected rows and extra rows (y in the 1500-pixel view); '=161~361/12' evenly spaced, snapped to detected rows"""
    o=[]
    for q in r.split('&'):
        if q[0]=='+': o.append(float(q[1:])*S)
        elif q[0]=='=':
            a,b=q[1:].split('~'); b,n=b.split('/')
            for y in np.linspace(float(a)*S,float(b)*S,int(n)): m=min(d['ys'],key=lambda t:abs(t-y)); o.append(float(m if abs(m-y)<.5*d['H'] else y))
        else: a,z=map(int,q.split('-')); o+=[d['ys'][i] for i in range(a,z+1)]
    return sorted(o)
if __name__=='__main__':
    v,p=sys.argv[1],int(sys.argv[2]); f=f'pages/{v}_{p:03d}'; src=os.path.realpath(f+'.json'); d=json.load(open(src)); im=cv2.imread(os.path.realpath(f+'.png'),0)
    for n,b in enumerate(sys.argv[3].split(',')):
        r,w,*e=b.split(':'); S=max(im.shape)/1500; e=[float(x)*S for x in e[0].split('~')] if e else None; R=rows(r,d,S); g=f'pages/{v}_{p+300*n:03d}'; o=cut(d,im,R,int(w),e)
        if os.path.islink(g+'.json') : os.remove(g+'.json')
        json.dump(o,open(g+'.json','w'))
        if not os.path.lexists(g+'.png'): os.symlink(os.path.relpath(os.path.realpath(f+'.png'),'pages'),g+'.png')
        if os.path.exists(g+'.head'): os.remove(g+'.head')
        print(g,o['own'][0][:4],o['own'][-1][-3:])
