import re,glob,collections,sys,os,json
from seg import *
def pages(iss): return sorted(int(f[-7:-4]) for f in glob.glob(f'../ocr/itxt/{iss}_*.txt'))
def scan(iss):
    for p in pages(iss):
        raw=open(f'../ocr/itxt/{iss}_{p:03d}.txt').read(); t=re.sub(r'\s+',' ',J.plain(raw)); t=re.sub(r"[‘’`']+","'",t); h=[]
        pat=r'(portant agr\S+|avenant\s*(?:n\S*)?\s*(\d+)?|)\s?.{0,60}?(conventions? collectives?)(.{0,110})' if iss[:2]=='fr' else r'(الملحق التعديلي|بالمصادقه على|بالمصادقة على)(.{0,45}?)(المشترك\S*)(.{0,90})'
        for m in re.finditer(pat,t): h.append((sector(m[4]) or '?'+m[4][:45],(m[2] or '')[-6:]))
        T=f'../ocr/pages/i_{iss}_{p:03d}.json'; s=''
        if os.path.exists(T): d=json.load(open(T)); s=f" [{len(d['ys'])}x{len(d['cols'])}]"
        yield p,collections.Counter(h).most_common(4),s
if __name__=='__main__':
    for iss in sys.argv[1:]:
        print('##',iss,len(pages(iss)))
        for p,c,s in scan(iss):
            if c or s: print(p,s,'; '.join(f'{a}|{b}x{n}' for (a,b),n in c))
