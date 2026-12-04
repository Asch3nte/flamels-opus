"""Crée les fiches glyphes/<id>.md (une seule fois : n'écrase jamais une fiche existante).
Après création, ce sont les fiches qui font foi, pas ce script."""
import os
SC={'P1':"Outer 12 h : 🜥 Copper Antimoniate 1F725. Concorde.",
 'P3':"Outer 4 h : 🜬 Sublimate of Antimony 1F72C. Concorde (lecture 0°).",
 'P2':"Outer 8 h : 🝌 Calx 1F74C. Concorde.",
 'g1':"Inner 12 h : ⊖ Salt 1F714 ; il note lui aussi l'illusion ⊕ Verdigris 1F728 sur l'image fixe. Concorde.",
 'g2':"Inner 2 h : 🜬 Sublimate of Antimony 1F72C. Concorde sur l'identité ; nuance : en frame 00, g2 est tourné de 120°, plus proche de sa forme 180° (sublimé de cuivre 1F722).",
 'g3':"Inner 4 h : 🝌 Calx 1F74C. Concorde.",
 'g4':"Inner 6 h : 🜥 Copper Antimoniate 1F725. Concorde.",
 'g5':"Inner 8 h : 🜤 Crocus of Copper-2 1F724. Concorde.",
 'g6':"Inner 10 h : 🜙 Rock Salt-2 1F719. Concorde."}
