"""1974-77 conventions (and private education 1985), typed from the scans. Rows are given by the rule they follow
(start + step, or start x (1 + rate x j)) with the cells printed otherwise listed as {echelon position: printed value}."""
from decimal import Decimal as D, ROUND_HALF_UP
T={}  # sector -> dict(meta, grids)
def q(x,u): return x.quantize(D(u),ROUND_HALF_UP)
def st(a,s,n,last=None): r=[D(str(a))+D(str(s))*j for j in range(n)]; return r[:-1]+[D(str(last))] if last is not None else r
def pc(a,r,n,u='0.001'): return [q(D(str(a))*(1+D(str(r))*j/100),u) for j in range(n)]
def ls(s): return [None if x=='-' else D(x) for x in s.split()]
class Row:
    def __init__(s,v,o=None,t=()): s.v=list(v); s.rule=list(v); s.o=o or {}; s.t=t
    def cells(s,dec):
        out=[]
        for j,x in enumerate(s.v,1):
            if j in s.o: out.append(fmt(D(str(s.o[j])),dec)+'*')
            else: out.append('-' if x is None else fmt(x,dec)+('~' if j in s.t else ''))
        return out
def fmt(x,dec):
    if dec=='m': return f'{x:.3f}'
    return f'{x.normalize():f}'
