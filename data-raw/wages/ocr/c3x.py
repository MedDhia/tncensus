import sys,re,collections,statistics
sys.path.insert(0,__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..'))+'/'); sys.argv=['x']
import extract_wages as W, numpy as np, io, contextlib
A,G=W.load()
fam=collections.defaultdict(list)
for g in G:
    a=g['attrs']; fam[(g['file'],a['basis'],a.get('regime',''),a.get('group',''),W.grid_supplement(g) or ('included' if g['img']=='ocr' else ''),tuple(g['rows']))].append(g)
def arr(g): return np.array([[np.nan if v is None else v for v,_ in r['cells']] for r in g['rows'].values()])
T=collections.Counter(); OUT=[]
for k,gs in fam.items():
    gs.sort(key=lambda g:g['attrs']['effective'])
    for g1,g2 in zip(gs,gs[1:]):
        if 'ocr' not in (g1['img'],g2['img']) or g1['attrs']['effective']==g2['attrs']['effective']: 
            if g1['attrs']['effective']==g2['attrs']['effective'] and 'ocr' in (g1['img'],g2['img']): print('SAME DATE',k[:4],g1['attrs']['effective'],g1['agreement'].get('avenant'),g2['agreement'].get('avenant'))
            continue
        n=min(len(g1['cols']),len(g2['cols']))
        a,b=arr(g1)[:,:n],arr(g2)[:,:n]; r=np.nanmedian(b/a); d=b-a
        bad=np.abs(d-a*(r-1))>.0016+2e-6*b; fl=lambda g,i:{j for j,(_,f) in enumerate(list(g['rows'].values())[i]['cells'][:n]) if f}
        rows=[]
        for i in range(len(a)):
            sk=fl(g1,i)|fl(g2,i); J=[j for j in range(n) if j not in sk]
            if g2['attrs'].get('link')=='none' or not bad[i][J].any(): continue
            if np.nanmax(np.abs(d[i][J]-np.nanmedian(d[i][J])))<=.0011+1e-9: continue
            rows.append(i)
        if not rows: continue
        ro=[]; 
        for i in rows:
            m=statistics.multimode(np.round(d[i],3)); med=np.nanmedian(d[i]); o=np.where(np.abs(d[i]-med)>.0011)[0]; ro.append((i,len(o),o,d[i]))
        few=[q for q in ro if q[1]<=max(2,n*.3)]; many=[q for q in ro if q[1]>max(2,n*.3)]
        T['pairs']+=1; OUT.append((k,g1,g2,few,many,a,b,d))

if __name__=='__main__':
    import json,os
    TM=json.load(open('tidmap.json')); MIS=json.load(open('misprints.json')) if os.path.exists('misprints.json') else []; NL=json.load(open('nolink.json')) if os.path.exists('nolink.json') else {}
    n0=(len(MIS),len(NL)); P=[]
    for k,g1,g2,few,many,a,b,d in OUT:
        t=lambda g:TM.get(g['agreement']['pdf']+'|'+g['attrs']['table'])
        r=np.nanmedian(b/a); bad=np.abs(d-a*(r-1))>.0016+2e-6*b
        if many:
            if t(g2): NL[t(g2)]=1
            else: P.append((k[0],g1['attrs']['effective'],g2['attrs']['effective'],'typed next',len(many)))
        else:
            for i,c,o,di in few:
                fl={j for g in(g1,g2) for j,(_,f) in enumerate(list(g['rows'].values())[i]['cells']) if f}
                rb=[int(j) for j in np.where(bad[i])[0]]; cc=[int(j) for j in o] if len(o) and len(o)<=max(len(rb),1) else rb
                for j in cc:
                    if j in fl: continue
                    g=g2 if t(g2) else g1
                    if t(g): MIS.append([t(g),i,j]); 
                    else: P.append((k[0],g1['attrs']['effective'],g2['attrs']['effective'],i,j,'not ocr'))
    json.dump(MIS,open('misprints.json','w')); json.dump(NL,open('nolink.json','w')); print('misprints',n0[0],'->',len(MIS),'nolink',n0[1],'->',len(NL)); [print(p) for p in P]
