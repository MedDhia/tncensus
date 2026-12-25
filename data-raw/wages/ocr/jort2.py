import sys,datetime as T; from chain import *
K=collections.defaultdict(collections.Counter)   # date -> number, official
R=__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..'))+'/'
for f in (R+'jort_issues.csv',R+'cache/jort/issues_live.csv'):
    for r in csv.reader(open(f)):
        if re.fullmatch(r'\d+',r[2]) and re.match(r'\d{4}-',r[3]): K[r[3]][int(r[2])]+=50
for r in csv.DictReader(open(R+'csv/jort_agreements.csv')):
    if r['jort_no'].isdigit(): K[r['jort_date']][int(r['jort_no'])]+=5
for r in H:
    if r['jort_no'].isdigit() and r['jort_date']: K[r['jort_date']][int(r['jort_no'])]+=1
for s in P.values():
    for q in s.values():
        for v,n in q['jort'].items():
            a,d=v.split('|')
            if d!='None' and d!='1982-03-16': K[d][int(a)]+=n
def ok(d,ap):
    try: return 0<=(T.date.fromisoformat(d)-T.date.fromisoformat(ap)).days<=75 and T.date.fromisoformat(d).weekday() in(1,4)
    except Exception: return False
JD={}; src={}
for k,m in D.items():
    c=[(n,v) for (a,v),n in FT[k].items() if a=='d' and v and m['approved'] and ok(v,m['approved'])]
    if c: JD[k]=max(c)[1]; src[k]='foot'
    elif m['h'] and m['h']['approved']==m['approved'] and m['h']['jort_date']: JD[k]=m['h']['jort_date']; src[k]='list'
ap=collections.defaultdict(collections.Counter)
for k,d in JD.items(): ap[D[k]['approved']][d]+=1
for k,m in D.items():
    if k not in JD:
        c=ap[m['approved']]
        if len(c)==1: JD[k]=list(c)[0]; src[k]='same approval'
for k,d in JD.items():
    if src[k]=='foot':
        for (a,v),n in FT[k].items():
            if a=='n': K[d][int(v)]+=min(n,2)*.3
def est(d):
    x=T.date.fromisoformat(d); y=x.year
    return sum(1 for i in range((x-T.date(y,1,1)).days+1) if (T.date(y,1,1)+T.timedelta(i)).weekday() in(1,4))
NO={}
for d in sorted(set(JD.values())):
    e=est(d); wide=8 if int(d[:4])<2020 else 80
    c=[(n,q) for q,n in K[d].items() if abs(q-e)<=wide]; NO[d]=max(c)[1] if c else None
    print(d,'est',e,'->',NO[d],K[d].most_common(4),dict(collections.Counter(src[k] for k in JD if JD[k]==d)))
print('missing',collections.Counter((D[k]['approved']) for k in D if k not in JD)); print([ (k,D[k]['sector']) for k in D if k not in JD])
json.dump(dict(JD=JD,NO=NO,src=src),open('jd.json','w'))
