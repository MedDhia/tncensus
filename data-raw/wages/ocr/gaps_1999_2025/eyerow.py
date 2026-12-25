"""eyerow.py < lines 'id r c0 v v v ...' : values read by eye, echelon order from c0 ('.' keeps the reading)"""
import sys,json,os
f='../gap/eye.json'; E=json.load(open(f)) if os.path.exists(f) else {}
for l in sys.stdin:
    q=l.split()
    if len(q)<4: continue
    for i,v in enumerate(q[3:]):
        if v!='.': E.setdefault(q[0],{})[f'{q[1]},{int(q[2])+i}']=int(v)
json.dump(E,open(f,'w'))
