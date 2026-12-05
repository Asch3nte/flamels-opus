# Flamel's Opus

**A collaborative study of an animated circle of alchemical signs
(`flamels-opus.gif`): its glyphs, their orientations and movements, its Latin
inscriptions, and whether they encode anything, such as alchemical
"formulas" related to the tradition attributed to Nicolas Flamel.**

*Version française : [LISEZMOI.md](LISEZMOI.md).*

<p align="center"><img src="images/icone/flamels-opus_512.png" width="360" alt="The circle, frame 00"></p>

---

## 1. The project

The object of study is a 75-frame animated GIF (1024 × 1024, about 4.5 s per
loop). Its author and origin are unknown, and they are not the subject: the
image, and its Latin in particular, were probably generated automatically.

What can be observed in it:

- three medallions that move towards the centre along spiral paths;
- two layers of signs turning in opposite directions (measured at 4.8° per
  frame, see `outils/derotation.py`);
- small satellites that turn on themselves;
- eight inscriptions in Latin, which is often ungrammatical, and in which the
  name *Flamel* appears.

**The exercise.** We treat the image as a draw: whatever chance, or "the
Universe" through its randomness, has put together here. The question is not
what an author meant, but **what this draw happens to say that is worth
comparing** with alchemical, gnostic and hermetic formulas and figures: which
signs meet, in which order, in which orientation, next to which words.

This requires discernment. In a figure with dozens of signs and hundreds of
words, some echoes are bound to appear by chance; a resonance is only worth
noting with its strength stated (how specific it is, how many sources share
it). Nothing in these pages should be read as a conclusion.

### Approach

1. **Identification**: propose, for each sign, the closest correspondence in
   two references: the Unicode *Alchemical Symbols* block (1F700–1F77F) and
   Fritz Lüdy-Tenger, *Alchemistische und chemische Zeichen* (1928; 128 plates,
   3,695 signs). The GIF's signs look identical to the Unicode characters as
   drawn by the Symbola font; this suggests, without proving it, that they were
   typed as characters.
2. **Configuration**: in some alchemical notations a sign turned over reads
   differently. Whether orientation matters here is not known; it is **kept
   as a line of study** until it has been shown to lead nowhere when compared
   with the texts. Each frame is therefore read as it is, upright (0°) and
   turned over (180°). The orientation convention (up = towards the centre;
   0° = as seen at the bottom, position [N4](glyphes/N4.md)) is **our
   choice**, not something the image states.
3. **Interpretation**: look for possible sequences ("formulas") along the
   spokes and where the two layers cross, and compare them with the texts
   attributed to Flamel and with the antimony tradition (Basil Valentine).

### Three levels of confidence

| Level | What it means | Example |
|---|---|---|
| **Observed / measured** | seen in the frames, or measured with a stated method | the two layers turn at 4.8° per frame |
| **Correspondence** | a form matches a sign in a reference (by eye, and by a similarity score) | node [P1](glyphes/P1.md) has the same form as Unicode 1F725 and Lüdy-Tenger plate 20 |
| **Hypothesis** | an interpretation, however plausible | [P1](glyphes/P1.md), read as "copper antimoniate", echoes formula X |

A correspondence of form says that a sign *looks like* a known sign; what
the draw "says" is then built by us, by comparison.
The notes keep the three levels apart, in words and in colour
([CODE_COULEURS.md](CODE_COULEURS.md)).

### What we do not know

The open questions are listed in [MYSTERES.md](MYSTERES.md). Among them:

- whether the orientation of the signs yields readings that make sense
  against the alchemical texts (kept open, not excluded);
- what some signs are: half-hidden pendants, a starred trident with no
  attested meaning, readings that only exist upright;
- which of the echoes we find (sign sequences, sign–word pairs) are strong
  enough to be worth comparing with known formulas, and which are the
  ordinary effect of chance.

### Rules of the study

- **Nothing is invented.** Every reading states its source and its level of
  confidence. Doubt is written down, not smoothed over.
- **No question goes unrecorded.** Whatever is unresolved, odd or still to be
  decided goes into [MYSTERES.md](MYSTERES.md), with what is known, what is
  missing, and the next lead.
- **The repository is the shared memory.** Two researchers and two Claude
  assistants work on it; nothing that matters lives anywhere else.

### Where things stand

- 35 signs and 8 inscriptions have a card. Identifications are **proposed**;
  only two readings have been validated by the researchers so far (the 0°
  reading of [N1](glyphes/N1.md), and [P2](glyphes/P2.md) as *Calx*).
