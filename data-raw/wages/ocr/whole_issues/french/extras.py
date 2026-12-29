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
P=['1;شغال','1;شغال ذو كفاءة','1;شغال ذو كفاءة عالية','2;عامل','2;عامل ذو كفاءة','2;عامل ذو كفاءة عالية','3;مستخدم','3;مستخدم ذو كفاءة','4;مستخدم ذو كفاءة عالية','4;مستخدم رئيسي','5;مستخدم عال','5;كاهية مدير','5;مدير']
add('petroleum_distribution','vfr-1994-007-010',14,R(0,13),'1993-01-01',1,'monthly',P,range(14),yrs=['1','1']+['2']*6+['3']*6,av=3)
add('soft_drinks','vfr-1993-069-026',32,R(0,5),'1993-05-01',1,'hourly',N(5),N(13),yrs=['1','1','2','2','2','2','3','3','3','3','3','3','3'],av=4)
if __name__=='__main__':
    for x in X:
        assert len(x['rows'])==len(x['labels']),(x['sector'],x['tno'],len(x['rows']),len(x['labels']))
        c=len(json.load(open(x['file']))['cols']); assert c==len(x['ech']),(x['sector'],c,len(x['ech']))
    json.dump(X,open('extra.json','w'),ensure_ascii=False,indent=0); print(len(X))
