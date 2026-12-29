"""Wages set by the state before the collective agreements (1955-1973), typed from the Journal officiel.

    python3 -I data-raw/wages/early_wages.py     writes early_wages.csv
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
F="series,sector,region,job,job_fr,staff_group,measure,instrument,instrument_date,effective_date,pay_basis,value,unit,rate_base,jort_no,jort_date,jort_page,pdf_file,note".split(',')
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
T56='''875 1050 262.5 315 675 825 202.5 247.5 675 825 202.5 247.5
650 775 195 232.5 575 700 172.5 210 525 662 157.5 198.6
420 465 126 139.5 372 425 111.6 127.5 372 412 111.6 123.6
775 950 232.5 285 675 850 202.5 255 650 750 195 225
825 950 247.5 285 - - - - - - - -
850 950 255 285 725 838 217.5 251.4 700 750 210 225
475 570 142.5 171 425 500 127.5 150 412 475 123.6 142.5
590 650 59 65 - - - - - - - -
565 600 56.5 60 540 600 54 60 540 600 54 60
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
occ(doc('Arrêté du 25 novembre 1957','1957-11-25','',37,'1957-11-29',469),T56,'1956',fr=True)
occ(doc('Arrêté du 7 mai 1959','1959-05-07','',27,'1959-05-15',481),T57,'1957')
occ(doc('Arrêté du 21 juillet 1960','1960-07-21','',36,'1960-08-02',1013),T57,'',only=True)
p=doc('Arrêté du 17 janvier 1959','1959-01-17','',4,'1959-01-20',53)
for j,l in(('trawling','240 300 240 360'),('lamp fishing (pêche au feu)','130 240 130 180'),('sponge dredging, motor boat (gangave)','- - 204 300'),('sponge diving with suit (scaphandre)','- - 360 480'),('sponge dredging, sailing boat (gangave)','- - 130 130'),('sponge harpooning (kamakis)','- - 180 240'),('inshore fishing','130 180 - -'),('shellfish','360 480 - -')):
    c=l.split()
    for k,r in enumerate(('Tunis maritime region','Sfax maritime region')):
        for m,v in zip(('minimum','average'),c[2*k:2*k+2]):
            if v!='-': add(p,series='fishing_occupation',sector='fishing',region=r,job=j,measure=m,pay_basis='yearly',value=float(v),unit='TND/year')
# ---- wage regulations by trade (règlements de salaires) ----
# One block per text. "#" lines give the document; the others: job | French text | staff group | amount and basis.
# Amounts are printed in francs until 1958 and in millimes or dinars after; 1 franc = 1 millime = 0.001 dinar.
# h = hour, d = day, m = month, w = week, s = session of 4 hours, u = basis not printed, p:<unit> = piece rate, x = index
# A second amount after "/" is zone II. "+" lines are allowances.
REG = '''
#A|1956-01-12|1955-12-01|5|1956-01-17|59|grain and cereal handling|Tunis, Bizerte, Sousse and Le Kef|1944|addition
emptying the sacks that form the barrier|vidage des sacs constituant la barrière||70 p:100 sacks
cleaning and upkeep work without direct relation to handling|travaux de nettoyage des magasins, d'entretien des installations|workers|16 h
staff running the machines|personnel affecté à la marche des machines|workers|16.30 h
#A|1956-01-25|1955-12-01|8|1956-01-27|116|pasta factories|Tunis region|1944|addition
kneading-machine operator|conducteur-pétrisseur|workers|22 h
spreader, all machines|étendeur (sur toutes machines)|workers|20 h
drier|sécheur|workers|19 h
pre-drier|présécheur|workers|16.7 h
spreader of cut pasta|étendeur de pâtes coupées|workers|14 h
delivery helper|convoyeur|workers|110 d
mechanic|mécanicien|workers|24 h
labourer|manœuvre, homme de peine|workers|11 h
watchman|gardien|workers|2200 m
#A|1956-03-01|1956-03-02|18|1956-03-02|277|stevedoring|2nd region|1944|addition
watchman (category E bis)|gardien (catégorie E bis)|employees|88 d
tarpaulin man (category F), weekday, day|bâcheur (catégorie F), de jour, en semaine|workers|165 d
tarpaulin man (category F), Sunday or holiday, day|bâcheur (catégorie F), de jour, dimanche et jours fériés|workers|300 d
tarpaulin man (category F), weekday, night|bâcheur (catégorie F), de nuit, en semaine|workers|256 d
tarpaulin man (category F), Sunday or holiday, night|bâcheur (catégorie F), de nuit, dimanche et jours fériés|workers|300 d
#A|1956-03-09|1956-03-13|21|1956-03-13|329|cement-tile and mosaic factories|Tunis region|1944|addition
specialised labourer, carter, polisher, mixer|manœuvre spécialisé, charretier, polisseur, mélangeur, gréseur|workers|13.2 h
+meal allowance|prime de panier|workers|20 d
#R|1956-04-05|1956-04-10|29|1956-04-10|526|flour milling|Tunis region|1944|regulation
labourer|manœuvre|workers, under 16|82 d
labourer|manœuvre|workers, 16 to 18|100 d
labourer|manœuvre|workers, over 18|127 d
packer|emballeur et manœuvre préposé à l'emballage|workers|140 d
specialised labourer, washer, sifter, greaser, mechanic's helper|manœuvre spécialisé, laveur, sasseur, blutteur, planchister, graisseur, aide-mécanicien|workers|146 d
roller operator, head packer, machine operator, driver, overseer|conducteur de cylindres, chef emballeur, conducteur de machines, chauffeur, surveillant|workers|173 d
craftsman (joiner, mechanic, turner, smith)|ouvrier d'état (menuisier, mécanicien, tourneur, forgeron)|workers|238 d
head mechanic, head joiner|chef mécanicien, chef menuisier|workers|7500 m
watchman|gardien|employees|3620 m
errand boy|garçon de courses|employees, under 18|1770 m
errand boy|garçon de courses|employees, over 18|2340 m
telephone operator|téléphoniste|employees|2620 m
clerk|employé|employees, under 16|1760 m
clerk|employé|employees, 16 to 18|2620 m
clerk|employé|employees, 18 to 20|3300 m
clerk|employé|employees, 20 to 22|4390 m
clerk|employé|employees, over 22|5900 m
head accountant, head storekeeper|chef-comptable, chef-magasinier|employees|7500 m
salesman (guaranteed minimum)|placier (minimum assuré)|employees|5900 m
office head|chef de bureau|employees|8220 m
+cashier allowance|prime de caisse|cashiers|500 m
+meal allowance|indemnité de panier|workers|20 d
+seniority, 5 to 10 years|prime d'ancienneté, de 5 à 10 ans|all|125 m
+seniority, 10 to 15 years|prime d'ancienneté, de 10 à 15 ans|all|250 m
+seniority, over 15 years|prime d'ancienneté, au-delà de 15 ans|all|400 m
+output bonus|prime de rendement|all|384 m
+year-end bonus (minimum)|gratification de fin d'année|all|1537 y
#R|1956-04-12|1956-04-20|32|1956-04-20|571|brickworks, quarries, lime and plaster works|Tunis region|1944|regulation
brickworks: specialised labourer|briqueteries : manœuvre spécialisé|workers|13.2 h
brickworks: gang leader|briqueteries : caporal|workers|13.75 h
brickworks: kiln burner, Hoffmann kiln|briqueteries : chaufournier, four Hoffman|workers|15.4 h
brickworks: kiln burner, gable kiln|briqueteries : chaufournier, four à pignon|workers|16.5 h
brickworks: foreman|briqueteries : contremaître|workers|20.5 h
quarries, lime and plaster: stone breaker, carter, greaser|carrières, chaux et plâtre : casseur de pierre, charretier, graisseur de machines|workers|12.1 h
quarries, lime and plaster: engine or machine operator|carrières, chaux et plâtre : conducteur de moteurs, de machines|workers|13.2 h
quarries, lime and plaster: block cutter, bagger, kiln emptier, gang leader|carrières, chaux et plâtre : débiteur de bloc, dégageur, ensacheur, défourneur, alimenteur de concasseur, surveillant, caporal|workers|13.75 h
quarries, lime and plaster: miner's helper|carrières, chaux et plâtre : aide-mineur|workers|15 h
quarries, lime and plaster: miner|carrières, chaux et plâtre : mineur|workers|16.6 h
quarries, lime and plaster: stone cutter|carrières, chaux et plâtre : tailleur de pierre|workers|18.2 h
quarries, lime and plaster: foreman|carrières, chaux et plâtre : contremaître|workers|21.25 h
labourer without specialty, Tunis and suburbs|manœuvre sans spécialité, Tunis et banlieue|workers|11 h
labourer without specialty, outside Tunis|manœuvre sans spécialité, hors de Tunis et sa banlieue|workers|8.15 h
workshop labourer|manœuvre d'atelier|workers|12.5 h
semi-skilled craftsman, all trades|demi-ouvrier d'état (toutes professions)|workers|13.75 h
craftsman, all trades|ouvrier d'état (toutes professions)|workers|17 h
top craftsman, all trades|ouvrier d'état hors classe (toutes professions)|workers|21 h
driver, car or van under 4 tonnes|chauffeur de voiture de tourisme ou de camionnette de moins de 4 tonnes|workers|18 h
driver, heavy lorry|chauffeur poids lourd|workers|21 h
watchman|gardien|workers|440 w
+travel allowance, over 20 km|prime de déplacement|workers|20 d
+night meal allowance|prime de panier de nuit|workers|15 d
+meal allowance|prime de panier|workers|20 d
#A|1956-05-30|1956-06-01|44|1956-06-01|735|pharmacies|Tunis region|1944|addition
first dispensing assistant|premier préparateur|employees|6750 m
dispensing assistant|2e préparateur|employees|4800 m
#R|1956-08-20|1956-08-24|68|1956-08-24|1165|garages and general engineering workshops|Tunis and suburbs|1944|regulation
top-grade worker: gang head, tuner, tester|ouvrier hors catégorie : chef d'équipe, metteur au point, essayeur|workers|24 h
skilled worker, 1st category|ouvrier qualifié, 1re catégorie|workers|22 h
skilled worker, 2nd category|ouvrier qualifié, 2e catégorie|workers|18.75 h
semi-skilled: service-station greaser|demi-ouvrier : graisseur de station-service|workers|17 h
other semi-skilled worker, washer, petrol attendant|autre demi-ouvrier, laveur, préposé à la vente de carburant|workers|15.5 h
specialised or workshop labourer|manœuvre spécialisé ou d'atelier|workers|13.5 h
unskilled labourer|homme de peine|workers|11 h
day watchman (64 hours a week)|gardien de jour|workers|2200 m
night watchman (64 hours a week)|gardien de nuit|workers|1800 m
watchman who also sells petrol (64 hours a week)|gardien vendant éventuellement le carburant|workers|2500 m
metal-box making, under 6 months' service|ouvrière, confection de boîtes métalliques, moins de six mois|workers, women|11 h
metal-box making, over 6 months' service|ouvrière, confection de boîtes métalliques, plus de six mois|workers, women|13.5 h
driver, car or lorry under 4 tonnes|chauffeur, voiture ou camion de moins de 4 tonnes|workers|4100 m; 186 d
driver, lorry of 4 tonnes or more|chauffeur, camion de 4 tonnes ou plus|workers|4900 m; 218 d
head of accounts|chef de la comptabilité|employees|6500 m
workshop head|chef d'atelier|employees|6000 m
@1166
head storekeeper, head salesman|chef magasinier, chef vendeur|employees|5500 m
foreman|contremaître|employees|5000 m
service receptionist|réceptionnaire|employees|5000 m
workshop timekeeper|pointeur d'atelier|employees|3800 m
accountant|comptable|employees|4300 m
cashier, cashier-accountant|caissier, caissier comptable|employees|4300 m
salesman, category A|vendeur (catégorie A)|employees|3800 m
salesman, category B|vendeur (catégorie B)|employees, over 18|3300 m
salesman, category B|vendeur (catégorie B)|employees, 16 to 18|2000 m
salesman, category B|vendeur (catégorie B)|employees, under 16|1200 m
bookkeeper, assistant accountant|teneur de livres, aide-comptable|employees|3800 m
secretary-shorthand typist|secrétaire sténo-dactylographe|employees|3750 m
shorthand typist|sténo-dactylographe|employees|3250 m
typist|dactylographe|employees, under 18|2000 m
typist|dactylographe|employees, 18 and over|2700 m
copying clerk|employé aux écritures|employees, under 16|1200 m
copying clerk|employé aux écritures|employees, 16 to 18|2000 m
copying clerk|employé aux écritures|employees, 18 to 20|2500 m
copying clerk|employé aux écritures|employees, over 20|3200 m
errand boy|garçon de courses|employees, under 18|1500 m
delivery man, packer, unskilled labourer|livreur, emballeur, homme de peine|employees|11 h
tracer, under 1 year's practice|calqueur, moins d'un an de pratique|employees|3500 m
tracer, after 1 year's practice|calqueur, après un an de pratique|employees|4000 m
draughtsman|dessinateur|employees|5400 m
+switchboard supplement|complément pour la tenue d'un standard|employees|250 m
+seniority, 5 to 10 years|prime d'ancienneté, de 5 à 10 ans|workers|0.5 h
+seniority, 10 to 15 years|prime d'ancienneté, de 10 à 15 ans|workers|1.1 h
+seniority, over 15 years|prime d'ancienneté, au-delà de 15 ans|workers|1.7 h
+seniority, 5 to 10 years|prime d'ancienneté, de 5 à 10 ans|employees|100 m
+seniority, 10 to 15 years|prime d'ancienneté, de 10 à 15 ans|employees|225 m
+seniority, over 15 years|prime d'ancienneté, au-delà de 15 ans|employees|350 m
#A|1956-08-27|1956-08-28|69|1956-08-28|1177|oil companies|whole country|1944|addition
kiosk and service-station staff: petrol seller, washer|personnel des kiosques et stations-service : préposé à la vente, laveur, sécheur|workers|15.5 h
kiosk and service-station staff: greaser|personnel des kiosques et stations-service : graisseur|workers|17 h
#A|1956-09-11|1956-09-21|76|1956-09-21|1276|paper, paper-bag and cardboard factories|not stated|1944|addition
paper mill, 2nd category: specialised labourer|fabrique de papier, 2e catégorie : manœuvre spécialisé|workers|13.5 h
paper mill, 3rd category: greaser|fabrique de papier, 3e catégorie : graisseur|workers|14 h
joiner, mason, smith|menuisier, maçon, forgeron|workers|20 h
fitter, turner, mechanic, electrician|ajusteur, tourneur, mécanicien, électricien|workers|22 h
driver, under 4 tonnes|chauffeur de moins de 4 tonnes|workers|4100 m; 168 d
@1277
driver, over 4 tonnes|chauffeur de plus de 4 tonnes|workers|4900 m; 218 d
delivery helper|convoyeur|workers|13.5 h
+night meal allowance|prime de panier (travail de nuit)|workers|30 d
#A|1956-10-22|1956-10-26|86|1956-10-26|1166|distillers, liqueur and lemonade makers, wine merchants|Tunis region|1944|addition
specialised labourer (labeller, capper, greaser, filler, bottle washer)|manœuvre spécialisé : étiqueteur, capsuleur, graisseur, livreur, remplisseur, laveur de bouteilles|workers|13.75 h
#R|1956-11-19|1956-11-23|94|1956-11-23|1564|market porters|Tunis|current|regulation
porter, per crate|portefaix, par cageot|workers|17 p:crate
porter, per box up to 35 kg|portefaix, par caisse ou casier, maximum 35 kg|workers|27 p:box
porter, per sack up to 90 kg|portefaix, par sac, maximum 90 kg|workers|27.5 p:sack
porter, per sack of 100 kg|portefaix, par sac de 100 kg|workers|55 p:sack
porter, per small box (strawberries)|portefaix, par petite boîte (fraises)|workers|3 p:box
#R|1956-11-26|1956-11-30|96|1956-11-30|1597|market porters|Sousse|current|regulation
porter, per crate or sack under 50 kg|portefaix, par cageot ou sac de moins de 50 kg|workers|16.5 p:crate or sack
porter, per crate or sack of 50 kg and over|portefaix, par cageot ou sac de 50 kg et au-delà|workers|22 p:crate or sack
#A|1957-01-12|1957-01-15|105|1957-01-15|58|marine works|port of Sfax|1944|addition
sailor, 2nd class|marin de 2e classe|workers|17.6 h
greaser|graisseur|workers|17.6 h
sailor, 1st class|marin de 1re classe|workers|24.8 h
launch driver|conducteur de vedette|workers|24.8 h
stoker|chauffeur|workers|24.8 h
pile-driver foreman|chef de sonnette|workers|24.8 h
crane driver, under 4 tonnes|chauffeur conducteur de grue inférieure à 4 tonnes|workers|24.8 h
launch driver-mechanic|conducteur-mécanicien de vedette|workers|28 h
mechanic, 2nd class|mécanicien de 2e classe|workers|28 h
crane driver, over 4 tonnes|chauffeur conducteur de grue supérieure à 4 tonnes|workers|28 h
boatswain|maître d'équipage|workers|26 h
mechanic, 1st class|mécanicien de 1re classe|workers|33.4 h
tug master|patron de remorqueur|workers|40.55 h
floating-crane operator|conducteur de ponton nature|workers|40.55 h
#R|1957-01-28|1957-02-01|110|1957-02-01|139|racehorse training stables|governorate of Tunis|1944|regulation
head lad|premier garçon ou caporal|workers|4100 m
lad (rides at gallop if light enough, looks after the horses)|lad|workers|3400 m
stable hand|garçon d'écurie|workers|2200 m
+horse escort, stables to racecourse and back|prime d'accompagnement, des écuries à l'hippodrome et retour|workers|60 p:trip
+horse escort, port or station to stables|prime d'accompagnement, du port ou de la gare aux écuries ou vice-versa|workers|125 p:trip
+horse escort, more than 15 km|prime d'accompagnement, des écuries à plus de 15 km ou vice-versa|workers|250 p:trip
+night care of a sick or injured horse|prime de soins de nuit|workers|150 p:night
+seniority, 5 to 10 years|prime d'ancienneté, de 5 à 10 ans|workers|125 m
+seniority, 10 to 15 years|prime d'ancienneté, de 10 à 15 ans|workers|250 m
+seniority, over 15 years|prime d'ancienneté, au-delà de 15 ans|workers|400 m
#A|1957-03-28|1957-03-29|126|1957-03-29|356|olive-pomace oil plants|Tunis region|1944|addition
+meal allowance|prime de panier|workers|20 d
#A|1957-05-08|1957-05-14|139|1957-05-14|570|early fruit and vegetable import, export and packing|governorates of Tunis and Nabeul|1944|addition
+meal allowance|prime de panier|workers|20 d
+night work, 10 pm to 5 am|travail de nuit, entre 22 heures et 5 heures|workers|5 h
#A|1957-07-22|1957-07-30|2|1957-08-02|24|cork trade|Bizerte region|1944|addition
ordinary labourer|manœuvre ordinaire|workers|8.15 h
specialised labourer|manœuvre spécialisé : racleur, tireur en bande, tubeur, laveur de bouchons|workers|11 h
skilled labourer|manœuvre qualifié : trieur de liège, viseur|workers|13.5 h
semi-skilled worker: grader, overseer, gang head|demi-ouvrier : classeur, surveillant de pompe, caporal chef d'équipe, chef bouilleur|workers|15.5 h
craftsman, all trades|ouvrier d'état, toutes professions|workers|17 h
skilled craftsman|ouvrier d'état qualifié|workers|21 h
driver, lorry of 4 tonnes or more|chauffeur de camion de 4 tonnes et plus|workers|4900 m; 218 d
driver, car or lorry under 4 tonnes|chauffeur de tourisme ou de camion de moins de 4 tonnes|workers|4100 m; 186 d
delivery helper|convoyeur, convoyeur-chargeur|workers|11 h
#A|1957-10-16|1957-10-18|25|1957-10-18|276|bill-posting companies (printing regulation)|Tunis region|1944|addition
head bill-poster|chef afficheur|workers|4600 m
bill-poster|ouvrier afficheur|workers|23.15 h
semi-skilled bill-poster|demi-ouvrier afficheur|workers|16.2 h
ordinary labourer|manœuvre ordinaire|workers|11 h
#R|1957-10-16|1957-10-18|25|1957-10-18|277|cinemas|Gabès|1944|regulation
house manager|chef de poste|employees|2100 w
licensed projectionist, over 5 years' practice|opérateur breveté après 5 ans de pratique|employees|1350 w
licensed projectionist|opérateur breveté|employees|1250 w
licensed assistant projectionist, 1st year|aide-opérateur breveté, 1re année|employees|650 w
licensed assistant projectionist, 2nd year|aide-opérateur breveté, 2e année|employees|680 w
licensed assistant projectionist, after 2 years|aide-opérateur breveté, après 2 années|employees|860 w
apprentice, 1st year|apprenti, 1re année|apprentices|246 w
apprentice, 2nd year|apprenti, 2e année|apprentices|360 w
cashier|caissier|employees|800 w
ticket checker|contrôleur|employees|660 w
usher|placeur|employees|630 w
cleaner|nettoyeur|employees|528 w
watchman|gardien|employees|528 w
+seniority, 5 to 10 years|prime d'ancienneté, de 5 à 10 ans|all|200 m
+seniority, 10 to 15 years|prime d'ancienneté, de 10 à 15 ans|all|400 m
+seniority, over 15 years|prime d'ancienneté, au-delà de 15 ans|all|600 m
#A|1957-10-24|1957-10-29|28|1957-10-29|301|olive-oil warehouses (zendalas)|Sousse region|not stated|addition
gang leader|caporal|workers|75 s
unloading, weighing and emptying|déchargement, pesage et vidage|workers|235 p:tonne
filling, weighing and loading|remplissage, pesage, chargement et immatriculation|workers|330 p:tonne
cleaning a tank of 10 tonnes or less|nettoyage des piles, unité de 10 tonnes et moins|workers|330 p:tank
cleaning a tank over 10 tonnes|nettoyage des piles, unité de plus de 10 tonnes|workers|500 p:tank
direct transfer from tank to tank|transvidage direct de pile à pile|workers|200 p:tonne
transfer from tank to tank by barrel, with weighing|transvidage de pile à pile au baril, avec pesage|workers|330 p:tonne
transfer from tank to tank by barrel, without weighing|transvidage de pile à pile au baril, sans pesage|workers|250 p:tonne
#A|1957-10-24|1957-11-05|30|1957-11-05|329|cinemas|Tunis region|1944|addition
+meal allowance|prime de panier|all|20 d
+risk allowance, occasional fireman|prime de risque, fonctions occasionnelles de sapeur-pompier|all|12 p:show
#R|1958-04-08|1957-11-01|30|1958-04-15|415|olive-oil mills|Zarzis|current|regulation
labourer ("bahri")|manœuvre dit « Bahri »|workers|71.3 u
loader|chargeur|workers|69.3 u
"kalfa" and "kaïel" (measurer)|kalfa et kaïel|workers|73 u
stoker-greaser|chauffeur-graisseur|workers|29925 m; 96 h
overseer, secretary|surveillant, secrétaire|employees|29925 m
accountant|comptable|employees|33015 m
"raïs chemia"|raïs chemia|workers|36100 m
permanent mechanic|mécanicien permanent|workers|36100 m
temporary mechanic|mécanicien non permanent|workers|140.5 h
"raïs zit"|raïs zit|workers|39000 m
+seniority, 5 to 10 seasons|prime d'ancienneté, de 5 à 10 campagnes|all|440 m
+seniority, 10 to 15 seasons|prime d'ancienneté, de 10 à 15 campagnes|all|870 m
+seniority, over 15 seasons|prime d'ancienneté, plus de 15 campagnes|all|1290 m
#A|1958-05-02|1958-05-13|37|1958-05-13|523|garages and general engineering workshops|Tunis region|1944|addition
+cash-handling allowance (fuel sales)|prime de caisse|workers|230 m
+output bonus (greasers, washers and dryers in service stations)|prime de rendement|workers|115 m
#A|1958-05-02|1958-05-13|37|1958-05-13|524|oil companies|whole country|1944|addition
+cash-handling allowance (fuel sales)|prime de caisse|workers|230 m
+output bonus (greasers, washers and dryers in service stations)|prime de rendement|workers|115 m
#R|1958-08-30|1958-06-24|70|1958-09-02|867|threshing and pressing|Tunis, Bizerte, Béja, Souk-el-Arba, Le Kef, Sbeïtla, Kairouan, Sousse and Cap Bon|current|regulation
mechanic|mécanicien|workers|172 h
tractor driver|conducteur de tracteur|workers|80 h
gang leader|caporal|workers|19000 m
thresher feeder|engreneur de batteuse|workers|73 h
press feeder and binder|engreneur et attacheur de presse|workers|79 h
stack builder|constructeur de meules|workers|65 h
sack worker|ouvrier aux sacs|workers|60 h
fork worker, server, binder, twine cutter|ouvrier grande fourche, petite fourche, serveur, attacheur, coupeur de ficelle|workers|56.4 h
+seniority, 250 days' actual work|prime d'ancienneté, pour 250 jours de travail effectif|all|400 m
+seniority, 500 days' actual work|prime d'ancienneté, pour 500 jours de travail effectif|all|800 m
+seniority, 750 days' actual work|prime d'ancienneté, pour 750 jours de travail effectif|all|1200 m
#A|1958-09-12|1958-02-21|72|1958-09-12|886|salt works|Tunis region|current|addition
sand-machine operator|conducteur de sableuse|workers|108.5 h
drying plant: fine-salt packer|séchoir : empaqueteur de sel fin|workers|84.5 h
drying plant: stapler|séchoir : agrafeur|workers|92.9 h
drying plant: centrifuge operator|séchoir : conducteur d'essoreuse|workers|104.1 h
drying plant: drier operator|conducteur du séchoir|workers|112.6 h
construction welder|soudeur de construction|workers|112.6 h
salt-lake watchman|gardien de sebkhas|employees|16650 m
salt-monopoly inspector, 2nd category|agent de surveillance du monopole du sel, 2e catégorie|employees|29300 m
salt-monopoly inspector, 1st category|agent de surveillance du monopole du sel, 1re catégorie|employees|30162 m
+dust and dirt allowance (sand machine)|prime de poussière et de salissure|workers|11 h
#A|1958-09-12|1958-02-21|72|1958-09-12|887|salt works|Sousse region|current|addition
sand-machine operator|conducteur de sableuse|workers|108.5 h
drying plant: fine-salt packer|séchoir : empaqueteur de sel fin|workers|84.5 h
drying plant: stapler|séchoir : agrafeur|workers|92.9 h
drying plant: centrifuge operator|séchoir : conducteur d'essoreuse|workers|104.1 h
drying plant: drier operator|conducteur du séchoir|workers|112.6 h
salt-lake watchman|gardien de sebkhas|employees|16650 m
salt-monopoly inspector, 2nd category|agent de surveillance du monopole du sel, 2e catégorie|employees|29300 m
salt-monopoly inspector, 1st category|agent de surveillance du monopole du sel, 1re catégorie|employees|30162 m
+dust and dirt allowance (sand machine)|prime de poussière et de salissure|workers|11 h
#R|1959-07-17|1959-07-21|38|1959-07-21|765|shoe factories and shoe repair|zones|current|regulation
junior hand|petite main|workers|576/545 d
specialised labourer|manœuvre spécialisé|workers|609/580 d
worker's helper|aide-ouvrier|workers|729/697 d
worker, 2nd category (leather shoes)|ouvrier de 2e catégorie (cordonnerie)|workers|835/797 d
worker, 2nd category (espadrilles and other footwear)|ouvrier de 2e catégorie (espadrilles et autres articles)|workers|835/835 d
@766
worker, 1st category|ouvrier de 1re catégorie|workers|919/876 d
craftsman|ouvrier d'état|workers|919/876 d
skilled worker|ouvrier qualifié|workers|1219/1164 d
workshop labourer|manœuvre d'atelier|workers|72/68 h
repair shop: all-round repairer|atelier de réparation : ouvrier réparateur complet|workers|155/150 h
repair shop: hand stitcher|atelier de réparation : couseur à la main|workers|115/108 h
repair shop: worker, 2nd category|atelier de réparation : ouvrier de 2e catégorie|workers|105/100 h
repair shop: worker's helper|atelier de réparation : aide-ouvrier|workers|77/74 h
night watchman, cleaner (column C)|gardien de nuit, homme de peine (C)|employees|14980/13690 m
night watchman, cleaner (column D)|gardien de nuit, homme de peine (D)|employees|12560/11960 m
delivery man (column C)|livreur (C)|employees|15045/13790 m
delivery man (column D)|livreur (D)|employees|13820/13195 m
assistant storekeeper, simple clerk (column C)|aide-magasinier, employé simple (C)|employees|17445/16645 m
assistant storekeeper, simple clerk (column D)|aide-magasinier, employé simple (D)|employees|16845/16075 m
typist (column D)|dactylographe (D)|employees|14680/14020 m
shorthand typist (column C)|sténo-dactylographe (C)|employees|20455/19525 m
shorthand typist (column D)|sténo-dactylographe (D)|employees|19865/18955 m
distributor (column C)|distributeur (C)|employees|20895/19950 m
distributor (column D)|distributeur (D)|employees|19865/18955 m
storekeeper (column C)|magasinier (C)|employees|23055/22010 m
storekeeper (column D)|magasinier (D)|employees|20280/19370 m
accountant (column C)|comptable (C)|employees|23055/22010 m
accountant (column D)|comptable (D)|employees|21585/20595 m
checker (column C)|vérificateur (C)|employees|25205/24065 m
head mechanic (column D)|chef mécanicien (D)|employees|28900/27585 m
foreman, head of production (column C)|contremaître chef de fabrication (C)|employees|33820/32280 m
foreman, head of production (column D)|contremaître chef de fabrication (D)|employees|28900/27585 m
+seniority, 5 to 10 years|prime d'ancienneté, de 5 à 10 ans|all|655 m
+seniority, 10 to 15 years|prime d'ancienneté, de 10 à 15 ans|all|1290 m
+seniority, over 15 years|prime d'ancienneté, au-delà de 15 ans|all|1950 m
+meal allowance|indemnité de panier|all|88 d
#R|1959-10-09|1959-05-15|52|1959-10-13|1121|threshing, pressing and combine harvesting|Tunis, Bizerte, Béja, Souk-el-Arba, Le Kef, Sbeïtla, Kairouan, Sousse and Cap Bon|current|regulation
threshing and pressing: mechanic|battage fixe et pressage : mécanicien|workers|172 h
threshing and pressing: tractor driver|battage fixe et pressage : conducteur de tracteur|workers|80 h
threshing and pressing: gang leader|battage fixe et pressage : caporal|workers|19000 m
threshing and pressing: thresher feeder|battage fixe et pressage : engreneur de batteuse|workers|73 h
threshing and pressing: press feeder and binder|battage fixe et pressage : engreneur et attacheur de presse|workers|79 h
threshing and pressing: stack builder|battage fixe et pressage : constructeur de meules|workers|65 h
threshing and pressing: sack worker|battage fixe et pressage : ouvrier aux sacs|workers|60 h
threshing and pressing: fork worker, server, binder, twine cutter|battage fixe et pressage : ouvrier grande fourche, petite fourche, serveur, attacheur, coupeur de ficelle|workers|56.4 h
combine harvester: mechanic|moissonneuse-batteuse : mécanicien|workers|172 h
combine harvester: driver, self-propelled|moissonneuse-batteuse : conducteur de moissonneuse-batteuse auto-motrice|workers|100 h
combine harvester: tractor driver|moissonneuse-batteuse : conducteur de tracteur|workers|80 h
combine harvester: driver, drawn|moissonneuse-batteuse : conducteur de moissonneuse tractée|workers|80 h
combine harvester: sack worker|moissonneuse-batteuse : ouvrier aux sacs|workers|65 h
combine harvester: helper on the straw board|moissonneuse-batteuse : aide-ouvrier à la planche à paille|workers|56.4 h
@1122
+seniority, 5 years|prime d'ancienneté, 5 années de service (250 jours de travail effectif)|all|400 m
+seniority, 10 years|prime d'ancienneté, 10 années de service (500 jours de travail effectif)|all|800 m
+seniority, 15 years and over|prime d'ancienneté, 15 années de service et plus (750 jours de travail effectif)|all|1200 m
#R|1959-10-16|1959-10-23|54|1959-10-23|1169|soap works and olive-pomace oil plants|zones|current|regulation
ordinary labourer|manœuvre ordinaire|workers|72/69 h
specialised labourer|manœuvre spécialisé|workers|77/73 h
extraction overseer, trichloride|surveillant d'extraction au trichlorure|workers|82/78 h
extraction overseer, carbon disulphide|surveillant d'extraction au sulfure de carbone|workers|84/80 h
worker's helper|aide-ouvrier|workers|82/78 h
boiler stoker|chauffeur de chaudière|workers|82/78 h
craftsman (fitter, boilermaker, mechanic, welder)|ouvrier d'état : ajusteur, chaudronnier, mécanicien, soudeur|workers|92/88 h
plant foreman, master soap maker, head refiner|contremaître d'usine à grignons, maître savonnier, chef raffineur|workers|21500/20500 m
office clerk (bookkeeper, storeroom clerk, typist)|employé de bureau : teneur de livres, employé au magasin, dactylographe|employees|14700/14100 m
accountant, cashier|comptable, comptable-caissier et caissier|employees|16900/16100 m
errand boy|garçon de courses|employees|12500/12000 m
junior hand (soap works)|petite main (savonneries)|workers|72/69 h
watchman|gardien|employees|12500/12000 m
+seniority, 5 years|prime d'ancienneté, après 850 jours de présence (5 ans)|all|440 m
+seniority, 10 years|prime d'ancienneté, après 1.700 jours de présence (10 ans)|all|870 m
+seniority, 15 years|prime d'ancienneté, après 2.550 jours de présence (15 ans)|all|1290 m
+meal allowance|prime de panier|workers|88 d
+dirty-work allowance|prime de travaux salissants|workers|6.8 h
#R|1959-11-09|1959-09-01|56|1959-11-13|1230|farm wineries|whole country|current|regulation
cellarman's helper or fermenter|aide-caviste ou fermentier|workers|103 h
head of the grape hopper, receiver|chef de conquet ou réceptionnaire|workers|77 h
weigher|peseur|workers|103 h
labourer without specialty|manœuvre sans spécialité|workers|57 h
watchman (64 hours a week)|gardien|workers|2880 w
#R|1960-02-20|1960-02-23|9|1960-02-23|245|municipal slaughterhouses|Tunis suburbs|current|regulation
sheep and goats: skinner (the room head earns 1.5 times this)|ovins et caprins : dépouilleur (le chef de chambre perçoit une fois et demie ce salaire)|workers|75.5 p:head of livestock
sheep and goats: unloader|ovins et caprins : déchargeur|workers|32.5 p:head of livestock
sheep and goats: inflater|ovins et caprins : gonfleur|workers|20 p:head of livestock
sheep and goats: market and intake hand|ovins et caprins : ouvrier chargé du marché et de la rentrée des bêtes|workers|10 p:head of livestock
@246
cattle and horses: skinner (the room head earns 1.5 times this)|bovins et chevaux : dépouilleur (le chef de chambre perçoit une fois et demie ce salaire)|workers|379 p:head of livestock
cattle and horses: unloader|bovins et chevaux : déchargeur|workers|154 p:head of livestock
cattle and horses: tripe washer|bovins et chevaux : laveur de tripes|workers|85 p:head of livestock
cattle and horses: labourer|bovins et chevaux : manœuvre|workers|80 p:head of livestock
#R|1960-03-31|1960-04-05|17|1960-04-05|448|salt works|whole country|current|regulation
ordinary labourer|manœuvre ordinaire|workers|72 h
specialised labourer and tradesman's helper|manœuvre spécialisé : d'atelier, convoyeur de camion, aide-monteur, aide-mécanicien, aide-menuisier, aide-forgeron, graisseur, aide-magasinier, aide-saunier|workers|76.1 h
specialised worker|ouvrier spécialisé : mécanicien, forgeron, menuisier, électricien, sous-saunier, caporal, conducteur de pompe, conducteur de tracteur, pointeur|workers|84.4 h
@449
skilled worker|ouvrier qualifié : charpentier, maçon, conducteur d'engins mécaniques, chauffeur de camion, électricien, magasinier, forgeron, menuisier, conducteur de sableuse, tourneur-ajusteur|workers|108.5 h
mechanic-welder|mécanicien-soudeur|workers|112.6 h
drying plant: bagger|ensacheur|workers|84.5 h
drying plant: fine-salt packer|empaqueteur de sel fin|workers|84.5 h
drying plant: stapler|agrafeur|workers|92.9 h
drying plant: centrifuge operator|conducteur d'essoreuses|workers|104.6 h
drying plant: drier operator|conducteur de séchoir|workers|112.6 h
driver, heavy dispatch lorry|chauffeur de camion (poids lourds d'expédition)|workers|112 h
salt-works watchman (72 hours a week)|gardien de saline|employees|24390 m
foreman or head salt maker|contremaître ou chef saunier|employees|29515 m
office clerk|employé de bureau|employees|17445 m
typist|dactylographe|employees|16595 m
salt-lake watchman|gardien de sebkhat|employees|16650 m
salt-monopoly inspector, 1st category|agent de surveillance de monopole de sel, 1re catégorie|employees|29300 m
salt-monopoly inspector, 2nd category|agent de surveillance de monopole de sel, 2e catégorie|employees|30165 m
+seniority, 5 to 10 years|prime d'ancienneté, de 5 à 10 ans|all|440 m
+seniority, 10 to 15 years|prime d'ancienneté, de 10 à 15 ans|all|870 m
+seniority, over 15 years|prime d'ancienneté, plus de 15 ans|all|1290 m
+dust and dirt allowance (sand machine)|prime de poussière et de salissure|workers|11 h
+milk allowance (welders)|prime de lait|workers|30 d
+dust allowance (dried fine salt)|prime de poussière|workers|6.1 h
+meal allowance|prime de panier|all|88 d
+travel allowance, 1 meal|indemnité de déplacement, 1 repas|workers|194 d
+travel allowance, 2 meals|indemnité de déplacement, 2 repas|workers|388 d
+travel allowance, 2 meals and a night|indemnité de déplacement, 2 repas et une nuit|workers|709 d
+fixed-post allowance (salt-monopoly inspectors)|indemnité de poste fixe|employees|6000 m
+market allowance (salt-monopoly inspectors)|indemnité de marché|employees|2000 m
+sworn-agent allowance (salt-monopoly inspectors)|indemnité d'assermentation|employees|1000 m
#R|1961-01-11|1961-01-20|2|1961-01-20|107|wholesale handling (grain, oil warehouses, railway goods yards)|zones|current|regulation
handler paid by the day|manutentionnaire payé à la journée|workers|662/632 d; 331/316 s
electric weighing (tarage)|ouvrier chargé du tarage électrique|workers|770/735 d
cleaning and upkeep work|ouvrier chargé du nettoyage des magasins et de l'entretien des installations|workers|86.8/83 h
staff running the handling machines|personnel affecté à la marche des machines servant à la manutention|workers|88/84 h
gang leader|caporal|workers|790/754 d; 395/377 s
oil-warehouse storekeeper, 1st category|magasinier de zendala, 1re catégorie|employees|24595/23470 m
oil-warehouse storekeeper, 2nd category|magasinier de zendala, 2e catégorie|employees|20280/19370 m
oil-warehouse assistant storekeeper|aide-magasinier de zendala|employees|15975/15255 m
@108
+seniority, 5 to 10 years|prime d'ancienneté, de 5 à 10 ans|workers|440 m
+seniority, 10 to 15 years|prime d'ancienneté, de 10 à 15 ans|workers|870 m
+seniority, over 15 years|prime d'ancienneté, au-delà de 15 ans|workers|1290 m
+dirty-work allowance, coal handlers|prime de salissure, manutentionnaires de charbon|workers|7 h
'''

BASIS={'h':('hourly','TND/hour'),'d':('daily','TND/day'),'w':('weekly','TND/week'),'m':('monthly','TND/month'),'y':('yearly','TND/year'),'s':('per session of 4 hours','TND/session'),'u':('not stated','TND')}
ZONES=('zone I','zone II')
FIRST_NOTE={ # remarks on single amounts, by (issue, first words of the job, basis)
 ('1956_076','driver, under 4 tonnes','d'):'printed 168; two other regulations of 1956-57 pair the same monthly wage with 186',
 ('1959_054','junior hand (soap works)','h'):'zone II: 59 in the text, corrected to 69 in issue 64 of 1959',
 ('1960_017','mechanic-welder','h'):'112.50 in the text, corrected to 112.60 in issue 27 of 1960',
 ('1958_030','labourer ("bahri")','u'):'no time unit printed; the heading says "for eight hours of work" but the level is that of an hourly rate',
}
FIRST_NOTE[('1958_030','loader','u')]=FIRST_NOTE[('1958_030','"kalfa" and "kaïel" (measurer)','u')]=FIRST_NOTE[('1958_030','labourer ("bahri")','u')]
def regulations(text):
    for l in text.strip().split('\n'):
        if l[0]=='#':
            k,dt,eff,no,jd,pg,sector,region,base,what=l[1:].split('|')
            y=int(no); d=doc('Additif au règlement de salaires' if k=='A' else 'Règlement de salaires',dt,eff,no,jd,pg)
            if jd<'1957-07-26' and y>100: d['jort_no']=y-100  # January-July 1957 is filed by the site under 101 and up
            key=f'{jd[:4]}_{y:03d}'
        elif l[0]=='@': d={**d,'jort_page':l[1:]}
        else:
            allow=l[0]=='+'; job,fr,group,amounts=l.lstrip('+').split('|')
            for a in amounts.split('; '):
                v,b=a.split(' ',1); piece=b.startswith('p:')
                basis,unit=('piece','TND/'+b[2:]) if piece else BASIS[b]
                vs=v.split('/')
                assert (len(vs)==2)==(region=='zones') or allow,l
                for r,x in zip(ZONES if len(vs)==2 else ['zones I and II' if region=='zones' else region],vs):
                    n=FIRST_NOTE.get((key,job,b),'')
                    if 'zone II' in n and r!='zone II': n=''
                    add(d,series='regulation_allowance' if allow else 'wage_regulation',sector=sector,region=r,job=job,job_fr=fr,staff_group=group,measure='allowance' if allow else 'minimum',pay_basis=basis,value=round(float(x)/1000,6),unit=unit,rate_base=base,note=n)
regulations(REG)
# road transport: 13 scales x 9 steps, an index on the wage of a building labourer in Tunis x 1.15
SC='''100 102 104 106 108 110 112 115 118
105 107.1 109.2 111.3 113.4 115.5 117.6 120.7 123.9
115 117.3 119.6 121.9 124.2 126.5 128.8 132.2 135.7
120 122.4 124.8 127.2 129.6 132 134.4 138 141.6
125 127.5 130 132.5 135 137.5 140 143.7 147.5
130 132.6 135.2 137.8 140.4 143 145.6 149.5 153.4
145 147.9 150.8 153.7 156.6 159.5 162.4 166.7 171.1
150 153 156 159 162 165 168 172.5 177
165 168.3 171.6 174.9 178.2 181.5 184.8 189.7 194.7
170 173.4 176.8 180.2 183.6 187 190.4 195.5 200.6
175 178.5 182 185.5 189 192.5 196 201.2 206.5
200 204 208 212 216 220 224 230 236
220 224.4 228.8 233.2 237.6 242 246.4 253 259.6'''
SJ=[('errand boy, ordinary labourer, loader (passenger)',"garçon de course, gardien non logé, manœuvre ordinaire, chargeur (voyageurs)"),
('housed watchman, specialised labourer, vehicle washer','gardien logé, manœuvre spécialisé, laveur de pièces, laveur de voiture'),
('semi-skilled worker, greaser, assistant storekeeper, parcels delivery man','demi-ouvrier, graisseur, aide-magasinier, livreur de messageries'),
('telephone operator, loader, delivery helper','téléphoniste, chargeur, convoyeur'),
('typist, delivery man-collector, ticket clerk, conductor','dactylographe, livreur-encaisseur, guichetier, receveur'),
('copying clerk, worker 2nd category, storekeeper 2nd category, tourist-car driver','employé aux écritures, ouvrier 2e catégorie, magasinier 2e catégorie, conducteur des voitures de tourisme'),
('shorthand typist, driver under 4 tonnes, station head 3rd category','sténo-dactylographe, chauffeur de moins de 4 t, chef de station 3e catégorie'),
('secretary, bookkeeper, worker 1st category, storekeeper 1st category, station head 2nd category','secrétaire-sténo, teneur de livres, ouvrier 1re catégorie, magasinier 1re catégorie, chef de station 2e catégorie'),
('top-grade worker, head storekeeper, driver 4 to 10 tonnes, station head 1st category','ouvrier hors catégorie, magasinier-chef, chauffeur de 4,1 à 10 t, chauffeur-mécanicien de moins de 4 t, chef de station 1re catégorie'),
('accountant-cashier, workers\' brigade leader, driver over 10 tonnes, bus driver',"comptable-caissier, brigadier d'ouvrier, chauffeur plus de 10 t, chauffeur-mécanicien, conducteur"),
('head cashier, foreman 2nd category, long-distance driver','caissier principal, contremaître de 2e catégorie, conducteur grand routier, conducteur de grandes lignes, conducteur-receveur'),
('group head, foreman 1st category, agency head 2nd category, road inspector',"chef de groupe, contremaître de 1re catégorie, chef d'agence de 2e catégorie, contrôleur de route"),
('office head, chief foreman, agency head 1st category, chief inspector',"chef de bureau, contremaître principal, chef d'agence de 1re catégorie, contrôleur principal")]
t=doc('Règlement de salaires','1956-03-01','1956-03-02',18,'1956-03-02',275)
for s,((j,fr),l) in enumerate(zip(SJ,SC.split('\n')),1):
    v=l.split(); assert len(v)==9
    for e,x in enumerate(v,1):
        assert abs(float(x)-float(v[0])*[1,1.02,1.04,1.06,1.08,1.1,1.12,1.15,1.18][e-1])<.11,(s,e)
        add(t,series='wage_scale',sector='road transport',region='whole country',job=j,job_fr=fr,staff_group=f'scale {s}, step {e}',measure='index',pay_basis='hourly',value=float(x),unit='index (100 = 1.15 x minimum hourly wage of a building labourer in Tunis)',rate_base='index',note='one step every three years'+('; 107.2 in the text, corrected to 109.2 in issue 29 of 1956' if (s,e)==(2,3) else ''))
# wholesale-market porters, 1967 and 1970 (the regulation of 1970 replaces the amounts by a share of the value sold)
t=doc('Décret n° 67-424','1967-12-07','1967-12-15',51,'1967-12-08',1533)
for j,fr,v,u in (('porter, per crate up to 15 kg','portefaix, par cageot, maximum 15 kg',22,'crate'),
('porter, per box up to 35 kg','portefaix, par caisse ou casier, maximum 35 kg',35,'box'),
('porter, per sack up to 50 kg','portefaix, par sac, maximum 50 kg',36,'sack'),
('porter, per 100 kg in bulk','portefaix, par 100 kg, produits en vrac',72,'100 kg'),
('porter, per small box (strawberries)','portefaix, par petite boîte (fraises)',4,'box'),
('porter, per bunch of 1 kg (asparagus)','portefaix, par botte de 1 kg (asperges)',4,'bunch'),
('porter, per kg of okra','portefaix, par kilogramme de gombo',4,'kg'),
('porter, per dozen artichokes sold at up to 0.050 dinar',"portefaix, par douzaine d'artichauts, jusqu'à 50 millimes la douzaine",3,'dozen'),
('porter, per dozen artichokes sold at 0.051 to 0.100 dinar',"portefaix, par douzaine d'artichauts, de 51 à 100 millimes",4,'dozen'),
('porter, per dozen artichokes sold at 0.101 to 0.200 dinar',"portefaix, par douzaine d'artichauts, de 101 à 200 millimes",7,'dozen'),
('porter, per dozen artichokes sold at 0.201 to 0.300 dinar',"portefaix, par douzaine d'artichauts, de 201 à 300 millimes",9,'dozen'),
('porter, per dozen artichokes sold at 0.301 to 0.400 dinar',"portefaix, par douzaine d'artichauts, de 301 à 400 millimes",11,'dozen'),
('porter, per dozen artichokes sold above 0.400 dinar',"portefaix, par douzaine d'artichauts, au-dessus de 400 millimes",13,'dozen')):
    add(t,series='wage_regulation',sector='market porters',region='Tunis and Sousse',job=j,job_fr=fr,staff_group='workers',measure='minimum',pay_basis='piece',value=v/1000,unit='TND/'+u,rate_base='current',note='due by the seller and again by the buyer; includes social contributions, paid leave and work clothes; replaces the regulations of 19 and 26 November 1956')
t=doc('Décret n° 70-573','1970-11-20','1970-12-01',53,'1970-11-24',1568)
for j,fr,v in (('porter, vegetables and fruit','portefaix, légumes et fruits',2.5),('porter, fish, molluscs and crustaceans','portefaix, poissons, mollusques et crustacés',.5),('porter, poultry and eggs','portefaix, produits de basse-cour (volailles, œufs)',.25)):
    add(t,series='wage_regulation',sector='market porters',region='Tunis and Sousse',job=j,job_fr=fr,staff_group='workers',measure='maximum',pay_basis='piece',value=v,unit='percent of the gross value sold',rate_base='current',note='due by the seller and again by the buyer; includes social contributions, paid leave and work clothes')
# contract staff of the state broadcaster, dinars a year, from the last step down to the first; "after n months" splits the first step
RTT='broadcasting (state radio and television)'
def staff(d,rows):
    for pg,j,fr,v in rows:
        v=v.split(); m=[x for x in v if ':' in x]; v=[x for x in v if ':' not in x]; top=len(v)+bool(m)
        steps=[(f'step {top-i}',x) for i,x in enumerate(v)]+[('step 1, '+(f'after {x[1:].split(":")[0]} months' if x[0]=='>' else f'under {x[1:].split(":")[0]} months'),x.split(':')[1]) for x in m]
        for g,x in steps: add({**d,'jort_page':pg},series='public_sector_scale',sector=RTT,region='whole country',job=j,job_fr=fr,staff_group=g,measure='wage',pay_basis='yearly',value=float(x),unit='TND/year',rate_base='current',note='printed 1.180, perhaps for 1.080 as for the director' if (j,g)==('presenter','step 7') else '')
staff(doc('Arrêté du 23 décembre 1958','1958-12-23','1959-01-01',102,'1958-12-26',1250),[
(1250,'chief editor','rédacteur en chef','1560 1380 1200'),
(1250,'editorial secretary','secrétaire de rédaction','1152 1056 960'),
(1250,'journalist','journaliste','960 900 840 780 720 660 >24:600 >12:528 >6:492 <6:456'),
(1250,'presenter','présentateur-animateur','1180 972 888 804 720 660 >18:600 >6:540 <6:480'),
(1250,'director','réalisateur','1080 972 888 804 720 660 >18:600 >6:540 <6:480'),
(1250,'announcer','speaker','1080 880 800 720 640 560 480'),
(1250,'general stage manager','régisseur général','1080 1020 960 900 840 780 720'),
(1251,'stage manager','régisseur','840 780 720 660 600 540 480'),
(1251,'orchestra conductor',"chef d'orchestre",'1080 1020 960 900'),
(1251,'choir master','chef de chœur','1080 1020 960 900'),
(1251,'musician, 1st category','musicien de 1re catégorie','840 780'),
(1251,'musician, 2nd category','musicien de 2e catégorie','720 660 600 540 480'),
(1251,'chorister, 1st category','choriste de 1re catégorie','840 780'),
(1251,'chorister, 2nd category','choriste de 2e catégorie','720 660 600 540 480'),
(1251,'actor, 1st category','acteur de 1re catégorie','840 780'),
(1251,'actor, 2nd category','acteur de 2e catégorie','720 660 600 540 480')])
staff(doc('Décret n° 67-67','1967-02-27','1967-03-03',10,'1967-03-03',347),[
(347,'deputy chief editor','rédacteur en chef adjoint','1356 1176 1080'),
(347,'reporter','journaliste reporter','1274 1190 1106 1022 938 854 770'),
(347,'production assistant','assistant de production','600 540 480 420 360'),
(347,'musician, 3rd category','musicien de 3e catégorie','600 540 480 420 360')])
# manual workers of the state, municipalities and administrative public bodies: 10 categories x 12 steps, dinars a month
SW='''25 26.25 27.5 28.75 30 31.25 32.5 33.75 35 36.25 37.5 38.75
30 31.5 33 34.5 36 37.5 39 40.5 42 43.5 45 46.5
35 36.75 38.5 40.25 42 43.75 45.5 47.25 49 50.75 52.5 54.25
42.5 44.625 46.75 48.775 50.9 53.025 55.15 57.275 59.4 61.525 63.65 65.775
47.5 49.875 52.25 54.625 57 59.375 61.75 64.125 66.5 68.875 71.25 73.625
52.5 55.125 57.75 60.375 63 65.625 68.25 70.875 73.5 76.125 78.75 81.375
57.5 60.375 63.25 66.125 69 71.875 74.75 77.625 80.5 83.375 86.25 89.125
65 68.25 71.5 74.75 78 81.25 84.5 87.75 91 94.25 97.5 100.75
70 73.5 77 80.5 84 87.5 91 94.5 98 101.5 105 108.5
75 78.75 82.5 86.25 90 93.75 97.5 101.25 105 108.75 112.5 116.25'''
t=doc('Décret n° 73-385','1973-08-10','1973-07-01',31,'1973-08-24',1308)
for i,l in enumerate(SW.split('\n')):
    v=[float(x) for x in l.split()]; c='I II III IV V VI VII VIII IX X'.split()[i]; assert len(v)==12
    for e,x in enumerate(v,1):
        # step e pays 5 % of the first step more than step e-1; category IV is printed 0.100 lower from step 4 on, in the daily table too
        off=.1 if c=='IV' and e>3 else 0
        assert abs(x-v[0]*(1+.05*(e-1))+off)<1e-6,(c,e)
        add(t,series='public_sector_scale',sector='manual workers of the state and public bodies',region='whole country',job=f'manual worker, category {c}',job_fr=f'personnel ouvrier, catégorie {c}',staff_group=f'step {e}',measure='wage',pay_basis='monthly',value=x,unit='TND/month',rate_base='current',note='printed 0.100 below 0.250 dinar x index' if off else '')
# practical-work instructors of the University of Tunis; decree 67-131 (JORT 19 of 1967, p. 572) makes the rates effective from 1 October 1966
add(doc('Décret n° 62-160','1962-05-07','1962-01-01',24,'1962-05-08',545),series='public_sector_scale',sector='University of Tunis',region='whole country',job='practical-work instructor',job_fr='moniteur des travaux pratiques',staff_group='all faculties',measure='wage',pay_basis='monthly',value=10.0,unit='TND/month',rate_base='current',note='part-time; paid from taking up the post to 30 June; faint print')
t=doc('Décret n° 67-21','1967-01-21','1966-10-01',5,'1967-01-31',102)
for g,v,h in(('Faculty of Medicine, first two years',20,15),('Faculty of Medicine, after two years',30,15),('other faculties',10,10)):
    add(t,series='public_sector_scale',sector='University of Tunis',region='whole country',job='practical-work instructor',job_fr='moniteur des travaux pratiques',staff_group=g,measure='wage',pay_basis='monthly',value=float(v),unit='TND/month',rate_base='current',note=f'part-time: {"at least " if h==15 else ""}{h} hours a week; paid from taking up the post to 30 June')
# substitute teachers in primary schools
t=doc('Décret n° 71-247','1971-06-18','1970-10-01',27,'1971-06-25',777)
for j,fr,v in(('substitute primary teacher','instituteur suppléant',2.133),('substitute monitor, 1st category','moniteur de 1re catégorie, suppléant',1.850),('substitute monitor, 2nd category','moniteur de 2e catégorie, suppléant',1.602)):
    add(t,series='public_sector_scale',sector='public primary schools',region='whole country',job=j,job_fr=fr,measure='wage',pay_basis='daily',value=v,unit='TND/day',rate_base='current',note='1/30 of the monthly pay of an interim teacher, provisional allowance included')
print(len(R))
if __name__=='__main__':
    w=csv.DictWriter(open(HERE+'/early_wages.csv','w',newline=''),F,lineterminator='\n');w.writeheader();w.writerows(R)
