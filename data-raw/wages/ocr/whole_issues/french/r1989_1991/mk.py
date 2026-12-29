"""page image + bare json for pages the table finder skipped: python3 mk.py fr_1990_056:10[:rot] ..."""
import sys,json,cv2,os,numpy as np
import grid,ocr; grid.NARROW=1.0; ocr.UP=1.75
from pages import *
for a in sys.argv[1:]:
    q=a.split(':'); f=q[0]+'.pdf'; p=int(q[1]); g=render(f,p); r=int(q[2]) if len(q)>2 else 0; g=np.ascontiguousarray(np.rot90(g,r//90)); b=f'../ocr/pages/i_{q[0]}_{p:03d}'
    if os.path.exists(b+'.json'): print('have',a); continue
    ws,_=crops(g); H=float(np.median([h for x,y,w,h in ws if w>1.5*h]))
    json.dump(dict(pdf=f,page=p,rot=r,H=H,ys=[],cols=[],pp=[],own=[],conf=[],words=[],shape=g.shape),open(b+'.json','w')); cv2.imwrite(b+'.png',g); print(a,g.shape,H)