def g(sec,page,jp,basis,eff,rows,**k): T.setdefault(sec,dict(grids=[]))['grids'].append(dict(page=page,jp=jp,basis=basis,eff=eff,rows=rows,**k))
def meta(sec,**k): T.setdefault(sec,dict(grids=[])).update(k)
R=Row
def rows(*a): return [x if isinstance(x,Row) else Row(x) for x in a]
E74='1974-06-01'
meta('petroleum_distribution',pdf='fr_1975_021',signed='1975-01-16',approved='1975-03-12',no=21,date='1975-03-28')
g('petroleum_distribution',13,595,'monthly',E74,rows(*[pc(a,5,13) for a in (30,34,39,44,48,58,50,65,95,120,150,190,240)]),cols='— 1 2 3 4 5 6 7 8 9 10 11 12',stay='1 1 2 2 2 2 2 2 3 3 3 3 -')
meta('coffee_roasting',pdf='fr_1975_025',signed='1975-01-16',approved='1975-03-12',no=25,date='1975-04-15')
g('coffee_roasting',17,735,'hourly',E74,rows(st(130,7,13),st(145,8,13),st(156,8,13),st(170,9,13),st(200,10,13)),stay=' '.join('2'*13))
meta('soft_drinks',pdf='fr_1975_029',signed='1975-01-16',approved='1975-03-12',no=29,date='1975-04-29')
g('soft_drinks',26,868,'hourly',E74,rows(st(130,6,11),st(140,6,11),st(155,7,11),st(170,7,11),st(195,8,11)),stay='1 2 2 2 2 2 3 3 3 3 3')
g('soft_drinks',27,869,'monthly',E74,rows(*[pc(a,4,11) for a in (31,36,41,80,100,200)]),stay='1 2 2 2 2 2 3 3 3 3 3')
meta('leather',pdf='fr_1975_033',signed='1975-01-16',approved='1975-03-29',no=33,date='1975-05-16')
g('leather',21,1035,'hourly',E74,rows(pc(130,2,30,'0.1'),pc(150,2,30,'0.1'),R(pc(175,2,30,'0.1'),{14:220.7}),pc(195,2,30,'0.1'),R(pc(215,2,30,'0.1'),{2:210.3})),cols=' '.join(map(str,range(30))),dec=1,seniority='Confirmation | 2ème année | '+' | '.join(map(str,range(2,30))))
def lm(b): return [q(D(b)*(1+D('0.02')*j),'0.001') for j in range(25)]+[q(D(b)*(D('1.48')+D('0.03')*j),'0.001') for j in range(1,5)]
g('leather',24,1038,'monthly',E74,rows(*[R(lm(b),{13:84.920} if b==68 else {}) for b in (24,28,33,38,45,52,60,68,78,88,102,116,144,162)]))
meta('confectionery',pdf='fr_1975_047',signed='1975-04-29',approved='1975-06-19',no=47,date='1975-07-08')
g('confectionery',22,1464,'hourly',E74,rows(*map(ls,('135 139 143 151 159 167 175 183 191 199 207 216 224','150 155 159 168 177 186 195 204 213 222 231 240 249','165 170 175 185 195 205 215 225 235 245 255 264 275','185 191 196 207 218 229 240 251 262 273 284 296 308'))),stay='stage 1 2 2 2 2 2 2 2 2 3 3 3')
cm=lambda b:[q(D(b)*D(m),'0.001') for m in ['1','1.03']+[f'{1.06+.06*j:.2f}' for j in range(11)]]
g('confectionery',22,1464,'monthly',E74,rows(cm(30),cm(35),R(cm(38),{12:66.800}),cm(42),cm(60),cm(80)),stay='- 1 2 2 2 2 2 2 2 2 2 3 3')
meta('knitwear_clothing',pdf='fr_1975_051',signed='1975-04-29',approved='1975-06-19',no=51,date='1975-07-25',com='# Effective date: article 53 (1er juin 1974). The last column of the hourly table is thin on the scan (~).')
ks='1 | 2 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 25'
g('knitwear_clothing',16,1562,'hourly',E74,rows(*[R(ls(x),{},(14,)) for x in ('130 137 143 150 156 163 170 176 183 189 196 202 209 215','150 158 165 173 180 188 195 203 210 218 225 233 240 248','173 182 190 199 207 216 225 233 241 250 259 267 277 286','200 210 220 230 240 250 260 270 280 290 300 310 320 330','230 242 253 265 276 289 300 312 324 336 347 359 369 380','265 279 292 305 319 332 345 359 372 385 399 412 425 437')]),seniority=ks)
KB=(27.040,29.120,33.280,37.440,41.600,47.840,62.400,68.440,74.880,79.140,83.200,87.360,93.600,99.840,110.240,120.640,131.040,156.000)
kn=[pc(b,5,14) for b in KB]
kn=[R(x) for x in kn]; kn[0].o={13:43.284}; kn[2]=R(ls('33.280 34.944 36.588 38.232 39.876 41.250 43.164 44.808 46.452 48.096 49.740 51.384 53.028 54.912'),{6:41.250}); kn[9].o={4:91.110}; kn[11].o={14:144.114}
g('knitwear_clothing',19,1565,'monthly',E74,kn,seniority=ks)
meta('dairy',pdf='fr_1975_055',signed='1975-04-29',approved='1975-06-19',no=55,date='1975-08-19')
ds='1 | 2 | 3/4 | 5/6 | 7/8 | 9/10 | 11/12 | 13/14 | 15/16 | 17/18 | 19/20 | 21/22 | 23/24 | 25/26'; dy='1 1'+' 2'*12
g('dairy',32,1734,'monthly',E74,rows(*[pc(a,5,14) for a in (50,60,80,90,120,135,150,190)]),group='maitrise',tpl=(8,14),seniority=ds,stay=dy)
g('dairy',32,1734,'hourly',E74,rows(st(140,7,14),*map(ls,('155 163 171 179 187 195 203 211 219 227 235 242 249 256','170 179 187 196 204 213 221 230 238 247 255 264 272 281','185 194 203 212 221 230 240 249 258 267 276 285 295 305','225 236 247 258 269 280 291 302 313 324 336 348 360 371','265 278 291 304 317 330 343 356 369 382 395 409 423 437'))),group='execution',regime=48,seniority=ds,stay=dy)
g('dairy',32,1734,'monthly',E74,rows(*[pc(a,5,14) for a in (30,33,36,38,42,48,52,58,80,110,150,190)]),tpl=(12,14),seniority=ds,stay=dy)
meta('hotels',pdf='fr_1975_056',signed='1975-04-29',approved='1975-07-17',no=56,date='1975-08-22',com="# The wages do not include the attendance allowance (indemnité de présence) of 2.080 dinars a month.")
g('hotels',15,1769,'monthly',E74,rows(*[pc(a,5,13) for a in (100,80,65,53,48,38,34,29)],st(27.040,1.360,13)),cols='1 2 3 4 5 6 7 8 9 10 11 12 —',stay='1 2 2 2 2 2 2 2 3 3 3 3 -',seniority='1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 18 | 21 | 24 | 27 | -')
meta('building_materials_industry',pdf='fr_1975_058',signed='1975-04-29',approved='1975-06-19',no=58,date='1975-09-02',com='# Effective date as corrected by the erratum of JORT 80 of 21 December 1976. The second band is printed "0 à 3" in the monthly table.')
bh=(130,145,170,195,220,245,270,330,370,420,480); bo={2:{4:200},5:{6:318}}
bs='0 à 1 | 1 à 3 | 3 à 5 | 5 à 7 | 7 à 9 | 9 à 12 | 12 à 15 | 15 à 18 | 18 à 21 | 21 à 24 | 24 à 27'
g('building_materials_industry',20,1862,'hourly',E74,[R(pc(b,6,11,'1'),bo.get(i)) for i,b in enumerate(bh)],seniority=bs)
bm=[[q((D(str(bo.get(i,{}).get(j+1))) if bo.get(i,{}).get(j+1) else pc(b,6,11,'1')[j])*D('0.208'),'0.001') for j in range(11)] for i,b in enumerate(bh)]
g('building_materials_industry',20,1862,'monthly',E74,[R(x,{7:137.824} if i==10 else {}) for i,x in enumerate(bm)]+[R(pc(b,6,11),o) for b,o in ((112.320,{}),(126.5,{}),(139.15,{8:197.539}),(170.2,{}),(200.24,{9:269.355}))],seniority=bs)
meta('soap_oil_refining',pdf='fr_1975_058',signed='1975-04-29',approved='1975-08-04',no=58,date='1975-09-02')
ss='1 | 2 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21'
g('soap_oil_refining',26,1868,'hourly',E74,rows(*map(ls,('130 137 143 150 156 163 169 176 182 189 195 202','143 150 157 164 171 178 186 193 200 207 214 222','156 164 172 180 187 195 203 211 218 226 234 242','176 185 194 202 211 220 229 238 246 255 264 273','196 206 216 225 235 245 255 265 274 284 294 304'))),lab='I II III IV V'.split(),seniority=ss)
g('soap_oil_refining',26,1868,'monthly',E74,rows(*[pc(a,5,12) for a in (50,60,65,90,140)],R(pc(180,5,12),{10:262.0}),pc(240,5,12)),seniority=ss)
meta('food_canning',pdf='fr_1975_059',signed='1975-04-29',approved='1975-07-17',no=59,date='1975-09-05')
two=' '.join('2'*13)
g('food_canning',16,1902,'monthly',E74,rows(*[pc(a,6,13) for a in (35,45,60,80,120)]),stay=two)
g('food_canning',17,1903,'hourly',E74,rows(st(135,8,13),st(145,9,13),st(165,10,13),st(185,11,13),st(205,12,13)),stay=two)
meta('footwear',pdf='fr_1975_062',signed='1975-04-29',approved='1975-07-17',no=62,date='1975-09-19',com="# One year in each echelon. The monthly wages include the cost-of-living allowance (indemnité de cherté de vie) and exclude the half-day bonus.\n# The monthly table runs over pages 23 (echelons 1-15) and 24 (16-30).")
g('footwear',22,2004,'hourly',E74,rows(*map(ls,('133 136 139 '+' '.join(str(141+2*j) for j in range(27)),'143 146 149 152 155 157 159 162 164 167 '+' '.join(str(169+2*j) for j in range(20)),'157 159 162 164 167 169 172 174 177 179 182 184 187 189 192 194 197 199 202 204 207 209 212 214 217 219 222 224 227 229','170 174 178 180 183 185 188 190 193 196 199 201 204 206 209 211 214 216 219 221 224 226 229 231 234 236 239 241 244 246')),st(190,3,30),ls('210 214 218 222 226 230 233 237 240 244 247 251 254 257 '+' '.join(str(260+3*j) for j in range(16)))))
fo={1:{28:43.920},7:{28:71.025},8:{8:64.4},13:{10:121.340,23:143.620},14:{10:136.140,17:149.750}}
g('footwear',23,2005,'monthly',E74,[R(st(a,s,30),fo.get(i)) for i,(a,s) in enumerate(((29,.45),(31,.48),(32,.5),(36,.56),(38,.59),(40,.62),(45,.7),(50,.775),(58,.9),(65,1.01),(73,1.13),(84,1.3),(94,1.46),(107,1.66),(120,1.86),(135,2.1)))],split=(15,24,2006))
meta('press',pdf='fr_1975_078',signed='1975-07-24',approved='1975-11-20',no=78,date='1975-11-25')
g('press',33,2539,'hourly','1975-01-01',[R(st(a,s,14),o) for a,s,o in ((167,12,0),(189,13,0),(218,15,0),(247,17,0),(276,19,0),(305,18,0),(334,20,0),(363,22,0),(406,20,0),(442,22,0),(479,24,0),(522,21,{2:503}),(566,23,0),(609,24,0),(667,27,0),(718,29,0),(769,31,0),(819,33,0),(863,35,0),(914,37,{9:1209}))],stay='1'+' 2'*13,seniority=' | '.join(map(str,range(1,26,2)))+' | -')
meta('flour_mills',pdf='fr_1975_082',signed='1975-07-24',approved='1975-11-20',no=82,date='1975-12-12')
g('flour_mills',30,2656,'hourly','1975-01-01',rows(*[pc(a,5,14,'0.1') for a in (140,160,180,200,250)]),dec=1,stay='- 1'+' 2'*12)
g('flour_mills',32,2658,'monthly','1975-01-01',rows(*[pc(a,5,14) for a in (35,42,50,52,55,65,67,70,80,100)],R(pc(130,5,14),{2:136.0})),stay='- 1'+' 2'*12)
meta('paint',pdf='fr_1975_084',signed='1975-07-24',approved='1975-11-20',no=84,date='1975-12-19',com="# In the table of administrative staff the first printed column is out of step from Chauffeur tourisme to Comptable: 40.000 is printed once too\n# often and 120.000 is missing, so that the first wage belongs to the row above. The first wages are kept as printed and marked *.\n# Echelon 13 is 1.65 x the starting wage. The row 'Chef de groupe et chef service adjoint' is printed without wages.\n# I;Manœuvre, echelon 8 of the hourly wages is lost in the print; 179.35 is what the even steps give.")
pl=['I;Manœuvre','I;Aide-ouvrier','II;Ouvrier','II;Ouvrier qualifié','II;Ouvrier spécialisé','II;Ouvrier hautement qualifié']
PX=[('130 137.05 143.10 151.15 158.20 165.25 172.30 179.35 186.40 193.45 200.50 207.55 214.80',{3:143.1},(8,)),('156 164.45 172.90 181.35 189.80 198.25 206.70 215.15 223.60 232.05 240.50 248.95 257.40',{},()),('208 219.30 230.50 241.80 253.10 264.35 275.60 286.80 298.20 409.40 320.70 332 343.2',{10:409.4},()),('239.20 252.2 265.10 278.10 291 304 317 330 342.90 355.85 368.80 381.85 394.70',{},()),('270.40 285.05 299.7 314.35 329 343.65 358.30 372.95 387.6 402.25 416.90 431.55 446.20',{},()),('318.5 335.70 352.9 370.15 387.3 404.5 421.70 438.90 456.10 473.30 490.50 507.70 525.70',{},())]
g('paint',19,2757,'hourly','1975-01-01',[R(ls(a),o,t) for a,o,t in PX],group='execution',dec=2)
g('paint',19,2757,'monthly','1975-01-01',rows(*map(ls,('22.516 23.787 24.785 26.179 27.400 28.621 29.842 31.063 32.284 33.506 34.727 35.948 37.169','27.019 28.483 29.946 31.410 32.873 34.337 35.800 37.264 38.728 40.191 41.655 43.118 44.582','36.026 37.983 39.923 41.880 43.837 45.785 47.734 49.691 51.648 53.588 55.545 57.502 59.442','41.429 43.681 45.915 48.167 50.401 52.653 54.904 57.156 59.390 61.633 63.876 66.119 68.362')),R(ls('46.833 49.371 51.908 54.445 56.983 59.520 62.058 64.595 67.132 69.670 70.207 74.744 77.282'),{11:70.207}),ls('55.205 58.186 61.168 64.149 67.130 70.112 73.093 76.075 79.056 82.037 85.018 88.000 91.120')),group='execution')
def pa(f,s2,s,l,bad=False,o=None):
    v=[D(str(f))]+[D(str(s2))+D(str(s))*j for j in range(11)]+[D(str(l))]; o=dict(o or {})
    if bad: o[1]=f
    return R(v,o)
