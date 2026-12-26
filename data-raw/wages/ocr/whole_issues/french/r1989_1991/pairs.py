"""rows printed for two dates differ by a constant amount: cells confirmed by it become training labels. python3 pairs.py [dir]"""
import json,glob,re,sys,collections,cv2,pickle,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
from harvest import norm
V=json.load(open('vdocs.json'))
def I(s):
    s=re.sub(r'\D','',str(s)).lstrip('0'); return int(s) if s else 0
def ed(a,b):
    a,b=str(a),str(b); D=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        E=[i]
        for j,y in enumerate(b,1): E.append(min(D[j]+1,E[-1]+1,D[j-1]+(x!=y)))
        D=E
    return D[-1]
def rows(k):
    R=[]
    for f in sorted(glob.glob(f'pages/{k}_*.json')):
        d=json.load(open(f)); 
        for i,(p,o) in enumerate(zip(d['pp'],d['own'])): R.append((f,i,[{I(a),I(b)}-{0} for a,b in zip(p,o)],[I(a)==I(b)!=0 for a,b in zip(p,o)]))
    return R
def job(k):
    R=rows(k); L={}; cnt=collections.Counter()
    for a in range(len(R)):
        for b in range(a+1,len(R)):
            A,B=R[a],R[b]; n=len(A[2])
            if n!=len(B[2]) or n<8 or (A[0]==B[0] and False): continue
            C=collections.Counter(y-x for u,v in zip(A[2],B[2]) for x in u for y in v if y>x>100)
            if not C: continue
            c,m=C.most_common(1)[0]
            med=np.median([x for u in A[2] for x in u] or [0])
            if m<max(4,.33*n) or c>.35*med or c<3: continue
            if len([1 for q,w in C.items() if w>=.6*m])>1: continue
            for j in range(n):
                hit=[(x,x+c) for x in A[2][j] for y in B[2][j] if y==x+c]
                if hit: x,y=hit[0]; ok=1
                elif A[3][j] and not B[3][j]: x=next(iter(A[2][j])); y=x+c; ok=ed(y,min(B[2][j] or {0},key=lambda q:ed(q,y)))<=2
                elif B[3][j] and not A[3][j]: y=next(iter(B[2][j])); x=y-c; ok=x>0 and ed(x,min(A[2][j] or {0},key=lambda q:ed(q,x)))<=2
                else: continue
                if ok: L.setdefault((A[0],A[1],j),collections.Counter())[x]+=1+bool(hit); L.setdefault((B[0],B[1],j),collections.Counter())[y]+=1+bool(hit)
    out=collections.defaultdict(dict)
    for (f,i,j),c in L.items():
        if len(c)==1: out[f][(i,j)]=next(iter(c))
    return k,len(R),sum(len(r[2]) for r in R),{f:v for f,v in out.items()}
def crop(a):
    from pages import cellimgs
    f,v=a; cv2.setNumThreads(1); d=json.load(open(f)); im=cv2.imread(f[:-5]+'.png',0); C=cellimgs(im,dict(ys=d['ys'],cols=[tuple(c) for c in d['cols']],H=d['H']))
    r=[(norm(C[i][j]),str(y),re.sub(r'\D','',d['pp'][i][j]).lstrip('0')) for (i,j),y in v.items()]; pickle.dump(r,open('tcrops/pair_'+os.path.basename(f)[:-5]+'.pkl','wb')); return len(r)
if __name__=='__main__':
    with ProcessPoolExecutor(3) as ex:
        P=[]; t=[0,0]
        for k,n,c,o in ex.map(job,sorted(V)):
            h=sum(map(len,o.values())); t[0]+=c; t[1]+=h; print(k[4:],V[k]['sector'],n,c,h,round(h/max(1,c),2)); P+=list(o.items())
        print('cells',t[0],'labelled',t[1]); [os.remove(f) for f in glob.glob('tcrops/pair_*')]; print(sum(ex.map(crop,P)))