# id, titre, groupe, mouvement, pos f00, heure, rotation f00, sens f00, forme,
# (u0,b0), (u180,b180) ou None si identique/sans objet, lecture f00, statut, remarques
D=[
('A','Médaillon A','Médaillons','Fixe à l\'écran (le médaillon voyage en spirale, le glyphe reste droit)','512,140','12 h','0°','=0°',
 'Cercle portant trois petits cercles (un en haut, deux en bas)',('1F71B SILVER','Pl. 27 « Argentum » (argent)'),None,
 'Argent.','proposé',''),
('B','Médaillon B','Médaillons','Fixe à l\'écran','188,700','8 h','0°','=0°',
 '☿ dont les cornes sont fermées par une barre (♎ posé sur ♀)',('1F711/1F712 MERCURY SUBLIMATE (renvoi ♎ 1F75E SUBLIMATION)','Pl. 16 « Mercurius sublimatus » ; p. 44 : arc vers le haut = sublimé/volatil, vers le bas = précipité'),None,
 'Mercure sublimé (arc vers le haut).','proposé',''),
('C','Médaillon C','Médaillons','Fixe à l\'écran','836,700','4 h','0°','=0°',
 '♀ couronné de trois pétales arrondis',('1F735 REGULUS-4','Couronne = Regulus (Pl. 75 ; p. 44) + ♀ = cuivre → « régule de cuivre » (composé). Comparer Pl. 8 « Antimonii Regulus » (couronne sur ♁)'),None,
 'Régule de cuivre.','proposé',''),
('A1','Satellite A1','Satellites','Tourne sur lui-même (rotation mesurée par corrélation)','531,26','au-dessus de A','0°','=0°',
 '♀ dont la tige porte trois barres',('pas de code point','Pl. 15 « Acetum » (vinaigre)'),('1F74B POWDER (barres au-dessus du cercle)','forme « Pulvis » (à vérifier)'),
 'Vinaigre (Acetum).','proposé',''),
('B1','Satellite B1','Satellites','Tourne sur lui-même','189,573','au-dessus de B','190°','≈180°',
 'Ligature « AR »',('1F707 AQUA REGIA-2 (aussi bain de sable, pierre d\'Arménie)','Pl. 102 : AR / VR = Aqua Regis (eau régale)'),('pas de code point','non listé'),
 'Retourné : aucune lecture dans ce sens (eau régale à 0°).','proposé','Droit (« AR » lisible) en frame 12.'),
('C1','Satellite C1','Satellites','Tourne sur lui-même','835,573','au-dessus de C','185°','≈180°',
 '∈ traversé par une barre terminée par un astérisque',('1F752 STARRED TRIDENT (exact)','Non listé d\'un seul tenant : ✳ = Sal ammoniacum (Pl. 49) ; Є barré ≈ Crocus Martis (Pl. 31/32)'),('pas de code point','non listé'),
 'Retourné : aucune lecture dans ce sens ; le ∈ y ressemble à ⊖.','proposé','Droit en frame 12.'),
('B2','Petit cercle B2','Satellites','À vérifier (le suivi est peu fiable)','190,637','sur B','0°','=0°',
 '♁ (croix au-dessus du cercle), en partie caché',('♁ → 1F703 EARTH, 1F72B ANTIMONY ORE','p. 48 : le signe de la Terre = Stibium (antimoine)'),('♀ (cuivre)','Pl. 13–15 Cuprum'),
 'Antimoine / Terre.','proposé',''),
('Z','Centre Z','Centre','Fixe','512,505','centre','0°','=0°',
 'W avec une tige verticale montant de son milieu',('1F743 BORAX-2','Pl. 110 / 73 : signes « Borax » de cette famille W/V + tige'),None,
 'Borax (fondant).','proposé',''),
('N1','Nœud N1','Nœuds du disque','Couche antihoraire, 4,8°/frame, glyphe radial','512,254','12 h','180°','=180°',
 '♁ avec un petit cercle sur le bras de la croix',('1F72B ANTIMONY ORE (stibine)','Pl. 8 ♁ = Antimonium (forme la plus proche : « Antimonii vitrum »)'),('≈ 1F720 COPPER ORE (♀ + petit cercle)','famille ♀ = Cuprum (Pl. 13–15)'),
 'Minerai de cuivre (forme 180°) ; son identité, lue haut = centre, est le minerai d\'antimoine.','0° validé, 180° proposé',''),
('N2','Nœud N2','Nœuds du disque','Couche antihoraire, glyphe radial','736,382','2 h','120°','intermédiaire',
 'Deux S entrelacés avec une petite croix',('1F75C STRATUM SUPER STRATUM (« couche sur couche »)','Pl. 104 « Stratum super stratum »'),None,
 'Stratum super stratum (symétrique : même lecture dans tous les sens).','proposé',''),
('N3','Nœud N3','Nœuds du disque','Couche antihoraire, glyphe radial','736,640','4 h','60°','intermédiaire',
 'Deux cercles reliés par une barre à trait central (o+o)',('1F723 CROCUS OF COPPER (= crocus veneris, aes ustum)','Pl. 27 « Crocus Veneris »'),None,
 'Vu presque couché : se lit comme Acid. arsenici (Pl. 24 ; 1F73A ARSENIC sans le trait). À 0° comme à 180° : crocus de cuivre.','proposé','Symétrique sous 180°. La lecture « arsenic » n\'apparaît que de côté.'),
('N4','Nœud N4','Nœuds du disque','Couche antihoraire, glyphe radial — position de référence 0°','512,772','6 h','0°','=0°',
 'Coupe contenant une couronne à trois lobes',('1F730 REGULUS OF ANTIMONY','Pl. 75 « Antimonii regulus »'),('dôme à trois lobes, pas de code point','non trouvé'),
 'Régule d\'antimoine.','proposé',''),
('N5','Nœud N5','Nœuds du disque','Couche antihoraire, glyphe radial','288,640','8 h','300° (−60°)','intermédiaire, plus proche de 0°',
 '♀ couronné (identique à C lu haut = centre)',('1F735 REGULUS-4 (régule de cuivre)','comme C'),('couronne sous ♁, pas de code point','≈ Pl. 8 « Antimonii regulus »'),
 'Entre régule de cuivre (0°, plus proche) et régule d\'antimoine (180°).','proposé',''),
('N6','Nœud N6','Nœuds du disque','Couche antihoraire, glyphe radial','288,382','10 h','240° (−120°)','intermédiaire, plus proche de 180°',
 'Identique à N5',('1F735 REGULUS-4 (régule de cuivre)','comme C'),('couronne sous ♁, pas de code point','≈ Pl. 8 « Antimonii regulus »'),
 'Entre régule d\'antimoine (180°, plus proche) et régule de cuivre (0°).','proposé',''),
('P1','Nœud gris P1','Nœuds gris','Couche antihoraire, glyphe radial ; centre de l\'anneau R1','512,326','12 h','180°','=180°',
 'Croix – cercle – croix (ce n\'est pas ☿)',('1F725 COPPER ANTIMONIATE (= crocus of copper, crocus veneris, lapis haematites ; → ♁)','combine ♀ (Cuprum) et ♁ (Antimonium) ; famille Crocus Veneris (Pl. 15/27) — planche exacte à trouver'),None,
 'Antimoniate de cuivre (symétrique).','proposé',''),
('P2','Nœud gris P2','Nœuds gris','Couche antihoraire ; centre de l\'anneau R2','350,604','8 h','≈300° (−61°)','intermédiaire, plus proche de 0°',
 'C terminé par une pointe de flèche sur sa pointe haute',('1F74C CALX (forme de la police : C + flèche ; le tableau met un + dans le C)','Calx : Pl. 30/31/32 (formes différentes) ; forme la plus proche : Pl. 31 Capricornus ; p. 44 : la flèche marque un lien avec le fer'),('Ɔ inversé, pas de code point','non listé'),
 'Calx (calcination), sens proche de 0°.','validé (Calx)',''),
('P3','Nœud gris P3','Nœuds gris','Couche antihoraire ; centre de l\'anneau R3','674,606','4 h','60°','intermédiaire, plus proche de 0°',
 'Astérisque + petit cercle',('1F72C SUBLIMATE OF ANTIMONY (✳ au-dessus de ○)','✳ = Sal ammoniacum (Pl. 49) ; ✳ à la place de la croix de ♁ = sublimé (flores) d\'antimoine'),('1F722 SUBLIMATE OF COPPER (○ au-dessus de ✳)','idem pour ♀ : sublimé de cuivre'),
 'Sublimé d\'antimoine (plus proche de 0°).','proposé',''),
('g1','Glyphe volant g1','Glyphes volants','Couche horaire, 4,8°/frame, non attaché aux anneaux','512,353','12 h','180°','=180°',
 '⊖ cercle à barre horizontale',('1F714 SALT','Pl. 21 ⊖ = « Nitrum commune, Sal commune »'),None,
 'Sel. En frame 00, un rayon de P1 le traverse : il ressemble à ⊕ (1F728 VERDIGRIS ; Pl. 20 « Flores virides aeris »). Vu de côté (±90°) il devient ⦶ = 1F715 NITRE.','proposé',''),
('g2','Glyphe volant g2','Glyphes volants','Couche horaire ; jumeau de P3','650,433','2 h','120°','intermédiaire, plus proche de 180°',
 'Astérisque + petit cercle (= P3)',('1F72C SUBLIMATE OF ANTIMONY','comme P3'),('1F722 SUBLIMATE OF COPPER','comme P3'),
 'Entre sublimé de cuivre (180°, plus proche) et sublimé d\'antimoine (0°).','proposé','Tourne en sens inverse de son jumeau P3.'),
('g3','Glyphe volant g3','Glyphes volants','Couche horaire ; jumeau de P2','650,593','4 h','60°','intermédiaire, plus proche de 0°',
 'C fléché (= P2)',('1F74C CALX','comme P2'),('pas de code point','—'),
 'Calx (plus proche de 0°).','proposé','Tourne en sens inverse de son jumeau P2.'),
('g4','Glyphe volant g4','Glyphes volants','Couche horaire ; jumeau de P1','512,673','6 h','0°','=0°',
 'Croix – cercle – croix (= P1 ; anciennement lu ☿)',('1F725 COPPER ANTIMONIATE','comme P1'),None,
 'Antimoniate de cuivre.','proposé','Tourne en sens inverse de son jumeau P1.'),
('g5','Glyphe volant g5','Glyphes volants','Couche horaire','373,593','8 h','300° (−60°)','intermédiaire, plus proche de 0°',
 'Cercle à barre verticale suivi de Є (ΦЄ)',('1F724 CROCUS OF COPPER-2 (exact)','Crocus Veneris (Pl. 15/27)'),('pas de code point','—'),
 'Crocus de cuivre (plus proche de 0°).','proposé',''),
('g6','Glyphe volant g6','Glyphes volants','Couche horaire','373,433','10 h','240° (−120°)','intermédiaire, plus proche de 180°',
 'Losange avec une tige',('1F719 ROCK SALT-2 (exact : tige à droite)','Pl. 71 : ⬦- = « Sal gemmae » (sel gemme) ; ⬦~ = Filtrare ; Pl. 70 : ◇ = Sapo'),('pas de code point (tige à gauche)','—'),
 'Sel gemme, mais sens plus proche de 180° (sans lecture propre).','proposé',''),
]
H=[('h1','Cercle à rayons ou disque (seule la moitié basse est visible)',None,None,'Non identifié.','incertain'),
 ('h2','Deux crochets (ꝏ)',None,None,'Non identifié.','incertain'),
 ('h3','Petit cercle sur une tige',('♁ = 1F72B ANTIMONY ORE si une croix est cachée','p. 48 Stibium'),('♀ cuivre','Pl. 13–15'),'Antimoine si la croix cachée est confirmée.','incertain'),
 ('h4','Demi-cercle ◡',None,None,'Non identifié (vu de côté).','incertain'),
 ('h5','Petite croix +',('1F70A VINEGAR','famille Pl. 15 « Acetum »'),None,'Vinaigre.','proposé'),
 ('h6','Petite croix +',('1F70A VINEGAR','famille Pl. 15 « Acetum »'),None,'Vinaigre.','proposé'),
 ('h7','Demi-cercle ◡',None,None,'Non identifié.','incertain'),
 ('h8','♀',('♀ cuivre (famille 1F720 COPPER ORE)','Pl. 13–15 Aes, Cuprum, Venus'),('♁ ANTIMONY ORE / EARTH','p. 48 Stibium'),'Cuivre (plus proche de 0°).','proposé'),
 ('h9','Demi-cercle barré verticalement',('⦶ 1F715 NITRE ou ⊕ 1F728 VERDIGRIS','Pl. 21 Nitrum / Pl. 20 Flores virides aeris'),None,'Nitre ou vert-de-gris : incertain.','incertain'),
 ('h10','V, peut-être fermé par la ligne du cercle',('▽ 1F704 WATER','Aqua'),('△ 1F702 FIRE','Ignis'),'Vu de côté : ni eau ni feu.','incertain'),
 ('h11','Arc portant trois petits cercles',('1F71B SILVER (comme A)','Pl. 27 Argentum'),None,'Argent probable.','incertain'),
 ('h12','Arc portant trois petits cercles',('1F71B SILVER (comme A)','Pl. 27 Argentum'),None,'Argent probable.','incertain')]
