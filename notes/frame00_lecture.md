# Frame 00 : lecture proposée de chaque glyphe dans sa configuration

Statut : **proposé**, à valider par l'utilisateur.
L'identité de chaque glyphe et ses deux sens sont dans `REGISTRE_GLYPHES.md`.

## Méthode

- **Identité** : proposée à partir de toute l'animation (voir la vérification et les fiches). Les couches tournent toutes deux
  à 4,8°/frame (360° par boucle de 75 frames) : N + P en sens antihoraire, g + h
  en sens horaire.
  - Mesure : `outils/rate.py`, et `outils/derotation.py` qui superpose les frames.
  - Le suivi des couches ne s'appuie pas sur les satellites, qui se perdent après
    la frame 33.
- **Rotation à l'écran** : dans une couche rigide, un glyphe placé à l'angle
  polaire φ est tourné de **φ + 90°** par rapport à sa forme 0° (sa forme en
  position [N4](../glyphes/N4.md)).
- **Satellites** : rotation mesurée par corrélation (`outils/suivi_medaillons.py`).
- **Notation** : **=0°** et **=180°** désignent un sens exact. Toute autre valeur
  est un sens **intermédiaire** : on donne alors les deux lectures et le sens le
  plus proche.

## Tableau

| Id                       | Heure          | Rotation     | Sens            | Lecture dans cette configuration                                                                                                     |
| ------------------------ | -------------- | ------------ | --------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| [A](../glyphes/A.md)     | 12 h           | 0° (fixe)    | #sens/0 | Argent (1F71B)                                                                                                                       |
| [A1](../glyphes/A1.md)   | au-dessus de A | 0°           | #sens/0 | Acetum, vinaigre (Pl. 15) ; à 180° ce serait Powder                                                                                  |
| [B](../glyphes/B.md)     | 8 h            | 0° (fixe)    | #sens/0 | Mercure sublimé (1F711/12), arc vers le haut = sublimé                                                                               |
| [B1](../glyphes/B1.md)   | au-dessus de B | 190°         | #sens/proche180 | « AR » retourné : aucune lecture à 180° ; à 0° = eau régale (1F707)                                                                  |
| [B2](../glyphes/B2.md)   | sur B          | 0°           | #sens/0 | ♁ antimoine / Terre                                                                                                                  |
| [C](../glyphes/C.md)     | 4 h            | 0° (fixe)    | #sens/0 | Régule de cuivre (1F735)                                                                                                             |
| [C1](../glyphes/C1.md)   | au-dessus de C | 185°         | #sens/proche180 | trident étoilé retourné : aucune lecture à 180° ; à 0° = 1F752, sans sens Unicode ; #source/hypothese : crocus martis + sel ammoniac |
| [Z](../glyphes/Z.md)     | centre         | fixe         | #sens/0 | Borax-2 (1F743)                                                                                                                      |
| [N1](../glyphes/N1.md)   | 12 h           | 180°         | #sens/180 | ♀ + petit cercle ≈ minerai de cuivre (1F720) ; à 0° = minerai d'antimoine (1F72B)                                                    |
| [N2](../glyphes/N2.md)   | 2 h            | 120°         | #sens/inter | quasi symétrique : Gomme, gomme arabique (1F749, Pl. 105) dans tous les sens                                                         |
| [N3](../glyphes/N3.md)   | 4 h            | 60°          | #sens/inter | vu presque couché : Acid. arsenici (Pl. 24) ; à 0° et 180° = Crocus de cuivre (1F723)                                                |
| [N4](../glyphes/N4.md)   | 6 h            | 0°           | #sens/0 | Régule d'antimoine (1F730)                                                                                                           |
| [N5](../glyphes/N5.md)   | 8 h            | 300° (−60°)  | #sens/proche0 | 0° : régule de cuivre (1F735) / 180° : régule d'antimoine (≈ Pl. 8)                                                                  |
| [N6](../glyphes/N6.md)   | 10 h           | 240° (−120°) | #sens/proche180 | 0° : régule de cuivre / 180° : régule d'antimoine                                                                                    |
| [P1](../glyphes/P1.md)   | 12 h           | 180°         | #sens/180 | symétrique : antimoniate de cuivre (1F725)                                                                                           |
| [P2](../glyphes/P2.md)   | 8 h            | ≈300° (−61°) | #sens/proche0 | 0° : Calx (1F74C) / 180° : aucune lecture                                                                                            |
| [P3](../glyphes/P3.md)   | 4 h            | 60°          | #sens/proche0 | 0° : sublimé d'antimoine (1F72C) / 180° : sublimé de cuivre (1F722)                                                                  |
| [g1](../glyphes/g1.md)   | 12 h           | 180°         | #sens/180 | symétrique : Sel (1F714) ; l'aspect ⊕ (vert-de-gris) vient du rayon de [P1](../glyphes/P1.md) qui le traverse                        |
| [g2](../glyphes/g2.md)   | 2 h            | 120°         | #sens/proche180 | 0° : sublimé d'antimoine (1F72C) / 180° : sublimé de cuivre (1F722)                                                                  |
| [g3](../glyphes/g3.md)   | 4 h            | 60°          | #sens/proche0 | 0° : Calx (1F74C) / 180° : aucune lecture                                                                                            |
| [g4](../glyphes/g4.md)   | 6 h            | 0°           | #sens/0 | Antimoniate de cuivre (1F725)                                                                                                        |
| [g5](../glyphes/g5.md)   | 8 h            | 300° (−60°)  | #sens/proche0 | 0° : Crocus de cuivre-2 (1F724) / 180° : aucune lecture                                                                              |
| [g6](../glyphes/g6.md)   | 10 h           | 240° (−120°) | #sens/proche180 | 0° : sel gemme (1F719) / 180° : aucune lecture                                                                                       |
| [h1](../glyphes/h1.md)   | 12 h           | 180°         | #sens/180 | non identifié                                                                                                                        |
| [h2](../glyphes/h2.md)   | 1 h            | 150°         | #sens/inter | non identifié                                                                                                                        |
| [h3](../glyphes/h3.md)   | 2 h            | 120°         | #sens/inter | 0° : ♁ antimoine (si une croix est cachée) / 180° : ♀ cuivre                                                                         |
| [h4](../glyphes/h4.md)   | 3 h            | 90°          | #sens/cote | non identifié                                                                                                                        |
| [h5](../glyphes/h5.md)   | 4 h            | 60°          | #sens/inter | + vinaigre (1F70A), symétrique                                                                                                       |
| [h6](../glyphes/h6.md)   | 5 h            | 30°          | #sens/inter | + vinaigre (1F70A)                                                                                                                   |
| [h7](../glyphes/h7.md)   | 6 h            | 0°           | #sens/0 | non identifié                                                                                                                        |
| [h8](../glyphes/h8.md)   | 7 h            | 330° (−30°)  | #sens/proche0 | 0° : ♀ cuivre / 180° : ♁ antimoine                                                                                                   |
| [h9](../glyphes/h9.md)   | 8 h            | 300° (−60°)  | #sens/inter | Nitre (⦶) ou vert-de-gris (⊕), incertain                                                                                             |
| [h10](../glyphes/h10.md) | 9 h            | 270°         | #sens/cote | 0° : ▽ eau / 180° : △ feu, incertain ; ici couché, ni l'un ni l'autre                                                                |
| [h11](../glyphes/h11.md) | 10 h           | 240°         | #sens/inter | Argent (1F71B), incertain                                                                                                            |
| [h12](../glyphes/h12.md) | 11 h           | 210°         | #sens/proche180 | Argent (1F71B), incertain                                                                                                            |

