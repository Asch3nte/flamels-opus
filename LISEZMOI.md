# Flamel's Opus

**Étude à plusieurs d'un cercle animé de signes alchimiques
(`flamels-opus.gif`) : ses glyphes, leurs orientations et leurs mouvements, ses
inscriptions latines, et la question de savoir s'ils portent un sens, par
exemple des « formules » liées à la tradition attribuée à Nicolas Flamel.**

*English version: [README.md](README.md).*

<p align="center"><img src="images/icone/flamels-opus_512.png" width="360" alt="Le cercle, frame 00"></p>

---

## 1. Le projet

L'objet de l'étude est un GIF animé de 75 frames (1024 × 1024, environ 4,5 s
par boucle). Son auteur et son origine sont inconnus, et ce n'est pas le sujet :
l'image, et son latin en particulier, ont probablement été générés
automatiquement.

Ce qu'on y observe :

- trois médaillons qui se déplacent vers le centre en suivant des spirales ;
- deux couches de signes qui tournent en sens contraires (mesuré : 4,8° par
  frame, voir `outils/derotation.py`) ;
- de petits satellites qui tournent sur eux-mêmes ;
- huit inscriptions en latin, souvent agrammatical, où apparaît le nom de
  *Flamel*.

**L'exercice.** On traite l'image comme un tirage : ce que le hasard, ou
« l'Univers » par sa part d'aléatoire, a assemblé ici. La question n'est pas ce
qu'un auteur a voulu dire, mais **ce que ce tirage se trouve dire qui mérite
d'être comparé** aux formules et aux figures alchimiques, gnostiques et
hermétiques : quels signes se rencontrent, dans quel ordre, dans quel sens, à
côté de quels mots.

Cela demande du discernement. Dans une figure de plusieurs dizaines de signes
et de centaines de mots, des échos apparaissent forcément par hasard : une
résonance ne vaut d'être notée qu'avec sa force (à quel point elle est
précise, combien de sources la partagent). Rien dans ces pages ne doit être lu
comme une conclusion.

### Démarche

1. **Identification** : proposer, pour chaque signe, la correspondance la plus
   proche dans deux références : le bloc Unicode *Alchemical Symbols*
   (1F700–1F77F) et Fritz Lüdy-Tenger, *Alchemistische und chemische Zeichen*
   (1928 ; 128 planches, 3 695 signes). Les signes du GIF ont l'air identiques
   aux caractères Unicode tels que les dessine la police Symbola ; cela suggère,
   sans le prouver, qu'ils ont été saisis comme des caractères.
2. **Configuration** : dans certaines notations alchimiques, un signe
   retourné se lit autrement. On ne sait pas si l'orientation compte ici ;
   elle reste **une piste d'étude** tant qu'on n'a pas montré, textes à
   l'appui, qu'elle ne mène à rien. On lit donc chaque frame telle qu'elle
   est, à l'endroit (0°) et retourné (180°). La convention d'orientation (haut = vers
   le centre ; 0° = tel qu'il apparaît en bas, position [N4](glyphes/N4.md)) est **notre choix**,
   pas une donnée de l'image.
3. **Interprétation** : chercher d'éventuelles suites (« formules ») le long des
   rayons et aux croisements des deux couches, et les confronter aux textes
   attribués à Flamel et à la tradition de l'antimoine (Basile Valentin).

### Trois niveaux de confiance

| Niveau | Ce que cela veut dire | Exemple |
|---|---|---|
| **Observé / mesuré** | vu dans les frames, ou mesuré avec une méthode indiquée | les deux couches tournent à 4,8° par frame |
| **Correspondance** | une forme coïncide avec un signe d'une référence (à l'œil, et par un score de ressemblance) | le nœud [P1](glyphes/P1.md) a la forme d'Unicode 1F725 et de la planche 20 de Lüdy-Tenger |
| **Hypothèse** | une interprétation, même plausible | [P1](glyphes/P1.md), lu « antimoniate de cuivre », fait écho à telle formule |

Une correspondance de forme dit qu'un signe *ressemble* à un signe connu ; ce
que le tirage « dit » est ensuite construit par nous, par comparaison.
Les notes séparent les trois niveaux, dans les mots comme dans les couleurs
([CODE_COULEURS.md](CODE_COULEURS.md)).

### Ce qu'on ne sait pas

Les questions ouvertes sont dans [MYSTERES.md](MYSTERES.md). Entre autres :

