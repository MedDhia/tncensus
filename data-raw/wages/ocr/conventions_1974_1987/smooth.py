"""1983 -> 1988 (and 1975 -> 1983): the later wage is a smooth increasing function of the earlier one within a table; list the cells off it"""
import csv,collections,numpy as np,sys,subprocess
sys.path.insert(0,'/home/user/tncensus/data-raw/wages')
import extract_wages as E
_,G=E.load()
fam=collections.defaultdict(list)
for g in G:
    a=g['attrs']; fam[g['agreement']['sector'],a['basis'],a.get('regime',''),a.get('group',''),tuple(g['rows']),len(g['cols'])].append(g)
out=[]
for k,gs in fam.items():
    gs.sort(key=lambda g:g['attrs']['effective'])
    for g1,g2 in zip(gs,gs[1:]):
        if not(g1['attrs']['effective']<'1988' ) : continue
        X=[(c1[0],c2[0],l,j,c1[1],c2[1]) for l in g1['rows'] for j,(c1,c2) in enumerate(zip(g1['rows'][l]['cells'],g2['rows'][l]['cells'])) if c1[0] and c2[0]]
        X.sort(key=lambda q:q[0]); x=np.array([q[0] for q in X]);y=np.array([q[1] for q in X]); r=y/x
        n=0;bad=[]
        for i in range(len(X)):
            w=[q for q in range(max(0,i-7),min(len(X),i+8)) if q!=i]
            # local robust line
            A=x[w];B=y[w]; m=np.median(B/A); d=B-A*m; sl=np.polyfit(A,B,1) if A.max()>A.min()*1.01 else (m,0)
            p=np.polyval(sl,x[i]); res=np.abs(B-np.polyval(sl,A)); s=np.median(res)+.0006*(1 if k[1]=='monthly' else 1)
            if abs(y[i]-p)>max(6*s,.004*y[i]): bad.append((round((y[i]-p)/y[i]*100,1),X[i]))
        for b in bad: out.append((k[0],k[1][0],g1['attrs']['effective'],g2['attrs']['effective'],b[1][2],g1['cols'][b[1][3]],b[1][0],b[1][4][:4],b[1][1],b[1][5][:4],b[0]))
print(len(out)); [print(*o) for o in out]
