---
description: Ouvrir une séance de travail sur l'étude (synchroniser, lire l'état, relever les retours) / start a study session
---
Ouvre une séance de travail sur l'étude « Flamel's Opus », en suivant CLAUDE.md, section « Deux chercheurs, deux Claude ». Ne pose pas de question sans nécessité : le chercheur doit pouvoir lancer `/session` et lire.

1. **Langue** : lis `.langue` à la racine (`langue=fr|en`, `initiales=XY`). S'il n'existe pas, crée-le **sans poser de question** :
   - langue : `fr` si la langue du système commence par `fr` (`echo $LANG`, `locale`), sinon `en` ;
   - initiales : celles de `git config user.name` (premières lettres des deux premiers mots, en majuscules) ; à défaut, `XX`.
   Annonce en une ligne ce que tu as choisi et comment le changer (« dis-moi si tu préfères l'autre langue ou d'autres initiales »). Ce fichier est local (ignoré par git). Parle ensuite au chercheur dans sa langue.
2. **Synchronise, sans poser de question** (la séance peut avoir été lancée par le bouton ✦ d'Obsidian) :
   - changements locaux non commités = retours du chercheur : `git add -A` puis commit « Retours (XY) » ;
   - `git pull --rebase` ; en cas de conflit, **fusionne en gardant les deux apports** (les deux encadrés, les deux versions d'une ligne si elles diffèrent, l'une sous l'autre avec un encadré `[!question]` qui signale l'écart), `git rebase --continue`, et dis au chercheur ce que tu as fusionné ;
   - ne jamais `--force`, ne jamais jeter un commit de l'autre.
3. **Ce que l'autre a fait** : `git log --since="<date du dernier commit de ce chercheur>" --stat` (ou les 15 derniers commits), et résume-le en quelques lignes.
4. Lis CLAUDE.md, MYSTERES.md et RESTE_A_FAIRE.md (pas les archives).
5. **Si le chercheur est en anglais**, tiens le miroir `en/` à jour, sans qu'il ait à le demander : applique `.claude/commands/traduire.md` (étapes 1 à 4). La première fois, tout est à traduire : préviens-le que cela prend quelques minutes.
6. **Relève les retours** : `grep -rn "\[!question\]\|\[!note\]\|\[!correction\]" --include=*.md . --exclude-dir=en` et les statuts passés à `#statut/valide` depuis la dernière séance (`git log -p`).
6 bis. **Traite chaque retour** selon CLAUDE.md (« Traiter une correction ») : applique, marque le nouveau texte en vert, réponds sous l'encadré ; une question reçoit une réponse `[!reponse]`. Puis `python3 outils/liens_ids.py <fichiers>` et `python3 outils/etiquettes.py`, commit et push.
6 ter. **Pousse** : `git pull --rebase` puis `git push` (l'autre côté récupérera tout au prochain lancement d'Obsidian ou au bouton ⟳).
7. Termine par un état court : ce qui a changé, les retours à traiter, la prochaine étape proposée. Pour un chercheur anglophone, rappelle qu'Obsidian ouvre directement les pages en anglais (redémarrer Obsidian si le miroir vient d'être créé).
