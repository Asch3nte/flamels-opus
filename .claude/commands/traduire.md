---
description: Régénérer le miroir anglais des notes dans en/ / regenerate the English mirror
---
Régénère le miroir anglais `en/` (local, ignoré par git) des notes de l'étude.

- Fichiers à traduire : tous les `.md` de la racine, de `glyphes/` et de `notes/` (pas `sources/`, pas les `*.archive.md`, pas `CLAUDE.md`, pas `README.md` / `LISEZMOI.md`). Ne retraduis que ceux dont la version française est plus récente que la traduction (compare les dates de modification), sauf si l'argument `tout` / `all` est donné : $ARGUMENTS
- Même arborescence : `glyphes/N1.md` → `en/glyphes/N1.md`. Garde les liens entre notes tels quels (ils restent valides dans le miroir). Les liens d'images et les liens vers `images/`, `outils/`, `sources/` doivent pointer vers les originaux : ajoute le bon préfixe relatif (`../` par niveau de dossier, plus un pour `en/`).
- Ne traduis pas : les identifiants (N1, g3…), les codes Unicode et leurs noms anglais, le latin des inscriptions (garde-le, la traduction est déjà dans la note), les étiquettes `#sens/…`, `#statut/…`, `#mvt/…`, `#source/…`, les noms de planches (Pl. 27 « Argentum »).
- Traduction fidèle et sobre, sans rien ajouter ni retirer ; garde « hypothèse » et « attesté » distincts (hypothesis / attested).
- En tête de chaque fichier traduit, ajoute : `> [!info] English mirror of [the French original](<chemin relatif>) — generated, do not edit here. Write your feedback in the original.`
- À la fin, indique combien de fichiers ont été traduits.
