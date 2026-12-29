"""Figure and table of the periods between the breaks: structural_shifts.png and .csv. Run wage_inequality.py first.

Run from the repository root, after build.py. Needs pandas, pyarrow and matplotlib.
"""
import pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S='data-raw/wages/figures/'
t=pd.read_csv(S+'wage_inequality.csv',index_col='year')
d=pd.read_parquet('inst/extdata/wages/wage_panel.parquet'); d=d[d.wage_entry.notna()]
c=d[d.year.between(1976,2024)&d.wage_step10.notna()]; k=c.groupby('job_id').year.nunique(); x=c[c.job_id.isin(k[k==49].index)]
W=x.pivot(index='job_id',columns='year',values='wage_entry'); sec=x.groupby('job_id').sector.first()
R=lambda q:q.quantile(.9)/q.quantile(.1)
L=pd.DataFrame({s:R(W[W.index.map(sec)!=s]) for s in sec.unique()}); print(len(W),sec.nunique()); print(pd.DataFrame({'all':R(W),'lo':L.min(axis=1),'hi':L.max(axis=1)}).loc[[1976,1983,1988,1993,2003,2014,2024]].round(2))
P=[(1976,1983),(1983,1988),(1988,2003),(2003,2024)]; rows=[]
for a,b in P:
    w=W[a];dw=W[b]-w;r=dw/w*100;lo=r[w<=w.quantile(.1)].mean();hi=r[w>=w.quantile(.9)].mean()
    rows.append(dict(start=a,end=b,p90_p10_start=R(W)[a],p90_p10_end=R(W)[b],raise_lowest_tenth_pct=lo,raise_highest_tenth_pct=hi,annual_lowest=((1+lo/100)**(1/(b-a))-1)*100,annual_highest=((1+hi/100)**(1/(b-a))-1)*100,proportional_index=np.polyfit(w,dw,1)[0]/(dw.mean()/w.mean()),
      real_p10_growth=(np.log(t.real_p10[b]/t.real_p10[a]))/(b-a)*100,real_p90_growth=np.log(t.real_p90[b]/t.real_p90[a])/(b-a)*100))
T=pd.DataFrame(rows).round(2); T.to_csv(S+'structural_shifts.csv',index=False); print(T.T)
V=d.pivot(index='job_id',columns='year',values='wage_entry'); s0=d.groupby('job_id').sector.first(); G=[]
for a,b in((1996,2021),):
    q=V[[a,b]].dropna(); no=q[~q.index.map(s0).isin(['banks','insurance'])]; G=[R(q),R(no)]; print(len(q),len(no),G)
ink,mut,grid='#1f1f1e','#6b6a66','#e6e5e1'; bl,og='#257de0','#f47230'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':ink,'axes.labelcolor':mut,'xtick.color':mut,'ytick.color':mut})
f=plt.figure(figsize=(12,9.2),facecolor='white'); g=f.add_gridspec(2,2,height_ratios=[1.1,1],hspace=.42,wspace=.2,left=.06,right=.97,top=.835,bottom=.12)
def st(a,ti,su):
    a.set_title(ti,loc='left',fontsize=12,fontweight='bold',pad=24,color=ink); a.text(0,1.035,su,transform=a.transAxes,fontsize=9.5,color=mut)
    for s in('top','right','left'):a.spines[s].set_visible(False)
    a.spines['bottom'].set_color('#b9b8b3'); a.grid(axis='y',color=grid,lw=.8); a.set_axisbelow(True); a.tick_params(length=0)
a=f.add_subplot(g[0,:]); st(a,'Three dated breaks in the wage gap','Wage of the job at the 90th percentile ÷ wage at the 10th, 399 jobs in 24 sectors. Bands: 90% range for each break date')
for l,h in((1983,1984),(1988,1991),(2002,2005)): a.axvspan(l-.5,h+.5 if h-l<2 else h,color='#efeeea',lw=0)
a.plot(t.index,t.p90_p10,color=bl,lw=2.2); a.set_ylim(1.5,4.4); a.set_xlim(1975.5,2024.8)
for X,y,s in((1978.6,3.75,'1976–83\ngap halves'),(1984.7,2.75,'1983–88\nraises\nstop'),(1991.6,2.75,'1988–2003\nslow narrowing'),(2006,2.75,'2003–24\ngap stops narrowing')): a.text(X,y,s,fontsize=10,color=ink,va='center')
for y,o in((1976,(8,2)),(1983,(-6,-16)),(1988,(0,-16)),(2003,(0,-16)),(2024,(-6,9))):
    v=t.p90_p10[y]; a.plot(y,v,'o',ms=8,color=bl,mec='white',mew=2,zorder=4); a.annotate(f'{v:.2f}',(y,v),xytext=o,textcoords='offset points',fontsize=10,ha='left' if y==1976 else 'center')
a.set_xticks([1976,1983,1988,1996,2003,2010,2017,2024])
a=f.add_subplot(g[1,0]); st(a,'Raises went from pro-low-wage to equal percentages','Average yearly raise in each period, before inflation (%)')
i=np.arange(4); 
for o,col,cn,lb in((-.19,bl,'annual_lowest','Lowest-paid tenth of jobs'),(.19,og,'annual_highest','Highest-paid tenth of jobs')):
    a.bar(i+o,T[cn],.35,color=col,label=lb)
    for u,v in zip(i+o,T[cn]): a.text(u,v+.35,f'{v:.1f}',ha='center',fontsize=9.5)
a.set_xticks(i,[f'{p[0]}–{str(p[1])[2:]}' for p in P]); a.set_ylim(0,22); a.set_yticks([0,5,10,15,20]); a.legend(frameon=False,loc='upper right',fontsize=9.5)
a=f.add_subplot(g[1,1]); st(a,'The gap has reopened, mostly through finance','Same ratio, wider set of jobs present in both 1996 and 2021')
for r,col,lb,yo in((G[0],og,'With banks and insurance',8),(G[1],bl,'Without them',-15)):
    a.plot([1996,2021],[r[1996],r[2021]],color=col,lw=2.2,marker='o',ms=8,mec='white',mew=2)
    a.annotate(f'{r[1996]:.2f}',(1996,r[1996]),xytext=(-8,3 if yo>0 else -8),textcoords='offset points',ha='right'); a.annotate(f'{r[2021]:.2f}  {lb}',(2021,r[2021]),xytext=(9,-4),textcoords='offset points')
a.set_xlim(1989,2046); a.set_ylim(1.5,3); a.set_xticks([1996,2021])
f.text(.06,.955,'When Tunisia’s negotiated wage scale changed course',fontsize=16,fontweight='bold'); f.text(.06,.925,'Entry wages set by collective agreements, 1976–2024',fontsize=11,color=mut)
f.text(.06,.035,'Legal minimum wages by job, without allowances; every job counts once, whatever its number of workers. Yearly values for 1977–82 are rebuilt from general raise decrees.\nSource: collective agreements and decrees published in the Journal Officiel (tncensus wage panel).',fontsize=8.8,color=mut)
f.savefig(S+'structural_shifts.png',dpi=200)
