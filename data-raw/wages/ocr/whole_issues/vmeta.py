"""approval, signature and avenant number of each agreement of a whole issue, from its first page"""
import json,re,sys
sys.path.insert(0,'/home/user/tncensus/data-raw/wages')
import jort_titles as J
V=json.load(open('vdocs.json')); M='|'.join(sorted(J.MONTHS,key=len,reverse=True))
DT=r'(\d{1,2}|غرة|اول)\s*('+M+r')\D{0,4}?\s*([12]?1?9\d\d|2\d{4})'
def d(m):
    y=m[2][-4:]; return f"{y}-{J.MONTHS[m[1]]:02d}-{int(m[0]) if m[0].isdigit() else 1:02d}"
def norm(t): return re.sub(r'\s+',' ',J.plain(t))
R={}
for k,v in V.items():
    p=int(k[-3:]); T=''
    for q in (p,p+1):
        try: T+=' '+norm(open(f"../ocr/itxt/{v['issue']}_{q:03d}.txt").read())
        except FileNotFoundError: pass
    ap=[d(m) for m in re.findall(r'قرار م\w* وزير \D{0,60}?خ في '+DT,T)]; tn=[d(m) for m in re.findall(r'تونس في\s*'+DT,T)]
    sg=[d(m) for m in re.findall(DT+r'[^0-9]{0,6}(?:وا?ل?مصاح|والم|المصاح)',T)]
    R[k]=(ap,tn,sg); print(k[4:],v['sector'],v['avenant'],v['approved'],'|',ap,tn,'| signed',sg)
json.dump(R,open('vmeta.json','w'))
