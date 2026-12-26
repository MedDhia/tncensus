import json,re,sys,glob,collections
sys.path.insert(0,'/home/user/tncensus/data-raw/wages'); import jort_titles as J
V=json.load(open('vdocs.json')); M='|'.join(m for m in J.MONTHS if m.isascii()); DT=r'(\d{1,2}\s*er|\d{1,2}|ier|ler|1cr)\s*('+M+r')\s*,?\s*((?:1?9)?\d\d)'
for k,v in V.items():
    P=sorted({int(f[-8:-5]) for f in glob.glob(f'pages/{k}_*.json')}); p0=int(k[-3:]); P=range(p0,max(P or [p0])+1); T=' '.join(re.sub(r'\s+',' ',J.plain(open(f"../ocr/itxt/{v['issue']}_{q:03d}.txt").read())) for q in P)
    c=collections.Counter()
    for m in re.finditer(DT,T):
        y=int(m[3][-2:]); 
        if y>=93 and y<=95 or y==92: c[f"19{y}-{J.MONTHS[m[2]]:02d}-{int(re.sub('[^0-9]','',m[1]) or 1):02d}"]+=1
    print(k[4:],v['sector'],[(d,n) for d,n in sorted(c.items()) if d[8:]=='01'])
    for m in list(re.finditer(r"(grilles?.{0,80}|salaires.{0,60})?(a partir|a compter|a dater|entre\w* en vigueur|prend\w* effet|applicable)\D{0,30}"+DT,T))[:3]: print('      ',m[0][:170])
