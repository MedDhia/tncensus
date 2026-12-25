"""write the agreements read in whole issues into transcribed/history/<sector>.txt, ahead of or between those already there"""
import io,contextlib,sys,os
with contextlib.redirect_stdout(io.StringIO()):
    from sen import *
import csv,re,json,datetime
V=json.load(open('vdocs.json')); SG=json.load(open('signed.json')); OFF=json.load(open('pageoff.json')); XL={}
for e in json.load(open('extra.json')): XL[(e['sector'],'x'+e['av'],e['date'],'x'+e['tno'],e['basis'],e['grp'],e['reg'])]=[tuple(l) for l in e['labels']]
ISS={}
for l in open(W+'jort_issues.csv').read().splitlines()+open(W+'cache/jort/issues_live.csv').read().splitlines():
    q=l.split(','); 
    if len(q)>=7 and q[2].isdigit(): ISS[q[6][:-4]]=(int(q[2]),q[3])
PID={'drug_wholesale':'127','private_clinics':'13'}; G0=collections.OrderedDict(); have=set()
for r in csv.DictReader(open(W+'csv/wage_grids.csv')):
    PID.setdefault(r['sector'],r['page_id'])
    have.add((r['sector'],r['avenant'],r['jort_date']))
    k=(r['sector'],r['avenant'],r['effective_date'],r['table_no'],r['pay_basis'],r['staff_group'],r['regime_hours']); G0.setdefault(k,collections.OrderedDict())[(r['category'],r['subcategory'])]=1
MIS={tuple(m) for m in json.load(open('misprints.json'))}; NOLINK=json.load(open('nolink.json')) if os.path.exists('nolink.json') else {}
SK={'banks','construction'}; EXCL=set(V); SKIP=set()   # every grid of 1989-91 leaves out the raises of decrees 81-437 and 82-501
REM={'vfr-1989-022-037':'# grids 3 and 4: article 3 says from 1 January 1989, though grid 4 is headed 1 June 1989',
 'vfr-1990-074-022':'# two grids from 1 June 1990: grid 1 for firms that had applied avenant 1, grid 2 for those that had paid the public-sector raises instead; grids 3 and 4 are for all',
 'vfr-1990-068-017':'# the headings of hourly grids 4 and 6 swap 1991 and 1992; dated by the article: grids 3-4 May 1991, 5-6 May 1992',
 'vfr-1991-020-015':'# for agents recruited from 1 October 1990',
 'vfr-1990-059-025':'# the 1990 kindergarten grids number the rows 1 to 8 only: names taken from the grid of 1989'}
def grid(i,k,x,supp,stat,TM,pdf):
    p=int(x['file'][-8:-5])%300; root=x['root']; lab=list(XL.get(root) or G0[root]); ec=list(S[root]); w=x['F']; n=w.shape[1]; assert len(lab)==len(w),(tid(x),len(lab),w.shape)
    iss=V[k]['issue']
    if n>len(ec):
        ec=list(S[('textile','7','1999-05-01','1','hourly','','')]) if V[k]['sector']=='textile' else [str(j+1) for j in range(n)]; print('more columns',tid(x),n,len(S[root]),ec[:3])
    TM[f'{pdf}|{V[k]["sector"]}|{i}']=tid(x); grp=x.get('group',root[5]); reg=root[6]; grp='two_ovens' if grp=='two_ovens_crew_of_4' and k[1:3]=='fr' else grp; o=OFF.get(iss)
    out=[f"@grid table={i} pdf_page={p}"+(f' jort_page={o+p}' if o is not None else '')+f" basis={root[4]} effective={x['date']}"+(f' regime={reg}' if reg else '')+(f' group={grp}' if grp else '')+(f' supplement={supp}' if supp else '')+(' link=none' if tid(x) in NOLINK else ''),'ocr: all','cols: '+' '.join(ec[:n])]
    sen=[S[root][e] for e in ec[:n] if e in S[root]]
    if (KEEP[tid(x)] or root in STAY) and len(sen)==n and any(q[0] for q in sen): out.append('seniority: '+' | '.join(q[0] or '-' for q in sen)); stat['with seniority']+=1
    y=STAY.get(root)
    if y and len(y)==n: out.append('stay: '+' | '.join(q or '-' for q in y)); stat['with stay']+=1
    for r,(ca,su) in enumerate(lab):
        cs=[]
        for j in range(n):
            v=w[r,j]; hi=lambda q:q>1 and w[r,q]<w[r,q-1]-.0005 and w[r,q]>=w[r,q-2]-.0005 and (w[r,q-1]>w[r,q+1] if q+1<n else w[r,q-1]>1.1*w[r,q])   # the cell before is the one out of line
            dip=(j>0 and v<w[r,j-1]-.0005 and not hi(j)) or (j+1<n and hi(j+1)); fl='~' if x['S'][r,j]=='E' else '*' if dip or (tid(x),r,j) in MIS else ''
            cs.append((f'{v:.4f}' if abs(v*1000-round(v*1000))>.2 else f'{v:.3f}')+fl); stat['cells']+=1; stat['cell '+fl]+=1
        out.append(ca+(';'+su if su else '')+' | '+' '.join(cs))
    stat['grids']+=1; return out+['']
