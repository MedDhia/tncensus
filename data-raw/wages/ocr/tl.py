"""tables from a page's own text layer (upright or sideways), in the same json layout as the scanned ones (72 dpi*300/72 px)"""
import subprocess,re,html
import numpy as np
from grid import cluster
Z=300/72
def words(f,p):
    o=subprocess.run(['pdftotext','-bbox','-f',str(p),'-l',str(p),f,'-'],capture_output=True).stdout.decode('utf8','replace')
    pg=re.search(r'<page width="([\d.]+)" height="([\d.]+)"',o); W,H=(float(pg[1]),float(pg[2])) if pg else (0,0)
    w=[]
    for m in re.finditer(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>',o):
        t=re.sub(r'[\u200e\u200f\u202a-\u202e\ufeff]','',html.unescape(m[5])).strip()
        if t: w.append([float(m[i]) for i in (1,2,3,4)]+[t])
    return w,W,H
NUM=re.compile(r'^\d{1,4}[.,]\d{3}$')
def table(f,p):
    w,W,H=words(f,p); n=[x for x in w if NUM.match(x[4])]; chars=sum(len(x[4]) for x in w)
    if len(n)<24: return None,chars
    side=np.median([(x[2]-x[0])-(x[3]-x[1]) for x in n if len(x[4])>=5] or [1])<0; rot=0
    if side:   # try both quarter turns; keep the one where the digits read left to right cannot be told from boxes: use image rotation later
        rot=90
        w=[[a[1],W-a[2],a[3],W-a[0],a[4]] for a in w]
        n=[x for x in w if NUM.match(x[4])]
    # "1 019,410" split in two words
    one=[x for x in w if re.fullmatch(r'\d',x[4])]
    for x in n:
        for a in one:
            if abs((a[1]+a[3]-x[1]-x[3])/2)<2 and 0<=x[0]-a[2]<4: x[4]=a[4]+x[4]; x[0]=a[0]
    h=float(np.median([x[3]-x[1] for x in n])); rows=[c for c in cluster([(x[1]+x[3])/2 for x in n],.45*h)]; ys=[float(np.mean(c)) for c in rows if len(c)>=2]
    cw=float(np.median([x[2]-x[0] for x in n])); cols=[(float(np.mean(c))-cw/2,float(np.mean(c))+cw/2) for c in cluster([(x[0]+x[2])/2 for x in n],.5*cw) if len(c)>=2]
    T=[['' for _ in cols] for _ in ys]; lost=0
    for x in n:
        i=int(np.argmin([abs((x[1]+x[3])/2-y) for y in ys])); j=int(np.argmin([abs((x[0]+x[2])/2-(a+b)/2) for a,b in cols]))
        if T[i][j]: lost+=1
        T[i][j]=x[4]
    if lost or len(cols)<3 or len(ys)<2: return None,chars
    return dict(rot=rot,ys=[y*Z for y in ys],cols=[(a*Z,b*Z) for a,b in cols],H=h*Z*.7,pp=T,own=[[re.sub(r'\D','',v) for v in r] for r in T],conf=[[1.]*len(cols)]*len(ys),src='text',skew=0,words=[]),chars
