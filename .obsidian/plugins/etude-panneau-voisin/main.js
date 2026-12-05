// 1. Ctrl+clic (Cmd+clic sur Mac) sur un lien interne : ouvre la note dans le
//    panneau voisin et le réutilise aux clics suivants. Clic simple : inchangé.
// 2. Langue : si le chercheur lit en anglais (`.langue` : langue=en, sinon la
//    langue d'Obsidian), toute note française qui a sa traduction dans `en/`
//    s'ouvre directement en anglais. Le lien « French original » en tête de
//    chaque page traduite ouvre l'original sans être redirigé.
// Fonctionne en lecture et en édition (aperçu en direct), y compris dans les
// tableaux : le clic est intercepté avant qu'Obsidian n'entre dans la cellule,
// ce qui évite qu'il passe la cellule en édition et reformate le tableau.
const { Plugin } = require('obsidian');

module.exports = class PanneauVoisin extends Plugin {
  async onload() {
    this.cible = null;
    this.passe = null;          // chemin à ne pas rediriger (original demandé)
    this.anglais = await this.lisLangue();
    if (this.anglais) {
      this.registerEvent(this.app.workspace.on('file-open', (f) => this.redirige(f)));
      this.app.workspace.onLayoutReady(() => this.redirige(this.app.workspace.getActiveFile()));
      // tout clic depuis une page du miroir vers un original : l'original est voulu
      this.registerDomEvent(document, 'click', (evt) => {
        const a = evt.target && evt.target.closest && evt.target.closest('a.internal-link');
        const src = this.app.workspace.getActiveFile();
        if (!a || !src || !src.path.startsWith('en/')) return;
        const f = this.app.metadataCache.getFirstLinkpathDest((a.getAttribute('data-href') || '').split('#')[0], src.path);
        if (f && !f.path.startsWith('en/')) this.passe = f.path;
      }, { capture: true });
    }
    this.addCommand({
      id: 'basculer-langue', name: 'Original / English mirror',
      callback: () => this.bascule(),
    });
    // pointerdown d'abord : l'éditeur de tableau d'Obsidian réagit dès cet événement
    for (const type of ['pointerdown', 'pointerup']) {
      this.registerDomEvent(document, type, (evt) => this.intercepte(evt), { capture: true });
    }
    this.registerDomEvent(document, 'mousedown', (evt) => this.intercepte(evt), { capture: true });
    this.registerDomEvent(document, 'mouseup', (evt) => this.intercepte(evt), { capture: true });
    this.registerDomEvent(document, 'click', (evt) => this.intercepte(evt), { capture: true });
  }

  async lisLangue() {
    try {
      const t = await this.app.vault.adapter.read('.langue');
      const m = t.match(/langue\s*=\s*(\w+)/);
      if (m) return m[1] === 'en';
    } catch (e) {}
    return !(document.documentElement.lang || 'en').startsWith('fr');
  }

  versionAnglaise(f) {
    if (!f || f.extension !== 'md' || f.path.startsWith('en/')) return null;
    return this.app.vault.getAbstractFileByPath('en/' + f.path);
  }

  redirige(f) {
    if (!f) return;
    if (this.passe === f.path) { this.passe = null; return; }
    const en = this.versionAnglaise(f);
    if (!en) return;
    const leaf = this.app.workspace.getLeavesOfType('markdown').find((l) => l.view.file === f);
    if (leaf) leaf.openFile(en, { state: leaf.getViewState().state });
  }

  bascule() {
    const f = this.app.workspace.getActiveFile();
    if (!f) return;
    const leaf = this.app.workspace.getLeavesOfType('markdown').find((l) => l.view.file === f);
    if (!leaf) return;
    let autre;
    if (f.path.startsWith('en/')) { autre = this.app.vault.getAbstractFileByPath(f.path.slice(3)); if (autre) this.passe = autre.path; }
    else autre = this.versionAnglaise(f);
    if (autre) leaf.openFile(autre);
  }

  feuilleDe(el) {
    let trouvee = null;
    this.app.workspace.iterateAllLeaves((l) => {
      if (!trouvee && l.view && l.view.containerEl && l.view.containerEl.contains(el)) trouvee = l;
    });
    return trouvee;
  }

  vivante(leaf) {
    let ok = false;
    this.app.workspace.iterateRootLeaves((l) => { if (l === leaf) ok = true; });
    return ok;
  }

  // Lien sous le pointeur : <a class="internal-link"> (lecture, tableaux en
  // aperçu en direct), sinon le texte Markdown de la ligne d'éditeur.
  lienSous(evt, source) {
    const t = evt.target;
    const a = t && t.closest && t.closest('a.internal-link');
    if (a) return a.getAttribute('data-href') || a.getAttribute('href');
    if (!(t && t.closest && t.closest('.cm-content'))) return null;
    const cm = source && source.view && source.view.editor && source.view.editor.cm;
    if (!cm || !cm.posAtCoords) return null;
    const pos = cm.posAtCoords({ x: evt.clientX, y: evt.clientY });
    if (pos == null) return null;
    const ligne = cm.state.doc.lineAt(pos);
    const off = pos - ligne.from;
    const re = /\[[^\]]*\]\(([^)\s]+)\)|\[\[([^\]|#]+)[^\]]*\]\]/g;
    let m;
    while ((m = re.exec(ligne.text))) {
      if (off >= m.index && off <= m.index + m[0].length) {
        const h = m[1] || m[2];
        return /^[a-z]+:/i.test(h) ? null : h;   // pas les liens web
      }
    }
    return null;
  }

  intercepte(evt) {
    if (evt.button !== 0 || !(evt.ctrlKey || evt.metaKey) || evt.shiftKey || evt.altKey) return;
    const source = this.feuilleDe(evt.target);
    const href = this.lienSous(evt, source);
    if (!href) return;
    const cheminSource = source && source.view.file ? source.view.file.path : '';
    let lien = href.split('#')[0];
    try { lien = decodeURIComponent(lien); } catch (e) {}
    const fichier = this.app.metadataCache.getFirstLinkpathDest(lien, cheminSource);
    if (!fichier) return;
    const cibleFichier = (this.anglais && !cheminSource.startsWith('en/')) ? (this.versionAnglaise(fichier) || fichier) : fichier;

    evt.preventDefault();
    evt.stopPropagation();
    evt.stopImmediatePropagation();
    if (evt.type !== 'click') return;   // on n'ouvre qu'une fois, au clic

    let leaf = (this.cible && this.vivante(this.cible) && this.cible !== source) ? this.cible : null;
    if (!leaf) {
      this.app.workspace.iterateRootLeaves((l) => {
        if (!leaf && source && l !== source && l.parent !== source.parent) leaf = l;
      });
    }
    if (!leaf) leaf = this.app.workspace.createLeafBySplit(source || this.app.workspace.getLeaf(), 'vertical');
    this.cible = leaf;
    // ouverte en mode lecture : aucun éditeur de tableau, donc aucun reformatage
    if (this.anglais && cheminSource.startsWith('en/') && !cibleFichier.path.startsWith('en/')) this.passe = cibleFichier.path;
    leaf.openFile(cibleFichier, { active: false, state: { mode: 'preview' } });
  }
};
