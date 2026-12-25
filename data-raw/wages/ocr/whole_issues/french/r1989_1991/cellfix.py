"""second pass over cells: neighbours in time decide between the two readings; the rest is listed for the eye"""
from final import *
from match import z,link,halves
PG={}
RL=json.load(open('relat.json'))
def raw(x):
    if tid(x) in RL:
        o=RL[tid(x)]; f=lambda M:[[ (float(z(v) or 0)/1000) for v in r] for r in M]; return f(o['pp']),f(o['own']),False
    d=PG.setdefault(x['file'],json.load(open(x['file']))); a=[d['pp'][i] for i in x['ids']]; b=[d['own'][i] for i in x['ids']]
    f=lambda M:[[ (float(z(v) or 0)/1000) for v in r] for r in M]
    if d.get('half'): return halves(f(a)).tolist(),halves(f(b)).tolist(),False
    return f(a),f(b),d.get('src')=='text'
def fitted(T,V):
    """expected V from grid T: common factor, or constant amount per row; returns E and share fitted"""
    s,h=link(T,V)
    if not h: return None,0
    if h[0]=='x':
        # factor known only to rounding: accept +-1.6 millimes
        return T*h[1],s
    return T+np.array([a if a is not None else np.nan for a in h[1]])[:,None],s
def main():
    D=final(); fam=collections.defaultdict(list); C=collections.Counter()
    for (s,doc),X in D.items():
        for x in X:
            if not x.get('date'): continue
            P,O,tx=raw(x); al=False
            if tid(x) in RL: x['V']=np.array(O)[:,::-1] if x['rev'] else np.array(O); x['Q']=np.where(np.array(P)==np.array(O),2,1); x['Q']=x['Q'][:,::-1] if x['rev'] else x['Q']; x['relat']=1
            if x['V'].shape[1]!=len(P[0]) : 
                if tx: P=O=x['V'].tolist(); al=True
                else: C['shape?']+=1; continue
            P,O=np.array(P),np.array(O)
            if x['rev'] and not al: P,O=P[:,::-1],O[:,::-1]
            x['P'],x['O'],x['text']=P,O,tx; x['W']=x['V'].copy(); x['st']=np.where(tx,3,x['Q'])
            fam[(s,)+x['root'][3:]].append(x)
    for g,(l,T) in G.items():
        if (g[0],)+g[3:] in fam or True:
            pass
    todo=[]
    for f,X in fam.items():
        s=f[0]; N=len(X[0]['V'])
        ref=[(g[2],T) for g,(l,T) in G.items() if g[1][:1]!='x' and g[0]==s and g[4]==f[2] and g[5:]==f[3:5] and len(T)==N and g[3:]==f[1:]]
        X.sort(key=lambda x:x['date'])
        for it in (0,1):
            for i,x in enumerate(X):
                cand=[(abs(j-i),y['W'],y['doc']==x['doc']) for j,y in enumerate(X) if j!=i and abs(j-i)<=5 and len(y['W'])==len(x['W'])]
                cand+=[(99,T,0) for d,T in ref]
                Es=[]
                for _,T,_ in cand:
                    m,n=T.shape[1],x['W'].shape[1]; b=None
                    for o in ([0] if m==n else range(abs(m-n)+1) if abs(m-n)<=6 else []):
                        if m>=n: E,sh=fitted(T[:,o:o+n],x['W'])
                        else:
                            e,sh=fitted(T,x['W'][:,o:o+m]); E=None
                            if e is not None: E=np.full(x['W'].shape,np.nan); E[:,o:o+m]=e
                        if E is not None and (b is None or sh>b[0]): b=(sh,E)
                    if b and b[0]>=.45: Es.append(b)
                Es=[e for _,e in sorted(Es,key=lambda q:-q[0])[:4]]; x['nE']=len(Es)
                near=lambda v,E:~np.isnan(E)&(np.abs(v-E)<=.0021)
                S=lambda v:sum((near(v,E).astype(int) for E in Es),np.zeros(v.shape,int))
                sp,so,sw=S(x['P']),S(x['O']),S(x['W'])
                sm=np.zeros(x['V'].shape,bool)
                dif=x['P']!=x['O']
                x['W']=np.where(dif&(sp>so),x['P'],x['O']); x['sup']=np.maximum(sp,so)
                x['E']=Es[0] if Es else None; x['Es']=Es
        for x in X:
            if x['text']: C['text']+=x['W'].size; 
            C['cells']+=x['W'].size; C['tables']+=1; dif=(x['P']!=x['O'])
            if not x['nE']: C['tables no neighbour']+=1
            C['differ']+=int(dif.sum()); C['differ, settled by neighbour']+=int((dif&(x['sup']>0)).sum()); bad=(x['sup']==0)
            C['no support']+=int(bad.sum()); C['no support, readers differ']+=int((bad&dif).sum())
            mono=np.zeros(bad.shape,bool); w=x['W']; mono[:,1:]=np.diff(w,axis=1)<-.0005
            C['not increasing']+=int(mono.sum())
            x['bad']=bad; x['mono']=mono
            if bad.sum(): todo.append((int(bad.sum()),round(float(bad.mean()),2),tid(x),f,x['date'],x['nE']))
    pickle.dump((D,fam),open('cells.pkl','wb')); print(C)
    todo.sort(reverse=True); print(len(todo)); [print(*t) for t in todo[:60]]
    for (s,d),X in D.items():
        for x in X:
            if x['bl']['regime'] and x['bl']['regime']!=x['root'][6]: C['reg']+=1; print('regime',tid(x),x['bl']['regime'],x['root'][3:]) if C['reg']<30 else 0
main()
