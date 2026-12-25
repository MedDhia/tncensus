"""stage A for French whole issues (narrow type, tightly set numbers): two word gaps tried on every page. python3 issues2.py <workers> file ..."""
import sys,os,json,re
import grid,ocr,pages
from pages import *
from concurrent.futures import ProcessPoolExecutor
grid.NARROW=1.0; ocr.UP=1.75; O='../ocr/pages'
def page2(f,p,dst,gaps=(.95,.4)):
    best=None
    for g in gaps:
        ocr.GAP=g; n,r,q=orient(f,p,(0,90,270) if best is None or best[0]<3 else (best[1],))
        if best is None or n>2.2*best[0]: best=(n,r,q,g)
    n,r,q,g=best
    if n<8: return None
    ocr.GAP=g; q,L=lattice(q)
    if not L or len(L['cols'])<3 or len(L['ys'])<2: return None
    C=cellimgs(q,L); m=len(L['cols']); fl=[i for w in C for i in w]; a=rec(fl); b=own(fl); k=lambda x:[x[i*m:(i+1)*m] for i in range(len(C))]
    d=dict(pdf=f,page=p,rot=r,gap=g,skew=float(L['skew']),ys=L['ys'],cols=L['cols'],H=L['H'],pp=k([t.replace(' ','') for t,_ in a]),own=k([s for s,_ in b]),conf=k([round(c,3) for _,c in b]),words=[w for w in L['R'] if re.search(r'\d',w[4])],shape=q.shape)
    json.dump(d,open(dst+'.json','w')); cv2.imwrite(dst+'.png',q,[cv2.IMWRITE_PNG_COMPRESSION,6]); return d
def job(a):
    f,p=a; b=f'{O}/i_{f[:-4]}_{p:03d}'
    if os.path.exists(b+'.seen2'): return None
    try: d=page2(f,p,b); r=(len(d['ys']),len(d['cols']),d['gap']) if d else None
    except Exception as e: r=repr(e)[:80]
    open(b+'.seen2','w').write(json.dumps(r)); return f,p,r
def likely(f,p):
    """None: text not read yet; False: a page of plain text"""
    t=f'../ocr/itxt/{f[:-4]}_{p:03d}.txt'
    if not os.path.exists(t): return None
    t=open(t).read(); L=len(re.findall('[A-Za-zéèàêç]',t)); return L<2300 or len(re.findall(r'\d',t))/(L+1)>.12
if __name__=='__main__':
    import time
    cv2.setNumThreads(1); N=[(f,p) for f in sys.argv[2:] for p in range(1,npages(D+'jort/'+f)+1)]
    with ProcessPoolExecutor(int(sys.argv[1])) as ex:
        while N:
            K={a:likely(*a) for a in N}; J=[a for a in N if K[a] and not os.path.exists(f'{O}/i_{a[0][:-4]}_{a[1]:03d}.seen2')]; N=[a for a in N if K[a] is None]; print('batch',len(J),'waiting',len(N),flush=True)
            for x in ex.map(job,J):
                if x and x[2]: print(*x,flush=True)
            if len(J)<20 and N: time.sleep(60)
