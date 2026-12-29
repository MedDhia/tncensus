"""write the agreements of 1974-87 into transcribed/history/<sector>.txt, before the first section already there.
1974-77 conventions: typed.py (img: all). 1983-87: res3.pkl (ocr: all). Row labels: the 1988/89 grid with the same rows (fam.py)."""
import sys,os,re,pickle,subprocess; sys.path.insert(0,'o74')
from typed import T,PE,fmt
import fam
W='/home/user/tncensus/data-raw/wages/'; H=W+'transcribed/history/'
base=lambda s:subprocess.run(['git','-C',W,'show',f'HEAD:data-raw/wages/transcribed/history/{s}.txt'],capture_output=True,text=True,check=True).stdout
RES=pickle.load(open('o74/res3.pkl','rb')); PID={}
JP={l.split()[0]:None for l in open('o74/pages.txt')}
for l in '''1983_032 12 1136
1983_033 10 1162
1983_034 7 1195
1983_035 13 1225
1983_036 13 1257
1983_037 8 1296
1983_038 22 1346
1983_039 14 1394
1983_040 18 1438
1983_041 44 1508
1983_042 10 1546
1983_043 17 1585
1983_044 19 1631
1983_057 25 2253
1983_058 23 2299
1983_059 30 2358
1983_074 31 2947
1984_008 19 211
1984_014 28 476
1985_022 21 417
1985_034 21 661
1985_069 28 1312
1987_057 27 999
1987_062 24 1088'''.split('\n'): a,p,j=l.split(); JP[a]=int(j)-int(p)
import tempfile
tmp=tempfile.mkdtemp()
def templates(s):
    p=f'{tmp}/{s}.txt'; open(p,'w').write(base(s)); return [g for g in fam.grids(p) if g['jd']<'1992']
TPL={}
def tpl(s,basis,n,m=None,grp=None):
    if s not in TPL: TPL[s]=templates(s)
    c=[g for g in TPL[s] if g['basis']==basis and len(g['lab'])==n and (grp is None or g['grp']==grp)]
    d=[g for g in c if m and len(g['cols'].split())==m] or c
    if not d: raise SystemExit(f'no template {s} {basis} {n} {m}')
    return min(d,key=lambda g:g['eff'])
def head(s,**a):
    x=base(s); pid=re.search(r'page_id=(\d+)',x)[1]
    return f"@agreement sector={s} page_id={pid} pdf={a['pdf']}.pdf instrument={a['inst']}"+(f" avenant={a['av']}" if a.get('av') else '')+f" signed={a['signed']}"+(f" approved={a['approved']}" if a.get('approved') else '')+f" jort_no={a['no']} jort_date={a['date']} lang=fr"
def typed_section(s,t):
    out=[head(s,inst='convention',**{k:t.get(k) for k in ('pdf','signed','approved','no','date')}),'']
    if t.get('com'): out.append(t['com'])
    n=0
    for g in t['grids']:
        n+=1; m=len(g['rows'][0].v); tp=None
        if 'lab' in g: lab=g['lab']
        elif 'drop' in g: tp=tpl(s,g['basis'],22,m); lab=[l for i,l in enumerate(tp['lab']) if i!=g['drop']]
        else: tp=tpl(s,g['basis'],len(g['rows']),m,g.get('group') if s=='paint' else None); lab=tp['lab']
        cols=g.get('cols') or (tp['cols'] if tp and len(tp['cols'].split())==m else ' '.join(map(str,range(1,m+1))))
        dec=g.get('dec'); cells=[r.cells('m' if g['basis']=='monthly' else 'h') for r in g['rows']]
        dev=[f"{l} ({cols.split()[j-1]}) {fmt(r.v[j-1],'m' if g['basis']=='monthly' else 'h')}" for l,r in zip(lab,g['rows']) for j in sorted(r.o) if r.v[j-1] is not None and str(fmt(r.v[j-1],'m' if g['basis']=='monthly' else 'h'))+'*'!=r.cells('m' if g['basis']=='monthly' else 'h')[j-1]]
        if dev: out.append('# Printed as given and marked *; the even steps of the row would give: '+'; '.join(dev)+'.')
        # several grids of one table are split at the echelon where the page changes
        parts=[(None,g['page'],g['jp'],0,m)]
        if 'split' in g: k,p2,j2=g['split']; parts=[('a',g['page'],g['jp'],0,k),('b',p2,j2,k,m)]
        for pt,p,j,a,b in parts:
            out.append(f"@grid table={n} pdf_page={p} jort_page={j}"+(f' part={pt}' if pt else '')+f" basis={g['basis']} effective={g['eff']}"+(f" regime={g['regime']}" if 'regime' in g else '')+(f" group={g['group']}" if 'group' in g else '')+('' if g['basis']=='monthly' else ' printed=millimes_decimals' if dec else ' printed=millimes'))
            out+=['img: all','cols: '+' '.join(cols.split()[a:b])]
            for k in ('seniority','stay'):
                if k in g:
                    v=[x.strip() for x in (g[k].split('|') if k=='seniority' else g[k].split())]; assert len(v)==m,(s,k,len(v),m)
                    out.append(f"{k}: "+' | '.join(v[a:b]))
            assert len(lab)==len(cells),(s,len(lab),len(cells))
            out+=[l+' | '+' '.join(c[a:b]) for l,c in zip(lab,cells)]; out.append('')
    return '\n'.join(out).rstrip('\n')
