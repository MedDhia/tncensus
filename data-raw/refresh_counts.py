"""Rebuild colonial tables + crosswalk, then rewrite every quoted count in docs."""
import re, subprocess, os
import pandas as pd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
run=lambda *a: subprocess.run(a, check=True, capture_output=True)
run('python3','-I','data-raw/colonial_census/build.py')
run('python3','-I','data-raw/colonial_census/codebook.py')
run('python3','-I','data-raw/colonial_census/place_crosswalk.py')
subprocess.run(['Rscript','data-raw/colonial_census/place_crosswalk.R'],check=True,capture_output=True,env={**os.environ,'LANG':'en_US.UTF-8'})
i=pd.read_parquet('inst/extdata/colonial/index.parquet'); n,rows=len(i),int(i.n_rows.sum())
x=pd.read_csv('data-raw/colonial_census/place_crosswalk.csv',dtype=str,keep_default_na=False)
l=x[x.level.isin(['commune','cheikhat','locality'])]; m=l.match.isin(['exact','qualifier_stripped'])
link,coord=int(m.sum()),int((m&(l.lat!='')).sum())
def sub(p,pat,rep,count=1):
    s=open(p,encoding='utf-8').read(); s2,k=re.subn(pat,rep,s)
    assert k==count,(p,pat,k); open(p,'w',encoding='utf-8').write(s2)
sub('README.md',r'\*\* \d+ tables \([\d,]+ cells\)',f'** {n} tables ({rows:,} cells)')
sub('README.md',r'# List the \d+ transcribed tables',f'# List the {n} transcribed tables')
sub('README.md',r'\| `colonial_place_crosswalk` \| Crosswalk Table \| [\d,]+ \|',f'| `colonial_place_crosswalk` | Crosswalk Table | {len(x):,} |')
sub('README.md',r'\([\d,]+ links, [\d,]+ with coordinates\)',f'({link:,} links, {coord:,} with coordinates)')
sub('R/data.R',r"(data\.frame\} with )[\d,]+( rows and 16 columns:\n#' \\describe\{\n#'   \\item\{level\})",rf"\g<1>{len(x):,}\g<2>")
sub('R/data.R',r"no fuzzy matching is done\. Of the [\d,]+",f"no fuzzy matching is done. Of the {len(l):,}")
sub('R/data.R',r"locality rows, [\d,]+ are linked \([\d,]+ with",f"locality rows, {link:,} are linked ({coord:,} with")
for p in ('DESCRIPTION','man/tncensus-package.Rd'):
    sub(p,r'\(8\) \d+ tables',f'(8) {n} tables')
print(n,rows,len(x),link,coord)
