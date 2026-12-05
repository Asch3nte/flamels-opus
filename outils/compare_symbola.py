import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import police, FRAMES, RACINE
"""Compare chaque vignette 0° (glyphes/img/<id>_0.png, sinon _f00) aux symboles
alchimiques Unicode 1F700–1F77F rendus avec Symbola, en 4 rotations + miroir.
Score = IoU entre formes binaires normalisées (traits épaissis). Classement des 5 meilleurs.
Usage : python3 compare_symbola.py <dossier_img> [id ...]"""
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
D=sys.argv[1]; ids=sys.argv[2:]
F=ImageFont.truetype(police('symbola'),120)
N=64
def norm(mask):
    ys,xs=np.nonzero(mask)
    if len(xs)<5: return None
    c=mask[ys.min():ys.max()+1,xs.min():xs.max()+1]
    h,w=c.shape; s=N/max(h,w)
    im=Image.fromarray((c*255).astype(np.uint8)).resize((max(1,int(w*s)),max(1,int(h*s))),Image.BILINEAR)
    out=Image.new('L',(N,N),0); out.paste(im,((N-im.width)//2,(N-im.height)//2))
    out=out.filter(ImageFilter.MaxFilter(5))
    return np.asarray(out)>60
sym={}
for c in range(0x1F700,0x1F780):
    im=Image.new('L',(200,200),0); d=ImageDraw.Draw(im); d.text((30,20),chr(c),font=F,fill=255)
    a=np.asarray(im)>100
    if a.sum()<20: continue
    sym[c]=norm(a)
def variants(m):
    im=Image.fromarray((m*255).astype(np.uint8))
    out=[]
    for mir in (False,True):
        b=ImageOps.mirror(im) if mir else im
        for r in (0,90,180,270):
            out.append(((r,mir),np.asarray(b.rotate(r))>127))
    return out
RIN={'N':0.64,'P':0.62,'g':0.7,'h':0.7,'A1':0.62,'B1':0.62,'C1':0.62,'B2':0.62}
for k in ids:
    p=f'{D}/{k}_0.png'
    if not os.path.exists(p): p=f'{D}/{k}_f00.png'
    g=np.asarray(Image.open(p).convert('L')).astype(float)
    yy,xx=np.mgrid[0:160,0:160]; rr=np.hypot(xx-80,yy-80)/80
    lim=RIN.get(k,RIN.get(k[0],0.9))
    m=(g>110)&(rr<lim)
    m=norm(m)
    if m is None: print(k,'vide'); continue
    res=[]
    for c,s in sym.items():
        best=max(((np.logical_and(v,s).sum()/np.logical_or(v,s).sum()),tag) for tag,v in variants(m))
        res.append((best[0],c,best[1]))
    res.sort(reverse=True)
    print(k, ' | '.join(f'{c:X} {sc:.2f} rot{t[0]}{"m" if t[1] else ""}' for sc,c,t in res[:5]))
