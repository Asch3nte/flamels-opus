# Flamel's Opus

**A collaborative study of an animated alchemical circle (`gnostifr.gif`):
its glyphs, their orientations and movements, its Latin inscriptions, and the
alchemical "formulas" they may encode, read against the tradition attributed to
Nicolas Flamel.**

*Version française : [LISEZMOI.md](LISEZMOI.md).*

![The circle, frame 00](images/gnostifr_frames/frame_00.png)

---

## 1. The project

The image is a 75-frame animated GIF (1024 × 1024, about 4.5 s per loop). It
looks like a talisman. In fact it is a precise machine: three medallions that
spiral to the centre, two counter-rotating layers of alchemical signs turning at
4.8° per frame, satellites spinning on themselves, and eight Latin
inscriptions.

The study proceeds in three steps:

1. **Identity**: identify every sign once and for all, across the whole
   animation, against two references: the Unicode *Alchemical Symbols* block
   (1F700–1F77F, drawn in the Symbola font, which the GIF uses) and Fritz
   Lüdy-Tenger, *Alchemistische und chemische Zeichen* (1928), 128 plates and
   3,695 signs.
2. **Configuration**: read each frame as it is. A sign means one thing upright
   (0°) and sometimes another turned over (180°); its orientation at a given
   moment is part of the message.
3. **Interpretation**: look for sequences ("formulas") along the spokes and at
   the crossings of the two layers, and compare them with the Flamel texts and
   the antimony tradition (Basil Valentine).

### Rules of the study

- **Nothing is invented.** Every reading states its source. *Attested* (found
  as such in a source) and *hypothesis* (our interpretation) are always kept
  apart, in words and in colour.
- **No mystery goes unrecorded.** Whatever is unresolved goes into
  [MYSTERES.md](MYSTERES.md) (M01, M02…), with what we know, what is missing,
  and the next lead.
- **The repository is the shared memory.** Two researchers and two Claude
  assistants work on it; nothing that matters lives anywhere else.

### Where things stand

- 35 signs identified, each with its own card (`glyphes/`), plus the eight
  inscriptions (rings [R1](glyphes/R1.md)–[R3](glyphes/R3.md), bands [T1](glyphes/T1.md)–[T2](glyphes/T2.md), medallions A, B, C), transcribed,
  translated word for word, with their most probable meaning.
- Frame 00 read in its exact configuration
  ([notes/frame00_lecture.md](notes/frame00_lecture.md)).
- A double check of every sign against both references
  ([notes/verification_2026-12-05.md](notes/verification_2026-12-05.md)).
- Open questions: [MYSTERES.md](MYSTERES.md). Tasks: [RESTE_A_FAIRE.md](RESTE_A_FAIRE.md).

---

## 2. Map of the repository

| Path | Content |
|---|---|
| `ACCUEIL.md` | home page (opened by Obsidian) |
| `REGISTRE_GLYPHES.md` | **index of the decoding**: one line per sign, a link to its card |
| `glyphes/<id>.md` | **one card per sign**: thumbnails, readings by orientation, frames, feedback |
| `MYSTERES.md` | every unresolved question |
| `RESTE_A_FAIRE.md` | open tasks (finished ones go to `*.archive.md`) |
| `CODE_COULEURS.md` | the colour code, for the notes and the diagrams |
| `notes/` | frame readings, verification, interpretation |
| `images/` | the GIF, its 75 frames, the annotated diagrams |
| `sources/` | the second researcher's notes, Unicode names; book scans (downloaded, not in git) |
| `outils/` | Python tools (see §5) |
| `CLAUDE.md` | method and rules, read by every Claude session |
| `.claude/commands/` | the shared Claude commands (`/seance`, `/traduire`…) |
| `.obsidian/` | the shared Obsidian setup (theme, colours, bookmarks, plugin) |

The notes are written in **French**, the reference language of the study.
Annotated diagrams are in **English**. An English mirror of every note can be
generated locally on demand (§4.3).

---

## 3. Installation

### 3.1 Access and copy

1. The repository is **private**. The owner adds you as a collaborator on
   GitHub (*Settings → Collaborators*); accept the invitation.
2. Install **git**, then copy the repository:
   ```bash
   git clone https://github.com/Asch3nte/etude-gnostifr.git
   cd etude-gnostifr
   ```
3. (Optional) Download the book scans, about 100 images that are kept out of git:
   ```bash
   python3 outils/telecharger_scans.py
   ```

### 3.2 Obsidian (reading and annotating)

