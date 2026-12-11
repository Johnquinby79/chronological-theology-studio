    // =========================================================================
    // IN-SITE READER PROTOTYPE (tools/reader.js + tools/reader.css; gated by READER_LIVE in build_preview.py; staging only)
    // Era 1 only. Book text is loaded on demand from scripture/<slug>.json (public-domain BSB, R. H. Charles 1917, Morfill & Charles 1896)
    // and kept in memory. "Mark Completed" uses the page's own setBlockStatus, so the card, rail and progress bar update at once.
    // =========================================================================
    const READER_BLOCKS = {
      'e1-1': { slug: 'genesis', from: 1, to: 11 },
      'e1-2': { slug: '1-enoch', from: 1, to: 108 },
      'e1-3': { slug: '2-enoch', from: 1, to: 68 },
      'e1-4': { slug: 'job', from: 1, to: 42 },
      'e1-5': { slug: 'genesis', from: 12, to: 50 }
    };
    const READER_FONT_KEY = 'tts-reader-font-v1';
    const READER_FONTS = [0.95, 1.05, 1.15, 1.3, 1.45];
    const readerCache = {};
    const reader = { blockId: null, trigger: null, prevStatus: 'upcoming', el: null };
    function readerEsc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
    function readerBlock(id) { for (const e of ERAS) { const b = (e._allBlocks || e.blocks).find((x) => x.id === id); if (b) return b; } return null; }
    function readerNoteHtml(era) {
      if (era.id !== 'era-1') return '';
      return '<p class="rdr-proto-note"><span class="rdr-proto-tag">Prototype</span> <strong>Read here</strong> opens the text on this page in the public-domain Berean Standard Bible (BSB); 1 Enoch and 2 Enoch use public-domain translations (R. H. Charles, 1917; Morfill &amp; Charles, 1896). Bible Gateway (NLT) links stay as they are.</p>';
    }
    // Options 1 + 2 (2026-12-11, staging only): full-width orange "Read here" button with the external link demoted to small muted text below it,
    // and the passage title made a button that opens the same reader.
    const READER_BOOK_SVG = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6.04A8.97 8.97 0 0 0 6 3.75c-1.05 0-2.06.18-3 .51v14.25A8.99 8.99 0 0 1 6 18c2.3 0 4.4.87 6 2.29m0-14.25a8.97 8.97 0 0 1 6-2.29c1.05 0 2.06.18 3 .51v14.25A8.99 8.99 0 0 0 18 18a8.97 8.97 0 0 0-6 2.29m0-14.25v14.25"/></svg>';
    function readerLinksHtml(b, linksHtml) {
      if (!READER_BLOCKS[b.id]) return linksHtml;
      const btn = `<button type="button" class="rdr-open" data-rdr="${b.id}" aria-haspopup="dialog" aria-label="Read ${readerEsc(b.ref)} here">${READER_BOOK_SVG}<span>Read here</span></button>`;
      const muted = (b.links || []).map((l) => {
        const bg = /biblegateway\.com/.test(l.url);
        const label = bg ? 'Or read on Bible Gateway (NLT) ↗' : `${readerEsc(l.label.replace(/^Read /i, 'Or read '))} ↗`;
        return `<a href="${l.url}" target="_blank" rel="noopener noreferrer" class="rdr-ext">${label}<span class="sr-only"> (opens in a new tab)</span></a>`;
      }).join('');
      return `<div class="rdr-actions">${btn}${muted ? `<div class="rdr-ext-row">${muted}</div>` : ''}</div>`;
    }
    function readerTitleHtml(b) {
      if (!READER_BLOCKS[b.id]) return b.ref;
      return `<button type="button" class="rdr-title-btn" data-rdr="${b.id}" aria-haspopup="dialog" aria-label="${readerEsc(b.ref)}: read here">${readerEsc(b.ref)}</button>`;
    }
    function readerTranslationLine(book, b) {
      const nlt = (b.links || []).find((l) => /biblegateway\.com/.test(l.url));
      if (book.translation === 'BSB') {
        return `Reading in the public-domain Berean Standard Bible (BSB) for fast, in-site study (WEB is used for deuterocanonical books). Prefer NLT? ${nlt ? `<a href="${nlt.url}" target="_blank" rel="noopener noreferrer">Open on Bible Gateway ↗<span class="sr-only"> (opens in a new tab)</span></a>` : ''}`;
      }
      const ext = (b.links || []).find((l) => !/biblegateway\.com/.test(l.url));
      return `Reading ${readerEsc(book.book)} in the public-domain ${readerEsc(book.translationName)}. Not on Bible Gateway (NLT)${ext ? `; <a href="${ext.url}" target="_blank" rel="noopener noreferrer">open the source page ↗<span class="sr-only"> (opens in a new tab)</span></a>` : ''}.`;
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
    function readerLoad(slug) {
      if (readerCache[slug]) return readerCache[slug];
      readerCache[slug] = fetch(`scripture/${slug}.json`).then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
        .catch((err) => { delete readerCache[slug]; throw err; });
      return readerCache[slug];
    }
    function readerChapterHtml(book, c) {
      const items = book.chapters[String(c)] || [];
      const sum = book.chapterSummaries && book.chapterSummaries[String(c)];
      let body;
      if (book.format === 'paragraphs') {
        body = items.map((x) => `<p class="rdr-para${x.part ? ' rdr-part' : ''}">${readerEsc(x.t).replace(/\n/g, '<br>')}</p>`).join('');
      } else {
        body = '<p class="rdr-verses">' + items.map((x) => `<span class="rdr-v" id="rdr-${c}-${x.v}"><sup class="rdr-vn">${x.v}</sup>${readerEsc(x.t)}</span>`).join(' ') + '</p>';
      }
      return `<section class="rdr-ch" id="rdr-ch-${c}" aria-labelledby="rdr-h-${c}"><h3 class="rdr-ch-h" id="rdr-h-${c}">${readerEsc(book.book)} ${c}</h3>${sum ? `<p class="rdr-sum">${readerEsc(sum)}</p>` : ''}${body}</section>`;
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
      const cfg = READER_BLOCKS[id]; const b = readerBlock(id);
      if (!cfg || !b) return;
      readerClose(false);
      reader.blockId = id; reader.trigger = trigger || null;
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
      readerLoad(cfg.slug).then((book) => {
        if (reader.blockId !== id || !reader.el) return;
        const chs = []; for (let c = cfg.from; c <= cfg.to; c++) if (book.chapters[String(c)]) chs.push(c);
        const tr = wrap.querySelector('.rdr-badge-tr');
        tr.textContent = book.translation === 'BSB' ? 'Berean Standard Bible (BSB) · Public domain'
          : book.translation === 'WEB' ? 'World English Bible (WEB) · Public domain' : `${book.translation} · Public domain`;
        wrap.querySelector('.rdr-expect').innerHTML = readerTranslationLine(book, b);
        wrap.querySelector('.rdr-pills').innerHTML = chs.map((c) => `<button type="button" class="rdr-pill" data-rdr-ch="${c}">Ch ${c}</button>`).join('');
        const notes = [book.textNote, book.canonNote].filter(Boolean).map((t) => `<p>${readerEsc(t)}</p>`).join('');
        wrap.querySelector('.rdr-body').innerHTML = chs.map((c) => readerChapterHtml(book, c)).join('') +
          `<div class="rdr-src">${notes}<p>Source: ${readerEsc(book.translationName)}. ${readerEsc(book.licenseNote || book.license)}</p></div>`;
      }).catch(() => {
        if (reader.el) wrap.querySelector('.rdr-body').innerHTML = '<p class="rdr-loading">This text could not be loaded. Please check your connection and try again, or use the Bible Gateway link on the reading card.</p>';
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
      reader.blockId = null; reader.trigger = null;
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

