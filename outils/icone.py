"""Icône du projet : la frame 00, complète et centrée sur le centre du disque.

En frame 00, seul le haut de l'anneau du satellite A1 sort du cadre (7 lignes
de pixels environ). On le reprend, pixel pour pixel, de la frame 02, où A1 est
entier : A1 y est repéré par corrélation (décalage −152, +28 px), son anneau
ajusté par un cercle (r ≈ 22 px), et seuls les pixels situés au-dessus du
cadre ET dans ce cercle sont copiés. Un anneau étant circulaire, sa rotation
propre entre les deux frames ne change pas ces pixels. Rien d'autre n'est
ajouté : le reste est la frame 00 telle quelle, sur fond noir.

Cadrage : la figure n'est pas symétrique autour du centre du disque (elle
dépasse plus vers le haut). On centre donc le carré final sur la boîte
englobante de la figure complète, avec une marge égale des quatre côtés.

Usage : python3 outils/icone.py   → images/icone/flamels-opus_{1100,512,256,128,64}.png
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import RACINE, FRAMES

CENTRE = (512, 513)          # centre du disque D (fixe), mesuré
DECALAGE = (-152, 28)        # position de A1 en frame 02 par rapport à la frame 00
A1_F2, R_A1 = (359.35, 43.48), 22.0   # centre et rayon de l'anneau de A1 en frame 02
COTE = 1100                  # carré final, centré sur CENTRE

f0 = np.asarray(Image.open(os.path.join(FRAMES, 'frame_00.png')).convert('RGB'))
f2 = np.asarray(Image.open(os.path.join(FRAMES, 'frame_02.png')).convert('RGB'))
h = COTE // 2
toile = np.zeros((COTE, COTE, 3), np.uint8)
oy, ox = h - CENTRE[1], h - CENTRE[0]          # position de la frame dans la toile
toile[oy:oy + 1024, ox:ox + 1024] = f0
cx0, cy0 = A1_F2[0] - DECALAGE[0], A1_F2[1] - DECALAGE[1]   # centre de A1 en frame 00
ajout = 0
for y in range(int(cy0 - R_A1 - 2), 0):                     # lignes au-dessus du cadre
    for x in range(int(cx0 - R_A1 - 2), int(cx0 + R_A1 + 3)):
        if (x - cx0) ** 2 + (y - cy0) ** 2 <= (R_A1 + 1.5) ** 2:
            toile[y + oy, x + ox] = f2[y + DECALAGE[1], x + DECALAGE[0]]
            ajout += int(f2[y + DECALAGE[1], x + DECALAGE[0]].max() > 40)
# centrage sur la boîte englobante de la figure (marge égale partout)
g = toile.max(2)
ys, xs = np.nonzero(g > 40)
cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
cote = int(max(xs.max() - xs.min(), ys.max() - ys.min()) * 1.08)
grand = np.zeros((COTE * 2, COTE * 2, 3), np.uint8)
grand[COTE // 2:COTE // 2 + COTE, COTE // 2:COTE // 2 + COTE] = toile
x0, y0 = int(round(cx - cote / 2)) + COTE // 2, int(round(cy - cote / 2)) + COTE // 2
toile = grand[y0:y0 + cote, x0:x0 + cote]
im = Image.fromarray(toile)
os.makedirs(os.path.join(RACINE, 'images', 'icone'), exist_ok=True)
for n in (1100, 512, 256, 128, 64):
    im.resize((n, n), Image.LANCZOS).save(os.path.join(RACINE, 'images', 'icone', f'flamels-opus_{n}.png'))
print('pixels allumés repris de la frame 02 :', ajout)
