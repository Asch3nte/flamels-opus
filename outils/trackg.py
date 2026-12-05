import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import police, FRAMES, RACINE
import numpy as np, sys, json
from PIL import Image
D=FRAMES+'/frame_%02d.png'
fr=[np.asarray(Image.open(D%i).convert('L')).astype(float) for i in range(75)]
seeds=json.loads(sys.argv[1])
h=13; R=20
out={}
for name,(x,y) in seeds.items():
    path=[(0,x,y)]
    tpl=fr[0][y-h:y+h+1,x-h:x+h+1].copy()
    for i in range(1,75):
        g=fr[i]; best=None
        for dy in range(-R,R+1):
            for dx in range(-R,R+1):
                yy,xx=y+dy,x+dx
                p=g[yy-h:yy+h+1,xx-h:xx+h+1]
                # compare only greyish pixels of template (glyph) -> mask
                m=(tpl>60)&(tpl<170)
                if m.sum()<10: m=tpl>60
                e=np.mean((p[m]-tpl[m])**2)+0.3*np.mean(np.clip(p[~m]-60,0,None)*(p[~m]<170))
                if best is None or e<best[0]: best=(e,xx,yy)
        e,x,y=best
        path.append((i,x,y,round(e)))
        tpl=0.6*tpl+0.4*g[y-h:y+h+1,x-h:x+h+1]
    out[name]=path
json.dump(out,open(sys.argv[2],'w'))
