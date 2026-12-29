"""avenant number, approval and signature dates of the agreements of the French issues"""
import json,re,sys
sys.path.insert(0,'/home/user/tncensus/data-raw/wages'); import jort_titles as J
V=json.load(open('vdocs.json')); M='|'.join(m for m in J.MONTHS if m.isascii()); DT=r'(\d{1,2}|1er)\s*('+M+r')\s*,?\s*(1?9\d\d)'
d=lambda m:f"{'1' if len(m[2])==3 else ''}{m[2]}-{J.MONTHS[m[1]]:02d}-{int(re.sub('er','',m[0])):02d}"
for k,v in V.items():
    if v['lang']!='fr': continue
    p=int(k[-3:]); T=''
    for q in (p,p+1): T+=' '+re.sub(r'\s+',' ',J.plain(open(f"../ocr/itxt/{v['issue']}_{q:03d}.txt").read()))
    print(k[4:],v['sector'],v['avenant'],v['approved'],'| av',re.findall(r"l.avena\S+\s*n\S{0,3}\s*(\d+)\s*a la",T)[:3],'arrete',[d(m) for m in re.findall(r'sociales\D{0,12}\s*'+DT,T)][:2],'tunis',[d(m) for m in re.findall(r'tunis\D{0,8}'+DT,T)][:3],'signe',[d(m) for m in re.findall(r'signe\w*\D{0,8}'+DT,T)][:9])
