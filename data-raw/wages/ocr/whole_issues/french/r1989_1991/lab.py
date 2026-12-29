import re,json,cv2,pickle,numpy as np
from pages import cellimgs,own
from harvest import norm
H='/home/user/tncensus/data-raw/wages/transcribed/history/'
def typed(s,pdf):
    out={};cur=None;pg=None
    for l in open(H+s+'.txt'):
        if l.startswith('@agreement'): cur=re.search(r'pdf=(\S+)',l)[1]; pg=None
        elif l.startswith('@grid'): pg=int(re.search(r'pdf_page=(\d+)',l)[1]) if cur==pdf else None
        elif pg and '|' in l and not l.startswith(('seniority','title','note','cols','stay','#')):
            v=re.sub(r'[^\d ]','',l.split('|',1)[1].replace('.','')).split()
            if len(v)>5: out.setdefault(pg,[]).append([q.lstrip('0') for q in v])
    return out
tot=0
for s,i in [('textile','fr_1989_021'),('textile','fr_1990_054'),('construction','fr_1989_058'),('construction','fr_1990_054')]:
    for p,R in typed(s,i+'.pdf').items():
        try: d=json.load(open(f'../ocr/pages/i_{i}_{p:03d}.json'))
        except OSError: print(i,p,'no page'); continue
        im=cv2.imread(f'../ocr/pages/i_{i}_{p:03d}.png',0); C=cellimgs(im,dict(ys=d['ys'],cols=[tuple(c) for c in d['cols']],H=d['H'])); O=d['own'];P=d['pp']; res=[];used=set();n=0;h=0
        for a,row in enumerate(C):
            b=(0,)
            for t,T in enumerate(R):
                if len(T)!=len(row) or t in used: continue
                k=sum(x.lstrip('0')==y for x,y in zip(O[a],T)); 
                if k>b[0]: b=(k,t)
            if b[0]>=.35*len(row):
                used.add(b[1])
                for w,y,q in zip(row,R[b[1]],P[a]): res.append((norm(w),y,re.sub(r'\D','',q).lstrip('0')))
                h+=b[0]; n+=len(row)
        pickle.dump(res,open(f'tcrops/typed_{i}_{p:03d}.pkl','wb')); print(i,p,'typed rows',len(R),'matched',len(used),'own right',h,'of',n)
