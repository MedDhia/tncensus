"""second and later tables of one page: whiten what stands above them, so their own heading is read"""
import cv2,os
for l in open('dcuts.txt'):
    q=l.split()
    if len(q)<6: continue
    k={'P':1,'W':.8541}.get(q[3]) or float(q[3][1:].split(',')[0])
    for n in range(1,len(q)-4):
        f=f'pages/vfr-{q[0]}_{int(q[1])+300*n:03d}.png'
        if not os.path.exists(f): print('no',f); continue
        im=cv2.imread(f,0); S=max(im.shape)/1500; y=int((float(q[4+n-1].split(':')[0].split('~')[1])+2)/k*S); im[:y]=255; cv2.imwrite(f,im); print(f,y)
