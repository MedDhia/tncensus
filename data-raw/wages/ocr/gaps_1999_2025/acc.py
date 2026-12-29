"""acc.py id[:row] ... : accept the neighbours' value for p/X cells after looking at the strip"""
import sys,json,pickle,os
f='../gap/eye.json'; E=json.load(open(f)); P={t['id']:t for t in pickle.load(open('../gap/settled.pkl','rb'))}; n=0
for a in sys.argv[1:]:
    i,_,rs=a.partition('@'); t=P[i]
    for r in ([int(x) for x in rs.split(',')] if rs else range(t['S'].shape[0])):
        for c in range(t['S'].shape[1]):
            if t['S'][r,c] in 'pX' and f'{r},{c}' not in E.get(i,{}):
                v={}
                for (k,x),q in t['pv'][r][c].items(): v[x]=v.get(x,0)+q
                x=max(v,key=v.get); E.setdefault(i,{})[f'{r},{c}']=int(x); n+=1
json.dump(E,open(f,'w')); print(n)
