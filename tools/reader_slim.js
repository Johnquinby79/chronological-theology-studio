    // =========================================================================
    // READER SPACE-SAVERS (tools/reader_slim.js + tools/reader_slim.css; gated by READER_SLIM_LIVE in tools/build_preview.py; staging only until John gives the live go-ahead)
    // John [t244u]-[t245u]: give the reader more reading room while keeping the information:
    //   1. Listen pill: the black chapter-audio player is collapsed by default; a "Listen" pill in the title row opens it (and a "Hide player" link / the pill closes it). The open/closed
    //      choice is remembered in localStorage (tts-reader-listen-v1). Chapter audio still follows the chapter on screen (tools/audio.js and tools/chapter_swipe.js are untouched).
    //   2. One horizontally scrollable pill row replaces the passage tabs and the chapter pills: [passage] Ch 16 Ch 17 Ch 18 [passage] Ps 5 Ps 25 ... with the same check marks and
    //      current-chapter highlight; the current pill is scrolled into view. The real passage buttons (.rdr-book) and the current passage's chapter pills (.rdr-pill) are the same
    //      elements as before (moved into the row); the other passages' chapters are extra jump buttons (.rs-far) that switch passage and show that chapter.
    //   3. The header folds to one slim bar (current chapter, Listen pill, close) when the reading area is scrolled down and unfolds on scroll up or at the top. The header floats over the
    //      reading area (position: absolute), so folding never changes the reading area's layout or scroll position: no jump, no feedback loop. Scrolling never checks or completes anything
    //      here (swipe-mode readers do not use scroll for completion at all; the plain reader's own rule is untouched).
    // =========================================================================
    (function readerSlim() {
      'use strict';
      const LISTEN_KEY = 'tts-reader-listen-v1';
      const HEAD_SVG = '<svg aria-hidden="true" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 14v-2a9 9 0 0 1 18 0v2"/><path d="M21 15.5a2 2 0 0 1-2 2h-1v-5h1a2 2 0 0 1 2 2zM3 15.5a2 2 0 0 0 2 2h1v-5H5a2 2 0 0 0-2 2z"/></svg>';
      const SLIM_H = 52;
      const reduce = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
      const listenWanted = () => { try { return localStorage.getItem(LISTEN_KEY) === '1'; } catch (e) { return false; } };
      const listenSave = (v) => { try { localStorage.setItem(LISTEN_KEY, v ? '1' : '0'); } catch (e) { /* storage blocked */ } };
      const q = (s) => (reader.el ? reader.el.querySelector(s) : null);
      const trimLabel = (l) => l.replace(/\s+\d+(?:\s*[–-]\s*\d+)?$/, '');

      // ---- which chapter is current (for the slim bar)
      function curLabel() {
        const p = reader.passages[Math.max(0, reader.idx)]; if (!p) return '';
        let c = reader.cs && reader.cs.active != null ? reader.cs.active : null;
        if (c == null) { const a = q('.rdr-pill[aria-current="true"]'); c = a ? +a.dataset.rdrCh : null; }
        if (c == null && !reader.loading && reader.prog) { try { const k = readerCurrentChapter(p)[0]; c = p.chs[k - 1]; } catch (e) { c = null; } }
        if (c == null) return p.label;
        return p.psalms ? 'Psalm ' + c : trimLabel(p.label) + ' ' + c;
      }
      function updCur() { const el = q('.rs-cur'); if (!el) return; const t = curLabel(); if (el.textContent !== t) el.textContent = t; }

      // ---- the merged row
      function build() {
        const rs = reader.rs, row = q('.rs-row'); if (!rs || !row) return;
        const ps = reader.passages, cur = Math.max(0, reader.idx), sig = cur + ':' + ps.length;
        if (row.dataset.rsSig !== sig) {
          const a = document.activeElement, hadFocus = a && row.contains(a) && a !== row ? a : null;
          row.querySelectorAll('.rs-far').forEach((x) => x.remove());
          const pillsNav = row.querySelector('.rdr-pills'), order = [];
          ps.forEach((p, j) => {
            if (ps.length > 1) { const b = row.querySelector('.rdr-book[data-rdr-p="' + j + '"]'); if (b) order.push(b); }
            if (j === cur) order.push(pillsNav);
            else p.chs.forEach((c) => {
              const x = document.createElement('button'); x.type = 'button'; x.className = 'rs-far'; x.dataset.rsP = String(j); x.dataset.rsC = String(c);
              x.textContent = (p.psalms ? 'Ps ' : 'Ch ') + c; x.setAttribute('aria-label', x.textContent + ' (' + p.label + ')');
              order.push(x);
            });
          });
          order.forEach((n) => row.appendChild(n));
          row.dataset.rsSig = sig;
          if (hadFocus && document.contains(hadFocus)) hadFocus.focus({ preventScroll: true });
        }
        marks(); updCur(); reveal();
      }
      // check marks on the other passages' chapters (the current passage's pills are marked by chapter_swipe.js as before)
      function marks() {
        const row = q('.rs-row'); if (!row || !reader.prog) return;
        const cd = reader.cs && reader.prog.chDone ? reader.prog.chDone : null;
        row.querySelectorAll('.rs-far').forEach((x) => {
          const j = +x.dataset.rsP, c = +x.dataset.rsC, d = !!(cd && (cd[j] || []).includes(c)), p = reader.passages[j];
          x.classList.toggle('csw-done', d);
          x.setAttribute('aria-label', x.textContent + ' (' + p.label + (d ? ', checked' : '') + ')');
        });
      }
      let revealRaf = 0;
      function reveal() {
        if (revealRaf) return;
        revealRaf = requestAnimationFrame(() => {
          revealRaf = 0;
          const row = q('.rs-row'); if (!row || !reader.rs || row.scrollWidth <= row.clientWidth + 1) return;
          const a = row.querySelector('.rdr-pill[aria-current="true"]') || row.querySelector('.rdr-book[aria-current="true"]'); if (!a) return;
          const left = Math.max(0, a.offsetLeft - (row.clientWidth - a.offsetWidth) / 2);
          if (Math.abs(row.scrollLeft - left) > 1) row.scrollTo({ left: left, behavior: reduce() ? 'auto' : 'smooth' });
        });
      }
      function goFar(j, c) {
        const rs = reader.rs; if (!rs || reader.loading || j === reader.idx) return;
        if (reader.cs) reader.cs.want = c; else rs.wantJump = c;  // swipe readers open on the chapter; the plain reader scrolls to it once the passage is in
        rs.wantFocus = c;
        readerShow(j); readerProgSave();
      }

      // ---- header height (the header floats over the reading area; the reading area is padded by the full header's height)
      function measure() {
        const rs = reader.rs, panel = q('.rdr-panel'); if (!rs || !panel) return;
        const head = panel.querySelector('.rdr-head'), top = head.querySelector('.rdr-head-top'), fin = head.querySelector('.rs-fold-in'), body = panel.querySelector('.rdr-body');
        if (!rs.slim) {
          const cs = getComputedStyle(head);
          rs.fullH = Math.ceil(parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom) + parseFloat(cs.borderBottomWidth || 0) + top.offsetHeight + fin.scrollHeight);
        }
        if (rs.fullH && (body.scrollTop <= 4 || !rs.headH)) { panel.style.setProperty('--rs-head', rs.fullH + 'px'); rs.headH = rs.fullH; }
      }
      let measureRaf = 0;
      function sched() { if (measureRaf) return; measureRaf = requestAnimationFrame(() => { measureRaf = 0; if (reader.rs) measure(); }); }

      // ---- fold / unfold
      function setSlim(on) {
        const rs = reader.rs, panel = q('.rdr-panel'); if (!rs || !panel || rs.slim === on) return;
        const fold = panel.querySelector('.rs-fold'), body = panel.querySelector('.rdr-body');
        if (on && fold.contains(document.activeElement)) body.focus({ preventScroll: true });  // never leave focus inside the folded part
        rs.slim = on; rs.acc = 0; panel.classList.toggle('rs-slim', on); fold.inert = on;
        updCur();
        if (!on) { reveal(); sched(); }
      }
      function threshold() { const rs = reader.rs; return Math.max(60, 0.6 * Math.max(0, (rs.fullH || 220) - SLIM_H)); }
      function onScroll() {
        const rs = reader.rs, body = q('.rdr-body'); if (!rs || !body) return;
        const top = Math.max(0, body.scrollTop), d = top - rs.last; rs.last = top;
        if (top <= 2) { rs.acc = 0; rs.hold = 0; if (rs.slim) setSlim(false); measure(); return; }
        if (!d || Math.abs(d) > 400) { rs.acc = 0; return; }  // a jump made by the reader itself (new chapter, resume): never a gesture
        if ((d > 0) !== (rs.acc > 0)) rs.acc = 0;
        rs.acc += d;
        if (!rs.slim) {
          const range = body.scrollHeight - body.clientHeight, need = Math.max(threshold(), rs.hold + 160);
          if (rs.acc >= 12 && top >= need && range >= need + 80) setSlim(true);
        } else if (rs.acc <= -16) setSlim(false);
        if (!reader.cs) { if (!rs.curRaf) rs.curRaf = requestAnimationFrame(() => { if (reader.rs) { reader.rs.curRaf = 0; updCur(); } }); }
      }

      // ---- Listen pill
      function setListen(open) {
        const rs = reader.rs, panel = q('.rdr-panel'); if (!rs || !panel) return;
        panel.classList.toggle('rs-listen', open);
        const b = q('.rs-listen-btn'); if (b) b.setAttribute('aria-expanded', String(open));
        listenSave(open);
        if (open && rs.slim) { rs.hold = Math.max(0, q('.rdr-body').scrollTop); setSlim(false); }
        sched();
      }
      function playing() { try { return !!(typeof BSB !== 'undefined' && BSB.el && !BSB.el.paused); } catch (e) { return false; } }
      function paintPlaying() {
        const b = q('.rs-listen-btn'); if (!b) return;
        const on = playing(); b.classList.toggle('is-playing', on);
        b.setAttribute('aria-label', on ? 'Listen: chapter audio is playing' : 'Listen: chapter audio');
      }
      ['play', 'pause', 'ended'].forEach((ev) => document.addEventListener(ev, () => { if (reader.rs) paintPlaying(); }, true));

      // ---- plain reader (Scripture Search "Read here"): jumps and the current-chapter label account for the floating header
      const prevJump = readerJump;
      readerJump = function (c) {
        const r = prevJump.apply(this, arguments);
        const rs = reader.rs;
        if (rs && !reader.cs && rs.headH && reader.el) { const body = q('.rdr-body'); if (body && body.querySelector('#rdr-ch-' + c)) readerScrollTo(Math.max(0, body.scrollTop - rs.headH)); }
        return r;
      };
      const prevCur = readerCurrentChapter;
      readerCurrentChapter = function (p) {
        const rs = reader.rs; if (!rs || !reader.el) return prevCur.apply(this, arguments);
        const body = q('.rdr-body'); let k = 0;
        body.querySelectorAll('.rdr-ch').forEach((x, i) => { if (x.offsetTop - body.offsetTop <= body.scrollTop + 24 + (rs.headH || 0)) k = i; });
        return [k + 1, Math.max(1, p.chs.length)];
      };
      const prevUI = readerProgUI;
      readerProgUI = function () { const r = prevUI.apply(this, arguments); if (reader.rs) marks(); return r; };

      // ---- open / close
      function setup() {
        const el = reader.el, panel = el.querySelector('.rdr-panel'), head = panel.querySelector('.rdr-head'), body = panel.querySelector('.rdr-body');
        const top = head.querySelector('.rdr-head-top'), tools = head.querySelector('.rdr-tools'), books = head.querySelector('.rdr-books'), pills = head.querySelector('.rdr-pills');
        const meta = head.querySelector('.rdr-meta'), expect = head.querySelector('.rdr-expect'), hint = head.querySelector('.csw-hint'), audio = head.querySelector('.rdr-audio');
        const rs = reader.rs = { slim: false, last: 0, acc: 0, hold: 0, fullH: 0, headH: 0, wantJump: null, wantFocus: null, curRaf: 0 };
        panel.classList.add('rs-on');
        // title row: current chapter (shown only in the slim bar) and the Listen pill
        top.insertBefore(Object.assign(document.createElement('span'), { className: 'rs-cur' }), tools);
        if (audio) {
          tools.insertAdjacentHTML('afterbegin', '<button type="button" class="rs-listen-btn" aria-controls="rsAudio" aria-expanded="false" aria-label="Listen: chapter audio">' + HEAD_SVG + '<span>Listen</span></button>');
          const au = document.createElement('div'); au.className = 'rs-au'; au.id = 'rsAudio';
          audio.parentNode.insertBefore(au, audio); au.appendChild(audio);
          au.insertAdjacentHTML('beforeend', '<button type="button" class="rs-au-hide">Hide player ▴</button>');
          if (listenWanted()) { panel.classList.add('rs-listen'); tools.querySelector('.rs-listen-btn').setAttribute('aria-expanded', 'true'); }
        }
        // the merged row: passage buttons and chapter pills in one scrolling line
        const row = document.createElement('nav'); row.className = 'rs-row'; row.setAttribute('aria-label', 'Passages and chapters in this reading');
        (books || pills).parentNode.insertBefore(row, books || pills);
        if (books) { Array.from(books.querySelectorAll('.rdr-book')).forEach((b) => row.appendChild(b)); books.remove(); }
        row.appendChild(pills); pills.removeAttribute('aria-label'); pills.setAttribute('role', 'presentation');
        // the folding part of the header
        const fold = document.createElement('div'); fold.className = 'rs-fold'; const fin = document.createElement('div'); fin.className = 'rs-fold-in'; fold.appendChild(fin);
        head.appendChild(fold);
        [meta, expect, row, hint, head.querySelector('.rs-au')].forEach((n) => { if (n) fin.appendChild(n); });
        // events
        head.addEventListener('click', (e) => {
          const t = e.target.closest ? e.target : null; if (!t) return;
          const far = t.closest('.rs-far'); if (far) { goFar(+far.dataset.rsP, +far.dataset.rsC); return; }
          if (t.closest('.rs-listen-btn')) { setListen(!panel.classList.contains('rs-listen')); return; }
          if (t.closest('.rs-au-hide')) { setListen(false); const b = q('.rs-listen-btn'); if (b) b.focus({ preventScroll: true }); }
        });
        row.addEventListener('wheel', (e) => { if (Math.abs(e.deltaY) > Math.abs(e.deltaX) && row.scrollWidth > row.clientWidth) { row.scrollLeft += e.deltaY; e.preventDefault(); } }, { passive: false });
        body.addEventListener('scroll', onScroll, { passive: true });
        // keep the row, the label and the header's height current
        const mo = new MutationObserver(() => {  // a passage has loaded: refresh the row, unfold at the top, honour a pending jump / focus
          if (!reader.rs || !body.querySelector('.rdr-ch')) return;
          build();
          if (body.scrollTop <= 2 && rs.slim) setSlim(false);
          measure();
          if (rs.wantJump != null) { const c = rs.wantJump; rs.wantJump = null; readerJump(c); }
          if (rs.wantFocus != null) { const c = rs.wantFocus; rs.wantFocus = null; const pl = q('.rdr-pill[data-rdr-ch="' + c + '"]'); if (pl) pl.focus({ preventScroll: true }); }
        });
        mo.observe(body, { childList: true });
        const mo2 = new MutationObserver(() => { updCur(); reveal(); });
        mo2.observe(row, { subtree: true, attributes: true, attributeFilter: ['aria-current'] });
        if (audio) { const mo3 = new MutationObserver(() => { sched(); paintPlaying(); }); mo3.observe(audio, { childList: true, attributes: true, attributeFilter: ['hidden'] }); }
        if (window.ResizeObserver) { const ro = new ResizeObserver(sched); [top, meta, expect, row, hint, head.querySelector('.rs-au'), panel].forEach((n) => { if (n) ro.observe(n); }); }
        build(); measure(); paintPlaying();
      }
      const prevOpen = readerOpen;
      readerOpen = function (id) {
        const r = prevOpen.apply(this, arguments);
        if (!reader.el || reader.blockId !== id) return r;
        setup();
        return r;
      };
      const prevClose = readerClose;
      readerClose = function () { if (reader.rs) { cancelAnimationFrame(measureRaf); measureRaf = 0; if (reader.rs.curRaf) cancelAnimationFrame(reader.rs.curRaf); reader.rs = null; } return prevClose.apply(this, arguments); };
    })();
