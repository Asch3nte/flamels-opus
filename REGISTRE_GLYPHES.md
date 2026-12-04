# Registre des glyphes — état du décodage

Index du décodage : chaque identifiant ouvre la **fiche du glyphe**
(`glyphes/<id>.md`), qui fait foi pour le détail (images, deux sens, frames,
retours). Ce tableau en garde le résumé et doit rester conforme aux fiches. Positions en pixels dans la frame 00 (centre 512,513).
Statut : **validé** (confirmé par l'utilisateur) · **proposé** (à valider) ·
**incertain** (lecture partielle, glyphe caché).

Mouvement : **F** fixe · **CCW** couche antihoraire (N, P) · **CW** couche horaire
(g, h) · **S** tourne sur lui-même.

## Médaillons, satellites, centre

| Id | Pos. | Mvt | Forme | Lecture 0° | Lecture 180° | Livre | Statut |
|---|---|---|---|---|---|---|---|
| [A](glyphes/A.md) | 512,140 | F | ○ à trois petits cercles | 1F71B Silver | — | Pl. 27 Argentum | proposé |
| [B](glyphes/B.md) | 188,700 | F | ☿ aux cornes fermées | 1F711/12 Mercury sublimate | — | Pl. 16 Mercurius sublimatus ; p. 44 arc haut = sublimé | proposé |
| [C](glyphes/C.md) | 836,700 | F | ♀ couronné | 1F735 Regulus-4 (régule de cuivre) | — | Pl. 75 couronne = Regulus ; cf. Pl. 8 | proposé |
| [A1](glyphes/A1.md) | 512,16 | S | ♀ à trois barres | (pas de code) | 1F74B Powder | 0° Pl. 15 Acetum | proposé |
| [B1](glyphes/B1.md) | 190,574 | S | « AR » | 1F707 Aqua regia-2 | — | Pl. 102 Aqua Regis | proposé |
| [C1](glyphes/C1.md) | 834,574 | S | ∈ barré + ✳ | 1F752 Starred trident (sans sens Unicode) | — | absent d'un seul tenant ; Є barré = Crocus martis (Pl. 32) + ✳ Sal ammoniacum (Pl. 49) → hypothèse | proposé |
| [B2](glyphes/B2.md) | 190,634 | ? | ♁ | 1F703 / 1F72B | (♀ cuivre) | p. 48 Stibium | proposé |
| [Z](glyphes/Z.md) | 512,505 | F | W + tige | 1F743 Borax-2 | — | Pl. 110 / 73 Borax | proposé |

## Anneaux, bandes de texte, disque

Chaque fiche donne la transcription, la traduction mot à mot et le sens le
plus probable. Les textes des médaillons sont dans les fiches A, B et C.

| Id | Où | Mvt | Début du texte | Thème probable | Statut |
|---|---|---|---|---|---|
| [R1](glyphes/R1.md) | grand cercle de [P1](glyphes/P1.md), 12 h | CCW (+ texte qui tourne sur lui-même) | *Creatio artis sempersunt…* | l'Art voilé ; l'œuvre de Flamel | proposé |
| [R2](glyphes/R2.md) | grand cercle de [P2](glyphes/P2.md), 8 h | CCW (+ idem) | *creare materias idem Potestatem Flamel…* | créer la matière ; le gain | proposé |
| [R3](glyphes/R3.md) | grand cercle de [P3](glyphes/P3.md), 4 h | CCW (+ idem) | *Finis tenent obscurant…* | la Fin ; l'essentiel caché | proposé |
| [T1](glyphes/T1.md) | bande extérieure du disque | F | *primum metallorum…* | histoire de la tradition ; cryptique / exotérique | proposé |
| [T2](glyphes/T2.md) | bande intérieure du disque | CW | *chemiae philosophiae…* | alchimie médicale ; transmission arabe et médiévale | proposé |
| [D](glyphes/D.md) | disque central | F | (pas de texte) | pentagramme / hexagramme | à étudier |

## Nœuds du disque (CCW, radiaux)

| Id | Pos. | Forme | Lecture 0° | Lecture 180° | Livre | Statut |
|---|---|---|---|---|---|---|
| [N1](glyphes/N1.md) | 512,254 | ♁ + petit cercle | 1F72B Antimony ore | ≈ 1F720 Copper ore | Pl. 8 Antimonium | 0° validé, 180° proposé |
| [N2](glyphes/N2.md) | 736,382 | S + petite croix + S | **1F749 Gum** (corrige « Stratum ») | identique | Pl. 105 « S+S Gummi arabicum » | proposé |
| [N3](glyphes/N3.md) | 736,640 | o+o (tick central) | 1F723 Crocus of copper | identique | Pl. 26 Crocus Veneris (exact) ; de côté : Pl. 24 Acid. arsenici | proposé |
| [N4](glyphes/N4.md) | 512,772 | coupe + couronne | 1F730 Regulus of antimony | dôme à 3 lobes : aucune entrée (vérifié) | Pl. 75 | proposé |
| [N5](glyphes/N5.md) | 288,640 | ♀ couronné | 1F735 Regulus-4 | couronne sous ♁ ≈ Pl. 8 Antimonii regulus | comme C | proposé |
| [N6](glyphes/N6.md) | 288,382 | idem [N5](glyphes/N5.md) | idem | idem | idem | proposé |

## Nœuds gris (CCW)

| Id | Pos. | Forme | Lecture 0° | Lecture 180° | Livre | Statut |
|---|---|---|---|---|---|---|
| [P1](glyphes/P1.md) | 512,326 | croix–cercle–croix | 1F725 Copper antimoniate | identique | Pl. 20 Crocus Veneris, Lapis haematites (exact) | proposé (corrige « ☿ ») |
| [P2](glyphes/P2.md) | 350,604 | C fléché | 1F74C Calx | Ɔ, sans sens | Pl. 30–32 ; flèche = fer (p. 44) | validé (Calx) |
| [P3](glyphes/P3.md) | 674,606 | ✳ + ○ | 1F72C Sublimate of antimony | 1F722 Sublimate of copper | ✳ Sal ammoniacum | proposé |

## Glyphes volants (CW, à 60° d'intervalle, r ≈ 160)

Double vérification du 2026-12-05 : les glyphes sont des caractères Unicode
dessinés dans la police **Symbola** ; c'est contre elle (pas contre les dessins
de référence du tableau Unicode) qu'il faut comparer. Voir `notes/verification_2026-12-05.md`.