[Obsidian](https://obsidian.md) is a free Markdown reader and editor. The whole
configuration is already in the repository.

1. **Install it**:
   - Linux: `flatpak install flathub md.obsidian.Obsidian`
   - macOS: `brew install --cask obsidian`, or the installer from obsidian.md
   - Windows: `winget install Obsidian.Obsidian`, or the installer from obsidian.md
2. **Open the study**: *Open folder as vault* → choose the `etude-gnostifr`
   folder. The theme, the colour code, the bookmarks and the home page load by
   themselves.
3. **Turn on the study plugin** (once): *Settings → Community plugins → Turn on
   community plugins*, then check that **"Étude : ouvrir dans le panneau
   voisin"** is enabled. Obsidian blocks third-party plugins until you do this;
   this one is a few lines of code written for the study and stored in
   `.obsidian/plugins/`.
4. **Check the styles**: *Settings → Appearance → CSS snippets*: `etude` and
   `couleurs` must be on.
5. **Language**: *Settings → General → Language*. The colour-code pills follow
   it: English labels if Obsidian is in English, French if it is in French.
6. **Font**: install **Symbola**, which has every alchemical sign. Linux:
   `sudo apt install fonts-symbola` or `sudo dnf install gdouros-symbola-fonts`.
   macOS / Windows: install `Symbola.ttf`. Without it, some signs show as empty
   boxes.

### 3.3 Python tools (optional)

Python 3 with `numpy` and `pillow` (`pip install numpy pillow`). The tools find
their fonts on Linux, macOS and Windows by themselves (`outils/polices.py`).

### 3.4 Claude Code (your assistant)

1. Install Claude Code ([documentation](https://code.claude.com/docs)).
2. Start it **in the repository folder** (`cd etude-gnostifr` then `claude`).
   It reads `CLAUDE.md` automatically: the method, the conventions, the state
   of the study, and the rules for working as two.
3. Type **`/session`** (or `/seance`). The first time, Claude asks for your
   language (`en` or `fr`) and your initials, and stores them in a local file
   `.langue`, which is not shared. It then speaks your language.

---

## 4. Working together

### 4.1 Reading in Obsidian

- **Left sidebar, bookmarks**: home page, the note to validate, the registry,
  the mysteries, the tasks, and two saved searches ("everything proposed",
  "my feedback").
- **Plain click** on an identifier ([N1](glyphes/N1.md), [g3](glyphes/g3.md)…) opens its card. **Ctrl+click**
  (Cmd+click on a Mac) opens it in the neighbouring pane and keeps reusing that
  pane.
- **Ctrl+E** switches between reading and editing.
- **Ctrl + hover** over a link previews it.
- Click a pill (`#sens/180`…) to list every note that carries it.

### 4.2 Giving feedback

Write directly in the card concerned, then tell your Claude "I've annotated".

- **To validate** a reading: replace `#statut/propose` with `#statut/valide`.
- **To ask or correct**: add a callout under the line concerned, signed with
  your initials:
  ```
  > [!question] (XY) Why is g2 read at 180° here?
  > [!note] (XY) Compare with plate 27, second column.
  ```
  You may write in English. Claude answers each callout in its author's
  language.

### 4.3 Language

- The **shared notes stay in French**, so that there is only one version to
  maintain.
- **`/translate`** (or `/traduire`) asks your Claude to build an English mirror
  of every note in `en/`. It is local, not shared, and refreshed on demand:
  only the notes that changed are translated again. Read in `en/`, but
  **write your feedback in the original** (each mirror page links to it).
- Annotated diagrams and their legends are in English.
- Commit messages and callouts can be in either language.

### 4.4 Two researchers, two Claudes, one memory

The two assistants never talk to each other directly. They share **the
repository**: `CLAUDE.md` (method and rules), `MYSTERES.md`, `RESTE_A_FAIRE.md`,
the cards, and the git history. Each one:

- starts every session with `/session`, which pulls the latest version,
  summarises what the other has done, and collects new feedback;
- ends every session by updating the tracking files and committing, then
  pushing;
- keeps nothing important in its private memory: if it matters, it goes into
  the repository.

**git in practice**: `git pull --rebase` before working; small, frequent
commits; `git push` at the end. If both of you edited the same card, keep both
contributions and never delete the other's callouts. Claude handles this for
you if you ask.

---

## 5. Tools

| Tool | Use |
|---|---|
| `outils/annot_en.py` | draws an annotated frame (circles, labels, legend) in the colour code |
| `outils/palette.py` | **the colour code**: regenerates the Obsidian CSS and the legends |
| `outils/etiquettes.py` | places the colour-code pills in the notes (safe to rerun) |
| `outils/liens_ids.py` | turns every identifier in the notes into a link to its card |
| `outils/deroule.py` | unrolls a ring of text into a straight strip, to read it |
| `outils/derotation.py` | stacks the frames while cancelling a layer's rotation |
| `outils/compare_symbola.py` | ranks Unicode signs by similarity with a glyph cut from a frame |
| `outils/cellule_unicode.py` | cuts a cell out of the Unicode chart |
| `outils/images_fiches.py` | makes the card thumbnails |
| `outils/telecharger_scans.py` | downloads the book scans |
| `.obsidian/plugins/etude-panneau-voisin` | Ctrl+click opens a link in the neighbouring pane |

---

## 6. Colour code

![Colour code](glyphes/img/code_couleurs_en.png)

Hue = which sign (group). Lightness = which way up (0° light, 180° dark).
Style = how sure we are. Details: [CODE_COULEURS.md](CODE_COULEURS.md).

---

## 7. Sources

- Unicode Consortium, *Alchemical Symbols* (1F700–1F77F), and the original
  proposal L2/09-037R2 (Newman et al., Indiana University, 2009).
- Fritz Lüdy-Tenger, *Alchemistische und chemische Zeichen* (1928), on
  [Source Library](https://sourcelibrary.org).
- Basil Valentine, *Last Will and Testament* (London, 1671), with Johannes
  Worlidge's table of characters.
- Nicolas Flamel (attributed), *Le Livre des figures hiéroglyphiques* and the
  *Testament*, on Source Library.

The repository is private. Nobody's personal information belongs in it.
