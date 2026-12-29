from match import *
from asm2 import MAP
H=[r for r in csv.DictReader(open(W+'csv/agreement_history.csv'))]; SP={r['page_id']:r['sector'] for r in csv.DictReader(open(W+'csv/jort_agreements.csv'))}
M='|'.join(J.MONTHS)
def dates(t): return [f"{y}-{J.MONTHS[a]:02d}-{int(d) if d.isdigit() else 1:02d}" for d,a,y in re.findall(r'(\d{1,2}|1er|غرة|اول)\s*('+M+r')\s*,?\s*((?:19|20)\d\d)',t)]
def meta(k):
    r=IDX[k]; mp=MAP.get(k) or [r['sector'],r['avenant'],r['approved']]; s=mp[0]
    T=[J.plain(open(f).read()) for f in sorted(glob.glob(f'txt/{k}_00[1-3].txt'))]; t=' '.join(T)
    hist=[h for h in H if SP.get(h['page_id'])==s]
    # signature: approval article names the avenant and its date
    m=re.search(r'تمت المصادقه على (?:الملحق|الاتفاقيه).{0,260}?الممض[يى]\S*\s*(?:بتاريخ|في)?\s*(.{0,30})',re.sub(r'\s+',' ',t).replace('ة','ه')); sg=dates(m[1])[:1] if m else []
    av=mp[1]; m2=re.search(r'تمت المصادقه على الملحق التعديلي\s*(?:عدد)?\s*(\d+)',re.sub(r'\s+',' ',t).replace('ة','ه')); av2=int(m2[1]) if m2 else None
    h=[x for x in hist if x['avenant'] and av and int(x['avenant'])==int(av)] or [x for x in hist if x['approved'] and mp[2] and x['approved']==mp[2]]
    return dict(key=k,sector=s,av=av,av2=av2,approved=mp[2],signed=sg[0] if sg else None,h=h[0] if h else None,year=r['year'])
if __name__=='__main__':
    from final import load
    D=load(); C=collections.Counter(); out={}
    for (s,k) in sorted(D):
        m=meta(k); out[k]=m; h=m['h']; C['docs']+=1; C['signed read']+=bool(m['signed']); C['av read']+=bool(m['av2']); C['in list']+=bool(h)
        if h:
            C['approved=']+=h['approved']==m['approved']; C['signed=']+=h['signed']==m['signed']
        f=[]
        if m['av2'] and m['av'] and int(m['av'])!=m['av2']: f.append('AV')
        if not m['av']: f.append('noav')
        if h and h['approved']!=m['approved']: f.append(f"app {h['approved']}")
        if h and m['signed'] and h['signed']!=m['signed']: f.append(f"sig {h['signed']}")
        if not m['signed']: f.append('nosig')
        if not h: f.append('nolist')
        if f: print(k,s,m['av'],m['av2'],m['approved'],m['signed'],'|',*f)
    print(C); json.dump(out,open('docmeta.json','w'),ensure_ascii=False)
