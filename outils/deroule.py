"""Déroule un anneau de texte en bande droite (pour le transcrire).
Usage : python3 deroule.py <image> <cx> <cy> <r_int> <r_ext> <sortie.png> [debut_deg] [echelle]
La bande part de l'angle debut_deg (0 = haut de l'écran) et tourne en sens
horaire ; la ligne du haut de la bande = le rayon extérieur. Un texte dont les
lettres ont la tête vers l'extérieur se lit donc de gauche à droite ; s'il a la
tête vers le centre, retourner la bande de 180°."""
import sys, numpy as np
from PIL import Image
img = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
cx, cy, ri, re_ = map(float, sys.argv[2:6]); out = sys.argv[6]
deb = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
k = float(sys.argv[8]) if len(sys.argv) > 8 else 2.0
W = int(2*np.pi*(ri+re_)/2*k); H = int((re_-ri)*k)
th = np.radians(deb) + np.arange(W)/W*2*np.pi          # horaire depuis le haut
r = re_ - np.arange(H)/k
x = cx + np.outer(r, np.sin(th)); y = cy - np.outer(r, np.cos(th))
x0 = np.clip(np.floor(x).astype(int), 0, img.shape[1]-2); y0 = np.clip(np.floor(y).astype(int), 0, img.shape[0]-2)
fx, fy = x-x0, y-y0
v = (img[y0,x0]*(1-fx)*(1-fy) + img[y0,x0+1]*fx*(1-fy) + img[y0+1,x0]*(1-fx)*fy + img[y0+1,x0+1]*fx*fy)
Image.fromarray(v.clip(0,255).astype(np.uint8)).save(out)
print(W, H)
