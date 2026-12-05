"""Retélécharge les scans du livre de Lüdy-Tenger (1928) depuis Source Library
dans sources/lydy-tenger-scans/ (dossier hors git, ≈ 100 images).
Usage : python3 outils/telecharger_scans.py"""
import os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import RACINE
LIVRE = '69c866786c6f3cc53c85640c'
d = os.path.join(RACINE, 'sources', 'lydy-tenger-scans'); os.makedirs(d, exist_ok=True)
for n in range(1, 101):
    f = os.path.join(d, f'{n:04d}.jpg')
    if os.path.exists(f): continue
    url = f'https://images.sourcelibrary.org/pages/{LIVRE}/{n:04d}.jpg'
    try:
        urllib.request.urlretrieve(url, f); print('ok', n)
    except Exception as e:
        print('échec', n, e)
