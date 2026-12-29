"""write transcribed/history/<sector>.txt from the settled readings"""
import io,contextlib,sys,os
with contextlib.redirect_stdout(io.StringIO()):
    from sen import *          # D,fam,S,tid ; sets x['sensim']
import meta3,csv,re,json,datetime
OUTD=sys.argv[1] if len(sys.argv)>1 else W+'transcribed/history/'
IDX={r['key']:r for r in csv.DictReader(open(W+'csv/jort_text_index.csv'))}
Ch=json.load(open('chain.json')); M=meta3.build()
AV={'ar-2011-0022':3,'ar-2006-0009':7,'ar-1999-1002':0,'ar-2000-1002':0,'ar-2002-1007':0,'ar-2013-0042':0,'ar-2014-0002':0}
SKIP={'ar-2014-0022','ar-2022-0034'}
PID={}; G0=collections.OrderedDict(); have=set()
for r in csv.DictReader(open(W+'csv/wage_grids.csv')):
    if not re.match(r'ar-\d{4}-\d+\.pdf',r['pdf_file']): PID.setdefault(r['sector'],r['page_id']); have.add((r['sector'],r['avenant'],r['jort_date']))
    k=(r['sector'],r['avenant'],r['effective_date'],r['table_no'],r['pay_basis'],r['staff_group'],r['regime_hours']); G0.setdefault(k,collections.OrderedDict())[(r['category'],r['subcategory'])]=1
MIS=json.load(open('misprints.json')) if os.path.exists('misprints.json') else []
MIS={tuple(m) for m in MIS}|{('ar-2013-0033_003:0',3,4)}|{('ar-2017-0039_007:0',16,5)}; NOLINK=json.load(open('nolink.json')) if os.path.exists('nolink.json') else {}
def okd(d,ap):
    try: return 0<=(datetime.date.fromisoformat(ap)-datetime.date.fromisoformat(d)).days<=400
    except ValueError: return False
def main():
    # seniority: kept when a table of the family confirms it in a document before and after (or in this one)
    keep={}
    for f,X in fam.items():
        ok=sorted(x['date'] for x in X if x['sensim']>=.6)
        for x in X: keep[tid(x)]=bool(ok) and ok[0]<=x['date']
    docs=collections.defaultdict(lambda:collections.defaultdict(list))
    for f,X in fam.items():
        for x in X:
            if x['doc'] not in SKIP: docs[f[0]][x['doc']].append((f,x))
    stat=collections.Counter(); log=[]; TM={}
    for s in sorted(docs):
        if s in('banks','construction','textile'): log.append(('typed already',s,list(docs[s]))); continue
        out=[HEAD.format(s=s)]
        for k in sorted(docs[s],key=lambda k:(M[k]['jd'],k)):
            m=M[k]; t=IDX[k]['title']; a=re.search(r'التعديلي\s*عـ*دد\s*(\d+)',t); av=AV.get(k,int(m['av']) if m['av'] else int(a[1]) if a else None)
            ap=m['approved'] or {'ar-2011-0022':'2011-10-14'}[k]
            c=Ch.get(s,{}).get(str(av),{}); sg=[d for d,n in c.get('signed',[]) if d!='None']; own=meta3.D[k]['signed']
            sg=[d for d in sg+([own] if own else []) if okd(d,ap)]
            if (s,str(av) if av else '',m['jd']) in have: log.append(('typed already',s,k,av,m['jd'])); continue
            out.append(f"@agreement sector={s} page_id={PID[s]} pdf={k}.pdf instrument={'avenant' if av else 'convention'}"+(f' avenant={av}' if av else '')+(f' signed={sg[0]}' if sg else '')+f" approved={ap} jort_no={m['no']} jort_date={m['jd']} lang=ar\n")
            stat['docs']+=1; stat['signed']+=bool(sg)
            supp=any(x['bl']['supp'] for _,x in docs[s][k])
            pg=pages.get(k)
            for i,(f,x) in enumerate(sorted(docs[s][k],key=lambda q:(q[1]['file'],q[1]['ids'][0])),1):
                p=int(x['file'][-8:-5]); root=x['root']; lab=list(G0[root]); ec=list(S[root]); w=x['F']; n=w.shape[1]
                assert len(lab)==len(w),(tid(x),len(lab),w.shape)
                extra=''
                if n>len(ec): log.append(('more columns',tid(x),n,len(ec))); ec=[str(j+1) for j in range(n)]
                grp=x.get('group',root[5]); reg=root[6]
                if k=='ar-2002-1027': reg={'2002-07-01':'48','2002-12-13':'46','2003-07-01':'44','2004-07-01':'42'}[x['date']]
                TM[f'{k}.pdf|{i}']=tid(x)
                h=f"@grid table={i} pdf_page={p}"+(f' jort_page={pg+p}' if pg is not None else '')+f" basis={root[4]} effective={x['date']}"+(f' regime={reg}' if reg else '')+(f' group={grp}' if grp else '')+(' supplement=included' if supp else '')+(' link=none' if tid(x) in NOLINK else '')
                out+=[h,'text: all' if x['text'] else 'ocr: all','cols: '+' '.join(ec[:n])]
                sen=[S[root][e] for e in ec[:n] if e in S[root]]
                if keep[tid(x)] and len(sen)==n and any(q[0] for q in sen): out.append('seniority: '+' | '.join(q[0] or '-' for q in sen)); stat['with seniority']+=1
                for r,(ca,su) in enumerate(lab):
                    cs=[]
                    for j in range(n):
                        v=w[r,j]; dip=j>0 and v<w[r,j-1]-.0005
                        fl='~' if x['S'][r,j]=='E' else '*' if dip or (tid(x),r,j) in MIS else ''
                        cs.append(f'{v:.3f}{fl}'); stat['cells']+=1; stat['cell '+fl]+=1
                    out.append(ca+(';'+su if su else '')+' | '+' '.join(cs))
                out.append(''); stat['grids']+=1
        open(OUTD+s+'.txt','w').write('\n'.join(out).rstrip()+'\n')
    json.dump(TM,open('tidmap.json','w')); print(stat); [print(l) for l in log]
HEAD="""# {s}: wage grids of the earlier agreements, read from the texts of the JORT (Arabic edition, 1999-2025) downloaded by index_jort_texts.py.
# Machine-read (ocr: all): two independent readers; where they differed, the same cell in the agreements before and after decided, then the eye.
# Row labels, echelon numbers, staff group and seniority are those of the typed grid with the same structure, not re-typed from each scan;
# seniority is given only where the printed row was recognised. Tables are numbered in print order. See ocr/README.md.
"""
# printed page number = pdf page + offset, by majority
from chain import PG
pages={}
for k,q in PG.items():
    c=collections.Counter(b-a for a,b in q.items()); o,n=c.most_common(1)[0]
    if n>=2: pages[k]=o
if __name__=='__main__': main(); print('page offsets',len(pages))
