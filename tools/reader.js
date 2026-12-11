    // =========================================================================
    // IN-SITE READER (tools/reader.js + tools/reader.css; gated by READER_LIVE in build_preview.py; staging only)
    // Every reading block in all nine stops. Passages come from each block's own Bible Gateway query (b.q) and psalm list (b.psalms),
    // so the reader always opens exactly what the card lists. Text is loaded on demand from scripture/<bundle>.json (built by
    // tools/scripture_fetch.py: public-domain BSB for the 66 books, WEB for the deuterocanonical books, R. H. Charles 1917 and
    // Morfill & Charles 1896 for 1 and 2 Enoch) and kept in memory. READER_INDEX (slug -> [bundle, book name, chapters]) is written
    // into the page by build_preview.py from the bundles themselves. "Mark Completed" uses the page's own setBlockStatus.
    // =========================================================================
    // Blocks whose text is not a Bible Gateway query: the extra-canonical books (3 Enoch, e7-5, has no clean public-domain text online).
    const READER_EXTRA = {
      'e1-2': [{ slug: '1-enoch', from: 1, to: 108 }],
      'eb-3': [{ slug: '1-enoch', from: 1, to: 108 }],
      'e1-3': [{ slug: '2-enoch', from: 1, to: 68 }]
    };
    const READER_ALIAS = { 'wisdom': 'wisdom-of-solomon', 'psalm': 'psalms' };
    const READER_FONT_KEY = 'tts-reader-font-v1';
    const READER_FONTS = [0.95, 1.05, 1.15, 1.3, 1.45];
    const readerCache = {};
    const readerPlan = {};
    const reader = { blockId: null, trigger: null, prevStatus: 'upcoming', el: null, idx: 0, passages: [] };
    function readerEsc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
    function readerBlock(id) { for (const e of ERAS) { const b = (e._allBlocks || e.blocks).find((x) => x.id === id); if (b) return b; } return null; }
    function readerRange(a, z) { const r = []; for (let c = a; c <= z; c++) r.push(c); return r; }
    // Passages for a block: [{ slug, chs: [chapter numbers], label }]; null if any part cannot be matched to a book in the bundles.
    function readerPassages(b) {
      if (b.id in readerPlan) return readerPlan[b.id];
      let out = [];
      const ok = (slug, chs) => READER_INDEX[slug] && chs.length && chs.every((c) => c >= 1 && c <= READER_INDEX[slug][2]);
      if (READER_EXTRA[b.id]) {
        out = READER_EXTRA[b.id].map((p) => ({ slug: p.slug, chs: readerRange(p.from, p.to), label: `${READER_INDEX[p.slug] ? READER_INDEX[p.slug][1] : p.slug} ${p.from}–${p.to}` }));
      } else if (b.q || (b.psalms && b.psalms.length)) {
        (b.q ? b.q.split(';') : []).forEach((part) => {
          const m = part.trim().match(/^(.+?)\s+(\d+)(?:\s*[-–]\s*(\d+))?$/);
          if (!m) { out = null; return; }
          if (!out) return;
          const key = m[1].toLowerCase().replace(/\s+/g, '-');
          const slug = READER_ALIAS[key] || key;
          const a = +m[2], z = m[3] ? +m[3] : a;
          out.push({ slug, chs: readerRange(a, z), label: `${m[1]} ${a}${z !== a ? '–' + z : ''}` });
        });
        if (out && b.psalms && b.psalms.length) out.push({ slug: 'psalms', chs: b.psalms.slice(), psalms: true, label: `Psalm${b.psalms.length > 1 ? 's' : ''} ${compressNums(b.psalms).join(', ')}` });
      } else out = null;
      if (out && !out.every((p) => ok(p.slug, p.chs))) out = null;
      readerPlan[b.id] = out && out.length ? out : null;
      return readerPlan[b.id];
    }
    function readerNoteHtml(era) {
      if (!(era._allBlocks || era.blocks).some((b) => readerPassages(b))) return '';
      return '<p class="rdr-proto-note"><span class="rdr-proto-tag">Prototype</span> <strong>Read here</strong> opens the text on this page: the public-domain Berean Standard Bible (BSB) for the 66 books, the public-domain World English Bible (WEB) for deuterocanonical books, and public-domain translations for extra-canonical texts (1 Enoch: R. H. Charles, 1917; 2 Enoch: Morfill &amp; Charles, 1896). The Bible Gateway (NLT / NRSVUE) links stay underneath.</p>';
    }
    // Options 1 + 2 (approved on Era 1, 2026-12-11; all stops on staging): full-width orange "Read here" button with the external link
    // demoted to small muted text below it, and the passage title made a button that opens the same reader.
    const READER_BOOK_SVG = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6.04A8.97 8.97 0 0 0 6 3.75c-1.05 0-2.06.18-3 .51v14.25A8.99 8.99 0 0 1 6 18c2.3 0 4.4.87 6 2.29m0-14.25a8.97 8.97 0 0 1 6-2.29c1.05 0 2.06.18 3 .51v14.25A8.99 8.99 0 0 0 18 18a8.97 8.97 0 0 0-6 2.29m0-14.25v14.25"/></svg>';
    function readerExtLabel(l) {
      const bg = /biblegateway\.com/.test(l.url);
      const m = l.label.match(/^Read (.+) \(([A-Z]+)\)$/);
      if (bg && m && !/Bible Gateway/.test(m[1])) return `Or read ${readerEsc(m[1])} on Bible Gateway (${m[2]}) ↗`;  // psalm links
      return `${readerEsc(l.label.replace(/^Read /i, 'Or read '))} ↗`;
    }
    function readerLinksHtml(b, linksHtml) {
      if (!readerPassages(b)) return linksHtml;
      const btn = `<button type="button" class="rdr-open" data-rdr="${b.id}" aria-haspopup="dialog" aria-label="Read ${readerEsc(b.ref)} here">${READER_BOOK_SVG}<span>Read here</span></button>`;
      const muted = (b.links || []).map((l) => `<a href="${l.url}" target="_blank" rel="noopener noreferrer" class="rdr-ext">${readerExtLabel(l)}<span class="sr-only"> (opens in a new tab)</span></a>`).join('');
      return `<div class="rdr-actions">${btn}${muted ? `<div class="rdr-ext-row">${muted}</div>` : ''}</div>`;
    }
    function readerTitleHtml(b) {
      if (!readerPassages(b)) return b.ref;
      return `<button type="button" class="rdr-title-btn" data-rdr="${b.id}" aria-haspopup="dialog" aria-label="${readerEsc(b.ref)}: read here">${readerEsc(b.ref)}</button>`;
    }
    function readerTranslationLine(book, b, p) {
      const bgs = (b.links || []).filter((l) => /biblegateway\.com/.test(l.url));
      const bg = p.psalms ? bgs.find((l) => /search=Psalm/.test(l.url)) : bgs.find((l) => !/search=Psalm/.test(l.url)) || bgs[0];
      const ver = bg ? ((bg.url.match(/version=([A-Z]+)/) || [])[1] || 'NLT') : 'NLT';
      const bgA = bg ? ` Prefer ${ver}? <a href="${bg.url}" target="_blank" rel="noopener noreferrer">Open on Bible Gateway ↗<span class="sr-only"> (opens in a new tab)</span></a>` : '';
      if (book.tr === 'BSB') return `Reading in the public-domain Berean Standard Bible (BSB) for fast, in-site study (WEB is used for deuterocanonical books).${bgA}`;
      if (book.tr === 'WEB') return `Reading ${readerEsc(book.book)} in the public-domain World English Bible (WEB), ecumenical edition, for in-site study.${bgA}`;
      const ext = (b.links || []).find((l) => !/biblegateway\.com/.test(l.url));
      return `Reading ${readerEsc(book.book)} in the public-domain ${readerEsc(book.meta.translationName)}. Not on Bible Gateway (NLT)${ext ? `; <a href="${ext.url}" target="_blank" rel="noopener noreferrer">open the source page ↗<span class="sr-only"> (opens in a new tab)</span></a>` : ''}.`;
    }
    function readerFontIdx() { try { const v = parseInt(localStorage.getItem(READER_FONT_KEY), 10); if (v >= 0 && v < READER_FONTS.length) return v; } catch (e) { /* storage blocked */ } return 1; }
    function readerSetFont(i) {
      i = Math.max(0, Math.min(READER_FONTS.length - 1, i));
      try { localStorage.setItem(READER_FONT_KEY, String(i)); } catch (e) { /* storage blocked */ }
      if (reader.el) {
        reader.el.querySelector('.rdr-body').style.fontSize = READER_FONTS[i] + 'rem';
        reader.el.querySelector('[data-rdr-font="-1"]').disabled = i === 0;
        reader.el.querySelector('[data-rdr-font="1"]').disabled = i === READER_FONTS.length - 1;
      }
    }
    function readerLoad(slug) {  // resolves to the book, with its translation's licence data as book.meta
      const bundle = READER_INDEX[slug][0];
      if (!readerCache[bundle]) {
        readerCache[bundle] = fetch(`scripture/${bundle}.json`).then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
          .catch((err) => { delete readerCache[bundle]; throw err; });
      }
      return readerCache[bundle].then((d) => { const bk = d.books[slug]; if (!bk) throw new Error('missing ' + slug); bk.meta = d.translations[bk.tr]; return bk; });
    }
    function readerChapterHtml(book, c) {
      const items = book.chapters[String(c)] || [];
      const sum = book.chapterSummaries && book.chapterSummaries[String(c)];
      const head = book.book === 'Psalms' ? `Psalm ${c}` : `${book.book} ${c}`;
      let body;
      if (book.format === 'paragraphs') {
        body = items.map((x) => `<p class="rdr-para${x.part ? ' rdr-part' : ''}">${readerEsc(x.t).replace(/\n/g, '<br>')}</p>`).join('');
      } else {
        body = '<p class="rdr-verses">' + items.map((x, i) => {
          const v = typeof x === 'string' ? i + 1 : x.v; const t = typeof x === 'string' ? x : x.t;
          return t ? `<span class="rdr-v" id="rdr-${c}-${v}"><sup class="rdr-vn">${v}</sup>${readerEsc(t)}</span>`
            : `<span class="rdr-v rdr-omit" id="rdr-${c}-${v}"><sup class="rdr-vn">${v}</sup><em>${readerEsc(book.omittedNote || '')}</em></span>`;
        }).join(' ') + '</p>';
      }
      return `<section class="rdr-ch" id="rdr-ch-${c}" aria-labelledby="rdr-h-${c}"><h3 class="rdr-ch-h" id="rdr-h-${c}">${readerEsc(head)}</h3>${sum ? `<p class="rdr-sum">${readerEsc(sum)}</p>` : ''}${body}</section>`;
    }
    function readerStatusBtn() {
      const done = state.blockStatuses[reader.blockId] === 'completed';
      const btn = reader.el && reader.el.querySelector('.rdr-done');
      if (!btn) return;
      btn.textContent = done ? 'Completed ✓' : 'Mark Completed';
      btn.setAttribute('aria-pressed', done ? 'true' : 'false');
      btn.classList.toggle('is-done', done);
    }
    function readerOpen(id, trigger) {
      const b = readerBlock(id); const passages = b && readerPassages(b);
      if (!passages) return;
      readerClose(false);
      reader.blockId = id; reader.trigger = trigger || null; reader.passages = passages; reader.idx = -1;
      const canonTag = b.canon === 'extra-canonical' ? 'Extra-Canonical' : b.canon === 'deuterocanonical' ? 'Deuterocanonical' : null;
      const wrap = document.createElement('div');
      wrap.className = 'rdr-overlay';
      wrap.innerHTML = `
        <div class="rdr-backdrop" data-rdr-close></div>
        <div class="rdr-panel" role="dialog" aria-modal="true" aria-labelledby="rdr-title">
          <header class="rdr-head">
            <div class="rdr-head-top">
              <h2 class="rdr-title" id="rdr-title">${readerEsc(b.ref)}</h2>
              <div class="rdr-tools">
                <button type="button" class="rdr-font" data-rdr-font="-1" aria-label="Smaller text">A−</button>
                <button type="button" class="rdr-font" data-rdr-font="1" aria-label="Larger text">A+</button>
                <button type="button" class="rdr-x" data-rdr-close aria-label="Close reader">×</button>
              </div>
            </div>
            <div class="rdr-meta"><span class="rdr-badge rdr-badge-tr">Loading…</span>${canonTag ? `<span class="rdr-badge rdr-badge-canon">[${canonTag}]</span>` : ''}</div>
            <p class="rdr-expect"></p>
            ${passages.length > 1 ? `<nav class="rdr-books" aria-label="Passages in this reading">${passages.map((p, i) => `<button type="button" class="rdr-book" data-rdr-p="${i}" aria-current="false">${readerEsc(p.label)}</button>`).join('')}</nav>` : ''}
            <nav class="rdr-pills" aria-label="Jump to chapter"></nav>
          </header>
          <div class="rdr-body" tabindex="-1"><p class="rdr-loading">Loading ${readerEsc(b.ref)}…</p></div>
          <footer class="rdr-foot">
            <button type="button" class="rdr-done" aria-pressed="false">Mark Completed</button>
            <button type="button" class="rdr-close" data-rdr-close>Close</button>
          </footer>
        </div>`;
      document.body.appendChild(wrap);
      reader.el = wrap;
      reader.prevStatus = state.blockStatuses[id] && state.blockStatuses[id] !== 'completed' ? state.blockStatuses[id] : 'upcoming';
      document.documentElement.classList.add('rdr-lock');
      readerSetFont(readerFontIdx());
      readerStatusBtn();
      wrap.querySelector('.rdr-x').focus();
      readerShow(0);
    }
    // Shows one passage of the block (its book is fetched with its bundle if needed); the book pills switch passages.
    function readerShow(i) {
      if (!reader.el || i < 0 || i >= reader.passages.length || i === reader.idx) return;
      const wrap = reader.el, id = reader.blockId, b = readerBlock(id), p = reader.passages[i];
      reader.idx = i;
      wrap.querySelectorAll('.rdr-book').forEach((x) => x.setAttribute('aria-current', x.dataset.rdrP === String(i) ? 'true' : 'false'));
      const body = wrap.querySelector('.rdr-body');
      body.innerHTML = `<p class="rdr-loading">Loading ${readerEsc(p.label)}…</p>`;
      readerLoad(p.slug).then((book) => {
        if (reader.blockId !== id || !reader.el || reader.idx !== i) return;
        const chs = p.chs.filter((c) => book.chapters[String(c)]);
        const tr = wrap.querySelector('.rdr-badge-tr');
        tr.textContent = book.tr === 'BSB' ? 'Berean Standard Bible (BSB) · Public domain'
          : book.tr === 'WEB' ? 'World English Bible (WEB) · Public domain' : `${book.tr} · Public domain`;
        wrap.querySelector('.rdr-expect').innerHTML = readerTranslationLine(book, b, p);
        wrap.querySelector('.rdr-pills').innerHTML = chs.map((c) => `<button type="button" class="rdr-pill" data-rdr-ch="${c}">${p.psalms ? 'Ps' : 'Ch'} ${c}</button>`).join('');
        const notes = [book.textNote, book.canonNote].filter(Boolean).map((t) => `<p>${readerEsc(t)}</p>`).join('');
        const next = reader.passages[i + 1];
        body.innerHTML = chs.map((c) => readerChapterHtml(book, c)).join('') +
          (next ? `<div class="rdr-next-row"><button type="button" class="rdr-next" data-rdr-p="${i + 1}">Next: ${readerEsc(next.label)} →</button></div>` : '') +
          `<div class="rdr-src">${notes}<p>Source: ${readerEsc(book.meta.translationName)}. ${readerEsc(book.meta.licenseNote || book.meta.license)}</p></div>`;
        body.scrollTop = 0;
      }).catch(() => {
        if (reader.el && reader.idx === i) body.innerHTML = '<p class="rdr-loading">This text could not be loaded. Please check your connection and try again, or use the Bible Gateway link on the reading card.</p>';
      });
    }
    function readerJump(c) {
      if (!reader.el) return;
      const body = reader.el.querySelector('.rdr-body');
      const sec = body.querySelector('#rdr-ch-' + c);
      if (!sec) return;
      body.scrollTop = sec.offsetTop - body.offsetTop;
      reader.el.querySelectorAll('.rdr-pill').forEach((p) => p.setAttribute('aria-current', p.dataset.rdrCh === String(c) ? 'true' : 'false'));
    }
    function readerClose(restore) {
      if (!reader.el) return;
      reader.el.remove(); reader.el = null;
      document.documentElement.classList.remove('rdr-lock');
      if (restore !== false) {
        const t = (reader.trigger && document.body.contains(reader.trigger)) ? reader.trigger : document.querySelector(`.rdr-open[data-rdr="${reader.blockId}"]`);
        if (t) t.focus({ preventScroll: true });
      }
      reader.blockId = null; reader.trigger = null; reader.passages = []; reader.idx = 0;
    }
    document.addEventListener('click', (e) => {
      const t = e.target.closest ? e.target : null;
      if (!t) return;
      const open = t.closest('.rdr-open, .rdr-title-btn');
      if (open) { readerOpen(open.dataset.rdr, open); return; }
      if (!reader.el || !reader.el.contains(t)) return;
      if (t.closest('[data-rdr-close]')) { readerClose(); return; }
      const f = t.closest('[data-rdr-font]');
      if (f) { readerSetFont(readerFontIdx() + parseInt(f.dataset.rdrFont, 10)); return; }
      const bp = t.closest('[data-rdr-p]');
      if (bp) {
        const n = parseInt(bp.dataset.rdrP, 10); const fromNext = bp.classList.contains('rdr-next');
        readerShow(n);
        if (fromNext) { const pill = reader.el.querySelector(`.rdr-book[data-rdr-p="${n}"]`); (pill || reader.el.querySelector('.rdr-body')).focus({ preventScroll: true }); }
        return;
      }
      const p = t.closest('[data-rdr-ch]');
      if (p) { readerJump(p.dataset.rdrCh); return; }
      if (t.closest('.rdr-done')) {
        const id = reader.blockId;
        const done = state.blockStatuses[id] === 'completed';
        setBlockStatus(id, done ? reader.prevStatus : 'completed');
        readerStatusBtn();
        const btn = reader.el && reader.el.querySelector('.rdr-done');
        if (btn) btn.focus({ preventScroll: true });
      }
    });
    document.addEventListener('keydown', (e) => {
      if (!reader.el) return;
      if (e.key === 'Escape') { e.preventDefault(); readerClose(); return; }
      if (e.key === 'Tab') {  // keep focus inside the dialog
        const f = Array.from(reader.el.querySelectorAll('button:not([disabled]), a[href], [tabindex="0"]')).filter((x) => x.offsetParent !== null);
        if (!f.length) return;
        const first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });

