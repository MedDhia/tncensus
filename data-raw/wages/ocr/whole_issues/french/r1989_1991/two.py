"""python3 two.py out vdoc:page ... : rulers side by side"""
import sys,cv2,subprocess,numpy as np
o=subprocess.run(['python3','rul.py']+sys.argv[2:],capture_output=True,text=True).stdout.split('\n'); F=[l.split()[0] for l in o if l]
I=[cv2.imread(f) for f in F]; h=max(i.shape[0] for i in I); cv2.imwrite(f'v/{sys.argv[1]}.png',np.hstack([cv2.copyMakeBorder(i,0,h-i.shape[0],0,8,0,value=(0,0,0)) for i in I])); print([i.shape for i in I])
