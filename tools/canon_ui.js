    // =========================================================================
    // CANON FILTER (staging only): tools/canon_ui.js, injected by tools/canon_build.py.
    // Lists and sources: docs/CANON_FILTER.md. The ids name Old Testament books beyond the 66;
    // the page only acts on the books it links or quotes (1en, 2en, 3en, 1mac, 2mac, wis).
    // Protestant (66 books) is the primary setting and the default for new visitors; a saved choice always wins.
    // The choice is kept in its own localStorage key, so saved progress and backups are unchanged.
    // =========================================================================
    const CANON_KEY = 'cts-canon-v1';
    const CANON_OPTIONS = [
      { id: 'protestant', label: 'Protestant (66 books)' },
      { id: 'catholic', label: 'Catholic (66 + the deuterocanonical books)' },
      { id: 'orthodox', label: 'Eastern Orthodox (the Catholic books + 1 Esdras, 3 Maccabees, Prayer of Manasseh, Psalm 151; 4 Maccabees as an appendix)' },
      { id: 'ethiopian', label: 'Ethiopian Orthodox (adds 1 Enoch, Jubilees and other books)' },
      { id: 'all', label: 'Show everything' }
    ];
    const CANON_CATHOLIC = ['tob', 'jdt', 'addesth', '1mac', '2mac', 'wis', 'sir', 'bar', 'lje', 'adddan'];
    const CANON_SETS = {
      protestant: [],
      catholic: CANON_CATHOLIC,
      orthodox: CANON_CATHOLIC.concat(['1esd', '3mac', 'prman', 'ps151', '4mac']),
      // Ethiopian broader canon as described by the EOTC and Cowley (1974); its three books of Meqabyan are not 1-4 Maccabees.
      ethiopian: ['1en', 'jub', 'tob', 'jdt', 'addesth', 'wis', 'sir', 'bar', 'lje', 'adddan', '1esd', '4ezra', 'prman', 'ps151', 'meq'],
      all: null
    };
    const CANON_BOOK_NAMES = { '1en': '1 Enoch', '2en': '2 Enoch', '3en': '3 Enoch', '1mac': '1 Maccabees', '2mac': '2 Maccabees', 'wis': 'Wisdom of Solomon' };
    var CANON = (function () {
      try { const v = localStorage.getItem(CANON_KEY); if (CANON_OPTIONS.some((o) => o.id === v)) return v; } catch (e) { /* storage blocked */ }
      return 'protestant';
    })();
    function canonHas(bk) {
      if (!bk) return true;
      const set = CANON_SETS[CANON || 'all'];
      return !set || set.includes(bk);
    }
    function canonKeyShow(kind) {
      return ERAS.some((e) => (e._allBlocks || e.blocks).some((b) => b.canon === kind && canonHas(CANON_BLOCK_BOOK[b.id])));
    }
    function canonItem(it) { return canonHas(it && it.bk); }
    function canonApply() {
      ERAS.forEach((e) => {
        if (!e._allBlocks) e._allBlocks = e.blocks.slice();
        e.blocks = e._allBlocks.filter((b) => canonHas(CANON_BLOCK_BOOK[b.id]));
      });
      TRACKED_BLOCKS.length = 0;
      ALL_BLOCKS.forEach((x) => { if (!x.block.optional && canonHas(CANON_BLOCK_BOOK[x.block.id])) TRACKED_BLOCKS.push(x); });
      THREADS.forEach((t) => {
        if (!t._allNodes) t._allNodes = t.nodes.slice();
        t.nodes = t._allNodes.filter((n) => canonHas(CANON_THREAD_BOOK[n.ref]));
      });
      document.documentElement.setAttribute('data-canon', CANON);
    }
    function canonHiddenBooks() {
      const seen = [];
      Object.values(CANON_BLOCK_BOOK).concat(Object.values(CANON_THREAD_BOOK)).forEach((bk) => { if (!canonHas(bk) && !seen.includes(bk)) seen.push(bk); });
      return seen.map((bk) => CANON_BOOK_NAMES[bk] || bk);
    }
    function canonStatus() {
      if (CANON === 'all') return 'Showing every reading on the site, including 2 Enoch and 3 Enoch.';
      const hidden = canonHiddenBooks();
      let txt = hidden.length ? `Readings and quoted passages hidden in this setting: ${hidden.join(', ')}.` : 'Nothing is hidden in this setting.';
      if (CANON === 'ethiopian') txt += ' The Ethiopian books called Maccabees (Meqabyan) are different works from 1–2 Maccabees, so those readings are hidden here.';
      return txt;
    }
    function canonSelectHtml(id, cls) {
      return `<select id="${id}" class="canon-select ${cls}">${CANON_OPTIONS.map((o) => `<option value="${o.id}"${o.id === CANON ? ' selected' : ''}>${o.label}</option>`).join('')}</select>`;
    }
    function canonPickerHtml(where) {
      if (where === 'plan') {
        return `<div class="canon-pick canon-pick-plan"><label for="canonPick-plan" class="font-semibold text-stone-700">Your canon:</label> ${canonSelectHtml('canonPick-plan', 'canon-select-sm')}<p class="canon-status">${canonStatus()}</p></div>`;
      }
      return `<h3 class="text-sm font-semibold text-stone-900"><label for="canonPick-start">Your canon</label></h3>
        <p class="mt-1.5 text-sm leading-relaxed text-stone-700">Christian traditions differ on which books belong in the Old Testament. Choose a setting to show the readings and quoted passages for that canon. The studio starts with the Protestant canon (66 books); the other settings add the books those traditions read. History in the 400-Year Context stays visible in every setting, and your saved progress is kept when you switch. 2 Enoch and 3 Enoch are not in any church’s canon, so they appear only under Show everything. The setting is a display choice and makes no judgment about any tradition.</p>
        <div class="mt-2">${canonSelectHtml('canonPick-start', '')}</div>
        <p class="canon-status mt-1.5 text-xs leading-relaxed text-stone-600">${canonStatus()}</p>`;
    }
    function canonGuideHiddenHtml(guides) {
      const names = [];
      guides.forEach((g) => { const n = CANON_BOOK_NAMES[g.bk] || g.bk; if (g.bk && !names.includes(n)) names.push(n); });
      return `<p class="ti-later canon-guide-hidden">The Think it through guide for this section is built on ${names.join(', ')}, which is not in the canon you selected. Choose a canon that includes it, or Show everything, to see it.</p>`;
    }
    function canonRenderStart() {
      const wrap = document.getElementById('canonPickStartWrap');
      if (wrap) wrap.innerHTML = canonPickerHtml('start');
    }
    function canonSet(v, fromId) {
      if (!CANON_OPTIONS.some((o) => o.id === v) || v === CANON) return;
      CANON = v;
      try { localStorage.setItem(CANON_KEY, v); } catch (e) { /* storage blocked: the choice lasts for this visit */ }
      canonApply();
      renderAll();
      canonRenderStart();
      if (typeof renderGoDeeper === 'function') renderGoDeeper();
      const pe = document.getElementById('promptEraSelect');
      if (pe) pe.dispatchEvent(new Event('change'));
      if (fromId) { const el = document.getElementById(fromId); if (el) el.focus(); }
    }
    function canonInit() {
      canonRenderStart();
      document.addEventListener('change', (e) => {
        const t = e.target;
        if (t && t.classList && t.classList.contains('canon-select')) canonSet(t.value, t.id);
      });
    }
