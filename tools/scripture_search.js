
    // =========================================================================
    // SCRIPTURE SEARCH (tools/scripture_search.js + tools/scripture_search.css; gated by SEARCH_LIVE in build_preview.py; staging only)
    // Full-text and reference search across all 11 bundles in scripture/<bundle>.json (the same files, and the same in-memory cache readerCache,
    // as the in-site reader). Nothing is fetched until the first search; then only the bundles the chosen scope / section needs.
    //   Reference lookup: "John 3:16", "Ps 23", "1 Macc 2:15", "Gen 1:1-5", "Song of Solomon 2:1", "Romans 8", "1 Enoch 1" ... shows the passage.
    //   Keyword search: all words (default), "quoted phrases", or Exact phrase; trailing * is a prefix wildcard. Whole words, accent / case blind.
    // Two places, one engine: a modal opened from the Tab 1 "Search Scripture" button (or Ctrl/Cmd+K) and an embedded card at the top of Tab 5.
    // Scope defaults to the reader's canon setting (CANON / canonHas from the canon filter); "All canons" adds everything.
    // "Read here" opens the existing reader (readerOpen) on a virtual one-chapter block; virtual blocks never touch reading status or saved progress.
    // "Timeline" finds the reading block that covers the chapter (readerPassages) and scrolls Tab 1 to it.
    // Texts: BSB (66 books), WEB (deuterocanonical), R. H. Charles 1917 and Morfill & Charles 1896 (1 and 2 Enoch). Scripture text is never altered.
    // =========================================================================
    const SCR = { proc: {}, loading: {}, insts: [], modal: null, modalInst: null, prev: null, bmap: null, virt: {}, pending: null };
    const SCR_BUNDLES = ['pentateuch-1', 'pentateuch-2', 'history-1', 'history-2', 'wisdom', 'major-prophets', 'minor-prophets', 'gospels-acts', 'epistles-revelation', 'deuterocanon', 'extra-canonical'];
    const SCR_CANON_CODE = { '1-maccabees': '1mac', '2-maccabees': '2mac', 'wisdom-of-solomon': 'wis', '1-enoch': '1en', '2-enoch': '2en' };
    const SCR_CANON_SHORT = { protestant: 'Protestant', catholic: 'Catholic', orthodox: 'Eastern Orthodox', ethiopian: 'Ethiopian Orthodox', all: 'Show everything' };
    const SCR_PAGE = 50;
    const SCR_TOK = /[\p{L}\p{N}\p{M}]+/gu;
    const SCR_BOOKS = Object.keys(READER_INDEX).sort((a, b) => (SCR_BUNDLES.indexOf(READER_INDEX[a][0]) - SCR_BUNDLES.indexOf(READER_INDEX[b][0])));  // stable: bundle order, then file order
    function scrEsc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
    function scrTokNorm(w) { return w.normalize('NFD').replace(/\p{M}+/gu, '').toLowerCase(); }
    function scrToks(t) { return (String(t).match(SCR_TOK) || []).map(scrTokNorm); }
    function scrNorm(t) { return ' ' + scrToks(t).join(' ') + ' '; }
    function scrSection(slug) { const b = READER_INDEX[slug][0]; return b === 'deuterocanon' ? 'deutero' : b === 'extra-canonical' ? 'extra' : (b === 'gospels-acts' || b === 'epistles-revelation') ? 'nt' : 'ot'; }
    function scrChLabel(slug, ch) { return (READER_INDEX[slug][1] === 'Psalms' ? 'Psalm ' : READER_INDEX[slug][1] + ' ') + ch; }
    function scrInCanon(slug) { const c = SCR_CANON_CODE[slug]; return !c || (typeof canonHas === 'function' ? canonHas(c) : true); }
    function scrCanonName() { return SCR_CANON_SHORT[typeof CANON !== 'undefined' ? CANON : 'protestant'] || 'Protestant'; }
    function scrBadge(slug) {
      const s = scrSection(slug);
      return s === 'deutero' ? '<span class="scr-badge scr-b-deutero">Deuterocanonical</span>' : s === 'extra' ? '<span class="scr-badge scr-b-extra">Extra-canonical</span>' : '';
    }
    function scrTrChip(tr) { return tr && tr !== 'BSB' ? '<span class="scr-tr" title="Translation">' + scrEsc(tr) + '</span>' : ''; }

    // ---- book names and abbreviations -> slug ----
    const SCR_ALIASES = {
      'genesis': ['gen', 'ge', 'gn'], 'exodus': ['ex', 'exod', 'exo'], 'leviticus': ['lev', 'le', 'lv'], 'numbers': ['num', 'nu', 'nm', 'nb'], 'deuteronomy': ['deut', 'dt', 'de'],
      'joshua': ['josh', 'jos', 'jsh'], 'judges': ['judg', 'jdg', 'jg'], 'ruth': ['ru', 'rth'], '1-samuel': ['1 sam', '1 sa', '1 sm', '1s'], '2-samuel': ['2 sam', '2 sa', '2 sm', '2s'],
      '1-kings': ['1 kgs', '1 ki', '1 kin', '1k'], '2-kings': ['2 kgs', '2 ki', '2 kin', '2k'], '1-chronicles': ['1 chron', '1 chr', '1 ch'], '2-chronicles': ['2 chron', '2 chr', '2 ch'],
      'ezra': ['ezr'], 'nehemiah': ['neh', 'ne'], 'esther': ['est', 'esth'], 'job': ['jb'], 'psalms': ['ps', 'psa', 'psalm', 'pss', 'psm'], 'proverbs': ['prov', 'pro', 'prv', 'pr'],
      'ecclesiastes': ['eccl', 'eccles', 'ecc', 'qoh', 'qoheleth'], 'song-of-songs': ['song', 'songs', 'song of solomon', 'song of sol', 'sos', 'sg', 'canticles', 'cant', 'canticle of canticles'],
      'isaiah': ['isa', 'is'], 'jeremiah': ['jer'], 'lamentations': ['lam'], 'ezekiel': ['ezek', 'eze', 'ezk'], 'daniel': ['dan', 'dn'], 'hosea': ['hos'], 'joel': ['jl', 'joe'], 'amos': ['am'],
      'obadiah': ['obad', 'ob'], 'jonah': ['jon', 'jnh'], 'micah': ['mic'], 'nahum': ['nah', 'na'], 'habakkuk': ['hab'], 'zephaniah': ['zeph', 'zep'], 'haggai': ['hag'], 'zechariah': ['zech', 'zec'], 'malachi': ['mal'],
      'matthew': ['matt', 'mt', 'mat'], 'mark': ['mrk', 'mk', 'mr'], 'luke': ['lk', 'luk'], 'john': ['jn', 'jhn'], 'acts': ['act', 'ac', 'acts of the apostles'], 'romans': ['rom', 'ro', 'rm'],
      '1-corinthians': ['1 cor', '1 co'], '2-corinthians': ['2 cor', '2 co'], 'galatians': ['gal', 'ga'], 'ephesians': ['eph'], 'philippians': ['phil', 'php', 'pp'], 'colossians': ['col'],
      '1-thessalonians': ['1 thess', '1 thes', '1 th'], '2-thessalonians': ['2 thess', '2 thes', '2 th'], '1-timothy': ['1 tim', '1 ti'], '2-timothy': ['2 tim', '2 ti'], 'titus': ['tit'],
      'philemon': ['phlm', 'phm', 'philem'], 'hebrews': ['heb'], 'james': ['jas', 'jm'], '1-peter': ['1 pet', '1 pe', '1 pt'], '2-peter': ['2 pet', '2 pe', '2 pt'],
      '1-john': ['1 jn', '1 jhn', '1 jo'], '2-john': ['2 jn', '2 jhn', '2 jo'], '3-john': ['3 jn', '3 jhn', '3 jo'], 'jude': ['jud'], 'revelation': ['rev', 're', 'revelations', 'rv', 'revelation of john', 'apocalypse'],
      '1-maccabees': ['1 macc', '1 mac', '1 ma', '1 maccabees'], '2-maccabees': ['2 macc', '2 mac', '2 ma', '2 maccabees'], 'wisdom-of-solomon': ['wis', 'wisdom', 'wisd', 'wisdom of solomon', 'book of wisdom'],
      '1-enoch': ['enoch', '1 en', '1 enoch', 'ethiopic enoch', 'book of enoch'], '2-enoch': ['2 en', '2 enoch', 'slavonic enoch', 'secrets of enoch']
    };
    // Books people may ask for that are not in the Studio's text files (so the answer is honest, not a silent keyword search)
    const SCR_NOT_HERE = { 'tobit': 'Tobit', 'tob': 'Tobit', 'judith': 'Judith', 'jdt': 'Judith', 'sirach': 'Sirach', 'sir': 'Sirach', 'ecclesiasticus': 'Sirach', 'ben sira': 'Sirach', 'baruch': 'Baruch', 'bar': 'Baruch',
      'letter of jeremiah': 'Letter of Jeremiah', 'jubilees': 'Jubilees', 'jub': 'Jubilees', '3 enoch': '3 Enoch', '1 esdras': '1 Esdras', '2 esdras': '2 Esdras', '4 ezra': '4 Ezra', '3 maccabees': '3 Maccabees', '3 macc': '3 Maccabees',
      '4 maccabees': '4 Maccabees', '4 macc': '4 Maccabees', 'prayer of manasseh': 'Prayer of Manasseh', 'additions to esther': 'Additions to Esther', 'susanna': 'Susanna', 'bel and the dragon': 'Bel and the Dragon' };
    function scrBookKey(s) {
      s = String(s).toLowerCase().replace(/[.’']/g, '').replace(/\s+/g, ' ').trim();
      s = s.replace(/^the book of /, '').replace(/^book of /, '');
      s = s.replace(/^(?:i|1st|first)\s+(?=[a-z])/, '1 ').replace(/^(?:ii|2nd|second)\s+(?=[a-z])/, '2 ').replace(/^(?:iii|3rd|third)\s+(?=[a-z])/, '3 ');
      return s.replace(/^([1-3])(?=[a-z])/, '$1 ');
    }
    const SCR_BOOK_MAP = (function () {
      const m = {};
      SCR_BOOKS.forEach((slug) => { m[scrBookKey(READER_INDEX[slug][1])] = slug; m[scrBookKey(slug.replace(/-/g, ' '))] = slug; });
      Object.keys(SCR_ALIASES).forEach((slug) => { if (READER_INDEX[slug]) SCR_ALIASES[slug].forEach((a) => { m[scrBookKey(a)] = slug; }); });
      return m;
    })();
    // Returns null (not a reference), or { slug | missing, ch, chEnd, v, vEnd, bookOnly }
    function scrParseRef(q) {
      const s = String(q).toLowerCase().replace(/[–—‑−]/g, '-').replace(/\s+/g, ' ').trim();
      if (!s || /["“”]/.test(s)) return null;
      const m = s.match(/^(.*?)\s*(\d+)(?:\s*:\s*(\d+)(?:\s*-\s*(\d+))?|\s*-\s*(\d+))?$/);
      if (!m) {
        const k = scrBookKey(s);
        if (SCR_BOOK_MAP[k] && k.length >= 3) return { slug: SCR_BOOK_MAP[k], bookOnly: true };
        return null;
      }
      const key = scrBookKey(m[1]); if (!key) return null;
      const slug = SCR_BOOK_MAP[key];
      if (!slug) return SCR_NOT_HERE[key] ? { missing: SCR_NOT_HERE[key], ch: +m[2] } : null;
      const nch = READER_INDEX[slug][2];
      let ch = +m[2], chEnd = 0, v = 0, vEnd = 0;
      if (m[3]) { v = +m[3]; vEnd = m[4] ? +m[4] : 0; }
      else if (m[5]) { chEnd = +m[5]; }
      if (nch === 1 && !m[3] && (ch > 1 || chEnd)) { v = ch; vEnd = chEnd; chEnd = 0; ch = 1; }  // Jude 3, Obadiah 5-7
      return { slug, ch, chEnd, v, vEnd };
    }

    // ---- loading (shares readerCache with the reader, so a bundle is downloaded at most once) ----
    function scrLoad(bundle) {
      if (SCR.proc[bundle]) return Promise.resolve(SCR.proc[bundle]);
      if (SCR.loading[bundle]) return SCR.loading[bundle];
      if (!readerCache[bundle]) {
        readerCache[bundle] = fetch('scripture/' + bundle + '.json').then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
          .catch((err) => { delete readerCache[bundle]; throw err; });
      }
      SCR.loading[bundle] = readerCache[bundle].then((d) => {
        const books = {};
        Object.keys(d.books).forEach((slug) => {
          const bk = d.books[slug], meta = d.translations[bk.tr] || {}, para = bk.format === 'paragraphs', rows = [];
          Object.keys(bk.chapters).map(Number).sort((a, b) => a - b).forEach((c) => {
            bk.chapters[String(c)].forEach((it, i) => {
              const t = typeof it === 'string' ? it : it.t; if (!t) return;
              rows.push({ slug, c, v: para ? 0 : (typeof it === 'string' ? i + 1 : (it.v != null ? it.v : i + 1)), p: para ? i + 1 : 0, t, n: scrNorm(t), tr: bk.tr });
            });
          });
          books[slug] = { slug, bk, meta, rows, para };
        });
        SCR.proc[bundle] = { books };
        delete SCR.loading[bundle];
        return SCR.proc[bundle];
      }).catch((e) => { delete SCR.loading[bundle]; throw e; });
      return SCR.loading[bundle];
    }

    // ---- query -> units (each a run of tokens, all of which must appear in order as whole words; the last may be a prefix) ----
    function scrUnits(q, mode) {
      const units = [];
      if (mode === 'phrase') { const t = scrToks(q.replace(/["“”„]/g, ' ').replace(/['’]s\b/g, '')); if (t.length) units.push({ tokens: t, prefix: /\*\s*["“”]?\s*$/.test(q) }); return units; }
      let rest = q.replace(/[“”„]/g, '"');
      rest = rest.replace(/"([^"]+)"/g, (m0, p) => { const t = scrToks(p.replace(/['’]s\b/g, '')); if (t.length) units.push({ tokens: t, prefix: false }); return ' '; }).replace(/"/g, ' ');
      rest.split(/\s+/).forEach((w) => {
        if (!w) return;
        const t = scrToks(w.replace(/['’]s$/i, '')); if (t.length) units.push({ tokens: t, prefix: /\*$/.test(w) });
      });
      return units;
    }
    function scrNeedle(u) { return ' ' + u.tokens.join(' ') + (u.prefix ? '' : ' '); }
    function scrRanges(text, units) {
      const toks = []; let m; const re = new RegExp(SCR_TOK.source, 'gu');
      while ((m = re.exec(text))) toks.push({ s: m.index, e: m.index + m[0].length, n: scrTokNorm(m[0]) });
      const rg = [];
      units.forEach((u) => {
        const k = u.tokens.length;
        for (let i = 0; i + k <= toks.length; i++) {
          let ok = true;
          for (let j = 0; j < k; j++) { const a = toks[i + j].n, b = u.tokens[j]; if (!(a === b || (j === k - 1 && u.prefix && a.startsWith(b)))) { ok = false; break; } }
          if (ok) rg.push([toks[i].s, toks[i + k - 1].e]);
        }
      });
      rg.sort((a, b) => a[0] - b[0]);
      const out = [];
      rg.forEach((r) => { const l = out[out.length - 1]; if (l && r[0] <= l[1]) l[1] = Math.max(l[1], r[1]); else out.push([r[0], r[1]]); });
      return out;
    }
    // Escaped HTML of the text with <mark> around matches; long texts are cut to a window around the first match.
    function scrSnippet(text, units) {
      text = String(text).replace(/\s*\n\s*/g, ' ');
      const rg = scrRanges(text, units); let ws = 0, we = text.length;
      if (text.length > 360 && rg.length) {
        ws = Math.max(0, rg[0][0] - 110); we = Math.min(text.length, ws + 340);
        if (ws > 0) { const sp = text.indexOf(' ', ws); if (sp > -1 && sp < rg[0][0]) ws = sp + 1; }
        if (we < text.length) { const sp = text.lastIndexOf(' ', we); if (sp > rg[0][0]) we = sp; }
      } else if (text.length > 360) we = 340;
      let out = '', pos = ws;
      rg.forEach((r) => {
        const s = Math.max(r[0], ws), e = Math.min(r[1], we); if (e <= s) return;
        out += scrEsc(text.slice(pos, s)) + '<mark>' + scrEsc(text.slice(s, e)) + '</mark>'; pos = e;
      });
      out += scrEsc(text.slice(pos, we));
      return (ws > 0 ? '… ' : '') + out + (we < text.length ? ' …' : '');
    }

    // ---- scope ----
    function scrAvail(scope, section) {
      return SCR_BOOKS.filter((s) => (scope === 'all' || scrInCanon(s)) && (section === 'all' || scrSection(s) === section));
    }
    function scrSectionLabel(k) { return { all: 'All sections', ot: 'Old Testament', nt: 'New Testament', deutero: 'Deuterocanonical', extra: 'Extra-canonical' }[k]; }

    // ---- timeline mapping: the reading block that covers a chapter (the reader's own passage parser reads each block's Bible Gateway query) ----
    function scrBlockMap() {
      if (SCR.bmap) return SCR.bmap;
      const m = {};
      if (typeof readerPassages === 'function') ERAS.forEach((era) => (era._allBlocks || era.blocks).forEach((b) => {
        const ps = readerPassages(b); if (!ps) return;
        ps.forEach((p) => p.chs.forEach((c) => { const k = p.slug + ':' + c; (m[k] = m[k] || []).push({ era, block: b }); }));
      }));
      return (SCR.bmap = m);
    }
    function scrBlockFor(slug, ch) {
      const l = scrBlockMap()[slug + ':' + ch]; if (!l) return null;
      return l.find((x) => typeof canonHas !== 'function' || canonHas(CANON_BLOCK_BOOK[x.block.id])) || null;
    }
    function scrGoTimeline(slug, ch) {
      const hit = scrBlockFor(slug, ch); if (!hit) return;
      scrCloseModal(false);
      state.activeTab = 'timeline'; state.selectedEraId = hit.era.id; saveState(); renderTabs(); renderEraRail(); renderEraDetail();
      window.scrollTo({ top: 0, behavior: 'auto' });
      setTimeout(() => {
        const el = document.getElementById('block-' + hit.block.id); if (!el) return;
        const bar = document.querySelector('.tts-tabbar'), pos = bar ? getComputedStyle(bar).position : '';
        const barH = (pos === 'sticky' || pos === 'fixed') ? bar.offsetHeight : 0;
        window.scrollTo({ top: Math.max(0, el.getBoundingClientRect().top + window.pageYOffset - barH - 16), behavior: ttsMotion() });
        el.focus({ preventScroll: true });
        el.classList.add('scr-flash'); setTimeout(() => el.classList.remove('scr-flash'), 3200);
        const live = document.getElementById('scrLive'); if (live) live.textContent = 'Showing ' + hit.block.ref + ' in ' + hit.era.shortTitle + ' on the Timeline.';
      }, 120);
    }

    // ---- Read here: the existing reader on a virtual one-chapter block (no reading status, no saved progress) ----
    (function () {
      const rb = readerBlock, ps = readerProgSave, ac = readerAutoComplete, rc = readerClose;
      readerBlock = function (id) { return SCR.virt[id] || rb(id); };
      readerProgSave = function () { if (reader.blockId && SCR.virt[reader.blockId]) { clearTimeout(reader.saveT); return; } return ps(); };
      readerAutoComplete = function () { if (reader.blockId && SCR.virt[reader.blockId]) return; return ac(); };
      readerClose = function () { const wasVirt = !!(reader.blockId && SCR.virt[reader.blockId]); if (SCR.modal) SCR.modal.inert = false; const r = rc.apply(this, arguments); if (wasVirt) scrAfterReader(); return r; };
    })();
    function scrAfterReader() { SCR.pending = null; }
    function scrReadHere(slug, ch, chEnd, v, vEnd, trigger) {
      if (typeof readerOpen !== 'function' || !READER_INDEX[slug]) return;
      const info = READER_INDEX[slug], name = info[1], end = chEnd && chEnd > ch ? chEnd : 0;
      const id = 'scr-' + slug + '-' + ch + (end ? '-' + end : '');
      const sec = scrSection(slug), canon = sec === 'deutero' ? 'deuterocanonical' : sec === 'extra' ? 'extra-canonical' : 'protestant';
      const ref = scrChLabel(slug, ch) + (end ? '–' + end : '') + (v ? ':' + v + (vEnd && vEnd > v ? '–' + vEnd : '') : '');
      const bgq = encodeURIComponent((name === 'Psalms' ? 'Psalm' : name) + ' ' + ch + (end ? '-' + end : ''));
      const links = sec === 'extra' ? [] : [{ label: 'Read ' + ref + ' on Bible Gateway (' + (sec === 'deutero' ? 'NRSVUE' : 'NLT') + ')', url: 'https://www.biblegateway.com/passage/?search=' + bgq + '&version=' + (sec === 'deutero' ? 'NRSVUE' : 'NLT') }];
      SCR.virt[id] = { id, ref, q: name + ' ' + ch + (end ? '-' + end : ''), canon, links, note: '', optional: false };
      SCR.pending = { id, ch, v, vEnd };
      readerOpen(id, trigger);
      if (!reader.el || reader.blockId !== id) { SCR.pending = null; return; }
      const prog = reader.el.querySelector('.rdr-prog'); if (prog) prog.hidden = true;
      const row = reader.el.querySelector('.rdr-foot-btns'); if (row) row.innerHTML = '<button type="button" class="rdr-close" data-rdr-close>Close</button>';
      if (SCR.modal && !SCR.modal.hidden && trigger && SCR.modal.contains(trigger)) SCR.modal.inert = true;
      let tries = 0;
      const iv = setInterval(() => {
        tries++;
        if (!reader.el || reader.blockId !== id) { clearInterval(iv); return; }
        const body = reader.el.querySelector('.rdr-body'); const first = v ? body.querySelector('#rdr-' + ch + '-' + v) : null;
        if (v && first) {
          clearInterval(iv);
          const top = first.getBoundingClientRect().top - body.getBoundingClientRect().top + body.scrollTop - 28;
          readerScrollTo(Math.max(0, Math.round(top)));
          for (let k = v; k <= (vEnd && vEnd > v ? vEnd : v); k++) { const e = body.querySelector('#rdr-' + ch + '-' + k); if (e) e.classList.add('scr-vhit'); }
          const live = reader.el.querySelector('.rdr-live'); if (live) live.textContent = 'Showing ' + ref + '.';
        } else if (tries > 80 || (!v && body.querySelector('.rdr-ch'))) clearInterval(iv);
      }, 80);
    }

    // ---- UI (one engine, any number of views: the Tab 1 modal and the Tab 5 card) ----
    function scrUiHtml(p) {
      return '<form class="scr-form" role="search" aria-label="Search Scripture" data-scr-form>' +
        '<label class="scr-lbl" for="' + p + '-q">Reference or words</label>' +
        '<div class="scr-inrow"><input id="' + p + '-q" class="scr-input" type="search" name="q" autocomplete="off" spellcheck="false" enterkeyhint="search" placeholder="John 3:16 · Psalm 23 · living water · &quot;fear not&quot;" aria-describedby="' + p + '-hint">' +
        '<button type="submit" class="scr-go">Search</button></div>' +
        '<div class="scr-filters">' +
          '<div class="scr-f"><label for="' + p + '-scope">Scope</label><select id="' + p + '-scope" data-scr-f="scope"></select></div>' +
          '<div class="scr-f"><label for="' + p + '-sec">Section</label><select id="' + p + '-sec" data-scr-f="section"></select></div>' +
          '<div class="scr-f"><label for="' + p + '-book">Book</label><select id="' + p + '-book" data-scr-f="book"></select></div>' +
          '<fieldset class="scr-f scr-mode"><legend>Match</legend><label><input type="radio" name="' + p + '-mode" value="all" checked> All words</label><label><input type="radio" name="' + p + '-mode" value="phrase"> Exact phrase</label></fieldset>' +
        '</div>' +
        '<p class="scr-hint" id="' + p + '-hint">Type a verse or chapter (<em>John 3:16</em>, <em>Ps 23</em>, <em>1 Macc 2:15</em>) or words. Use quotes for an exact phrase and * for word endings (<em>love*</em>).</p>' +
        '</form><p class="scr-status" role="status" aria-live="polite" data-scr-status></p><div class="scr-out" data-scr-out></div>';
    }
    function scrIntroHtml(inst) {
      const ex = ['John 3:16', 'Psalm 23', 'living water', '"fear not"', 'Wisdom 3:1', '1 Enoch 1'];
      return '<div class="scr-intro"><p class="scr-try">Try: ' + ex.map((e) => '<button type="button" class="scr-ex" data-scr-ex="' + scrEsc(e) + '">' + scrEsc(e) + '</button>').join(' ') + '</p>' +
        '<p class="scr-cover">Searches the 66 books (Berean Standard Bible), the deuterocanonical books 1–2 Maccabees and Wisdom of Solomon (World English Bible), and 1–2 Enoch (public-domain translations). Wording differs from the NLT links elsewhere on the site. Deuterocanonical and extra-canonical results are always tagged.</p></div>';
    }
    function scrMount(host, key) {
      const inst = { key, host, q: '', mode: 'all', scope: 'current', section: 'all', book: '', shown: SCR_PAGE, seq: 0, res: null, kind: '' };
      host.innerHTML = scrUiHtml(key);
      inst.input = host.querySelector('.scr-input'); inst.out = host.querySelector('[data-scr-out]'); inst.status = host.querySelector('[data-scr-status]');
      inst.out.innerHTML = scrIntroHtml(inst);
      host.querySelector('[data-scr-form]').addEventListener('submit', (e) => { e.preventDefault(); inst.shown = SCR_PAGE; inst.book = ''; scrSubmit(inst); });
      host.addEventListener('change', (e) => {
        const t = e.target; if (!t) return;
        if (t.name === key + '-mode') { inst.mode = t.value; if (inst.q && inst.kind !== 'ref') { inst.shown = SCR_PAGE; scrSubmit(inst); } return; }
        const f = t.getAttribute && t.getAttribute('data-scr-f'); if (!f) return;
        inst[f] = t.value; if (f !== 'book') inst.book = '';
        if (f === 'scope' && inst.section !== 'all' && !scrAvail(inst.scope, inst.section).length) inst.section = 'all';
        scrFilters(inst);
        if (inst.q && inst.kind !== 'ref') { inst.shown = SCR_PAGE; scrSubmit(inst); }
      });
      host.addEventListener('click', (e) => scrClick(inst, e));
      SCR.insts.push(inst); scrFilters(inst);
      return inst;
    }
    function scrFilters(inst) {
      const h = inst.host, canonLabel = scrCanonName();
      const sc = h.querySelector('[data-scr-f="scope"]'), se = h.querySelector('[data-scr-f="section"]'), bk = h.querySelector('[data-scr-f="book"]');
      sc.innerHTML = '<option value="current">Current canon (' + scrEsc(canonLabel) + ')</option><option value="all">All canons</option>'; sc.value = inst.scope;
      const secs = ['all', 'ot', 'nt', 'deutero', 'extra'].filter((k) => k === 'all' || scrAvail(inst.scope, k).length);
      if (!secs.includes(inst.section)) inst.section = 'all';
      se.innerHTML = secs.map((k) => '<option value="' + k + '">' + scrSectionLabel(k) + '</option>').join(''); se.value = inst.section;
      const books = scrAvail(inst.scope, inst.section);
      if (inst.book && !books.includes(inst.book)) inst.book = '';
      bk.innerHTML = '<option value="">All books (' + books.length + ')</option>' + books.map((s) => '<option value="' + s + '">' + scrEsc(READER_INDEX[s][1]) + (scrSection(s) === 'deutero' ? ' (Deuterocanonical)' : scrSection(s) === 'extra' ? ' (Extra-canonical)' : '') + '</option>').join(''); bk.value = inst.book;
    }
    function scrNum(n) { return n.toLocaleString('en-US'); }
    function scrMsg(inst, html, status) { inst.out.innerHTML = '<p class="scr-msg">' + html + '</p>'; inst.status.textContent = status || ''; }
    async function scrSubmit(inst) {
      const q = inst.input.value.trim(); inst.q = q; inst.chipsAll = false; const seq = ++inst.seq;
      if (!q) { inst.kind = ''; inst.res = null; inst.out.innerHTML = scrIntroHtml(inst); inst.status.textContent = ''; return; }
      const ref = scrParseRef(q);
      try {
        if (ref && ref.missing) { inst.kind = 'ref'; scrMsg(inst, '<strong>' + scrEsc(ref.missing) + '</strong> is not in the Studio’s built-in Scripture text yet. The texts here are the 66 books, 1–2 Maccabees, Wisdom of Solomon, and 1–2 Enoch. You can still follow its reading cards and Bible Gateway links on the Timeline.', scrEsc(ref.missing) + ' is not available in the built-in text.'); return; }
        if (ref && ref.slug && !ref.bookOnly) {
          inst.kind = 'ref'; inst.status.textContent = 'Loading Scripture index...'; inst.out.innerHTML = '<p class="scr-loading">Loading Scripture index...</p>';
          const pr = await scrLoad(READER_INDEX[ref.slug][0]); if (seq !== inst.seq) return;
          scrRenderRef(inst, ref, pr.books[ref.slug]); return;
        }
        inst.kind = 'kw';
        const units = scrUnits(q, inst.mode);
        if (!units.length) { scrMsg(inst, 'Type a reference such as <em>John 3:16</em>, or a word or phrase to search for.', 'Nothing to search for.'); return; }
        const books = scrAvail(inst.scope, inst.section), bundles = Array.from(new Set(books.map((s) => READER_INDEX[s][0])));
        if (bundles.some((b) => !SCR.proc[b])) { inst.status.textContent = 'Loading Scripture index...'; inst.out.innerHTML = '<p class="scr-loading">Loading Scripture index...</p>'; }
        await Promise.all(bundles.map(scrLoad)); if (seq !== inst.seq) return;
        const needles = units.map(scrNeedle), hits = [], counts = {};
        books.forEach((slug) => {
          const pb = SCR.proc[READER_INDEX[slug][0]].books[slug]; let n = 0;
          for (let i = 0; i < pb.rows.length; i++) { const r = pb.rows[i]; let ok = true; for (let k = 0; k < needles.length; k++) { if (r.n.indexOf(needles[k]) === -1) { ok = false; break; } } if (ok) { hits.push(r); n++; } }
          if (n) counts[slug] = n;
        });
        inst.res = { hits, counts, units, books, q };
        scrRenderKw(inst, ref && ref.bookOnly ? ref.slug : '');
      } catch (err) {
        if (seq === inst.seq) scrMsg(inst, 'The Scripture text could not be loaded. Please check your connection and try again.', 'Could not load the Scripture text.');
      }
    }
    function scrVerseLabel(r) {
      const nm = READER_INDEX[r.slug][1] === 'Psalms' ? 'Psalm' : READER_INDEX[r.slug][1];
      return r.p ? nm + ' ' + r.c + ' · paragraph ' + r.p : nm + ' ' + r.c + ':' + r.v;
    }
    function scrActions(slug, ch, chEnd, v, vEnd, label, key) {
      const read = typeof readerOpen === 'function' ? '<button type="button" class="scr-btn scr-btn-primary" data-scr-read="' + slug + '|' + ch + '|' + (chEnd || 0) + '|' + (v || 0) + '|' + (vEnd || 0) + '" aria-label="Read here: ' + scrEsc(label) + '">Read here</button>' : '';
      const tl = scrBlockFor(slug, ch) ? '<button type="button" class="scr-btn" data-scr-tl="' + slug + '|' + ch + '" aria-label="Timeline: ' + scrEsc(label) + '">Timeline</button>' : '';
      return '<div class="scr-actions">' + read + tl + '</div>';
    }
    function scrRenderKw(inst, bookCard) {
      const r = inst.res; if (!r) return;
      const view = inst.book ? r.hits.filter((x) => x.slug === inst.book) : r.hits;
      const nBooks = Object.keys(r.counts).length, scopeTxt = inst.scope === 'all' ? 'all canons' : 'your canon (' + scrCanonName() + ')';
      let html = '';
      if (bookCard) html += scrBookCard(bookCard);
      if (!r.hits.length) {
        html += '<p class="scr-msg">No verses match <strong>' + scrEsc(r.q) + '</strong> in ' + scrEsc(scopeTxt) + (inst.section !== 'all' ? ', ' + scrEsc(scrSectionLabel(inst.section)) : '') + '. Try fewer words' + (inst.mode === 'phrase' ? ', or switch to All words' : '') + '.' +
          (inst.scope === 'current' ? ' <button type="button" class="scr-linkbtn" data-scr-allcanons>Search all canons</button>' : '') + '</p>';
        inst.out.innerHTML = html; inst.status.textContent = 'No verses found.'; return;
      }
      const statusTxt = scrNum(view.length) + (view.length === 1 ? ' verse' : ' verses') + ' match “' + r.q + '”' + (inst.book ? ' in ' + READER_INDEX[inst.book][1] : ' in ' + nBooks + (nBooks === 1 ? ' book' : ' books'));
      html += '<p class="scr-count"><strong>' + scrNum(view.length) + '</strong> ' + (view.length === 1 ? 'verse' : 'verses') + ' in ' + (inst.book ? '<strong>' + scrEsc(READER_INDEX[inst.book][1]) + '</strong>' : '<strong>' + nBooks + '</strong> ' + (nBooks === 1 ? 'book' : 'books')) + ' · searching ' + scrEsc(scopeTxt) + '</p>';
      const slugs = Object.keys(r.counts), showAll = inst.chipsAll || slugs.length <= 14, list = showAll ? slugs : slugs.slice(0, 12);
      html += '<div class="scr-chips" role="group" aria-label="Matches by book">' + (inst.book ? '<button type="button" class="scr-chip scr-chip-all" data-scr-chip="">All ' + nBooks + ' books</button>' : '') +
        list.map((s) => '<button type="button" class="scr-chip' + (scrSection(s) === 'deutero' ? ' scr-chip-d' : scrSection(s) === 'extra' ? ' scr-chip-x' : '') + '" data-scr-chip="' + s + '" aria-pressed="' + (inst.book === s ? 'true' : 'false') + '">' + scrEsc(READER_INDEX[s][1]) + ' <span class="scr-chip-n">' + scrNum(r.counts[s]) + '</span>' + (scrSection(s) === 'deutero' ? '<span class="scr-chip-tag">Deuterocanonical</span>' : scrSection(s) === 'extra' ? '<span class="scr-chip-tag">Extra-canonical</span>' : '') + '</button>').join('') +
        (!showAll ? '<button type="button" class="scr-chip scr-chip-more" data-scr-chips-all>Show all ' + slugs.length + ' books</button>' : '') + '</div>';
      const upto = Math.min(inst.shown, view.length);
      html += '<ol class="scr-list">' + view.slice(0, upto).map((x, i) => scrItemHtml(x, r.units, i)).join('') + '</ol>';
      if (upto < view.length) html += '<div class="scr-morerow"><button type="button" class="scr-btn scr-btn-primary" data-scr-more>Show ' + Math.min(SCR_PAGE, view.length - upto) + ' more</button><span class="scr-shown">Showing ' + upto + ' of ' + scrNum(view.length) + '</span></div>';
      else if (view.length > SCR_PAGE) html += '<p class="scr-shown">Showing all ' + scrNum(view.length) + '.</p>';
      html += '<p class="scr-fine">Texts: Berean Standard Bible (public domain), World English Bible (deuterocanonical), R. H. Charles (1917) and Morfill &amp; Charles (1896) for 1–2 Enoch. Wording differs from the NLT.</p>';
      inst.out.innerHTML = html; inst.status.textContent = statusTxt + '.';
    }
    function scrItemHtml(x, units, i) {
      const lbl = scrVerseLabel(x), nm = READER_INDEX[x.slug][1];
      return '<li class="scr-item" tabindex="-1" data-i="' + i + '"><div class="scr-item-top"><span class="scr-item-ref">' + scrEsc(lbl) + '</span>' + scrBadge(x.slug) + scrTrChip(x.tr) + '</div>' +
        '<p class="scr-item-text">' + scrSnippet(x.t, units) + '</p>' + scrActions(x.slug, x.c, 0, x.v, 0, lbl, '') + '</li>';
    }
    function scrBookCard(slug) {
      const n = READER_INDEX[slug][2], nm = READER_INDEX[slug][1];
      return '<div class="scr-bookcard"><p class="scr-bookcard-t"><strong>' + scrEsc(nm) + '</strong> ' + scrBadge(slug) + ' · ' + n + (n === 1 ? ' chapter' : ' chapters') + '. Open a chapter:</p><div class="scr-chnums">' +
        Array.from({ length: Math.min(n, 150) }, (_, i) => '<button type="button" class="scr-chnum" data-scr-ex="' + scrEsc(scrChLabel(slug, i + 1)) + '" aria-label="' + scrEsc(scrChLabel(slug, i + 1)) + '">' + (i + 1) + '</button>').join('') + '</div></div>';
    }
    function scrRenderRef(inst, ref, pb) {
      const slug = ref.slug, nch = READER_INDEX[slug][2], nm = READER_INDEX[slug][1]; ref.askedV = !!ref.v;
      if (ref.ch < 1 || ref.ch > nch) { scrMsg(inst, '<strong>' + scrEsc(nm) + '</strong> has ' + nch + (nch === 1 ? ' chapter' : ' chapters') + ' in this text.', scrEsc(nm) + ' has ' + nch + ' chapters.'); return; }
      let ce = ref.chEnd && ref.chEnd > ref.ch ? Math.min(ref.chEnd, nch, ref.ch + 9) : 0;
      const chs = []; for (let c = ref.ch; c <= (ce || ref.ch); c++) chs.push(c);
      const bk = pb.bk, tr = bk.tr, multi = chs.length > 1;
      if (pb.para) ref.v = 0, ref.vEnd = 0;
      let title = scrChLabel(slug, ref.ch) + (ce ? '–' + ce : '') + (ref.v ? ':' + ref.v + (ref.vEnd && ref.vEnd > ref.v ? '–' + ref.vEnd : '') : '');
      let body = '', total = 0, shownVerses = 0, missing = false;
      chs.forEach((c) => {
        const items = bk.chapters[String(c)] || [];
        if (multi || !ref.v) body += '<h4 class="scr-ph">' + scrEsc(scrChLabel(slug, c)) + '</h4>';
        if (pb.para) { items.forEach((it) => { body += '<p class="scr-para">' + scrEsc(it.t).replace(/\n/g, '<br>') + '</p>'; total++; }); shownVerses = total; return; }
        const lo = ref.v || 1, hi = ref.v ? (ref.vEnd && ref.vEnd > ref.v ? ref.vEnd : ref.v) : items.length;
        if (ref.v && lo > items.length) { missing = true; return; }
        let seg = '';
        items.forEach((it, i) => {
          const v = typeof it === 'string' ? i + 1 : (it.v != null ? it.v : i + 1), t = typeof it === 'string' ? it : it.t;
          if (v < lo || v > hi) return; total++;
          seg += '<span class="scr-v"><sup class="scr-vn">' + v + '</sup>' + (t ? scrEsc(t) : '<em>' + scrEsc(bk.omittedNote || 'This verse number is left empty in this translation.') + '</em>') + '</span> ';
        });
        body += '<p class="scr-ptext">' + seg + '</p>';
      });
      if (missing && !total) { scrMsg(inst, '<strong>' + scrEsc(scrChLabel(slug, ref.ch)) + '</strong> has ' + ((bk.chapters[String(ref.ch)] || []).length) + ' verses in this text.', 'Verse not found.'); return; }
      const clamp = !ref.v && total > 14;
      const paraNote = pb.para && ref.askedV ? '<p class="scr-note">This text is printed in paragraphs with the translator’s own inline verse numbers, so the whole chapter is shown.</p>' : '';
      const notIn = !scrInCanon(slug) ? '<p class="scr-note">Shown because you asked for it by reference. It is not in your current canon setting (' + scrEsc(scrCanonName()) + '), so it is not in your Timeline reading plan.</p>' : '';
      const trName = pb.meta && pb.meta.translationName ? pb.meta.translationName : tr;
      const note = [bk.textNote, bk.canonNote].filter(Boolean).map((t) => '<p class="scr-note">' + scrEsc(t) + '</p>').join('');
      inst.out.innerHTML = '<section class="scr-passage" aria-label="' + scrEsc(title) + '"><div class="scr-passage-head"><h3 class="scr-passage-t">' + scrEsc(title) + '</h3>' + scrBadge(slug) + scrTrChip(tr) + '</div>' +
        '<p class="scr-trname">' + scrEsc(trName) + ' · public domain</p>' + notIn + paraNote +
        '<div class="scr-pbody' + (clamp ? ' is-clamped' : '') + '" data-scr-pbody>' + body + '</div>' +
        (clamp ? '<button type="button" class="scr-linkbtn" data-scr-expand aria-expanded="false">Show the whole chapter (' + total + ' verses)</button>' : '') +
        scrActions(slug, ref.ch, ce, ref.v, ref.vEnd, title, '') + (note && (slug === '1-enoch' || slug === '2-enoch') ? '<details class="scr-details"><summary>About this text</summary>' + note + '</details>' : '') + '</section>' +
        '<p class="scr-fine">Not what you meant? Use quotes to search the words instead, for example <em>“' + scrEsc(inst.q) + '”</em>.</p>';
      inst.status.textContent = 'Showing ' + title + '.';
    }
    function scrClick(inst, e) {
      const t = e.target && e.target.closest ? e.target : null; if (!t) return;
      let b;
      if ((b = t.closest('[data-scr-ex]'))) { inst.input.value = b.dataset.scrEx; inst.shown = SCR_PAGE; inst.book = ''; scrFilters(inst); scrSubmit(inst); inst.input.focus({ preventScroll: true }); return; }
      if ((b = t.closest('[data-scr-read]'))) { const a = b.dataset.scrRead.split('|'); scrReadHere(a[0], +a[1], +a[2], +a[3], +a[4], b); return; }
      if ((b = t.closest('[data-scr-tl]'))) { const a = b.dataset.scrTl.split('|'); scrGoTimeline(a[0], +a[1]); return; }
      if ((b = t.closest('[data-scr-chip]'))) { inst.book = b.dataset.scrChip; inst.shown = SCR_PAGE; scrFilters(inst); scrRenderKw(inst, ''); const f = inst.out.querySelector('[data-scr-chip="' + inst.book + '"]') || inst.out.querySelector('[data-scr-chip]'); if (f) f.focus({ preventScroll: true }); return; }
      if (t.closest('[data-scr-chips-all]')) { inst.chipsAll = true; scrRenderKw(inst, ''); const f = inst.out.querySelector('[data-scr-chip]'); if (f) f.focus({ preventScroll: true }); return; }
      if (t.closest('[data-scr-more]')) { const before = inst.shown; inst.shown += SCR_PAGE; scrRenderKw(inst, ''); const li = inst.out.querySelectorAll('.scr-item')[before]; if (li) li.focus({ preventScroll: false }); return; }
      if (t.closest('[data-scr-allcanons]')) { inst.scope = 'all'; scrFilters(inst); scrSubmit(inst); return; }
      if ((b = t.closest('[data-scr-expand]'))) { const pb = inst.out.querySelector('[data-scr-pbody]'); const open = pb.classList.toggle('is-clamped') === false; b.setAttribute('aria-expanded', open ? 'true' : 'false'); b.textContent = open ? 'Show less' : 'Show the whole chapter'; }
    }

    // ---- modal ----
    function scrBuildModal() {
      const wrap = document.createElement('div');
      wrap.className = 'scr-overlay'; wrap.hidden = true;
      wrap.innerHTML = '<div class="scr-backdrop" data-scr-close></div><div class="scr-panel" role="dialog" aria-modal="true" aria-labelledby="scr-modal-title"><div class="scr-panel-head"><h2 class="scr-panel-title" id="scr-modal-title">Search Scripture</h2><button type="button" class="scr-x" data-scr-close aria-label="Close Scripture search">Close <span aria-hidden="true">×</span></button></div><div class="scr-panel-body" tabindex="0" role="region" aria-label="Scripture search"><div data-scr-host></div></div></div>';
      document.body.appendChild(wrap);
      SCR.modal = wrap; SCR.modalInst = scrMount(wrap.querySelector('[data-scr-host]'), 'scrm');
      wrap.addEventListener('click', (e) => { if (e.target.closest && e.target.closest('[data-scr-close]')) scrCloseModal(true); });
    }
    function scrOpenModal(trigger) {
      if (!SCR.modal) scrBuildModal();
      if (!SCR.modal.hidden) return;
      SCR.prev = trigger || document.activeElement;
      scrFilters(SCR.modalInst);
      SCR.modal.hidden = false; SCR.modal.inert = false; document.documentElement.classList.add('scr-lock');
      const i = SCR.modalInst.input; i.focus(); i.select();
    }
    function scrCloseModal(restore) {
      if (!SCR.modal || SCR.modal.hidden) return;
      SCR.modal.hidden = true; document.documentElement.classList.remove('scr-lock');
      const p = SCR.prev; SCR.prev = null;
      if (restore && p && document.body.contains(p) && p.focus) p.focus({ preventScroll: true });
    }
    function scrTyping(el) { return !!(el && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName))); }
    document.addEventListener('click', (e) => {
      const b = e.target && e.target.closest ? e.target.closest('[data-scr-open]') : null;
      if (b) { e.preventDefault(); scrOpenModal(b); }
    });
    document.addEventListener('keydown', (e) => {
      const modalOpen = SCR.modal && !SCR.modal.hidden, readerOn = typeof reader !== 'undefined' && reader.el;
      if ((e.ctrlKey || e.metaKey) && !e.altKey && !e.shiftKey && (e.key === 'k' || e.key === 'K')) {
        if (modalOpen || readerOn || scrTyping(document.activeElement) || Array.from(document.querySelectorAll('[aria-modal="true"]:not(.scr-panel):not([hidden])')).some((m) => !m.closest('[hidden]'))) return;
        e.preventDefault(); scrOpenModal(document.querySelector('#scrOpenBtn')); return;
      }
      if (!modalOpen || readerOn) return;
      if (e.key === 'Escape') { e.preventDefault(); scrCloseModal(true); return; }
      if (e.key === 'Tab') {
        const f = Array.from(SCR.modal.querySelectorAll('button:not([disabled]), a[href], input, select, [tabindex="0"]')).filter((x) => x.offsetParent !== null && !x.closest('[hidden]'));
        if (!f.length) return;
        const first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
        else if (!SCR.modal.contains(document.activeElement)) { e.preventDefault(); first.focus(); }
      }
    }, true);  // capture phase: runs before the reader's own Escape handler, so Escape inside the reader closes only the reader
    // The canon picker (Start Here / Timeline) changes what "Current canon" means: refresh every view's labels and, if it holds keyword results, re-run it.
    document.addEventListener('change', (e) => {
      if (!(e.target && e.target.classList && e.target.classList.contains('canon-select'))) return;
      setTimeout(() => { SCR.bmap = null; SCR.insts.forEach((inst) => { scrFilters(inst); if (inst.q && inst.kind === 'kw' && inst.scope === 'current') scrSubmit(inst); }); const c = document.getElementById('scrBarCanon'); if (c) c.textContent = scrCanonName(); }, 0);
    });
    (function scrInit() {
      const emb = document.getElementById('scrEmbed'); if (emb) scrMount(emb, 'scre');
      const c = document.getElementById('scrBarCanon'); if (c) c.textContent = scrCanonName();
      if (!document.getElementById('scrLive')) { const l = document.createElement('p'); l.id = 'scrLive'; l.className = 'sr-only'; l.setAttribute('role', 'status'); l.setAttribute('aria-live', 'polite'); document.body.appendChild(l); }
    })();
