// 1. Ctrl+clic (Cmd+clic sur Mac) sur un lien interne : ouvre la note dans le
//    panneau voisin et le réutilise aux clics suivants. Clic simple : inchangé.
// 2. Langue : si le chercheur lit en anglais (`.langue` : langue=en, sinon la
//    langue d'Obsidian), toute note française qui a sa traduction dans `en/`
//    s'ouvre directement en anglais. Le lien « French original » en tête de
//    chaque page traduite ouvre l'original sans être redirigé.
// 3. Relecture (mode lecture) : boutons ✓ (valider) et ✎ (corriger) à côté de
//    chaque statut à valider ; ✎ au survol de chaque paragraphe, élément de
//    liste ou ligne de tableau ; ✓ sur chaque texte corrigé (vert) pour
//    l'accepter. Un passage visé par une correction non traitée s'affiche en
//    orange. Couleurs : outils/palette.py (section 5) ; cycle : CODE_COULEURS.md.
// Fonctionne en lecture et en édition (aperçu en direct), y compris dans les
// tableaux : le clic est intercepté avant qu'Obsidian n'entre dans la cellule,
// ce qui évite qu'il passe la cellule en édition et reformate le tableau.
const { Plugin, Modal, Notice } = require('obsidian');

const STATUTS_A_VALIDER = ['#statut/propose', '#statut/incertain', '#statut/a-etudier'];

