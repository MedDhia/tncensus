import cv2,sys,numpy as np
I=[cv2.imread(f'v/ov_{p}.png') for p in sys.argv[2:]]; w=max(i.shape[1] for i in I); cv2.imwrite('v/'+sys.argv[1],np.vstack([cv2.copyMakeBorder(i,0,6,0,w-i.shape[1],0) for i in I]))
