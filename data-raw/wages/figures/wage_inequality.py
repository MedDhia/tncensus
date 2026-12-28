"""Wage inequality between the jobs of the collective agreements, 1976-2024: wage_inequality.png and .csv.

Run from the repository root, after build.py. Needs pandas, pyarrow and matplotlib.
"""
import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=pd.read_parquet('inst/extdata/wages/wage_panel.parquet'); d=d[d.wage_entry.notna()]
c=d[d.year.between(1976,2024)&d.wage_step10.notna()]; k=c.groupby('job_id').year.nunique()
x=c[c.job_id.isin(k[k==49].index)]; print(x.job_id.nunique(),x.sector.nunique()); g=x.groupby('year')
q=g.wage_entry.quantile([.1,.5,.9]).unstack(); r=g.real_entry.quantile([.1,.5,.9]).unstack()
sen=g[['wage_step10','wage_entry']].apply(lambda t:((t.wage_step10/t.wage_entry-1).median())*100)
fin={}
for s in('banks','insurance'):
    b=d[(d.sector==s)&d.year.between(1976,2021)]; b=b[~b.year.between(1993,1995)] if s=='banks' else b
    n=b.groupby('job_id').year.nunique(); keep=n[n==n.max()].index; print(s,len(keep),n.max())
    fin[s]=(b[b.job_id.isin(keep)].groupby('year').wage_entry.median()/q[.5]).reindex(range(1976,2025))
    print(fin[s].round(2).dropna().to_dict())
INK,SEC,GRID='#191919','#666666','#e6e6e6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK})
F,A=plt.subplots(2,2,figsize=(12.5,9)); F.subplots_adjust(left=.05,right=.9,top=.83,bottom=.1,hspace=.45,wspace=.3)
def base(a,t,s,hi,fmt,step):
    a.set_title(t,loc='left',fontsize=12,fontweight='bold',pad=24); a.text(0,1.035,s,transform=a.transAxes,color=SEC,fontsize=9.5)
    for z in a.spines.values(): z.set_visible(False)
    a.axvspan(1977,1983,color='#f1f1f1',zorder=0,lw=0); a.set_axisbelow(True); a.grid(axis='y',color=GRID,lw=1); a.tick_params(length=0,colors=SEC); a.tick_params(axis='x',pad=9)
    a.set_xlim(1975,2025); [t.set_clip_on(False) for t in a.texts]; a.set_xticks([1976,1983,1990,2000,2010,2024]); a.yaxis.set_major_formatter(fmt)
def line(a,s,col,lab,first=True,f=str,dy=0,off=(9,3)):
    a.plot(s.index,s.values,color=col,lw=2,solid_capstyle='round',solid_joinstyle='round'); e=s.dropna()
    for y in ([e.index[0]] if first else [])+[e.index[-1]]: a.plot(y,e[y],'o',ms=9,color=col,mec='white',mew=1.5,zorder=5)
    a.annotate(lab,(e.index[-1],e.iloc[-1]),xytext=(9,dy),textcoords='offset points',va='center',fontsize=10)
    if first: a.annotate(f(e.iloc[0]),(e.index[0],e.iloc[0]),xytext=off,textcoords='offset points',fontsize=10)
a=A[0,0]; base(a,'The gap between well and poorly paid jobs halved by 1983','Entry wage of the 90th-percentile job ÷ that of the 10th',5,'{x:.0f}×',1); a.set_ylim(1,4.6); a.set_yticks([1,2,3,4])
p=q[.9]/q[.1]; line(a,p,'#257de0',f'{p[2024]:.1f}×',f=lambda v:f'{v:.1f}×')
a.annotate(f'{p[1983]:.1f}×',(1983,p[1983]),xytext=(2,8),textcoords='offset points'); a.text(1983.5,3.65,'1977–82: decrees raise every\nwage by the same amount',color=SEC,fontsize=9)
a=A[0,1]; base(a,'The top fell while the bottom rose','Monthly entry wage in 2025 dinars, after inflation',0,'{x:,.0f}',500); a.set_ylim(0,2200); a.set_yticks([0,500,1000,1500,2000])
for z,col,l in((.9,'#257de0','90th'),(.5,'#f47230','Median'),(.1,'#00b894','10th')): line(a,r[z],col,f'{l}: {r[z][2024]:,.0f}',f=lambda v:f'{v:,.0f}',off={.9:(8,8),.5:(2,20),.1:(4,-17)}[z])
a=A[1,0]; base(a,'Seniority has almost stopped paying','Extra pay at step 10 over the entry wage, median job',0,'{x:.0f}%',10); a.set_ylim(0,50); a.set_yticks([0,10,20,30,40,50])
line(a,sen,'#257de0',f'{sen[2024]:.0f}%',f=lambda v:f'{v:.0f}%')
a=A[1,1]; base(a,'Banks and insurance have pulled away','Median entry wage ÷ median of the 399 jobs, to 2021',0,'{x:.0f}×',1); a.set_ylim(1,3.8); a.set_yticks([1,2,3])
for s,col,l in(('banks','#6a4ce2','Banks'),('insurance','#008a17','Insurance')): 
    v=fin[s]; a.plot(v.index,v.values,color=col,lw=2); e=v.dropna().index[-1]
    a.plot(e,v[e],'o',ms=9,color=col,mec='white',mew=1.5); a.annotate(f'{l}: {v[e]:.1f}×',(e,v[e]),xytext=(9,0),textcoords='offset points',va='center')
a.text(1984.5,2.5,'Breaks: no comparable\nwage table',color=SEC,fontsize=9)
F.text(.05,.95,'Tunisia’s negotiated wages were compressed in the 1970s, then stayed compressed',fontsize=16,fontweight='bold')
F.text(.05,.918,'Legal minimum wages set by sectoral agreements, 1976–2024. The first three charts follow the same 399 jobs in 24 sectors every year.',color=SEC,fontsize=10.5)
F.text(.05,.022,'Jobs count equally, whatever the number of workers; allowances and actual earnings are not included. Shaded: 1977–82 wages are rebuilt from decrees; 1976 rests\nmostly, and 1983 fully, on printed wage tables. Source: tncensus wage_panel, from the Journal officiel; prices from INS and World Bank.',color=SEC,fontsize=9)
F.savefig('data-raw/wages/figures/wage_inequality.png',dpi=200,facecolor='white')
pd.DataFrame({'p90_p10':p,'real_p10':r[.1],'real_p50':r[.5],'real_p90':r[.9],'seniority_step10_pct':sen,'banks_ratio':fin['banks'],'insurance_ratio':fin['insurance']}).round(3).to_csv('data-raw/wages/figures/wage_inequality.csv')