// Texte d'un élément rendu, sans nos boutons ni les étiquettes #…, espaces normalisés.
function texte(el) {
  const c = el.cloneNode(true);
  c.querySelectorAll('.fo-btn, .fo-survol').forEach((b) => b.remove());
  let t;
  if (el.tagName === 'TR') t = Array.from(c.children).map((td) => td.textContent).join(' | ');
  else t = c.textContent;
  return t.replace(/#[\w\/-]+/g, '').replace(/[«»]/g, '').replace(/\s+/g, ' ').trim();
}

class FenetreCorrection extends Modal {
  constructor(app, opts) { super(app); this.opts = opts; }
  onOpen() {
    const o = this.opts, en = o.anglais, c = this.contentEl;
    c.createEl('h3', { text: en ? 'Correct or ask' : 'Corriger ou demander' });
    if (o.extrait) c.createEl('p', { text: (en ? 'About: « ' : 'À propos de : « ') + o.extrait + ' »', cls: 'fo-extrait' });
    const type = c.createEl('select');
    [['correction', en ? 'Correction (this is wrong / should read…)' : 'Correction (c\'est faux / il faudrait…)'],
     ['question', en ? 'Question' : 'Question'],
     ['note', en ? 'Note (remark, reference)' : 'Note (remarque, référence)']]
      .forEach(([v, l]) => type.createEl('option', { value: v, text: l }));
    const zone = c.createEl('textarea', { attr: { rows: 6, style: 'width:100%;margin-top:.6em' } });
    zone.placeholder = en ? 'Your text (Ctrl+Enter to send)' : 'Ton texte (Ctrl+Entrée pour envoyer)';
    let init = null;
    if (!o.initiales) {
      init = c.createEl('input', { attr: { type: 'text', maxlength: 4, style: 'margin-top:.6em' } });
      init.placeholder = en ? 'Your initials (asked once)' : 'Tes initiales (demandées une fois)';
    }
    const ok = c.createEl('button', { text: en ? 'Send' : 'Envoyer', cls: 'mod-cta', attr: { style: 'margin-top:.6em;display:block' } });
    const envoie = () => {
      const t = zone.value.trim();
      const ini = o.initiales || (init && init.value.trim().toUpperCase());
      if (!t || !ini) { new Notice(en ? 'Text and initials are needed.' : 'Il faut un texte et des initiales.'); return; }
      this.close(); o.envoie(type.value, t, ini);
    };
    ok.onclick = envoie;
    zone.addEventListener('keydown', (e) => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) envoie(); });
    setTimeout(() => zone.focus(), 50);
  }
  onClose() { this.contentEl.empty(); }
}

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
    this.registerMarkdownPostProcessor((el, ctx) => this.relecture(el, ctx));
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

  // ---------- 3. Relecture ----------
  async initiales() {
    try {
      const m = (await this.app.vault.adapter.read('.langue')).match(/initiales\s*=\s*(\w+)/);
      if (m && m[1] !== 'XX') return m[1];
    } catch (e) {}
    return null;
  }

  async gardeInitiales(ini) {
    let t = '';
    try { t = await this.app.vault.adapter.read('.langue'); } catch (e) {}
    if (/initiales\s*=/.test(t)) t = t.replace(/initiales\s*=.*/, 'initiales=' + ini);
    else t = (t ? t.replace(/\s*$/, '\n') : 'langue=' + (this.anglais ? 'en' : 'fr') + '\n') + 'initiales=' + ini + '\n';
    await this.app.vault.adapter.write('.langue', t);
  }

  bouton(parent, sym, titre, cls, action) {
    const b = createEl('button', { text: sym, cls: 'fo-btn ' + cls, attr: { title: titre, 'aria-label': titre } });
    b.addEventListener('click', (e) => { e.preventDefault(); e.stopPropagation(); action(); });
    parent.appendChild(b);
    return b;
  }

  // corrections encore ouvertes d'un fichier : extraits visés
  correctionsOuvertes(txt) {
    const lignes = txt.split('\n'), ouvertes = [];
    for (let i = 0; i < lignes.length; i++) {
      const m = lignes[i].match(/^>\s*\[!(correction|question|note)\][^«]*«\s*(.+?)\s*»/);
      if (!m) continue;
      let j = i + 1;
      while (j < lignes.length && lignes[j].startsWith('>')) j++;
      while (j < lignes.length && lignes[j].trim() === '') j++;
      const repondu = j < lignes.length && /^>\s*\[!(corrige|reponse)\]/.test(lignes[j]);
      if (!repondu && m[1] === 'correction') ouvertes.push(m[2].replace(/…$/, ''));
    }
    return ouvertes;
  }

  relecture(el, ctx) {
    const en = this.anglais;
    const fichier = this.app.vault.getAbstractFileByPath(ctx.sourcePath);
    if (!fichier) return;
    // a) statuts à valider : ✓ et ✎
    el.querySelectorAll('a.tag').forEach((a) => {
      const href = a.getAttribute('href');
      if (!STATUTS_A_VALIDER.includes(href) || a.closest('.callout')) return;
      const memes = Array.from(el.querySelectorAll('a.tag')).filter((x) => x.getAttribute('href') === href);
      const rang = memes.indexOf(a);
      const bloc = a.closest('tr, li, p') || a.parentElement;
      const span = createSpan({ cls: 'fo-boutons' });
      a.after(span);
      this.bouton(span, '✓', en ? 'Validate this reading' : 'Valider cette lecture', 'fo-ok',
        () => this.valide(fichier, ctx, el, href, rang));
      this.bouton(span, '✎', en ? 'Correct / ask' : 'Corriger / demander', 'fo-crayon',
        () => this.corrige(fichier, ctx, el, texte(bloc)));
    });
    // b) ✎ au survol des paragraphes, éléments de liste, lignes de tableau
    el.querySelectorAll('p, li, tr').forEach((b) => {
      if (b.closest('.callout') || b.closest('thead') || b.querySelector('th') || b.closest('.fo-survol')) return;
      if (b.tagName === 'LI' && b.querySelector('li')) return;
      const t = texte(b);
      if (t.length < 2) return;
      const hote = b.tagName === 'TR' ? b.lastElementChild : b;
      if (!hote) return;
      hote.classList.add('fo-bloc');
      const s = createSpan({ cls: 'fo-survol' });
      hote.appendChild(s);
      this.bouton(s, '✎', en ? 'Correct / ask about this' : 'Corriger / demander ici', 'fo-crayon',
        () => this.corrige(fichier, ctx, el, t));
    });
    // c) texte corrigé : ✓ pour l'accepter
    const corriges = Array.from(el.querySelectorAll('span.corrige'));
    corriges.forEach((sp, rang) => {
      this.bouton(sp, '✓', en ? 'Accept the correction' : 'Accepter la correction', 'fo-ok',
        () => this.accepte(fichier, ctx, el, rang));
    });
    // d) passages visés par une correction ouverte : orange
    this.app.vault.cachedRead(fichier).then((txt) => {
      const ouv = this.correctionsOuvertes(txt);
      if (!ouv.length) return;
      el.querySelectorAll('p, li, tr').forEach((b) => {
        if (b.closest('.callout')) return;
        const t = texte(b);
        if (ouv.some((x) => x.length > 3 && t.startsWith(x))) b.classList.add('fo-a-corriger');
      });
    });
  }

  async valide(fichier, ctx, el, href, rang) {
    const info = ctx.getSectionInfo(el);
    if (!info) { new Notice('Section introuvable / section not found'); return; }
    let ok = false;
    await this.app.vault.process(fichier, (data) => {
      const L = data.split('\n');
      let n = 0;
      const re = new RegExp(href.replace(/[\/-]/g, '\\$&') + '(?![\\w/-])', 'g');
      for (let i = info.lineStart; i <= info.lineEnd && !ok; i++) {
        L[i] = L[i].replace(re, (m) => { if (!ok && n++ === rang) { ok = true; return '#statut/valide'; } return m; });
      }
      return L.join('\n');
    });
    new Notice(ok ? (this.anglais ? 'Validated.' : 'Validé.') : 'Introuvable / not found');
  }

  async corrige(fichier, ctx, el, extrait) {
    const court = extrait.length > 70 ? extrait.slice(0, 70).replace(/\s+\S*$/, '') + '…' : extrait;
    new FenetreCorrection(this.app, {
      anglais: this.anglais, extrait: court, initiales: await this.initiales(),
      envoie: async (type, t, ini) => {
        if (!(await this.initiales())) await this.gardeInitiales(ini);
        const info = ctx.getSectionInfo(el);
        const titre = `> [!${type}] (${ini}) ${this.anglais ? 'about' : 'à propos de'} : « ${court} »`;
        const corps = t.split('\n').map((l) => '> ' + l);
        await this.app.vault.process(fichier, (data) => {
          const L = data.split('\n');
          const ici = info ? info.lineEnd + 1 : L.length;
          L.splice(ici, 0, '', titre, ...corps, '');
          return L.join('\n').replace(/\n{3,}/g, '\n\n');
        });
        new Notice(this.anglais ? 'Saved. Your Claude will handle it at the next /session.'
                                 : 'Enregistré. Claude le traitera à la prochaine /seance.');
      },
    }).open();
  }

  async accepte(fichier, ctx, el, rang) {
    const info = ctx.getSectionInfo(el);
    if (!info) return;
    await this.app.vault.process(fichier, (data) => {
      const L = data.split('\n');
      let n = 0, fait = false;
      for (let i = info.lineStart; i <= info.lineEnd && !fait; i++) {
        L[i] = L[i].replace(/<span class="corrige"[^>]*>([\s\S]*?)<\/span>/g, (m, inner) => {
          if (!fait && n++ === rang) { fait = true; return inner; }
          return m;
        });
      }
      return L.join('\n');
    });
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
