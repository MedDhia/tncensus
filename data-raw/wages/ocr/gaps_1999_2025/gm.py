import sys; sys.path[:0]=['../gap','../ocr']
from match import *
SEC={'ar-2009-0032':'alcoholic_beverages','ar-2009-0037':'cleaning_products','ar-2009-0039':'dyeing_laundries','ar_2009_016':'soft_drinks','ar_2006_007':'salt_works','ar_2006_008':'mechanics_fuel_stations'}
MAP=json.load(open('realsector.json'))
def sec(k,p): 
    if k=='ar-2006-0009' and p>=19: return 'mechanics_fuel_stations'
    return SEC.get(k) or MAP.get(k,[None])[0] or IDX[k]['sector']
def tabs():
    out=[]
    for f in sorted(glob.glob('../gap/r/*.gj')):
        d=json.load(open(f)); k=d['pdf'][:-4]; p=d['page']
        for ti,t in enumerate(d['tabs']):
            V,Q=consensus(t); med=np.array([np.median(r[r>0]) if (r>0).any() else 0 for r in V])
            for b,sel in (('hourly',med<30),('monthly',med>=30)):
                i=np.flatnonzero(sel)
                if len(i): 
                    B,q=V[i],Q[i]; rev=np.sign(np.diff(B,axis=1)).sum()<0
                    if rev: B,q=B[:,::-1],q[:,::-1]
                    out.append(dict(id=f'{k}_{p:03d}:{ti}{b[0]}',key=k,page=p,ti=ti,basis=b,rows=i.tolist(),V=B,Q=q,rev=bool(rev),sector=sec(k,p)))
    return out
def cand(t,G,n=3):
    out=[]
    for k,(lab,T) in G.items():
        if k[0]!=t['sector']: continue
        if T.shape==t['V'].shape:
            s,h=link(T,t['V']); out.append((round(float(s),3)+(.001 if k[4]==t['basis'] else 0),k,h[1] if h and h[0]=='x' else '+'))
    return sorted(out,key=lambda x:-x[0])[:n]
if __name__=='__main__':
    G=known()
    for t in tabs():
        c=cand(t,G,2); print(t['id'],t['sector'],t['V'].shape,'agree',round(float((t['Q']==2).mean()),3),'med',round(float(np.median(t['V'])),3),[(x[0],x[1][2],x[1][3],x[1][4][:1],x[1][5]) for x in c])
