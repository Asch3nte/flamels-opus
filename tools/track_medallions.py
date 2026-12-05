"""Suit sur les 75 frames : centres des médaillons A B C, position et rotation
propre des satellites A1 B1 C1 (et B2). Sortie JSON.
Rotation = angle (degrés, sens antihoraire à l'écran) dont le glyphe est tourné
par rapport à sa forme 0° (A1 : frame 00 ; B1, C1 : frame 12).
Usage : python3 track_medallions.py <frames_dir> <sortie.json>"""
import sys, json, numpy as np
from PIL import Image
d,outp=sys.argv[1],sys.argv[2]
F=[np.asarray(Image.open(f'{d}/frame_{i:02d}.png').convert('L'),dtype=np.float32)/255. for i in range(75)]
ang=np.linspace(0,2*np.pi,48,endpoint=False)
def medallions(g):
    H,W=g.shape; st=4
    ys,xs=np.mgrid[100:H-100:st,100:W-100:st]
    inner=np.zeros(ys.shape);n=0
    for r in (12,25,38,50):
        for a in ang[::2]:
            inner+=g[(ys+r*np.sin(a)).astype(int),(xs+r*np.cos(a)).astype(int)];n+=1
    inner/=n; best=np.full(ys.shape,-9.)
    for r in range(58,80,2):
        ring=sum(g[(ys+r*np.sin(a)).astype(int),(xs+r*np.cos(a)).astype(int)] for a in ang)/len(ang)
        best=np.maximum(best,ring-2*inner)
    pk=[];sc=best.copy()
    for _ in range(3):
        i=np.unravel_index(np.argmax(sc),sc.shape);y,x=ys[i],xs[i];pk.append((int(x),int(y)))
        sc[(np.abs(ys-y)<120)&(np.abs(xs-x)<120)]=-9
    return pk
def ringscore(g,x,y,r=20):
    a=np.linspace(0,2*np.pi,32,endpoint=False)
    def s(rr):
        px=(x+rr*np.cos(a)).astype(int);py=(y+rr*np.sin(a)).astype(int)
        if px.min()<0 or py.min()<0 or px.max()>=1024 or py.max()>=1024: return -9
        return g[py,px].mean()
    return max(s(rr) for rr in (r-2,r,r+2))-0.5*(s(r-7)+s(r+8))
def crop(g,x,y,h=15):
    x,y=int(round(x)),int(round(y))
    if x-h<0 or y-h<0 or x+h+1>1024 or y+h+1>1024: return None
    return g[y-h:y+h+1,x-h:x+h+1]
yy,xx=np.mgrid[-15:16,-15:16]; disk=np.hypot(xx,yy)<=14
def rot(c,deg): return np.asarray(Image.fromarray((c*255).astype(np.uint8)).rotate(deg,resample=Image.BILINEAR),dtype=np.float32)/255.
# 1) medallions with continuity
prev={'A':(512,140),'B':(188,700),'C':(836,700)}; med=[]
for g in F:
    pk=medallions(g); cur={}
    for k,p in prev.items():
        q=min(pk,key=lambda q:(q[0]-p[0])**2+(q[1]-p[1])**2); cur[k]=q
    med.append(cur); prev=cur
# 2) satellites: search around the medallion centre
sat={'A1':('A',124,20),'B1':('B',126,22),'C1':('C',126,22),'B2':('B',66,20)}
res={k:[] for k in sat}; prevang={'A1':90,'B1':90,'C1':90,'B2':90}
for i,g in enumerate(F):
    for k,(m,dist,r) in sat.items():
        mx,my=med[i][m]; best=None
        for a in np.arange(prevang[k]-60,prevang[k]+61,3):
            for dd in (dist-6,dist,dist+6):
                x=mx+dd*np.cos(np.radians(a)); y=my-dd*np.sin(np.radians(a))
                s=ringscore(g,x,y,r)
                if best is None or s>best[0]: best=(s,a,x,y)
        s,a,x,y=best; prevang[k]=a
        # refine centre
        bb=(s,x,y)
        for dx in range(-3,4):
            for dy in range(-3,4):
                s2=ringscore(g,x+dx,y+dy,r)
                if s2>bb[0]: bb=(s2,x+dx,y+dy)
        res[k].append([i,round(bb[1]),round(bb[2]),round(float(bb[0]),2)])
ref={'A1':0,'B1':12,'C1':12,'B2':0}
for k in sat:
    _,x0,y0,_=res[k][ref[k]]; T=crop(F[ref[k]],x0,y0)
    for e in res[k]:
        c=crop(F[e[0]],e[1],e[2])
        if c is None: e.append(None); continue
        sc=[]
        for deg in range(0,360,5):
            R=rot(T,deg); a_,b_=R[disk],c[disk]
            sc.append((np.corrcoef(a_,b_)[0,1],deg))
        bestc,deg=max(sc); e += [deg, round(float(bestc),2)]
json.dump({'med':med,'sat':res},open(outp,'w'))