- si l'orientation des signes donne des lectures qui ont du sens face aux
  textes alchimiques (question ouverte, piste non exclue) ;
- ce que sont certains signes : pendentifs à moitié cachés, trident étoilé
  sans sens attesté, lectures qui n'existent qu'à l'endroit ;
- parmi les échos trouvés (suites de signes, couples signe–mot), lesquels
  sont assez forts pour être comparés à des formules connues, et lesquels
  relèvent du hasard ordinaire.

### Règles de l'étude

- **On n'invente rien.** Chaque lecture indique sa source et son niveau de
  confiance. Le doute s'écrit ; on ne le lisse pas.
- **Aucune question ne reste non notée.** Ce qui n'est pas résolu, ce qui
  paraît bancal, ce sur quoi il faut encore statuer va dans
  [MYSTERES.md](MYSTERES.md), avec ce qu'on sait, ce qui manque et la piste
  suivante.
- **Le dépôt est la mémoire commune.** Deux chercheurs et deux assistants
  Claude y travaillent ; rien d'important ne vit ailleurs.

### Où on en est

- 35 signes et 8 inscriptions ont une fiche. Les identifications sont
  **proposées** ; deux lectures seulement ont été validées par les chercheurs
  à ce jour (la lecture 0° de [N1](glyphes/N1.md), et [P2](glyphes/P2.md)
  comme *Calx*).
- Les inscriptions (cercles [R1](glyphes/R1.md)–[R3](glyphes/R3.md), bandes
  [T1](glyphes/T1.md)–[T2](glyphes/T2.md), médaillons [A](glyphes/A.md),
  [B](glyphes/B.md), [C](glyphes/C.md)) sont transcrites (vérifiées sur
  plusieurs frames), traduites mot à mot, avec un sens proposé.
- La frame 00 a une lecture proposée dans sa configuration propre
  ([notes/frame00_lecture.md](notes/frame00_lecture.md)), en attente de
  validation.
- Chaque signe a été vérifié une seconde fois face aux deux références
  ([notes/verification_2026-12-05.md](notes/verification_2026-12-05.md)).
- Questions ouvertes : [MYSTERES.md](MYSTERES.md). Tâches :
  [RESTE_A_FAIRE.md](RESTE_A_FAIRE.md).

---

## 2. Plan du dépôt

| Chemin | Contenu |
|---|---|
| `ACCUEIL.md` | page d'accueil (ouverte par Obsidian) |
| `REGISTRE_GLYPHES.md` | **index** : une ligne par signe (correspondance proposée, statut), un lien vers sa fiche |
| `glyphes/<id>.md` | **une fiche par signe** : vignettes, lectures selon le sens, frames, retours |
| `MYSTERES.md` | toutes les questions ouvertes, bizarreries et points à trancher |
| `RESTE_A_FAIRE.md` | les tâches ouvertes (les terminées partent dans `*.archive.md`) |
| `CODE_COULEURS.md` | le code couleur, pour les notes et les schémas |
| `notes/` | lectures de frames, vérification, interprétation |
| `images/` | le GIF, ses 75 frames, les schémas annotés |
| `sources/` | notes du second chercheur, noms Unicode ; scans du livre (téléchargés, hors git) |
| `outils/` | outils Python (voir §5) |
| `CLAUDE.md` | méthode et règles, lues par chaque session de Claude |
| `.claude/commands/` | les commandes Claude communes (`/seance`, `/traduire`…) |
| `.obsidian/` | la configuration Obsidian commune (thème, couleurs, signets, module) |

Les noms de fichiers et de dossiers sont en anglais. Le **contenu** des notes
communes est en français, langue de travail de l'étude ; les schémas annotés
sont en anglais.

Pour un lecteur anglophone, Claude traduit chaque note en anglais, dans un
dossier local `en/` qui n'est pas partagé. La traduction est faite à la
première `/seance` (§3.4) et tenue à jour aux suivantes ; dès lors, Obsidian
ouvre automatiquement la version anglaise de chaque note (§4.3). Avant cette
première séance, les notes s'affichent en français.

---

## 3. Installation

### 3.1 Accès et copie

1. Le dépôt est **public** : tout le monde peut le lire et le copier. Pour
   **contribuer** (envoyer ses retours par ⟳ Synchroniser ou une séance
   Claude), il faut un droit d'écriture : le propriétaire t'ajoute comme
   collaborateur sur GitHub (*Settings → Collaborators*) ; accepte
   l'invitation.
