"""a wage below the one before it: put the misprint mark on the cell that is out of line, not always on the lower one"""
import glob,sys
n=0
for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
    L=open(f).read().split('\n'); ocr=False
    for i,l in enumerate(L):
        if l.startswith('@grid'): ocr=False
        if l.startswith('ocr: all'): ocr=True
        if ocr and ' | ' in l and not l.startswith(('cols','sen','stay','#')):
            a,b=l.split(' | ',1); t=b.split()
            try: v=[float(q.rstrip('*~')) for q in t]
            except ValueError: continue
            for q in range(2,len(v)):
                if v[q]<v[q-1]-.0005 and t[q].endswith('*') and t[q-1][-1].isdigit() and v[q]>=v[q-2]-.0005 and (v[q-1]>v[q+1] if q+1<len(v) else v[q-1]>1.1*v[q]): t[q]=t[q][:-1]; t[q-1]+='*'; n+=1
            L[i]=a+' | '+' '.join(t)
    open(f,'w').write('\n'.join(L))
print('moved',n)
