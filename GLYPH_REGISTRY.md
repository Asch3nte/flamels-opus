# Registre des glyphes — état du décodage

Index du décodage : chaque identifiant ouvre la **fiche du glyphe**
(`glyphs/<id>.md`), qui fait foi pour le détail (images, deux sens, frames,
retours). Ce tableau en garde le résumé et doit rester conforme aux fiches. Positions en pixels dans la frame 00 (centre 512,513).

**Code couleur** (voir [COLOUR_CODE](COLOUR_CODE.md)) : l'identifiant a
le fond de son groupe ; les pastilles donnent le statut (#statut/valide,
#statut/propose, #statut/incertain), le mouvement (#mvt/fixe, #mvt/ccw,
#mvt/cw, #mvt/spin) et la fiabilité (#source/atteste, #source/hypothese).
Pour valider une lecture : remplacer `#statut/propose` par `#statut/valide`.

## Médaillons, satellites, centre

| Id                  | Pos.    | Mvt | Forme                    | Lecture 0°                                | Lecture 180° | Livre                                                                                              | Statut  |
| ------------------- | ------- | --- | ------------------------ | ----------------------------------------- | ------------ | -------------------------------------------------------------------------------------------------- | ------- |
| [A](glyphs/A.md)   | 512,140 | #mvt/fixe | ○ à trois petits cercles | 1F71B Silver                              | —            | Pl. 27 Argentum                                                                                    | #statut/propose |
| [B](glyphs/B.md)   | 188,700 | #mvt/fixe | ☿ aux cornes fermées     | 1F711/12 Mercury sublimate                | —            | Pl. 16 Mercurius sublimatus ; p. 44 arc haut = sublimé                                             | #statut/propose |
| [C](glyphs/C.md)   | 836,700 | #mvt/fixe | ♀ couronné               | 1F735 Regulus-4 (régule de cuivre)        | —            | Pl. 75 couronne = Regulus ; cf. Pl. 8                                                              | #statut/propose |
| [A1](glyphs/A1.md) | 512,16  | #mvt/spin | ♀ à trois barres         | (pas de code)                             | 1F74B Powder | 0° Pl. 15 Acetum                                                                                   | #statut/propose |
| [B1](glyphs/B1.md) | 190,574 | #mvt/spin | « AR »                   | 1F707 Aqua regia-2                        | —            | Pl. 102 Aqua Regis                                                                                 | #statut/propose |
| [C1](glyphs/C1.md) | 834,574 | #mvt/spin | ∈ barré + ✳              | 1F752 Starred trident (sans sens Unicode) | —            | absent d'un seul tenant ; Є barré = Crocus martis (Pl. 32) + ✳ Sal ammoniacum (Pl. 49) → #source/hypothese | #statut/propose |
| [B2](glyphs/B2.md) | 190,634 | ?   | ♁                        | 1F703 / 1F72B                             | (♀ cuivre)   | p. 48 Stibium                                                                                      | #statut/propose |
| [Z](glyphs/Z.md)   | 512,505 | #mvt/fixe | W + tige                 | 1F743 Borax-2                             | —            | Pl. 110 / 73 Borax                                                                                 | #statut/propose |

## Anneaux, bandes de texte, disque

Chaque fiche donne la transcription, la traduction mot à mot et le sens le
plus probable. Les textes des médaillons sont dans les fiches A, B et C.

| Id | Où | Mvt | Début du texte | Thème probable | Statut |
|---|---|---|---|---|---|
| [R1](glyphs/R1.md) | grand cercle de [P1](glyphs/P1.md), 12 h | #mvt/ccw (+ texte qui tourne sur lui-même) | *Creatio artis sempersunt…* | l'Art voilé ; l'œuvre de Flamel | #statut/propose |
| [R2](glyphs/R2.md) | grand cercle de [P2](glyphs/P2.md), 8 h | #mvt/ccw (+ idem) | *creare materias idem Potestatem Flamel…* | créer la matière ; le gain | #statut/propose |
| [R3](glyphs/R3.md) | grand cercle de [P3](glyphs/P3.md), 4 h | #mvt/ccw (+ idem) | *Finis tenent obscurant…* | la Fin ; l'essentiel caché | #statut/propose |
| [T1](glyphs/T1.md) | bande extérieure du disque | #mvt/fixe | *primum metallorum…* | histoire de la tradition ; cryptique / exotérique | #statut/propose |
| [T2](glyphs/T2.md) | bande intérieure du disque | #mvt/cw | *chemiae philosophiae…* | alchimie médicale ; transmission arabe et médiévale | #statut/propose |
| [D](glyphs/D.md) | disque central | #mvt/fixe | (pas de texte) | pentagramme / hexagramme | #statut/a-etudier |

## Nœuds du disque (CCW, radiaux)

| Id | Pos. | Forme | Lecture 0° | Lecture 180° | Livre | Statut |
|---|---|---|---|---|---|---|
| [N1](glyphs/N1.md) | 512,254 | ♁ + petit cercle | 1F72B Antimony ore | ≈ 1F720 Copper ore | Pl. 8 Antimonium | 0° #statut/valide, 180° #statut/propose |
| [N2](glyphs/N2.md) | 736,382 | S + petite croix + S | **1F749 Gum** (corrige « Stratum ») | identique | Pl. 105 « S+S Gummi arabicum » | #statut/propose |
| [N3](glyphs/N3.md) | 736,640 | o+o (tick central) | 1F723 Crocus of copper | identique | Pl. 26 Crocus Veneris #source/atteste ; de côté : Pl. 24 Acid. arsenici | #statut/propose |
| [N4](glyphs/N4.md) | 512,772 | coupe + couronne | 1F730 Regulus of antimony | dôme à 3 lobes : aucune entrée (vérifié) | Pl. 75 | #statut/propose |
| [N5](glyphs/N5.md) | 288,640 | ♀ couronné | 1F735 Regulus-4 | couronne sous ♁ ≈ Pl. 8 Antimonii regulus | comme C | #statut/propose |
| [N6](glyphs/N6.md) | 288,382 | idem [N5](glyphs/N5.md) | idem | idem | idem | #statut/propose |

## Nœuds gris (CCW)

| Id | Pos. | Forme | Lecture 0° | Lecture 180° | Livre | Statut |
|---|---|---|---|---|---|---|
| [P1](glyphs/P1.md) | 512,326 | croix–cercle–croix | 1F725 Copper antimoniate | identique | Pl. 20 Crocus Veneris, Lapis haematites #source/atteste | #statut/propose (corrige « ☿ ») |
| [P2](glyphs/P2.md) | 350,604 | C fléché | 1F74C Calx | Ɔ, sans sens | Pl. 30–32 ; flèche = fer (p. 44) | #statut/valide (Calx) |
| [P3](glyphs/P3.md) | 674,606 | ✳ + ○ | 1F72C Sublimate of antimony | 1F722 Sublimate of copper | ✳ Sal ammoniacum | #statut/propose |

## Glyphes volants (CW, à 60° d'intervalle, r ≈ 160)

Double vérification du 2026-12-05 : les glyphes sont des caractères Unicode
dessinés dans la police **Symbola** ; c'est contre elle (pas contre les dessins
de référence du tableau Unicode) qu'il faut comparer. Voir `notes/verification_2026-12-05.md`.

