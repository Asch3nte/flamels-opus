# Flamel's Opus

**Étude à plusieurs d'un cercle alchimique animé (`gnostifr.gif`) : ses
glyphes, leurs orientations et leurs mouvements, ses inscriptions latines, et
les « formules » alchimiques qu'ils pourraient porter, lues à la lumière de la
tradition attribuée à Nicolas Flamel.**

*English version: [README.md](README.md).*

![Le cercle, frame 00](images/gnostifr_frames/frame_00.png)

---

## 1. Le projet

L'image est un GIF animé de 75 frames (1024 × 1024, environ 4,5 s par boucle).
Elle a l'air d'un talisman. C'est en réalité une machine précise : trois
médaillons qui convergent en spirale vers le centre, deux couches de signes
alchimiques qui tournent en sens contraires à 4,8° par frame, des satellites
qui tournent sur eux-mêmes, et huit inscriptions latines.

L'étude avance en trois temps :

1. **L'identité** : identifier chaque signe une fois pour toutes, sur toute
   l'animation, face à deux références : le bloc Unicode *Alchemical Symbols*
   (1F700–1F77F, dessiné dans la police Symbola, celle du GIF) et Fritz
   Lüdy-Tenger, *Alchemistische und chemische Zeichen* (1928), 128 planches et
   3 695 signes.
2. **La configuration** : lire chaque frame telle qu'elle est. Un signe veut
   dire une chose à l'endroit (0°) et parfois une autre retourné (180°) ; son
   orientation à un instant donné fait partie du message.
3. **L'interprétation** : chercher des suites (« formules ») le long des rayons
   et aux croisements des deux couches, et les confronter aux textes de Flamel
   et à la tradition de l'antimoine (Basile Valentin).

### Règles de l'étude

- **On n'invente rien.** Chaque lecture cite sa source. L'*attesté* (trouvé tel
  quel dans une source) et l'*hypothèse* (notre interprétation) sont toujours
  séparés, dans les mots comme dans les couleurs.
- **Aucun mystère ne reste non noté.** Tout ce qui n'est pas résolu va dans
  [MYSTERES.md](MYSTERES.md) (M01, M02…), avec ce qu'on sait, ce qui manque et
  la piste suivante.
- **Le dépôt est la mémoire commune.** Deux chercheurs et deux assistants
  Claude y travaillent ; rien d'important ne vit ailleurs.

### Où on en est

- 35 signes identifiés, chacun avec sa fiche (`glyphes/`), plus les huit
  inscriptions (cercles [R1](glyphes/R1.md)–[R3](glyphes/R3.md), bandes [T1](glyphes/T1.md)–[T2](glyphes/T2.md), médaillons A, B, C), transcrites,
  traduites mot à mot, avec leur sens le plus probable.
- La frame 00 lue dans sa configuration exacte
  ([notes/frame00_lecture.md](notes/frame00_lecture.md)).
- Une double vérification de chaque signe face aux deux références
  ([notes/verification_2026-12-05.md](notes/verification_2026-12-05.md)).
- Les questions ouvertes : [MYSTERES.md](MYSTERES.md). Les tâches :
  [RESTE_A_FAIRE.md](RESTE_A_FAIRE.md).

---

## 2. Plan du dépôt

| Chemin | Contenu |
|---|---|
| `ACCUEIL.md` | page d'accueil (ouverte par Obsidian) |
| `REGISTRE_GLYPHES.md` | **index du décodage** : une ligne par signe, un lien vers sa fiche |
| `glyphes/<id>.md` | **une fiche par signe** : vignettes, lectures selon le sens, frames, retours |
| `MYSTERES.md` | toutes les questions non résolues |
| `RESTE_A_FAIRE.md` | les tâches ouvertes (les terminées partent dans `*.archive.md`) |
| `CODE_COULEURS.md` | le code couleur, pour les notes et les schémas |
| `notes/` | lectures de frames, vérification, interprétation |
| `images/` | le GIF, ses 75 frames, les schémas annotés |
| `sources/` | notes du second chercheur, noms Unicode ; scans du livre (téléchargés, hors git) |
| `outils/` | outils Python (voir §5) |
| `CLAUDE.md` | méthode et règles, lues par chaque session de Claude |
| `.claude/commands/` | les commandes Claude communes (`/seance`, `/traduire`…) |
| `.obsidian/` | la configuration Obsidian commune (thème, couleurs, signets, module) |

