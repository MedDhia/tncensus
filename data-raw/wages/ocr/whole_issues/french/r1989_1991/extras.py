"""tables without a known grid of the same structure: row labels, echelons and seniority typed from the page -> extra.json"""
import json,numpy as np,os
V='var-1996-060-'; X=[]
def add(s,doc,page,rows,date,tno,basis,labels,ech,sen=None,yrs=None,grp='',reg='',av=None):
    f=f'pages/{doc}_{page:03d}.json'; assert os.path.exists(f),f
    X.append(dict(sector=s,file=f,rows=list(rows),date=date,tno=str(tno),basis=basis,labels=[l.split(';') if ';' in l else [l,''] for l in labels],ech=[str(e) for e in ech],sen=sen,yrs=yrs,grp=grp,reg=reg,av=str(av)))
R=lambda a,b:list(range(a,b)); N=lambda n:[str(i) for i in range(1,n+1)]
def ids(f,lo,hi,step=None):
    from match import consensus
    d=json.load(open(f)); V_,_=consensus(d); m=[np.median(r[r>0]) if (r>0).any() else 0 for r in V_]; return [i for i,x in enumerate(m) if lo<=x<hi]
def like(sector,date,tno):
    """labels of a later grid with the same rows"""
    from match import known
    G=known.__wrapped__() if hasattr(known,'__wrapped__') else GK
    return [a+(';'+b if b else '') for a,b in next(v[0] for k,v in GK.items() if k[0]==sector and k[2]==date and k[3]==tno and k[1][:1]!='x')]
import match; _e=match.extras; match.extras=lambda:[]; GK=match.known(); match.extras=_e
Y3=['1','1','1']+['2']*7+['3']*5
add('agricultural_equipment_dealers','vfr-1990-054-016',17,R(0,16),'1990-06-01',1,'monthly',N(16),N(15),yrs=Y3,av=3)
al='vfr-1990-058-026'
add('alcoholic_beverages',al,27,R(0,6),'1990-05-01',1,'hourly',like('alcoholic_beverages','1993-05-01','1'),N(12),av=3)
D14=['1','2']+[f'{a}/{a+1}' for a in range(3,26,2)]; da='vfr-1990-066-023'; Y=['1','1']+['2']*12
add('dairy',da,25,R(0,6),'1990-05-01',1,'hourly',['I','II','III','IV','V','VI'],N(14),sen=D14,yrs=Y,grp='execution',av=3)
add('dairy',da,26,R(0,12),'1990-05-01',2,'monthly',['I;أ','I;ب','I;ج','II','III','IV','V','VI','VII','VIII','IX','X'],N(14),sen=D14,yrs=Y,av=3)
add('dairy',da,325,R(0,8),'1990-05-01',3,'monthly',['I;أ','I;ب','II;أ','II;ب','III','IV','V','VI'],N(14),sen=D14,yrs=Y,grp='maitrise',av=3)
add('hotels','vfr-1990-058-030',31,R(0,9),'1990-05-01',1,'monthly',['الإدارة','أعلى;1','أعلى;2','أول;1','أول;2','تنفيذ;1','تنفيذ;2','تنفيذ;3','خدمات'],N(13),sen=['1','3','5','7','9','11','13','15','18','21','24','27','-'],av=3)
me='vfr-1990-057-029'; ms=['0-1','1-2','2-3','3-5','5-7','7-9','9-12','12-15','15-18','18-21','21-24','24-27','27 et +']; my=['1','1','1','2','2','2']+['3']*7
E=[f'تنفيذ;{i}' for i in range(1,8)]; M=[f'تسيير;{i}' for i in range(1,5)]; C=[f'اطار;{i}' for i in range(1,6)]
f_=f'pages/{me}_032.json'; mo,ho=ids(f_,60,1e9),ids(f_,0,30)
add('mechanics_fuel_stations',me,32,mo,'1990-05-01',1,'monthly',E+M+C,N(13),sen=ms,yrs=my,av=3)
add('mechanics_fuel_stations',me,32,ho,'1990-05-01',2,'hourly',E+M[:3],N(13),sen=ms,yrs=my,av=3)
P=['1;شغال','1;شغال ذو كفاءة','1;شغال ذو كفاءة عالية','2;عامل','2;عامل ذو كفاءة','2;عامل ذو كفاءة عالية','3;مستخدم','3;مستخدم ذو كفاءة','4;مستخدم ذو كفاءة عالية','4;مستخدم رئيسي','5;مستخدم عال','5;كاهية مدير','5;مدير']
add('petroleum_distribution','vfr-1991-020-015',16,R(0,13),'1990-10-01',1,'monthly',P,range(13),yrs=['1','1']+['2']*6+['3']*5,av=2)
for d in('1990-054-024',):
    k='vfr-'+d; y=['1','1','2','2','2','2','3','3','3','3','3']
    add('soft_drinks',k,25,R(0,5),'1990-05-01',1,'hourly',N(5),N(11),yrs=y,av=3)
    add('soft_drinks',k,26,R(0,6),'1990-05-01',2,'monthly',N(6),N(11),yrs=y,av=3)