P63=(63.25,3.25,99); P52=(52.71,2.71,82.5); P68=(68.52,3.52,107.25); P94=(94.875,4.875,148.5); P105=(105.415,5.415,165)
PA=[('Gardien',pa(29,30.57,1.57,47.85)),('Garçon de bureau',R(st(30,1.625,13))),('Garçon de magasin',R(st(30,1.625,13))),('Garçon de courses',R(ls('32.000 33.737 35.470 37.205 38.940 40.675 42.410 44.145 45.880 47.625 49.350 51.085 52.800'))),
('Téléphoniste standard',pa(34,35.84,1.84,56.1)),('Employé aux écritures 1er degré',pa(37,39.005,2.005,61.05,o={5:52.320})),('Livreur',R(ls('33 34.790 36.580 38.370 40.160 41.950 43.735 45.520 47.305 49.090 50.875 52.660 54.450'))),
('Aide-magasinier',pa(34,35.84,1.84,56.1)),('Employé aux écritures 2ème degré',pa(43,45.33,2.33,70.95)),('Dactylo facturier',R(st(42,2.275,13))),('Dactylo 1er degré',pa(45,47.44,2.44,74.25)),('Mécanographe 1er degré',pa(50,*P52)),
('Aide-mécanicien',pa(40,42.165,2.165,66)),('Chauffeur tourisme',pa(40,*P52,True)),('Chauffeur poids lourds',pa(50,*P63,True)),('Chauffeur livreur',pa(60,*P63)),('Contremaître adjoint',pa(60,*P52,True)),('Aide-comptable 1er degré',pa(50,57.98,2.98,90.75,True)),
('Aide-magasinier 2ème degré',pa(55,*P63,True)),('Vendeur',pa(60,*P63)),('Aide-comptable 2ème degré',pa(60,*P63)),('Dactylo 2ème degré',pa(60,*P68,True)),('Mécanographe 2ème degré',pa(65,*P68)),('Sténo-dactylo',pa(65,73.79,3.79,115.5,True)),
('Contremaître',pa(70,79.065,4.065,123.75,True)),('Caissier',pa(75,*P94,True)),('Mécano-comptable',pa(90,*P94)),('Magasinier',pa(90,*P105,True)),('Mécanicien',pa(100,*P105)),('Secrétaire de direction',pa(100,*P105)),('Agent supérieur',pa(100,*P105)),('Comptable',pa(100,126.5,6.5,198,True)),('Chef de service',pa(180,189.75,9.75,297,o={11:277.75}))]
g('paint',19,2757,'monthly','1975-01-01',[r for _,r in PA],lab=[l for l,_ in PA])
meta('building_materials_trade',pdf='fr_1976_004',signed='1975-09-06',approved='1975-12-24',no=4,date='1976-01-16',com='# The rise of decree 75-357 of 3 June 1975 is not in the grid (footnote).')
by='1 1 1 2 2 2 3 3 3 3 3 3'; bs2='0-1 | 1-2 | 2-3 | 3-5 | 5-7 | 7-9 | 9-12 | 12-15 | 15-18 | 18-21 | 21-24 | 24-27'
g('building_materials_trade',34,146,'hourly','1975-01-01',rows(ls('130 140 151 161 172 182 192 203 213 224 234 244'),ls('150 162 174 186 198 209 222 233 246 257 269 281')),stay=by,seniority=bs2)
g('building_materials_trade',34,146,'monthly','1975-01-01',rows(st(23,1.84,12),*map(ls,('26.450 28.635 30.705 32.890 34.960 37.030 39.215 41.285 43.470 45.540 47.610 49.795','29.900 32.315 34.730 37.145 39.560 41.860 44.275 46.690 49.105 51.510 53.820 56.235')),st(34.5,2.76,12),*map(ls,('39.790 43.010 46.230 49.335 52.555 55.775 58.880 62.100 65.320 68.425 71.645 74.865','44.850 48.530 52.095 55.660 59.225 62.790 66.470 70.035 73.600 77.165 80.730 84.410','52.900 57.155 61.410 65.665 69.920 74.060 78.315 82.570 86.825 91.080 95.220 99.475','58.190 62.905 67.505 72.220 76.820 81.535 86.135 90.850 95.450 100.165 104.765 109.480','63.480 68.540 73.715 78.775 83.835 88.895 93.955 99.130 104.190 109.250 114.310 119.370','71.300 77.050 82.800 88.435 94.185 99.820 105.570 111.320 116.955 122.705 128.340 134.090','78.430 84.755 90.965 97.290 103.615 109.825 116.150 122.360 128.685 134.895 141.220 147.430','85.560 92.460 99.245 106.145 112.930 119.830 126.615 133.515 140.300 147.200 154.100 160.885','94.300 101.890 109.480 116.955 124.545 132.020 139.610 147.200 154.675 162.265 169.740 177.330','103.730 112.010 120.405 128.685 136.965 145.245 153.525 161.805 170.200 178.480 186.760 195.040','113.160 122.245 131.330 140.300 149.385 158.470 167.555 176.525 185.610 194.695 203.780 212.750')),st(126.5,10.12,12),*map(ls,('139.150 150.305 161.460 172.615 183.770 194.810 205.965 217.120 228.275 239.430 250.470 261.625','151.800 163.990 176.180 188.255 200.445 212.520 224.710 236.900 248.975 261.165 273.240 285.430','170.200 183.885 197.455 211.140 224.710 238.280 251.965 265.535 279.220 292.790 306.360 320.045','187.220 202.285 217.235 232.185 247.135 262.200 277.150 292.100 307.050 322.000 337.065 352.015'))),stay=by,seniority=bs2)
meta('foundry_mechanical',pdf='fr_1976_005',signed='1975-07-24',approved='1975-12-11',no=5,date='1976-01-23',com='# Two cells of the monthly table are given as corrected by the erratum of JORT 80 of 21 December 1976, p. 3083: 2, echelon 9 = 46.590 (first\n# printed 46.598) and 16, echelon 3 = 144.144 (first printed 144.194).')
FB=(27.040,29.120,33.280,37.440,41.600,47.840,62.400,68.640,74.880,79.040,83.200,87.360,93.600,99.840,110.240,120.640,131.040,156.000,187.200)
fm=[R(pc(b,5,11)) for b in FB]; fm[0].o={2:28.398}; fm[2].o={9:46.590}; fm[7].o={1:68.040}; fm[17].o={9:218.406}
g('foundry_mechanical',43,203,'hourly','1975-01-01',rows(*map(ls,('135 142 148 155 162 169 175 182 189 196 202','150 158 165 173 180 188 195 203 210 218 225')),R(ls('170 179 187 196 204 212 221 230 238 248 255'),{10:248}),*map(ls,('185 194 204 213 223 232 241 250 259 268 278','215 226 236 247 258 269 280 290 301 312 323')),st(240,12,11),st(280,14,11)),seniority='0-2 | 2-4 | 4-6 | 6-8 | 8-10 | 10-12 | 12-14 | 14-17 | 17-20 | 20-23 | +23')
g('foundry_mechanical',44,204,'monthly','1975-01-01',fm,seniority='0/2 | 2/4 | 4/6 | 6/8 | 8/10 | 10/12 | 12/14 | 15/17 | 18/20 | 21/23 | +26')
meta('metal_construction',pdf='fr_1974_072',signed='1974-07-26',approved='1974-08-29',no=72,date='1974-11-26',com='# Effective date: 1 May 1974, one month before the other conventions of the first round.')
ms='0/2 | 2/4 | 4/6 | 6/8 | 8/10 | 10/12 | 12/15 | 15/18 | 18/21 | 21/24 | +24'
mm=[R(pc(b,5,11)) for b in FB]; mm[0].o={2:28.398}; mm[7].o={1:68.040}; mm[17].o={9:218.406}
g('metal_construction',31,2595,'hourly','1974-05-01',rows(ls('130 137 143 150 156 163 169 176 182 189 195'),ls('145 152 160 167 174 181 189 196 203 210 218'),st(160,8,11),st(180,9,11),R(st(200,10,11),{6:260}),ls('230 242 253 265 276 288 299 311 322 334 345'),st(260,13,11)),group='execution',regime=48,seniority=ms)
g('metal_construction',31,2595,'monthly','1974-05-01',mm,regime=48,seniority=ms)
meta('insurance',pdf='fr_1976_007',signed='1975-07-24',no=7,date='1976-01-30',com='# First convention of the sector, before the one of 1982 (JORT 74 of 1983); not in the list of the sector page. The approval date is not in the issue.\n# VI (4;و;4), echelon 9 is given as corrected by the erratum of JORT 80 of 1976 (first printed 109.680). The second table of the page is a grid of index\n# points, not of wages. Category XIV is printed XVI.')
IS=[(207900,16200),(195750,16200),(183600,16200),(170100,13500),(157950,13500),(145800,13500),(135000,11340),(126900,11340),(118800,11340),(105300,9450),(98550,9450),(91800,9450),(81000,7560),(75600,7560),(70200,7560),(64800,6210),(59400,6210),(54000,6210),(48600,4590),(43200,4590),(37800,4590)]
io={8:{9:209.250},20:{9:74.720}}
g('insurance',13,279,'monthly','1975-01-01',[R(st(D(a)/1000,D(s)/1000,12),io.get(i)) for i,(a,s) in enumerate(IS)],seniority='0-1 | 1-2 | 2-3 | 3-4 | 4-6 | 6-8 | 8-10 | 10-13 | 13-16 | 16-19 | 19-23 | 23-27',stay='1 1 1 1 2 2 2 3 3 4 4 4',drop=18)
meta('bakeries',pdf='fr_1976_047',signed='1976-05-11',approved='1976-07-12',no=47,date='1976-07-20',com='# The rows of both tables are printed without labels: the first takes the category numbers of the later grids, the second the order of printing.')
g('bakeries',38,1748,'monthly','1976-01-01',[R(st(a,s,13),o) for a,s,o in ((30.160,1.206,0),(32.080,1.283,0),(37.080,1.483,0),(38,1.52,{9:50.260}),(40,1.6,0),(53,2.12,0),(73,2.92,0),(105,4.2,0))],stay='1'+' 2'*12)
g('bakeries',38,1748,'hourly','1976-01-01',rows(*[st(a,s,13) for a,s in ((290,12),(330,13),(460,18),(370,15),(520,21),(400,16),(560,22))]),lab=[f'Personnel technique;ligne {i}' for i in range(1,8)],stay='1'+' 2'*12)
def tr(b,n=13):
    r=[D(str(b))]
    while len(r)<n: r.append(D(int(r[-1]*1050))/1000)
    return r
