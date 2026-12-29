import cv2,sys
for l in open('cuts.txt'):
    q=l.split(); 
    for n in range(1,len(q)-2):
        f=f'pages/{q[0]}_{int(q[1])+300*n:03d}.png'; im=cv2.imread(f,0); S=max(im.shape)/1500; y=int((float(q[1+n].split(':')[0].split('~')[1])+2)*S); im[:y]=255; cv2.imwrite(f,im)
