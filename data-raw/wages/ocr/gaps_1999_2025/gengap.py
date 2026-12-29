"""insert the tables of the 1999-2025 gap round (gap/settled.pkl) into transcribed/history/<sector>.txt: existing sections get the
missing grids, tables renumbered in print order; agreements not there yet become new sections"""
import sys,subprocess,re,pickle,collections; sys.path[:0]=['../gap','../ocr']
from gm import *
from plan import raw
W='/home/user/tncensus/data-raw/wages/'; H=W+'transcribed/history/'
base=lambda s:subprocess.run(['git','-C',W,'show',f'HEAD:data-raw/wages/transcribed/history/{s}.txt'],capture_output=True,text=True,check=True).stdout
P=pickle.load(open('../gap/settled.pkl','rb')); G=known(); RAW=collections.defaultdict(list)
for t in raw(): RAW[t['key'],t['page']].append((t['ti'],t['basis'][0],t['V']))
# avenant, signed, approved, jort_no, jort_date, printed page of the pdf's first page minus 1
M={'ar-2002-1005':(7,'2002-11-14','2002-11-25',101,'2002-12-13',3457),'ar-2002-1016':(7,'2002-11-14','2002-11-25',101,'2002-12-13',3343),
'ar-2002-1025':(6,'2002-11-14','2002-11-25',100,'2002-12-10',3254),'ar-2002-1044':(6,'2002-11-14','2002-11-25',98,'2002-12-03',3064),
'ar-2003-1002':(1,'2003-01-17','2003-01-24',9,'2003-01-31',350),'ar-2006-0002':(7,'2006-04-07','2006-05-03',37,'2006-05-09',1716),
'ar-2006-0004':(2,'2006-04-07','2006-05-03',37,'2006-05-09',1723),'ar-2006-0037':(8,'2005-12-29','2006-01-17',7,'2006-01-24',425),
'ar-2009-0002':(3,'2009-08-21','2009-09-04',73,'2009-09-11',3236),'ar-2009-0017':(8,'2009-05-06','2009-05-12',39,'2009-05-15',1720),
'ar-2009-0032':(9,'2009-01-28','2009-02-17',16,'2009-02-24',877),'ar-2009-0037':(9,'2009-01-28','2009-02-17',16,'2009-02-24',809),
'ar-2009-0039':(9,'2009-01-28','2009-02-17',16,'2009-02-24',804),'ar-2011-0023':(4,'2011-09-28','2011-10-14',80,'2011-10-21',2342),
'ar-2011-0030':(10,'2011-09-23','2011-10-11',78,'2011-10-14',2217),'ar-2012-0009':(9,'2012-02-21','2012-03-21',23,'2012-03-23',799),
'ar-2013-0004':(11,'2013-04-05','2013-04-26',36,'2013-05-03',1609),'ar-2014-0006':(12,'2014-11-07','2014-11-17',96,'2014-11-28',3427),
'ar-2015-0007':(5,'2015-01-16','2015-01-27',11,'2015-02-06',438),'ar-2017-0042':(7,'2016-12-05','2017-01-06',8,'2017-01-27',352),
'ar-2018-0014':(14,'2018-11-06','2018-11-30',101,'2018-12-18',5248),'ar-2018-0023':(8,'2018-01-10','2018-02-02',12,'2018-02-09',402),
'ar-2019-0013':(9,'2019-03-22','2019-04-17',35,'2019-04-30',1402),'ar-2025-0002':(16,'2025-02-24','2025-03-14',32,'2025-03-18',808),
'ar_2006_007':(8,'2005-12-29','2006-01-17',7,'2006-01-24',280),'ar_2009_016':(9,'2009-01-28','2009-02-17',16,'2009-02-24',704)}
PID={'drug_wholesale':'127','private_clinics':'13'}
MIS={('ar-2006-0037_004:0m',6,9),('ar-2006-0037_005:0m',6,9),('ar-2006-0037_006:0m',6,9)}
NOLINK=set(open('../gap/nolink.txt').read().split()) if os.path.exists('../gap/nolink.txt') else set()
MIS|={tuple(int(q) if i else q for i,q in enumerate(l.split())) for l in (open('../gap/mis.txt') if os.path.exists('../gap/mis.txt') else [])}
ECH={}
for f in glob.glob(H+'*.txt')+glob.glob(W+'transcribed/*.txt'):
    s=os.path.basename(f)[:-4]; a=None
    for b in re.split(r'\n(?=@)',(base(s) if 'history' in f else open(f).read())):
        if b.startswith('@agreement'): a=re.search(r'avenant=(\S+)',b)
        g=re.match(r'@grid ',b); c=re.search(r'^cols: (.*)$',b,re.M)
        if g and c: ECH.setdefault((s,re.search(r'effective=(\S+)',b)[1],re.search(r'table=(\d+)',b)[1]),c[1].split())