pe='vfr-1989-060-036'; ps=['2','4','6','8','10','13','16','19','22','25','28']; py=['2']*5+['3']*6; pk=dict(sen=ps,yrs=py,av=2)
add('private_education',pe,37,R(0,5),'1988-06-01',1,'monthly',like('private_education','1996-07-01','1'),N(11),**pk)
add('private_education',pe,38,R(0,14),'1988-06-01',2,'monthly',['راقن','مستكتب','محتسب مساعد','قيم من الرتبة الثالثة','راقن كاتب','مقتصد مساعد','محتسب','قيم من الرتبة الثانية','كاتب ادارة','مقتصد من الرتبة الثالثة','قيم من الرتبة الأولى','مقتصد من الرتبة الثانية','مقتصد من الرتبة الأولى','قيم عام'],N(11),**pk)
add('private_education',pe,39,R(0,8),'1988-06-01',3,'monthly',['عون رعاية وتربية رتبة أولى','منشط تطبيق - عون رعاية وتربية رتبة ثانية','مساعد عون رعاية وتربية رتبة أولى','منشط من الرتبة الأولى','منشط من الرتبة الثانية','مروض أطفال من الرتبة الأولى','مروض أطفال من الرتبة الثانية - مساعد عون رعاية وتربية رتبة ثانية','مروض أطفال من الرتبة الثالثة'],N(11),grp='kindergartens',**pk)
add('private_education',pe,40,R(0,5),'1988-06-01',4,'monthly',['معلم تطبيق','معلم','معلم من الرتبة الأولى','معلم من الرتبة الثانية','معلم من الرتبة الثالثة'],N(11),grp='primary_teachers',**pk)
add('private_education',pe,340,R(0,6),'1988-06-01',5,'monthly',['أستاذ أول','أستاذ','أستاذ مرحلة أولى','مكون من الرتبة الأولى','مكون من الرتبة الثانية','مكون مساعد'],N(11),**pk)
add('private_education','vfr-1990-059-025',326,R(0,9),'1990-07-01',6,'monthly',['راقن - مستكتب - محتسب مساعد','قيم من الرتبة الثالثة','راقن كاتب - مقتصد مساعد','محتسب - قيم من الرتبة الثانية','كاتب ادارة','مقتصد من الرتبة الثالثة - قيم من الرتبة الأولى','مقتصد من الرتبة الثانية','مقتصد من الرتبة الأولى','قيم عام'],N(11),sen=ps,yrs=py,av=3)
sa='vfr-1989-021-027'; sk=dict(sen=['0','1','3','5','7','9','11','13','15','17','19','21','23','26'],av=2); W8=['شغال','شغال مختص','عامل مساعد','عامل','عامل ذو كفاءة','عامل ذو كفاءة عالية','عامل خارج الرتبة','رئيس فريق']; E4=['مستخدم','مستخدم مترسم','مستخدم ذو كفاءة','مستخدم ذو كفاءة عالية']
add('salt_works',sa,29,R(0,16)[::2],'1988-06-01',1,'monthly',W8,N(14),**sk); add('salt_works',sa,29,R(1,16)[::2],'1988-06-01',2,'hourly',W8,N(14),**sk)
add('salt_works',sa,30,R(0,8)[::2],'1988-06-01',3,'monthly',E4,N(14),**sk); add('salt_works',sa,30,R(1,8)[::2],'1988-06-01',4,'hourly',E4,N(14),**sk)
add('salt_works',sa,28,R(0,4),'1988-06-01',5,'monthly',like('salt_works','1993-05-01','8'),N(14),**sk); add('salt_works',sa,31,R(0,4),'1988-06-01',6,'monthly',like('salt_works','1993-05-01','7'),N(14),**sk)
s9=dict(sen=['0','1']+[str(i) for i in range(3,38,2)],av=3)
add('salt_works','vfr-1990-059-011',618,ids('pages/vfr-1990-059-011_618.json',60,1e9),'1990-05-01',7,'monthly',like('salt_works','1993-05-01','6'),N(20),**s9)
add('salt_works','vfr-1990-059-011',618,ids('pages/vfr-1990-059-011_618.json',0,30),'1990-05-01',8,'hourly',like('salt_works','1993-05-01','5'),N(20),**s9)
if __name__=='__main__':
    for x in X:
        assert len(x['rows'])==len(x['labels']),(x['sector'],x['tno'],len(x['rows']),len(x['labels']))
        c=len(json.load(open(x['file']))['cols']); assert c==len(x['ech']),(x['sector'],c,len(x['ech']))
    json.dump(X,open('extra.json','w'),ensure_ascii=False,indent=0); print(len(X))
