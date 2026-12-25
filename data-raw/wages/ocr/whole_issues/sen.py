import pickle,csv,collections,difflib,re,json,glob,os
W='/home/user/tncensus/data-raw/wages/'
D,fam=pickle.load(open('values.pkl','rb'))
from final import tid
S=collections.OrderedDict()
for r in csv.DictReader(open(W+'csv/wage_grids.csv')):
    k=(r['sector'],r['avenant'],r['effective_date'],r['table_no'],r['pay_basis'],r['staff_group'],r['regime_hours']); S.setdefault(k,collections.OrderedDict())[r['echelon']]=(r['seniority_printed'],r['years_in_echelon_printed'])
STAY={}
for e in json.load(open('extra.json')):
    k=(e['sector'],'x'+e['av'],e['date'],'x'+e['tno'],e['basis'],e['grp'],e['reg']); sn=e['sen'] or ['']*len(e['ech']); S[k]=collections.OrderedDict((c,(q,'')) for c,q in zip(e['ech'],sn)); STAY[k]=e['yrs']
def toks(l): return re.findall(r'\d+',l)
def sim(a,b): return max(difflib.SequenceMatcher(None,a,b,autojunk=False).ratio(),difflib.SequenceMatcher(None,a,b[::-1],autojunk=False).ratio())
R=collections.defaultdict(list)
for f,X in fam.items():
    for x in X:
        s=S[x['root']]; sen=[v[0] for v in s.values()][:x['F'].shape[1]]; a=toks(' '.join(sen))
        key=os.path.basename(x['file'])[:-5]
        t=(x['bl']['text'] or '')
        ls=[toks(l) for l in t.split('\n')]; ls=[l for l in ls if len(l)>=.6*len(a)]
        ech=[str(i+1) for i in range(len(sen))]
        best=max([(sim(a,l),l) for l in ls if sim(ech,l)<.75 or a==ech] or [(0,[])],key=lambda q:q[0])
        x['sensim']=best[0]; R[f].append((x['date'],round(best[0],2),best[1] if best[0]<.8 else ''))
c=collections.Counter(); 
for f,v in R.items():
    b=[q[1] for q in v]; c['tables']+=len(b); c['sen ok']+=sum(q>=.8 for q in b); c['none']+=sum(q==0 for q in b)
    c['fam']+=1; c['fam with ok']+=any(q>=.8 for q in b)
print(c)
for f,v in list(R.items())[:200]:
    s=S[[x for x in fam[f]][0]['root']]; b=[q for q in v if 0.45<q[1]<.8]
    if len(b)>=2: print(f,[a[0] for a in s.values()],b[:3])
