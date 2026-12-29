"""re-read the cells of all pages with new weights (no re-cutting): python3 reread.py <shard> <of> [check]; 'check' only compares"""
import sys,json,glob,cv2,torch; torch.set_num_threads(1)
from pages import own,cellimgs
s,m=int(sys.argv[1]),int(sys.argv[2]); ck=len(sys.argv)>3; t=c=0
for f in sorted(glob.glob('pages/*.json'))[s::m]:
    d=json.load(open(f)); 
    if d.get('typed') or not d.get('cols') or not d.get('own'): continue
    X=cellimgs(cv2.imread(f[:-5]+'.png',0),d); n=len(d['cols']); O=own([i for w in X for i in w])
    K=lambda x:[x[i*n:(i+1)*n] for i in range(len(X))]; N=K([a for a,_ in O]); t+=sum(map(len,N)); c+=sum(a!=b for r,q in zip(N,d['own']) for a,b in zip(r,q))
    if not ck: d['own']=N; d['conf']=K([round(q,3) for _,q in O]); json.dump(d,open(f,'w'))
print(s,'cells',t,'changed',c)
