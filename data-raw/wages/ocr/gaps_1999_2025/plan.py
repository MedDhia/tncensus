"""plan: every new table -> sector, date, basis, root grid for the labels, group"""
import sys; sys.path[:0]=['../gap','../ocr']
from gm import *
def rng(k,ps,ds): return {(k,p):d for p,d in zip(ps,ds)}
Y=lambda a,md='05-01',n=3:[f'{a+i}-{md}' for i in range(n)]
D={}
for k,ps,ds in [('ar-2002-1044',(5,6,7),Y(2002,'06-01')),('ar-2018-0014',(4,5),Y(2018,'06-01',2)),('ar-1999-1027',(5,),['2000-05-01']),('ar-2002-1030',(7,9),Y(2003)),('ar-1999-1047',(3,),['1999-05-01']),
 ('ar-1999-1036',(8,9),['2001-05-01']*2),('ar-2011-0017',(4,),['2011-05-01']),('ar-2002-1025',(4,5,6),Y(2002)),('ar-2006-0002',(5,6,7),Y(2005)),('ar-2009-0017',(4,5,6),Y(2008)),('ar-1999-1032',(7,),['1999-05-01']),
 ('ar-2019-0001',(6,),['2019-05-01']),('ar-2025-0002',(20,21,22,23,24),['2020-09-01']+Y(2021,n=4)),('ar-1999-1016',(4,),['2000-05-01']),('ar-2002-1033',(6,),['2003-05-01']),('ar-1999-1042',(4,),['1999-05-01']),
 ('ar-2006-0037',(4,5,6),Y(2005)),('ar-2002-1039',(7,),['2004-05-01']),('ar-2002-1005',(5,6,7,8,9,10),[a for a in Y(2002) for _ in 'ab']),('ar-2006-0050',(8,10,12),Y(2005)),('ar-2009-0024',(7,9,11),Y(2008)),('ar-2011-0006',(4,),['2011-05-01']),
 ('ar-2022-0001',(5,6,7,8,9),['2022-05-01']*2+['2023-01-01']*2+['2024-01-01']),('ar-2006-0004',(7,8,9),Y(2005)),('ar-2009-0002',(5,6,7),Y(2008)),('ar-2011-0023',(3,),['2011-05-01']),('ar-2015-0007',(4,7),['2012-05-01','2014-05-01']),
 ('ar-2017-0042',(4,),['2015-09-01']),('ar-2018-0023',(3,4),['2016-08-01','2017-05-01']),('ar-2019-0013',(3,4),Y(2018,n=2)),('ar-1999-1025',(4,7,10),Y(1999,'07-01')),('ar-2009-0050',(9,),['2008-07-01']),('ar-2013-0008',(4,),['2012-07-01']),
 ('ar-1999-1024',(2,3),Y(1999,n=2)),('ar-2002-1016',range(14,23),[a for a in Y(2002) for _ in 'abc']),('ar_2006_007',range(163,172),[a for a in Y(2005) for _ in 'abc']),('ar-2009-0034',(17,18,23,24),['2008-05-01']*2+['2010-05-01']*2),
 ('ar-2014-0003',(5,7,8),['2014-05-01']*3),('ar-2016-0014',(4,),['2015-09-01']),('ar-2017-0039',(4,),['2016-08-01']),('ar_2009_016',(121,122,123),Y(2008)),('ar-1999-1041',(3,4,5),Y(1999)),
 ('ar-2011-0030',(3,),['2011-05-01']),('ar-2013-0004',(3,),['2012-05-01']),('ar-2014-0006',(5,),['2014-05-01']),('ar-2016-0030',(4,),['2015-09-01']),('ar-2017-0026',(4,5),['2016-08-01','2017-05-01']),('ar-2018-0017',(4,5),Y(2018,n=2)),
 ('ar-1999-1022',(2,4),['1999-05-01','2001-05-01']),('ar-2002-1036',(4,),['2002-05-01']),('ar-1999-1037',(5,),['2001-05-01']),('ar-2009-0032',(5,6,7),Y(2008)),('ar-2009-0037',range(5,11),[a for a in Y(2008) for _ in 'ab']),('ar-2012-0009',(4,),['2011-06-01']),('ar_2006_008',(),[]),('ar-2006-0009',(19,20,21),Y(2005))]:
    D.update(rng(k,ps,ds))
DT={}   # by table on the page
for (k,p),ds in {('ar-2009-0039',4):['2008-07-01','2008-07-01','2009-07-01'],('ar-2009-0039',5):['2009-07-01','2010-07-01','2010-07-01'],('ar-2003-1002',8):Y(2002)}.items():
    for i,d in enumerate(ds): DT[k,p,i]=d
