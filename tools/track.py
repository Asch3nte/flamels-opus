import numpy as np, sys, glob
from PIL import Image
d=sys.argv[1]
files=sorted(glob.glob(d+'/frame_*.png'))
step=4
ang=np.linspace(0,2*np.pi,48,endpoint=False)
for f in files:
    g=np.asarray(Image.open(f).convert('L'),dtype=np.float32)/255.
    H,W=g.shape
    ys,xs=np.mgrid[100:H-100:step,100:W-100:step]
    best=np.full(ys.shape,-9.)
    # inner darkness: sample points at r=10..50
    inner=np.zeros(ys.shape)
    n=0
    for r in (12,25,38,50):
        for a in ang[::2]:
            inner+=g[(ys+r*np.sin(a)).astype(int),(xs+r*np.cos(a)).astype(int)];n+=1
    inner/=n
    for r in range(58,80,2):
        ring=np.zeros(ys.shape)
        for a in ang:
            ring+=g[(ys+r*np.sin(a)).astype(int),(xs+r*np.cos(a)).astype(int)]
        ring/=len(ang)
        best=np.maximum(best,ring-2*inner)
    # pick 3 peaks with suppression
    sc=best.copy();pk=[]
    for _ in range(3):
        i=np.unravel_index(np.argmax(sc),sc.shape);y,x=ys[i],xs[i];pk.append((int(x),int(y),round(float(sc[i]),2)))
        sc[(np.abs(ys-y)<120)&(np.abs(xs-x)<120)]=-9
    print(f.split('/')[-1][6:8],pk)
