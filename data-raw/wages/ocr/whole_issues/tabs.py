import pickle,sys,numpy as np
from final import tid
R=pickle.load(open('asm2.pkl','rb'))
for d in sys.argv[1:]:
    print('##',d)
    for s,a in R.items():
        for x in a:
            if x['doc']!=d: continue
            V=x.get('V'); bl=x.get('bl') or {}
            print('  ',s,tid(x),V.shape if V is not None else (len(x['ids']),), x.get('key',('','',''))[3:],x['tier'],round(float(np.median(V)),3) if V is not None else '',bl.get('dates'),bl.get('table'))
