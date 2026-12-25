"""text of every non-table page: txt/<key>_<page>.txt (first line: text|ocr). First two pages of every document first."""
from ident import ptext,X
import glob,os,re,subprocess,json,sys
def job(a):
    k,p=a; f=f'txt/{k}_{p:03d}.txt'
    if os.path.exists(f): return
    try: t,h=ptext(k,p); open(f,'w').write(h+'\n'+t)
    except Exception as e: print(k,p,repr(e)[:80],flush=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    A=[];B=[]
    for g in sorted(glob.glob('pages/*.done')):
        k=os.path.basename(g)[:-5]; N=int(re.search(rb'Pages:\s+(\d+)',subprocess.run(['pdfinfo',X+k+'.pdf'],capture_output=True).stdout)[1])
        for p in range(1,N+1):
            if not os.path.exists(f'pages/{k}_{p:03d}.json'): (A if p<=2 else B).append((k,p))
    J=A if len(sys.argv)<2 else A+B; print(len(A),len(B),flush=True)
    with ProcessPoolExecutor(2) as ex: list(ex.map(job,J,chunksize=4))
