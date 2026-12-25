"""faded tables: one raise per row against a neighbouring date, estimated from all partly read cells; predicted values are shown over the scan"""
import pickle,json,numpy as np,cv2,sys,difflib
from final import tid
from pages import cellimgs
D,fam=pickle.load(open('cells.pkl','rb')); X={tid(x):x for v in fam.values() for x in v}
S=lambda v:str(int(round(v*1000)))
def sim(a,b): return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
def fit(x,refs):
    n,m=x['W'].shape; P=np.zeros((n,m)); info=[]
    for i in range(n):
        best=None
        for name,T in refs:
            if T.shape[1]!=m: continue
            cs=set()
            for M in (x['O'],x['P']):
                for j in range(m):
                    d=round(M[i,j]-T[i,j],3)
                    if M[i,j]>0 and abs(d)<.35*T[i,j]: cs.add(d)
            for c in cs:
                s=np.mean([max(sim(S(x['O'][i,j]),S(T[i,j]+c)),sim(S(x['P'][i,j]),S(T[i,j]+c))) for j in range(m)]); e=sum(abs(x['O'][i,j]-T[i,j]-c)<.0011 or abs(x['P'][i,j]-T[i,j]-c)<.0011 for j in range(m)); q=(s+.3*e/m,name,c,e,round(s,3))
                if best is None or q>best[0]: best=(q,T[i]+c)
        if best is None: info.append((0,'none',[T.shape for _,T in refs],x['O'][i][:4].tolist(),0)); continue
        P[i]=best[1]; info.append(best[0])
    return P,info
def show(x,P,out,cols=None):
    d=json.load(open(x['file'])); im=cv2.imread(x['file'][:-4]+'png',0); C=cellimgs(im,dict(d,ys=[d['ys'][i] for i in x['ids']])); m=P.shape[1]; R=[]
    for i in range(len(P)):
        r=[]
        for j in cols or range(m):
            c=C[i][j if not x['rev'] else len(d['cols'])-1-j]; s=min(30/c.shape[0],118/c.shape[1]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); t=np.full((46,122),255,np.uint8); t[15:15+c.shape[0],2:2+c.shape[1]]=c; same=abs(P[i,j]-x['O'][i,j])<.0011 or abs(P[i,j]-x['P'][i,j])<.0011
            cv2.putText(t,('' if same else '*')+f'{P[i,j]:.3f}',(3,12),0,.42,0,1); t[-1]=160; t[:,-1]=160; r.append(t)
        R.append(np.hstack(r))
    cv2.imwrite(out,np.vstack(R)); print(out,R[0].shape[1],46*len(R))
if __name__=='__main__':
    J=[('var-1999-060-054_064:0',['var-1999-060-054_061:0','var-1999-060-054_067:0']),('var-1999-060-054_064:1',['var-1999-060-054_061:1','var-1999-060-054_067:1']),
       ('var-1999-060-054_065:0',['var-1999-060-054_062:0','var-1999-060-054_068:0']),('var-1999-060-054_065:1',['var-1999-060-054_062:1','var-1999-060-054_068:1']),
       ('var-1999-059-027_029:0',['var-1999-059-027_030:0','var-1999-059-027_031:0']),('var-1999-059-027_029:1',['var-1999-059-027_030:1','var-1999-059-027_031:1']),('var-1999-059-027_329:0',['var-1999-059-027_030:12','var-1999-059-027_031:13']),
       ('var-1999-059-057_059:0',['var-1999-059-057_060:0','var-1999-059-057_061:0']),('var-1999-048-073_079:0',['var-1999-048-073_080:0','var-1999-048-073_081:0'])]
    O={}
    for t,r in J:
        x=X[t]; P,info=fit(x,[(q[-6:],X[q]['W']) for q in r]); O[t]=P
        print(t,P.shape); [print('  ',i,*q[1:]) for i,q in enumerate(info)]; show(x,P,'v/fad_'+t[-5:].replace(':','_')+'.png')
    pickle.dump(O,open('faded.pkl','wb'))
    for t,r,c in (('064:0','067:0',-.07),('064:1','067:1',-14.56),('065:0','068:0',-.07),('065:1','068:1',-14.56)):
        p='var-1999-060-054_'; O[p+t]=X[p+r]['W']+c; show(X[p+t],O[p+t],'v/fad_'+t.replace(':','_')+'.png')
    pickle.dump(O,open('faded.pkl','wb'))
