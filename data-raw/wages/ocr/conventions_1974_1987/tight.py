import pickle,numpy as np
R=pickle.load(open('o74/res2.pkl','rb'));out={};n=0;tot=0
for (k,ti),(V,S,t,rot) in sorted(R.items()):
    if k<'fr_1983' or k.startswith('fr_1984_014') or k.startswith('fr_1987_057_027'): continue
    for i,(r,s) in enumerate(zip(V,S)):
        J=[j for j in range(len(r)) if r[j]]
        for j in J:
            tot+=1
            L=sorted([q for q in J if q!=j],key=lambda q:abs(q-j))[:4]
            # second diff: best of left-extrap, right-extrap, interpolation
            c=[]
            g=lambda q:r[q] if 0<=q<len(r) and r[q] else None
            for a,b,f in ((j-1,j+1,lambda x,y:(x+y)/2),(j-1,j-2,lambda x,y:2*x-y),(j+1,j+2,lambda x,y:2*x-y)):
                if g(a) and g(b): c.append(f(g(a),g(b)))
            if not c: continue
            d=min(abs(r[j]-x) for x in c); d3=sorted(abs(r[j]-x) for x in c)
            big=r[j]>3000
            tol=(30 if big else 1.6) if s[j] in 'Dal' else (r[j]*.004 if big else 3.1)
            if s[j]=='E': tol=r[j]*.004+2
            if d>tol: out.setdefault((k,ti,i),[]).append(j);n+=1
print(len(out),n,tot); pickle.dump(out,open('o74/tight.pkl','wb'))
