"""Pay against output per worker, by sector (sector_1 to sector_4) and for the country (pay_vs_productivity).

Run from the repository root, after build.py. Needs pandas, pyarrow and matplotlib.
"""
import pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P='data-raw/wages/figures/'; W='inst/extdata/wages/'
NAME={'agriculture':'Agriculture','oil_gas_mining':'Oil and gas, mining','food':'Food, drinks, tobacco','textiles_clothing_leather':'Textiles, clothing, leather','chemicals':'Chemicals (incl. pharma)','building_materials':'Building materials, glass','mechanical_electrical':'Mechanical and electrical','other_manufacturing':'Other manufacturing','construction':'Construction','trade':'Trade and repair','transport':'Transport and storage','hotels_restaurants':'Hotels and restaurants','finance':'Finance'}
s=pd.read_parquet(W+'sector_productivity.parquet'); s['name']=s.sector.map(NAME); v=lambda c,y:s[s.year==y].set_index('name')[c]
two=lambda c:(v(c,2022)+v(c,2023))/2; e=v('employees_pct_2019',2023); d=pd.DataFrame({'ees_share':e,'adj':two('compensation_mTND')/two('value_added_mTND')/e*1e4,
 'va_month':two('value_added_mTND')/two('employed_thousand')/12*1e3,'pay_month':two('compensation_mTND')/(two('employed_thousand')*e/100)/12*1e3,
 'agreed_19_23':v('agreed_entry_wage_index',2023)/100,'vapw_19_23':v('output_per_worker_month',2023)/v('output_per_worker_month',2019)})
INK,SEC,GRID='#191919','#666666','#e6e6e6'; BL,OR,GR,GY='#257de0','#f47230','#00b894','#b5b5b5'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK})
def fig(h,title,sub,foot,left=.23,right=.94,top=.82,bottom=.16):
    F,a=plt.subplots(figsize=(10,h)); F.subplots_adjust(left=left,right=right,top=top,bottom=bottom)
    F.text(.03,1-.32/h,title,fontsize=15,fontweight='bold',va='top'); F.text(.03,1-.72/h,sub,color=SEC,fontsize=10.5,va='top'); F.text(.03,.14/h,foot,color=SEC,fontsize=8.5,va='bottom',linespacing=1.4)
    for z in a.spines.values(): z.set_visible(False)
    a.set_axisbelow(True); a.tick_params(length=0,colors=SEC); return F,a
hi=d[d.ees_share>70]
# 1 share
x=hi.sort_values('adj'); F,a=fig(5.8,'Hotels and oil pay workers the smallest share of what they produce','Labour’s share of value added, average 2022–23, counting the self-employed at an employee’s pay',
'Agriculture, trade and transport are left out: 41–60% of their workers are self-employed, so the result would rest on what they are assumed to earn.\nHotel pay in the accounts is uncertain (it jumps 48% in 2023). Sources: INS, Comptes de la nation; employee shares, 2019 labour force survey (ILO).')
c=[OR if k=='Hotels and restaurants' else BL for k in x.index]; a.barh(range(len(x)),x.adj,height=.6,color=c)
for i,v in enumerate(x.adj): a.annotate(f'{v:.0f}%',(v,i),xytext=(6,0),textcoords='offset points',va='center')
a.set_yticks(range(len(x)),x.index,color=INK); a.set_xlim(0,70); a.set_xticks([]); F.savefig(P+'sector_1_labour_share.png',dpi=200,facecolor='white')
# 2 dumbbell
y=d[d.agreed_19_23.notna()].sort_values('vapw_19_23'); F,a=fig(6.2,'Agreed raises were nearly the same whatever the sector produced','Increase from 2019 to 2023, before inflation',
'Agreed wage: median entry-wage raise of the sector’s jobs. Output per worker: value added at current prices ÷ employed people. \nFinance, transport, and oil and mining are left out: no comparable agreed wage for 2023.\nSources: tncensus wage_panel; INS accounts and prices; labour force survey (ILO).',top=.78,bottom=.18)
A=(y.agreed_19_23-1)*100;B=(y.vapw_19_23-1)*100;n=range(len(y)); a.hlines(n,np.minimum(A,B),np.maximum(A,B),color='#d0d0d0',lw=2,zorder=1)
a.scatter(B,n,s=90,color=BL,edgecolor='white',lw=1.5,zorder=3,label='Output per worker'); a.scatter(A,n,s=90,color=OR,edgecolor='white',lw=1.5,zorder=3,label='Agreed entry wage')
for i,(p,q) in enumerate(zip(A,B)):
    f=1 if q>=p else -1
    for v,g in((q,f),(p,-f)): a.annotate(f'{v:.0f}%',(v,i),xytext=(9*g,0),textcoords='offset points',va='center',ha='left' if g>0 else 'right',fontsize=9.5,bbox=dict(fc='white',ec='none',pad=.6),zorder=2)
