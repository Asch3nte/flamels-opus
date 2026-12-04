"""Mesure la vitesse angulaire d'une couche : pour chaque vitesse testée, superpose
les frames dérotées et mesure la netteté dans un anneau [r0,r1].
Usage : python3 rate.py <frames_dir> r0 r1"""
import sys, numpy as np
from PIL import Image
d=sys.argv[1]; r0,r1=float(sys.argv[2]),float(sys.argv[3])
fr=[Image.open(f'{d}/frame_{i:02d}.png').convert('L') for i in range(0,75,3)]
yy,xx=np.mgrid[0:1024,0:1024]; rr=np.hypot(xx-512,yy-513); m=(rr>r0)&(rr<r1)
for w in np.arange(-5.2,5.3,0.1):
    if abs(abs(w)-4.8)>0.45 : continue
    st=np.stack([np.asarray(f.rotate(w*i*3,resample=Image.BILINEAR,center=(512,513)))[m] for i,f in enumerate(fr)]).astype(float)
    med=np.median(st,0)
    print(f'{w:+.2f}  sharp={np.std(med):.2f}')