2. Installe **git**, puis copie le dépôt :
   ```bash
   git clone https://github.com/Asch3nte/flamels-opus.git
   cd flamels-opus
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
   vault*) → choisir le dossier `flamels-opus`. Le thème, le code couleur,
   les signets et la page d'accueil se chargent d'eux-mêmes.
3. **Activer le module de l'étude** (une fois) : *Paramètres → Modules
   complémentaires → Activer les modules complémentaires*, puis vérifier que
   **« Flamel's Opus : panneau voisin et langue »** est allumé. Obsidian bloque les
   modules tiers tant qu'on ne l'a pas fait ; celui-ci tient en quelques lignes
   écrites pour l'étude et rangées dans `.obsidian/plugins/`.
4. **Vérifier les styles** : *Paramètres → Apparence → Extraits CSS* : `etude`
   et `couleurs` doivent être allumés.
5. **Langue** : rien à faire. Si Obsidian est en anglais, les pastilles du
   code couleur sont en anglais, et chaque note s'ouvre dans sa version
   anglaise dès que Claude l'a créée (§3.4).
6. **Police** : installer **Symbola**, qui contient tous les signes
   alchimiques. Linux : `sudo apt install fonts-symbola` ou
   `sudo dnf install gdouros-symbola-fonts`. macOS / Windows : installer
   `Symbola.ttf`. Sans elle, certains signes s'affichent en carrés vides.

### 3.3 Outils Python (facultatif)

Python 3 est nécessaire à la traduction anglaise (bibliothèque standard
seulement). Les outils d'image demandent aussi `numpy` et `pillow`
(`pip install numpy pillow`) ; ils trouvent seuls leurs polices sous Linux,
macOS et Windows (`outils/polices.py`).

### 3.4 Claude Code (l'assistant)

1. Installer Claude Code ([documentation](https://code.claude.com/docs)).
2. Le lancer **dans le dossier du dépôt** (`cd flamels-opus` puis `claude`).
   Il lit `CLAUDE.md` tout seul : la méthode, les conventions, l'état de
   l'étude et les règles communes aux deux assistants.
3. Taper **`/seance`** (ou `/session`). La première fois, Claude déduit ta
   langue du système (anglais sauf si le système est en français) et tes
   initiales de ton nom git, les garde dans un fichier local `.langue` (non
   partagé) et dit comment les changer. Pour un chercheur anglophone, il
   traduit alors toutes les notes (quelques minutes, une seule fois ; ensuite,
   seulement ce qui a changé).
4. (Re)lancer Obsidian : les notes s'ouvrent dans la langue du chercheur.

---

## 4. Organisation du travail

### 4.1 Navigation dans Obsidian

- Signets (barre de gauche) : accueil, présentation, code couleur, note en
  attente de validation, registre, questions ouvertes, tâches, et deux
  recherches enregistrées (lectures proposées ; retours des chercheurs).
- Un clic sur un identifiant ([N1](glyphes/N1.md), [g3](glyphes/g3.md)…) ouvre
  sa fiche ; Ctrl+clic (Cmd+clic sous macOS) l'ouvre dans le panneau voisin,
  qui est ensuite réutilisé.
- Ctrl+E bascule entre lecture et édition ; Ctrl + survol donne l'aperçu d'un
  lien.
- Un clic sur une pastille (`#sens/180`, `#statut/propose`…) liste les notes
  qui la portent.

### 4.2 Conventions de retour

Les retours s'écrivent dans la fiche ou la note concernée, avec les boutons
du module de l'étude :

- **Sur chaque ligne** (paragraphe, élément de liste, ligne de tableau), à sa
  fin : **✓** accepte la ligne (un statut *proposé* devient *validé*, un texte
  corrigé en vert est accepté, sinon une pastille *validé* est ajoutée à la
  ligne) ; **✎** ouvre un petit formulaire (correction, question ou note) sur
  cette ligne. Les boutons sont pâles et s'allument au survol de la ligne
  (mode lecture).
- **Dans l'en-tête de la note** (en haut à droite) : **✓ Accepter la fiche**
  et **✎ Commenter la fiche** font de même pour toute la fiche, ou pour le
  passage sélectionné.
