// 1. Ctrl+clic (Cmd+clic sur Mac) sur un lien interne : ouvre la note dans le
//    panneau voisin et le réutilise aux clics suivants. Clic simple : inchangé.
// 2. Langue : si le chercheur lit en anglais (`.lang` : lang=en, sinon la
//    langue d'Obsidian), toute note française qui a sa traduction dans `en/`
//    s'ouvre directement en anglais. Le lien « French original » en tête de
//    chaque page traduite ouvre l'original sans être redirigé.
// 3. Relecture (mode lecture) : boutons ✓ (valider) et ✎ (corriger) à côté de
//    chaque statut à valider ; ✎ au survol de chaque paragraphe, élément de
//    liste ou ligne de tableau ; ✓ sur chaque texte corrigé (vert) pour
//    l'accepter. Un passage visé par une correction non traitée s'affiche en
//    orange. Couleurs : tools/palette.py (section 5) ; cycle : COLOUR_CODE.md.
// 4. Barre de gauche : ⟳ Synchroniser (git : enregistre les retours, récupère
//    ceux de l'autre, envoie ; sans Claude) et ✦ Séance (ouvre un terminal sur
//    `claude /seance`, qui fusionne, traite les retours, traduit, pousse).
//    Au lancement d'Obsidian : récupération automatique des nouveautés.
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

// Forme « écrasée » pour comparer texte affiché et Markdown : lettres et chiffres seuls.
const ecrase = (t) => (t || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '');

// Markdown d'une ligne → texte tel qu'affiché (approché).
function md2txt(l) {
  return l.replace(/^\s*(?:[-*+]|\d+\.)\s+/, '').replace(/^>\s*/, '')
    .replace(/!\[[^\]]*\]\([^)]*\)/g, '').replace(/\]\([^)]*\)/g, ']')
    .replace(/<[^>]+>/g, '').replace(/#[\w\/-]+/g, '').replace(/[\[\]*_`|]/g, ' ')
    .replace(/\s+/g, ' ').trim();
}

