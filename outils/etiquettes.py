"""Pose les étiquettes du code couleur (#sens/…, #statut/…, #mvt/…, #source/…)
dans les notes, là où l'état est écrit en toutes lettres. Idempotent : on peut
le relancer après chaque mise à jour.

Usage : python3 outils/etiquettes.py   (depuis n'importe où)
Le sens de chaque étiquette est dans outils/palette.py et CODE_COULEURS.md."""
import os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import RACINE


def sens(txt):
    t = txt.strip()
    if t.startswith('#sens/'): return t
    table = [('=0°', '0'), ('=180°', '180'), ('≈180°', 'proche180'), ('≈0°', 'proche0'),
             ('intermédiaire, plus proche de 0°', 'proche0'), ('intermédiaire, plus proche de 180°', 'proche180'),
             ('intermédiaire', 'inter'), ('de côté', 'cote')]
    for a, k in table:
        if t == a: return f'#sens/{k}'
    return None


def statut(txt):
    s = txt
    for mot, k in (('validé', 'valide'), ('proposé', 'propose'), ('incertain', 'incertain'), ('à étudier', 'a-etudier')):
        s = re.sub(rf'(?<![/\w#]){mot}(?!\w)', f'#statut/{k}', s)
    return s


MVT = {'F': 'fixe', 'S': 'spin', 'CCW': 'ccw', 'CW': 'cw'}


def source(ligne):
    if ligne.startswith('#') or ligne.startswith('```'): return ligne
    parts = re.split(r'(`[^`]*`|\[[^\]]*\]\([^)]*\)|https?://\S+)', ligne)
    for i in range(0, len(parts), 2):
        p = parts[i]
        p = re.sub(r'\*\*Hypothèse, non attestée\*\*', '#source/hypothese', p)
        p = re.sub(r'\*\*Hypothèse\*\*', '#source/hypothese', p)
        p = re.sub(r'(?<![/\w#])[Hh]ypothèse(?![s\w])', '#source/hypothese', p)
        p = p.replace('(exact)', '#source/atteste').replace('(forme exacte)', '#source/atteste')
        parts[i] = p
    return ''.join(parts)


def cellules(l):
    return l.split('|')


def traite(path):
    s = open(path, encoding='utf-8').read(); avant = s
    out, section, code = [], '', False
    nom = os.path.relpath(path, RACINE)
    for l in s.split('\n'):
        if l.lstrip().startswith('```'): code = not code
        if code: out.append(l); continue
        if l.startswith('#'): section = l
        # ligne de statut des fiches
        if l.startswith('**Statut** :'):
            a, _, b = l.partition('  ·  ')
            l = statut(a) + ('  ·  ' + b if b else '')
        # rotation à l'écran
        m = re.match(r"^(- \*\*Rotation à l'écran\*\* : .*?→ )(.*)$", l)
        if m and sens(m.group(2)): l = m.group(1) + sens(m.group(2))
        if l.startswith('|') and not re.match(r'^\|[\s:|-]+$', l):
            c = cellules(l)
            # tableaux « Autres frames » (fiches) et frame00 : colonne Sens
            if 'Autres frames' in section and len(c) > 4 and sens(c[3]):
                c[3] = f' {sens(c[3])} '
            if nom == 'notes/frame00_lecture.md' and section.startswith('## Tableau') and len(c) > 5 and sens(c[4]):
                c[4] = f' {sens(c[4])} '
            # Lectures selon le sens : 0° / 180°
            if ('Lectures selon le sens' in section or 'Correspondances selon le sens' in section) and len(c) > 3:
                if c[1].strip() == '0°': c[1] = ' #sens/0 '
                if c[1].strip() == '180°': c[1] = ' #sens/180 '
                if c[1].strip() == '#sens/180' and c[2].strip().startswith('identique') and '#sens/sym' not in c[2]:
                    c[2] = ' #sens/sym ' + c[2].strip() + ' '
            # registre : statut (dernière colonne) et mouvement
            if nom == 'REGISTRE_GLYPHES.md' and len(c) > 3 and c[1].strip().startswith('['):
                c[-2] = ' ' + statut(c[-2].strip()) + ' '
                if 'Mvt' in hdr.get(section, []):
                    j = hdr[section].index('Mvt')
                    v = c[j].strip(); mm = re.match(r'^(CCW|CW|F|S)\b(.*)$', v)
                    if mm and not v.startswith('#'): c[j] = f' #mvt/{MVT[mm.group(1)]}{mm.group(2)} '
            l = '|'.join(c)
            if l.startswith('| Id') or l.startswith('| Sens') or l.startswith('| Frame'):
                hdr[section] = [x.strip() for x in cellules(l)]
        if not l.startswith('|') or nom != 'notes/verification_2026-12-05.md' or True:
            l = source(l)
        out.append(l)
    s = '\n'.join(out)
    if s != avant:
        open(path, 'w', encoding='utf-8').write(s); return True
    return False


hdr = {}
if __name__ == '__main__':
    fichiers = (glob.glob(os.path.join(RACINE, 'glyphes', '*.md')) +
                [os.path.join(RACINE, f) for f in ('REGISTRE_GLYPHES.md', 'MYSTERES.md',
                 'notes/frame00_lecture.md', 'notes/verification_2026-12-05.md', 'notes/lecture-globale.md')])
    n = 0
    for f in fichiers:
        hdr = {}
        if os.path.exists(f) and traite(f): n += 1
    print(n, 'fichiers étiquetés')
