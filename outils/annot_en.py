import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import police, FRAMES, RACINE
import sys, math, textwrap
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
B=police('sans-bold')
R=police('sans')
SY=police('symbola')
fL=ImageFont.truetype(B,22); fS=ImageFont.truetype(B,17); fT=ImageFont.truetype(B,28)
fD=ImageFont.truetype(SY,17); fGly=ImageFont.truetype(SY,30); fH=ImageFont.truetype(B,19)
from palette import COULEUR, SENS_SCHEMA
col=dict(COULEUR)   # code couleur commun : outils/palette.py
# Sens de chaque glyphe dans la frame (pastilles #sens/... de la note de lecture).
# Usage : annot_en.py <frame.png> <sortie.png> [note_de_lecture.md]
import re as _re
_note = sys.argv[3] if len(sys.argv) > 3 else (os.path.join(RACINE,'notes','frame00_lecture.md') if 'frame_00' in src else None)
ETAT = {}
if _note:
    for _l in open(_note, encoding='utf-8'):
        _m = _re.match(r'^\| \[([A-Za-z0-9]+)\]\([^)]*\)\s*\|[^|]*\|[^|]*\|\s*#sens/(\w+)\s*\|', _l)
        if _m: ETAT[_m.group(1)] = _m.group(2)
U=lambda *c:''.join(chr(x) for x in c)
# label,type,x,y,r,labeldir, title, unicode-glyph, unicode text, book text
E=[
('A','M',512,140,93,25,'Large medallion: three small circles on a ring (one up, two down)',U(0x1F71B),
 'U+1F71B SILVER.','Pl. 27 “Argentum” (silver). Agrees.','Fixed: the glyph stays upright all loop long.'),
('B','M',188,700,93,200,'Large medallion: ☿ whose horns are closed by a bar (♎ set on ♀)',U(0x1F711)+U(0x1F712),
 'U+1F711/1F712 MERCURY SUBLIMATE (cross-ref. ♎ U+1F75E SUBLIMATION).','Pl. 16 “Mercurius sublimatus”. Orientation rule (p. 44): arc up = sublimated/volatile; arc down = precipitated.','Fixed: the glyph stays upright (arc up = sublimated).'),
('C','M',836,700,93,-20,'Large medallion: ♀ crowned with three rounded petals',U(0x1F735),
 'U+1F735 REGULUS-4.','Crown = Regulus (Pl. 75; p. 44) + ♀ = copper → “regulus of copper” (composite). Compare Pl. 8 “Antimonii Regulus” (crown on ♁).','Fixed: the glyph stays upright.'),
('A1','S',512,16,20,0,'Satellite of A: ♀ with three bars across the stem (spins on itself)','('+U(0x1F74B)+')',
 '0°: no code point. 180°: U+1F74B POWDER (bars above the circle).','0° (circle on top, as in frame 00): Pl. 15 “Acetum” (vinegar). 180°: Pulvis (powder) form.','Spins: 0° = Acetum (vinegar) → 180° = Powder. Upright in frame 00, inverted in frames 12 and 37.'),
('B1','S',190,574,22,160,'Satellite of B: “AR” ligature (spins; turned 180° in frame 00)',U(0x1F707),
 '0°: U+1F707 AQUA REGIA-2 (also sand bath, Armenian stone). 180°: no code point.','Pl. 102: AR / VR = Aqua Regis (aqua regia). The 180° form is not listed.','Spins: upright “AR” in frame 12, upside down in frame 00. Only the 0° reading has a meaning.'),
('C1','S',834,574,22,20,'Satellite of C: ∈ crossed by a bar ending in an asterisk (spins; turned 180° in frame 00)',U(0x1F752),
 '0°: U+1F752 STARRED TRIDENT (same form by eye; upright in frame 12). 180°: no code point.','Not listed as one sign; Unicode gives no meaning. Parts: Є crossed by a bar = Crocus martis (Pl. 32); ✳ = Sal ammoniacum (Pl. 49). Hypothesis only.','Spins: exact 1F752 at 0°; in frame 00 it is upside down, so the ∈ looks like a circle crossed by a bar (⊖).'),
('B2','S',190,634,20,200,'Small circle attached to B: ♁ (cross ABOVE the circle), partly hidden','♁',
 '♁ → U+1F703 EARTH, U+1F72B ANTIMONY ORE.','p. 48: the Earth sign = Stibium (antimony).','Turned 180° it would read ♀ = copper.'),
('R1','R',512,327,155,160,'Intermediate ring, top (Latin text), centred on P1','','','',''),
('R2','R',350,604,155,150,'Intermediate ring, lower left, centred on P2','','','',''),
('R3','R',674,606,155,30,'Intermediate ring, lower right, centred on P3','','','',''),
('N1','N',512,254,24,60,'Disc node: ♁ with a small circle on the cross-arm',U(0x1F72B),
 '0°: U+1F72B ANTIMONY ORE (stibnite). 180° (as seen at the top in frame 00): ♀ + small circle ≈ U+1F720 COPPER ORE.','0°: Pl. 8 ♁ = Antimonium (nearest form: “Antimonii vitrum”). 180°: ♀-family = Cuprum (Pl. 13–15).','Radial node, ring turns counter-clockwise: 0° = antimony ore, 180° = copper ore.'),
('N2','N',736,382,25,30,'Disc node: S + small cross + S',U(0x1F749),
 'U+1F749 GUM (Symbola form “S♄S”).','Pl. 105 “S+S Gummi arabicum”. Agrees.','Symmetric under 180°: same meaning in every position.'),
('N3','N',736,640,24,-10,'Disc node: two circles joined by a bar with a central tick (o+o)',U(0x1F723),
 '0° and 180° (vertical): U+1F723 CROCUS OF COPPER (= crocus veneris, aes ustum). Seen horizontal on screen: like U+1F73A ARSENIC.','Vertical: Pl. 27 “Crocus Veneris”. Horizontal: Pl. 24 “Acid. arsenici (Scheele)”.','Symmetric under 180°: Crocus of copper at 0° and 180°. The arsenic reading appears only at ±90° (sideways), as in frame 00.'),
('N4','N',512,772,24,-90,'Disc node: bowl holding a three-lobed crown',U(0x1F730),
 '0° (as in frame 00): U+1F730 REGULUS OF ANTIMONY. 180°: dome with three lobes below, no code point.','0°: Pl. 75 “Antimonii regulus”. 180°: not found in the book.','Reference position (0°).'),
('N5','N',288,640,24,190,'Disc node: crowned ♀ (upright when read centre-up, identical to C)',U(0x1F735),
 '0°: U+1F735 REGULUS-4. 180°: crown under ♁, no code point.','0°: as C (regulus of copper). 180°: crown + ♁ ≈ Pl. 8 “Antimonii regulus”.','Radial: regulus of copper (0°) ↔ regulus of antimony (180°).'),
('N6','N',288,382,25,150,'Disc node: same as N5',U(0x1F735),
 'As N5.','As N5.','As N5.'),
('P1','P',512,326,21,30,'Inner grey node: cross–circle–cross (not ☿)',U(0x1F725),
 'U+1F725 COPPER ANTIMONIATE (= crocus of copper, crocus veneris, lapis haematites; → ♁).','Combines ♀ (Cuprum) and ♁ (Antimonium); Crocus Veneris family (Pl. 15 / 27).','Symmetric under 180°: same reading at the top (frame 00) and at the bottom (frame 37).'),
('P2','P',350,604,20,150,'Inner grey node: C with an arrowhead on its upper tip',U(0x1F74C),
 '0°: U+1F74C CALX (font form C + arrow; the chart form puts a + inside the C). 180°: reversed Ɔ, no code point.','Book Calx forms differ: Pl. 30/31/32. Closest shape: Pl. 31 Capricornus. p. 44: an arrow marks a link with iron.','Radial; 0° (C opening right, arrow on top) seen at the bottom in frame 12.'),
('P3','P',674,606,20,30,'Inner grey node: asterisk + small circle',U(0x1F72C)+' '+U(0x1F722),
 '0° (✳ above ○): U+1F72C SUBLIMATE OF ANTIMONY. 180° (○ above ✳): U+1F722 SUBLIMATE OF COPPER.','✳ = Sal ammoniacum (Pl. 49); ✳ in place of the cross of ♁ / ♀ = their sublimate (flores).','Radial: sublimate of antimony (0°) ↔ sublimate of copper (180°).'),
('Z','Z',512,505,30,-60,'Fixed centre: W with a vertical stem rising from its middle',U(0x1F743),
 'U+1F743 BORAX-2 (same stem, topped by a bar).','Pl. 110 / 73: “Borax” signs of this W/V + stem family.','Fixed.'),
('D','D',512,513,283,-62,'Fixed base disc: circles r = 187/220/260/283 px, pentagram','','','',''),
('g1','g',512,353,12,-20,'Free glyph: ⊖ circle with a horizontal bar',U(0x1F714),
 '0°/180°: U+1F714 SALT. In frame 00 a spoke of P1 runs through it, so it looks like ⊕ = U+1F728 VERDIGRIS. Seen sideways (±90°): ⦶ = U+1F715 NITRE.','Pl. 21: ⊖ = “Nitrum commune, Sal commune”. As ⊕: Pl. 20 “Flores virides aeris” (verdigris).','Symmetric: salt at 0° and 180°. The ⊕ (frame 00) and ⦶ (sideways) readings are passing effects.'),
('g2','g',650,433,12,0,'Free glyph: asterisk + small circle (= P3 glyph)',U(0x1F72C)+' '+U(0x1F722),
 'As P3: 0° = U+1F72C SUBLIMATE OF ANTIMONY; 180° = U+1F722 SUBLIMATE OF COPPER.','As P3.','Counter-rotates against P3, its twin.'),
('g3','g',650,593,12,-30,'Free glyph: C with an arrowhead (= P2 glyph)',U(0x1F74C),'As P2.','As P2.','Counter-rotates against P2, its twin.'),
('g4','g',512,673,12,-20,'Free glyph: cross–circle–cross (= P1 glyph; formerly read ☿)',U(0x1F725),'As P1: U+1F725 COPPER ANTIMONIATE.','As P1.','Symmetric. Counter-rotates against P1, its twin.'),
('g5','g',373,593,12,200,'Free glyph: circle with a vertical bar followed by Є (ΦЄ)',U(0x1F724),
 '0°: U+1F724 CROCUS OF COPPER-2 (same form by eye). 180°: no code point.','Crocus Veneris (Pl. 15 / 27).','Radial: only the 0° reading has a meaning.'),
('g6','g',373,433,12,160,'Free glyph: lozenge with a stem',U(0x1F719),
 '0° (stem pointing right): U+1F719 ROCK SALT-2 (same form by eye). 180°: stem left, no other code point. A lozenge alone = U+1F754 SOAP.','Pl. 71: ⬦- = “Sal gemmae” (rock salt); ⬦~ = Filtrare. Pl. 70: ◇ = Sapo.','Radial: rock salt at 0°.'),
('h1','h',512,285,9,180,'Half-hidden pendant: circle with spokes or a disc (lower half only)','','Unidentified.','','Half hidden under the inner text band.'),
('h2','h',626,315,9,150,'Half-hidden pendant: two hooks (ꝏ)','','Unidentified.','','Half hidden.'),
('h3','h',709,399,9,120,'Half-hidden pendant: small circle on a stem','♁?','If the hidden part is a cross: ♁ = U+1F72B ANTIMONY ORE (0°), ♀ at 180°.','p. 48 Stibium.','Uncertain.'),
('h4','h',740,513,9,90,'Half-hidden pendant: half circle ◡','','Unidentified.','','Half hidden.'),
('h5','h',709,627,9,60,'Pendant: small cross +','+',
 'U+1F70A VINEGAR (+).','Pl. 15 “Acetum” family.','0° and 180° the same (if nothing is hidden).'),
('h6','h',626,710,9,30,'Pendant: small cross +','+','As h5.','As h5.','As h5.'),
('h7','h',512,741,9,0,'Half-hidden pendant: half circle ◡','','Unidentified.','','Half hidden.'),
('h8','h',398,710,9,-30,'Pendant: ♀','♀',
 '0°: ♀ COPPER (→ U+1F720 COPPER ORE family). 180°: ♁ = ANTIMONY ORE / EARTH.','Pl. 13–15: Aes, Cuprum, Venus. 180°: p. 48 Stibium.','Radial: copper (0°) ↔ antimony (180°).'),
('h9','h',314,627,9,-60,'Half-hidden pendant: half circle with a vertical bar','⦶ / ⊕',
 'Either ⦶ = U+1F715 NITRE or ⊕ = U+1F728 VERDIGRIS.','Pl. 21 Nitrum / Pl. 20 Flores virides aeris.','Uncertain.'),
('h10','h',284,513,9,270,'Pendant: V shape, closed by the circle line?','▽',
 'If closed by the circle line: 0° ▽ = U+1F704 WATER, 180° △ = U+1F702 FIRE.','Elements Aqua / Ignis.','Uncertain.'),
('h11','h',314,399,9,240,'Half-hidden pendant: arch with three small circles',U(0x1F71B),
 'Probably U+1F71B SILVER (as medallion A).','Pl. 27 Argentum.','Half hidden.'),
('h12','h',397,315,9,210,'Half-hidden pendant: arch with three small circles',U(0x1F71B),'As h11.','As h11.','Half hidden.'),
]
im=Image.open(src).convert('RGB')
W=1024; LEG=1180
# measure legend height first
def wrap(t,n): return textwrap.wrap(t,n) if t else []
lines=[]
groups=[('M','Large medallions'),('S','Satellites'),('R','Intermediate rings'),('N','Disc nodes (clockwise from top)'),('P','Inner nodes'),('Z','Centre'),('D','Base'),('g','Free glyphs (clockwise layer, counter-rotating against P/N)'),('h','Pendant glyphs on the r≈228 ring (clockwise layer, partly hidden)')]
H=1000+max(W, 120+sum(30+sum(22+ (22*len(wrap(e[8],120))+22*len(wrap(e[9],120))+22*len(wrap(e[10],120)) if e[8] else 0)+6 for e in E if e[1]==t) for t,_ in groups)+60)
cv=Image.new('RGBA',(W+LEG,H),(12,12,16,255)); cv.paste(im,(0,0))
ov=Image.new('RGBA',cv.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
for lab,t,x,y,r,a,*_ in E:
    d.ellipse([x-r,y-r,x+r,y+r],outline=col[t]+(235,),width=2 if t in 'RD' else 3)
for lab,t,x,y,r,a,*_ in E:
    c=col[t]; ar=math.radians(a)
    dist=r+(26 if r>60 else 22)
    if t=='D': dist=r+6
    lx,ly=x+dist*math.cos(ar), y-dist*math.sin(ar)
    if t!='D' and r<60: d.line([x+r*math.cos(ar),y-r*math.sin(ar),lx,ly],fill=c+(255,),width=2)
    f=fL if t in 'MRZD' else fS
    bb=d.textbbox((0,0),lab,font=f); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    bx,by=lx-tw/2-5, ly-th/2-5
    bx=min(max(bx,2),W-tw-12); by=min(max(by,2),W-th-14)
    et=ETAT.get(lab)
    if et and et in SENS_SCHEMA:   # fond du cadre = sens (luminosité), bordure = groupe (teinte)
        fond,txt=SENS_SCHEMA[et]
        if et=='cote':
            d.rounded_rectangle([bx,by,bx+tw+10,by+th+10],radius=5,fill=(242,242,242,255))
            d.rectangle([bx+(tw+10)//2,by+2,bx+tw+8,by+th+8],fill=(12,12,12,255))
            fond,txt=None,(255,255,255)
        if et=='sym': fond,txt=None,c
        d.rounded_rectangle([bx,by,bx+tw+10,by+th+10],radius=5,fill=(fond+(255,)) if fond else None,outline=c+(255,),width=3)
        if et=='cote':
            for dx,dy in ((-1,0),(1,0),(0,-1),(0,1)): d.text((bx+5-bb[0]+dx,by+5-bb[1]+dy),lab,font=f,fill=(0,0,0,255))
        d.text((bx+5-bb[0],by+5-bb[1]),lab,font=f,fill=txt+(255,))
    else:
        d.rounded_rectangle([bx,by,bx+tw+10,by+th+10],radius=5,fill=(0,0,0,215),outline=c+(255,),width=2)
        d.text((bx+5-bb[0],by+5-bb[1]),lab,font=f,fill=c+(255,))
cv=Image.alpha_composite(cv,ov); d=ImageDraw.Draw(cv)
x0=W+24; y=20
_cc=Image.open(os.path.join(RACINE,'glyphes','img','code_couleurs_en.png')).convert('RGB')
_cc=_cc.resize((LEG-40,int(_cc.height*(LEG-40)/_cc.width)))
cv.paste(_cc,(x0-4,y)); y+=_cc.height+20
d.text((x0,y),'Frame 00: reference layer',font=fT,fill=(240,240,240)); y+=40
d.text((x0,y),'U = Unicode Alchemical Symbols chart (v18.0)   ·   Book = Lüdy-Tenger, Alchemistische und chemische Zeichen (1928), plate (Pl.) / page',font=ImageFont.truetype(R,15),fill=(170,170,170)); y+=22
d.text((x0,y),'Orientation: “up” = toward the image centre; 0° = the glyph as it stands at the N4 position (bottom), 180° = turned over. A 180° reading is given only if it differs.',font=ImageFont.truetype(R,15),fill=(170,170,170)); y+=22
d.text((x0,y),'Layers: N + P nodes turn counter-clockwise · g + h glyphs and the inner text band turn clockwise · medallion glyphs, Z and D are fixed · satellites spin.',font=ImageFont.truetype(R,15),fill=(170,170,170)); y+=30
for t,name in groups:
    d.text((x0,y),name,font=fH,fill=col[t]); y+=28
    for lab,tt,x,yy,r,a,title,gly,ut,bt,ot in E:
        if tt!=t: continue
        d.text((x0+8,y),lab,font=fS,fill=col[t])
        d.text((x0+52,y-1),title,font=fD,fill=(235,235,235))
        if gly:
            d.text((x0+LEG-150,y-6),gly,font=fGly,fill=(255,255,255))
        y+=22
        for i,ln in enumerate(wrap(ut,120)):
            d.text((x0+52,y),('U:  ' if i==0 else '      ')+ln,font=fD,fill=(150,205,255)); y+=22
        for i,ln in enumerate(wrap(bt,120)):
            d.text((x0+52,y),('Book: ' if i==0 else '          ')+ln,font=fD,fill=(255,215,150)); y+=22
        for i,ln in enumerate(wrap(ot,120)):
            d.text((x0+52,y),('Motion: ' if i==0 else '             ')+ln,font=fD,fill=(170,240,170)); y+=22
        y+=6
    y+=6
cv.convert('RGB').save(out)
print(cv.size)
