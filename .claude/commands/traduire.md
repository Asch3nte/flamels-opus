---
description: Mettre à jour le miroir anglais des notes dans en/ / update the English mirror
---
Tient à jour le miroir anglais `en/` (local, ignoré par git) des notes de l'étude. Le chercheur anglophone lit **et écrit** dans ce miroir ; c'est toi qui reportes ses écrits dans les originaux français, qui seuls sont partagés. Argument éventuel : $ARGUMENTS (`tout` / `all` = tout retraduire).

1. **État** : `python3 outils/miroir.py etat`. Il liste :
   - `ECRIT_PAR_LE_LECTEUR` : pages du miroir que le chercheur a modifiées, avec le diff par rapport à la version générée ;
   - `A_TRADUIRE` : originaux nouveaux ou modifiés depuis leur dernière traduction ;
   - `ORPHELINS` : pages du miroir dont l'original a disparu.
2. **Reporter d'abord ce que le chercheur a écrit** (sinon la retraduction l'effacerait). Pour chaque ajout du diff, mets-le à la même place dans l'original français :
   - encadrés `> [!question]`, `> [!note]`… : recopiés **tels quels, en anglais**, signés de ses initiales (`.langue`) s'ils ne le sont pas ;
   - dans un encadré `[!correction]`, remplace l'extrait « … » par le début du passage français correspondant (texte affiché, sans les étiquettes #…), pour que le passage s'affiche en orange dans l'original ;
   - `#statut/propose` → `#statut/valide` et autres changements d'étiquettes : appliqués dans l'original ;
   - toute autre modification du texte traduit : ne la traduis pas en douce dans l'original ; reporte-la comme encadré `> [!note] (XY)` en anglais, sous le passage concerné, pour que les deux chercheurs la voient.
   Montre au chercheur ce que tu as reporté. Ces originaux modifiés passent dans `A_TRADUIRE`.
3. **Traduire** chaque fichier de `A_TRADUIRE` (tous si `tout` / `all`) vers `en/<même chemin>` :
   - liens entre notes gardés tels quels (ils restent valides dans le miroir) ; liens d'images et liens vers `images/`, `outils/`, `sources/` : préfixe relatif vers l'original (`../` par niveau de dossier, plus un pour `en/`) ;
   - ne traduis pas : identifiants (N1, g3…), codes Unicode et leurs noms anglais, latin des inscriptions, étiquettes `#sens/…` `#statut/…` `#mvt/…` `#source/…`, noms de planches (Pl. 27 « Argentum ») ; garde les balises `<span class="corrige" …>` (traduis seulement leur contenu) et, dans les encadrés `[!correction]`, remplace l'extrait « … » par le **début du passage visé tel qu'il est dans la page anglaise** (texte affiché, sans les étiquettes #…) : c'est lui qui permet au module de colorer ce passage en orange ;
   - traduction fidèle et sobre, sans rien ajouter ni retirer ; garder la même prudence que l'original (hypothesis / attested / correspondence ; « à l'œil » = « by eye ») ;
   - en tête : `> [!info] English mirror of the [French original](<chemin relatif>). You can write here (questions, notes, validations): your Claude carries it into the original at the next /session.`
   Puis `python3 outils/miroir.py enregistre <chemins traduits>`.
4. **Orphelins** : supprime-les (après avoir reporté ce qu'ils contiendraient d'écrit par le chercheur).
5. Indique en une ligne combien de fichiers ont été reportés, traduits, supprimés. Puis, s'il y a eu des reports dans les originaux : commit + push (règles de CLAUDE.md).