## Ce qui est propre à la frame 00 : six rayons alignés

En frame 00, toutes les couches sont alignées sur les mêmes six rayons (12, 2, 4,
6, 8 et 10 h). Les trois médaillons occupent les rayons pairs des nœuds P.
Rien n'indique que l'animation « commence » ici : la frame 00 est seulement la
première du fichier. Lire chaque rayon de l'extérieur vers le centre est un
choix de lecture (#source/hypothese). Les colonnes suivent le rayon de l'extérieur vers le centre ; « — »
indique qu'aucun élément n'occupe cette place.

| Rayon | Médaillon (+ satellite) | Nœud N | Pendentif h | Nœud P | Glyphe g |
|---|---|---|---|---|---|
| 12 h | A Argent (+ [A1](../glyphes/A1.md) vinaigre) | [N1](../glyphes/N1.md) cuivre (antimoine à 0°) | [h1](../glyphes/h1.md) ? | [P1](../glyphes/P1.md) antimoniate de cuivre | [g1](../glyphes/g1.md) Sel |
| 2 h | — | [N2](../glyphes/N2.md) gomme | [h3](../glyphes/h3.md) ♁ ? | — | [g2](../glyphes/g2.md) sublimé (cuivre/antimoine) |
| 4 h | C régule de cuivre (+ [C1](../glyphes/C1.md)) | [N3](../glyphes/N3.md) crocus de cuivre / arsenic | [h5](../glyphes/h5.md) vinaigre | [P3](../glyphes/P3.md) sublimé d'antimoine | [g3](../glyphes/g3.md) Calx |
| 6 h | — | [N4](../glyphes/N4.md) régule d'antimoine | [h7](../glyphes/h7.md) ? | — | [g4](../glyphes/g4.md) antimoniate de cuivre |
| 8 h | B mercure sublimé (+ [B1](../glyphes/B1.md), [B2](../glyphes/B2.md) ♁) | [N5](../glyphes/N5.md) régule de cuivre/antimoine | [h9](../glyphes/h9.md) nitre ? | [P2](../glyphes/P2.md) Calx | [g5](../glyphes/g5.md) crocus de cuivre |
| 10 h | — | [N6](../glyphes/N6.md) régule de cuivre/antimoine | [h11](../glyphes/h11.md) argent ? | — | [g6](../glyphes/g6.md) sel gemme |

Pistes de « formules », à vérifier plus tard dans les textes de Flamel :

- **4 h** : cuivre (régule, crocus) + vinaigre → sublimation par l'antimoine →
  calcination. Cela ressemble à une recette de préparation du cuivre.
- **8 h** : mercure sublimé + eau régale + antimoine → régule → calx → crocus de
  cuivre.
- **12 h** : argent + vinaigre → antimoine / cuivre → sel. C'est l'axe vertical,
  qui passe par le centre Z (borax, un fondant).
- **Triade des médaillons** : Lune (argent), Mercure, Vénus (cuivre). Chez
  Flamel, la première projection se fait sur le mercure et donne de l'argent ;
  ce lien reste à vérifier dans les sources.

## Comparaison avec le second chercheur

Voir `sources/second-chercheur_frame1.md`. Ses identifications des 9 glyphes
gris ([P1](../glyphes/P1.md)–[P3](../glyphes/P3.md), [g1](../glyphes/g1.md)–[g6](../glyphes/g6.md)) concordent toutes avec les nôtres, y compris :

- le sens de rotation des deux couches ;
- l'illusion ⊕ / ⊖ de [g1](../glyphes/g1.md).

Ses notes ajoutent deux précisions :

- Il lit [P3](../glyphes/P3.md) et [g2](../glyphes/g2.md) sous leur seule forme 1F72C (sublimé d'antimoine). Nous
  précisons qu'en frame 00 :
  - [P3](../glyphes/P3.md) est à 60°, plus proche de 0°, ce qui donne bien 1F72C ;
  - [g2](../glyphes/g2.md) est à 120°, plus proche de 180°, ce qui tire vers 1F722 (sublimé de
    cuivre).
- Il ne mentionne pas les nœuds N, les pendentifs h, les médaillons ni les
  satellites.
