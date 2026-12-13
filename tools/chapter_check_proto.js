    // =========================================================================
    // CHAPTER-CHECK PROTOTYPES (tools/chapter_check_proto.js + tools/chapter_check_proto.css; STAGING ONLY until CHAPTER_CHECK_PROTO_LIVE = True in tools/build_preview.py)
    // John [t239u]-[t241u]: per-chapter / per-psalm completion inside the reader, tried two ways on two neighbouring Era 3 blocks so he can compare them and choose:
    //   Option A (block e3-6, 2 Samuel 16–18; Psalms 5, 25, 41, 69): ONE chapter/psalm per screen. A deliberate swipe left completes it and moves on; a swipe right goes
    //     back and unchecks the chapter it returns to. Buttons and the Left/Right arrow keys do the same. Nothing is checked by scrolling.
    //   Option B (block e3-5, 2 Samuel 13–15; Psalms 3, 4, 12, 13, 28, 55): the usual stacked vertical reading, with a "Mark Ch 13 done" button at the end of every chapter/psalm.
    // Per-chapter completion lives in the reader's own record (tts-reader-progress-v1): chDone: { "<passage index>": [chapter numbers] } next to done / frac / last / pos.
    // A passage is Done when all of its chapters are checked; the block is Done when all of its passages are. Marking the block Done on its card checks everything;
    // Not started clears it (the reader already clears the whole record). Every other block is untouched. The two banner links open each prototype in one tap
    // (also #chapter-check-a and #chapter-check-b).
    // =========================================================================
    (function chapterCheckProto() {
      'use strict';
      const CC = { 'e3-6': 'a', 'e3-5': 'b' };
      const BANNER = {
        a: 'Prototype A · Swipe left to complete &amp; advance · Swipe right to go back &amp; uncheck',
        b: 'Prototype B · Manual check button at the end of each chapter'
      };
      const mode = () => (reader.el && reader.blockId && CC[reader.blockId]) || null;
      const lbl = (p, c) => (p.psalms ? 'Ps ' : 'Ch ') + c;
      const cdOf = () => (reader.prog && reader.prog.chDone) || {};
      const ccIs = (i, c) => (cdOf()[i] || []).includes(c);
      const full = (i) => (cdOf()[i] || []).length === reader.passages[i].chs.length;
      const allDone = () => reader.passages.every((p, i) => full(i));
      function ccCount() { let t = 0, c = 0; reader.passages.forEach((p, i) => { t += p.chs.length; c += (cdOf()[i] || []).length; }); return [c, t]; }
      const sortNum = (a) => a.sort((x, y) => x - y);

      // ---- storage: chDone rides along in the block's progress record
      const prevLoad = readerProgLoad;
      readerProgLoad = function (id, n) {
        const p = prevLoad.apply(this, arguments);
        if (!CC[id]) return p;
        const b = readerBlock(id), ps = b && readerPassages(b); if (!ps) return p;
        const raw = readerProgAll()[id] || {}, cd = {};
        if (raw.chDone && typeof raw.chDone === 'object') {
          Object.keys(raw.chDone).forEach((k) => {
            const i = +k;
            if (Number.isInteger(i) && i >= 0 && i < ps.length && Array.isArray(raw.chDone[k])) {
              const a = sortNum(raw.chDone[k].filter((c, j, arr) => ps[i].chs.includes(c) && arr.indexOf(c) === j));
              if (a.length) cd[i] = a;
            }
          });
        } else p.done.forEach((i) => { cd[i] = ps[i].chs.slice(); });  // first time: passages already finished by scrolling count as checked
        if (state.blockStatuses[id] === 'completed' && !Object.keys(cd).length) ps.forEach((q, i) => { cd[i] = q.chs.slice(); });
        p.chDone = cd;
        p.done = ps.map((q, i) => i).filter((i) => (cd[i] || []).length === ps[i].chs.length);
        return p;
      };
      // the whole block marked Done on its card (or in the reader footer) checks every chapter; Not started clears them
      function ccFillAll(id) {
        const b = readerBlock(id), ps = b && readerPassages(b); if (!ps) return;
        const cd = {}; ps.forEach((q, i) => { cd[i] = q.chs.slice(); });
        const idx = ps.map((q, i) => i);
        if (reader.el && reader.blockId === id && reader.prog) { reader.prog.chDone = cd; reader.prog.done = idx; readerProgSave(); ccRefresh(); return; }
        try { const a = readerProgAll(), o = a[id] || {}; o.chDone = cd; o.done = idx; a[id] = o; localStorage.setItem(READER_PROG_KEY, JSON.stringify(a)); } catch (e) { /* storage blocked */ }
      }
      const prevSet = setBlockStatus;
      setBlockStatus = function (id, next) {
        const r = prevSet.apply(this, arguments);
        if (CC[id] && next === 'completed') ccFillAll(id);
        else if (CC[id] && next === 'upcoming') {
          if (reader.el && reader.blockId === id && reader.prog) { reader.prog.chDone = {}; reader.prog.done = []; ccRefresh(); } else readerProgClear(id);
        }
        return r;
      };
      function ccSave() { clearTimeout(reader.saveT); readerProgSave(); }
      function ccSet(i, c, on) {
        const cd = reader.prog.chDone, a = (cd[i] || []).filter((x) => x !== c);
        if (on) a.push(c);
        sortNum(a);
        if (a.length) cd[i] = a; else delete cd[i];
        reader.prog.done = reader.passages.map((q, k) => k).filter((k) => full(k));
        reader.prog.frac[i] = a.length / reader.passages[i].chs.length;
        ccSave();
      }
      // block Done follows the chapters: all checked -> Done; a chapter unchecked in a Done block -> back to "Reading now"
      function ccSettle() {
        if (allDone() && !readerIsDone()) { reader.armed = false; readerSetStatus(reader.blockId, 'completed'); readerStatusBtn(); return 'done'; }
        if (!allDone() && readerIsDone()) { reader.armed = false; readerSetStatus(reader.blockId, 'reading'); readerStatusBtn(); }
        return '';
      }

      // ---- progress bar: chapters checked, not scroll position
      const prevUI = readerProgUI;
      readerProgUI = function () {
        prevUI.apply(this, arguments);
        if (!mode() || !reader.prog || !reader.prog.chDone) return;
        const done = readerIsDone(), c = ccCount(), pct = done ? 100 : Math.round(c[0] / c[1] * 100);
        const p = reader.passages[reader.idx] || reader.passages[0];
        const label = done ? 'Completed ✓' : p.label + ' · ' + c[0] + ' of ' + c[1] + ' checked';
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
        if (!mode()) return prevScroll.apply(this, arguments);
        if (!reader.prog || reader.loading || reader.idx < 0) return;
        const body = reader.el.querySelector('.rdr-body'), max = body.scrollHeight - body.clientHeight;
        reader.prog.last = reader.idx; reader.prog.pos = max > 2 ? Math.min(1, Math.max(0, body.scrollTop / max)) : 0;
        clearTimeout(reader.saveT); reader.saveT = setTimeout(readerProgSave, 250);
        readerProgUI();
      };

      // ---- toast, hints, pills, per-chapter controls
      function ccToast(msg, tone) {
        if (!reader.el) return;
        const t = reader.el.querySelector('.ccp-toast');
        if (t) { t.textContent = msg; t.className = 'ccp-toast is-on' + (tone ? ' ccp-' + tone : ''); clearTimeout(reader.ccp.tt); reader.ccp.tt = setTimeout(() => t.classList.remove('is-on'), 1900); }
        const live = reader.el.querySelector('.rdr-live'); if (live) live.textContent = msg;
      }
      function ccBtnState(btn, on) {
        const p = reader.passages[reader.idx], c = +btn.dataset.ccpCh;
        btn.classList.toggle('is-on', on);
        btn.querySelector('.ccp-box').textContent = on ? '✓' : '';
        btn.querySelector('.ccp-check-t').textContent = on ? lbl(p, c) + ' done' : 'Mark ' + lbl(p, c) + ' done';
        btn.querySelector('.ccp-undo').hidden = !on;
      }
      function ccRefresh() {
        if (!reader.el || !reader.prog) return;
        if (!reader.loading && mode()) {
          const i = reader.idx, p = reader.passages[i];
          if (p) {
            reader.el.querySelectorAll('.rdr-pill').forEach((x) => {
              const c = +x.dataset.rdrCh, d = ccIs(i, c);
              x.classList.toggle('ccp-done', d);
              if (d) x.setAttribute('aria-label', lbl(p, c) + ' (checked)'); else x.removeAttribute('aria-label');
            });
            reader.el.querySelectorAll('.ccp-check').forEach((b) => ccBtnState(b, ccIs(i, +b.dataset.ccpCh)));
          }
        }
        readerProgUI();
      }
      const chsShown = () => Array.from(reader.el.querySelectorAll('.rdr-body .rdr-ch')).map((s) => +s.dataset.ccpCh || +s.id.replace('rdr-ch-', ''));

      function barB(p, c) {
        return '<div class="ccp-bar"><button type="button" class="ccp-check" data-ccp-ch="' + c + '"><span class="ccp-box" aria-hidden="true"></span><span class="ccp-check-t"></span><span class="ccp-undo" hidden>Tap to undo</span></button></div>';
      }
      function navA(i, p, c, chs) {
        const k = chs.indexOf(c), last = k === chs.length - 1 && i === reader.passages.length - 1;
        let next;
        if (last) next = 'Complete final chapter ✓';
        else if (k < chs.length - 1) next = 'Complete &amp; Next: ' + lbl(p, chs[k + 1]) + ' →';
        else { const q = reader.passages[i + 1]; next = 'Complete &amp; Next: ' + readerEsc(lbl(q, q.chs[0])) + ' →'; }
        const first = k === 0 && i === 0;
        return '<div class="ccp-nav"><button type="button" class="ccp-prev" data-ccp-act="back"' + (first ? ' disabled' : '') + '>← Previous (uncheck)</button>' +
          '<button type="button" class="ccp-next" data-ccp-act="fwd">' + next + '</button></div>' +
          '<p class="ccp-keys">Swipe left or press → to complete &amp; advance · swipe right or press ← to go back &amp; uncheck</p>';
      }
      function ccDecorate(body) {
        const m = mode(); if (!m || !reader.prog || !reader.prog.chDone) return;
        const secs = Array.from(body.querySelectorAll('.rdr-ch')); if (!secs.length || secs[0].dataset.ccp) return;
        const i = reader.idx, p = reader.passages[i];
        const chs = secs.map((s) => +s.id.replace('rdr-ch-', ''));
        secs.forEach((sec, k) => {
          sec.dataset.ccp = m; sec.dataset.ccpCh = String(chs[k]);
          sec.insertAdjacentHTML('beforeend', m === 'b' ? barB(p, chs[k]) : navA(i, p, chs[k], chs));
        });
        if (m === 'a') {
          let want = reader.ccp.want; reader.ccp.want = null;
          if (want === 'last') want = chs[chs.length - 1];
          if (!chs.includes(want)) want = chs.find((c) => !ccIs(i, c)); if (want === undefined) want = chs[0];
          ccpActivate(want, 0);
        }
        ccRefresh();
      }

      // ---- Option A: one chapter at a time
      function ccpActivate(c, dir) {
        const body = reader.el.querySelector('.rdr-body');
        body.querySelectorAll('.rdr-ch').forEach((s) => {
          const on = +s.dataset.ccpCh === c;
          s.classList.toggle('ccp-hidden', !on); s.classList.remove('ccp-in-fwd', 'ccp-in-back'); s.style.transform = '';
          if (on && dir) { void s.offsetWidth; s.classList.add(dir > 0 ? 'ccp-in-fwd' : 'ccp-in-back'); }
        });
        reader.ccp.active = c;
        const nav = reader.el.querySelector('.rdr-pills');
        reader.el.querySelectorAll('.rdr-pill').forEach((x) => {
          const on = +x.dataset.rdrCh === c; x.setAttribute('aria-current', on ? 'true' : 'false');
          if (on && nav) nav.scrollLeft = Math.max(0, x.offsetLeft - nav.clientWidth / 2 + x.offsetWidth / 2);
        });
        body.scrollTop = 0;
      }
      function ccpFwd() {
        if (mode() !== 'a' || reader.loading || reader.ccp.active == null) return;
        const i = reader.idx, p = reader.passages[i], c = reader.ccp.active, chs = chsShown(), k = chs.indexOf(c);
        ccSet(i, c, true);
        let msg = '✓ ' + lbl(p, c) + ' completed';
        if (k < chs.length - 1) ccpActivate(chs[k + 1], 1);
        else if (i < reader.passages.length - 1) { reader.ccp.want = 'first'; readerShow(i + 1); }
        const fin = ccSettle();
        if (fin === 'done') msg += ' · Reading complete 🎉';
        ccRefresh(); ccToast(msg, 'ok');
      }
      function ccpBack() {
        if (mode() !== 'a' || reader.loading || reader.ccp.active == null) return;
        const i = reader.idx, p = reader.passages[i], c = reader.ccp.active, chs = chsShown(), k = chs.indexOf(c);
        let msg;
        if (k > 0) { ccSet(i, chs[k - 1], false); ccpActivate(chs[k - 1], -1); msg = lbl(p, chs[k - 1]) + ' unchecked'; }
        else if (i > 0) {
          const q = reader.passages[i - 1], pc = q.chs[q.chs.length - 1];
          ccSet(i - 1, pc, false); reader.ccp.want = 'last'; readerShow(i - 1); msg = lbl(q, pc) + ' unchecked';
        } else { ccToast('Start of this reading', ''); return; }
        ccSettle(); ccRefresh(); ccToast(msg, 'undo');
      }
      const prevJump = readerJump;
      readerJump = function (c) {
        if (mode() !== 'a') return prevJump.apply(this, arguments);
        if (reader.loading) return;
        const cc = +c, chs = chsShown(); if (!chs.includes(cc)) return;
        const k0 = chs.indexOf(reader.ccp.active), k1 = chs.indexOf(cc);
        if (k0 !== k1) ccpActivate(cc, k1 > k0 ? 1 : -1);  // peeking never checks or unchecks anything
      };
      function ccpSwipe(body) {
        let g = null;
        const sec = () => body.querySelector('.rdr-ch:not(.ccp-hidden)');
        const hints = () => reader.el && reader.el.querySelectorAll('.ccp-hint');
        function clear() {
          const s = sec(); if (s) { s.classList.remove('ccp-drag'); s.style.transform = ''; }
          const h = hints(); if (h) h.forEach((x) => x.classList.remove('is-on', 'is-ready'));
          g = null;
        }
        function drag() {
          const s = sec(), p = reader.passages[reader.idx]; if (!s || !p) return;
          const ok = Math.abs(g.dx) > 10 && Math.abs(g.dx) > 1.5 * Math.abs(g.dy);
          const hs = hints();
          if (!ok) { s.classList.remove('ccp-drag'); s.style.transform = ''; hs.forEach((x) => x.classList.remove('is-on', 'is-ready')); return; }
          s.classList.add('ccp-drag'); s.style.transform = 'translateX(' + Math.max(-90, Math.min(90, g.dx * 0.6)) + 'px)';
          const ready = Math.abs(g.dx) >= 60, fwd = g.dx < 0, c = reader.ccp.active, chs = chsShown(), k = chs.indexOf(c);
          const hr = reader.el.querySelector('.ccp-hint-r'), hl = reader.el.querySelector('.ccp-hint-l');
          hr.classList.toggle('is-on', fwd); hr.classList.toggle('is-ready', fwd && ready);
          hl.classList.toggle('is-on', !fwd); hl.classList.toggle('is-ready', !fwd && ready);
          hr.textContent = '✓ Complete ' + lbl(p, c) + ' →';
          let back = 'Start of this reading';
          if (k > 0) back = '← Uncheck ' + lbl(p, chs[k - 1]); else if (reader.idx > 0) { const q = reader.passages[reader.idx - 1]; back = '← Uncheck ' + lbl(q, q.chs[q.chs.length - 1]); }
          hl.textContent = back;
        }
        body.addEventListener('pointerdown', (e) => { if (e.pointerType === 'mouse' || !e.isPrimary || reader.loading) return; g = { id: e.pointerId, x: e.clientX, y: e.clientY, dx: 0, dy: 0 }; });
        body.addEventListener('pointermove', (e) => { if (!g || e.pointerId !== g.id) return; g.dx = e.clientX - g.x; g.dy = e.clientY - g.y; drag(); });
        body.addEventListener('pointerup', (e) => {
          if (!g || e.pointerId !== g.id) return;
          const dx = g.dx, dy = g.dy; clear();
          if (Math.abs(dx) >= 60 && Math.abs(dx) > 1.5 * Math.abs(dy)) { if (dx < 0) ccpFwd(); else ccpBack(); }  // deliberate horizontal drag only
        });
        body.addEventListener('pointercancel', clear);
      }

      // ---- open / close
      const prevOpen = readerOpen;
      readerOpen = function (id) {
        const r = prevOpen.apply(this, arguments);
        const m = CC[id]; if (!m || !reader.el || reader.blockId !== id) return r;
        reader.ccp = { active: null, want: null, tt: 0, mo: null };
        const panel = reader.el.querySelector('.rdr-panel'), body = reader.el.querySelector('.rdr-body');
        panel.classList.add('ccp-on', 'ccp-' + m);
        reader.el.querySelector('.rdr-meta').insertAdjacentHTML('afterend', '<p class="ccp-proto" data-ccp-banner="' + m + '">' + BANNER[m] + '</p>');
        reader.el.querySelector('.rdr-foot').insertAdjacentHTML('afterbegin', '<div class="ccp-toast" aria-hidden="true"></div>');
        if (m === 'a') panel.insertAdjacentHTML('beforeend', '<div class="ccp-hint ccp-hint-l" aria-hidden="true"></div><div class="ccp-hint ccp-hint-r" aria-hidden="true"></div>');
        reader.ccp.mo = new MutationObserver(() => ccDecorate(body)); reader.ccp.mo.observe(body, { childList: true });
        if (m === 'a') ccpSwipe(body);
        ccDecorate(body);
        return r;
      };
      const prevClose = readerClose;
      readerClose = function () {
        if (reader.ccp) { if (reader.ccp.mo) reader.ccp.mo.disconnect(); clearTimeout(reader.ccp.tt); reader.ccp = null; }
        return prevClose.apply(this, arguments);
      };

      // ---- clicks (capture: Next on these blocks must not mark the passage done) and keys
      document.addEventListener('click', (e) => {
        const t = e.target && e.target.closest ? e.target : null; if (!t || !mode() || !reader.el.contains(t)) return;
        const nx = t.closest('.rdr-next');
        if (nx) {
          e.stopImmediatePropagation(); e.preventDefault();
          const n = parseInt(nx.dataset.rdrP, 10); if (mode() === 'a') reader.ccp.want = 'first';
          readerShow(n); readerProgSave();
          const pill = reader.el.querySelector('.rdr-book[data-rdr-p="' + n + '"]'); (pill || reader.el.querySelector('.rdr-body')).focus({ preventScroll: true });
        }
      }, true);
      document.addEventListener('click', (e) => {
        const t = e.target && e.target.closest ? e.target : null; if (!t || !mode() || !reader.el.contains(t)) return;
        const ck = t.closest('.ccp-check');
        if (ck) {
          const c = +ck.dataset.ccpCh, i = reader.idx, p = reader.passages[i], on = !ccIs(i, c);
          ccSet(i, c, on);
          const fin = ccSettle(); ccRefresh();
          ccToast(on ? '✓ ' + lbl(p, c) + ' done' + (fin === 'done' ? ' · Reading complete 🎉' : '') : lbl(p, c) + ' unchecked', on ? 'ok' : 'undo');
          return;
        }
        const act = t.closest('[data-ccp-act]');
        if (act) { if (act.dataset.ccpAct === 'fwd') ccpFwd(); else ccpBack(); }
      });
      document.addEventListener('keydown', (e) => {
        if (mode() !== 'a' || e.defaultPrevented || e.repeat || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return;
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        const a = document.activeElement, tag = a && a.tagName;
        if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (a && a.isContentEditable)) return;
        e.preventDefault();
        if (e.key === 'ArrowRight') ccpFwd(); else ccpBack();
      });

      // ---- staging banner links: one tap opens each prototype
      function ccpGo(m) {
        const id = Object.keys(CC).find((k) => CC[k] === m), era = ERAS.find((x) => (x._allBlocks || x.blocks).some((b) => b.id === id));
        if (!id || !era) return;
        if (reader.el) readerClose(false);
        state.selectedEraId = era.id; goToTab('timeline'); renderEraRail(); renderEraDetail();
        readerOpen(id, document.querySelector('.rdr-open[data-rdr="' + id + '"]'));
      }
      document.addEventListener('click', (e) => {
        const a = e.target && e.target.closest ? e.target.closest('[data-ccp-go]') : null; if (!a) return;
        e.preventDefault(); ccpGo(a.dataset.ccpGo);
      });
      const fromHash = () => { const h = (location.hash.match(/^#chapter-check-([ab])$/) || [])[1]; if (h) ccpGo(h); };
      window.addEventListener('hashchange', fromHash);
      setTimeout(fromHash, 60);
    })();
