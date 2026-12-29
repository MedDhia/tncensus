import os,re,subprocess,sys,tempfile,csv,collections,time
import numpy as np, cv2
D=__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..'))+'/'+'cache/'
def src(f): return next(p for p in (D+'jort/'+f,D+'pdf/'+f,D+'jort/texts/'+f) if os.path.exists(p))
def render(f,p,dpi=300):
    r=subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(p),'-l',str(p),'-gray','-singlefile',src(f)],capture_output=True)
    return cv2.imdecode(np.frombuffer(r.stdout,np.uint8),0)
def clean(g):
    """ink mask without ruling lines, and the vertical rules"""
    o=cv2.threshold(g,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)[1]
    b=cv2.adaptiveThreshold(cv2.GaussianBlur(g,(3,3),0),255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,41,18)
    b=b|(o&cv2.erode(b,np.ones((1,1),np.uint8)))
    h=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,60),np.uint8)); v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((45,1),np.uint8))
    l=cv2.dilate(h|v,np.ones((3,3),np.uint8)); return b&~l,h,v
def words(b,v=None,gap=0.95):
    n,lab,st,_=cv2.connectedComponentsWithStats(b,8)
    hh=st[1:,3]; big=hh[(hh>=14)&(hh<=60)&(st[1:,2]<=60)&(st[1:,2]>=4)]
    if len(big)<20: return [],0
    H=float(np.median(big))
    ok=(st[:,3]>=.62*H)&(st[:,3]<=1.45*H)&(st[:,2]<=7*H)&(st[:,2]>=.12*H); ok[0]=False
    m=(ok[lab]*255).astype(np.uint8)
    d=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((1,int(gap*H)|1),np.uint8))
    if v is not None: d[cv2.dilate(v,np.ones((15,1),np.uint8))>0]=0
    n,_,s,_=cv2.connectedComponentsWithStats(d,8)
    return [(int(x),int(y),int(w),int(h)) for x,y,w,h,a in s[1:] if .65*H<=h<=1.9*H and w>=.25*H],H
_R=None
def rec(ims):
    global _R
    if _R is None:
        import rapidocr_onnxruntime as r
        import onnxruntime as ort; I=ort.InferenceSession
        import rapidocr_onnxruntime.utils as u
        def one(path,sess_options=None,providers=None):
            sess_options.intra_op_num_threads=1; sess_options.inter_op_num_threads=1; return I(path,sess_options=sess_options,providers=providers)
        u.InferenceSession=one; _R=r.RapidOCR().text_recognizer
    return _R([cv2.cvtColor(i,cv2.COLOR_GRAY2BGR) for i in ims])[0]
NUM=re.compile(r'^[\d.,]{1,9}$')
def read(g):
    b,_,v=clean(g); ws,H=words(b,v)
    if not ws: return []
    c=np.where(cv2.dilate(b,np.ones((3,3),np.uint8))>0,g,255).astype(np.uint8); P=int(.3*H)
    ims=[c[max(0,y-P):y+h+P,max(0,x-P):x+w+P] for x,y,w,h in ws]
    out=[]
    for (x,y,w,h),(t,s) in zip(ws,rec(ims)): out.append((x,y,w,h,t.replace(' ',''),float(s)))
    return out
DEC=re.compile(r'^\d{1,4}[.,]\d{3}$')
def crops(g):
    b,_,v=clean(g); ws,H=words(b,v)
    if not ws: return [],[]
    c=np.where(cv2.dilate(b,np.ones((3,3),np.uint8))>0,g,255).astype(np.uint8); P=int(.3*H)
    return ws,[c[max(0,y-P):y+h+P,max(0,x-P):x+w+P] for x,y,w,h in ws]
def best(f,p,rots=(0,90,270)):
    g=render(f,p); C=[]
    for r in rots:
        q=np.ascontiguousarray(np.rot90(g,r//90)); ws,ims=crops(q)
        wide=[i for i,w in enumerate(ws) if 1.7*w[3]<w[2]<6*w[3]]; pick=wide[::max(1,len(wide)//50)]
        n=sum(bool(re.match(r'^\d{1,4}[.,]?\d{3}$',t.replace(' ','')))*s for t,s in rec([ims[i] for i in pick]))/max(1,len(pick))*len(wide) if pick else 0
        C.append((n,r,ws,ims))
    n,r,ws,ims=max(C,key=lambda c:c[0])
    return n,r,[(*w,t.replace(' ',''),float(s)) for w,(t,s) in zip(ws,rec(ims))] if ims else []
