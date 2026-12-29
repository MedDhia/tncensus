"""settle every table: value + status per cell. A agreed & on the row's line, L one reader on the line, M neither (value from the line), D both agree but off the line, ? no line"""
import json,re,glob,os,itertools,collections,pickle
import numpy as np
def val(u):
    d=re.sub(r'\D','',u); return int(d) if d else None
def line(C,n,tol):
    """best straight line through the row: C[j]=set of candidates; returns predictions, hits"""
    best=(0,None)
    for i,k in itertools.combinations(range(n),2):
        if k-i<2: continue
        for x in C[i]:
            for y in C[k]:
                b=(y-x)/(k-i)
                if b<0: continue
                P=[x+b*(j-i) for j in range(n)]; h=sum(any(abs(c-P[j])<=tol for c in C[j]) for j in range(n))
                if h>best[0]: best=(h,(x-b*i,b))
    return best
RATE={'fr_1975_024_021':.04,'fr_1975_051_019':.05,'fr_1976_005_044':.05,'fr_1977_062_021':.055,'fr_1977_043_026':.055}
def ruled(pp,ow,r):
    out=[];st=[]
    for p,o in zip(pp,ow):
        a=[val(x) for x in p]; b=[val(x) for x in o]; n=len(p); best=(-1,0)
        for j in range(n):
            for c in (a[j],b[j]):
                if not c or c<100: continue
                b0=c/(1+r*j); 
                for q in ((round(b0/10)*10,) if c>3000 else (round(b0),)):
                    h=sum(any(x and abs(x-q*(1+r*k))<=(1.01 if q<3000 else 2.01) for x in (a[k],b[k])) for k in range(n))
                    if h>best[0]: best=(h,q)
        q=best[1]; P=[q*(1+r*k) for k in range(n)]; V=[];S=''
        for k in range(n):
            on=[x for x in (a[k],b[k]) if x and abs(x-P[k])<=(1.01 if q<3000 else 2.01)]
            if a[k] and a[k]==b[k] and not on and len(str(a[k]))>=len(str(int(P[k]))): V.append(a[k]); S+='D'
            elif len(on)==2 : V.append(on[0]); S+='A'
            elif on: V.append(on[0]); S+='L'
            else: V.append(int(P[k]+.5)); S+='M'
        out.append(V); st.append(S)
    return out,st
def settle(pp,ow):
    out=[];st=[];inf=[]
    for p,o in zip(pp,ow):
        n=len(p); a=[val(x) for x in p]; b=[val(x) for x in o]; C=[{c for c in (x,y) if c} for x,y in zip(a,b)]
        med=np.median([c for s in C for c in s]) if any(C) else 0; tol=1.01 if med<3000 else 2.01
        h,m=line(C,n,tol); V=[None]*n; S=['?']*n
        if m and h>=.6*n:
            P=[m[0]+m[1]*j for j in range(n)]
            on=lambda j,c:abs(c-P[j])<=tol
            hit=[next((c for c in (a[j],b[j]) if c and on(j,c)),None) for j in range(n)]
            js=[j for j in range(n) if hit[j]]; k,c0=np.polyfit(js,[hit[j] for j in js],1); P=[c0+k*j for j in range(n)]
            for j in range(n):
                if a[j] and a[j]==b[j]: V[j]=a[j]; S[j]='A' if on(j,a[j]) else 'D'
                elif hit[j]: V[j]=hit[j]; S[j]='L'
                else: V[j]=int(round(P[j])); S[j]='M'
        else:
            for j in range(n): 
                if a[j] and a[j]==b[j]: V[j]=a[j]; S[j]='a'
            for _ in range(3):
                for j in range(n):
                    if S[j]!='?': continue
                    pr=[]
                    if 0<j<n-1 and V[j-1] and V[j+1]: pr.append((V[j-1]+V[j+1])/2)
                    if j>1 and V[j-1] and V[j-2]: pr.append(2*V[j-1]-V[j-2])
                    if j<n-2 and V[j+1] and V[j+2]: pr.append(2*V[j+1]-V[j+2])
                    for q in pr:
                        c=[c for c in C[j] if abs(c-q)<=tol+.5]
                        if c: V[j]=c[0]; S[j]='l'; break
            # agreed cells that break a smooth run
            for j in range(n):
                if S[j] in 'al' and 0<j<n-1 and V[j-1] and V[j+1] and not (V[j-1]<=V[j]<=V[j+1]): S[j]='D'
        out.append(V); st.append(''.join(S)); inf.append((h,n))
    return out,st
if __name__=='__main__':
    R={}; tot=collections.Counter()
    for f in sorted(glob.glob('o74/r/*.gj')):
        d=json.load(open(f)); k=os.path.basename(f)[:-3]
        for ti,t in enumerate(d['tabs']):
            V,S=ruled(t['pp'],t['own'],RATE[k]) if k in RATE else settle(t['pp'],t['own']); R[k,ti]=(V,S,t,d['rot']); c=collections.Counter(''.join(S)); tot+=c; print(k,ti,(len(V),len(V[0])),dict(c))
    print(tot); pickle.dump(R,open('o74/res.pkl','wb'))
