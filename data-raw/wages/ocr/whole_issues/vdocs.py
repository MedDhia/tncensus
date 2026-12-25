"""virtual documents: one per agreement inside a whole issue -> vdocs.json, links in pages/"""
import sys,os,json,re
O='../ocr/pages/'
def add(issue,L,approved,npage):
    V=json.load(open('vdocs.json')) if os.path.exists('vdocs.json') else {}
    L=sorted(L)
    for (p,s,a),q in zip(L,[x[0] for x in L[1:]]+[npage+1]):
        k=f"v{issue.replace('_','-')}-{p:03d}"; V[k]=dict(key=k,lang=issue[:2],year=issue[3:7],sector=s,avenant=a,approved=approved if isinstance(approved,str) else approved.get(p),title='',issue=issue)
        for i in range(p,min(q,npage)+1):   # the page where the next agreement starts can carry the last table of this one
            for e in('json','png'):
                f=f'{O}i_{issue}_{i:03d}.{e}'; t=f'pages/{k}_{i:03d}.{e}'
                if os.path.exists(f) and not os.path.lexists(t): os.symlink('../'+f,t)
    json.dump(V,open('vdocs.json','w'),ensure_ascii=False,indent=0); return V