a.axvline(32.2,color=SEC,lw=1,ls=(0,(4,3)),zorder=0); a.annotate('Consumer prices: +32%',(32.2,len(y)-.35),xytext=(-6,2),textcoords='offset points',ha='right',color=SEC,fontsize=9.5)
a.set_yticks(n,y.index,color=INK); a.set_ylim(-.6,len(y)); a.set_xlim(0,40); a.set_xticks([0,10,20,30,40]); a.xaxis.set_major_formatter('{x:.0f}%'); a.grid(axis='x',color=GRID)
a.legend(loc='lower left',bbox_to_anchor=(-.01,1.0),ncol=2,frameon=False,handletextpad=.3); F.savefig(P+'sector_2_raises_vs_productivity.png',dpi=200,facecolor='white')
# 3 lines
w=pd.read_parquet('inst/extdata/wages/wage_panel.parquet'); w=w[w.wage_entry.notna()&w.year.between(2010,2024)]
def idx(s,y1):
    p=w[w.sector==s].pivot_table(index='job_id',columns='year',values='real_entry'); 
    if 2010 not in p or y1 not in p: return None
    p=p.reindex(columns=range(2010,y1+1)).dropna(); 
    return (p.div(p[2010],axis=0)*100).median() if len(p) else None
L={}
for s in sorted(w.sector.unique()):
    if s in('banks','insurance'): continue
    v=idx(s,2024)
    if v is not None: L[s]=v
print(len(L),{k:round(v[2024],1) for k,v in L.items()}); D=pd.DataFrame(L)
F,a=fig(6,'Agreed wages move almost as one, except in insurance','Agreed entry wage after inflation, 2010 = 100, median job of each sector',
f'Grey: {len(L)} sectors with the same jobs observed every year from 2010 to 2024. Lowest: travel agencies and hotels; highest: salt works.\nInsurance stops in 2021. Banks are left out because their wages for 2008–11 are missing (from 2012 to 2021 they rose 23% after inflation).\nSource: tncensus wage_panel, from the Journal officiel; INS consumer prices.',left=.07,right=.76,top=.82,bottom=.18)
for s,v in L.items(): a.plot(v.index,v.values,color=GY,lw=1.1,alpha=.75)
m=D.median(axis=1); a.plot(m.index,m.values,color=OR,lw=2.4); a.plot(2024,m[2024],'o',ms=9,color=OR,mec='white',mew=1.5); a.annotate(f'Median of {len(L)} sectors: {m[2024]:.0f}',(2024,m[2024]),xytext=(10,0),textcoords='offset points',va='center')
for s,cx,lab in(('insurance',BL,'Insurance'),):
    v=idx(s,2021); print(s,None if v is None else v.round(0).to_dict())
    if v is not None: a.plot(v.index,v.values,color=cx,lw=2.4); a.plot(2021,v[2021],'o',ms=9,color=cx,mec='white',mew=1.5); a.annotate(f'{lab}: {v[2021]:.0f} (2021)',(2021,v[2021]),xytext=(10,0),textcoords='offset points',va='center')
a.grid(axis='y',color=GRID); a.set_xticks([2010,2015,2020,2024]); F.savefig(P+'sector_3_agreed_wages.png',dpi=200,facecolor='white')
# 4 scatter
F,a=fig(6.6,'Sectors that produce more per worker pay more','Dinars a month, average 2022–23, both scales logarithmic',
'Dashed lines: labour cost equal to 100%, 50% and 25% of output per worker. Labour cost includes employers’ social contributions. \nAgriculture, trade and transport are left out (many self-employed). Sources: INS, Comptes de la nation; labour force survey (ILO).',left=.1,right=.95,top=.84,bottom=.17)
z=np.array([800,40000]); 
for f,l in((1,'100%'),(.5,'50%'),(.25,'25%')): a.plot(z,z*f,color='#c4c4c4',lw=1,ls=(0,(4,3)),zorder=1); X=9000 if f==1 else 26000*(1 if f==.5 else 1.3); a.annotate(l,(X,X*f),color=SEC,fontsize=9,xytext=(-4,5),textcoords='offset points',ha='right')
a.scatter(hi.va_month,hi.pay_month,s=90,color=BL,edgecolor='white',lw=1.5,zorder=3)
off={'Other manufacturing':(-9,-4,'right'),'Mechanical and electrical':(-9,7,'right'),'Hotels and restaurants':(9,-6,'left'),'Finance':(-9,5,'right'),'Oil and gas, mining':(-9,3,'right')}
for k,q in hi.iterrows():
    ox,oy,ha=off.get(k,(9,-3,'left')); a.annotate(k,(q.va_month,q.pay_month),xytext=(ox,oy),textcoords='offset points',ha=ha,fontsize=9.5,bbox=dict(fc='white',ec='none',pad=.8),zorder=2)