for k,p1,y in (('ar-2002-1049',5,2002),('ar-2006-0038',5,2005),('ar-2009-0041',4,2008)):
    for n in range(6): DT[k,p1+n//3,n%3]=f'{y+n//2}-05-01'
T_=['تنفيذ','تسيير','إطارات']
def L3(a,b,c): return [(T_[0],str(i+1)) for i in range(a)]+[(T_[1],str(i+1)) for i in range(b)]+[(T_[2],str(i+1)) for i in range(c)]
LAB={('private_clinics',7):L3(3,2,2),('private_clinics',8):L3(3,3,2),('private_clinics',10):L3(4,4,2),('explosives',23):L3(11,6,6)}
ROOT={('soft_drinks',7):('1998-05-01','monthly'),('soft_drinks',9):('2012-05-01','monthly'),('soft_drinks',6):('2012-05-01','hourly'),
 ('salt_works',24,'h'):('2009-05-01','5'),('salt_works',24,'m'):('2009-05-01','6'),('salt_works',17,'h'):('2009-05-01','7'),('salt_works',17,'m'):('2009-05-01','8'),
 ('press',23,'h'):('2019-05-01','3'),('press',23,'m'):('2019-05-01','4'),('vehicle_rental',17,'m'):('2000-05-01','1'),('private_security',15,'m'):('2001-05-01','1'),('drug_wholesale',11,'m'):('1993-05-01','1'),
 ('explosives',17,'m'):('2000-05-01','1'),('leather',14,'m'):('2021-12-01','1'),('paint',23,'m'):('2003-05-01','6')}
ROOT.update({('private_education',8,'m'):('2014-07-01','2'),('bakeries',4,'m'):('2001-05-01','12')})
ALLM={'vehicle_rental','private_clinics','private_security'}
def raw():
    for f in sorted(glob.glob('../gap/r/*.gj')):
        d=json.load(open(f)); k=d['pdf'][:-4]; p=d['page']
        for ti,t in enumerate(d['tabs']):
            V,Q=consensus(t); s=sec(k,p)
            if s=='vehicle_rental' and len(V)==18: V,Q=V[1:],Q[1:]; off=1
            else: off=0
            med=np.array([np.median(r[r>0]) if (r>0).any() else 0 for r in V])
            for b,sel in (('hourly',med<30),('monthly',med>=30)):
                if s in ALLM or (k,p,ti)==('ar-2002-1039',7,1): sel=np.full(len(V),b=='monthly')
                i=np.flatnonzero(sel)
                if not len(i): continue
                B,q=V[i],Q[i]; X=[j for j in range(B.shape[1])]; h=B.shape[1]//2; rev=sum(np.median(r[:h])>np.median(r[-h:]) for r in B)>len(B)/2
                if rev: B,q=B[:,::-1],q[:,::-1]
                yield dict(id=f'{k}_{p:03d}:{ti}{b[0]}',key=k,page=p,ti=ti,basis=b,rows=(i+off).tolist(),V=B.copy(),Q=q.copy(),rev=bool(rev),sector=s,y=t['ys'][i[0]+off],
                    pp=[[z(t['pp'][r+off][c]) for c in (X[::-1] if rev else X)] for r in i],own=[[t['own'][r+off][c].lstrip('0') for c in (X[::-1] if rev else X)] for r in i])
def plan(G):
    P=[]; have=set((k[0],k[2]) for k in G)
    for t in raw():
        d=DT.get((t['key'],t['page'],t['ti'])) or D.get((t['key'],t['page']))
        if not d or t['sector']=='electrical_electronics': continue
        t['date']=d; t['grp']=''; t['reg']=''; n,m=t['V'].shape; s=t['sector']; root=None
        dup=[k for k,(l,T) in G.items() if k[0]==s and k[2]==d and k[4]==t['basis'] and T.shape==(n,m) and (np.abs(T-t['V'])<.0006).mean()>(.55)]
        if dup and s!='mechanics_fuel_stations': continue
        if (s,n) in LAB: lab=LAB[s,n]; t['root']=None
        else:
            r=ROOT.get((s,n,t['basis'][0])) or ROOT.get((s,n))
            if r: root=[k for k in G if k[0]==s and k[2]==r[0] and (k[3]==r[1] or k[4]==r[1]) and len(G[k][0])==n]
            else: root=[x[1] for x in cand(t,G,1) if x[0]>.6]
            if not root: print('NO ROOT',t['id'],s,(n,m)); continue
            t['root']=root[0]; lab=G[root[0]][0]; t['grp']=root[0][5]; t['reg']=root[0][6]
        t['lab']=lab; assert len(lab)==n,(t['id'],n,len(lab))
        if s=='private_clinics' and n>7: t['grp']='clinics_excl_dialysis' if t['ti']==0 else 'dialysis_clinics'
        if s=='toiletries_perfumery' and n==9 : 
            pass
        if s=='cleaning_products': t['grp']='bleach' if t['page']%2 else 'diluted_powders'
        P.append(t)
    return P
if __name__=='__main__':
    G=known(); P=plan(G); import pickle; pickle.dump(P,open('../gap/plan.pkl','wb')); print(len(P),sum(t['V'].size for t in P))
    for t in P: print(t['id'],t['sector'],t['date'],t['basis'][0],t['V'].shape,round(float((t['Q']==2).mean()),2),t['root'] and t['root'][1:6],t['grp'],'/'.join(t['lab'][0]))
