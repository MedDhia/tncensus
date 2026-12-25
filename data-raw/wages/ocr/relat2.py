import json,cv2,numpy as np
from pages import rec,own,cellimgs
from final import load,tid
O=json.load(open('relat.json')); I={tid(x):x['ids'] for X in load().values() for x in X}
def read(t,cols):
    p=t.split(':')[0]; d=json.load(open(f'pages/{p}.json')); im=cv2.imread(f'pages/{p}.png',0); ys=[d['ys'][i] for i in I[t]]
    C=cellimgs(im,dict(ys=ys,cols=cols,H=d['H'])); fl=[i for w in C for i in w]; m=len(cols); A=rec(fl); B=own(fl); k=lambda x:[x[i*m:(i+1)*m] for i in range(len(C))]
    O[t]=dict(pp=k([a.replace(' ','') for a,_ in A]),own=k([s for s,_ in B]),cols=cols,n=m,want=O[t]['want'])
read('ar-2017-0013_006:6',O['ar-2017-0013_006:0']['cols'])
for t in ('ar-2019-0021_004:14','ar-2009-0024_006:0','ar-2022-0026_013:13'):
    o=O[t]; c=[(a+b)/2 for a,b in o['cols']]; print(t,np.round(np.diff(c)).tolist()); print(json.load(open(f"pages/{t.split(':')[0]}.json"))['cols'][:2],o['cols'][:2],o['cols'][-2:]); print(o['own'][0]); print(o['own'][-1])
json.dump(O,open('relat.json','w'))
