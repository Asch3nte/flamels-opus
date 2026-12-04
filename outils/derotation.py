"""Superpose les 75 frames en annulant la rotation horaire (4,8°/frame) :
fait ressortir la couche horaire (g, h, bande de texte intérieure).
Usage : python3 derotation.py <dossier_frames> <sortie.png>"""
import sys, numpy as np
from PIL import Image
d, out = sys.argv[1], sys.argv[2]
st = [np.asarray(Image.open(f'{d}/frame_{i:02d}.png').convert('L')
      .rotate(4.8*i, resample=Image.BICUBIC, center=(512, 513))) for i in range(75)]
Image.fromarray(np.median(np.stack(st), axis=0).astype(np.uint8)).save(out)
