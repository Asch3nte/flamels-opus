import numpy as np, sys
from PIL import Image
g=np.asarray(Image.open(sys.argv[1]).convert('L'),dtype=np.float32)/255.
cx,cy=float(sys.argv[2]),float(sys.argv[3])
a0,a1=float(sys.argv[4]),float(sys.argv[5])
ang=np.radians(np.linspace(a0,a1,60))
for r in range(int(sys.argv[6]),int(sys.argv[7])):
    v=np.mean([g[int(cy-r*np.sin(a)),int(cx+r*np.cos(a))] for a in ang])
    if v>0.5: print(r,round(v,2))