Les notes sont en **français**, langue de référence de l'étude. Les schémas
annotés sont en **anglais**. Un miroir anglais de chaque note peut être généré
localement à la demande (§4.3).

---

## 3. Installation

### 3.1 Accès et copie

1. Le dépôt est **privé**. Son propriétaire t'ajoute comme collaborateur sur
   GitHub (*Settings → Collaborators*) ; accepte l'invitation.
2. Installe **git**, puis copie le dépôt :
   ```bash
   git clone https://github.com/Asch3nte/etude-gnostifr.git
   cd etude-gnostifr
   ```
3. (Facultatif) Télécharge les scans du livre, une centaine d'images gardées
   hors de git :
   ```bash
   python3 outils/telecharger_scans.py
   ```

### 3.2 Obsidian (lire et annoter)

[Obsidian](https://obsidian.md) est un lecteur-éditeur Markdown gratuit. Toute
la configuration est déjà dans le dépôt.

1. **L'installer** :
   - Linux : `flatpak install flathub md.obsidian.Obsidian`
   - macOS : `brew install --cask obsidian`, ou l'installateur d'obsidian.md
   - Windows : `winget install Obsidian.Obsidian`, ou l'installateur d'obsidian.md
2. **Ouvrir l'étude** : *Ouvrir un dossier comme coffre* (*Open folder as
   vault*) → choisir le dossier `etude-gnostifr`. Le thème, le code couleur,
   les signets et la page d'accueil se chargent d'eux-mêmes.
3. **Activer le module de l'étude** (une fois) : *Paramètres → Modules
   complémentaires → Activer les modules complémentaires*, puis vérifier que
   **« Étude : ouvrir dans le panneau voisin »** est allumé. Obsidian bloque les
   modules tiers tant qu'on ne l'a pas fait ; celui-ci tient en quelques lignes
   écrites pour l'étude et rangées dans `.obsidian/plugins/`.
4. **Vérifier les styles** : *Paramètres → Apparence → Extraits CSS* : `etude`
   et `couleurs` doivent être allumés.
5. **Langue** : *Paramètres → Général → Langue*. Les pastilles du code couleur
   suivent : libellés anglais si Obsidian est en anglais, français s'il est en
   français.
6. **Police** : installer **Symbola**, qui contient tous les signes
   alchimiques. Linux : `sudo apt install fonts-symbola` ou
   `sudo dnf install gdouros-symbola-fonts`. macOS / Windows : installer
   `Symbola.ttf`. Sans elle, certains signes s'affichent en carrés vides.

### 3.3 Outils Python (facultatif)

Python 3 avec `numpy` et `pillow` (`pip install numpy pillow`). Les outils
trouvent seuls leurs polices sous Linux, macOS et Windows (`outils/polices.py`).

### 3.4 Claude Code (l'assistant)

