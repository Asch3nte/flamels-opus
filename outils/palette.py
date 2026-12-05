"""CODE COULEUR DE L'ÉTUDE — source unique (FR / EN).

Trois dimensions, trois façons de colorer, qui ne se mélangent jamais :

1. GROUPE (identité du glyphe)  -> la TEINTE.
   Reprise des annotations des frames. Notes : fond coloré de l'identifiant
   (lien vers la fiche). Schémas : cercle et cadre de l'étiquette.
2. SENS (orientation dans la frame) -> la LUMINOSITÉ, du blanc au noir.
   0° = clair, 180° = sombre (« retourné » = couleurs retournées) ; les états
   intermédiaires sont des gris dérivés des deux pôles. Notes : pastille
   #sens/... ; schémas : fond du cadre de l'étiquette.
3. STATUT et FIABILITÉ -> le STYLE (plein, contour, pointillé).
   Notes : pastilles #statut/..., #source/..., encadrés [!hypothese] / [!atteste].

Les libellés des pastilles suivent la langue de l'interface d'Obsidian
(anglais par défaut, français si Obsidian est en français).

Usage : python3 outils/palette.py
  -> .obsidian/snippets/couleurs.css, glyphes/img/code_couleurs.png (FR)
     et glyphes/img/code_couleurs_en.png (EN)
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

L = lambda fr, en: {'fr': fr, 'en': en}

# --- 1. GROUPES : teinte (RVB), nom, identifiants -----------------------------
GROUPES = {
    'M': ((255, 196, 40),  L('Médaillons', 'Medallions'),              ['A', 'B', 'C']),
    'S': ((255, 120, 40),  L('Satellites', 'Satellites'),              ['A1', 'B1', 'C1', 'B2']),
    'R': ((70, 200, 255),  L('Grands cercles de texte', 'Text rings'), ['R1', 'R2', 'R3']),
    'T': ((150, 150, 255), L('Bandes de texte', 'Text bands'),         ['T1', 'T2']),
    'N': ((90, 230, 110),  L('Nœuds du disque', 'Disc nodes'),         ['N1', 'N2', 'N3', 'N4', 'N5', 'N6']),
    'P': ((255, 70, 90),   L('Nœuds gris', 'Grey nodes'),              ['P1', 'P2', 'P3']),
    'Z': ((200, 140, 255), L('Centre', 'Centre'),                      ['Z']),
    'D': ((160, 160, 160), L('Disque', 'Disc'),                        ['D']),
    'g': ((255, 150, 220), L('Glyphes volants', 'Flying glyphs'),      [f'g{i}' for i in range(1, 7)]),
    'h': ((140, 235, 235), L('Pendentifs', 'Pendants'),                [f'h{i}' for i in range(1, 13)]),
}
COULEUR = {k: v[0] for k, v in GROUPES.items()}
GROUPE_DE = {i: k for k, v in GROUPES.items() for i in v[2]}

# --- 2. SENS : luminosité ------------------------------------------------------
# clé : (libellé, fond RVB ou None, texte RVB ou None, explication)
SENS = {
    '0':         (L('▲ 0°', '▲ 0°'),         (242, 242, 242), (17, 17, 17),
                  L("exactement à l'endroit : lecture 0°", "exactly upright: 0° reading")),
    'proche0':   (L('▲ ≈0°', '▲ ≈0°'),       (190, 190, 190), (17, 17, 17),
                  L("intermédiaire, plus proche de 0° : les deux lectures, la 0° l'emporte",
                    "in between, closer to 0°: both readings, 0° prevails")),
    'inter':     (L('◆ inter.', '◆ between'), (128, 128, 128), (255, 255, 255),
                  L("intermédiaire (≈60°/120°) : les deux lectures sont données",
                    "in between (≈60°/120°): both readings are given")),
    'cote':      (L('◀▶ 90°', '◀▶ 90°'),     None, (255, 255, 255),
                  L("de côté (90° ou 270°) : ni l'une ni l'autre", "sideways (90° or 270°): neither reading")),
    'proche180': (L('▼ ≈180°', '▼ ≈180°'),   (70, 70, 70), (255, 255, 255),
                  L("intermédiaire ou presque retourné, plus proche de 180°", "in between or almost turned over, closer to 180°")),
    '180':       (L('▼ 180°', '▼ 180°'),     (12, 12, 12), (255, 255, 255),
                  L("exactement retourné : lecture 180°", "exactly turned over: 180° reading")),
    'sym':       (L('◇ sym.', '◇ sym.'),     None, None,
                  L("symétrique : même lecture dans tous les sens", "symmetric: same reading in every position")),
}
# Pour les schémas : clé de sens -> (fond, texte)
SENS_SCHEMA = {k: (v[1], v[2]) for k, v in SENS.items()}

# --- 3. STATUT, FIABILITÉ, MOUVEMENT --------------------------------------------
STATUT = {
    'valide':    (L('✓ validé', '✓ validated'),   (46, 160, 67),  'fill',    L("confirmé par les chercheurs", "confirmed by the researchers")),
    'propose':   (L('? proposé', '? proposed'),   (230, 170, 40), 'outline', L("lecture proposée, à valider", "proposed reading, to be validated")),
    'incertain': (L('≈ incertain', '≈ uncertain'), (150, 150, 150), 'dotted', L("lecture partielle (glyphe caché…)", "partial reading (hidden glyph…)")),
    'a-etudier': (L('… à étudier', '… to study'),  (150, 150, 150), 'dashed', L("pas encore étudié", "not studied yet")),
}
SOURCE = {
    'atteste':   (L('📖 attesté', '📖 attested'),   (80, 170, 255),  'fill',   L("forme ou sens trouvé tel quel dans une source", "form or meaning found as such in a source")),
    'hypothese': (L('✧ hypothèse', '✧ hypothesis'), (180, 130, 255), 'dashed', L("interprétation, non attestée", "interpretation, not attested")),
}
# --- 5. CORRECTIONS (texte) ------------------------------------------------------
# Le cycle d'une correction : un chercheur la demande (bouton ✎ du module) →
# le passage visé s'affiche en orange tant qu'elle n'est pas traitée → Claude
# l'applique, entoure le nouveau texte de <span class="corrige">…</span> (vert)
# et répond sous l'encadré → le chercheur accepte (bouton ✓) : le vert disparaît.
REVISION = {
    'a-corriger': (L('✎ à corriger', '✎ to correct'), (240, 120, 60), 'outline',
                   L("correction demandée, pas encore traitée (texte orange)", "correction requested, not handled yet (orange text)")),
    'corrige':    (L('✔ corrigé', '✔ corrected'), (70, 200, 140), 'fill',
                   L("texte corrigé, à accepter par le chercheur (texte vert)", "corrected text, to be accepted by the researcher (green text)")),
}
MVT = {
    'fixe': (L('■ fixe', '■ fixed'),     L("ne bouge pas à l'écran", "does not move on screen")),
    'ccw':  (L('↺ CCW', '↺ CCW'),        L("couche antihoraire (N, P, cercles R)", "counter-clockwise layer (N, P, R rings)")),
    'cw':   (L('↻ CW', '↻ CW'),          L("couche horaire (g, h, bande T2)", "clockwise layer (g, h, T2 band)")),
    'spin': (L('⟳ tourne', '⟳ spins'),   L("tourne sur lui-même (satellites)", "spins on itself (satellites)")),
}


def rgb(c, a=None):
    return f'rgb({c[0]},{c[1]},{c[2]})' if a is None else f'rgba({c[0]},{c[1]},{c[2]},{a})'


def css():
    out = ["/* GÉNÉRÉ par outils/palette.py — ne pas éditer à la main. / GENERATED, do not edit. */",
           "/* 1. Groupes / groups : fond coloré des identifiants */"]
    for k, (c, nom, ids) in GROUPES.items():
        sel = ',\n'.join(f'.markdown-rendered a.internal-link[data-href$="/{i}.md"],'
                         f' .markdown-rendered a.internal-link[data-href="{i}.md"]' for i in ids)
        out.append(f"/* {nom['fr']} / {nom['en']} */\n{sel} {{\n  background: {rgb(c, .88)}; color: #111 !important;"
                   f" border-radius: 4px; padding: 0 5px; font-weight: 700; text-decoration: none;\n}}")
    base = ("font-size: 0 !important; padding: 0 !important; background: none !important;"
            " border: none !important; text-decoration: none !important;")
    pill = ("font-size: .8rem; font-weight: 700; padding: 1px 8px; border-radius: 10px;"
            " display: inline-block; white-space: nowrap; line-height: 1.5;")

    def tag(t, lib, fond, texte, bord, extra=''):
        s = f'.markdown-rendered a.tag[href="#{t}"]'
        # éditeur (aperçu en direct) : Obsidian donne la classe cm-tag-<étiquette
        # sans caractères spéciaux> ; on colore sans masquer le texte, qui reste
        # modifiable.
        cm = '.cm-hashtag.cm-tag-' + re.sub(r'[^_a-zA-Z0-9\-]', '', t)
        return (f'{s} {{ {base} }}\n'
                f'{s}::after {{ content: "{lib["en"]}"; {pill} background: {fond}; color: {texte}; border: {bord}; {extra}}}\n'
                f'html[lang="fr"] {s}::after {{ content: "{lib["fr"]}"; }}\n'
                f'{cm} {{ background: {fond} !important; color: {texte} !important; {extra}}}')
    out.append("/* 2. Sens / orientation : luminosité */")
    for k, (lib, f, t, _) in SENS.items():
        if k == 'cote':
            out.append(tag(f'sens/{k}', lib, 'linear-gradient(90deg, #f2f2f2 0 50%, #0c0c0c 50% 100%)', '#fff',
                           '1px solid #888', 'text-shadow: 0 0 2px #000, 0 0 2px #000; '))
        elif k == 'sym':
            out.append(tag(f'sens/{k}', lib, 'transparent', 'var(--text-normal)', '1px dashed var(--text-muted)'))
        else:
            out.append(tag(f'sens/{k}', lib, rgb(f), rgb(t), '1px solid rgb(120,120,120)'))
    out.append("/* 3. Statut et fiabilité / status and reliability : style */")
    for grp, d in (('statut', STATUT), ('source', SOURCE)):
        for k, (lib, c, style, _) in d.items():
            if style == 'fill':
                out.append(tag(f'{grp}/{k}', lib, rgb(c), '#fff', f'1px solid {rgb(c)}'))
            else:
                out.append(tag(f'{grp}/{k}', lib, rgb(c, .15), rgb(c),
                               f'1.5px {"solid" if style == "outline" else style} {rgb(c)}'))
    out.append("/* 4. Mouvement / motion */")
    for k, (lib, _) in MVT.items():
        out.append(tag(f'mvt/{k}', lib, 'var(--background-modifier-hover)', 'var(--text-normal)',
                       '1px solid var(--background-modifier-border)'))
    out.append("/* Encadrés / callouts */\n"
               f'.callout[data-callout="hypothese"] {{ --callout-color: {",".join(map(str, SOURCE["hypothese"][1]))}; --callout-icon: lucide-sparkles; border: 1px dashed rgb(var(--callout-color)); }}\n'
               f'.callout[data-callout="atteste"] {{ --callout-color: {",".join(map(str, SOURCE["atteste"][1]))}; --callout-icon: lucide-book-open-check; }}\n'
               f'.callout[data-callout="correction"] {{ --callout-color: {",".join(map(str, REVISION["a-corriger"][1]))}; --callout-icon: lucide-pencil; }}\n'
               f'.callout[data-callout="corrige"] {{ --callout-color: {",".join(map(str, REVISION["corrige"][1]))}; --callout-icon: lucide-check-check; }}')
    out.append("/* 5. Corrections : couleur du texte */")
    ac, co = REVISION['a-corriger'][1], REVISION['corrige'][1]
    out.append(f'.markdown-rendered .fo-a-corriger, .markdown-rendered .fo-a-corriger * {{ color: {rgb(ac)} !important; }}\n'
               f'.markdown-rendered .fo-a-corriger {{ background: {rgb(ac, .08)}; box-shadow: inset 3px 0 0 {rgb(ac)}; }}\n'
               f'.markdown-rendered span.corrige {{ color: {rgb(co)}; background: {rgb(co, .10)}; border-bottom: 1px dotted {rgb(co)}; border-radius: 3px; padding: 0 2px; }}\n'
               '.fo-btn {{ font-size: .75em; padding: 0 .45em; margin-left: .3em; border-radius: 4px; cursor: pointer; '
               'border: 1px solid var(--background-modifier-border); background: var(--background-secondary); color: var(--text-muted); line-height: 1.5; }}\n'
               '.fo-btn:hover {{ color: var(--text-normal); background: var(--background-modifier-hover); }}\n'
               f'.fo-btn.fo-ok:hover {{ color: {rgb(co)}; border-color: {rgb(co)}; }}\n'
               f'.fo-btn.fo-crayon:hover {{ color: {rgb(ac)}; border-color: {rgb(ac)}; }}\n'
               '.fo-bloc {{ position: relative; }}\n'
               '.fo-bloc > .fo-survol {{ position: absolute; right: -1.8em; top: 0; opacity: 0; transition: opacity .15s; }}\n'
               'td.fo-bloc > .fo-survol {{ right: .2em; top: .2em; }}\n'
               '.fo-bloc:hover > .fo-survol {{ opacity: 1; }}\n'
               '.fo-barre {{ position: absolute; right: 22px; bottom: 18px; z-index: 30; display: flex; gap: 8px; }}\n'
               '.fo-barre-btn {{ font-size: .9em; padding: 6px 14px; border-radius: 8px; cursor: pointer; font-weight: 600; '
               'box-shadow: 0 2px 8px rgba(0,0,0,.35); border: 1px solid var(--background-modifier-border); background: var(--background-secondary); color: var(--text-normal); }}\n'
               f'.fo-barre-btn.fo-ok {{ border-color: {rgb(co)}; color: {rgb(co)}; }}\n'
               f'.fo-barre-btn.fo-ok:hover {{ background: {rgb(co)}; color: #111; }}\n'
               f'.fo-barre-btn.fo-crayon {{ border-color: {rgb(ac)}; color: {rgb(ac)}; }}\n'
               f'.fo-barre-btn.fo-crayon:hover {{ background: {rgb(ac)}; color: #111; }}'.replace('{{', '{').replace('}}', '}'))
    return '\n'.join(out) + '\n'


TITRES = {
    'titre': L("Code couleur de l'étude", "Colour code of the study"),
    'g': L("1. GROUPE = teinte (identifiant sur fond coloré ; cercle et cadre sur les schémas)",
           "1. GROUP = hue (identifier on a coloured background; circle and frame on the diagrams)"),
    's': L("2. SENS = luminosité : 0° clair → 180° sombre (« retourné » = couleurs retournées) ; fond du cadre sur les schémas",
           "2. ORIENTATION = lightness: 0° light → 180° dark (turned over = colours turned over); label background on diagrams"),
    'st': L("3. STATUT et FIABILITÉ = style (plein, contour, pointillé)", "3. STATUS and RELIABILITY = style (filled, outlined, dotted)"),
    'm': L("4. MOUVEMENT = pastille neutre", "4. MOTION = neutral pill"),
}


def legende(sortie, lg='fr'):
    from PIL import Image, ImageDraw, ImageFont
    from polices import police
    fB, fR = ImageFont.truetype(police('sans-bold'), 20), ImageFont.truetype(police('sans'), 17)
    fT, fY = ImageFont.truetype(police('sans-bold'), 26), ImageFont.truetype(police('symbola'), 20)
    W, y = 1200, 20
    im = Image.new('RGB', (W, 1000), (24, 24, 28)); d = ImageDraw.Draw(im)
    d.text((24, y), TITRES['titre'][lg], font=fT, fill=(240, 240, 240)); y += 44

    def morceaux(lib):  # symbole (Symbola) + texte (sans)
        if ' ' in lib and not lib.split(' ', 1)[0][0].isalnum():
            sym, txt = lib.split(' ', 1); return [(sym + ' ', fY), (txt, fB)]
        return [(lib, fB)]

    def pastille(x, y, lib, fond, texte, style='solid', bord=(120, 120, 120)):
        parts = morceaux(lib)
        w = sum(d.textlength(t, font=f) for t, f in parts) + 22; w = int(w)
        if fond == 'split':
            d.rounded_rectangle([x, y, x + w, y + 30], 14, fill=(12, 12, 12))
            d.rounded_rectangle([x, y, x + w // 2 + 14, y + 30], 14, fill=(242, 242, 242))
            d.rectangle([x + w // 2, y + 1, x + w // 2 + 14, y + 29], fill=(12, 12, 12))
            d.rounded_rectangle([x, y, x + w, y + 30], 14, outline=bord, width=2)
        else:
            d.rounded_rectangle([x, y, x + w, y + 30], 14, fill=fond, outline=bord, width=2)
        if style in ('dashed', 'dotted'):
            d.rounded_rectangle([x, y, x + w, y + 30], 14, outline=(24, 24, 28), width=2)
            st = 10 if style == 'dashed' else 6
            for i in range(x + 8, x + w - 8, st):
                for yy in (y, y + 30):
                    d.line([i, yy, i + (5 if style == 'dashed' else 2), yy], fill=bord, width=2)
        tx = x + 11
        for t, f in parts:
            if texte == 'ombre':
                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    d.text((tx + dx, y + 15 + dy), t, font=f, fill=(0, 0, 0), anchor='lm')
                d.text((tx, y + 15), t, font=f, fill=(255, 255, 255), anchor='lm')
            else:
                d.text((tx, y + 15), t, font=f, fill=texte, anchor='lm')
            tx += d.textlength(t, font=f)
        return w

    d.text((24, y), TITRES['g'][lg], font=fB, fill=(220, 220, 220)); y += 34
    x = 24
    for k, (c, nom, ids) in GROUPES.items():
        lib = f"{ids[0]}{'…' if len(ids) > 1 else ''}  {nom[lg]}"
        if x + d.textlength(lib, font=fB) + 40 > W: x, y = 24, y + 40
        x += pastille(x, y, lib, c, (17, 17, 17), bord=c) + 12
    y += 56
    d.text((24, y), TITRES['s'][lg], font=fB, fill=(220, 220, 220)); y += 34
    for k, (lib, f, t, expl) in SENS.items():
        if k == 'cote': w = pastille(24, y, lib[lg], 'split', 'ombre')
        elif k == 'sym': w = pastille(24, y, lib[lg], None, (230, 230, 230), 'dashed', (170, 170, 170))
        else: w = pastille(24, y, lib[lg], f, t)
        d.text((24 + w + 10, y + 5), expl[lg], font=fR, fill=(190, 190, 190)); y += 38
    y += 18
    d.text((24, y), TITRES['st'][lg], font=fB, fill=(220, 220, 220)); y += 34
    for dd in (STATUT, SOURCE, REVISION):
        for k, (lib, c, style, expl) in dd.items():
            if style == 'fill': w = pastille(24, y, lib[lg], c, (255, 255, 255), bord=c)
            else: w = pastille(24, y, lib[lg], tuple(int(v * .25 + 24 * .75) for v in c), c,
                               'solid' if style == 'outline' else style, c)
            d.text((24 + w + 10, y + 5), expl[lg], font=fR, fill=(190, 190, 190)); y += 38
    y += 18
    d.text((24, y), TITRES['m'][lg], font=fB, fill=(220, 220, 220)); y += 34
    for k, (lib, expl) in MVT.items():
        w = pastille(24, y, lib[lg], (55, 55, 60), (235, 235, 235))
        d.text((24 + w + 10, y + 5), expl[lg], font=fR, fill=(190, 190, 190)); y += 38
    y += 20
    im.crop((0, 0, W, y)).save(sortie)


if __name__ == '__main__':
    from polices import RACINE
    os.makedirs(os.path.join(RACINE, '.obsidian', 'snippets'), exist_ok=True)
    open(os.path.join(RACINE, '.obsidian', 'snippets', 'couleurs.css'), 'w', encoding='utf-8').write(css())
    legende(os.path.join(RACINE, 'glyphes', 'img', 'code_couleurs.png'), 'fr')
    legende(os.path.join(RACINE, 'glyphes', 'img', 'code_couleurs_en.png'), 'en')
    print('couleurs.css, code_couleurs.png, code_couleurs_en.png régénérés')
