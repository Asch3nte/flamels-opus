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
 'A1':('S',531,26,22),'B1':('S',189,573,24),'C1':('S',835,573,24),'B2':('S',190,637,22),
 'N1':('N',512,254,26),'N2':('N',736,382,26),'N3':('N',736,640,26),'N4':('N',512,772,26),'N5':('N',288,640,26),'N6':('N',288,382,26),
 'P1':('N',512,326,22),'P2':('N',350,604,22),'P3':('N',674,606,22),
 'g1':('G',512,353,20),'g2':('G',650,433,20),'g3':('G',650,593,20),'g4':('G',512,673,20),'g5':('G',373,593,20),'g6':('G',373,433,20)}
for k,a in zip(range(1,13),[90,60,30,0,-30,-60,-90,-120,-150,180,150,120]):
    G[f'h{k}']=('G',round(512+228*math.cos(math.radians(a))),round(513-228*math.sin(math.radians(a))),20)
sat0={'B1':(642,927),'C1':(676,364)}   # forme 0° en frame 12
def cut(im,x,y,h): return ImageOps.autocontrast(im.crop((x-h,y-h,x+h,y+h)),cutoff=1)
def big(im): return im.resize((160,160),Image.LANCZOS)
for k,(t,x,y,h) in G.items():
    big(cut(f0,x,y,h)).save(f'glyphes/img/{k}_f00.png')
    if t in 'NG':
        src=ccw if t=='N' else cw
        rot=math.degrees(math.atan2(513-y,x-512))+90
        c=cut(src,x,y,h)
        big(c.rotate(-rot,resample=Image.BICUBIC)).save(f'glyphes/img/{k}_0.png')
        big(c.rotate(-rot+180,resample=Image.BICUBIC)).save(f'glyphes/img/{k}_180.png')
    elif t=='S':
        if k in sat0:
            c=cut(f12,*sat0[k],h)
        else:
            c=cut(f0,x,y,h)
        big(c).save(f'glyphes/img/{k}_0.png'); big(c.rotate(180)).save(f'glyphes/img/{k}_180.png')
print(len(G))
