"""flour mills avenant 12 (JORT 14 of 2015): copied from the PDF's text layer; labels of avenant 11"""
import re,subprocess
W='/home/user/tncensus/data-raw/wages/'; f=W+'transcribed/history/flour_mills.txt'; h=open(f).read()
t=subprocess.run(['pdftotext','-layout','-f','18','-l','18',W+'cache/jort/ar_2015_014.pdf','-'],capture_output=True,text=True).stdout
R=[re.findall(r'\d+\.\d{3}(?!\d)',re.sub('[\u202a-\u202e\u200e\u200f]','',l)) for l in t.split('\n')]; R=[r[::-1] for r in R if len(r)==14]; assert len(R)==16
i=h.index('@agreement sector=flour_mills page_id=40 pdf=ar-2013-0032.pdf'); j=h.index('\n@agreement',i); k=j+1
b=re.split(r'\n(?=@grid)',h[i:j].strip('\n'))[1:]; out=["@agreement sector=flour_mills page_id=40 pdf=ar_2015_014.pdf instrument=avenant avenant=12 signed=2015-01-22 approved=2015-02-03 jort_no=14 jort_date=2015-02-17 lang=ar",""]
off=OFF=None
import sys; off=int(sys.argv[1])
for n,(g,rows) in enumerate(zip(b,(R[:5],R[5:])),1):
    L=g.strip().split('\n'); lab=[l.split(' | ')[0] for l in L if ' | ' in l and not l.startswith(('seniority','stay'))]; assert len(lab)==len(rows),(lab,len(rows))
    out+=[f"@grid table={n} pdf_page=18 jort_page={off+18} basis={'hourly' if n==1 else 'monthly'} effective=2014-05-01 supplement=included",'text: all','cols: '+' '.join(str(q) for q in range(14)),'stay: '+' | '.join(['1']+['2']*13)]+[l+' | '+' '.join(r) for l,r in zip(lab,rows)]+['']
open(f,'w').write(h[:k]+'\n'.join(out)+'\n'+h[k:]); print('\n'.join(out)[:900]); print([l for l in b[0].split('\n')][:5])
