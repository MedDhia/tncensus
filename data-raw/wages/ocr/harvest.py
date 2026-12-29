from ev2 import *
import pickle
def norm(i,h=32,w=160):
    if i.size==0: return np.full((h,w),255,np.uint8)
    s=h/i.shape[0]; j=cv2.resize(i,(min(w,max(8,int(i.shape[1]*s))),h),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
    o=np.full((h,w),255,np.uint8); o[:,:j.shape[1]]=j; return o
def job(k):
    out=f'crops/{k[0]}_{k[1]}.pkl'
    if os.path.exists(out): return k,'have'
    n,r,q=orient(*k); q,L=lattice(q); res=[]
    if not L: return k,'nolattice'
    C=cellimgs(q,L); m=len(L['cols']); o=rec([i for w in C for i in w]); pp=[[z(o[a*m+b][0]) for b in range(m)] for a in range(len(C))]
    truth=[[z(v) if v else '' for v in x] for g in T[k].values() for _,x in sorted(g.items())]
    used=set()
    for a,row in enumerate(C):                       # match each image row to the truth row it agrees with most
        bs=(0,)
        for ti,t in enumerate(truth):
            if len(t)!=m or ti in used: continue
            for d in (1,-1):
                s=sum(x==y and x!='' for x,y in zip(pp[a],t[::d]))
                if s>bs[0]: bs=(s,ti,d)
        if bs[0]>=max(3,.4*m) :
            used.add(bs[1])
            for im,lab,p in zip(row,truth[bs[1]][::bs[2]],pp[a]):
                if lab: res.append((norm(im),lab,p))
    pickle.dump(res,open(out,'wb')); return k,len(res),sum(len(t) for t in truth)
def safe(k):
    try: return job(k)
    except Exception as e: return k,'ERR',repr(e)
if __name__=='__main__':
    os.makedirs('crops',exist_ok=True); cv2.setNumThreads(1)
    with ProcessPoolExecutor(4) as ex:
        for x in ex.map(safe,K): print(x,flush=True)
