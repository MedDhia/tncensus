"""re-read, table by table, the grids where the page lattice missed columns"""
import sys,json,cv2,numpy as np,re,torch
from concurrent.futures import ProcessPoolExecutor
def job(a):
    tid,nr,want=a
    from pages import crops,rec,own,cellimgs,ISN
    from heads import split
    p,r0=tid.split(':'); r0=int(r0); d=json.load(open(f'pages/{p}.json')); im=cv2.imread(f'pages/{p}.png',0); H=d['H']
    ids=IDS[tid]; ys=[d['ys'][i] for i in ids]; W=np.median([w[2] for w in d['words']])
    # words of these rows
    y0,y1=int(min(ys)-1.2*H),int(max(ys)+1.2*H); q=im[max(0,y0):y1]; off=max(0,y0); ws,ims=crops(q)
    R=[(x,y+off,w,h,t.replace(' ','')) for (x,y,w,h),(t,s) in zip(ws,rec(ims))]
    N=[w for w in R if ISN.match(w[4]) and w[2]>1.3*w[3] and min(abs(w[1]+w[3]/2-y) for y in ys)<.55*H]
    c=sorted(w[0]+w[2]/2 for w in N); cl=[[c[0]]]
    for x in c[1:]:
        if x-cl[-1][-1]<.35*np.median([w[2] for w in N]): cl[-1].append(x)
        else: cl.append([x])
    cl=[(np.median(k),len(k)) for k in cl if len(k)>=max(1,.12*len(ys))]; x=[k[0] for k in cl]
    if len(x)<4: return tid,None
    dx=np.diff(x); P=np.median(dx); full=[x[0]]
    for a,b in zip(x,x[1:]):
        n=round((b-a)/P); full+=[a+(b-a)*k/n for k in range(1,n)] if n>1 else []; full.append(b)
    w2=np.percentile([w[2] for w in N],80)/2+.1*H; L=dict(ys=ys,cols=[(m-w2,m+w2) for m in full],H=H)
    C=cellimgs(im,L); fl=[i for w in C for i in w]; m=len(full); A=rec(fl); B=own(fl)
    k=lambda x:[x[i*m:(i+1)*m] for i in range(len(C))]
    return tid,dict(pp=k([t.replace(' ','') for t,_ in A]),own=k([s for s,_ in B]),cols=L['cols'],n=m,want=want)
def init(I):
    global IDS; IDS=I
if __name__=='__main__':
    from apply import *
    D,fam=values(); I={};J=[]
    ok={('building_materials_industry','1'),('building_materials_industry','2'),('alcoholic_beverages','1'),('alcoholic_beverages','2'),('soft_drinks','1'),('soft_drinks','2'),('knitwear_clothing','1'),('knitwear_clothing','4')}
    for f,X in fam.items():
        for x in X:
            n=G[x['root']][1].shape[1]
            if x['F'].shape[1]!=n and f[:2] not in ok and not x['text'] and x['drop']==[]: I[tid(x)]=x['ids']; J.append((tid(x),len(x['ids']),n))
    print(len(J))
    with ProcessPoolExecutor(3,initializer=init,initargs=(I,)) as ex: out=dict(ex.map(job,J))
    json.dump(out,open('relat.json','w'))
    for t,o in out.items(): print(t,None if o is None else (o['n'],o['want']),end='; ')