a.set_xscale('log');a.set_yscale('log'); a.set_xlim(800,40000);a.set_ylim(450,14000); a.minorticks_off()
a.set_xticks([1000,2000,5000,10000,20000],['1,000','2,000','5,000','10,000','20,000']);a.set_yticks([500,1000,2000,5000,10000],['500','1,000','2,000','5,000','10,000']); a.grid(color=GRID); a.set_xlabel('Output per worker',color=SEC); a.set_ylabel('Labour cost per employee',color=SEC)
F.savefig(P+'sector_4_pay_vs_output.png',dpi=200,facecolor='white')
# 5 country
n0=pd.read_parquet(W+'pay_productivity.parquet').set_index('year')
INK,SEC,GRID='#191919','#666666','#e6e6e6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK})
F,A=plt.subplots(1,2,figsize=(12.5,5.8)); F.subplots_adjust(left=.05,right=.88,top=.74,bottom=.17,wspace=.5)
def base(a,ti,su,xt):
    a.set_title(ti,loc='left',fontsize=12,fontweight='bold',pad=24); a.text(0,1.035,su,transform=a.transAxes,color=SEC,fontsize=9.5)
    for z in a.spines.values(): z.set_visible(False)
    a.set_axisbelow(True); a.grid(axis='y',color=GRID,lw=1); a.tick_params(length=0,colors=SEC); a.set_xticks(xt)
def ln(a,s,c,lab,dy=0):
    s=s.dropna(); a.plot(s.index,s.values,color=c,lw=2,solid_capstyle='round'); a.plot(s.index[-1],s.iloc[-1],'o',ms=9,color=c,mec='white',mew=1.5,zorder=5)
    a.annotate(lab,(s.index[-1],s.iloc[-1]),xytext=(9,dy),textcoords='offset points',va='center',fontsize=10)
a=A[0]; base(a,'Agreed minimum wages fell behind productivity','Index, 1991 = 100, after inflation',[1991,2000,2010,2024]); L=n0[['output_per_worker_real','agreed_entry_wage_real','smig_real']].set_axis(['prod','neg','smig'],axis=1); I=(L/L.loc[1991]*100).loc[1991:2024]
ln(a,I['prod'],'#257de0',f"Output per worker: {I['prod'][2024]:.0f}"); ln(a,I.neg,'#f47230',f"Agreed entry wage: {I.neg[2024]:.0f}"); ln(a,I.smig,'#00b894',f"Legal minimum: {I.smig[2024]:.0f}"); a.set_ylim(75,180)
a=A[1]; base(a,'But labour’s share of company income rose','Total pay ÷ value added, non-financial companies',[2006,2010,2015,2020,2025]); a.yaxis.set_major_formatter('{x:.0f}%'); a.set_ylim(30,70)
n=n0.corporate_labour_share_pct.loc[2015:]; o=n0.corporate_labour_share_pct.loc[2006:2014]; a.plot(o.index,o.values,color='#6a4ce2',lw=2); ln(a,n,'#6a4ce2',f'{n[2025]:.0f}%'); a.plot(2006,o[2006],'o',ms=9,color='#6a4ce2',mec='white',mew=1.5); a.annotate(f'{o[2006]:.0f}%',(2006,o[2006]),xytext=(0,9),textcoords='offset points')
a.text(2014.5,47,'New accounting\nbase from 2015',color=SEC,fontsize=9)
F.text(.05,.94,'Tunisian pay: negotiated floors lagged productivity, total pay did not',fontsize=16,fontweight='bold')
F.text(.05,.89,'Agreed entry wage: median of the same 399 jobs in 24 sectors. Total pay includes employers’ social contributions.',color=SEC,fontsize=10.5)
F.text(.05,.03,'Output per worker: real GDP ÷ employed people (World Bank, ILO estimates of employment). Agreed wages: tncensus wage_panel, from the Journal officiel, deflated by consumer prices.\nCompany accounts: INS, Comptes de la nation; 2024 semi-final, 2025 provisional.',color=SEC,fontsize=9)
F.savefig(P+'pay_vs_productivity.png',dpi=200,facecolor='white')
