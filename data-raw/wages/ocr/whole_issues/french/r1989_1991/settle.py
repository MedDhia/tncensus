"""cells neither reading of which fits another date: weigh all readings of the same wage in all grids of the family (rows differ by a constant amount), and the steps of the row -> auto2.json (values), resolved.json (values no reader gave)"""
import json,pickle,collections,re,sys,numpy as np
from final import tid
D,fam=pickle.load(open('cells.pkl','rb')); EYE=json.load(open('eye.json'))
I=lambda v:int(round(v*1000))
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for k,y in enumerate(b,1): q.append(min(p[k]+1,q[-1]+1,p[k-1]+(x!=y)))
        p=q
    return p[-1]
def sim(r,v):
    if r==v: return 1.
    e=ed(str(r),str(v)); n=len(str(v)); return .55 if e==1 and n>=5 else .3 if e==1 else .2 if e==2 and n>=5 else 0
BLUR=[set('035689'),set('17'),set('14')]
def close(v,rs):
    v=str(v)
    for r in map(str,rs):
        if len(v)<5: continue
        if len(r)==len(v):
            d=[(a,b) for a,b in zip(r,v) if a!=b]
            if len(d)==1 and any(set(d[0])<=B for B in BLUR): return True
        elif abs(len(r)-len(v))==1 and ed(r,v)==1: return True
    return False
PG={}
def conf(x,r,j):
    d=PG.setdefault(x['file'],json.load(open(x['file']))); c=d['conf'][x['ids'][r]]; return c[len(c)-1-j if x['rev'] else j]
A={};RS=[];C=collections.Counter()
for f,X in fam.items():
    X=[x for x in X if not x['text']]
    for x in X:
        w=x['W']; n=w.shape[1]; dif=x['P']!=x['O']; m=x['mono']|np.pad(x['mono'][:,1:],((0,0),(0,1)))
        todo=np.argwhere(x['bad']&(dif|(w==0)))
        if not len(todo): continue
        for r in sorted({int(q[0]) for q in todo}):
            sib=[]
            for y in X:
                if y is x or y['W'].shape!=w.shape: continue
                d=collections.Counter(I(b)-I(a) for a,b,p,q in zip(w[r],y['W'][r],x['bad'][r],y['bad'][r]) if a>0 and b>0)
                if not d: continue
                c,k=d.most_common(1)[0]; k2=d.most_common(2)[1][1] if len(d)>1 else 0
                if k>=max(4,.3*n) and k>=2*k2: sib.append((y,c))
            good=[k for k in range(n) if not x['bad'][r,k] and w[r,k]>0]
            for j in [int(q[1]) for q in todo if q[0]==r]:
                key=f'{tid(x)}|{r}|{j}'
                if key in EYE: continue
                R=[(I(x['O'][r,j]),0,1.1),(I(x['P'][r,j]),0,1.)]+[(I(y[z][r,j]),c,u) for y,c in sib for z,u in(('O',1.),('P',.8))]; R=[q for q in R if q[0]>0]
                cand={v-c for v,c,_ in R}; lo=[k for k in good if k<j]; hi=[k for k in good if k>j]; it=None
                if lo and hi: a,b=lo[-1],hi[0]; it=(I(w[r,a])*(b-j)+I(w[r,b])*(j-a))/(b-a); st=(I(w[r,b])-I(w[r,a]))/(b-a)
                elif len(hi)>=2 and hi[1]-hi[0]==1: st=I(w[r,hi[1]])-I(w[r,hi[0]]); it=I(w[r,hi[0]])-st*(hi[0]-j)
                elif len(lo)>=2 and lo[-1]-lo[-2]==1: st=I(w[r,lo[-1]])-I(w[r,lo[-2]]); it=I(w[r,lo[-1]])+st*(j-lo[-1])
                S=[]
                for v in cand:
                    s=sum(u*sim(a,v+c) for a,c,u in R)
                    if it is not None: e=abs(v-it); s+=.8 if e<=1.01 else .4 if e<=.12*abs(st)+1 else 0 if e<=.8*abs(st)+2 else -1.
                    S.append((s,v))
                S.sort(reverse=True); own=max(sim(I(x['O'][r,j]),S[0][1]),sim(I(x['P'][r,j]),S[0][1])) if S else 0
                C['cells']+=1
                if S and S[0][1] not in (I(x['O'][r,j]),I(x['P'][r,j])) and (conf(x,r,j)>=.95 or not close(S[0][1],(I(x['O'][r,j]),I(x['P'][r,j])))): C['left to the eye']+=1; continue
                if S and S[0][0]>=2.2 and (len(S)==1 or S[0][0]-S[1][0]>=.6) and own>0:
                    v=S[0][1]; A[key]=v/1000; C['settled']+=1
                    if v not in (I(x['O'][r,j]),I(x['P'][r,j])): RS.append(key); C['not a reading']+=1
                    if v!=I(w[r,j]): C['changed']+=1
json.dump(A,open('auto2.json','w')); R0=[k for k in json.load(open('resolved.json')) if k in EYE]; json.dump(R0+RS,open('resolved.json','w')); print(C)
