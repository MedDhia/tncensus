"""Wages set by the state before the collective agreements (1955-1973), typed from the Journal officiel.

    python3 -I data-raw/wages/early_wages.py     writes early_wages.csv

Work in progress: the wage regulations by trade (reglements de salaires) of 1956-1973 are still to be added,
and the table is not yet shipped with the package.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
F="series,sector,region,job,staff_group,measure,instrument,instrument_date,effective_date,pay_basis,value,unit,rate_base,jort_no,jort_date,jort_page,pdf_file,note".split(',')
R=[]
def add(doc,**k): R.append({**dict.fromkeys(F,''),**doc,**k})
def doc(i,d,eff,no,jd,pg,y=None): return dict(instrument=i,instrument_date=d,effective_date=eff,jort_no=no,jort_date=jd,jort_page=pg,pdf_file=f"fr_{jd[:4]}_{int(no):03d}.pdf")
IND='industry, commerce and liberal professions'
C='Tunis, Bizerte, Sousse, Sfax and suburbs'
a=doc('Décret n° 61-145','1961-03-30','1961-04-01',12,'1961-03-31',446)
for r,v in((C,.076),('other localities',.060)): add(a,series='minimum_wage',sector=IND,region=r,measure='minimum',pay_basis='hourly',value=v,unit='TND/hour',note='no worker covered by a wage regulation may be paid less')
add({**a,'jort_page':445},series='general_raise',sector=IND,measure='raise',value=5,unit='percent',note='every minimum wage set by a wage regulation; accessory allowances too')
b=doc('Décret n° 65-561','1965-12-31','1966-01-01',66,'1965-12-31',1741)
for r,v in((C,.084),('other localities',.066)): add(b,series='minimum_wage',sector=IND,region=r,measure='minimum',pay_basis='hourly',value=v,unit='TND/hour',note='no worker covered by a wage regulation may be paid less')
add(b,series='general_raise',sector=IND,staff_group='workers',measure='raise',value=10,unit='percent',note='only workers whose legal wage is at most 0.132 dinar an hour or 1.050 dinar a day')
add(b,series='general_raise',sector=IND,staff_group='employees',measure='raise',pay_basis='monthly',value=4,unit='TND/month',note='only employees whose legal wage with allowances is at most 60 dinars a month')
add(b,series='general_raise',sector=IND,staff_group='apprentices',measure='raise',value=10,unit='percent')
z=doc('Décret n° 68-97','1968-04-15','1968-05-01',16,'1968-04-19',399)
add(z,series='minimum_wage',sector=IND,region='whole country',measure='minimum',pay_basis='hourly',value=.084,unit='TND/hour',note='zone II is abolished: the minimum rates of zone I apply everywhere (amount of decree 65-561)')
e=doc('Décret n° 71-164','1971-05-03','1971-05-01',20,'1971-05-04',536)
add(e,series='general_raise',sector=IND,staff_group='workers',measure='raise',pay_basis='hourly',value=.020,unit='TND/hour',note='cost-of-living allowance (indemnité de cherté de vie) on top of the minimum wage of the category, for every worker paid by the hour, day or week')
add(e,series='general_raise',sector=IND,staff_group='employees',measure='raise',pay_basis='monthly',value=4,unit='TND/month',note='cost-of-living allowance, for every employee paid by the month')
add(e,series='general_raise',sector=IND,staff_group='apprentices',measure='raise',pay_basis='hourly',value=.010,unit='TND/hour',note='cost-of-living allowance')
# farm
AG='agriculture'; Z1='zone I (Souk-el-Arba, Souk-el-Khemis, Bizerte, Mateur, Béja, Medjez-el-Bab, le Kef, Téboursouk, Tunis, Soliman, Nabeul, Sfax, Sousse)'; Z2='zone II (Ouled-Aoun, Djemal, Monastir, Skhira, Djebiniana, Ouled-Ayar, Mahdia, Tadjerouine)'; Z3='zone III (other districts)'
f=doc('Arrêté du 30 avril 1956','1956-04-30','1956-05-01',35,'1956-05-01',603)
for r,v in((Z1,350),(Z2,325),(Z3,300)): add(f,series='minimum_wage',sector=AG,region=r,job='ordinary farm worker',staff_group='18 and over',measure='minimum',pay_basis='daily',value=v/1000,unit='TND/day',note=f'printed as {v} francs (1 dinar = 1,000 francs)')
def prem(d,g,**k): add(d,series='farm_premium',sector=AG,region='whole country',measure='premium',unit='percent of the minimum daily wage',**g,**k)
TR='tractor driver';SP='specialised worker (harvesters, reaper-binders)';QU='qualified worker (grafters, poultry keepers, vine, olive and fruit-tree pruners, maintenance)'
for j,v in((TR,20),(SP,15),(QU,66)): prem(f,dict(job=j),value=v,note='prime de technicité')
prem(f,dict(job='any worker taking part in the harvest'),value=10,note='prime de campagne, on the wages of the harvest')
f2={**f,'jort_page':604}
for j,v in(('3 to 6 years with the same employer',5),('6 to 9 years with the same employer',10),('more than 9 years with the same employer',15)): prem(f2,dict(job='any'),value=v,note="prime d'ancienneté: "+j)
for g,v in(('women',85),('children aged 16 to 18',75),('children under 16',33)): add(f2,series='farm_relative_minimum',sector=AG,region='whole country',staff_group=g,measure='minimum',value=v,unit='percent of the minimum daily wage',note='lowest legal pay relative to an ordinary worker over 18'+('; first digit damaged in the French edition, read in the Arabic one (JORT 35 of 1956, page 805)' if g=='women' else ''))
h=doc('Arrêté du 24 décembre 1963','1963-12-24','1964-01-01',59,'1963-12-27',1841)
M=lambda d,v,**k: add(d,series='minimum_wage',sector=AG,region='whole country',job='ordinary farm worker',staff_group='18 and over',measure='minimum',pay_basis='daily',value=v,unit='TND/day',**k)
M(h,.350)
for j,v in((TR,30),(SP,25),(QU,75)): prem(h,dict(job=j),value=v,note='prime de technicité')
i=doc('Arrêté du 16 mars 1965','1965-03-16','1965-03-23',15,'1965-03-23',323)
for j,v in((QU.replace('vine, olive and fruit-tree','vine and fruit-tree'),75),('head olive pruner',75),('olive pruner under a head pruner',45)): prem(i,dict(job=j),value=v,note='prime de technicité; no effective date printed, the date of the issue is given')
M(doc('Arrêté du 31 décembre 1965','1965-12-31','1966-01-01',66,'1965-12-31',1742),.385)
M(doc('Décret n° 68-113','1968-04-30','1968-05-01',18,'1968-05-03',458),.500,note='the same rate and premiums for women and men')
M(doc('Décret n° 69-344','1969-09-27','1969-10-01',38,'1969-10-03',1162),.580,note='the same rate and premiums for women and men')
M(doc('Décret n° 71-163','1971-05-03','1971-05-01',20,'1971-05-04',533),.600,note='the same rate and premiums for women and men')
# occupations
J=['mechanics','wheelwrights and blacksmiths','drivers of tractors, threshers and farm machines','farm foremen','cellarmen','bookkeeping storekeepers','overseers','vine pruners','olive pruners','gardeners','forest workers','day labourers and others']
T55='''800 950 240 285 650 800 195 240 650 800 195 240
500 650 150 195 500 650 150 195 450 575 135 172.5
325 400 97.5 120 325 400 97.5 120 325 375 97.5 112.5
650 850 195 255 650 850 195 255 600 700 180 210
800 900 240 270 - - - - - - - -
800 850 240 255 700 825 210 247.5 700 700 210 210
400 500 120 150 400 450 120 135 400 450 120 135
600 700 60 70 - - - - - - - -
500 600 50 60 500 600 50 60 500 600 50 60
350 400 105 120 300 400 90 120 300 350 90 105
300 350 90 105 300 350 90 105 - - - -
300 350 90 105 280 350 84 90 260 300 78 90'''
T57='''875 1050 262.5 315 710 825 213 247.5 710 825 213 247.5
650 775 195 232.5 575 700 172.5 210 525 662 157.5 198.6
420 465 126 139.5 372 425 111.6 127.5 372 412 111.6 123.6
775 950 232.5 285 675 850 202.5 255 650 750 195 225
825 950 247.5 285 - - - - - - - -
850 950 255 285 725 838 217.5 251.4 700 750 210 225
450 570 135 171 425 500 127.5 150 412 475 123.6 142.5
600 700 60 70 - - - - - - - -
570 625 57 62.5 540 600 54 60 540 600 54 60
350 400 105 120 350 400 105 120 350 400 105 120
350 425 105 127.5 - - - - - - - -
350 400 105 120 350 400 105 120 350 400 105 120'''
def occ(d,T,yr,only=False,fr=False):
    for j,l in zip(J,T.split('\n')):
        c=l.split()
        for k,r in enumerate(('North','Centre','South')):
            q=c[4*k:4*k+4]
            if q[0]=='-': continue
            n=100 if 'pruners' in j else 300
            for m,dv,av in(('minimum',q[0],q[2]),('average',q[1],q[3])):
                if only and m=='average': continue
                odd=abs(float(dv)*n/1000-float(av))>1e-6
                if odd: print('annual differs',yr,j,r,m,dv,av)
                for basis,v,u in(('daily',float(dv)/1000,'TND/day'),('yearly',float(av),'TND/year')):
                    add(d,series='farm_occupation',sector=AG,region=r,job=j,measure=m,pay_basis=basis,value=v,unit=u,effective_date=yr,note='; '.join(x for x in(('printed in francs' if fr else ''),(f'seasonal work of about 100 days a year' if n==100 else ''),('daily and yearly amounts do not agree (300 days), kept as printed' if odd else '')) if x))
occ(doc('Arrêté du 29 février 1956','1956-02-29','',19,'1956-03-06',288),T55,'1955',fr=True)
occ(doc('Arrêté du 7 mai 1959','1959-05-07','',27,'1959-05-15',481),T57,'1957')
occ(doc('Arrêté du 21 juillet 1960','1960-07-21','',36,'1960-08-02',1013),T57,'',only=True)
p=doc('Arrêté du 17 janvier 1959','1959-01-17','',4,'1959-01-20',53)
for j,l in(('trawling','240 300 240 360'),('lamp fishing (pêche au feu)','130 240 130 180'),('sponge dredging, motor boat (gangave)','- - 204 300'),('sponge diving with suit (scaphandre)','- - 360 480'),('sponge dredging, sailing boat (gangave)','- - 130 130'),('sponge harpooning (kamakis)','- - 180 240'),('inshore fishing','130 180 - -'),('shellfish','360 480 - -')):
    c=l.split()
    for k,r in enumerate(('Tunis maritime region','Sfax maritime region')):
        for m,v in zip(('minimum','average'),c[2*k:2*k+2]):
            if v!='-': add(p,series='fishing_occupation',sector='fishing',region=r,job=j,measure=m,pay_basis='yearly',value=float(v),unit='TND/year')
print(len(R))
if __name__=='__main__':
    w=csv.DictWriter(open(HERE+'/early_wages.csv','w',newline=''),F,lineterminator='\n');w.writeheader();w.writerows(R)
