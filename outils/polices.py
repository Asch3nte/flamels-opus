"""Trouve les polices sur n'importe quelle machine (Fedora, Debian/Ubuntu, macOS,
Windows), sinon via fc-match. Et donne la racine du dépôt."""
import os, subprocess, glob
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAMES = os.path.join(RACINE, 'images', 'gnostifr_frames')
_CANDIDATS = {
    'sans-bold': ['LiberationSans-Bold.ttf', 'DejaVuSans-Bold.ttf', 'Arial Bold.ttf', 'arialbd.ttf'],
    'sans': ['LiberationSans-Regular.ttf', 'DejaVuSans.ttf', 'Arial.ttf', 'arial.ttf'],
    'symbola': ['Symbola.ttf', 'Symbola_hint.ttf'],
}
_DOSSIERS = ['/usr/share/fonts', '/usr/local/share/fonts', os.path.expanduser('~/.local/share/fonts'),
             os.path.expanduser('~/.fonts'), '/Library/Fonts', os.path.expanduser('~/Library/Fonts'),
             'C:/Windows/Fonts']
def police(nom):
    for f in _CANDIDATS[nom]:
        for d in _DOSSIERS:
            r = glob.glob(os.path.join(d, '**', f), recursive=True)
            if r: return r[0]
    try:
        q = {'sans-bold': 'sans:bold', 'sans': 'sans', 'symbola': 'Symbola'}[nom]
        return subprocess.run(['fc-match', '-f', '%{file}', q], capture_output=True, text=True).stdout
    except Exception:
        raise SystemExit(f"Police introuvable : {nom} (voir README, « Installation »)")
