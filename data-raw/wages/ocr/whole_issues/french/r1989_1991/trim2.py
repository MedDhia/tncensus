import json,shutil,re,numpy as np
D={ # page: (rows dropped at the top, at the bottom); every bottom row dropped is the N.B. line under the table
}
for l in '''020-032_033 020-032_034 020-032_035 020-032_036 020-043_044 020-043_046 020-048_049 020-048_051 020-053_054 020-058_059 021-044_045 021-044_046 021-047_050 022-017_018 022-017_019 022-017_020 022-017_021 022-017_022 022-017_023 022-024_028 022-029_030 022-029_031 022-029_032 022-034_035 022-034_036 023-013_014 023-013_015 023-016_018 023-021_022 023-021_024 023-026_027 023-026_028 023-026_029 023-026_030 023-031_033 023-031_035'''.split(): D['1989-'+l]=(0,1)
D['1990-055-043_043']=(0,1); D['1989-023-016_017']=(1,0); D['1989-021-047_050']=(1,1)
for k,(a,b) in D.items():
    f=f'pages/vfr-{k}.json'; d=json.load(open(f)); n=len(d['ys']); shutil.copy(f,'trimbak/')
    for q in('ys','pp','own','conf'): d[q]=d[q][a:n-b]
    json.dump(d,open(f,'w')); g=np.diff(d['ys']); print(k,n,'->',len(d['ys']),'x',len(d['cols']),'gap %.1f'%(g.max()/np.median(g)),d['own'][0][:3],'|',d['own'][-1][:3])
