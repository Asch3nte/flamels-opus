import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import police, FRAMES, RACINE
import sys, math
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
B=police('sans-bold')
SY=police('symbola')
fL=ImageFont.truetype(B,22); fS=ImageFont.truetype(B,17); fT=ImageFont.truetype(B,26); fG=ImageFont.truetype(SY,20)
im=Image.open(src).convert('RGB')
W=1024; LEG=560
cv=Image.new('RGB',(W+LEG,W),(12,12,16)); cv.paste(im,(0,0))
ov=Image.new('RGBA',cv.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
O=(512,513)
col={'M':(255,196,40),'S':(255,120,40),'R':(70,200,255),'N':(90,230,110),'P':(255,70,90),'Z':(200,140,255),'D':(160,160,160),'g':(255,150,220)}
# (label, type, x, y, r, label-dir-deg, desc)
E=[
('A','M',512,140,93,25,'Grand médaillon — triangle de 3 points reliés'),
('B','M',188,700,93,200,'Grand médaillon — Mercure à double croissant'),
('C','M',836,700,93,-20,'Grand médaillon — Vénus surmontée d’une coupe'),
('A1','S',512,16,20,0,'Satellite de A — ♀ barré de traits'),
('B1','S',190,574,22,160,'Satellite de B — ℞ inversé (en miroir)'),
('C1','S',834,574,22,20,'Satellite de C — croissant + astérisque'),
('B2','S',190,634,20,200,'Petit cercle accolé à B (☿ ?) — à confirmer'),
('R1','R',512,327,155,160,'Anneau intermédiaire haut (texte latin)'),
('R2','R',350,604,155,150,'Anneau intermédiaire bas-gauche'),
('R3','R',674,606,155,30,'Anneau intermédiaire bas-droit'),
('N1','N',512,254,24,60,'Nœud du disque — ♀ (haut)'),
('N2','N',736,382,25,30,'Nœud — « S/S » entrelacés'),
('N3','N',736,640,24,-10,'Nœud — deux cercles reliés (☍ ?)'),
('N4','N',512,772,24,-90,'Nœud — glyphe à bulbe/cloche'),
('N5','N',288,640,24,190,'Nœud — ♀ à bulbe (variante)'),
('N6','N',288,382,25,150,'Nœud — ♀ à bulbe (variante)'),
('P1','P',512,326,21,30,'Nœud intérieur gris — ☿ (centre de R1)'),
('P2','P',350,604,20,150,'Nœud intérieur gris — croissant C (centre de R2)'),
('P3','P',674,606,20,30,'Nœud intérieur gris — astérisque + cercle (centre de R3)'),
('Z','Z',512,505,30,-60,'Centre fixe — glyphe « W » à hampe (trident renversé ?)'),
('D','D',512,513,283,-62,'Disque de base fixe : cercles r=187/220/260/283, pentagramme'),
('g1','g',512,358,12,-20,'Petit glyphe gris — ⊕ (Terre ?)'),
('g2','g',512,665,12,-20,'Petit glyphe gris — ☿'),
('g3','g',378,433,12,180,'Petit glyphe gris — losange à queue'),
('g4','g',640,437,12,0,'Petit glyphe gris — astérisque + cercle'),
]
for lab,t,x,y,r,a,desc in E:
    c=col[t]
    w=2 if t in 'RD' else 3
    d.ellipse([x-r,y-r,x+r,y+r],outline=c+(235,),width=w)
for lab,t,x,y,r,a,desc in E:
    c=col[t]; ar=math.radians(a)
    dist=r+(26 if r>60 else 22)
    if t=='D': dist=r+6
    lx,ly=x+dist*math.cos(ar), y-dist*math.sin(ar)
    if t!='D' and r<60:
        d.line([x+r*math.cos(ar),y-r*math.sin(ar),lx,ly],fill=c+(255,),width=2)
    f=fL if t in 'MRZD' else fS
    bb=d.textbbox((0,0),lab,font=f); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    bx,by=lx-tw/2-5, ly-th/2-5
    bx=min(max(bx,2),W-tw-12); by=min(max(by,2),W-th-14)
    d.rounded_rectangle([bx,by,bx+tw+10,by+th+10],radius=5,fill=(0,0,0,215),outline=c+(255,),width=2)
    d.text((bx+5-bb[0],by+5-bb[1]),lab,font=f,fill=c+(255,))
cv=Image.alpha_composite(cv.convert('RGBA'),ov); d=ImageDraw.Draw(cv)
x0=W+24; y=22
d.text((x0,y),'Frame 00 — calque de référence',font=fT,fill=(240,240,240)); y+=44
groups=[('M','Grands médaillons'),('S','Satellites'),('R','Anneaux intermédiaires'),('N','Nœuds du disque (sens horaire)'),('P','Nœuds intérieurs'),('Z','Centre'),('D','Base'),('g','Petits glyphes libres')]
for t,name in groups:
    d.text((x0,y),name,font=fS,fill=col[t]); y+=24
    for lab,tt,*_,desc in E:
        if tt!=t: continue
        d.text((x0+10,y),lab,font=fS,fill=col[t]); d.text((x0+52,y),desc,font=ImageFont.truetype(SY,16),fill=(225,225,225)); y+=21
    y+=8
cv.convert('RGB').save(out)
