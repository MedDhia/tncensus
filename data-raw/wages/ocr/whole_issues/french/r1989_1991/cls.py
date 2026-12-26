import pickle,collections,numpy as np
from match import known,link
G=known(); R=pickle.load(open('asm2.pkl','rb'))
for s in sorted(R):
    K=[k for k in G if k[0]==s]
    C=collections.OrderedDict()
    for x in R[s]:
        if x['tier']=='link' and all(y['tier']=='link' for y in R[s]): continue
        if x['tier']=='none': b=x['bl']; V=b['V']; ba=b['basis']; t='none'
        else: V=x['V']; ba=x['key'][4]; t=x['tier']+(':%.2f'%x['score'])+':'+'/'.join(x['tmpl'][2:6])
        C.setdefault((x['doc'][4:],ba,V.shape),[]).append((x['file'][-8:-5],t))
    if not C: continue
    print('##',s)
    e=sorted({k[2] for k in K})[:1]
    print('   known',[(k[2],k[3],k[4][0],k[5],G[k][1].shape) for k in K if k[2] in e])
    for c,v in C.items(): print('  ',c[0],c[1],c[2],v)
