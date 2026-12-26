from docmeta import *
P=collections.defaultdict(lambda:collections.defaultdict(lambda:collections.defaultdict(collections.Counter))); FT=collections.defaultdict(collections.Counter); PG={}
DT=r'(\d{1,2}|غره|اول)\s*('+M+r')\s*((?:19|20)\d\d)'
def dt(m): 
    try: return f"{m[2]}-{J.MONTHS[m[1]]:02d}-{int(m[0]) if m[0].isdigit() else 1:02d}"
    except Exception: return None
D=json.load(open('docmeta.json'))
for f in sorted(glob.glob('txt/*.txt')):
    k=os.path.basename(f)[:-8]
    if k not in IDX: continue
    s=(MAP.get(k) or [IDX[k]['sector']])[0]; t=re.sub(r'\s+',' ',J.plain(open(f).read())).replace('ة','ه')
    w=3 if open(f).readline().strip()=='text' else 1
    t=re.sub(r'(\d+)',r' \1 ',t); t=re.sub(r'\s+',' ',t)
    for seg in re.split(r'(?=و?عل[يى] (?:القرار|الملحق|الاتفاقيه))',t):
        n=re.search(r'الملحق التعديلي عدد (\d+)',seg)
        if not n and re.match(r'و?عل[يى] الاتفاقيه',seg): n=0
        elif not n: continue
        else: n=int(n[1])
        g=re.search(r'الممض\w*\s*(?:بتاريخ|في)?\s*'+DT,seg)
        if not g: continue
        q=P[s][n]; q['signed'][dt(g.groups())]+=w
        a=re.search(r'الم[وؤ]رخ في '+DT,seg); r=re.search(r'الرا[ئيء]د الرسمي للجمهوريه التونسيه عدد (\d+) الم[وؤ]رخ في '+DT,seg) or re.search(r'عدد (\d+) الم[وؤ]رخ في '+DT,seg[seg.find('الرسمي'):] if 'الرسمي' in seg else '')
        if a: q['approved'][dt(a.groups())]+=w
        if r: q['jort'][r[1]+'|'+str(dt(r.groups()[1:]))]+=w
    for m in re.finditer(r'الرا[ئيء]د الرسمي للجمهوريه التونسيه\s*[-–—ـ_]+\s*'+DT,t): FT[k][('d',dt(m.groups()))]+=1
    for m in re.finditer(r'(?:^|[^\w])عـ*ـ*دد\s*(\d{1,3})(?=\s|$)',t[-250:]+' '+t[:0]): FT[k][('n',m[1])]+=1
    m=re.search(r'صفح\w*\s*(\d{2,5})',t); 
    if m: PG.setdefault(k,{})[int(f[-7:-4])]=int(m[1])
json.dump({s:{n:{a:c.most_common(3) for a,c in v.items()} for n,v in d.items()} for s,d in P.items()},open('chain.json','w'),indent=0)
if __name__=='__main__':
    c=collections.Counter()
    for k,m in D.items():
        q=P[m['sector']].get(int(m['av'])) if m['av'] else None; sg=q['signed'].most_common(2) if q else []
        c['docs']+=1; c['signed chain']+=bool(sg); c['jort chain']+=bool(q and q['jort']); c['foot date']+=any(a=='d' for a,_ in FT[k]); c['foot no']+=any(a=='n' for a,_ in FT[k]); c['page']+=k in PG
        if q and q['approved'] and q['approved'].most_common(1)[0][0]!=m['approved']: print('approved?',k,m['approved'],q['approved'].most_common(3))
    print(c); 
    for k in list(D)[:400:25]: print(k,D[k]['approved'],FT[k].most_common(4),PG.get(k))
