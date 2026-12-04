import numpy as np, sys
from PIL import Image
g=np.asarray(Image.open(sys.argv[1]).convert('L'),dtype=np.float32)/255.
H,W=g.shape; step=2
ys,xs=np.mgrid[40:H-40:step,40:W-40:step]
ang=np.linspace(0,2*np.pi,40,endpoint=False)
def ann(r):
    s=np.zeros(ys.shape)
    for a in ang: s+=g[(ys+r*np.sin(a)).astype(int),(xs+r*np.cos(a)).astype(int)]
    return s/len(ang)
best=np.full(ys.shape,-9.);br=np.zeros(ys.shape)
for r in range(16,34,1):
    sc=np.minimum(ann(r),1)-0.5*(ann(r-6)+ann(r+7))
    # require ring bright everywhere: min over 8 sectors
    m=best<sc; best[m]=sc[m]; br[m]=r
out=[]; sc=best.copy()
for _ in range(int(sys.argv[2])):
    i=np.unravel_index(np.argmax(sc),sc.shape); y,x=ys[i],xs[i]
    out.append((int(x),int(y),int(br[i]),round(float(sc[i]),2)))
    sc[(np.abs(ys-y)<30)&(np.abs(xs-x)<30)]=-9
for o in out: print(*o)
