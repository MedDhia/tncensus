import json,sys,pickle,numpy as np
L=json.load(open('doubt.json')); e=json.load(open('eye.json'))
def answer(C,skip=()):
    for n,(t,r,j,o,p,v) in enumerate(L):
        if n in skip or (n not in C and v==0): continue
        e[f'{t}|{r}|{j}']=C.get(n,v)
    json.dump(e,open('eye.json','w'))
