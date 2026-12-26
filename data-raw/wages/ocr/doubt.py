import pickle,numpy as np,json,cv2,sys
from grid import cellimgs,clean
from final import tid
D,fam=pickle.load(open('cells.pkl','rb')); SEEN=json.load(open('eye.json')) if __import__('os').path.exists('eye.json') else {}
RL=json.load(open('relat.json')); L=[]
def curve(w):
    e=np.full(w.shape,np.nan); e[:,1:-1]=(w[:,:-2]+w[:,2:])/2; 
    if w.shape[1]>3: e[:,0]=2*w[:,1]-w[:,2]; e[:,-1]=2*w[:,-2]-w[:,-3]
    return np.abs(w-e)/np.maximum(w,.001)
for f,X in fam.items():
    for x in X:
        if x['doc']=='ar-2014-0022': continue
        w=x['W']; dif=x['P']!=x['O']; big=np.zeros(w.shape,bool)
        if x['Es']: big=np.abs(w-np.nanmedian(np.array(x['Es']),axis=0))/np.maximum(w,.001)>.012
        c=curve(w)>.02; m=x['mono']|np.pad(x['mono'][:,1:],((0,0),(0,1)))
        A=x['bad']&(dif|((big|~bool(x['Es']))&(c|m)))|x['bad']&(w==0)
        for r,j in np.argwhere(A): L.append((x,r,j))
print(len(L),sum(1 for x,r,j in L if x['P'][r,j]!=x['O'][r,j]),sum(1 for x,r,j in L if x['text']))
import collections
print(collections.Counter(tid(x) for x,_,_ in L).most_common(12))
L=[q for q in L if not q[0]['text'] and f"{tid(q[0])}|{q[1]}|{q[2]}" not in SEEN]
def expect(x,r,j):
    e=[float(q[r,j]) for q in (x['Es'] or []) if not np.isnan(q[r,j])]; w=x['W'][r]
    # interpolation along the row between the nearest supported cells
    ok=[k for k in range(len(w)) if k!=j and not (x['bad'][r,k] and x['P'][r,k]!=x['O'][r,k]) and w[k]>0]
    lo=[k for k in ok if k<j]; hi=[k for k in ok if k>j]; c=None
    if lo and hi: a,b=lo[-1],hi[0]; c=w[a]+(w[b]-w[a])*(j-a)/(b-a)
    return e,c
def auto(x,r,j):
    e,c=expect(x,r,j); ds=[f"{round(x[k][r,j]*1000):d}" for k in 'OP']
    for q in e:
        for d in (0,-1,1,-2,2,-3,3):
            t=str(round(q*1000)+d)
            if len(t)>=4 and any(t in v for v in ds): return int(t)/1000
    return None
A={}; L2=[]
for x,r,j in L:
    v=auto(x,r,j)
    if v is None: L2.append((x,r,j))
    else: A[f"{tid(x)}|{r}|{j}"]=v
A0=json.load(open('auto.json')); A0.update(A); json.dump({k:v for k,v in A0.items() if k.split('|')[0] not in RL or k in A},open('auto.json','w')); print('settled by substring',len(A)); L=L2
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for k,y in enumerate(b,1): q.append(min(p[k]+1,q[-1]+1,p[k-1]+(x!=y)))
        p=q
    return p[-1]
def choose(x,r,j):
    e,c=expect(x,r,j); o,p=float(x['O'][r,j]),float(x['P'][r,j]); S=lambda v:str(round(v*1000))
    e=[round(v,3) for v in e if v>0]; near=lambda a,b,t:b and abs(a-b)/max(abs(b),.001)<t
    for q in e:
        if min(ed(S(o),S(q)),ed(S(p),S(q)))<=1 and (c is None or near(q,c,.03) or not near(o,c,.03)): return q
    for v in (o,p):
        if (c and near(v,c,.02)) or any(near(v,q,.09) for q in e) or (not e and not c): return v
    if e: return e[0]
    return o
CI={}
def cell(x,r,j):
    f=x['file']
    if f not in CI:
        d=json.load(open(f)); im=cv2.imread(f[:-4]+'png',0); _,h,v=clean(im); ln=cv2.dilate(h|v,np.ones((3,3),np.uint8)); im=im.copy(); CI[f]=(d,im)
    d,im=CI[f]; d=dict(d,cols=RL[tid(x)]['cols']) if tid(x) in RL else d; to=j if not x['rev'] else len(d['cols'])-1-j; H=d['H']; y=d['ys'][x['ids'][r]]; a,b=d['cols'][to]
    return im[max(0,int(y-.95*H)):int(y+.95*H),max(0,int(a-.5*H)):int(b+.5*H)]
W,HH=225,58; T=[];idx=[]
L.sort(key=lambda q:(q[0]['file'],q[1],q[2]))
for n,(x,r,j) in enumerate(L):
    c=cell(x,r,j); 
    if c.size==0: c=np.full((20,20),128,np.uint8)
    s=min(38/c.shape[0],150/c.shape[1]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    t=np.full((HH,W),255,np.uint8); t[18:18+c.shape[0],2:2+c.shape[1]]=c[:HH-18,:W-2]
    v=choose(x,r,j); cv2.putText(t,f"{n}   {v:.3f}",(2,13),0,.42,0,1); t[-1]=180;t[:,-1]=180; T.append(t); idx.append([tid(x),int(r),int(j),float(x['O'][r,j]),float(x['P'][r,j]),v])
json.dump(idx,open('doubt.json','w')); C=8;R=32
for p in range(0,len(T),C*R):
    q=T[p:p+C*R]; q+=[np.full((HH,W),255,np.uint8)]*(-len(q)%C); cv2.imwrite(f'doubt_{p//(C*R)}.png',np.vstack([np.hstack(q[i:i+C]) for i in range(0,len(q),C)]))
print(len(T))