ang=[90,60,30,0,-30,-60,-90,-120,-150,180,150,120]
hours=['12 h','1 h','2 h','3 h','4 h','5 h','6 h','7 h','8 h','9 h','10 h','11 h']
import math
for (k,forme,r0,r180,lec,st),a,hh in zip(H,ang,hours):
    rot=(a+90)%360
    sens='=0°' if rot==0 else '=180°' if rot==180 else ('de côté' if rot in (90,270) else 'intermédiaire, plus proche de '+('0°' if rot<90 or rot>270 else '180°'))
    x=round(512+228*math.cos(math.radians(a))); y=round(513-228*math.sin(math.radians(a)))
    D.append((k,'Pendentif '+k,'Pendentifs','Couche horaire ; à moitié caché sous la bande de texte intérieure (r ≈ 228)',f'{x},{y}',hh,f'{rot}°',sens,forme,r0 or ('non identifié','—'),r180,lec,st,''))
os.makedirs('glyphes',exist_ok=True)
for (k,titre,grp,mvt,pos,heure,rot,sens,forme,r0,r180,lec,st,rem) in D:
    p=f'glyphes/{k}.md'
    if os.path.exists(p): continue
    has0=os.path.exists(f'glyphes/img/{k}_0.png')
    imgs=['| Frame 00 (à l\'écran) |'+(' Forme 0° | Forme 180° |' if has0 else ''),
          '|---|'+('---|---|' if has0 else ''),
          f'| ![]({"img/"+k+"_f00.png"}) |'+(f' ![](img/{k}_0.png) | ![](img/{k}_180.png) |' if has0 else '')]
    L=[f'# {k} — {titre}','',f'**Statut** : {st}  ·  [← Registre](../REGISTRE_GLYPHES.md)','',*imgs,'',
       '## Identité','',f'- **Forme** : {forme}',f'- **Groupe** : {grp}',f'- **Mouvement** : {mvt}','',
       '## Lectures selon le sens','','| Sens | Unicode | Livre (Lüdy-Tenger) |','|---|---|---|',
       f'| 0° | {r0[0]} | {r0[1]} |']
    L.append(f'| 180° | {r180[0]} | {r180[1]} |' if r180 else '| 180° | identique ou sans lecture propre | — |')
    L+=['','## Frame 00','',f'- **Position** : {pos} px, {heure}',f'- **Rotation à l\'écran** : {rot} → {sens}',f'- **Lecture dans cette configuration** : {lec}','']
    L+=['## Second chercheur','',(SC.get(k) or 'Pas encore de note.'),'']
    L+=['## Remarques et retours','',(rem or '—'),'','<!-- Ajouter ici les retours, par exemple :','> [!question] …','> [!note] …','-->','']
    L+=['## Autres frames','','| Frame | Rotation | Sens | Lecture |','|---|---|---|---|','| 00 | '+rot+' | '+sens+' | '+lec+' |','']
    open(p,'w').write('\n'.join(L))
print(len(D))
