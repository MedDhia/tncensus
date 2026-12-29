"""headings between tables, read with tesseract -> date, basis, group, table number"""
import cv2,json,sys,re,subprocess,os,glob
sys.dont_write_bytecode=True; sys.path.insert(0,__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..'))+'/')
import jort_titles as J
def ocr(im,lang):
    ok,b=cv2.imencode('.png',im); return subprocess.run(['tesseract','-','-','-l',lang,'--psm','6'],input=b.tobytes(),capture_output=True,env=dict(os.environ,OMP_THREAD_LIMIT='1')).stdout.decode()
def split(d):
    """row index ranges of the separate tables of a page"""
    y=d['ys']; g=[b-a for a,b in zip(y,y[1:])]; s=sorted(g)[len(g)//2]; out=[[0]]
    for i,x in enumerate(g):
        if x>max(3.2*s,6*d['H']): out.append([i+1])
        else: out[-1].append(i+1)
    return out
def info(t):
    p=J.plain(t); o={}
    M='|'.join(J.MONTHS)
    m=re.findall(r'(\d{1,2}|1er|غرة|اول|l)\s*[er]*\s*('+M+r')\s*,?\s*((?:19|20)\d\d)',p); m=[x for x in m if not(x[2] in('1981','1982'))]
    o['dates']=sorted({f"{y}-{J.MONTHS[a]:02d}-{int(d) if d.isdigit() else 1:02d}" for d,a,y in m})
    o['basis']='hourly' if re.search(r'بالساعة|horaire|a l.heure|الساعة',p) else 'monthly' if re.search(r'بالشهر|الشهري|mensuel',p) else 'daily' if re.search(r'باليوم|اليومي|journalier',p) else None
    o['group']='execution' if re.search(r'التنفيذ|execution',p) else 'cadres' if re.search(r'الاطارات|اطارات|cadres',p) else 'maitrise' if re.search(r'التسيير|الاشراف|maitrise',p) else None
    m=re.search(r'(?:عدد|tableau n\S*|numero)\s*(\d{1,2})\b',p); o['table']=int(m[1]) if m else None
    m=re.search(r'\b(48|40)\s*(?:ساعة|heures|h\b)',p); o['regime']=m[1] if m else None
    o['supp']='437' in p
    return o
def heads(js):
    d=json.load(open(js)); im=cv2.imread(js[:-4]+'png',0); S=split(d); lang='fra' if d['pdf'][:2]=='fr' else 'ara'; out=[]; W=im.shape[1]
    for k,r in enumerate(S):
        top=0 if k==0 else int(d['ys'][S[k-1][-1]]+1.2*d['H']); y=int(d['ys'][r[0]]-.8*d['H']); t=ocr(im[top:y],lang)
        y2=int(d['ys'][r[-1]]+.8*d['H']); f=ocr(im[y2:min(im.shape[0],y2+int(7*d['H']))],lang)
        out.append(dict(rows=r,text=t,foot=f,**dict(info(t),supp=info(f)['supp'])))
    json.dump(out,open(js[:-4]+'head','w'),ensure_ascii=False); return js,out
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    F=[f for f in sorted(glob.glob('pages/*.json')) if not os.path.exists(f[:-4]+'head')][:int(sys.argv[1])]
    with ThreadPoolExecutor(3) as ex:
        for js,o in ex.map(heads,F): print(js[6:-5],[(len(x['rows']),x['dates'],x['basis'],x['group'],x['table'],x['regime'],x['supp']) for x in o],flush=True)
