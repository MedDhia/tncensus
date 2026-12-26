"""tables that print the monthly wage as 208 x the hourly one (salt works, bakeries): a pair of readings that fits the product settles both cells"""
import json,re,glob,collections,numpy as np
I=lambda s:int(re.sub(r'\D','',str(s)) or 0)
P=[f for k in('1989-021-027_029','1989-021-027_030','1989-021-027_033','1989-021-027_034','1990-059-011_016','1990-059-011_017','1991-020-006_*') for f in sorted(glob.glob(f'pages/vfr-{k}.json'))]
C=collections.Counter(); left=[]
def hv(s,half):   # hourly in half millimes: bakeries print 0,6575
    s=re.sub(r'\D','',str(s)); 
    if not s: return 0
    if half and len(s.lstrip('0'))==4 and s.lstrip('0')[-1]=='5' and int(s.lstrip('0'))>2000: return int(s.lstrip('0'))/10
    return int(s)
for f in P:
    d=json.load(open(f)); O,Q=d['own'],d['pp']; half='1991-020' in f
    med=[np.median([I(x) for x in r]) for r in O]
    if half and min(med)>5000: continue
    i=0
    while i+1<len(O):
        a,b=(i,i+1) if med[i]<med[i+1] else (i+1,i); i+=2
        for j in range(len(O[0])):
            h={hv(O[a][j],half),hv(Q[a][j],half)}-{0}; m={I(O[b][j]),I(Q[b][j])}-{0}; ok=[x for x in h if round(x*208) in m]
            if len(ok)==1: x=ok[0]
            else:
                x=[y/208 for y in m if abs(y/208*2-round(y/208*2))<1e-9 and y/208 in h]
                C['left']+=1; left.append((f[10:-5],a,j,O[a][j],Q[a][j],O[b][j],Q[b][j])); continue
            s=f'{x:g}'.replace('.','') if x!=int(x) else str(int(x)); t=str(round(x*208))
            C['fits']+=1; C['changed']+=(I(O[a][j])!=int(s))+(I(O[b][j])!=int(t)); O[a][j]=Q[a][j]=s; O[b][j]=Q[b][j]=t
    json.dump(d,open(f,'w'))
print(C); [print(l) for l in left]