meta('wholesale_retail_trade',pdf='fr_1976_049',signed='1976-04-08',approved='1976-07-23',no=49,date='1976-08-03')
wk=dict(stay=two,seniority=' | '.join(map(str,range(2,27,2))))
g('wholesale_retail_trade',34,1868,'monthly','1975-10-01',rows(R(tr(30.160),{1:32.160}),*[tr(b) for b in (32,35,38,41,44)],R(tr(55),{}),*[tr(b) for b in (60,100,120,135,150,175)]),**wk)
g('wholesale_retail_trade',34,1868,'monthly','1975-10-01',rows(tr(65),R(tr(60),{11:97.429}),*[tr(b) for b in (55,48,44,100,85,70,60,55)]),**wk)
meta('salt_works',pdf='fr_1976_059',signed='1976-04-07',approved='1976-09-29',no=59,date='1976-10-05',com='# Workers: the monthly wages start at echelon 3. The last wages of Employé and Employé qualifié are exchanged in the print (112.200 and 79.200).')
sh=['150 157 165 172 180 187 195 202 210 217 225 232 250 247',None,'175 183 192 201 210 218 227 236 245 253 262 271 280 288','195 204 214 224 234 243 253 263 273 282 292 302 312 321','210 220 231 241 252 262 273 283 294 304 315 325 336 346','250 262 275 287 300 312 325 337 350 362 375 387 400 412',None,None]
hh=[R(ls(sh[0]),{13:250}),R(st(160,8,14)),*[R(ls(x)) for x in sh[2:6]],R(st(300,15,14)),R(st(320,16,14),{12:495})]
hh[7].v[11]=D(496)
nn=[None,None]
mh=[R(nn+ls('34.320 35.880 37.440 39.000 40.560 42.210 43.680 45.240 46.800 48.360 49.920 51.480'),{8:42.210}),R(nn+st(36.608,1.664,12),{8:44.496,12:51.548}),R(nn+st(40.040,1.82,12),{13:58.250}),R(nn+st(44.616,2.028,12)),R(nn+st(48.048,2.184,12)),R(nn+st(57.2,2.6,12)),R(nn+st(68.64,3.12,12)),R(nn+st(73.216,3.328,12),{12:103.160})]
sq='0 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 26'
g('salt_works',26,2354,'hourly','1975-06-01',hh,tpl=(8,14)); g('salt_works',26,2354,'monthly','1975-06-01',mh,tpl=(8,14))
g('salt_works',27,2355,'monthly','1975-06-01',rows(R(st(48,2.4,14),{14:112.2}),st(60,3,14),R(st(68,3.4,14),{14:79.2}),st(74,3.7,14)),lab=['مستخدم','مستخدم مترسم','مستخدم ذو كفاءة','مستخدم ذو كفاءة عالية'],seniority=sq)
g('salt_works',28,2356,'monthly','1975-06-01',rows(*[pc(a,5,14) for a in (85,105,125,130)]),lab=['عون إشراف رتبة ثانية','عون إشراف رتبة أولى','عون إشراف أولي رتبة 2','عون إشراف أولي رتبة 1'])
g('salt_works',29,2357,'monthly','1975-06-01',rows(pc(140,5,14),R(pc(170,5,14),{14:93.5}),pc(200,5,14),pc(240,5,14)),lab=['إطار الإشراف الأدنى','إطار متوسط','إطار عالي','إطار إداري'])
meta('pharmacies',pdf='fr_1976_060',signed='1976-04-12',approved='1976-09-29',no=60,date='1976-10-12')
g('pharmacies',17,2393,'monthly','1975-10-01',rows(R(ls('33 34.1 36.3 38.5 40.2 44 47.3 50.6 53.9 57.2'),{5:40.2}),*map(ls,('44 45.65 48.95 52.25 55.55 60.5 65.45 70.4 75.35 80.3','55 57.2 61.6 66 70.4 77 83.6 90.2 96.8 103.4','71.5 74.25 79.75 85.25 90.75 99 107.25 115.5 123.75 132'))),seniority='1 | 3 | 5 | 7 | 10 | 13 | 16 | 19 | 22 | 25',lab='I II III IV'.split())
meta('plastics',pdf='fr_1976_080',signed='1976-10-13',approved='1976-11-11',no=80,date='1976-12-21')
ps=' | '.join(f'{a}-{a+2}' for a in range(0,26,2))+' | 26+'
g('plastics',19,3081,'hourly','1976-07-01',rows(*[pc(a,5,14,'0.01') for a in (145,155,165,180,220,260)]),dec=2,seniority=ps)
g('plastics',20,3082,'monthly','1976-07-01',rows(*[pc(a,5,14) for a in (32,35,40,45,55,75,90,120)]),seniority=ps)
meta('dyeing_laundries',pdf='fr_1976_081',signed='1976-07-02',approved='1976-11-11',no=81,date='1976-12-24')
yk=dict(stay='1 1 1'+' 2'*11,seniority='0-1 | 1-2 | 2-3 | 3-5 | 5-7 | 7-9 | 9-11 | 11-13 | 13-15 | 15-17 | 17-19 | 19-21 | 21-23 | 23+')
g('dyeing_laundries',17,3115,'hourly','1975-07-01',rows(*map(ls,('145 152 159 166 173 180 187 194 201 208 215 223 231 239','165 173 181 189 197 205 213 221 229 237 245 254 263 272','185 194 203 212 221 230 239 248 257 266 275 285 295 305','210 220 230 240 250 260 270 280 291 302 313 324 335 346')),st(240,12,14),ls('275 288 301 314 328 342 356 370 384 398 412 426 440 454')),group='execution',**yk)
g('dyeing_laundries',17,3115,'monthly','1975-07-01',rows(ls('30.160 31.670 33.180 34.685 36.195 37.700 39.200 40.726 42.225 43.736 45.240 46.750 48.200 49.765'),*[R(pc(a,5,14),{10:101.0} if a==70 else {}) for a in (35,40,45,50,60,70,80,100,120)]),**yk)
meta('cleaning_products',pdf='fr_1977_040',signed='1977-02-18',approved='1977-06-06',no=40,date='1977-06-10',com='# The monthly wages are for a week of 40 hours.')
ck=dict(stay='1 1 2 2 2 2 2 2 3 3 -',seniority='0-1 | 1-2 | 2-4 | 4-6 | 6-8 | 8-10 | 10-12 | 12-14 | 14-17 | 17-20 | 20+')
g('cleaning_products',20,1522,'hourly','1976-05-01',rows(*map(ls,('145 154 162 171 180 188 197 206 215 223 232','155 164 174 183 192 202 211 220 229 239 248','175 186 196 206 217 228 238 249 259 270 280')),st(200,12,11),*map(ls,('230 244 258 271 285 299 313 327 340 354 368','260 276 291 307 322 338 354 369 385 400 416'))),**ck)
g('cleaning_products',20,1522,'monthly','1976-05-01',rows(*[pc(a,6,11) for a in (28,32,38,43,53,60,80,100,125,150)]),**ck)
meta('toiletries_perfumery',pdf='fr_1977_043',signed='1977-02-08',approved='1977-06-15',no=43,date='1977-06-21',com='# The wages are for a week of 40 hours. Category 1 of the production staff has a single echelon, 27.000 dinars a month, not entered in the grid.')
tk=dict(stay='1 2 2 2 2 2 3 3 3 3 3 -',seniority='0-1 | 1-3 | 3-5 | 5-7 | 7-9 | 9-11 | 11-14 | 14-17 | 17-20 | 20-23 | 23-26 | 26+')
g('toiletries_perfumery',26,1670,'monthly','1976-05-01',rows(*[pc(a,5.5,12) for a in (30,35,40,48,60)]),**tk)
g('toiletries_perfumery',26,1670,'monthly','1976-05-01',rows(*[pc(a,5.5,12) for a in (30,35,45,50,60,70,90,120,150)]),**tk)
meta('cinemas',pdf='fr_1977_062',signed='1977-06-25',approved='1977-07-27',no=62,date='1977-09-27',com='# Row labels are those of the later grids; in this convention Contrôleur en chef is in category 2.')
g('cinemas',21,2493,'monthly','1977-01-01',rows(*[st(a,s,13) for a,s in ((30.160,1.658),(32,1.76),(32,1.76),(33.5,1.842),(35.5,1.952),(35,1.925),(35,1.925),(37,2.035),(40,2.2),(42.5,2.337),(58.5,3.217),(58.5,3.217),(80,4.4))]),stay=two)
meta('cafes_restaurants',pdf='fr_1977_063',signed='1977-05-25',approved='1977-07-27',no=63,date='1977-09-30',com='# A flat rise of 10 dinars a month (decree 77-115 of 2 February 1977) comes on top of these wages. The headings of the years in the echelon and of the\n# cumulative years are exchanged in the print.')
g('cafes_restaurants',39,2567,'monthly','1976-10-01',rows(*[st(a,s,12) for a,s in ((61.828,3.091),(57.304,2.865),(52.780,2.639),(48.256,2.413),(43.732,2.186),(39.208,1.960))],[D('34.684'),D('36.598')]+st(38.332,1.734,10),st(30.160,1.508,12)),stay='2 1 1 2 2 2 2 2 3 3 3 -',seniority='2 | 3 | 4 | 6 | 8 | 10 | 12 | 14 | 17 | 20 | 23 | -',cols='1 2 3 4 5 6 7 8 9 10 11 12')
meta('explosives',pdf='fr_1975_086',signed='1975-07-24',approved='1975-11-20',no=86,date='1975-12-26')
xb=((30,{6:37.8}),(36,{10:51.4}),(42,0),(48,0),(54,{14:80.1}),(60,0),(40,0),(50,{5:90,12:77.6}),(60,0),(75,0),(90,{5:180}),(110,0),(130,{13:208.8}),(150,0),(170,{9:283}),(210,0),(250,{12:377.5}),(300,0))
g('explosives',18,2828,'monthly',E74,[R(pc(a,5,14),o) for a,o in xb],stay='1'+' 2'*13,seniority=' | '.join(map(str,range(1,28,2))))
meta('pasta_couscous',pdf='fr_1975_024',signed='1975-01-16',approved='1975-03-12',no=24,date='1975-04-11')
g('pasta_couscous',21,691,'hourly',E74,rows(*map(ls,('130 136 141 146 151 156 162 167 172 177 182 188','135 141 146 152 157 162 168 173 179 184 189 195','140 146 152 157 163 168 174 180 185 191 196 202','145 151 157 163 169 174 180 186 192 198 203 209')),st(150,6,12),ls('160 167 173 180 186 192 199 205 212 218 224 231')))
g('pasta_couscous',21,691,'monthly',E74,rows(*[pc(a,4,12) for a in (30,35,37,35,45,60,80,90)]))
meta('printing_paper',pdf='fr_1974_069',signed='1974-07-26',approved='1974-08-29',no=69,date='1974-11-15')
pls=['I;1','I;2','I;3','II;1','II;2','II;3','III;1','III;2','III;3']
g('printing_paper',23,2475,'hourly',E74,rows(*map(ls,('130 136 141 146 151 156 162 167 172 177 182 188 193 198 206','160 167 173 180 186 192 199 205 212 218 224 231 237 244 253','165 172 179 185 192 198 205 212 218 225 231 238 245 251 261','180 188 195 202 209 216 224 231 238 245 252 260 267 274 285','220 229 238 247 256 264 273 282 291 300 308 317 326 335 348')),st(250,10,15,395),st(300,12,15,474),*map(ls,('320 333 346 359 372 384 397 410 423 436 448 461 474 487 506','340 354 368 381 395 408 422 436 449 463 476 490 504 517 538'))))
g('printing_paper',23,2475,'monthly',E74,rows(R(st(80,3.2,15,126.4),{6:96.8}),st(180,7.2,15,284.4),st(250,10,15,395)),lab=['IV;1','IV;2','IV;3'],group='execution')
g('printing_paper',24,2476,'monthly',E74,rows(st(30,1.2,15,47.4),st(35,1.4,15,55.3),st(40,1.6,15,63.2),st(50,2,15,79),R(st(60,2.4,15,94.8),{4:68.4}),st(80,3.2,15,126.4),R(st(110,4.4,15,173.8),{15:176.8})))
meta('mechanics_fuel_stations',pdf='fr_1975_002',signed='1974-07-26',approved='1974-08-29',no=2,date='1975-01-10',com="# One table over pages 18-19, monthly and hourly rows alternating; entered as two grids. The hourly wages are printed to a tenth of a millime.\n# The wages include the cost-of-living allowance (cherté de vie) and exclude the attendance bonus. Pages 20-21 hold a grid of index points, not wages.\n# The convention is not in the list of the sector page.")
mk=dict(stay='1 1 1 2 2 2 3 3 3 3 3 3 -',seniority='0-1 | 1-2 | 2-3 | 3-5 | 5-7 | 7-9 | 9-12 | 12-15 | 15-18 | 18-21 | 21-24 | 24-27 | 27+')
MM='''22.530 23.656 24.783 25.909 27.036 28.162 29.289 30.415 31.542 32.668 33.725* 34.721* 36.055
24.783 26.022 27.261 28.500 29.739 30.978 32.217 33.457 34.696 35.935 37.174 38.413 39.657
27.036 28.387 29.739 31.091 32.443 33.775 35.146 36.498 37.850 39.202 40.554 41.105* 43.247
36.048 37.850 39.652 41.455 43.257 45.060 46.862 48.664 50.467 52.269 54.072 55.874 57.685
41.455 43.527 45.600 47.673 49.746 51.819 53.891 55.964 58.037 60.110 62.182 64.255 66.335
46.862 49.205 51.548 53.891 56.234 58.578 60.921 63.264 65.607 67.950 70.293 72.636 74.984
55.198 57.958 60.718 63.478 66.238 68.998 71.758 74.517 77.277 80.037 82.797 85.557 88.313
60.831 63.872 66.914 69.955 72.997 76.038 79.080 82.121 85.163 88.204 91.246 94.288 97.344
66.463 69.786 73.109 76.433 79.756 83.079 86.402 89.725 93.048 96.374 99.695 103.018 106.340
74.349 78.066 81.783 85.501 88.218* 92.936 96.653 100.371 104.088 107.806 111.523 115.240 118.976
89.218 93.679 98.140 102.601 107.062 111.523 115.984 120.445 124.906 129.367 133.828 138.289 142.750
108.594 114.024 119.454 124.883 130.313 135.743 141.172 146.602 152.032 157.462 162.891 168.321 173.781
132.025 138.627 135.228* 151.829 158.430 165.032 171.633 178.234 184.836 191.437 198.038 204.639 211.240
177.311 186.176 195.042 203.907 212.773 221.638 230.504 239.369 248.235 257.101 265.966 274.832 283.698
194.884 204.628 214.372 224.117 233.861 243.605 253.349 263.094 272.838 282.582 292.326 302.070 311.814
212.908 223.553 234.199 244.844 255.490 266.135 276.781 287.426 298.071 308.717 319.362 330.008 340.654'''
MHX='''.130 .1365 .143 .1495 .156 .1625 .169 .1755 .182 .1885 .195 .2015 .208
.143 .1501 .1573 .1644 .1716 .1787 .1859 .193 .2002 .2073 .2145 .2215 .2288
.156 .1638 .1716 .1794 .1872 .195 .2028 .2106 .2184 .2262 .234 .2418 .2496
.208 .2184 .2288 .2392 .2496 .260 .2704 .2808 .2912 .3016 .312 .3224 .3328
.2392 .2511 .2631 .275 .287 .299 .3109 .3229 .3348 .3468 .3588 .3707 .3827
.2704 .2839 .2974 .3109 .3244 .338 .3515 .365 .3785 .392 .4056 .4191 .4326
.3185 .3344 .3503 .3662 .3822 .3981 .414 .4299 .4459 .4618 .4777 .4936 .5095
.351 .3685 .3861 .4036 .4212 .4387 .4663* .4738 .4914 .5089 .5265 .544 .5616
.3835 .4026 .4218 .441 .4602 .4794 .4985 .5277* .5369 .5561 .5753 .5944 .6135
.429 .4504 .4719 .4933 .5148~ .5362 .5577 .5791 .6006 .622 .6435 .6649 .6864'''
def lit(t,m=1):
    out=[]
    for l in t.split('\n'):
        c=l.split(); v=[D(x.strip('*~'))*m for x in c]; r=R(v,{j:v[j-1] for j,x in enumerate(c,1) if x[-1]=='*'},[j for j,x in enumerate(c,1) if x[-1]=='~']); out.append(r)
    return out
g('mechanics_fuel_stations',18,74,'monthly',E74,lit(MM),**mk); g('mechanics_fuel_stations',18,74,'hourly',E74,lit(MHX,1000),dec=1,**mk)
# private education, convention of 1987 (workers and administration; the teachers are machine-read)
PE=[('العملة',rows(*[pc(a,5,11) for a in (65,68,71,74,92)]),None),('adm',rows(*[pc(a,5,11) for a in (76,86,93,118,135)]),['Personnel administratif et de surveillance;'+x for x in ('I','II','III','IV','V')])]
