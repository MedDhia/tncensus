"""stage A for whole gazette issues, page by page: python3 issues.py <workers> <seconds to run> [file ...]"""
from pages import *
from concurrent.futures import ProcessPoolExecutor
import glob,time
def job(a):
    f,p=a; b=f'{OUT}/i_{f[:-4]}_{p:03d}'
    if os.path.exists(b+'.seen'): return None
    try: d=page(f,p,b); r=(len(d['ys']),len(d['cols'])) if d else None
    except Exception as e: r=repr(e)[:80]
    open(b+'.seen','w').write(json.dumps(r)); return f,p,r
if __name__=='__main__':
    cv2.setNumThreads(1); W=int(sys.argv[1]); F=sys.argv[3:] or sorted(os.path.basename(x) for x in glob.glob(D+'jort/*.pdf') if re.match(r'(fr|ar)_(19|2000)',os.path.basename(x)))
    J=[(f,p) for f in F for p in range(1,npages(D+'jort/'+f)+1) if not os.path.exists(f'{OUT}/i_{f[:-4]}_{p:03d}.seen')]; print(len(J),'pages',flush=True)
    with ProcessPoolExecutor(W) as ex:
        for x in ex.map(job,J): 
            if x and x[2]: print(*x,flush=True)
