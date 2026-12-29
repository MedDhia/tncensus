"""sheet of cells with a given value: python3 chk.py <n> <seed> <out> [resolved|all]"""
import json,sys,random,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from zoom import *
A=json.load(open('auto2.json')); R=set(json.load(open('resolved.json'))); K=sorted(k for k in A if k in R or 'all' in sys.argv); random.seed(int(sys.argv[2])); S=random.sample(K,min(len(K),int(sys.argv[1])))
sheet([(k.split('|')[0],int(k.split('|')[1]),int(k.split('|')[2]),f'{A[k]:.3f}') for k in S],'v/'+sys.argv[3],8); json.dump(S,open('v/chk.json','w'))
