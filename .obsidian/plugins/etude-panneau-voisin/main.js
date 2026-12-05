// Ctrl+clic (Cmd+clic sur Mac) sur un lien interne : ouvre la note dans le
// panneau voisin et le réutilise aux clics suivants. Clic simple : inchangé.
// Fonctionne en lecture et en édition (aperçu en direct), y compris dans les
// tableaux : le clic est intercepté avant qu'Obsidian n'entre dans la cellule,
// ce qui évite qu'il passe la cellule en édition et reformate le tableau.
const { Plugin } = require('obsidian');

module.exports = class PanneauVoisin extends Plugin {
  onload() {
    this.cible = null;
    // pointerdown d'abord : l'éditeur de tableau d'Obsidian réagit dès cet événement
    for (const type of ['pointerdown', 'pointerup']) {
      this.registerDomEvent(document, type, (evt) => this.intercepte(evt), { capture: true });
    }
    this.registerDomEvent(document, 'mousedown', (evt) => this.intercepte(evt), { capture: true });
    this.registerDomEvent(document, 'mouseup', (evt) => this.intercepte(evt), { capture: true });
    this.registerDomEvent(document, 'click', (evt) => this.intercepte(evt), { capture: true });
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
    leaf.openFile(fichier, { active: false, state: { mode: 'preview' } });
  }
};