def cell(v,s,mon):
    if v=='?' or v=='-': return v
    x=f'{v/1000:.3f}' if mon or abs(v-round(v))<1e-6 else f'{v:g}'
    return x+('*' if s=='*' else '~' if s in 'DMlE?' else '')
def T2(key,ti,basis,sel=None): # rows of a table
    V,S=RES[('fr_'+key,ti)][:2]; ix=range(len(V)) if sel is None else sel
    return [[cell(v,s,basis=='monthly') for v,s in zip(V[i],S[i])] for i in ix]
def join(a,b): return [x+y for x,y in zip(a,b)]
m,h='monthly','hourly'
A83=dict(inst='avenant',av=1,signed='1983-03-08',approved='1983-04-14')
def sec83(s,pdf,date,grids,eff='1983-01-01',com=None,**k):
    a=dict(A83); a.update(k); a.update(pdf='fr_'+pdf,no=int(pdf[5:]),date=date)
    out=[head(s,**a),'']
    if com: out.append(com)
    for n,g in enumerate(grids,1):
        page,basis,rows=g[:3]; o=g[3] if len(g)>3 else {}
        M=len(rows[0]); assert all(len(r)==M for r in rows),(s,n)
        if isinstance(rows,list) and rows and hasattr(rows[0],'cells'): raise SystemExit
        tp=None if 'lab' in o else tpl(s if s!='textile' else s,basis,len(rows),M,o.get('tg'))
        lab=o.get('lab') or tp['lab']; reg=o.get('regime',tp['reg'] if tp else ''); grp=o.get('group',tp['grp'] if tp else '')
        cols=o.get('cols') or (tp['cols'] if tp and len(tp['cols'].split())==M else ' '.join(map(str,range(1,M+1))))
        out.append(f"@grid table={n} pdf_page={page} jort_page={JP[pdf]+page} basis={basis} effective={eff}"+(f' regime={reg}' if reg else '')+(f' group={grp}' if grp else '')+' supplement=excluded'+(' printed=millimes_decimals' if o.get('dec') else '')+(' printed=millimes' if o.get('mil') else ''))
        out+=[('img' if o.get('img') else 'ocr')+': all','cols: '+cols]
        for kk in ('seniority','stay'):
            if kk in o: out.append(f'{kk}: '+o[kk])
        out+=[l+' | '+' '.join(r) for l,r in zip(lab,rows)]; out.append('')
    return '\n'.join(out).rstrip('\n')
