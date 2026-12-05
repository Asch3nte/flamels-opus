# Double vérification des glyphes (2026-12-05)

Chaque glyphe a été recomparé à deux sources :

- **Unicode** 1F700–1F77F, **dans la police Symbola** (`/usr/share/fonts/gdouros-symbola/Symbola.ttf`).
  Le GIF dessine ses glyphes avec ces formes-là. Les dessins de référence du
  tableau Unicode en diffèrent parfois ([P2](../glyphes/P2.md)/g3 = 1F74C, [N2](../glyphes/N2.md) = 1F749).
  Outils : `outils/compare_symbola.py` (classement IoU, 4 rotations + miroir) et
  `outils/cellule_unicode.py`.
- **Lüdy-Tenger 1928**, planches parcourues à l'œil : 8, 15, 16, 20, 21, 24,
  26, 27, 29, 31, 32, 48, 49, 71, 73, 75, 102, 105, 110.

Source complémentaire : la table de Johannes Worlidge reproduite dans le
*Last Will & Testament* de Basile Valentin (Londres, 1671), Source Library,
p. 28 : https://sourcelibrary.org/q/u14FT9Pwk6bQjnz4mu3ppd7qDE. La proposition
Unicode d'origine la cite comme l'une de ses sources.

## Correspondances de forme trouvées (identiques à l'œil dans au moins une source)

Une correspondance de forme ne dit pas ce que l'auteur du GIF a voulu ; elle
dit seulement à quel signe connu le glyphe ressemble.

| Id                                                                   | Unicode (Symbola)         | Livre                                                 |
| -------------------------------------------------------------------- | ------------------------- | ----------------------------------------------------- |
| [A](../glyphes/A.md)                                                 | 1F71B Silver              | Pl. 27 Argentum                                       |
| [B](../glyphes/B.md)                                                 | 1F711 Mercury sublimate   | Pl. 16 (autre dessin, même sens)                      |
| [C](../glyphes/C.md), [N5](../glyphes/N5.md), [N6](../glyphes/N6.md) | 1F735                     | couronne = Regulus (Pl. 75) ; Pl. 8 Antimonii regulus |
| [Z](../glyphes/Z.md)                                                 | 1F743 Borax-2             | Pl. 110 / 73                                          |
| [A1](../glyphes/A1.md) 0°                                            | —                         | Pl. 15 Acetum #source/atteste                         |
| [B1](../glyphes/B1.md) 0°                                            | 1F707 Aqua regia-2        | Pl. 102                                               |
| [N1](../glyphes/N1.md) 0°                                            | 1F72B                     | Pl. 8                                                 |
| [N2](../glyphes/N2.md)                                               | **1F749 Gum**             | Pl. 105 « S+S Gummi arabicum »                        |
| [N3](../glyphes/N3.md)                                               | 1F723                     | Pl. 26 Crocus Veneris                                 |
| [N4](../glyphes/N4.md) 0°                                            | 1F730                     | Pl. 75                                                |
| [P1](../glyphes/P1.md), [g4](../glyphes/g4.md)                       | 1F725                     | Pl. 20 Crocus Veneris, Lapis haematites               |
| [P2](../glyphes/P2.md), [g3](../glyphes/g3.md)                       | 1F74C Calx                | dessins différents (Pl. 31)                           |
| [P3](../glyphes/P3.md), [g2](../glyphes/g2.md)                       | 1F72C (0°) / 1F722 (180°) | ✳ Sal ammoniacum                                      |
| [g1](../glyphes/g1.md)                                               | 1F714 Salt                | Pl. 21                                                |
| [g5](../glyphes/g5.md)                                               | 1F724                     | Pl. 32 « ΦЄ »                                         |
| [g6](../glyphes/g6.md)                                               | 1F719                     | Pl. 71 Sal gemmae                                     |

## Corrigé

- **[N2](../glyphes/N2.md)** : « Stratum super stratum » (1F75C) devient **Gomme / gomme arabique
  (1F749)**. Stratum super stratum s'écrit SSS, avec trois S.
- **[N1](../glyphes/N1.md) à 180°** : a la forme de 1F720 Copper ore **en miroir**, pas la même forme.

## Honnêtement non résolu

- **[C1](../glyphes/C1.md)** : le signe existe bien : sa forme est identique, à l'œil, à
  **1F752 STARRED TRIDENT**. Mais **Unicode n'en donne aucun sens** : la proposition L2/09-037R2
  (Newman et al., 2009) le liste sans annotation. Le livre ne l'a pas en un seul
  signe. Ses deux parties, elles, sont documentées : Є traversé d'un trait =
  Crocus martis (Pl. 32 ; Worlidge 1671) et ✳ = Sal ammoniacum (Pl. 48/49 ;
  Worlidge). La lecture « crocus martis + sel ammoniac » est donc une
  **#source/hypothese de composition**, pas une attestation.
- **[N4](../glyphes/N4.md) à 180°** (dôme à trois lobes) : aucune entrée trouvée.
- **[B1](../glyphes/B1.md) et [C1](../glyphes/C1.md) à 180°** : pas de lecture.
- **[A1](../glyphes/A1.md) à 180°** : forme 1F74B Powder ; le Pulvis du livre a un autre dessin.
- **Pendentifs** : on ne voit que la moitié de chacun. Les candidats ci-dessous
  dépendent de ce qui est caché et restent incertains.

| Id                                                 | Partie visible                       | Candidat                                                    |
| -------------------------------------------------- | ------------------------------------ | ----------------------------------------------------------- |
| [h1](../glyphes/h1.md)                             | cercle à rayons                      | 1F73B Realgar si une croix est cachée                       |
| [h2](../glyphes/h2.md)                             | deux crochets                        | bas de 1F749 Gum (S+S)                                      |
| [h3](../glyphes/h3.md)                             | petit cercle sur tige                | ♁                                                           |
| [h4](../glyphes/h4.md), [h7](../glyphes/h7.md)     | ◡                                    | 1F75F Precipitate (à 180° : 1F75E Sublimation, règle p. 44) |
| [h5](../glyphes/h5.md), [h6](../glyphes/h6.md)     | croix sur longue tige                | ♀ au cercle caché, plutôt que + vinaigre                    |
| [h8](../glyphes/h8.md)                             | ♀                                    | cuivre / ♁                                                  |
| [h9](../glyphes/h9.md)                             | demi-cercle barré                    | ⦶ nitre, ⊕, ou vitriol 1F716–17                             |
| [h10](../glyphes/h10.md)                           | V                                    | ▽ eau, si le trait du cercle le ferme                       |
| [h11](../glyphes/h11.md), [h12](../glyphes/h12.md) | bas de cercle à trois petits cercles | 1F71B Silver (ou 1F763 Purify)                              |
