// Ctrl+clic (Cmd+clic sur Mac) sur un lien interne : ouvre la note dans le
// panneau voisin et le réutilise aux clics suivants. Clic simple : inchangé.
const { Plugin } = require('obsidian');

module.exports = class PanneauVoisin extends Plugin {
  onload() {
    this.cible = null;
    this.registerDomEvent(document, 'click', (evt) => this.clic(evt), { capture: true });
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

  clic(evt) {
    if (evt.button !== 0 || !(evt.ctrlKey || evt.metaKey) || evt.shiftKey || evt.altKey) return;
    const a = evt.target.closest && evt.target.closest('a.internal-link');
    if (!a) return;
    const href = a.getAttribute('data-href') || a.getAttribute('href');
    if (!href) return;
    const source = this.feuilleDe(a);
    const cheminSource = source && source.view.file ? source.view.file.path : '';
    let lien = href.split('#')[0];
    try { lien = decodeURIComponent(lien); } catch (e) {}
    const fichier = this.app.metadataCache.getFirstLinkpathDest(lien, cheminSource);
    if (!fichier) return;

    evt.preventDefault();
    evt.stopPropagation();
    evt.stopImmediatePropagation();

    let leaf = (this.cible && this.vivante(this.cible) && this.cible !== source) ? this.cible : null;
    if (!leaf) {
      // un panneau déjà ouvert dans un autre groupe d'onglets ?
      this.app.workspace.iterateRootLeaves((l) => {
        if (!leaf && source && l !== source && l.parent !== source.parent) leaf = l;
      });
    }
    if (!leaf) leaf = this.app.workspace.createLeafBySplit(source || this.app.workspace.getLeaf(), 'vertical');
    this.cible = leaf;
    leaf.openFile(fichier, { active: false });
  }
};
