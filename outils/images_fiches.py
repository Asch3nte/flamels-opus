import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import police, FRAMES, RACINE
"""Génère les vignettes des fiches glyphes : vue frame 00 (écran), forme 0°, forme 180°.
Couche antihoraire (N, P) et horaire (g, h) : prises dans les superpositions
(glyphes non masqués). Usage : python3 outils/images_fiches.py"""
import math
from PIL import Image, ImageOps
A=FRAMES
f0=Image.open(f'{A}/frame_00.png').convert('L')
f12=Image.open(f'{A}/frame_12.png').convert('L')
ccw=Image.open(f'{A}/annotations/couche_antihoraire_superposition.png').convert('L')
cw=Image.open(f'{A}/annotations/couche_horaire_superposition.png').convert('L')
# id: (couche, x, y, demi-taille)
G={'A':('F',512,140,34),'B':('F',188,700,34),'C':('F',836,700,34),'Z':('F',512,505,34),
 'A1':('S',511,15,24),'B1':('S',189,573,24),'C1':('S',834,573,24),'B2':('S',190,629,22),
 'N1':('N',512,254,26),'N2':('N',736,382,26),'N3':('N',736,640,26),'N4':('N',512,772,26),'N5':('N',288,640,26),'N6':('N',288,382,26),
 'P1':('N',512,326,22),'P2':('N',350,604,22),'P3':('N',674,606,22),
 'g1':('G',512,353,20),'g2':('G',650,433,20),'g3':('G',650,593,20),'g4':('G',512,673,20),'g5':('G',373,593,20),'g6':('G',373,433,20)}
for k,a in zip(range(1,13),[90,60,30,0,-30,-60,-90,-120,-150,180,150,120]):
    G[f'h{k}']=('G',round(512+228*math.cos(math.radians(a))),round(513-228*math.sin(math.radians(a))),20)
# satellites : centres de leur anneau, ajustés par un cercle (2026-12-05)
sat0={'B1':(641,927),'C1':(676,363)}   # forme 0° en frame 12
import numpy as np
def centre_signe(im, h):
    """Centre du signe dans im (carré, signe près du milieu) : moyenne des pixels
    clairs pondérée par la proximité (glissement itératif), pour ne pas être tiré
    par les anneaux voisins. Renvoie le décalage (dx, dy) par rapport au milieu."""
    a = np.asarray(im, float); H, W = a.shape
    yy, xx = np.mgrid[0:H, 0:W]
    m = (a > 110).astype(float)
    cx, cy = W / 2, H / 2
    for _ in range(12):
        w = m * np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * (0.45 * h) ** 2))
        if w.sum() < 1: break
        nx, ny = (w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()
        if abs(nx - cx) < .2 and abs(ny - cy) < .2: break
        cx, cy = nx, ny
    # le signe entier : boîte des pixels clairs près de ce centre, puis son milieu
    near = m * (((xx - cx) ** 2 + (yy - cy) ** 2) < (0.95 * h) ** 2)
    ys, xs = np.nonzero(near)
    if len(xs):
        cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    dx, dy = cx - W / 2, cy - H / 2
    lim = 0.6 * h
    return max(-lim, min(lim, dx)), max(-lim, min(lim, dy))
def cut(im,x,y,h): return im.crop((x-h,y-h,x+h,y+h))
def centre(c2, h, vertical=True):
    """c2 : découpe de demi-taille 2h ; renvoie la découpe 2h×2h centrée sur le signe.
    vertical=False : centrage horizontal seulement (pendentifs h, à moitié cachés
    sous la bande de texte, qui tirerait le centre vers elle)."""
    dx, dy = centre_signe(c2, h)
    if not vertical: dy = 0
    x0, y0 = c2.width / 2 + dx, c2.height / 2 + dy
    return c2.crop((round(x0 - h), round(y0 - h), round(x0 + h), round(y0 + h)))
def big(im): return ImageOps.autocontrast(im,cutoff=1).resize((160,160),Image.LANCZOS)
for k,(t,x,y,h) in G.items():
    if t=='S': big(cut(f0,x,y,h)).save(f'glyphes/img/{k}_f00.png')
    elif t=='G': big(centre(cut(f0,x,y,2*h),h,not k.startswith('h'))).save(f'glyphes/img/{k}_f00.png')
    else: big(cut(f0,x,y,h)).save(f'glyphes/img/{k}_f00.png')   # N, P, médaillons : le nœud est son anneau
    if t in 'NG':
        src=ccw if t=='N' else cw
        rot=math.degrees(math.atan2(513-y,x-512))+90
        c2=cut(src,x,y,2*h).rotate(-rot,resample=Image.BICUBIC)
        c=centre(c2,h,not k.startswith('h')) if t=='G' else centre(c2,h,False) if False else c2.crop((h,h,3*h,3*h))
        big(c).save(f'glyphes/img/{k}_0.png')
        big(c.rotate(180)).save(f'glyphes/img/{k}_180.png')
    elif t=='S':
        c=cut(f12,*sat0[k],h) if k in sat0 else cut(f0,x,y,h)
        big(c).save(f'glyphes/img/{k}_0.png'); big(c.rotate(180)).save(f'glyphes/img/{k}_180.png')
print(len(G))
