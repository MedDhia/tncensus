from odd import *
import collections,warnings; warnings.simplefilter('ignore')
c=collections.Counter(); S=[]
OK=json.load(open('odd_ok.json'))
for f,X in fam.items():
    for x in X:
        if x['doc'] in('ar-2014-0022','ar-2022-0034','ar-2022-0026') or not x['Es'] or len(x['Es'])<2: continue
        Q=np.array(x['Es']); Q=Q[:,:,[k for k in range(Q.shape[2]) if k not in x['drop']]]
        if Q.shape[1:]!=x['F'].shape: continue
        E=np.nanmedian(Q,axis=0); near=(np.abs(Q-E)<.0008).sum(0); w=x['F']; d=np.abs(w-E)
        m=(near>=2)&(near>=.75*(~np.isnan(Q)).sum(0))&(d>.0011)&(d<.0045)&(x['S']!='t')
        # rows where the deviation is systematic (rounding of the factor) are not suspicious
        for r,j in np.argwhere(m):
            if m[r].sum()>4: c['row']+=1; continue
            k=f'{tid(x)}|{r}|{j}'; e=round(float(E[r,j]),3); same=abs(x['P'][r,j+0]-e)<.0006 or abs(x['O'][r,j]-e)<.0006 if not x['drop'] else False
            c[(str(x['S'][r,j]),'a reader gives E' if same else '')]+=1; S.append((x,int(r),int(j),e,bool(same)))
if __name__=='__main__':
    print(c,len(S)); W,H=200,46; T=[]
    for n,(x,r,j,e,s_) in enumerate(S[:480]):
        z=cell(x,r,j); s=min(28/z.shape[0],190/z.shape[1]); z=cv2.resize(z,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        b=np.full((H,W),255,np.uint8); b[17:17+z.shape[0],4:4+z.shape[1]]=z; cv2.putText(b,f"{n} {x['F'][r,j]:.3f}{x['S'][r,j]} {e:.3f}",(3,12),0,.4,0,1); b[-1]=150; b[:,-1]=150; T.append(b)
    while len(T)%8: T.append(np.full((H,W),255,np.uint8))
    R=[np.hstack(T[k:k+8]) for k in range(0,len(T),8)]
    for p in range(0,len(R),20): cv2.imwrite(f'tight{p//20}.png',np.vstack(R[p:p+20]))
    print((len(R)+19)//20)
