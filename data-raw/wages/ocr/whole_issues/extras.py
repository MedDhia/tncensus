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
add('soft_drinks',V+'006',12,R(6,13),'1997-05-01','4','monthly',N(7),N(13),yrs=['1','1','2','2','2','2','3','3','3','3','3','3','3'],av=5)
W=[f'العملة;{i}' for i in N(6)]+[f'المستخدمون;{i}' for i in N(9)]+[f'الاطارات;{i}' for i in N(3)]
add('explosives',V+'079',81,R(0,18),'1996-05-01','1','monthly',W,N(14),yrs=['1']+['2']*13,av=5)
add('drug_wholesale',V+'104',106,R(0,11),'1996-05-01','1','monthly',[f'{r};{a}' for r in('I','II','III','IV','V') for a in('أ','ب')]+['VI'],N(15),sen=['1']+[str(i) for i in range(3,30,2)],yrs=['1']+['2']*14,av=4)
add('toiletries_perfumery',V+'234',236,R(0,5),'1996-05-01','1','monthly',['2','3','4','5','6'],N(12),sen=['0-1','1-3','3-5','5-7','7-9','9-11','11-14','14-17','17-20','20-23','23-26','+26'],yrs=['1']+['2']*5+['3']*5+[''],av=5)
P=[f'{a};{b}' for a,b in zip('11222'+'333444555'+'666777',['11','12','21','22','23','31','32','33','41','42','43','51','52','53','61','62','63','71','72','73'])]
add('press',V+'045',47,ids(f'pages/{V}045_047.json',1.2,4),'1996-05-01','1','hourly',P,N(14),yrs=['1']+['2']*12+[''],av=5)
T=['1;أ','1;ب']+[str(i) for i in range(2,18)]
add('textile',V+'185',188,R(0,18),'1996-05-01','2','monthly',T,['التربص']+N(16),av=6)
s1=['شغال','شغال مختص','عامل مساعد','عامل','عامل ذو كفاءة','عامل ذو كفاءة عالية']+[f'عامل خارج الرتبة;7{x}' for x in ['','أ','ب','ج','د','هـ']]+[f'رئيس فريق;8{x}' for x in ['','أ','ب','ج','د','هـ']]
s2=['مستخدم','مستخدم مترسم','مستخدم ذو كفاءة']+['مستخدم ذو كفاءة عالية'+x for x in ['',';أ',';ب',';ج',';د',';هـ',';و']]
S0=['0']+[str(i) for i in range(1,46,2)]
for b,lo,hi in(('hourly',.6,3),('monthly',100,900)):
    for pg,l,t in((90,s1,1),(91,s2,2)):
        add('salt_works',V+'084',pg,ids(f'pages/{V}084_{pg:03d}.json',lo,hi),'1996-05-01',f'{t}{b[0]}',b,l,N(24),sen=S0,av=5)
add('mechanics_fuel_stations',V+'122',126,R(0,7),'1996-05-01','1','monthly',[f'تنفيذ;{i}' for i in range(7,0,-1)],N(15),sen=['0-2','2-4','4-6','6-8','8-10','10-12','12-14','14-16','16-18','18-20','20-22','22-24','24-26','26-28','28+'],yrs=['2']*15,av=5)
add('mechanics_fuel_stations',V+'122',127,R(0,9),'1996-05-01','2','monthly',[f'اطار;{i}' for i in range(5,0,-1)]+[f'تسيير;{i}' for i in range(4,0,-1)],N(15),sen=X[-1]['sen'],yrs=['2']*15,av=5)

# bakeries: technical staff by kind of bakery, hour and month on alternate lines
B='var-1996-086-021'; Y2=['1']+['2']*12
bk=['ممرر اللوحات','الوزان','العجان','رئيس فرن']
for pg,a,lab,t,g in((24,0,bk,2,'traditional_one_oven'),(24,8,bk,3,'two_ovens_crew_of_4'),(24,16,bk[1:],4,'two_ovens_crew_of_3'),(25,0,N(5),5,'industrial_bakeries')):
    for o,b in((0,'hourly'),(1,'monthly')): add('bakeries',B,pg,list(range(a+o,a+2*len(lab),2)),'1996-05-01',t,b,lab,N(13),yrs=Y2,grp=g,av=5)
E='var-1997-015-003'; SE=['1']+[str(i) for i in range(2,19,2)]+[str(i) for i in range(21,37,3)]; YE=['1','1']+['2']*8+['3']*6
add('private_education',E,312,R(0,9),'1996-07-01',2,'monthly',['قيم من الرتبة الثالثة','راقن- محتسب مساعد مستكتب','محتسب- قيم من الرتبة الثانية','راقن كاتب - مقتصد مساعد','مقتصد رتبة ثالثة-قيم الرتبة الأولى','كاتب ادارة','مقتصد من الرتبة الثانية','مقتصد من الرتبة الأولى','قيم عام'],N(16),sen=SE,yrs=YE,av=4)
add('private_education',E,13,R(0,4),'1996-07-01',3,'monthly',['عون رعاية وتربية رتبة أولى','عون رعاية وتربية رتبة ثانية','مساعد عون رعاية وتربية رتبة أولى','مساعد عون رعاية وتربية رتبة ثانية'],N(16),sen=SE,yrs=YE,grp='nurseries',av=4)
add('private_education',E,313,R(0,4),'1996-07-01',4,'monthly',['منشط تطبيق','منشط من الرتبة الأولى','منشط من الرتبة الثانية','مروض أطفال من الرتبة الأولى'],N(16),sen=SE,yrs=YE,grp='kindergartens',av=4)
add('private_education',E,14,R(0,3),'1996-07-01',5,'monthly',['معلم تطبيق','معلم أول','معلم'],N(16),sen=SE,yrs=YE,grp='primary_teachers',av=4)
add('private_clinics','var-1997-014-003',11,R(0,7),'1996-11-01',1,'monthly',['تنفيذ;1','تنفيذ;2','تنفيذ;3','تسيير;1','تسيير;2','اطارات;1','اطارات;2'],N(15),yrs=['1']*5+['2']*5+['3']*5,av=0)
if __name__=='__main__':
    for x in X:
        assert len(x['rows'])==len(x['labels']),(x['sector'],x['tno'],len(x['rows']),len(x['labels']))
        c=len(json.load(open(x['file']))['cols']); assert c==len(x['ech']),(x['sector'],c,len(x['ech']))
    json.dump(X,open('extra.json','w'),ensure_ascii=False,indent=0); print(len(X))
