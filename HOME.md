# Flamel's Opus — le cercle alchimique `flamels-opus.gif`

*Présentation et installation : [LISEZMOI](README.fr.md) · English: [README](README.md)*

![](images/flamels-opus.gif)

## Où aller

- **[Registre des glyphes](GLYPH_REGISTRY.md)** : le décodage, avec un lien vers chaque fiche.
- **[Lecture de la frame 00](notes/frame00_reading.md)** : lecture proposée de chaque glyphe dans son orientation à cette frame, les rayons alignés, la comparaison avec le second chercheur.
- **Textes latins** : [T1](glyphs/T1.md) · [T2](glyphs/T2.md) · [R1](glyphs/R1.md) · [R2](glyphs/R2.md) · [R3](glyphs/R3.md) · médaillons [A](glyphs/A.md) [B](glyphs/B.md) [C](glyphs/C.md)
- **[Mystères](MYSTERIES.md)** : tout ce qui n'est pas résolu ([C1](glyphs/C1.md), signes retournés, pendentifs…).
- **[Double vérification du 2026-12-05](notes/verification_2026-12-05.md)** : à relire et valider.
- **[Code couleur](COLOUR_CODE.md)** : teinte = groupe, luminosité = sens (0° clair, 180° sombre), style = certitude.
- **[Reste à faire](TODO.md)** : ce qui est ouvert ou en attente de validation.
- **[Pistes de lecture globale](notes/overall-reading.md)** : les hypothèses de « formules ».
- **[Notes du second chercheur](sources/second-researcher_frame1.md)**

## Images

- [Frame 00 annotée](images/frames/annotations/annot_frame_00_EN.png)
- [Couche horaire superposée](images/frames/annotations/cw_layer_stack.png) (g, h, texte intérieur)
- [Couche antihoraire superposée](images/frames/annotations/ccw_layer_stack.png) (N, P)

## Comment me faire un retour

Écris directement dans une fiche ou dans le registre, signe tes encadrés de tes initiales, puis dis à Claude « j'ai annoté ».

- Pour valider une lecture : remplace `#statut/propose` par `#statut/valide`.
- Pour poser une question ou corriger, ajoute un encadré sous la ligne concernée :

```
> [!question] (XY) g2 : pourquoi le sens 180° ?
> [!note] (XY) N3 : à comparer avec la planche 27
```

Claude cherche tous les encadrés `[!question]` et `[!note]`, y répond, met les
fichiers à jour et enregistre la séance dans git.
