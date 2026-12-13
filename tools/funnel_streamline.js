
    // =========================================================================
    // STUDY-FUNNEL STREAMLINING (tools/funnel_streamline.js, injected by tools/funnel_streamline.py; staging only until FUNNEL_STREAMLINE_LIVE = True)
    // 1. Tab 1: "Backup / Reset" menu (a <details>; the four buttons keep their ids and handlers).
    // 2. Tab 1: "Up Next" card from getActiveReadingInfo() (Reading now, else the first unread tracked block, else Era 1), re-rendered whenever the page
    //    updates its reading badge (status change, canon change, import, reset, Sync pull). Read here uses the reader's own .rdr-open hook.
    // 3. Start Here: the Begin button follows the same info ("Begin with Era 1 →" / "Continue: Era N · ref →"); the canon note moves into a small drawer.
    // 4. Tab 5: the five pills are an ARIA tablist; one tool panel shows at a time. refJump() / refScrollTo() (cross-links, Tab 1 era links, Tab 4) activate
    //    the right panel, and the URL hashes #search, #glossary, #maps, #kings and #measures open Tab 5 on that tool.
    // =========================================================================
    (function funnelStreamline() {
      'use strict';
      const FN_T5 = ['scriptureSearchCard', 'glossaryCard', 'mapsCard', 'refKings', 'refMeasures'];
      const FN_HASH = { search: 'scriptureSearchCard', 'scripture-search': 'scriptureSearchCard', glossary: 'glossaryCard', maps: 'mapsCard', kings: 'refKings', measures: 'refMeasures' };
      const fnEsc = (t) => String(t == null ? '' : t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
      const fnMotion = () => (typeof ttsMotion === 'function' ? ttsMotion() : 'auto');
      function fnStickyH() {
        let h = 0;
        document.querySelectorAll('.tts-tabbar').forEach((el) => { const p = getComputedStyle(el).position; if (p === 'sticky' || p === 'fixed') h = Math.max(h, (parseFloat(getComputedStyle(el).top) || 0) + el.offsetHeight); });
        return h;
      }

      // ---- Up Next / Continue (Tab 1 card, Start Here button)
      function fnInfo() {
        const info = getActiveReadingInfo();
        const hit = info.blockId ? ALL_BLOCKS.find((x) => x.block.id === info.blockId) : null;
        if (!hit) return { kind: 'done', info: info, hit: null };
        if (state.blockStatuses[hit.block.id] === 'reading') return { kind: 'reading', info: info, hit: hit };
        const anyDone = TRACKED_BLOCKS.some((x) => state.blockStatuses[x.block.id] === 'completed');
        return { kind: anyDone ? 'next' : 'new', info: info, hit: hit };
      }
      function fnCanRead(block) { try { return typeof readerPassages === 'function' && !!readerPassages(block); } catch (e) { return false; } }
      function fnRenderUpNext(d) {
        const el = document.getElementById('fnUpNext'); if (!el) return;
        let html = '';
        if (d.kind === 'done') {
          html = '<div class="fn-un-main"><p class="fn-un-kicker">All tracked readings complete</p><p class="fn-un-title">You have finished every tracked reading in this canon. 🎉</p><p class="fn-un-note">Pick any era in the rail below to read it again.</p></div>';
        } else {
          const b = d.hit.block, era = d.hit.era;
          const kicker = d.kind === 'reading' ? 'Continue reading' : d.kind === 'next' ? 'Up next' : 'Ready to begin';
          const label = d.kind === 'new' ? 'Start Era 1' : 'Read here';
          const note = b.note ? '<p class="fn-un-note">' + fnEsc(String(b.note).length > 140 ? String(b.note).slice(0, 137).replace(/\s+\S*$/, '') + '…' : b.note) + '</p>' : '';
          const read = fnCanRead(b)
            ? '<button type="button" class="fn-un-primary" data-fn-read="' + fnEsc(b.id) + '" aria-haspopup="dialog" aria-label="' + fnEsc(label + ': read ' + b.ref + ' here') + '">' + label + '<span aria-hidden="true">&nbsp;→</span></button>'
            : '';
          html = '<div class="fn-un-main"><p class="fn-un-kicker">' + kicker + ' · ' + fnEsc(era.badge) + '</p><p class="fn-un-title">' + fnEsc(b.ref) + '</p>' + note + '</div>' +
            '<div class="fn-un-actions">' + read + '<button type="button" class="fn-un-link" data-fn-jump="' + fnEsc(b.id) + '">Jump to block</button></div>';
        }
        if (el.dataset.sig !== html) { el.dataset.sig = html; el.innerHTML = html; }
      }
      function fnRenderStartCta(d) {
        const returning = d.kind !== 'new';
        const label = d.kind === 'new' ? 'Begin with Era 1 →' : d.kind === 'done' ? 'Revisit the Timeline →' : 'Continue: ' + d.hit.era.badge + ' · ' + (d.hit.block.shortRef || d.hit.block.ref) + ' →';
        document.querySelectorAll('#view-start .tts-cta-btn[data-goto-tab="timeline"]').forEach((b) => { b.textContent = label; b.dataset.fnReturning = returning ? '1' : ''; });
        const cue = document.querySelector('#view-start .canon-begin .canon-begin-cue');
        if (cue) cue.textContent = returning ? 'Welcome back. Pick up where you left off.' : 'Choose your canon, then begin.';
      }
      function fnRefresh() { const d = fnInfo(); fnRenderUpNext(d); fnRenderStartCta(d); }
      const fnPrevBadge = updateCurrentReadingBadge;
      updateCurrentReadingBadge = function () { fnPrevBadge.apply(this, arguments); try { fnRefresh(); } catch (e) { /* the card is optional */ } };
      // Read here from the card: the reader's own readerOpen() (it marks a Not started block "Reading now"). The button has its own hook (data-fn-read, not .rdr-open /
      // data-rdr) so the Timeline cards stay the only .rdr-open buttons; closing the reader returns focus to this button when it was the one that opened it.
      let fnReadFromCard = false;
      const fnPrevReaderClose = readerClose;
      readerClose = function (restore) {
        const was = fnReadFromCard; fnReadFromCard = false;
        const r = fnPrevReaderClose.apply(this, arguments);
        if (was && restore !== false) { const b = document.querySelector('#fnUpNext [data-fn-read]'); if (b) b.focus({ preventScroll: true }); }
        return r;
      };
      document.addEventListener('click', (e) => {
        const t = e.target && e.target.closest ? e.target : null; if (!t) return;
        const rd = t.closest('[data-fn-read]');
        if (rd) { e.preventDefault(); readerOpen(rd.dataset.fnRead, rd); fnReadFromCard = !!reader.el; return; }
        const j = t.closest('[data-fn-jump]');
        if (j) { e.preventDefault(); const b = document.getElementById('jumpCurrentBtn'); if (b) b.click(); return; }
        const c = t.closest('#view-start .tts-cta-btn[data-goto-tab="timeline"]');
        if (c && c.dataset.fnReturning) { const b = document.getElementById('jumpCurrentBtn'); if (b) b.click(); }
      });

      // ---- Backup / Reset menu
      (function menu() {
        const m = document.getElementById('fnBackupMenu'); if (!m) return;
        const sum = document.getElementById('fnBackupSummary');
        const close = (focus) => { if (m.open) { m.open = false; if (focus && sum) sum.focus(); } };
        m.addEventListener('click', (e) => { if (e.target.closest && e.target.closest('.fn-menu-item')) setTimeout(() => { m.open = false; }, 0); });
        document.addEventListener('click', (e) => { if (m.open && !m.contains(e.target)) close(false); });
        m.addEventListener('keydown', (e) => { if (e.key === 'Escape' && m.open) { e.preventDefault(); e.stopPropagation(); close(true); } });
        m.addEventListener('focusout', (e) => { if (m.open && e.relatedTarget && !m.contains(e.relatedTarget)) close(false); });
        // the buttons are inside the closed menu now: when the Reset confirmation is cancelled, focus goes back to the menu button
        const cancel = document.getElementById('resetCancelBtn');
        if (cancel) cancel.addEventListener('click', () => { if (sum) sum.focus(); });
      })();

      // ---- Start Here: the canon note (a long paragraph) becomes a small drawer under the picker
      function fnCanonDecorate() {
        const w = document.getElementById('canonPickStartWrap'); if (!w) return;
        const p = w.querySelector(':scope > p:not(.canon-status)');  // the long note; the hidden-books status line moves with it
        if (!p) return;
        const d = document.createElement('details'); d.className = 'fn-mini';
        const s = document.createElement('summary'); s.textContent = 'About canon settings'; d.appendChild(s);
        const st = w.querySelector(':scope > .canon-status');
        d.appendChild(p); if (st) d.appendChild(st); w.appendChild(d);
      }
      const fnPrevCanonRender = canonRenderStart;
      canonRenderStart = function () { fnPrevCanonRender.apply(this, arguments); try { fnCanonDecorate(); } catch (e) { /* cosmetic */ } };

      // ---- Tab 5 sub-tabs
      let fnT5Cur = FN_T5[0];
      function fnT5Show(id, focusTab) {
        if (FN_T5.indexOf(id) < 0) return false;
        fnT5Cur = id;
        FN_T5.forEach((k) => {
          const on = k === id, tab = document.getElementById('fnTab-' + k), pan = document.getElementById(k);
          if (tab) { tab.setAttribute('aria-selected', on ? 'true' : 'false'); tab.tabIndex = on ? 0 : -1; if (on && focusTab) tab.focus({ preventScroll: true }); }
          if (pan) pan.hidden = !on;
        });
        const g = document.getElementById('fnT5Grid'); if (g) g.hidden = !(id === 'glossaryCard' || id === 'mapsCard');
        return true;
      }
      const fnPrevRefJump = refJump;
      refJump = function (id) { fnT5Show(id, false); return fnPrevRefJump.apply(this, arguments); };
      const fnPrevRefScroll = refScrollTo;
      refScrollTo = function (id) {
        if (FN_T5.indexOf(id) < 0) return fnPrevRefScroll.apply(this, arguments);
        const strip = document.getElementById('fnT5Tabs'), pan = document.getElementById(id); if (!strip) return fnPrevRefScroll.apply(this, arguments);
        window.scrollTo({ top: Math.max(0, strip.getBoundingClientRect().top + window.pageYOffset - fnStickyH() - 14), behavior: fnMotion() });
        if (pan) pan.focus({ preventScroll: true });
      };
      (function tabsKeys() {
        const strip = document.getElementById('fnT5Tabs'); if (!strip) return;
        strip.addEventListener('keydown', (e) => {
          const i = FN_T5.indexOf(fnT5Cur); let n = -1;
          if (e.key === 'ArrowRight') n = (i + 1) % FN_T5.length; else if (e.key === 'ArrowLeft') n = (i - 1 + FN_T5.length) % FN_T5.length;
          else if (e.key === 'Home') n = 0; else if (e.key === 'End') n = FN_T5.length - 1;
          if (n < 0) return;
          e.preventDefault(); e.stopPropagation(); fnT5Show(FN_T5[n], true);
        });
      })();
      function fnHashRoute() {
        const id = FN_HASH[String(location.hash || '').replace(/^#/, '').toLowerCase()];
        if (!id) return false;
        refJump(id); return true;
      }
      window.addEventListener('hashchange', fnHashRoute);

      // ---- init
      try { fnCanonDecorate(); fnRefresh(); fnHashRoute(); } catch (e) { /* streamlining is optional: never break the page */ }
      window.ttsFunnel = { refresh: fnRefresh, showTool: fnT5Show, info: fnInfo };
    })();
