    // =========================================================================
    // CHAPTER SWIPE (tools/chapter_swipe.js + tools/chapter_swipe.css; gated by CHAPTER_SWIPE_LIVE in tools/build_preview.py; staging only until John gives the live go-ahead)
    // John [t239u]-[t243u]: inside the reader, every reading block with more than one chapter/psalm in total (all canons) shows ONE chapter/psalm per screen, so scrolling can
    // never run into the next one, and completion takes a small deliberate act:
    //   swipe left (|dx| >= 60 px and |dx| > 1.5 x |dy|), the "Complete & Next" button or the Right arrow = check this chapter off and move on (into the next passage at the end
    //     of a passage; on the last chapter of the last passage the block becomes Done);
    //   swipe right, the "Previous" button or the Left arrow = step back and UNCHECK the chapter you return to (a Done block goes back to "Reading now");
    //   the pills at the top only jump/peek: they never check or uncheck anything.
    // Blocks with a single chapter (e.g. Obadiah) keep the plain reader. Per-chapter completion is chDone: { "<passage index>": [chapter numbers] } in the block's record in
    // tts-reader-progress-v1 (beside done / frac / last / pos). A passage is Done when all its chapters are checked, the block when all its passages are. Marking the block Done
    // checks everything; Not started clears it; a block that is already Done (or a passage already finished by scrolling) starts out checked. chDone is part of the progress
    // export / import (blocks that are not Done) and Sync keeps the union of the chapters checked on each device (tools/build_preview.py).
    // =========================================================================
    (function chapterSwipe() {
      'use strict';
      const swipeCache = {};
      const passagesOf = (id) => { const b = readerBlock(id); return b ? readerPassages(b) : null; };
      function isSwipe(id) {  // more than one chapter/psalm in total; never the one-off "Read here" blocks opened from Scripture Search (scr-...)
        if (!id || /^scr-/.test(id)) return false;
        if (id in swipeCache) return swipeCache[id];
        const ps = passagesOf(id);
        return (swipeCache[id] = !!ps && ps.reduce((n, p) => n + p.chs.length, 0) > 1);
      }
      const on = () => !!(reader.el && reader.blockId && reader.cs && isSwipe(reader.blockId));
      const lbl = (p, c) => (p.psalms ? 'Ps ' : 'Ch ') + c;
      const fullLbl = (p, c) => p.psalms ? 'Ps ' + c : p.label.replace(/\s+\d+(?:\s*[–-]\s*\d+)?$/, '') + ' ' + c;  // across a passage boundary the book name matters
      const sortNum = (a) => a.sort((x, y) => x - y);
      const cdOf = () => (reader.prog && reader.prog.chDone) || {};
      const ccIs = (i, c) => (cdOf()[i] || []).includes(c);
      const fullIn = (cd, ps, i) => (cd[i] || []).length === ps[i].chs.length;
      const fullPassages = (cd, ps) => ps.map((q, i) => i).filter((i) => fullIn(cd, ps, i));
      const allIn = (cd, ps) => ps.every((q, i) => fullIn(cd, ps, i));
      const full = (i) => fullIn(cdOf(), reader.passages, i);
      const allDone = () => allIn(cdOf(), reader.passages);
      function ccCount() { let t = 0, c = 0; reader.passages.forEach((p, i) => { t += p.chs.length; c += (cdOf()[i] || []).length; }); return [c, t]; }
      function cleanCd(raw, ps) {  // only real chapters of real passages, no duplicates, sorted
        const cd = {};
        if (raw && typeof raw === 'object') Object.keys(raw).forEach((k) => {
          const i = +k;
          if (Number.isInteger(i) && i >= 0 && i < ps.length && Array.isArray(raw[k])) {
            const a = sortNum(raw[k].filter((c, j, arr) => ps[i].chs.includes(c) && arr.indexOf(c) === j));
            if (a.length) cd[i] = a;
          }
        });
        return cd;
      }
      const fillCd = (ps) => { const cd = {}; ps.forEach((q, i) => { cd[i] = q.chs.slice(); }); return cd; };
      function trimLast(cd, ps) {  // block no longer Done: the last chapter of the last passage is open again
        const i = ps.length - 1, a = (cd[i] || []).slice(0, -1);
        if (a.length) cd[i] = a; else delete cd[i];
      }
      // the record of a block: what is checked, given its status (Done = everything; not Done = never everything)
      function normalize(id, ps, raw) {
        raw = raw || {};
        const cd = cleanCd(raw.chDone, ps);
        (Array.isArray(raw.done) ? raw.done : []).forEach((i) => {  // passages already finished by scrolling (before chapters were checked one by one) or on a device without this feature
          if (Number.isInteger(i) && i >= 0 && i < ps.length) cd[i] = ps[i].chs.slice();
        });
        if (state.blockStatuses[id] === 'completed') return fillCd(ps);
        if (allIn(cd, ps)) trimLast(cd, ps);
        return cd;
      }

      // ---- storage: chDone rides along in the block's progress record
      const prevLoad = readerProgLoad;
      readerProgLoad = function (id, n) {
        const p = prevLoad.apply(this, arguments);
        if (!isSwipe(id)) return p;
        const ps = passagesOf(id); if (!ps) return p;
        const cd = normalize(id, ps, readerProgAll()[id]);
        p.chDone = cd; p.done = fullPassages(cd, ps);
        if (state.blockStatuses[id] !== 'completed') {  // resume at the first passage that still has an unchecked chapter
          const k = ps.findIndex((q, i) => !fullIn(cd, ps, i));
          if (k >= 0) { p.last = k; p.pos = 0; }
        }
        return p;
      };
      function ccWrite(id, mut) {  // change a block's saved record while its reader is closed
        try { const a = readerProgAll(), o = a[id] || {}; mut(o); a[id] = o; localStorage.setItem(READER_PROG_KEY, JSON.stringify(a)); } catch (e) { /* storage blocked */ }
      }
      const reading = (id) => reader.el && reader.blockId === id && reader.prog;
      const prevSet = setBlockStatus;
      setBlockStatus = function (id, next) {
        const was = state.blockStatuses[id];
        const r = prevSet.apply(this, arguments);
        if (!isSwipe(id)) return r;
        const ps = passagesOf(id);
        if (next === 'completed') {  // the whole block marked Done (card or reader footer): every chapter checked
          const cd = fillCd(ps), idx = ps.map((q, i) => i);
          if (reading(id)) { reader.prog.chDone = cd; reader.prog.done = idx; readerProgSave(); ccRefresh(); } else ccWrite(id, (o) => { o.chDone = cd; o.done = idx; });
        } else if (next === 'upcoming') {  // Not started: start over
          if (reading(id)) { reader.prog.chDone = {}; reader.prog.done = []; ccRefresh(); } else readerProgClear(id);
        } else if (next === 'reading' && was === 'completed') {  // Done undone (card or reader footer): not everything stays checked
          if (reading(id)) { if (allDone()) { trimLast(reader.prog.chDone, ps); reader.prog.done = fullPassages(reader.prog.chDone, ps); readerProgSave(); } ccRefresh(); }
          else ccWrite(id, (o) => { const cd = cleanCd(o.chDone, ps); if (allIn(cd, ps)) { trimLast(cd, ps); o.chDone = cd; o.done = fullPassages(cd, ps); } });
        }
        return r;
      };
      function ccSet(i, c, v) {
        const cd = reader.prog.chDone, a = (cd[i] || []).filter((x) => x !== c);
        if (v) a.push(c);
        sortNum(a);
        if (a.length) cd[i] = a; else delete cd[i];
        reader.prog.done = fullPassages(cd, reader.passages);
        reader.prog.frac[i] = a.length / reader.passages[i].chs.length;
        clearTimeout(reader.saveT); readerProgSave();
      }
      // block Done follows the chapters: all checked -> Done; a chapter unchecked in a Done block -> back to "Reading now"
      function ccSettle() {
        if (allDone() && !readerIsDone()) { reader.armed = false; readerSetStatus(reader.blockId, 'completed'); readerStatusBtn(); return 'done'; }
        if (!allDone() && readerIsDone()) { reader.armed = false; readerSetStatus(reader.blockId, 'reading'); readerStatusBtn(); }
        return '';
      }

      // ---- backup: chDone goes into the progress export (blocks that are not Done; Done blocks are implied) and comes back with the import
      const prevExport = buildExportObject;
      buildExportObject = function () {
        const o = prevExport.apply(this, arguments), all = readerProgAll(), out = {};
        Object.keys(all).forEach((id) => {
          if (!isSwipe(id) || state.blockStatuses[id] === 'completed' || !all[id] || !all[id].chDone) return;
          const cd = cleanCd(all[id].chDone, passagesOf(id)); if (Object.keys(cd).length) out[id] = cd;
        });
        if (Object.keys(out).length) o.chDone = out;
        return o;
      };
      const prevImport = applyImport;
      applyImport = function (text) {
        let obj = null; try { obj = decodeInput(text); } catch (e) { obj = null; }
        const r = prevImport.apply(this, arguments);
        if (obj) {  // the import replaces the saved chapters of every multi-chapter block (Done blocks are filled in when their reader opens)
          const imp = obj.chDone && typeof obj.chDone === 'object' ? obj.chDone : {}, all = readerProgAll();
          new Set(Object.keys(all).concat(Object.keys(imp))).forEach((id) => {
            if (!isSwipe(id)) return;
            const ps = passagesOf(id), cd = cleanCd(imp[id], ps);
            if (!all[id] && !Object.keys(cd).length) return;
            ccWrite(id, (o) => { o.chDone = cd; o.done = fullPassages(cd, ps); });
          });
        }
        return r;
      };

      // ---- progress bar: chapters checked, not scroll position
      const prevUI = readerProgUI;
      readerProgUI = function () {
        prevUI.apply(this, arguments);
        if (!on() || !reader.prog || !reader.prog.chDone) return;
        const done = readerIsDone(), c = ccCount(), pct = done ? 100 : Math.round(c[0] / c[1] * 100);
        const p = reader.passages[reader.idx] || reader.passages[0];
        const label = done ? 'Completed ✓' : (reader.passages.length > 1 ? p.label + ' · ' : '') + c[0] + ' of ' + c[1] + ' checked';
        reader.el.querySelector('.rdr-prog').classList.toggle('is-done', done);
        reader.el.querySelector('.rdr-prog-label').textContent = label;
        reader.el.querySelector('.rdr-prog-pct').textContent = pct + '%';
        reader.el.querySelector('.rdr-prog-fill').style.width = pct + '%';
        const bar = reader.el.querySelector('.rdr-prog-track');
        bar.setAttribute('aria-valuenow', String(pct)); bar.setAttribute('aria-valuetext', label + ', ' + pct + '%');
      };
      // scrolling only remembers where you were: it never checks a chapter, a passage or the block
      const prevScroll = readerOnScroll;
      readerOnScroll = function () {
        if (!on()) return prevScroll.apply(this, arguments);
        if (!reader.prog || reader.loading || reader.idx < 0) return;
        const body = reader.el.querySelector('.rdr-body'), max = body.scrollHeight - body.clientHeight;
        reader.prog.last = reader.idx; reader.prog.pos = max > 2 ? Math.min(1, Math.max(0, body.scrollTop / max)) : 0;
        clearTimeout(reader.saveT); reader.saveT = setTimeout(readerProgSave, 250);
        readerProgUI();
      };

      // ---- toast, pills, per-chapter controls
      function ccToast(msg, tone) {
        if (!reader.el) return;
        const t = reader.el.querySelector('.csw-toast');
        if (t) { t.textContent = msg; t.className = 'csw-toast is-on' + (tone ? ' csw-' + tone : ''); clearTimeout(reader.cs.tt); reader.cs.tt = setTimeout(() => t.classList.remove('is-on'), 1900); }
        const live = reader.el.querySelector('.rdr-live'); if (live) live.textContent = msg;
      }
      function ccRefresh() {
        if (!reader.el || !reader.prog) return;
        if (!reader.loading && on()) {
          const i = reader.idx, p = reader.passages[i];
          if (p) reader.el.querySelectorAll('.rdr-pill').forEach((x) => {
            const c = +x.dataset.rdrCh, d = ccIs(i, c);
            x.classList.toggle('csw-done', d);
            if (d) x.setAttribute('aria-label', lbl(p, c) + ' (checked)'); else x.removeAttribute('aria-label');
          });
        }
        readerProgUI();
      }
      const chsShown = () => Array.from(reader.el.querySelectorAll('.rdr-body .rdr-ch')).map((s) => +s.dataset.cswCh || +s.id.replace('rdr-ch-', ''));
      function navHtml(i, p, c, chs) {
        const k = chs.indexOf(c), last = k === chs.length - 1 && i === reader.passages.length - 1;
        let next;
        if (last) next = 'Complete final chapter ✓';
        else if (k < chs.length - 1) next = 'Complete &amp; Next: ' + lbl(p, chs[k + 1]) + ' →';
        else { const q = reader.passages[i + 1]; next = 'Complete &amp; Next: ' + readerEsc(fullLbl(q, q.chs[0])) + ' →'; }
        const first = k === 0 && i === 0;
        return '<div class="csw-nav"><button type="button" class="csw-prev" data-csw-act="back" aria-label="Previous chapter (unchecks it)"' + (first ? ' disabled' : '') + '>← Previous</button>' +
          '<button type="button" class="csw-next" data-csw-act="fwd">' + next + '</button></div>';
      }
      function ccDecorate(body) {
        if (!on() || !reader.prog || !reader.prog.chDone) return;
        const secs = Array.from(body.querySelectorAll('.rdr-ch')); if (!secs.length || secs[0].dataset.csw) return;
        const i = reader.idx, p = reader.passages[i];
        const chs = secs.map((s) => +s.id.replace('rdr-ch-', ''));
        secs.forEach((sec, k) => { sec.dataset.csw = '1'; sec.dataset.cswCh = String(chs[k]); sec.insertAdjacentHTML('beforeend', navHtml(i, p, chs[k], chs)); });
        let want = reader.cs.want; reader.cs.want = null;
        if (want === 'last') want = chs[chs.length - 1];
        if (!chs.includes(want)) want = chs.find((c) => !ccIs(i, c));
        if (want === undefined) want = chs[0];
        cswActivate(want, 0);
        ccRefresh();
      }

      // ---- one chapter at a time
      function cswActivate(c, dir) {
        const body = reader.el.querySelector('.rdr-body');
        body.querySelectorAll('.rdr-ch').forEach((s) => {
          const shown = +s.dataset.cswCh === c;
          s.classList.toggle('csw-hidden', !shown); s.classList.remove('csw-in-fwd', 'csw-in-back'); s.style.transform = '';
          if (shown && dir) { void s.offsetWidth; s.classList.add(dir > 0 ? 'csw-in-fwd' : 'csw-in-back'); }
        });
        reader.cs.active = c;
        const nav = reader.el.querySelector('.rdr-pills');
        reader.el.querySelectorAll('.rdr-pill').forEach((x) => {
          const cur = +x.dataset.rdrCh === c; x.setAttribute('aria-current', cur ? 'true' : 'false');
          if (cur && nav) nav.scrollLeft = Math.max(0, x.offsetLeft - nav.clientWidth / 2 + x.offsetWidth / 2);
        });
        body.scrollTop = 0;
        try { if (BSB.slug && BSB.chs.includes(c) && c !== BSB.ch) bsbLoad(c, !!(BSB.el && !BSB.el.paused)); } catch (e) { /* chapter audio follows the chapter on screen */ }
      }
      function cswFwd() {
        if (!on() || reader.loading || reader.cs.active == null) return;
        const i = reader.idx, p = reader.passages[i], c = reader.cs.active, chs = chsShown(), k = chs.indexOf(c);
        ccSet(i, c, true);
        let msg = '✓ ' + lbl(p, c) + ' completed';
        if (k < chs.length - 1) cswActivate(chs[k + 1], 1);
        else if (i < reader.passages.length - 1) { reader.cs.want = 'first'; readerShow(i + 1); }
        if (ccSettle() === 'done') msg += ' · Reading complete 🎉';
        ccRefresh(); ccToast(msg, 'ok');
      }
      function cswBack() {
        if (!on() || reader.loading || reader.cs.active == null) return;
        const i = reader.idx, p = reader.passages[i], c = reader.cs.active, chs = chsShown(), k = chs.indexOf(c);
        let msg;
        if (k > 0) { ccSet(i, chs[k - 1], false); cswActivate(chs[k - 1], -1); msg = lbl(p, chs[k - 1]) + ' unchecked'; }
        else if (i > 0) {
          const q = reader.passages[i - 1], pc = q.chs[q.chs.length - 1];
          ccSet(i - 1, pc, false); reader.cs.want = 'last'; readerShow(i - 1); msg = lbl(q, pc) + ' unchecked';
        } else { ccToast('Start of this reading', ''); return; }
        ccSettle(); ccRefresh(); ccToast(msg, 'undo');
      }
      const prevJump = readerJump;
      readerJump = function (c) {
        if (!on()) return prevJump.apply(this, arguments);
        if (reader.loading) return;
        const cc = +c, chs = chsShown(); if (!chs.includes(cc)) return;
        const k0 = chs.indexOf(reader.cs.active), k1 = chs.indexOf(cc);
        if (k0 !== k1) cswActivate(cc, k1 > k0 ? 1 : -1);  // peeking never checks or unchecks anything
      };
      function cswSwipe(body) {
        let g = null;
        const sec = () => body.querySelector('.rdr-ch:not(.csw-hidden)');
        const hints = () => reader.el && reader.el.querySelectorAll('.csw-edge');
        function clear() {
          const s = sec(); if (s) { s.classList.remove('csw-drag'); s.style.transform = ''; }
          const h = hints(); if (h) h.forEach((x) => x.classList.remove('is-on', 'is-ready'));
          g = null;
        }
        function drag() {
          const s = sec(), p = reader.passages[reader.idx]; if (!s || !p) return;
          const ok = Math.abs(g.dx) > 10 && Math.abs(g.dx) > 1.5 * Math.abs(g.dy);
          const hs = hints();
          if (!ok) { s.classList.remove('csw-drag'); s.style.transform = ''; hs.forEach((x) => x.classList.remove('is-on', 'is-ready')); return; }
          s.classList.add('csw-drag'); s.style.transform = 'translateX(' + Math.max(-90, Math.min(90, g.dx * 0.6)) + 'px)';
          const ready = Math.abs(g.dx) >= 60, fwd = g.dx < 0, c = reader.cs.active, chs = chsShown(), k = chs.indexOf(c);
          const hr = reader.el.querySelector('.csw-edge-r'), hl = reader.el.querySelector('.csw-edge-l');
          hr.classList.toggle('is-on', fwd); hr.classList.toggle('is-ready', fwd && ready);
          hl.classList.toggle('is-on', !fwd); hl.classList.toggle('is-ready', !fwd && ready);
          hr.textContent = '✓ Complete ' + lbl(p, c) + ' →';
          let back = 'Start of this reading';
          if (k > 0) back = '← Uncheck ' + lbl(p, chs[k - 1]); else if (reader.idx > 0) { const q = reader.passages[reader.idx - 1]; back = '← Uncheck ' + fullLbl(q, q.chs[q.chs.length - 1]); }
          hl.textContent = back;
        }
        body.addEventListener('pointerdown', (e) => { if (e.pointerType === 'mouse' || !e.isPrimary || reader.loading) return; g = { id: e.pointerId, x: e.clientX, y: e.clientY, dx: 0, dy: 0 }; });
        body.addEventListener('pointermove', (e) => { if (!g || e.pointerId !== g.id) return; g.dx = e.clientX - g.x; g.dy = e.clientY - g.y; drag(); });
        body.addEventListener('pointerup', (e) => {
          if (!g || e.pointerId !== g.id) return;
          const dx = g.dx, dy = g.dy; clear();
          if (Math.abs(dx) >= 60 && Math.abs(dx) > 1.5 * Math.abs(dy)) { if (dx < 0) cswFwd(); else cswBack(); }  // deliberate horizontal drag only
        });
        body.addEventListener('pointercancel', clear);
      }

      // ---- open / close
      const prevOpen = readerOpen;
      readerOpen = function (id) {
        const r = prevOpen.apply(this, arguments);
        if (!isSwipe(id) || !reader.el || reader.blockId !== id) return r;
        reader.cs = { active: null, want: null, tt: 0, mo: null };
        const panel = reader.el.querySelector('.rdr-panel'), body = reader.el.querySelector('.rdr-body');
        panel.classList.add('csw-on');
        reader.el.querySelector('.rdr-pills').insertAdjacentHTML('afterend', '<p class="csw-hint" id="cswHint"><span class="csw-h-touch">Swipe left to complete &amp; advance · Swipe right to go back</span><span class="csw-h-key">Press → or Complete &amp; Next to complete &amp; advance · ← or Previous to go back</span></p>');
        body.setAttribute('aria-describedby', 'cswHint');
        reader.el.querySelector('.rdr-foot').insertAdjacentHTML('afterbegin', '<div class="csw-toast" aria-hidden="true"></div>');
        panel.insertAdjacentHTML('beforeend', '<div class="csw-edge csw-edge-l" aria-hidden="true"></div><div class="csw-edge csw-edge-r" aria-hidden="true"></div>');
        reader.cs.mo = new MutationObserver(() => ccDecorate(body)); reader.cs.mo.observe(body, { childList: true });
        cswSwipe(body);
        ccDecorate(body);
        return r;
      };
      const prevClose = readerClose;
      readerClose = function () {
        if (reader.cs) { if (reader.cs.mo) reader.cs.mo.disconnect(); clearTimeout(reader.cs.tt); reader.cs = null; }
        return prevClose.apply(this, arguments);
      };

      // ---- clicks (capture: the footer's Next on these blocks must not mark the passage done) and keys
      document.addEventListener('click', (e) => {
        const t = e.target && e.target.closest ? e.target : null; if (!t || !on() || !reader.el.contains(t)) return;
        const nx = t.closest('.rdr-next');
        if (nx) {
          e.stopImmediatePropagation(); e.preventDefault();
          const n = parseInt(nx.dataset.rdrP, 10); reader.cs.want = 'first';
          readerShow(n); readerProgSave();
          const pill = reader.el.querySelector('.rdr-book[data-rdr-p="' + n + '"]'); (pill || reader.el.querySelector('.rdr-body')).focus({ preventScroll: true });
        }
      }, true);
      document.addEventListener('click', (e) => {
        const t = e.target && e.target.closest ? e.target : null; if (!t || !on() || !reader.el.contains(t)) return;
        const act = t.closest('[data-csw-act]');
        if (act) { if (act.dataset.cswAct === 'fwd') cswFwd(); else cswBack(); }
      });
      document.addEventListener('keydown', (e) => {
        if (!on() || e.defaultPrevented || e.repeat || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return;
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        const a = document.activeElement, tag = a && a.tagName;
        if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (a && a.isContentEditable)) return;
        e.preventDefault();
        if (e.key === 'ArrowRight') cswFwd(); else cswBack();
      });
    })();