- The inscriptions (rings [R1](glyphes/R1.md)–[R3](glyphes/R3.md), bands
  [T1](glyphes/T1.md)–[T2](glyphes/T2.md), medallions [A](glyphes/A.md),
  [B](glyphes/B.md), [C](glyphes/C.md)) are transcribed (checked on several
  frames), translated word for word, and given a tentative meaning.
- Frame 00 has a proposed reading in its own configuration
  ([notes/frame00_lecture.md](notes/frame00_lecture.md)), awaiting validation.
- Every sign has been checked a second time against both references
  ([notes/verification_2026-12-05.md](notes/verification_2026-12-05.md)).
- Open questions: [MYSTERES.md](MYSTERES.md). Tasks: [RESTE_A_FAIRE.md](RESTE_A_FAIRE.md).

---

## 2. Map of the repository

| Path | Content |
|---|---|
| `ACCUEIL.md` | home page (opened by Obsidian) |
| `REGISTRE_GLYPHES.md` | **index**: one line per sign (proposed correspondence, status), a link to its card |
| `glyphes/<id>.md` | **one card per sign**: thumbnails, readings by orientation, frames, feedback |
| `MYSTERES.md` | every open question, oddity or point still to be decided |
| `RESTE_A_FAIRE.md` | open tasks (finished ones go to `*.archive.md`) |
| `CODE_COULEURS.md` | the colour code, for the notes and the diagrams |
| `notes/` | frame readings, verification, interpretation |
| `images/` | the GIF, its 75 frames, the annotated diagrams |
| `sources/` | the second researcher's notes, Unicode names; book scans (downloaded, not in git) |
| `outils/` | Python tools (see §5) |
| `CLAUDE.md` | method and rules, read by every Claude session |
| `.claude/commands/` | the shared Claude commands (`/seance`, `/traduire`…) |
| `.obsidian/` | the shared Obsidian setup (theme, colours, bookmarks, plugin) |

File and folder names are in English. The **content** of the shared notes
is written in French, the working language of the study; the annotated
diagrams are in English.

For an English-speaking reader, Claude translates every note into English, in
a local folder `en/` that is not shared. The translation is made at the first
`/session` (§3.4) and kept up to date at each later one; from then on, Obsidian
opens the English version of any note automatically (§4.3). Until that first
session, the notes show in French.

---

## 3. Installation

### 3.1 Access and copy

1. The repository is **public**: anyone can read and copy it. To **contribute**
   (send your feedback with ⟳ Sync or a Claude session), you need write
   access: the owner adds you as a collaborator on GitHub (*Settings →
   Collaborators*); accept the invitation.
2. Install **git**, then copy the repository:
   ```bash
   git clone https://github.com/Asch3nte/flamels-opus.git
   cd flamels-opus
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
2. **Open the study**: *Open folder as vault* → choose the `flamels-opus`
   folder. The theme, the colour code, the bookmarks and the home page load by
   themselves.
3. **Turn on the study plugin** (once): *Settings → Community plugins → Turn on
   community plugins*, then check that **"Flamel's Opus : panneau voisin et
   langue"** is enabled. Obsidian blocks third-party plugins until you do this;
   this one is a few lines of code written for the study and stored in
   `.obsidian/plugins/`.
4. **Check the styles**: *Settings → Appearance → CSS snippets*: `etude` and
   `couleurs` must be on.
5. **Language**: nothing to do. If Obsidian is in English, the colour-code
   labels are in English, and every note opens in its English version once
   Claude has created it (§3.4).
6. **Font**: install **Symbola**, which has every alchemical sign. Linux:
   `sudo apt install fonts-symbola` or `sudo dnf install gdouros-symbola-fonts`.
   macOS / Windows: install `Symbola.ttf`. Without it, some signs show as empty
   boxes.

### 3.3 Python tools (optional)

Python 3 is needed for the English translation (standard library only). The
image tools also need `numpy` and `pillow` (`pip install numpy pillow`); they
find their fonts on Linux, macOS and Windows by themselves
(`outils/polices.py`).

### 3.4 Claude Code (your assistant)

1. Install Claude Code ([documentation](https://code.claude.com/docs)).
2. Start it **in the repository folder** (`cd flamels-opus` then `claude`).
   It reads `CLAUDE.md` automatically: the method, the conventions, the state
   of the study, and the rules shared by both assistants.
3. Type **`/session`** (or `/seance`). The first time, Claude sets your
   language from your system (English unless it is French) and your initials
   from your git name, stores them in a local file `.langue` (not shared), and
   tells you how to change them. It then translates every note into English
   (a few minutes, once; afterwards only what changed).
4. (Re)start Obsidian: the notes now open in English.

**In short, for an English-speaking reader**: clone, install Obsidian and
Claude Code, run `/session` once, open Obsidian. Everything is in English.

---

## 4. Organisation of the work

### 4.1 Navigation in Obsidian

- Bookmarks (left sidebar): home page, presentation, colour code, the note
  awaiting validation, the registry, the open questions, the tasks, and two
  saved searches (proposed readings; researchers' feedback).
- A click on an identifier ([N1](glyphes/N1.md), [g3](glyphes/g3.md)…) opens
  its card; Ctrl+click (Cmd+click on macOS) opens it in the neighbouring pane,
  which is then reused.
- Ctrl+E switches between reading and editing; Ctrl + hover previews a link.
- A click on a pill (`#sens/180`, `#statut/propose`…) lists the notes that
  carry it.

