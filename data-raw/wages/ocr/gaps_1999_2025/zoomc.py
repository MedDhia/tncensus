"""zoomc.py out ncol 'id r c' ... or auto : cell crops, enlarged, neighbours visible"""
import sys,cv2,json,pickle,numpy as np
P={t['id']:t for t in pickle.load(open('../gap/settled.pkl','rb'))}; nc=int(sys.argv[2]); L=[]
if sys.argv[3]=='auto':
    skip=sys.argv[4:]
    for i,t in P.items():
        if i in skip: continue
        for r,c in zip(*np.nonzero(np.isin(t['S'],['?','p','X']))): L.append((i,int(r),int(c)))
else:
    for a in sys.argv[3:]: i,r,c=a.split('/'); L.append((i,int(r),int(c)))
S=[]; cache={}; W=430
for i,r,c in L:
    t=P[i]; f=f"../gap/r/{t['key']}_{t['page']:03d}"
    if f not in cache: cache[f]=(json.load(open(f+'.gj')),cv2.imread(f+'.g.png',0))
    d,g=cache[f]; q=d['tabs'][t['ti']]; y=q['ys'][t['rows'][r]]; j=len(q['cols'])-1-c if t['rev'] else c; a,b=q['cols'][j]; H=q['H']
    im=g[int(y-1.1*H):int(y+1.1*H),max(0,a-25):b+25]; im=cv2.resize(im,(W,int(im.shape[0]*W/im.shape[1])),interpolation=cv2.INTER_CUBIC); im=cv2.copyMakeBorder(im[:150],0,max(0,150-im.shape[0]),0,8,cv2.BORDER_CONSTANT,value=200)
    v=sorted({x for (k,x) in t['pv'][r][c]}); h=np.full((16,W+8),255,np.uint8); cv2.putText(h,f"{i[3:]} {r},{c} F{t['F'][r,c]} n{v[:2]}",(2,12),0,.37,0,1); S.append(np.vstack([h,im]))
while len(S)%nc: S.append(np.full_like(S[0],255))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(S[k:k+nc]) for k in range(0,len(S),nc)])); print(len(L))
