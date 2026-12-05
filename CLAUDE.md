# Flamel's Opus — étude du cercle alchimique animé `flamels-opus.gif`

Projet d'**étude**, pas de programme. L'objet : un GIF animé de signes
alchimiques, probablement généré automatiquement (latin compris). **Qui l'a
fait, d'où vient le latin, ce qu'un auteur a voulu : hors sujet** (décision du
chercheur, 2026-12-05). L'exercice : traiter l'image comme un **tirage** — ce
que « l'Univers », par sa part d'aléatoire, a assemblé — et chercher ce que ce
tirage se trouve dire qui **mérite d'être comparé** aux formules et figures
alchimiques, gnostiques, hermétiques (glyphes, orientations, mouvements,
combinaisons, couples signe–mot).

## Posture : honnêteté, recul, discernement, prudence

C'est une étude : **on n'est encore sûr de rien**. Toute écriture (fiche,
note, README, schéma, commit) respecte ces règles :

- **Quatre niveaux, toujours distingués** :
  1. *observé / mesuré* (dans les frames, avec la méthode) ;
  2. *correspondance* (une forme coïncide avec un signe d'une référence) ;
  3. *attesté* (la source donne ce sens à cette forme) ;
  4. *hypothèse* (notre interprétation, y compris « ce que l'auteur a voulu »).
  On ne raisonne pas en intention d'auteur : on compare ce que le tirage
  présente à ce que disent les sources.
- **Discernement face au hasard** : beaucoup de signes et de mots → des échos
  apparaissent forcément. Noter chaque résonance **avec sa force** (précise ou
  vague ; une source ou plusieurs ; banale ou rare dans la tradition), sans la
  gonfler ni l'écarter d'office.
- **Ne rien exclure sans démonstration** : une piste (ex. l'orientation des
  signes, M22) reste ouverte tant qu'on n'a pas montré, textes à l'appui,
  qu'elle ne mène à rien.
- **Vocabulaire** : pas de « c'est », « établi », « confirmé », « en réalité »,
  « clairement », « frappant », « exact » pour une interprétation. Écrire
  « correspond à », « a la forme de », « se lit », « on propose »,
  « peut-être », « à l'œil ». « Validé » est réservé à une validation par un
  chercheur (`#statut/valide`).
- **Nos conventions sont des choix**, pas des données de l'image :
  l'orientation (haut = centre, 0° = position [N4](glyphes/N4.md)), la lecture par rayons, le
  découpage en couches. Le dire quand on s'en sert.
- **Montrer ce qui est bancal** : incohérence, signe douteux, mot collé, écart
  entre deux sources s'écrivent noir sur blanc et entrent dans `MYSTERES.md`.
- En cas de doute sur une formulation : la plus prudente.

Ce fichier est relu à chaque session : il porte la méthode et l'état présent.
Il vaut pour **tous les Claude** qui travaillent sur ce dépôt (voir « Deux
chercheurs, deux Claude »). *English-speaking researcher: this file is in French;
read it as is and speak to the researcher in the language set in `.langue`.*

## Où est quoi

| Chemin | Contenu |
|---|---|
| `README.md` / `LISEZMOI.md` | présentation du projet, installation, travail à deux (EN / FR) |
| `CODE_COULEURS.md` | le code couleur (défini dans `outils/palette.py`) |
| `.claude/commands/` | commandes communes : `/seance` (= `/session`), `/traduire` (= `/translate`) |
| `images/` | le GIF source, le PDF Unicode alchimie (dans le dépôt) |
| `images/frames/frame_00..74.png` | les 75 frames (1024×1024, 60 ms, boucle ≈ 4,5 s) |
| `images/frames/selection_annotation/` | les 10 frames retenues : 00 06 12 18 25 31 37 44 50 62 |
| `images/frames/annotations/` | images annotées livrées + `couche_horaire_superposition.png` |
| `ACCUEIL.md` | page d'accueil (ouverte par Obsidian au lancement) |
| `REGISTRE_GLYPHES.md` | **index du décodage** : résumé + lien vers chaque fiche |
| `glyphes/<id>.md` | **une fiche par glyphe**, qui fait foi : vignettes (frame 00, 0°, 180°), lectures, frames, retours |
| `glyphes/img/` | vignettes (`outils/images_fiches.py`) |
| `MYSTERES.md` | **tout ce qui n'est pas résolu** (M01…), à tenir à jour : chaque nouveau doute y entre, chaque résolution validée part dans `MYSTERES.archive.md` |
| `RESTE_A_FAIRE.md` | chantiers ouverts (archivés dans `RESTE_A_FAIRE.archive.md`) |
| `notes/` | réflexions d'interprétation (lecture globale, formules) |
| `outils/` | scripts Python (numpy + PIL ; lancer sans `-I`) ; chemins et polices via `outils/polices.py` (portables) ; texte en anneau : `deroule.py` |
| `sources/` | notes du second chercheur, noms Unicode extraits du PDF, scans du livre (hors git : `sources/lydy-tenger-scans/`, retéléchargeables) |
| `.obsidian/` | configuration commune du coffre : thème, extraits CSS `etude` et `couleurs`, signets, module `etude-panneau-voisin` |
| `.langue`, `en/` | **locaux, hors git** : langue et initiales du chercheur ; miroir anglais généré par `/traduire` |

## Sources

- **U** = Unicode Alchemical Symbols 1F700–1F77F (`images/alchemy unicode.pdf`).
- **Livre** = Lüdy-Tenger, *Alchemistische und chemische Zeichen* (1928), sur
  Source Library (connecteur MCP), book id `69c866786c6f3cc53c85640c`.
  - Planche (Pl./Tafel) n → page outil = n + 63 ; scan image = ceil(n/2) + 32,
    `https://images.sourcelibrary.org/pages/69c866786c6f3cc53c85640c/00NN.jpg`
    (copies locales dans `sources/lydy-tenger-scans/`).
  - Index des formes : scan 0032. Règles d'orientation : p. 44 (scan 48).
- **Police** : les glyphes du GIF ont l'air identiques aux caractères Unicode
  dessinés en **Symbola** (correspondance à l'œil et par score ; non prouvé
  qu'ils aient été saisis ainsi). Comparer à Symbola (`outils/compare_symbola.py`), pas seulement
  aux dessins du tableau Unicode, qui diffèrent parfois.
- Unicode ne donne pas toujours de sens : la proposition L2/09-037R2 (2009)
  liste certains noms sans annotation (ex. 1F751/1F752 TRIDENT).
- Table de Worlidge (1671), dans le *Testament* de Basile Valentin, Source
  Library book `7fad466b-fc3a-4869-8b8d-8b121fd2def6`, p. 28.

## Conventions (fixées avec l'utilisateur)

- **Étiquettes** : A B C médaillons ; [A1](glyphes/A1.md) [B1](glyphes/B1.md) [C1](glyphes/C1.md) ([B2](glyphes/B2.md)) satellites ; [R1](glyphes/R1.md)–[R3](glyphes/R3.md) grands
  cercles de texte : [R1](glyphes/R1.md) sur [P1](glyphes/P1.md) (12 h), [R2](glyphes/R2.md) sur [P2](glyphes/P2.md) (8 h), [R3](glyphes/R3.md) sur [P3](glyphes/P3.md) (4 h) ; [T1](glyphes/T1.md) bande de texte extérieure (fixe), [T2](glyphes/T2.md)
  bande intérieure (horaire) ; [N1](glyphes/N1.md)–[N6](glyphes/N6.md) nœuds du disque (sens horaire depuis le haut) ;
  [P1](glyphes/P1.md)–[P3](glyphes/P3.md) nœuds gris ; Z centre ; D disque ; [g1](glyphes/g1.md)–[g6](glyphes/g6.md) glyphes volants ;
  [h1](glyphes/h1.md)–[h12](glyphes/h12.md) pendentifs à moitié cachés.
- **Orientation** (convention de travail, choisie par nous ; une piste
  d'étude gardée ouverte, voir M22) : le « haut » d'un
  glyphe = vers le centre de l'image.
  0° = le glyphe tel qu'il est en position [N4](glyphes/N4.md) (en bas) ; 180° = retourné.
  On note la lecture à 180° **seulement si** elle diffère.
- Un signe qui ne change jamais d'orientation garde sa lecture telle quelle.
- Les annotations (schémas) sont en **anglais** (légende : U, Book, Motion).
  Les notes communes sont en **français**. Les échanges se font dans la langue
  du chercheur (`.langue`).
- **Code couleur** (`CODE_COULEURS.md`, source unique `outils/palette.py`) :
  teinte = groupe, luminosité = sens (0° clair → 180° sombre), style =
  statut / fiabilité. Dans les notes, on l'écrit par étiquettes :
  `#sens/0|proche0|inter|cote|proche180|180|sym`,
  `#statut/valide|propose|incertain|a-etudier`, `#mvt/fixe|ccw|cw|spin`,
  `#source/atteste|hypothese`, et les encadrés `> [!atteste]` / `> [!hypothese]`.
  Toute nouvelle lecture doit porter ses étiquettes ; tout état nouveau
  (ex. un autre type de variante) s'ajoute **d'abord** dans `palette.py`.
- Pour annoter : éditer les entrées `E` de `outils/annot_en.py` (elles doivent
  rester conformes à `REGISTRE_GLYPHES.md`), puis
  `python3 outils/annot_en.py <frame.png> <sortie.png> [note_de_lecture.md]`.
  Le fond de chaque étiquette suit les pastilles `#sens/…` de la note de
  lecture de la frame (`notes/frameNN_lecture.md`).
- Après toute modification de notes : `python3 outils/liens_ids.py <fichiers>`
  (identifiants cliquables) et `python3 outils/etiquettes.py` (pastilles).

## Deux chercheurs, deux Claude

Deux chercheurs étudient le cercle ensemble (l'un francophone, l'autre
anglophone), chacun avec son Claude. Les deux Claude ne communiquent **que par
ce dépôt** : il est leur mémoire commune. Règles, pour chacun d'eux :

0. **Synchronisation** : le chercheur peut synchroniser seul depuis Obsidian
   (bouton ⟳ : commit de ses retours, `pull --rebase`, `push` ; arrêt sans
   rien perdre s'il y a conflit) ; le bouton ✦ ouvre une séance Claude
   (`outils/seance.sh`). Un conflit laissé par ⟳ se règle en séance.
1. **Début de séance** : `/seance` (`.claude/commands/seance.md`) : langue et
   initiales (`.langue`), `git pull --rebase`, résumé de ce que l'autre a fait
   depuis (`git log`), lecture de ce fichier, de `MYSTERES.md` et de
   `RESTE_A_FAIRE.md`, relevé des retours.
2. **Rien d'important dans la mémoire privée** de Claude : méthode, décisions,
   découvertes, doutes vont dans le dépôt (ce fichier, les fiches,
   `MYSTERES.md`, `RESTE_A_FAIRE.md`). Une décision prise avec un chercheur
   s'écrit ici, pour que l'autre Claude la suive.
3. **Fin de séance** : suivi à jour (règles ci-dessous), commit (message clair,
   dans la langue du chercheur ou en français), `git pull --rebase`, puis
   `git push`. Pousser souvent : l'autre travaille peut-être en même temps.
4. **Conflits** : garder les deux apports ; ne jamais effacer un encadré de
   l'autre ; en cas de désaccord de lecture, l'écrire dans la fiche (deux
   encadrés signés) et dans `MYSTERES.md`, sans trancher seul.
5. **Signature** : les encadrés des chercheurs portent leurs initiales,
   `> [!question] (XY) …`. Claude répond sous l'encadré, dans la langue de son
   auteur, en signant `(Claude, XY)` où XY = le chercheur avec qui il travaille.
6. **Langue** : notes communes en français. Pour le chercheur anglophone,
   `/seance` tient à jour le miroir local `en/` (`.claude/commands/traduire.md`,
   `outils/miroir.py`) ; Obsidian l'ouvre à la place des originaux. Il peut
   écrire dans le miroir : son Claude reporte ses écrits dans les originaux
   **avant** toute retraduction. On ne commite jamais `en/`. Ne jamais traduire le latin des inscriptions,
   les identifiants, les codes et noms Unicode, les étiquettes.
7. **Vie privée** (dépôt **public**) : aucune donnée personnelle (nom,
   courriel, chemin de dossier personnel…) dans le dépôt ni dans les commits ; on désigne les chercheurs par leurs initiales.

## Tenue du suivi (règles absolues, pour tous)

- `RESTE_A_FAIRE.md`, `MYSTERES.md`, l'état présent ci-dessous et les statuts
  des fiches sont tenus **à jour en permanence** : ajouter ce qui apparaît,
  mettre à jour ce qui change, ne jamais laisser un état faux.
- Avant de lancer un chantier « à faire », **vérifier qu'il n'existe pas déjà**
  ; si le suivi est périmé, le corriger d'abord.
- **Archivage** : une entrée terminée, **validée** par un chercheur **et
  poussée** part, en une fois, à la fin de `<fichier>.archive.md` (ajout seul :
  `cat >> … <<'EOF'`), rayée `~~…~~` + `✅ fait (AAAA-MM-JJ)`, sous
  `### <section> — archivé le AAAA-MM-JJ`, puis est retirée du fichier actif.
  On ne lit pas les archives par défaut (seulement par `grep`, pour une
  question sur le passé).
- **On n'invente rien** : attesté et hypothèse toujours séparés ; tout point
  non résolu entre dans `MYSTERES.md`.

## Travailler avec un chercheur

- Il lit et annote dans **Obsidian**. Ses retours sont des encadrés
  `> [!question]` ou `> [!note]` dans les fiches ou le registre, et des
  statuts passés de `#statut/propose` à `#statut/valide`.
- Au début d'une séance : `git status` et `git diff` pour voir ce qu'il a
  modifié, puis `grep -rn "\[!question\]\|\[!note\]\|\[!correction\]"` pour
  trouver ses retours (souvent posés par les boutons ✓ / ✎ du module).
- **Traiter une correction** `> [!correction] (XY) à propos de : « … »` :
  1. l'appliquer là où elle porte, et partout où elle a des conséquences
     (registre, lecture de frame, schéma, MYSTERES) ;
  2. entourer le **nouveau** texte de `<span class="corrige" title="AAAA-MM-JJ, (XY)">…</span>`
     (affiché en vert jusqu'à ce que le chercheur l'accepte par ✓) ;
  3. répondre **juste sous** l'encadré : `> [!corrige] (Claude, XY) …` (ce
     qui a été changé, où), ou `> [!reponse] (Claude, XY) …` si on ne
     l'applique pas (pourquoi ; désaccord → `MYSTERES.md`). Sans réponse
     juste dessous, le passage reste orange.
  4. ne jamais supprimer ni réécrire l'encadré du chercheur.
- **Obsidian peut écraser une modification externe** si la note est ouverte en
  édition (il réenregistre son tampon, et reformate les tableaux au passage).
  Après chaque écriture, revérifier le fichier (`git diff`) ; éviter
  d'écrire dans la note que l'utilisateur est en train d'éditer.
- Liens en Markdown standard (`[N1](glyphes/N1.md)`), pas en `[[wikilinks]]`,
  pour qu'ils s'affichent aussi sur GitHub.
- Dépôt git, remote GitHub **public** `Asch3nte/flamels-opus` (rendu public le
  2026-12-05 : tout ce qui est poussé est lisible par tous) : voir « Deux
  chercheurs, deux Claude » pour le rythme des commits.

## État présent (mis à jour le 2026-12-05)

- Double vérification des glyphes faite le 2026-12-05 (`notes/verification_2026-12-05.md`), en attente de validation.
- Frame 00 annotée (v2, lecture 0°/180°, g et h) et lue (proposition) dans sa
  configuration (`notes/frame00_lecture.md`) : **en attente de validation**.
- Un second chercheur a fourni des notes (frame 1) : elles sont dans
  `sources/second-chercheur_*.md`, et chaque lecture leur est comparée.
- Textes latins transcrits et traduits (A, B, C, [R1](glyphes/R1.md)–[R3](glyphes/R3.md), [T1](glyphes/T1.md)–[T2](glyphes/T2.md)) : en attente de validation.
- Code couleur unique en place (notes + schéma de la frame 00) ; projet ouvert à un
  chercheur anglophone (README, `/seance`, `/traduire`).
- Méthode par frame : identifier le glyphe sur toute l'animation, puis le lire
  dans l'orientation qu'il a à cette frame (=0°, =180°, ou intermédiaire avec les
  deux lectures).
- Mouvement mesuré (`outils/rate.py`, `outils/derotation.py`) : deux couches contre-rotatives à 4,8°/frame (N + P
  antihoraire ; g + h + bande de texte intérieure horaire, 360°/boucle), médaillons fixes à l'écran,
  satellites qui tournent sur eux-mêmes, Z et D fixes.
- Piste (hypothèse) : plusieurs signes passeraient du cuivre à l'antimoine en
  se retournant ([N1](glyphes/N1.md), [N5](glyphes/N5.md)/N6, [P3](glyphes/P3.md)/g2, [h8](glyphes/h8.md)), si l'on admet la convention
  d'orientation. À éprouver, pas à présupposer.
- Provenance du GIF hors sujet (M21, archivé) ; nom de fichier d'origine : `gnostifr.gif`
  (renommé `flamels-opus.gif` le 2026-12-05, avec le projet).
