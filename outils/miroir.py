"""Partie mécanique du miroir anglais `en/` (local, hors git).

La traduction elle-même est faite par Claude (/traduire) ; ce script dit quoi
traduire et repère ce que le lecteur a écrit dans le miroir, pour que Claude le
reporte dans l'original français avant de régénérer.

  python3 outils/miroir.py etat
      A_TRADUIRE   : notes françaises nouvelles ou modifiées depuis leur traduction
      ECRIT_PAR_LE_LECTEUR : pages du miroir modifiées par le lecteur (+ diff)
      ORPHELINS    : pages du miroir dont l'original a disparu
  python3 outils/miroir.py enregistre <chemin_fr> [...]
      à lancer après avoir écrit en/<chemin_fr> : mémorise la version générée
      (en/.genere/, invisible dans Obsidian) et l'empreinte de l'original.
"""
import difflib, glob, hashlib, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polices import RACINE

EN = os.path.join(RACINE, 'en')
GEN = os.path.join(EN, '.genere')
EMP = os.path.join(GEN, 'empreintes.json')
EXCLUS = {'CLAUDE.md', 'README.md', 'LISEZMOI.md'}


def sources():
    l = [os.path.basename(p) for p in glob.glob(os.path.join(RACINE, '*.md'))]
    l = [p for p in l if p not in EXCLUS and not p.endswith('.archive.md')]
    for d in ('glyphes', 'notes'):
        l += [os.path.relpath(p, RACINE) for p in glob.glob(os.path.join(RACINE, d, '*.md'))]
    return sorted(l)


def h(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def empreintes():
    return json.load(open(EMP)) if os.path.exists(EMP) else {}


def etat():
    e, src = empreintes(), sources()
    a_trad = [p for p in src if e.get(p) != h(os.path.join(RACINE, p))
              or not os.path.exists(os.path.join(EN, p))]
    ecrits = []
    for p in src:
        m, g = os.path.join(EN, p), os.path.join(GEN, p)
        if os.path.exists(m) and os.path.exists(g) and h(m) != h(g):
            ecrits.append(p)
    orph = [os.path.relpath(p, EN) for p in glob.glob(os.path.join(EN, '**', '*.md'), recursive=True)
            if not p.startswith(GEN) and os.path.relpath(p, EN) not in src]
    print('A_TRADUIRE', len(a_trad)); [print('  ' + p) for p in a_trad]
    print('ECRIT_PAR_LE_LECTEUR', len(ecrits))
    for p in ecrits:
        print('  ' + p)
        d = difflib.unified_diff(open(os.path.join(GEN, p), encoding='utf-8').read().splitlines(),
                                 open(os.path.join(EN, p), encoding='utf-8').read().splitlines(),
                                 'genere/' + p, 'en/' + p, lineterm='', n=2)
        print('\n'.join('    ' + x for x in d))
    print('ORPHELINS', len(orph)); [print('  ' + p) for p in orph]


def enregistre(chemins):
    e = empreintes()
    for p in chemins:
        p = os.path.relpath(os.path.join(RACINE, p), RACINE)
        m = os.path.join(EN, p)
        if not os.path.exists(m):
            print('absent :', m); continue
        os.makedirs(os.path.dirname(os.path.join(GEN, p)), exist_ok=True)
        shutil.copyfile(m, os.path.join(GEN, p))
        e[p] = h(os.path.join(RACINE, p))
    os.makedirs(GEN, exist_ok=True)
    json.dump(e, open(EMP, 'w'), indent=1, sort_keys=True)
    print(len(chemins), 'enregistré(s)')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'etat': etat()
    elif len(sys.argv) > 2 and sys.argv[1] == 'enregistre': enregistre(sys.argv[2:])
    else: print(__doc__)