class Confirmation extends Modal {
  constructor(app, titre, lignes, ok, en) { super(app); this.t = titre; this.l = lignes; this.ok = ok; this.en = en; }
  onOpen() {
    const c = this.contentEl;
    c.createEl('h3', { text: this.t });
    const ul = c.createEl('ul');
    this.l.forEach((x) => ul.createEl('li', { text: x }));
    const b = c.createEl('button', { text: this.en ? 'Confirm' : 'Confirmer', cls: 'mod-cta' });
    b.onclick = () => { this.close(); this.ok(); };
  }
  onClose() { this.contentEl.empty(); }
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
  onunload() { document.querySelectorAll('.fo-barre').forEach((b) => b.remove()); }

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
    const en = this.anglais;
    this.addRibbonIcon('refresh-cw', en ? 'Sync: save my feedback, get the other side\'s, send'
                                        : 'Synchroniser : enregistrer mes retours, récupérer ceux de l\'autre, envoyer',
      () => this.synchronise(true));
    this.addRibbonIcon('sparkles', en ? 'Claude session (/session): merge, handle feedback, translate, share'
                                      : 'Séance Claude (/seance) : fusionner, traiter les retours, traduire, partager',
      () => this.seance());
    this.addCommand({ id: 'synchroniser', name: en ? 'Sync' : 'Synchroniser', callback: () => this.synchronise(true) });
    this.addCommand({ id: 'seance', name: en ? 'Claude session (/session)' : 'Séance Claude (/seance)', callback: () => this.seance() });
    this.etat = this.addStatusBarItem();
    this.etat.addClass('mod-clickable');
    this.etat.addEventListener('click', () => this.synchronise(true));
    this.app.workspace.onLayoutReady(() => setTimeout(() => this.recupere(), 1500));
    // aucune note ouverte (premier lancement) : ouvrir la page d'accueil
    this.app.workspace.onLayoutReady(() => {
      if (this.app.workspace.getActiveFile()) return;
      const h = this.app.vault.getAbstractFileByPath('HOME.md');
      if (h) this.app.workspace.getLeaf(false).openFile(h);
    });
    this.app.workspace.onLayoutReady(() => this.installeBarres());
    this.registerEvent(this.app.workspace.on('layout-change', () => this.installeBarres()));
    this.registerEvent(this.app.workspace.on('active-leaf-change', () => this.installeBarres()));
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
      const m = (await this.app.vault.adapter.read('.lang')).match(/initials\s*=\s*(\w+)/);
      if (m && m[1] !== 'XX') return m[1];
    } catch (e) {}
    return null;
  }

  async gardeInitiales(ini) {
    let t = '';
    try { t = await this.app.vault.adapter.read('.lang'); } catch (e) {}
    if (/initials\s*=/.test(t)) t = t.replace(/initials\s*=.*/, 'initials=' + ini);
    else t = (t ? t.replace(/\s*$/, '\n') : 'lang=' + (this.anglais ? 'en' : 'fr') + '\n') + 'initials=' + ini + '\n';
    await this.app.vault.adapter.write('.lang', t);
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
    // ✓ et ✎ au bout de chaque paragraphe, élément de liste, ligne de tableau
    el.querySelectorAll('p, li, tr').forEach((b) => {
      if (b.closest('.callout') || b.closest('thead') || b.querySelector('th') || b.closest('.fo-survol')) return;
      if (b.tagName === 'LI' && b.querySelector('li, p')) return;
      if (b.tagName === 'P' && b.closest('li')) return;
      const t = texte(b);
      if (t.length < 2) return;
      const hote = b.tagName === 'TR' ? b.lastElementChild : b;
      if (!hote) return;
      b.classList.add('fo-bloc');
      const s = createSpan({ cls: 'fo-survol' });
      hote.appendChild(s);
      this.bouton(s, '✓', en ? 'Accept this line (validated)' : 'Accepter cette ligne (validée)', 'fo-ok',
        () => this.accepteLigne(fichier, ctx, el, t));
      this.bouton(s, '✎', en ? 'Correct / ask about this line' : 'Corriger / demander sur cette ligne', 'fo-crayon',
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
        const te = ecrase(t);
        if (ouv.some((x) => ecrase(x).length > 3 && te.startsWith(ecrase(x)))) b.classList.add('fo-a-corriger');
      });
    });
  }

  // ✓ sur une ligne : statut à valider → validé ; texte vert → accepté ;
  // sinon on ajoute la pastille #statut/valide en fin de ligne.
  async accepteLigne(fichier, ctx, el, t) {
    const en = this.anglais, info = ctx.getSectionInfo(el);
    if (!info) { new Notice('Section introuvable / section not found'); return; }
    const cle = ecrase(t).slice(0, 25);
    let msg = null;
    await this.app.vault.process(fichier, (data) => {
      const L = data.split('\n');
      let k = -1;
      for (let i = info.lineStart; i <= info.lineEnd; i++) {
        const e = ecrase(md2txt(L[i]));
        if (e && (e.startsWith(cle) || (cle.length > 8 && e.includes(cle)))) { k = i; break; }
      }
      if (k < 0) { msg = en ? 'Line not found.' : 'Ligne introuvable.'; return data; }
      const avant = L[k];
      L[k] = L[k].replace(/#statut\/(propose|incertain|a-etudier)(?![\w\/-])/g, '#statut/valide')
                 .replace(/<span class="corrige"[^>]*>([\s\S]*?)<\/span>/g, '$1');
      if (L[k] === avant) {
        if (/#statut\/valide/.test(L[k])) { msg = en ? 'Already validated.' : 'Déjà validée.'; return data; }
        L[k] = /\|\s*$/.test(L[k]) ? L[k].replace(/\s*\|\s*$/, ' #statut/valide |') : L[k].replace(/\s*$/, ' #statut/valide');
      }
      msg = en ? 'Accepted.' : 'Acceptée.';
      return L.join('\n');
    });
    new Notice(msg);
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

  // ---------- 4. Barre d'actions : ✓ Accepter, ✎ Modifier ----------
  installeBarres() {
    this.app.workspace.iterateAllLeaves((leaf) => {
      const v = leaf.view;
      if (!v || v.getViewType() !== 'markdown' || v.containerEl.querySelector('.fo-barre')) return;
      const en = this.anglais;
      const actions = v.containerEl.querySelector('.view-header .view-actions');
      if (!actions) return;
      const barre = createDiv({ cls: 'fo-barre' });
      actions.prepend(barre);
      const mk = (txt, titre, cls, action) => {
        const b = barre.createEl('button', { text: txt, cls: 'fo-barre-btn ' + cls, attr: { title: titre } });
        b.addEventListener('mousedown', (e) => { e.preventDefault(); this.memoSel = this.selection(v); });
        b.addEventListener('click', (e) => { e.preventDefault(); action(v, this.memoSel); });
      };
      mk(en ? '✓ Accept card' : '✓ Accepter la fiche',
        en ? 'Validate the reading and accept the corrections (green): of the selected passage, or of the whole card if nothing is selected'
           : 'Valider la lecture et accepter les corrections (vert) : du passage sélectionné, ou de toute la fiche si rien n\'est sélectionné',
        'fo-ok', (vw, sel) => this.accepteUI(vw, sel));
      mk(en ? '✎ Comment card' : '✎ Commenter la fiche',
        en ? 'Request a correction, ask, or add a note: about the selected passage, or the whole card if nothing is selected'
           : 'Demander une correction, poser une question ou ajouter une note : sur le passage sélectionné, ou sur toute la fiche si rien n\'est sélectionné',
        'fo-crayon', (vw, sel) => this.modifieUI(vw, sel));
    });
  }

  // texte sélectionné (lecture) ou ligne du curseur (édition)
  selection(v) {
    if (v.getMode && v.getMode() === 'source' && v.editor) {
      return { texte: v.editor.getSelection(), ligne: v.editor.getCursor('from').line };
    }
    const s = window.getSelection();
    if (s && s.rangeCount && !s.isCollapsed && v.containerEl.contains(s.anchorNode)) return { texte: s.toString(), ligne: null };
    return null;
  }

  // ligne Markdown visée et étendue de son bloc
  repereLigne(lignes, sel) {
    let i = null;
    if (sel && sel.ligne != null && (sel.texte || '').trim() === '' ) i = sel.ligne;
    if (sel && sel.texte && sel.texte.trim()) {
      const k = ecrase(sel.texte.split('\n').find((x) => ecrase(x).length > 2) || sel.texte);
      for (const n of [40, 20, 10]) {
        const cle = k.slice(0, n);
        if (cle.length < 3) continue;
        i = lignes.findIndex((l) => ecrase(md2txt(l)).includes(cle));
        if (i >= 0) break;
      }
      if (i < 0) i = sel.ligne != null ? sel.ligne : null;
    }
    if (i == null || i < 0) return null;
    const vide = (l) => l.trim() === '' || /^#{1,6}\s/.test(l);
    let a = i, b = i;
    if (lignes[i].trim().startsWith('|')) {
      while (a > 0 && lignes[a - 1].trim().startsWith('|')) a--;
      while (b < lignes.length - 1 && lignes[b + 1].trim().startsWith('|')) b++;
      return { i, a, b, debut: i };            // une ligne de tableau : elle-même
    }
    while (a > 0 && !vide(lignes[a - 1])) a--;
    while (b < lignes.length - 1 && !vide(lignes[b + 1])) b++;
    let debut = a;                               // élément de liste : sa propre ligne
    for (let k = i; k >= a; k--) if (/^\s*(?:[-*+]|\d+\.)\s/.test(lignes[k])) { debut = k; break; }
    return { i, a: debut, b, debut, blocA: a };
  }

  async accepteUI(v, sel) {
    const f = v.file, en = this.anglais;
    if (!f) return;
    const L = (await this.app.vault.read(f)).split('\n');
    const c = this.repereLigne(L, sel);
    let a = 0, b = L.length - 1, seulStatut = null;
    if (c) {
      a = L[c.i].trim().startsWith('|') ? c.i : c.a; b = L[c.i].trim().startsWith('|') ? c.i : c.b;
    } else {
      seulStatut = L.findIndex((l) => /^\*\*Statut\*\*/.test(l));
    }
    const reS = /#statut\/(propose|incertain|a-etudier)(?![\w\/-])/g;
    const reC = /<span class="corrige"[^>]*>([\s\S]*?)<\/span>/g;
    let nS = 0, nC = 0;
    for (let k = a; k <= b; k++) {
      if (seulStatut == null || k === seulStatut) nS += (L[k].match(reS) || []).length;
      nC += (L[k].match(reC) || []).length;
    }
    if (!nS && !nC) { new Notice(en ? 'Nothing to accept here.' : 'Rien à accepter ici.'); return; }
    const quoi = c ? (en ? 'Selected passage' : 'Passage sélectionné') : (en ? 'Whole card' : 'Toute la fiche');
    const det = [];
    if (nS) det.push((en ? 'status → validated: ' : 'statut → validé : ') + nS);
    if (nC) det.push((en ? 'corrections accepted (green text becomes normal): ' : 'corrections acceptées (le vert redevient normal) : ') + nC);
    new Confirmation(this.app, (en ? 'Accept — ' : 'Accepter — ') + quoi, det, async () => {
      await this.app.vault.process(f, (data) => {
        const M = data.split('\n');
        for (let k = a; k <= b; k++) {
          if (seulStatut == null || k === seulStatut) M[k] = M[k].replace(reS, '#statut/valide');
          M[k] = M[k].replace(reC, '$1');
        }
        return M.join('\n');
      });
      new Notice(en ? 'Accepted.' : 'Accepté.');
    }, en).open();
  }

  async modifieUI(v, sel) {
    const f = v.file, en = this.anglais;
    if (!f) return;
    const L = (await this.app.vault.read(f)).split('\n');
    const c = this.repereLigne(L, sel);
    let apres, court = null;
    if (c) {
      const t = md2txt(L[c.debut]);
      court = t.length > 70 ? t.slice(0, 70).replace(/\s+\S*$/, '') + '…' : t;
      apres = c.b;
    } else {
      const st = L.findIndex((l) => /^\*\*Statut\*\*/.test(l));
      apres = st >= 0 ? st : Math.max(0, L.findIndex((l) => /^#\s/.test(l)));
    }
    new FenetreCorrection(this.app, {
      anglais: en, extrait: court || (en ? 'the whole card' : 'toute la fiche'), initiales: await this.initiales(),
      envoie: async (type, t, ini) => {
        if (!(await this.initiales())) await this.gardeInitiales(ini);
        const sujet = court ? `« ${court} »` : (en ? 'the whole card' : 'la fiche entière');
        const titre = `> [!${type}] (${ini}) ${en ? 'about' : 'à propos de'} : ${sujet}`;
        await this.app.vault.process(f, (data) => {
          const M = data.split('\n');
          M.splice(apres + 1, 0, '', titre, ...t.split('\n').map((l) => '> ' + l), '');
          return M.join('\n').replace(/\n{3,}/g, '\n\n');
        });
        new Notice(en ? 'Saved. Your Claude will handle it at the next /session.'
                      : 'Enregistré. Claude le traitera à la prochaine /seance.');
      },
    }).open();
  }

  // ---------- 5. Synchronisation (git) et séance Claude ----------
  racine() { return this.app.vault.adapter.getBasePath ? this.app.vault.adapter.getBasePath() : null; }

  git(args) {
    const { execFile } = require('child_process');
    return new Promise((ok) => execFile('git', args, { cwd: this.racine(), timeout: 60000 },
      (err, out, errout) => ok({ code: err ? (err.code || 1) : 0, out: (out || '').trim(), err: (errout || '').trim() })));
  }

  montre(txt) { if (this.etat) this.etat.setText(txt); }

  async conflitEnCours() {
    const fs = require('fs'), path = require('path'), g = path.join(this.racine(), '.git');
    return ['rebase-merge', 'rebase-apply', 'MERGE_HEAD'].some((x) => fs.existsSync(path.join(g, x)));
  }

  // au lancement : récupérer seulement (rien n'est envoyé)
  async recupere() {
    const en = this.anglais;
    if (!this.racine() || await this.conflitEnCours()) return;
    const av = (await this.git(['rev-parse', 'HEAD'])).out;
    const r = await this.git(['pull', '--rebase', '--autostash']);
    if (r.code) { await this.git(['rebase', '--abort']); this.montre(en ? '⚠ sync: conflict' : '⚠ synchro : conflit'); return; }
    const n = (await this.git(['rev-list', '--count', av + '..HEAD'])).out;
    this.montre((en ? '⟳ up to date' : '⟳ à jour') + (n && n !== '0' ? (en ? ` (+${n} received)` : ` (+${n} reçus)`) : ''));
    if (n && n !== '0') new Notice(en ? `${n} update(s) received from the other side.` : `${n} mise(s) à jour reçue(s) de l'autre côté.`);
  }

  async synchronise(bavard) {
    const en = this.anglais;
    if (!this.racine()) { new Notice('Desktop only.'); return; }
    if (this.occupe) return;
    this.occupe = true;
    try {
      this.montre(en ? '⟳ syncing…' : '⟳ synchro…');
      if (await this.conflitEnCours()) {
        new Notice(en ? 'A merge is in progress: start a Claude session (✦) to finish it.'
                      : 'Une fusion est en cours : lance une séance Claude (✦) pour la terminer.', 10000);
        this.montre(en ? '⚠ merge in progress' : '⚠ fusion en cours'); return;
      }
      const ini = (await this.initiales()) || 'XX';
      await this.git(['add', '-A']);
      const local = (await this.git(['diff', '--cached', '--name-only'])).out.split('\n').filter(Boolean);
      if (local.length) {
        const r = await this.git(['commit', '-m', `Retours (${ini}) depuis Obsidian : ${local.length} fichier(s)`]);
        if (r.code) { new Notice('git commit : ' + r.err.slice(0, 200), 10000); return; }
      }
      const av = (await this.git(['rev-parse', 'HEAD'])).out;
      const p = await this.git(['pull', '--rebase', '--autostash']);
      if (p.code) {
        await this.git(['rebase', '--abort']);
        new Notice(en ? 'You both changed the same lines. Your work is saved locally; start a Claude session (✦): it merges by keeping both contributions.'
                      : 'Vous avez modifié les mêmes lignes tous les deux. Ton travail est enregistré localement ; lance une séance Claude (✦) : elle fusionne en gardant les deux apports.', 15000);
        this.montre(en ? '⚠ conflict: session needed' : '⚠ conflit : séance nécessaire'); return;
      }
      const recus = (await this.git(['rev-list', '--count', av + '..HEAD'])).out;
      const pu = await this.git(['push']);
      if (pu.code) { new Notice((en ? 'Send failed: ' : 'Envoi impossible : ') + pu.err.slice(0, 200), 15000); this.montre('⚠ push'); return; }
      const msg = (en ? `Synced: ${local.length} file(s) sent, ${recus} update(s) received.`
                      : `Synchronisé : ${local.length} fichier(s) envoyé(s), ${recus} mise(s) à jour reçue(s).`);
      if (bavard) new Notice(msg);
      this.montre(en ? '⟳ up to date' : '⟳ à jour');
    } finally { this.occupe = false; }
  }

  seance() {
    const en = this.anglais, dir = this.racine();
    if (!dir) return;
    const { spawn } = require('child_process');
    const lance = (cmd, args) => { const c = spawn(cmd, args, { cwd: dir, detached: true, stdio: 'ignore' }); c.on('error', () => this.seanceManuelle()); c.unref(); };
    if (process.platform === 'darwin') {
      lance('osascript', ['-e', `tell application "Terminal" to do script "cd '${dir}' && claude /session"`, '-e', 'tell application "Terminal" to activate']);
    } else if (process.platform === 'win32') {
      lance('cmd.exe', ['/c', 'start', 'cmd', '/k', `cd /d "${dir}" && claude /session`]);
    } else if (process.env.FLATPAK_ID) {
      // en flatpak : le lien est déclaré par tools/install_session.sh
      require('electron').shell.openExternal('flamels-opus-seance://run').catch(() => this.seanceManuelle());
    } else {
      lance(require('path').join(dir, 'tools', 'session.sh'), []);
    }
    new Notice(en ? 'Opening a Claude session in a terminal…' : 'Ouverture d\'une séance Claude dans un terminal…');
  }

  seanceManuelle() {
    new Notice(this.anglais ? 'Could not open a terminal. Run, in the study folder: claude /session  (Linux, once: tools/install_session.sh)'
                            : 'Impossible d\'ouvrir un terminal. Lance, dans le dossier de l\'étude : claude /seance  (Linux, une fois : tools/install_session.sh)', 15000);
  }

  async lisLangue() {
    try {
      const t = await this.app.vault.adapter.read('.lang');
      const m = t.match(/lang\s*=\s*(\w+)/);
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