- Une correction est enregistrée comme encadré signé de tes initiales, sous la
  ligne, et la ligne passe **en orange** tant qu'elle n'est pas traitée. À la
  `/seance` suivante, Claude l'applique : le nouveau texte s'affiche **en
  vert**, avec sa réponse sous ton encadré. **✓** sur cette ligne l'accepte ;
  l'échange reste dans la fiche comme trace. Détails :
  [CODE_COULEURS.md](CODE_COULEURS.md).

On peut aussi tout écrire à la main (Ctrl+E pour l'édition) :

- Validation d'une lecture : `#statut/propose` devient `#statut/valide`.
- Questions, objections, références : un encadré sous la ligne concernée,
  signé des initiales du chercheur, dans l'une ou l'autre langue :
  ```
  > [!question] (XY) g2 : pourquoi la lecture à 180° ici ?
  > [!note] (XY) À comparer avec la planche 27, deuxième colonne.
  ```
- Chaque assistant répond sous l'encadré, dans la langue de son auteur, et
  reporte dans [MYSTERES.md](MYSTERES.md) ce qui reste non résolu.

### 4.3 Langues

- Les notes communes sont tenues en français, pour qu'il n'en existe qu'une
  version.
- Pour un chercheur anglophone, Claude tient une traduction de chaque note
  dans un dossier local `en/` (non partagé), mise à jour à chaque `/session`
  (ou à la demande par `/translate`). Obsidian ouvre automatiquement la
  version anglaise de toute note ; le lien en tête de page, ou la commande
  *Original / English mirror* (Ctrl+P), montre l'original français.
- Il peut écrire questions, notes et validations directement dans les pages
  anglaises : à la `/session` suivante, son Claude les reporte dans les
  originaux français (encadrés tels quels, en anglais) et les partage.
- Les schémas annotés et leurs légendes sont en anglais.
- Messages de commit et encadrés : dans l'une ou l'autre langue.

### 4.4 Synchronisation et séances

Deux boutons dans la barre de gauche d'Obsidian (et dans la palette, Ctrl+P) :

- **⟳ Synchroniser** (sans Claude) : enregistre tes retours dans un commit,
  récupère le travail de l'autre, fusionne et envoie le tien. Obsidian
  récupère aussi automatiquement au lancement. La barre d'état (en bas)
  indique l'état ; un clic dessus synchronise aussi. Si vous avez modifié les
  mêmes lignes tous les deux, rien n'est perdu : la synchro s'arrête et
  demande une séance.
- **✦ Séance** : ouvre un terminal sur `claude /seance`. Claude synchronise,
  fusionne les conflits en gardant les deux apports, traite les retours, met
  à jour le miroir anglais et partage le résultat.

Sous Linux, avec Obsidian installé en flatpak, lancer une fois
`outils/installer_seance.sh` pour que le bouton ✦ puisse ouvrir le terminal.

### 4.5 Mémoire commune

Les deux assistants ne communiquent pas directement ; ils partagent le dépôt
(`CLAUDE.md`, les fiches, `MYSTERES.md`, `RESTE_A_FAIRE.md`, l'historique git).
Les règles qu'ils suivent sont dans `CLAUDE.md` :

- chaque séance s'ouvre par `/seance` (ou `/session`) : dernière version
  récupérée, résumé des changements de l'autre côté depuis la séance
  précédente, relevé des nouveaux retours ;
- chaque séance se clôt par la mise à jour du suivi, un commit et un push ;
- décisions et découvertes s'écrivent dans le dépôt, jamais seulement dans la
  mémoire privée d'un assistant ;
- quand les deux chercheurs ont modifié la même note, les deux apports sont
  gardés et aucun encadré n'est supprimé ; les désaccords sont consignés, pas
  tranchés unilatéralement.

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
| `outils/miroir.py` | suivi du miroir anglais (quoi traduire, ce que le lecteur a écrit) |
| `outils/icone.py` | l'icône du projet : frame 00, complétée et centrée (méthode dans le fichier) |
| `outils/telecharger_scans.py` | télécharge les scans du livre |
| `.obsidian/plugins/etude-panneau-voisin` | Ctrl+clic ouvre un lien dans le panneau voisin |

---

## 6. Code couleur

<p align="center"><img src="glyphes/img/code_couleurs.png" alt="Code couleur"></p>

Teinte = quel signe (groupe). Luminosité = dans quel sens (0° clair, 180°
sombre). Style = niveau de confiance. Détail : [CODE_COULEURS.md](CODE_COULEURS.md).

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

Le dépôt est public. Aucune information personnelle n'y a sa place : les
chercheurs ne sont désignés que par leurs initiales.
