---
description: Ouvrir une séance de travail sur l'étude (synchroniser, lire l'état, relever les retours) / start a study session
---
Ouvre une séance de travail sur l'étude « Flamel's Opus », en suivant CLAUDE.md, section « Deux chercheurs, deux Claude ».

1. Langue : lis le fichier `.langue` à la racine (`fr` ou `en`). S'il n'existe pas, demande au chercheur sa langue et ses initiales, puis crée-le (deux lignes : `langue=fr|en`, `initiales=XX`). Ce fichier est local et ignoré par git. Parle ensuite au chercheur dans sa langue.
2. Synchronise : `git status` ; s'il y a des changements locaux non commités, montre-les et demande quoi en faire. Puis `git pull --rebase`.
3. Ce que l'autre a fait : `git log --since="<date du dernier commit de ce chercheur>" --stat` (ou les 15 derniers commits), et résume-le en quelques lignes.
4. Lis CLAUDE.md, MYSTERES.md et RESTE_A_FAIRE.md (pas les archives).
5. Relève les retours : `grep -rn "\[!question\]\|\[!note\]" --include=*.md .` et les statuts passés à `#statut/valide` depuis la dernière séance (`git log -p`).
6. Si le chercheur est en anglais : vérifie que le miroir `en/` est à jour (sinon propose `/traduire`).
7. Termine par un état court : ce qui a changé, les retours à traiter, la prochaine étape proposée.