def block(t,off):
    F,S=t['F'],t['S']; n=F.shape[1]; root=t['root']; ec=ECH.get((root[0],root[2],root[3])) if root else None
    ec=ec if ec and len(ec)>=n else [str(j+1) for j in range(n)]
    out=[f"@grid table=0 pdf_page={t['page']}"+(f" jort_page={off+t['page']}" if off is not None else '')+f" basis={t['basis']} effective={t['date']}"+(f" regime={t['reg']}" if t['reg'] else '')+(f" group={t['grp']}" if t['grp'] else '')+' supplement=included'+(' link=none' if t['id'] in NOLINK else ''),'ocr: all','cols: '+' '.join(ec[:n])]
    for r,(ca,su) in enumerate(t['lab']):
        w=F[r]; cs=[]
        for j in range(n):
            hi=lambda q:q>1 and w[q]<w[q-1] and w[q]>=w[q-2] and (w[q-1]>w[q+1] if q+1<n else w[q-1]>1.1*w[q])
            dip=(j>0 and w[j]<w[j-1] and not hi(j)) or (j+1<n and hi(j+1))
            cs.append(f'{w[j]/1000:.3f}'+('*' if dip or (t['id'],r,j) in MIS else '~' if S[r,j]=='E' else ''))
        out.append(ca+(';'+su if su else '')+' | '+' '.join(cs))
    return '\n'.join(out)
def vals(b): return np.array([[float(x.strip('*~')) if x[0].isdigit() else 0 for x in l.split('|')[1].split()] for l in b.split('\n') if ' | ' in l and not l.startswith(('seniority','stay','@','#'))])
def grids(sec):
    """section -> header lines, [grid blocks] (comments go with the grid they precede)"""
    L=re.split(r'\n(?=(?:#[^\n]*\n)*@grid )',sec); return L[0].rstrip('\n'),[x.strip('\n') for x in L[1:]]
def pos(b,key):
    """(page, table position) of a grid already in the file, found again among the cut tables of the page"""
    p=int(re.search(r'pdf_page=(\d+)',b)[1]); ba=re.search(r'basis=(\w)',b)[1]; v=vals(b); best=(0,None)
    for ti,bb,V in RAW[key,p]:
        if bb==ba and V.shape==v.shape: s=(np.abs(V-v)<.0006).mean(); best=max(best,(s,ti),key=lambda q:q[0])
    return p,best[1] if best[0]>.4 else None
eyegrid=lambda p,d,a,b:'\n'.join([f'@grid table=0 pdf_page={p} jort_page={672+p} basis=monthly effective={d} supplement=included link=none','img: all','cols: '+' '.join(str(i) for i in range(1,17)),'أستاذ مدرسة ابتدائية رتبة أولى | '+a,'أستاذ مدرسة ابتدائية رتبة ثانية | '+b])
EYE=[(12,eyegrid(12,'2005-07-01','469.192 476.490 483.788 491.086 498.384 505.682 512.980 520.278 527.576 534.874 542.172 549.470 556.768 564.066 571.364 578.662','453.867 460.552 467.237 473.922 480.607 487.292 493.977 500.662 507.347 514.032 520.717 527.402 534.087 540.772 547.457 554.142')),
 (15,eyegrid(15,'2006-07-01','488.692 495.990 503.288 510.586 517.884 525.182 532.480 539.778 547.076 554.374 561.672 568.970 576.268 583.566 590.864 598.162','470.367 477.052 483.737 490.422 497.107 503.792 510.477 517.162 523.847 530.532 537.217 543.902 550.587 557.272 563.957 570.642'))]
def number(bl):
    out=[];
    for i,b in enumerate(bl,1): out.append(re.sub(r'(^|\n)(@grid table=)\d+',lambda m:m[1]+m[2]+str(i),b,count=1))
    return out
