    // =========================================================================
    // IN-SITE READER (tools/reader.js + tools/reader.css; gated by READER_LIVE in build_preview.py; staging only)
    // Every reading block in all nine stops. Passages come from each block's own Bible Gateway query (b.q) and psalm list (b.psalms),
    // so the reader always opens exactly what the card lists. Text is loaded on demand from scripture/<bundle>.json (built by
    // tools/scripture_fetch.py: public-domain BSB for the 66 books, WEB for the deuterocanonical books, R. H. Charles 1917 and
    // Morfill & Charles 1896 for 1 and 2 Enoch) and kept in memory. READER_INDEX (slug -> [bundle, book name, chapters]) is written
    // into the page by build_preview.py from the bundles themselves. "Mark Completed" uses the page's own setBlockStatus.
    // Progress (added 2026-12-11, John [pt120u][pt121u]): opening a "Not started" block sets it to "Reading now"; a progress bar in the footer shows
    // section / chapter and percent and is remembered per block (localStorage tts-reader-progress-v1); the footer's primary button is
    // "Next: <passage> →" until the last passage, then "Mark Completed"; scrolling to the bottom of the last passage marks the block Done.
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
    const READER_PROG_KEY = 'tts-reader-progress-v1';
    const reader = { blockId: null, trigger: null, triggerSel: '', el: null, idx: 0, passages: [], prog: null, ignoreTop: null, armed: true, saveT: 0 };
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

    // ---- progress (per block, in localStorage): { done: [passage indexes finished], frac: { passage index: furthest scroll 0..1 }, last: passage index, pos: scroll 0..1 }
    function readerProgAll() { try { const o = JSON.parse(localStorage.getItem(READER_PROG_KEY)); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } }
    function readerProgLoad(id, n) {
      const o = readerProgAll()[id] || {}; const num = (v) => (typeof v === 'number' && v >= 0 && v <= 1 ? v : 0);
      const frac = {}; Object.keys(o.frac || {}).forEach((k) => { if (+k >= 0 && +k < n) frac[k] = num(o.frac[k]); });
      return { done: Array.isArray(o.done) ? o.done.filter((i, k, a) => Number.isInteger(i) && i >= 0 && i < n && a.indexOf(i) === k) : [], frac, last: Number.isInteger(o.last) && o.last >= 0 && o.last < n ? o.last : 0, pos: num(o.pos) };
    }
    function readerProgSave() {
      clearTimeout(reader.saveT);
      if (!reader.blockId || !reader.prog) return;
      try { const a = readerProgAll(); a[reader.blockId] = reader.prog; localStorage.setItem(READER_PROG_KEY, JSON.stringify(a)); } catch (e) { /* storage blocked */ }
    }
    function readerProgClear(id) { try { const a = readerProgAll(); if (id in a) { delete a[id]; localStorage.setItem(READER_PROG_KEY, JSON.stringify(a)); } } catch (e) { /* storage blocked */ } }
    function readerResetAll() { try { localStorage.removeItem(READER_PROG_KEY); } catch (e) { /* storage blocked */ } }
    function readerIsDone() { return state.blockStatuses[reader.blockId] === 'completed'; }
    function readerOverall() {
      if (readerIsDone()) return 1;
      const n = reader.passages.length; let sum = 0;
      for (let i = 0; i < n; i++) sum += reader.prog.done.includes(i) ? 1 : (reader.prog.frac[i] || 0);
      return Math.min(1, sum / n);
    }
    function readerCurrentChapter(p) {  // [index (1-based), total] of the chapter at the top of the reading area
      const body = reader.el.querySelector('.rdr-body'); const secs = body.querySelectorAll('.rdr-ch');
      let k = 0; secs.forEach((x, i) => { if (x.offsetTop - body.offsetTop <= body.scrollTop + 24) k = i; });
      return [k + 1, Math.max(1, p.chs.length)];
    }
    // Updates the footer progress bar, its label and the ✓ marks on the passage pills.
    function readerProgUI() {
      if (!reader.el || !reader.prog) return;
      const done = readerIsDone(), n = reader.passages.length, p = reader.passages[reader.idx] || reader.passages[0];
      const pct = Math.round(readerOverall() * 100);
      let label;
      if (done) label = 'Completed ✓';
      else if (n > 1) label = `Section ${Math.max(0, reader.idx) + 1} of ${n} · ${p.label}`;
      else { const [k, m] = readerCurrentChapter(p); label = `${p.psalms ? 'Psalm' : 'Chapter'} ${k} of ${m}`; }
      const box = reader.el.querySelector('.rdr-prog');
      box.classList.toggle('is-done', done);
      reader.el.querySelector('.rdr-prog-label').textContent = label;
      reader.el.querySelector('.rdr-prog-pct').textContent = pct + '%';
      reader.el.querySelector('.rdr-prog-fill').style.width = pct + '%';
      const bar = reader.el.querySelector('.rdr-prog-track');
      bar.setAttribute('aria-valuenow', String(pct)); bar.setAttribute('aria-valuetext', `${label}, ${pct}% read`);
      reader.el.querySelectorAll('.rdr-book').forEach((x) => {
        const i = parseInt(x.dataset.rdrP, 10), d = done || reader.prog.done.includes(i);
        x.classList.toggle('is-done', d);
        if (d) x.setAttribute('aria-label', `${reader.passages[i].label} (read)`); else x.removeAttribute('aria-label');
      });
    }
    // The page's own setBlockStatus moves focus to the card's status button; keep focus inside the open reader.
    function readerSetStatus(id, st) {
      const a = document.activeElement;
      setBlockStatus(id, st);
      if (reader.el && a && a !== document.body && document.contains(a) && reader.el.contains(a)) a.focus({ preventScroll: true });
      else if (reader.el && !reader.el.contains(document.activeElement)) { const x = reader.el.querySelector('.rdr-x'); if (x) x.focus({ preventScroll: true }); }
    }
    function readerAutoComplete() {
      reader.armed = false;
      reader.prog.done = Array.from(new Set(reader.prog.done.concat(reader.idx))); reader.prog.frac[reader.idx] = 1; reader.prog.last = reader.idx; reader.prog.pos = 1;
      readerProgSave();
      readerSetStatus(reader.blockId, 'completed');
      readerStatusBtn(); readerProgUI();
      const live = reader.el.querySelector('.rdr-live'); if (live) live.textContent = 'Marked completed: reached the end of the last passage.';
    }
    function readerOnScroll() {
      if (!reader.el || !reader.prog || reader.loading || reader.idx < 0) return;
      const body = reader.el.querySelector('.rdr-body');
      if (reader.ignoreTop !== null) {  // a scroll the reader itself made (jump, new passage, resume): update the label only
        const same = Math.abs(body.scrollTop - reader.ignoreTop) < 1; reader.ignoreTop = null;
        if (same) { readerProgUI(); return; }
      }
      const max = body.scrollHeight - body.clientHeight; if (max <= 2) return;
      const f = Math.min(1, Math.max(0, body.scrollTop / max)), i = reader.idx, bottom = max - body.scrollTop <= 4;
      reader.prog.frac[i] = Math.max(reader.prog.frac[i] || 0, bottom ? 1 : f);
      reader.prog.last = i; reader.prog.pos = f;
      if (bottom && !reader.prog.done.includes(i)) reader.prog.done.push(i);
      if (f < 0.9) reader.armed = true;
      clearTimeout(reader.saveT); reader.saveT = setTimeout(readerProgSave, 250);
      if (bottom && i === reader.passages.length - 1 && reader.armed && !readerIsDone()) { readerAutoComplete(); return; }
      readerProgUI();
    }
    function readerScrollTo(top) {  // programmatic scroll that readerOnScroll does not count as reading
      const body = reader.el.querySelector('.rdr-body'), before = body.scrollTop;
      body.scrollTop = top;
      reader.ignoreTop = body.scrollTop !== before ? body.scrollTop : null;
    }
    // Footer buttons: the primary button is "Next: <passage> →" until the last passage, then Mark Completed / Completed ✓. Close is always there.
    function readerFoot() {
      if (!reader.el) return;
      const row = reader.el.querySelector('.rdr-foot-btns'), n = reader.passages.length, i = Math.max(0, reader.idx);
      if (i < n - 1) {
        const nx = reader.passages[i + 1];
        row.innerHTML = `<button type="button" class="rdr-next" data-rdr-p="${i + 1}" aria-label="Next passage: ${readerEsc(nx.label)}"><span class="rdr-next-t">Next: ${readerEsc(nx.label)} →</span></button><button type="button" class="rdr-close" data-rdr-close>Close</button>`;
      } else {
        row.innerHTML = '<button type="button" class="rdr-done" aria-pressed="false">Mark Completed</button><button type="button" class="rdr-close" data-rdr-close>Close</button>';
        readerStatusBtn();
      }
    }
    function readerStatusBtn() {
      const done = readerIsDone();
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
      reader.blockId = id; reader.trigger = trigger || null; reader.triggerSel = trigger ? `.${trigger.classList.contains('rdr-title-btn') ? 'rdr-title-btn' : 'rdr-open'}[data-rdr="${id}"]` : '';
      reader.passages = passages; reader.idx = -1; reader.ignoreTop = null; reader.armed = true;
      reader.prog = readerProgLoad(id, passages.length);
      // Opening a "Not started" block starts it ("Reading now"); a block that is already Done stays Done.
      if (!state.blockStatuses[id] || state.blockStatuses[id] === 'upcoming') setBlockStatus(id, 'reading');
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
            <div class="rdr-prog">
              <div class="rdr-prog-row"><span class="rdr-prog-label"></span><span class="rdr-prog-pct"></span></div>
              <div class="rdr-prog-track" role="progressbar" aria-label="Reading progress" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><div class="rdr-prog-fill"></div></div>
            </div>
            <div class="rdr-foot-btns"></div>
            <p class="rdr-live sr-only" role="status" aria-live="polite"></p>
          </footer>
        </div>`;
      document.body.appendChild(wrap);
      reader.el = wrap;
      document.documentElement.classList.add('rdr-lock');
      readerSetFont(readerFontIdx());
      wrap.querySelector('.rdr-body').addEventListener('scroll', readerOnScroll, { passive: true });
      wrap.querySelector('.rdr-x').focus();
      readerShow(!readerIsDone() && reader.prog.last > 0 ? reader.prog.last : 0);  // resume where the reader left off
    }
    // Shows one passage of the block (its book is fetched with its bundle if needed); the book pills switch passages.
    function readerShow(i) {
      if (!reader.el || i < 0 || i >= reader.passages.length || i === reader.idx) return;
      const wrap = reader.el, id = reader.blockId, b = readerBlock(id), p = reader.passages[i];
      const resume = reader.pendingResume !== false && i === reader.prog.last && !readerIsDone() ? reader.prog.pos : 0; reader.pendingResume = false;
      reader.idx = i; reader.loading = true; reader.prog.last = i; reader.prog.pos = resume; reader.ignoreTop = null;
      readerFoot(); readerProgUI();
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
        body.innerHTML = chs.map((c) => readerChapterHtml(book, c)).join('') +
          `<div class="rdr-src">${notes}<p>Source: ${readerEsc(book.meta.translationName)}. ${readerEsc(book.meta.licenseNote || book.meta.license)}</p></div>`;
        reader.loading = false;
        readerScrollTo(0);
        if (resume > 0) { const max = body.scrollHeight - body.clientHeight; if (max > 2) readerScrollTo(Math.round(resume * max)); }
        readerProgUI();
      }).catch(() => {
        if (reader.el && reader.idx === i) reader.loading = true, body.innerHTML = '<p class="rdr-loading">This text could not be loaded. Please check your connection and try again, or use the Bible Gateway link on the reading card.</p>';
      });
    }
    function readerJump(c) {
      if (!reader.el) return;
      const body = reader.el.querySelector('.rdr-body');
      const sec = body.querySelector('#rdr-ch-' + c);
      if (!sec) return;
      readerScrollTo(sec.offsetTop - body.offsetTop);
      reader.el.querySelectorAll('.rdr-pill').forEach((p) => p.setAttribute('aria-current', p.dataset.rdrCh === String(c) ? 'true' : 'false'));
    }
    function readerClose(restore) {
      if (!reader.el) return;
      readerProgSave();
      reader.el.remove(); reader.el = null;
      document.documentElement.classList.remove('rdr-lock');
      if (restore !== false) {
        // the card is re-rendered when the status changes, so find the same kind of button again
        const t = (reader.trigger && document.body.contains(reader.trigger)) ? reader.trigger : document.querySelector(reader.triggerSel || `.rdr-open[data-rdr="${reader.blockId}"]`);
        if (t) t.focus({ preventScroll: true });
      }
      reader.blockId = null; reader.trigger = null; reader.triggerSel = ''; reader.passages = []; reader.idx = 0; reader.prog = null; reader.pendingResume = undefined; reader.loading = false;
    }
    // Clicking an external reading link on a card (Bible Gateway, 1 Enoch source, ...) while it is "Not started" starts it ("Reading now").
    // Never changes a block that is already Reading now or Done. Deferred so the link's own navigation is not disturbed by the card re-rendering.
    function readerLinkStart(e) {
      const t = e.target && e.target.closest ? e.target : null;
      const a = t && t.closest('.block-row a[href]');
      if (!a || reader.el) return;
      const row = a.closest('.block-row'); const id = row && row.id.replace(/^block-/, ''); const b = id && readerBlock(id);
      if (!b || !(b.links || []).some((l) => l.url === a.getAttribute('href'))) return;
      setTimeout(() => { if (!state.blockStatuses[id] || state.blockStatuses[id] === 'upcoming') setBlockStatus(id, 'reading'); }, 0);
    }
    document.addEventListener('click', readerLinkStart);
    document.addEventListener('auxclick', readerLinkStart);  // middle-click opens the link in a new tab too
    document.addEventListener('click', (e) => {
      const t = e.target.closest ? e.target : null;
      if (!t) return;
      const sb = t.closest('.status-btn');
      if (sb && sb.dataset.status === 'upcoming') readerProgClear(sb.dataset.blockId);  // Not started on a card = start over (also 0% in the reader)
      const open = t.closest('.rdr-open, .rdr-title-btn');
      if (open) { readerOpen(open.dataset.rdr, open); return; }
      if (!reader.el || !reader.el.contains(t)) return;
      if (t.closest('[data-rdr-close]')) { readerClose(); return; }
      const f = t.closest('[data-rdr-font]');
      if (f) { readerSetFont(readerFontIdx() + parseInt(f.dataset.rdrFont, 10)); return; }
      const bp = t.closest('[data-rdr-p]');
      if (bp) {
        const n = parseInt(bp.dataset.rdrP, 10); const fromNext = bp.classList.contains('rdr-next');
        if (fromNext) {  // Next finishes the passage you are leaving
          reader.prog.done = Array.from(new Set(reader.prog.done.concat(reader.idx))); reader.prog.frac[reader.idx] = 1;
        }
        readerShow(n); readerProgSave();
        if (fromNext) { const pill = reader.el.querySelector(`.rdr-book[data-rdr-p="${n}"]`); (pill || reader.el.querySelector('.rdr-body')).focus({ preventScroll: true }); }
        return;
      }
      const p = t.closest('[data-rdr-ch]');
      if (p) { readerJump(p.dataset.rdrCh); return; }
      if (t.closest('.rdr-done')) {
        const id = reader.blockId;
        const done = readerIsDone();
        if (done) { reader.armed = false; readerSetStatus(id, 'reading'); }  // undo: back to "Reading now" (and no instant re-complete at the bottom)
        else {
          reader.prog.done = Array.from(new Set(reader.prog.done.concat(reader.idx))); reader.prog.frac[reader.idx] = 1; reader.prog.pos = 1; readerProgSave();
          readerSetStatus(id, 'completed');
        }
        readerStatusBtn(); readerProgUI();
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