Concordance totale avec le second chercheur pour [P1](glyphes/P1.md)–[P3](glyphes/P3.md) et [g1](glyphes/g1.md)–[g6](glyphes/g6.md)
(`sources/second-chercheur_frame1.md`).

[g2](glyphes/g2.md), [g3](glyphes/g3.md), [g4](glyphes/g4.md) sont les jumeaux de [P3](glyphes/P3.md), [P2](glyphes/P2.md), [P1](glyphes/P1.md) et tournent en sens inverse.

| Id | Pos. f00 | Forme | Lecture 0° | Lecture 180° | Livre | Statut |
|---|---|---|---|---|---|---|
| [g1](glyphes/g1.md) | 512,353 | ⊖ | 1F714 Salt | identique | Pl. 21 Sal commune, Nitrum | proposé — paraît ⊕ (1F728) en f00 car traversé par un rayon ; ⦶ (1F715 Nitre) vu de côté |
| [g2](glyphes/g2.md) | 650,433 | ✳ + ○ | 1F72C | 1F722 | = [P3](glyphes/P3.md) | proposé |
| [g3](glyphes/g3.md) | 650,593 | C fléché | 1F74C Calx | — | = [P2](glyphes/P2.md) | proposé |
| [g4](glyphes/g4.md) | 512,673 | croix–cercle–croix | 1F725 | identique | = [P1](glyphes/P1.md) | proposé |
| [g5](glyphes/g5.md) | 373,593 | ΦЄ | 1F724 Crocus of copper-2 | — | Pl. 32 Crocus Veneris « ΦЄ » (exact) | proposé |
| [g6](glyphes/g6.md) | 373,433 | ◇ + tige | 1F719 Rock salt-2 | — | Pl. 71 Sal gemmae | proposé |

## Pendentifs (CW, r ≈ 228, à moitié cachés sous la bande de texte)

| Id | Pos. f00 | Partie visible | Lecture | Statut |
|---|---|---|---|---|
| [h1](glyphes/h1.md) | 512,285 | cercle à rayons / disque | ? 1F73B Realgar si croix cachée | incertain |
| [h2](glyphes/h2.md) | 626,315 | deux crochets ꝏ | ? bas de 1F749 Gum (S+S) | incertain |
| [h3](glyphes/h3.md) | 709,399 | petit cercle sur tige | ♁ si croix cachée | incertain |
| [h4](glyphes/h4.md) | 740,513 | demi-cercle ◡ | ? 1F75F Precipitate (180° : 1F75E Sublimation) | incertain |
| [h5](glyphes/h5.md) | 709,627 | croix sur longue tige | 1F70A Vinegar, ou ♀ au cercle caché | incertain |
| [h6](glyphes/h6.md) | 626,710 | croix sur longue tige | 1F70A Vinegar, ou ♀ au cercle caché | incertain |
| [h7](glyphes/h7.md) | 512,741 | demi-cercle ◡ | ? 1F75F Precipitate (180° : 1F75E Sublimation) | incertain |
| [h8](glyphes/h8.md) | 398,710 | ♀ | cuivre (0°) / ♁ (180°) | proposé |
| [h9](glyphes/h9.md) | 314,627 | demi-cercle barré | ⦶ Nitre ou ⊕ Verdigris | incertain |
| [h10](glyphes/h10.md) | 284,513 | V | ▽ eau (0°) / △ feu (180°) si fermé | incertain |
| [h11](glyphes/h11.md) | 314,399 | arc à trois petits cercles | 1F71B Silver | incertain |
| [h12](glyphes/h12.md) | 397,315 | idem | 1F71B Silver | incertain |