Concordance totale avec le second chercheur pour [P1](glyphs/P1.md)–[P3](glyphs/P3.md) et [g1](glyphs/g1.md)–[g6](glyphs/g6.md)
(`sources/second-researcher_frame1.md`).

[g2](glyphs/g2.md), [g3](glyphs/g3.md), [g4](glyphs/g4.md) sont les jumeaux de [P3](glyphs/P3.md), [P2](glyphs/P2.md), [P1](glyphs/P1.md) et tournent en sens inverse.

| Id | Pos. f00 | Forme | Lecture 0° | Lecture 180° | Livre | Statut |
|---|---|---|---|---|---|---|
| [g1](glyphs/g1.md) | 512,353 | ⊖ | 1F714 Salt | identique | Pl. 21 Sal commune, Nitrum | #statut/propose — paraît ⊕ (1F728) en f00 car traversé par un rayon ; ⦶ (1F715 Nitre) vu de côté |
| [g2](glyphs/g2.md) | 650,433 | ✳ + ○ | 1F72C | 1F722 | = [P3](glyphs/P3.md) | #statut/propose |
| [g3](glyphs/g3.md) | 650,593 | C fléché | 1F74C Calx | — | = [P2](glyphs/P2.md) | #statut/propose |
| [g4](glyphs/g4.md) | 512,673 | croix–cercle–croix | 1F725 | identique | = [P1](glyphs/P1.md) | #statut/propose |
| [g5](glyphs/g5.md) | 373,593 | ΦЄ | 1F724 Crocus of copper-2 | — | Pl. 32 Crocus Veneris « ΦЄ » #source/atteste | #statut/propose |
| [g6](glyphs/g6.md) | 373,433 | ◇ + tige | 1F719 Rock salt-2 | — | Pl. 71 Sal gemmae | #statut/propose |

## Pendentifs (CW, r ≈ 228, à moitié cachés sous la bande de texte)

| Id | Pos. f00 | Partie visible | Lecture | Statut |
|---|---|---|---|---|
| [h1](glyphs/h1.md) | 512,285 | cercle à rayons / disque | ? 1F73B Realgar si croix cachée | #statut/incertain |
| [h2](glyphs/h2.md) | 626,315 | deux crochets ꝏ | ? bas de 1F749 Gum (S+S) | #statut/incertain |
| [h3](glyphs/h3.md) | 709,399 | petit cercle sur tige | ♁ si croix cachée | #statut/incertain |
| [h4](glyphs/h4.md) | 740,513 | demi-cercle ◡ | ? 1F75F Precipitate (180° : 1F75E Sublimation) | #statut/incertain |
| [h5](glyphs/h5.md) | 709,627 | croix sur longue tige | 1F70A Vinegar, ou ♀ au cercle caché | #statut/incertain |
| [h6](glyphs/h6.md) | 626,710 | croix sur longue tige | 1F70A Vinegar, ou ♀ au cercle caché | #statut/incertain |
| [h7](glyphs/h7.md) | 512,741 | demi-cercle ◡ | ? 1F75F Precipitate (180° : 1F75E Sublimation) | #statut/incertain |
| [h8](glyphs/h8.md) | 398,710 | ♀ | cuivre (0°) / ♁ (180°) | #statut/propose |
| [h9](glyphs/h9.md) | 314,627 | demi-cercle barré | ⦶ Nitre ou ⊕ Verdigris | #statut/incertain |
| [h10](glyphs/h10.md) | 284,513 | V | ▽ eau (0°) / △ feu (180°) si fermé | #statut/incertain |
| [h11](glyphs/h11.md) | 314,399 | arc à trois petits cercles | 1F71B Silver | #statut/incertain |
| [h12](glyphs/h12.md) | 397,315 | idem | 1F71B Silver | #statut/incertain |
