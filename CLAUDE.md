# Étude du cercle alchimique animé `gnostifr.gif`

Projet d'**étude**, pas de programme : on décode la symbolique d'un GIF animé
(glyphes, orientations, mouvements, combinaisons, formules alchimiques possibles).
Ce fichier est relu à chaque session : il porte la méthode et l'état présent.

## Où est quoi

(Textes : `outils/deroule.py` déroule un anneau en bande droite pour le lire.)


| Chemin | Contenu |
|---|---|
| `images/` → `~/Images/GNOSTICS/` | le GIF source, le PDF Unicode alchimie |
| `images/gnostifr_frames/frame_00..74.png` | les 75 frames (1024×1024, 60 ms, boucle ≈ 4,5 s) |
| `images/gnostifr_frames/selection_annotation/` | les 10 frames retenues : 00 06 12 18 25 31 37 44 50 62 |
| `images/gnostifr_frames/annotations/` | images annotées livrées + `couche_horaire_superposition.png` |
| `ACCUEIL.md` | page d'accueil (ouverte par Obsidian au lancement) |
| `REGISTRE_GLYPHES.md` | **index du décodage** : résumé + lien vers chaque fiche |
| `glyphes/<id>.md` | **une fiche par glyphe**, qui fait foi : vignettes (frame 00, 0°, 180°), lectures, frames, retours |
| `glyphes/img/` | vignettes (`outils/images_fiches.py`) |
| `MYSTERES.md` | **tout ce qui n'est pas résolu** (M01…), à tenir à jour : chaque nouveau doute y entre, chaque résolution validée part dans `MYSTERES.archive.md` |
| `RESTE_A_FAIRE.md` | chantiers ouverts (archivés dans `RESTE_A_FAIRE.archive.md`) |
| `notes/` | réflexions d'interprétation (lecture globale, formules) |
| `outils/` | scripts Python (numpy + PIL ; lancer sans `-I`) |
| `sources/` | notes du second chercheur, noms Unicode extraits du PDF, scans du livre (hors git : `sources/lydy-tenger-scans/`, retéléchargeables) |
| `.obsidian/` | configuration du coffre Obsidian (lanceur « Étude gnostifr » sur le Bureau) |

## Sources

- **U** = Unicode Alchemical Symbols 1F700–1F77F (`images/alchemy unicode.pdf`).
- **Livre** = Lüdy-Tenger, *Alchemistische und chemische Zeichen* (1928), sur
  Source Library (connecteur MCP), book id `69c866786c6f3cc53c85640c`.
  - Planche (Pl./Tafel) n → page outil = n + 63 ; scan image = ceil(n/2) + 32,
    `https://images.sourcelibrary.org/pages/69c866786c6f3cc53c85640c/00NN.jpg`
    (copies locales dans `sources/lydy-tenger-scans/`).
  - Index des formes : scan 0032. Règles d'orientation : p. 44 (scan 48).
- **Police** : les glyphes du GIF sont des caractères Unicode dessinés en
  **Symbola**. Comparer à Symbola (`outils/compare_symbola.py`), pas seulement
  aux dessins du tableau Unicode, qui diffèrent parfois.
- Unicode ne donne pas toujours de sens : la proposition L2/09-037R2 (2009)
  liste certains noms sans annotation (ex. 1F751/1F752 TRIDENT).
- Table de Worlidge (1671), dans le *Testament* de Basile Valentin, Source
  Library book `7fad466b-fc3a-4869-8b8d-8b121fd2def6`, p. 28.

## Conventions (fixées avec l'utilisateur)

- **Étiquettes** : A B C médaillons ; A1 B1 C1 (B2) satellites ; R1–R3 grands
  cercles de texte : R1 sur P1 (12 h), R2 sur P2 (8 h), R3 sur P3 (4 h) ; T1 bande de texte extérieure (fixe), T2
  bande intérieure (horaire) ; N1–N6 nœuds du disque (sens horaire depuis le haut) ;
  P1–P3 nœuds gris ; Z centre ; D disque ; g1–g6 glyphes volants ;
  h1–h12 pendentifs à moitié cachés.
- **Orientation** : le « haut » d'un glyphe = vers le centre de l'image.
  0° = le glyphe tel qu'il est en position N4 (en bas) ; 180° = retourné.
  On note la lecture à 180° **seulement si** elle diffère.
- Un signe qui ne change jamais d'orientation garde sa lecture telle quelle.
- Les annotations sont en **anglais** (légende : U, Book, Motion) ; les échanges en français.
- Pour annoter : éditer les entrées `E` de `outils/annot_en.py` (elles doivent
  rester conformes à `REGISTRE_GLYPHES.md`), puis
  `python3 outils/annot_en.py <frame.png> <sortie.png>`.

## Travailler avec l'utilisateur

- Il lit et annote dans **Obsidian**. Ses retours sont des encadrés
  `> [!question]` ou `> [!note]` dans les fiches ou le registre, et des
  statuts passés de `proposé` à `validé`.
- Au début d'une séance : `git status` et `git diff` pour voir ce qu'il a
  modifié, puis `grep -rn "\[!question\]\|\[!note\]"` pour trouver ses retours.
- **Obsidian peut écraser une modification externe** si la note est ouverte en
  édition (il réenregistre son tampon, et reformate les tableaux au passage).
  Après chaque écriture, revérifier le fichier (`git diff`) ; éviter
  d'écrire dans la note que l'utilisateur est en train d'éditer.
- Liens en Markdown standard (`[N1](glyphes/N1.md)`), pas en `[[wikilinks]]`,
  pour qu'ils s'affichent aussi sur GitHub.
- Dépôt git, remote privé GitHub `Asch3nte/etude-gnostifr` : committer en fin
  de séance (message en français).

## État présent (mis à jour le 2026-12-05)

- Double vérification des glyphes faite le 2026-12-05 (`notes/verification_2026-12-05.md`), en attente de validation.
- Frame 00 annotée (v2, lecture 0°/180°, g et h) et lue dans sa configuration
  exacte (`notes/frame00_lecture.md`) : **en attente de validation**.
- Un second chercheur travaille avec l'utilisateur : ses notes vont dans
  `sources/second-chercheur_*.md`, et chaque lecture leur est comparée.
- Méthode par frame : identifier le glyphe sur toute l'animation, puis le lire
  dans l'orientation exacte de la frame (=0°, =180°, ou intermédiaire avec les
  deux lectures).
- Mouvement établi : deux couches contre-rotatives à 4,8°/frame (N + P
  antihoraire ; g + h + bande de texte intérieure horaire, 360°/boucle), médaillons fixes à l'écran,
  satellites qui tournent sur eux-mêmes, Z et D fixes.
- Fil conducteur repéré : alternance **cuivre ↔ antimoine** selon le sens
  (N1, N5/N6, P3/g2, h8). À exploiter dans la lecture globale.
