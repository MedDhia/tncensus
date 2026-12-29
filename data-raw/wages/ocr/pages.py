"""stage A: every table page of a text PDF -> json (rows, columns, both readings) + picture of its headings"""
from grid import *
import json,torch,pickle
from harvest import norm
import train as TT,tl
torch.set_num_threads(1)
OUT='pages'; TX=D+'jort/texts/'
_N=None
def own(ims):
    global _N
    if _N is None: _N=TT.Net(); _N.load_state_dict(torch.load('net_use.pt')); _N.eval()
    out=[]
    with torch.no_grad():
        for i in range(0,len(ims),256): out+=TT.dec(_N(TT.ten([norm(x) for x in ims[i:i+256]])))
    return out
def npages(f): return int(re.search(rb'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f],capture_output=True).stdout)[1])
def page(f,p,dst):
    t,chars=tl.table(src(f),p)
    if t:
        g=render(f,p); q=np.ascontiguousarray(np.rot90(g,t['rot']//90)); t.update(pdf=f,page=p,shape=q.shape); json.dump(t,open(dst+'.json','w')); cv2.imwrite(dst+'.png',q); return t
    if chars>1500: return None
    n,r,q=orient(f,p)
    if n<25: return None
    q,L=lattice(q)
    if not L or len(L['cols'])<3 or len(L['ys'])<2: return None
    C=cellimgs(q,L); m=len(L['cols']); fl=[i for w in C for i in w]; a=rec(fl); b=own(fl)
    k=lambda x:[x[i*m:(i+1)*m] for i in range(len(C))]
    d=dict(pdf=os.path.basename(f),page=p,rot=r,skew=float(L['skew']),ys=L['ys'],cols=L['cols'],H=L['H'],pp=k([t.replace(' ','') for t,_ in a]),own=k([s for s,_ in b]),conf=k([round(c,3) for _,c in b]),words=[w for w in L['R'] if re.search(r'\d',w[4])],shape=q.shape)
    json.dump(d,open(dst+'.json','w')); cv2.imwrite(dst+'.png',q,[cv2.IMWRITE_PNG_COMPRESSION,6]); return d
def pdf(f):
    key=os.path.basename(f)[:-4]; done=f'{OUT}/{key}.done'
    if os.path.exists(done): return key,'have'
    N=npages(f); res=[]
    for p in range(1,N+1):
        try: d=page(os.path.basename(f),p,f'{OUT}/{key}_{p:03d}')
        except Exception as e: res.append((p,repr(e)[:80])); continue
        if d: res.append((p,len(d['ys']),len(d['cols'])))
    json.dump(res,open(done,'w')); return key,N,res
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import glob
    os.makedirs(OUT,exist_ok=True); cv2.setNumThreads(1); W=int(sys.argv[1]); F=sorted(glob.glob(TX+'*.pdf'),reverse=True)
    if len(sys.argv)>2: F=[f for f in F if any(k in f for k in sys.argv[2:])]
    with ProcessPoolExecutor(W) as ex:
        for x in ex.map(pdf,F): print(*x,flush=True)