S={}
def add(s,x): S.setdefault(s,[]).append(x)
for s,t in T.items(): add(s,typed_section(s,t))
ev=lambda n,a,st=2: list(range(a,n,st))
add('pharmacies',sec83('pharmacies','1983_032','1983-04-26',[(12,m,T2('1983_032_012',0,m))]))
add('petroleum_distribution',sec83('petroleum_distribution','1983_033','1983-04-29',[(10,m,T2('1983_033_010',0,m))]))
add('dairy',sec83('dairy','1983_033','1983-04-29',[(13,h,T2('1983_033_013',0,h)),(14,m,T2('1983_033_014',0,m)),(15,m,T2('1983_033_015',0,m))]))
b=[0,2]; add('building_materials_trade',sec83('building_materials_trade','1983_033','1983-04-29',[(18,h,T2('1983_033_018',0,h,b)),(18,m,T2('1983_033_018',0,m,[1,3]+list(range(4,22))))],signed='1983-03-16'))
hr=ev(20,1); add('mechanics_fuel_stations',sec83('mechanics_fuel_stations','1983_034','1983-05-03',[(7,m,T2('1983_034_007',0,m,ev(20,0)+list(range(20,26)))),(7,h,T2('1983_034_007',0,h,hr))],com='# One table, monthly and hourly rows alternating; entered as two grids. The avenant is not in the list of the sector page.'))
add('cleaning_products',sec83('cleaning_products','1983_035','1983-05-06',[(13,h,T2('1983_035_013',0,h)),(13,m,T2('1983_035_013',1,m))]))
add('cinemas',sec83('cinemas','1983_035','1983-05-06',[(15,m,T2('1983_035_015',0,m))]))
add('soap_oil_refining',sec83('soap_oil_refining','1983_036','1983-05-13',[(13,h,T2('1983_036_013',0,h,range(6))),(13,m,T2('1983_036_013',0,m,range(6,13)))]))
add('wood_furniture',sec83('wood_furniture','1983_036','1983-05-13',[(17,m,T2('1983_036_017',0,m)),(18,h,T2('1983_036_018',0,h))],com='# The convention of 1977 (JORT 65 of 17 October 1977) prints no grid, so the series starts here.'))
add('confectionery',sec83('confectionery','1983_037','1983-05-17',[(8,h,T2('1983_037_008',0,h)),(8,m,T2('1983_037_008',1,m))]))
add('pasta_couscous',sec83('pasta_couscous','1983_037','1983-05-17',[(10,h,T2('1983_037_010',0,h)),(10,m,T2('1983_037_010',1,m))]))
add('food_canning',sec83('food_canning','1983_037','1983-05-17',[(12,h,T2('1983_037_012',0,h)),(12,m,T2('1983_037_012',1,m))]))
add('paint',sec83('paint','1983_038','1983-05-20',[(22,m,T2('1983_038_022',0,m)),(23,h,T2('1983_038_023',0,h,ev(12,0))),(23,m,T2('1983_038_023',0,m,ev(12,1)))]))
add('printing_paper',sec83('printing_paper','1983_038','1983-05-20',[(27,m,T2('1983_038_027',0,m)),(28,h,T2('1983_038_028',0,h,range(9))),(28,m,T2('1983_038_028',0,m,range(9,12)),dict(lab=['IV;1','IV;2','IV;3'],group='execution'))]))
add('toiletries_perfumery',sec83('toiletries_perfumery','1983_038','1983-05-20',[(31,m,T2('1983_038_031',0,m)),(32,m,T2('1983_038_032',0,m))],signed='1983-03-16',com='# Category 1 of the production staff has a single echelon, 58.091 dinars a month, not entered in the grid.'))
E39=ev(20,4)
def tl(s,basis,n,k): # k-th template of that shape
    if s not in TPL: TPL[s]=templates(s)
    c=[g for g in TPL[s] if g['basis']==basis and len(g['lab'])==n]; e=min(g['eff'] for g in c); return [g for g in c if g['eff']==e][k]['lab']
