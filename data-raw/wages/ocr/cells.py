import pickle,collections,json,re,numpy as np
from match import z
R=pickle.load(open('asm2.pkl','rb')); C=collections.Counter(); by=collections.Counter(); ex=[]
J={}
for s,a in R.items():
    for x in a:
        if x['tier']!='link': continue
        d=J.setdefault(x['file'],json.load(open(x['file']))); src=d.get('src')=='text'
        o=x['odd']; q=x['Q']; to,bo,m=x['fit']
        C['cells']+=o.size; C['clean']+=int((~o).sum())
        both=int((o&(q==2)).sum()); C['odd, readers agree']+=both; C['odd, readers differ']+=int((o&(q<2)).sum())
        if o.sum(): by[(s,x['doc'],x['key'][3],x['key'][4],round(o.mean(),2),x['score'])]+=int(o.sum())
print(C); 
import itertools
L=by.most_common(); print(len(L)); 
for k,v in L[:40]: print(v,k)
print('tables with >15% odd:',sum(1 for k,v in L if k[4]>.15),'cells',sum(v for k,v in L if k[4]>.15))