KEEP={}
for f,X in fam.items():
    ok=sorted(x['date'] for x in X if x['sensim']>=.6)
    for x in X: KEEP[tid(x)]=bool(ok) and ok[0]<=x['date']
def split(t):
    """header, then agreement blocks with the comments that precede them"""
    L=t.split('\n'); i=[n for n,l in enumerate(L) if l.startswith('@agreement')]; st=[]
    for q in i:
        while q>0 and L[q-1].startswith('#') and i[0]!=q and q-1>i[0]: q-=1
        st.append(q)
    return L[:st[0]],['\n'.join(L[a:b]).strip('\n') for a,b in zip(st,st[1:]+[len(L)])]
def main(outd,dry=False):
    docs=collections.defaultdict(lambda:collections.defaultdict(list)); stat=collections.Counter(); TM={}
    for f,X in fam.items():
        for x in X: docs[f[0]][x['doc']].append((f,x))
    for s in sorted(docs):
        if s in SK: print('typed already',s,list(docs[s])); continue
        new={}
        for k in docs[s]:
            m=V[k]; av=m['avenant'] or None; no,jd=ISS[m['issue']]; pdf=m['issue']+'.pdf'; sg=SG[k]
            T=sorted(docs[s][k],key=lambda q:(int(q[1]['file'][-8:-5])%300,int(q[1]['file'][-8:-5]),q[1]['ids'][0])); T=[q for q in T if tid(q[1]) not in SKIP]; supp='excluded' if k in EXCL else 'included' if any(x['bl']['supp'] for _,x in T) else ''; print(k,s,len(T),supp)
            assert 0<=(datetime.date.fromisoformat(jd)-datetime.date.fromisoformat(m['approved'])).days<=60 and sg<=m['approved'],(k,sg,m['approved'],jd)
            if s=='textile': new[jd]=('add',[ '\n'.join(grid(2*i,k,x,supp,stat,TM,pdf)).rstrip('\n') for i,x in enumerate([x for f,x in T if f[2]=='monthly'],1)]); continue
            if (s,str(av or ''),jd) in have: print('typed already',s,k,av,jd); continue
            b=[f"@agreement sector={s} page_id={PID[s]} pdf={pdf} instrument={'avenant' if av else 'convention'}"+(f' avenant={av}' if av else '')+f" signed={sg} approved={m['approved']} jort_no={no} jort_date={jd} lang={m['lang']}"]+([REM[k]] if k in REM else [])+['']
            for i,(f,x) in enumerate(T,1): b+=grid(i,k,x,supp,stat,TM,pdf)
            stat['docs']+=1; new[jd]=('new','\n'.join(b).strip('\n'))
        p=W+f'transcribed/history/{s}.txt'
        if os.path.exists(p): head,bl=split(open(p).read())
        else: head,bl=[HEAD0.format(s=s)],[]
        if head and 'whole issues' not in '\n'.join(head) and s!='textile':
            while head and not head[-1].strip(): head.pop()
            head+=[NOTE,'']
        d=lambda b:re.search(r'jort_date=(\S+)',b)[1]
        for jd,(kind,b) in new.items():
            if kind=='new': bl.append(b)
            else:
                i=next(i for i,q in enumerate(bl) if d(q)==jd); q=bl[i]
                if 'basis=monthly' not in q: bl[i]=q+'\n\n# monthly grids (tables 2, 4, 6): machine-read, see ocr/README.md\n'+'\n\n'.join(b)
        bl.sort(key=d); open(outd+s+'.txt','w').write('\n'.join(head).rstrip('\n')+'\n\n'+'\n\n'.join(bl)+'\n')
    json.dump(TM,open('tidmap2.json','w')); print(stat)
HEAD0="""# {s}: wage grids of the earlier agreements, machine-read (ocr: all) from the JORT. See ocr/README.md."""
NOTE="""# Agreements whose pdf= is a whole issue (ar_/fr_<year>_<issue>.pdf) were read in the whole issues of the gazette, the same way; tables whose structure
# no later grid has were given labels typed from the scan."""
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else W+'transcribed/history/')