add('salt_works',sec83('salt_works','1983_039','1983-05-24',[(14,m,T2('1983_039_014',0,m),dict(lab=tl('salt_works',m,4,1))),(14,m,T2('1983_039_014',1,m),dict(lab=tl('salt_works',m,4,2))),(15,m,T2('1983_039_015',0,m,range(4)),dict(lab=tl('salt_works',m,4,0))),(15,m,T2('1983_039_015',0,m,E39)),(15,h,T2('1983_039_015',0,h,ev(20,5)))]))
add('coffee_roasting',sec83('coffee_roasting','1983_039','1983-05-24',[(19,h,T2('1983_039_019',0,h))]))
add('explosives',sec83('explosives','1983_040','1983-05-27',[(18,m,T2('1983_040_018',0,m))],approved=None))
add('alcoholic_beverages',sec83('alcoholic_beverages','1983_040','1983-05-27',[(20,h,T2('1983_040_020',0,h)),(20,m,T2('1983_040_020',1,m))],approved=None,com='# The convention (signed 29 April 1975, approved 19 June 1975) is missing: this avenant says it is in JORT 58 of 2 December 1975, a later one\n# in JORT 58 of 2 September 1975; it is not in that issue, in French or in Arabic, nor in the other French issues searched (45-64, 80, 87 of 1975).'))
add('building_materials_industry',sec83('building_materials_industry','1983_040','1983-05-27',[(26,h,T2('1983_040_026',0,h)),(27,m,T2('1983_040_027',0,m))],approved='1983-04-28'))
add('dyeing_laundries',sec83('dyeing_laundries','1983_041','1983-06-03',[(44,h,T2('1983_041_044',0,h)),(44,m,T2('1983_041_044',1,m))],approved='1983-04-28'))
lh=join(T2('1983_041_046',0,h),T2('1983_041_047',0,h)); p47=T2('1983_041_047',1,m)
lm=join(join(T2('1983_041_046',1,m),p47[:14]),join(T2('1983_041_046',2,m),p47[14:22]+T2('1983_041_047',2,m)[:1]+p47[22:]+T2('1983_041_047',2,m)[1:]))
add('leather',sec83('leather','1983_041','1983-06-03',[(46,h,lh),(46,m,lm)],signed='1983-03-16',approved='1983-04-28',com='# Both tables run over the facing pages 46 and 47; the page given is the first.'))
add('foundry_mechanical',sec83('foundry_mechanical','1983_042','1983-06-07',[(10,m,T2('1983_042_010',0,m)),(11,h,T2('1983_042_011',0,h))],signed='1983-04-13',approved='1983-04-28'))
add('metal_construction',sec83('metal_construction','1983_042','1983-06-07',[(13,m,T2('1983_042_013',0,m)),(14,h,T2('1983_042_014',0,h))],signed='1983-04-13',approved='1983-04-28'))
add('soft_drinks',sec83('soft_drinks','1983_043','1983-06-10',[(17,h,T2('1983_043_017',0,h)),(17,m,T2('1983_043_017',1,m))],approved='1983-04-28'))
add('cafes_restaurants',sec83('cafes_restaurants','1983_043','1983-06-10',[(22,m,T2('1983_043_022',0,m))],signed='1983-03-16',approved='1983-04-28'))
add('wholesale_retail_trade',sec83('wholesale_retail_trade','1983_044','1983-06-14',[(19,m,T2('1983_044_019',0,m)),(20,m,T2('1983_044_020',0,m))],signed='1983-03-16',approved='1983-04-28'))
AR=dict(inst='arbitration',signed='1983-06-27',approved='1983-06-27'); ac='# Arbitration ruling (sentence arbitrale) of 27 June 1983 for textile, clothing and footwear; the sector page lists it as avenant 1.'
add('knitwear_clothing',sec83('knitwear_clothing','1983_057','1983-09-02',[(26,h,T2('1983_057_026',0,h)),(27,m,T2('1983_057_027',0,m))],com=ac,**AR))
f1=T2('1983_057_028',0,h); f2=T2('1983_057_029',0,m)
add('footwear',sec83('footwear','1983_057','1983-09-02',[(28,h,join(f1[:6],f1[6:])),(29,m,join(f2[:16],f2[16:]))],com=ac,**AR))
add('hotels',sec83('hotels','1983_058','1983-09-09',[(23,m,T2('1983_058_023',0,m))],signed='1983-04-13',approved='1983-08-12',com='# Avenant 2 (JORT 35 of 1985) changes no wage.'))
add('plastics',sec83('plastics','1983_059','1983-09-16',[(30,h,T2('1983_059_030',0,h)),(30,m,T2('1983_059_030',1,m))],signed='1983-04-13',approved='1983-08-23'))
add('insurance',sec83('insurance','1983_074','1983-11-18',[(31,m,T2('1983_074_031',0,m))],inst='convention',av=None,signed='1982-11-10',approved='1983-08-23'))
add('flour_mills',sec83('flour_mills','1984_008','1984-02-03',[(19,m,T2('1984_008_019',0,m)),(20,h,[[f'{v:g}'+('~' if s in 'DMlE' else '') for v,s in zip(*q)] for q in zip(*RES[('fr_1984_008_020',0)][:2])],dict(dec=1))],signed='1983-12-02',approved='1983-12-21'))
V0=RES[('fr_1984_014_028',0)]
add('vehicle_dealers',sec83('vehicle_dealers','1984_014','1984-02-28',[(28,m,T2('1984_014_028',0,m,ev(20,0)+[20])+T2('1984_014_028',1,m),dict(img=1)),(28,h,T2('1984_014_028',0,h,ev(20,1)),dict(img=1))],inst='convention',av=None,signed='1983-12-02',approved='1983-12-21',com='# One table, monthly and hourly rows alternating; entered as two grids. Heavy print: the readers agreed on 60 % of the cells, so the table was read by\n# eye; ~ marks the cells where only the even steps settle a digit. The convention is not in the list of the sector page.'))
add('vehicle_rental',sec83('vehicle_rental','1985_022','1985-03-19',[(21,m,T2('1985_022_021',0,m))],eff='1984-01-01',inst='convention',av=None,signed='1984-11-17',approved='1985-02-18'))
add('drug_wholesale',sec83('drug_wholesale','1985_034','1985-04-30',[(21,m,T2('1985_034_021',0,m))],inst='convention',av=None,signed='1984-11-15',approved='1985-02-05'))
add('glass_mirrors',sec83('glass_mirrors','1985_069','1985-10-04',[(28,m,T2('1985_069_028',0,m)),(29,h,T2('1985_069_029',0,h))],eff='1984-01-01',inst='convention',av=None,signed='1985-07-16',approved='1985-09-07',com='# The monthly wages are for a week of 40 hours.'))
pt=[[r.cells('m') for r in x[1]] for x in PE]; ek=dict(img=1,seniority='2 | 4 | 6 | 8 | 10 | 13 | 16 | 19 | 22 | 25 | 28',stay='2 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 3')
add('private_education',sec83('private_education','1987_057','1987-08-21',[(27,m,pt[0],dict(ek,tg='')),(27,m,pt[1],dict(ek,lab=PE[1][2])),(28,m,T2('1987_057_028',0,m)),(28,m,T2('1987_057_028',1,m),dict(tg='primary_teachers')),(29,m,T2('1987_057_029',0,m))],eff='1985-01-01',inst='convention',av=None,signed='1987-03-25',approved='1987-05-05'))
add('agricultural_equipment_dealers',sec83('agricultural_equipment_dealers','1987_062','1987-09-08',[(24,m,T2('1987_062_024',0,m))],eff='1987-04-30',inst='convention',av=None,signed='1987-04-30',approved='1987-05-05',com='# In force from the day of signature.'))
press='# Avenant 1 (JORT 58 of 6-9 September 1983) prints no grid: article 55 adds 10 dinars a month to every wage.'
bak='# Avenant 1 (2 December 1983, JORT 8 of 31 January - 3 February 1984) prints no grid: it gives a flat 26.199 dinars a month.'
NOTE={'press':press,'bakeries':bak}
GEN='# Agreements of 1974-1987 (French whole issues). The conventions of 1974-1977 (img: all) were typed by eye and compared with the machine reading;\n# those of 1983-1987 (ocr: all) were machine-read, and the cells where the readers differed or a row was uneven were read by eye.\n# Row labels are those of the later grids where the rows are the same.'
NOLINK=set(tuple(l.split()) for l in open('o74/nolink.txt')) if os.path.exists('o74/nolink.txt') else set()
for s,x in S.items():
    t=base(s); i=t.index('\n@agreement')+1; hd=t[:i].rstrip('\n'); 
    k=re.search(r'\n(?=(#[^\n]*\n)*@agreement )',t)
    # comments that belong to the first agreement stay with the header
    new=hd+'\n'+GEN+('\n'+NOTE[s] if s in NOTE else '')+'\n\n'+'\n\n'.join(x)+'\n\n'+t[i:]
    new=new.replace('160.240 183.698 167.156*','160.240 183.698* 167.156')
    L=new.split('\n'); 
    for q,l in enumerate(L):
        if l.startswith('@grid') and 'link=none' not in l:
            key=(s,re.search(r'table=(\S+)',l)[1],re.search(r'effective=(\S+)',l)[1])
            if key in NOLINK: L[q]=l+' link=none'
    open(H+s+'.txt','w').write('\n'.join(L))
# textile: the monthly grid of 1983 goes into the section already there
t=base('textile'); a=t.index('\n@agreement sector=textile page_id=18 pdf=fr_1989_021'); lab=['1;أ','1;ب']+[str(i) for i in range(2,18)]
r=T2('1983_057_025',0,m)
bl='# Monthly grid (table 2): machine-read, see ocr/README.md\n@grid table=2 pdf_page=25 jort_page=2253 basis=monthly effective=1983-01-01 supplement=excluded\nocr: all\ncols: التربص '+' '.join(map(str,range(1,17)))+'\n'+'\n'.join(l+' | '+' '.join(c) for l,c in zip(lab,r))+'\n'
open(H+'textile.txt','w').write(t[:a].rstrip('\n')+'\n\n'+bl+t[a:])
