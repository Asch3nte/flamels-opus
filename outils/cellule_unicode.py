"""Extrait la cellule d'un code 1F7xx du tableau Unicode (rendu unizoom.png 795x1988).
Usage : python3 cellule_unicode.py <unizoom.png> <sortie.png> 1F720 [1F72B ...]"""
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('L'); W,H=im.size; cw,ch=W/8,H/16
tiles=[]
for code in sys.argv[3:]:
    v=int(code,16); col=(v>>4)-0x1F70; row=v&15
    tiles.append(im.crop((int(col*cw),int(row*ch),int((col+1)*cw),int((row+1)*ch))).resize((160,200)))
out=Image.new('L',(160*len(tiles),200),255)
for i,t in enumerate(tiles): out.paste(t,(160*i,0))
out.save(sys.argv[2])
