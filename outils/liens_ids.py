"""Transforme les identifiants de glyphes (N1, P2, g3, h10, A1…) en liens vers
leur fiche, hors titres, code, liens existants. A, B, C, Z seuls ne sont liés
qu'en première colonne de tableau (trop ambigus dans le texte)."""
import re, sys, os
LONG = r'(?:A1|B1|C1|B2|N[1-6]|P[1-3]|R[1-3]|T[12]|g[1-6]|h1[0-2]|h[1-9])'
SHORT = r'(?:A|B|C|D|Z)'
def lien(i, base): return f'[{i}]({base}glyphes/{i}.md)'
def traite(path):
    base = os.path.relpath('.', os.path.dirname(path) or '.') + '/'
    base = '' if base == './' else base
    out, code = [], False
    for l in open(path, encoding='utf-8').read().split('\n'):
        if l.lstrip().startswith('```'): code = not code
        if code or l.startswith('#'): out.append(l); continue
        parts = re.split(r'(`[^`]*`|\[[^\]]*\]\([^)]*\)|https?://\S+)', l)
        for k in range(0, len(parts), 2):
            parts[k] = re.sub(rf'(?<![\w/.\[]){LONG}(?![\w\]])', lambda m: lien(m.group(0), base), parts[k])
        l = ''.join(parts)
        m = re.match(r'^\| ([^|]+?) \|', l)
        if m and not re.match(r'^:?-+:?$', m.group(1).strip()):
            morceaux = re.split(r'(\[[^\]]*\]\([^)]*\))', m.group(1))
            for k in range(0, len(morceaux), 2):
                morceaux[k] = re.sub(rf'(?<![\w\[]){SHORT}(?![\w\]°])', lambda x: lien(x.group(0), base), morceaux[k])
            l = '| ' + ''.join(morceaux) + l[m.end(1):]
        out.append(l)
    open(path, 'w', encoding='utf-8').write('\n'.join(out))
for p in sys.argv[1:]: traite(p)
