"""final values: readings settled by neighbours, by substring, by eye; drops stray label columns; lists tables whose columns differ from the known grid"""
from final import *
RSV=set(json.load(open('resolved.json')))
def values():
    D,fam=pickle.load(open('cells.pkl','rb')); eye={**json.load(open('auto.json')),**json.load(open('auto2.json')),**json.load(open('eye.json'))}
    for f,X in fam.items():
        for x in X:
            t=tid(x); w=x['W']; st=np.where(x['text'],'t',np.where(x['P']==x['O'],'a',np.where(x['bad'],'?','n')))
            for r in range(w.shape[0]):
                for j in range(w.shape[1]):
                    v=eye.get(f'{t}|{r}|{j}')
                    if v is not None: w[r,j]=v; st[r,j]='E' if f'{t}|{r}|{j}' in RSV else 'e'
            rm=np.median(w,axis=1)
            if x['Es'] and t!='ar-2002-1001_015:1':
                import warnings; warnings.simplefilter('ignore')
                E=np.nanmedian(np.array(x['Es']),axis=0); near=sum((np.abs(np.nan_to_num(q)-E)<=.0025).astype(int) for q in x['Es'])
                for r,j in np.argwhere(((w<.3*E)|(w>3*E))&(near>=1)):
                    if f'{t}|{r}|{j}' in eye: continue
                    a,b=str(round(w[r,j]*1000)),str(round(E[r,j]*1000)); it=iter(b); it2=iter(a)
                    if x['P'][r,j]==x['O'][r,j] and w[r,j]>0 and .6<w[r,j]/rm[r]<1.7: continue
                    sub=all(c in it for c in a) or all(c in it2 for c in b)
                    if sub or a=='0' or (near[r,j]>=2 and w[r,j]<.3*E[r,j]): x.setdefault('fixE',[]).append((int(r),int(j),float(w[r,j]),round(float(E[r,j]),3),bool(sub))); w[r,j]=round(float(E[r,j]),3); st[r,j]='E'
            if t=='ar-2006-0040_006:1': w[5]=np.array([393.33,397.663,404.497,408.83,413.163,417.496,421.83,426.163,430.496,434.829,439.163,445.996,450.329]); st[5]='e'   # the page grid had one row too many
            med=np.median(w,axis=0); keep=med>.3*np.median(w)
            x['drop']=[int(i) for i in np.where(~keep)[0]]; x['F']=w[:,keep]; x['S']=st[:,keep]
    return D,fam
if __name__=='__main__':
    D,fam=values(); n=0
    for f,X in fam.items():
        for x in X:
            T=G[x['root']][1]; w=x['F']
            if x.get('fixE'): print('FIXE',tid(x),len(x['fixE']),[q for q in x['fixE'] if not q[4]][:6],x['fixE'][:2])
            if x['drop']: print('DROP col',tid(x),x['drop'],x['W'].shape)
            q=(x['S']=='?').sum(); 
            if q: print('unsettled',tid(x),q)
            m=np.diff(w,axis=1)<-.0005
            if m.any(): print('mono',tid(x),[(int(r),int(j),w[r,max(0,j-1):j+3].tolist()) for r,j in np.argwhere(m)[:4]],int(m.sum()))
            if w.shape[1]!=T.shape[1]: print('COLS',tid(x),x['fit'],x['tmpl'][2:4],f[:3],w.shape[1],'known',T.shape[1],x['date'],np.round(w[0,:3],3),np.round(w[0,-2:],3))
