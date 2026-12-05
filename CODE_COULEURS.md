# Code couleur · Colour code

Un seul code couleur pour les schémas et pour les notes. Il est défini à un
seul endroit, `outils/palette.py`, qui génère la feuille de style d'Obsidian
(`.obsidian/snippets/couleurs.css`), les légendes ci-dessous et les couleurs
des schémas annotés.

*One colour code for the diagrams and the notes, defined once in
`outils/palette.py`. Pill labels follow Obsidian's interface language.*

![](glyphes/img/code_couleurs.png)

## Le principe : trois dimensions, trois façons de colorer

| Dimension | Codée par | Dans les notes | Sur les schémas |
|---|---|---|---|
| **Groupe** (identité du glyphe) | la **teinte** | fond coloré de l'identifiant : [N1](glyphes/N1.md), [P2](glyphes/P2.md), [g3](glyphes/g3.md), [h8](glyphes/h8.md), [A](glyphes/A.md), [R1](glyphes/R1.md) | couleur du cercle et du cadre de l'étiquette |
| **Sens** (orientation dans une frame) | la **luminosité** | pastille #sens/0 … #sens/180 | fond du cadre de l'étiquette |
| **Statut, fiabilité, mouvement** | le **style** | pastilles #statut/propose, #source/hypothese, #mvt/ccw | (légende) |

Les trois ne se mélangent jamais : une teinte dit toujours *quel* glyphe, une
luminosité dit toujours *dans quel sens*, et un style (plein, contour,
pointillé) dit toujours *avec quelle certitude*.

## Sens : du clair au sombre

« Retourné » se lit « couleurs retournées » : un glyphe à l'endroit est sur
fond clair, un glyphe retourné sur fond sombre. Les états intermédiaires sont
des gris dérivés des deux pôles.

| Pastille | Écrire | Signification |
|---|---|---|
| #sens/0 | `#sens/0` | exactement à l'endroit : lecture 0° |
| #sens/proche0 | `#sens/proche0` | intermédiaire, plus proche de 0° : les deux lectures, la 0° l'emporte |
| #sens/inter | `#sens/inter` | intermédiaire (≈ 60° ou 120°) : les deux lectures sont données |
| #sens/cote | `#sens/cote` | de côté (90° ou 270°) : ni l'une ni l'autre |
| #sens/proche180 | `#sens/proche180` | plus proche de 180° (ou presque retourné, ≈ 180°) |
| #sens/180 | `#sens/180` | exactement retourné : lecture 180° |
| #sens/sym | `#sens/sym` | symétrique : même lecture dans tous les sens |

## Statut et fiabilité

| Pastille | Écrire | Signification |
|---|---|---|
| #statut/valide | `#statut/valide` | validé par un chercheur (ce qui reste une lecture, pas une preuve) |
| #statut/propose | `#statut/propose` | lecture proposée, à valider |
| #statut/incertain | `#statut/incertain` | lecture partielle (glyphe caché…) |
| #statut/a-etudier | `#statut/a-etudier` | pas encore étudié |
| #source/atteste | `#source/atteste` | forme ou sens trouvé tel quel dans une source |
| #source/hypothese | `#source/hypothese` | interprétation, non attestée |

Pour un paragraphe entier, on utilise un encadré :

> [!atteste] Attesté
> Lüdy-Tenger, Pl. 105 : « S+S Gummi arabicum ».

> [!hypothese] Hypothèse
> [C1](glyphes/C1.md) = crocus martis + sel ammoniac (composition de deux signes attestés).

## Corrections : couleur du texte

Le cycle d'une correction, avec les boutons **✓ Accepter** / **✎ Modifier** en bas à droite de chaque note (sur le passage sélectionné, ou sur toute la fiche), ou les petits boutons ✓ / ✎ dans le texte en mode lecture :

| Étape | Qui | Ce qu'on voit |
|---|---|---|
| 1. Demander | le chercheur clique ✎ (au survol d'un paragraphe ou d'une ligne, ou à côté d'un statut) | un encadré `[!correction]` orange sous le passage ; le passage visé passe **en orange** |
| 2. Appliquer | Claude, à la `/seance` suivante | le nouveau texte s'affiche **en vert** ; Claude répond sous l'encadré (`[!corrige]` vert, ou `[!reponse]` s'il n'a pas appliqué et explique pourquoi) ; l'orange disparaît |
| 3. Accepter | le chercheur clique ✓ sur le texte vert | le texte redevient normal ; l'échange reste dans la fiche comme trace |

Valider une lecture : bouton ✓ à côté de la pastille *proposé* (elle devient *validé*).

> [!correction] (XY) à propos de : « Exemple de passage »
> Exemple : la croix est à gauche, pas à droite (voir frame 12).

> [!corrige] (Claude, XY) Exemple : texte corrigé, la nouvelle forme est <span class="corrige">en vert</span>.

## Mouvement

| Pastille | Écrire | Signification |
|---|---|---|
| #mvt/fixe | `#mvt/fixe` | ne bouge pas à l'écran |
| #mvt/ccw | `#mvt/ccw` | couche antihoraire (N, P, cercles R) |
| #mvt/cw | `#mvt/cw` | couche horaire (g, h, bande [T2](glyphes/T2.md)) |
| #mvt/spin | `#mvt/spin` | tourne sur lui-même (satellites) |

## Astuces

- Cliquer sur une pastille liste toutes les notes qui la portent ; le panneau
  **Étiquettes** (*Tags*) en donne le décompte.
- Sur GitHub, les couleurs ne s'affichent pas : on y lit le texte brut
  (`#sens/180`…), que cette page explique.
- Après avoir modifié `outils/palette.py` : `python3 outils/palette.py`, puis
  relancer les schémas (`outils/annot_en.py`).
- Pour poser les pastilles automatiquement dans les notes :
  `python3 outils/etiquettes.py`.

---

## English summary

Corrections: ✎ on hover (reading view) opens a form; the targeted passage turns **orange** until Claude handles it; the corrected text is **green** until the researcher accepts it with ✓. ✓ next to a *proposed* pill validates it.


![](glyphes/img/code_couleurs_en.png)

- **Group** = hue: each identifier sits on its group's colour, in the notes as
  on the diagrams (circle and label frame).
- **Orientation** = lightness: 0° light → 180° dark ("turned over" = colours
  turned over); intermediate states are greys in between. On the diagrams, it
  is the label's background.
- **Status / reliability / motion** = style: filled (validated, attested),
  outlined (proposed), dotted or dashed (uncertain, hypothesis).
- Tags are written in French (`#sens/…`, `#statut/propose`, `#source/hypothese`)
  but **displayed in English** when Obsidian's interface is in English.