def main():
    T=collections.defaultdict(lambda:collections.defaultdict(list)); st=collections.Counter()
    for t in P: T[t['sector']][t['key']].append(t)
    T['private_education']['ar-2006-0009']=[]
    for s in sorted(T):
        try: txt=base(s)
        except subprocess.CalledProcessError: txt=None; print('NEW FILE',s)
        i=txt.index('\n@agreement'); 
        j=i
        parts=re.split(r'\n(?=(?:#[^\n]*\n)*@agreement )',txt); head,secs=parts[0].rstrip('\n'),[x.strip('\n') for x in parts[1:]]
        if txt.startswith('@agreement'): raise SystemExit(s)
        pid=PID.get(s) or re.search(r'page_id=(\d+)',txt)[1]
        for k,ts in T[s].items():
            if s=='mechanics_fuel_stations':
                q=next(n for n,x in enumerate(secs) if 'pdf=ar-2006-0048.pdf' in x); h,_=grids(secs[q])
                note='# Tables 1-3 are given as printed in the official correction (إصلاح خطإ) of JORT no 8 of 27 January 2006, pp. 691-693. The tables first printed in no 6, pp. 269-271, had\n# columns 9 to 12 out of order. pdf_page and jort_page are those of the first printing.'
                bl=[re.sub(r'pdf_page=\d+',f'pdf_page={4+n}',re.sub(r'pdf_page=(\d+)',r'pdf_page=\1 jort_page=%d'%(269+n),block(t,None),count=1),count=1) for n,t in enumerate(ts)]
                secs[q]=h.rstrip()+'\n'+note+'\n\n'+'\n\n'.join(number(bl)); st['replaced']+=3; continue
            q=[n for n,x in enumerate(secs) if f'pdf={k}.pdf' in x]
            if q:
                q=q[0]; h,old=grids(secs[q]); jp=re.search(r'pdf_page=(\d+) jort_page=(\d+)',secs[q]); off=int(jp[2])-int(jp[1]) if jp else None
                new=[((t['page'],t['ti'],'hm'.index(t['basis'][0])),block(t,off)) for t in ts]
                if k=='ar-2006-0009' : new=[((p,0,0),b) for p,b in EYE]; st['eye']+=2
                np_={a[0] for a,_ in new}; O=[]
                for b in old:
                    p,ti=pos(b,k)
                    if p in np_ and ti is None: print('position?',s,k,b.split('\n')[0]); ti=0
                    O.append(((p,ti if p in np_ else 0,0 if 'basis=h' in b else 1),b))
                keep=[a[:1] for a,_ in O]; assert keep==sorted(keep),(s,k)
                srt=[b for a,b in sorted(O+new,key=lambda x:x[0]) ] if all(p not in np_ or True for p in np_) else 0
                # grids of a page without new tables keep their order
                out=[]
                for p in sorted({a[0] for a,_ in O+new}):
                    o=[x for x in O if x[0][0]==p]; m=[x for x in new if x[0][0]==p]
                    if o and m: print('mixed',s,k,p,[('new' if x in m else 'old',x[0][1:]) for x in sorted(o+m,key=lambda x:x[0])])
                    out+=[b for _,b in (sorted(o+m,key=lambda x:x[0]) if m else o)]
                secs[q]=h+'\n\n'+'\n\n'.join(number(out)); st['into sections']+=len(new)
            else:
                av,sg,ap,no,jd,off=M[k]; split=[(av,ts)]
                if k=='ar-2015-0007': split=[(5,[t for t in ts if t['page']==4]),(6,[t for t in ts if t['page']==7])]
                for av,tt in split:
                    tt=sorted(tt,key=lambda t:(t['page'],t['ti'],t['basis'])); st['new sections']+=1; st['grids there']+=len(tt)
                    secs.append(f"@agreement sector={s} page_id={pid} pdf={k}.pdf instrument=avenant avenant={av} signed={sg} approved={ap} jort_no={no} jort_date={jd} lang=ar\n\n"+'\n\n'.join(number([block(t,off) for t in tt])))
        g=lambda x,f:re.search(f+r'=(\S+)',x[x.index('@agreement'):])
        secs.sort(key=lambda x:(g(x,'jort_date')[1],int((g(x,'avenant') or [0,0])[1])))
        if s=='explosives':   # the raise of 2000 follows no common factor or amount
            q=next(n for n,x in enumerate(secs) if 'pdf=ar-1999-1032.pdf' in x); L=secs[q].split('\n'); n=next(n for n,l in enumerate(L) if l.startswith('@grid') and 'effective=2000-05-01' in l); L[n]+=' link=none'; secs[q]='\n'.join(L)
        # a comment above a section stays with it (split above)
        open(H+s+'.txt','w').write(head+'\n\n'+'\n\n'.join(secs)+'\n')
    print(st)
if __name__=='__main__': main()