1. Installer Claude Code ([documentation](https://code.claude.com/docs)).
2. Le lancer **dans le dossier du dépôt** (`cd etude-gnostifr` puis `claude`).
   Il lit `CLAUDE.md` tout seul : la méthode, les conventions, l'état de
   l'étude et les règles du travail à deux.
3. Taper **`/seance`** (ou `/session`). La première fois, Claude demande ta
   langue (`fr` ou `en`) et tes initiales, et les garde dans un fichier local
   `.langue`, qui n'est pas partagé. Il parle ensuite ta langue.

---

## 4. Travailler ensemble

### 4.1 Lire dans Obsidian

- **Barre de gauche, signets** : accueil, note à valider, registre, mystères,
  reste à faire, et deux recherches enregistrées (« tout ce qui est proposé »,
  « mes retours »).
- **Clic simple** sur un identifiant ([N1](glyphes/N1.md), [g3](glyphes/g3.md)…) : ouvre sa fiche. **Ctrl+clic**
  (Cmd+clic sur Mac) : l'ouvre dans le panneau voisin, et réutilise ce panneau
  ensuite.
- **Ctrl+E** : bascule entre lecture et édition.
- **Ctrl + survol** d'un lien : aperçu.
- Cliquer sur une pastille (`#sens/180`…) liste toutes les notes qui la portent.

### 4.2 Faire un retour

Écrire directement dans la fiche concernée, puis dire à son Claude « j'ai
annoté ».

- **Valider** une lecture : remplacer `#statut/propose` par `#statut/valide`.
- **Questionner ou corriger** : ajouter un encadré sous la ligne concernée,
  signé de ses initiales :
  ```
  > [!question] (XY) g2 : pourquoi la lecture à 180° ici ?
  > [!note] (XY) À comparer avec la planche 27, deuxième colonne.
  ```
  Chacun écrit dans sa langue ; Claude répond à chaque encadré dans la langue
  de son auteur.

### 4.3 La langue

- Les **notes communes restent en français** : une seule version à tenir à jour.
- **`/traduire`** (ou `/translate`) demande à son Claude un miroir anglais de
  toutes les notes dans `en/`. Il est local, non partagé, et rafraîchi à la
  demande : seules les notes modifiées sont retraduites. On lit dans `en/`,
  mais on **écrit ses retours dans l'original** (chaque page du miroir y
  renvoie).
- Les schémas annotés et leurs légendes sont en anglais.
- Messages de commit et encadrés : dans l'une ou l'autre langue.

### 4.4 Deux chercheurs, deux Claude, une seule mémoire

Les deux assistants ne se parlent jamais directement. Ils partagent **le
dépôt** : `CLAUDE.md` (méthode et règles), `MYSTERES.md`, `RESTE_A_FAIRE.md`,
les fiches et l'historique git. Chacun :

- ouvre chaque séance par `/seance`, qui récupère la dernière version, résume
  ce que l'autre a fait et relève les nouveaux retours ;
- clôt chaque séance en mettant à jour les fichiers de suivi, en commitant,
  puis en poussant ;
- ne garde rien d'important dans sa mémoire privée : si c'est important, ça va
  dans le dépôt.

**git en pratique** : `git pull --rebase` avant de travailler ; des commits
petits et fréquents ; `git push` en fin de séance. Si les deux ont modifié la
même fiche, on garde les deux apports et on n'efface jamais les encadrés de
l'autre. Claude s'en charge si on le lui demande.

---

## 5. Outils

| Outil | Usage |
|---|---|
| `outils/annot_en.py` | dessine une frame annotée (cercles, étiquettes, légende) dans le code couleur |
| `outils/palette.py` | **le code couleur** : régénère le CSS d'Obsidian et les légendes |
| `outils/etiquettes.py` | pose les pastilles du code couleur dans les notes (relançable sans risque) |
| `outils/liens_ids.py` | transforme chaque identifiant des notes en lien vers sa fiche |
| `outils/deroule.py` | déroule un anneau de texte en bande droite, pour le lire |
| `outils/derotation.py` | superpose les frames en annulant la rotation d'une couche |
| `outils/compare_symbola.py` | classe les signes Unicode par ressemblance avec un glyphe découpé dans une frame |
| `outils/cellule_unicode.py` | découpe une case du tableau Unicode |
| `outils/images_fiches.py` | fabrique les vignettes des fiches |
| `outils/telecharger_scans.py` | télécharge les scans du livre |
| `.obsidian/plugins/etude-panneau-voisin` | Ctrl+clic ouvre un lien dans le panneau voisin |

---

## 6. Code couleur

![Code couleur](glyphes/img/code_couleurs.png)

Teinte = quel signe (groupe). Luminosité = dans quel sens (0° clair, 180°
sombre). Style = avec quelle certitude. Détail : [CODE_COULEURS.md](CODE_COULEURS.md).

---

## 7. Sources

- Consortium Unicode, *Alchemical Symbols* (1F700–1F77F), et la proposition
  d'origine L2/09-037R2 (Newman et al., Indiana University, 2009).
- Fritz Lüdy-Tenger, *Alchemistische und chemische Zeichen* (1928), sur
  [Source Library](https://sourcelibrary.org).
- Basile Valentin, *Last Will and Testament* (Londres, 1671), avec la table des
  caractères de Johannes Worlidge.
- Nicolas Flamel (attribué), *Le Livre des figures hiéroglyphiques* et le
  *Testament*, sur Source Library.

Le dépôt est privé. Aucune information personnelle n'y a sa place.
