"""templates: first grid of each sector whose rows/cols match; print 1983 vs 1988 ratio per table"""
import re,glob,pickle,os,numpy as np
H='/home/user/tncensus/data-raw/wages/transcribed/history/'
def grids(f):
    t=open(f).read(); out=[]
    for s in re.split(r'\n(?=@agreement )',t)[1:]:
        jd=re.search(r'jort_date=(\S+)',s)[1]
        for x in re.split(r'\n(?=(?:#[^\n]*\n)*@grid )',s)[1:]:
            L=[l for l in x.split('\n') if ' | ' in l and not l.startswith(('seniority','stay','#','note','title'))]
            lab=[l.split(' | ',1)[0] for l in L if l.split(' | ',1)[1].strip()]; L=[l for l in L if l.split(' | ',1)[1].strip()]; V=[[int(round(float(c.strip('*~'))*1000)) if c[:1].isdigit() else None for c in l.split(' | ',1)[1].split()] for l in L]
            g=lambda k:(re.search(k+r'=(\S+)',x.split('ocr:')[0].split('img:')[0]) or [0,''])[1]
            c=lambda k:(re.search('^'+k+r': (.*)$',x,re.M) or [0,''])[1]
            out.append(dict(jd=jd,eff=g('effective'),basis=g('basis'),reg=g('regime'),grp=g('group'),sup=g('supplement'),lab=lab,V=V,cols=c('cols'),sen=c('seniority'),stay=c('stay'),tab=g('table')))
    return out
if __name__=='__main__':
    for f in sorted(glob.glob(H+'*.txt')):
        gs=[g for g in grids(f) if g['jd']<'1991-12']; 
        if not gs or 'banks' in f or 'construction.txt'==os.path.basename(f) or 'textile' in f: continue
        e=min(g['eff'] for g in gs)
        print('##',os.path.basename(f)[:-4])
        for g in gs:
            if g['eff']==e: print('  t',g['tab'],g['basis'][0],g['reg'],g['grp'],g['sup'],len(g['lab']),'x',len(g['cols'].split()),'|',' / '.join(g['lab'])[:700],'| cols',g['cols'][:4],g['cols'][-4:],'| sen',g['sen'][:110],'| stay',g['stay'],'| V',[(v or [0])[0] for v in g['V']])