### 4.2 Feedback conventions

Feedback is written in the card or note concerned, with the study plugin's
buttons:

- **On every line** (paragraph, list item, table row), at its end: **✓**
  accepts the line (a *proposed* status becomes *validated*, green corrected
  text is accepted, otherwise a *validated* pill is added to the line);
  **✎** opens a short form (correction, question or note) about that line.
  The buttons are faint and light up when the pointer is over the line
  (reading view).
- **In the note's header** (top right): **✓ Accept card** and **✎ Comment
  card** do the same for the whole card, or for the selected passage.
- A correction is saved as a callout signed with your initials, under the
  line, and the line turns **orange** until it is handled. At the next
  `/session`, Claude applies it: the new text shows in **green**, with
  Claude's answer under your callout. **✓** on that line accepts it; the
  exchange stays in the card as a record. Details:
  [CODE_COULEURS.md](CODE_COULEURS.md).

The same can be typed by hand (Ctrl+E for editing):
  ```
  > [!question] (XY) Why is g2 read at 180° here?
  > [!note] (XY) Compare with plate 27, second column.
  ```
- Each assistant answers under the callout, in the language of its author,
  and records anything unresolved in [MYSTERES.md](MYSTERES.md).

### 4.3 Languages

- The shared notes are kept in French, so that a single version exists.
- For an English-speaking researcher, Claude keeps a translation of every
  note in a local folder `en/` (not shared), updated at each `/session`
  (or on demand with `/translate`). Obsidian opens the English version of
  any note automatically; the link at the top of each page, or the command
  *Original / English mirror* (Ctrl+P), shows the French original.
- Questions, notes and validations can be written directly in the English
  pages: at the next `/session`, Claude carries them into the French
  originals (callouts as written, in English) and shares them.
- Annotated diagrams and their legends are in English.
- Commit messages and callouts may be in either language.

### 4.4 Sync and sessions

Two buttons in Obsidian's left bar (and in the command palette, Ctrl+P):

- **⟳ Sync** (no Claude needed): saves your feedback in a commit, fetches the
  other side's work, merges it and sends yours. Obsidian also fetches
  automatically at start-up. The status bar (bottom) shows the state; a
  click on it syncs too. If you both changed the same lines, nothing is
  lost: Sync stops and asks for a session.
- **✦ Session**: opens a terminal on `claude /session` (= `/seance`). Claude
  syncs, merges conflicts by keeping both contributions, handles the
  feedback, updates the English mirror, and shares the result.

On Linux with Obsidian installed through flatpak, run
`outils/installer_seance.sh` once so that the ✦ button can open the terminal.

### 4.5 Shared memory

The two assistants do not communicate directly; they share the repository
(`CLAUDE.md`, the cards, `MYSTERES.md`, `RESTE_A_FAIRE.md`, the git history).
The rules they follow are in `CLAUDE.md`:

- each session opens with `/session` (or `/seance`): latest version pulled,
  summary of the other side's changes since the last session, new feedback
  collected;
- each session closes with the tracking files updated, a commit and a push;
- decisions and findings are written into the repository, never kept only in
  an assistant's private memory;
- when both researchers edited the same note, both contributions are kept and
  no callout is deleted; disagreements are recorded, not settled unilaterally.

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
| `outils/miroir.py` | bookkeeping of the English mirror (what to translate, what the reader wrote) |
| `outils/icone.py` | the project icon: frame 00, completed and centred (method in the file) |
| `.obsidian/plugins/etude-panneau-voisin` | Ctrl+click opens a link in the neighbouring pane |

---

## 6. Colour code

<p align="center"><img src="glyphes/img/code_couleurs_en.png" alt="Colour code"></p>

Hue = which sign (group). Lightness = which way up (0° light, 180° dark).
Style = level of confidence. Details: [CODE_COULEURS.md](CODE_COULEURS.md).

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

The repository is public. Nobody's personal information belongs in it:
researchers are named by their initials only.
