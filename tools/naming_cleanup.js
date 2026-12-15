
    // =========================================================================
    // NAMING CLEANUP (tools/naming_cleanup.js + tools/naming_cleanup.css; gated by NAMING_CLEANUP_LIVE in build_preview.py; staging only)
    // Tab 5 gets a "Word Studies" sub-tab right after Glossary: a browsable index of all 109 Key Word Studies, grouped by era (including the Bridge).
    // Tapping an entry opens that word study card in its era through the site-wide search's own jump (window.ttsSiteSearch.goWord).
    // The index re-renders when the canon changes, and follows the canon setting the same way the word study cards do.
    // =========================================================================
    (function namingCleanup() {
      const panel = document.getElementById('wordStudiesCard'); if (!panel || typeof WORDS_BY_ERA === 'undefined') return;
      const NC_ORDER = ['era-1', 'era-2', 'era-3', 'era-4', 'era-5', 'era-bridge', 'era-6', 'era-7', 'era-8'];
      const NC_LANG = { he: { name: 'Hebrew', attrs: 'lang="he" dir="rtl"', cls: 'ws-heb' }, arc: { name: 'Aramaic', attrs: 'lang="arc" dir="rtl"', cls: 'ws-heb' }, el: { name: 'Greek', attrs: 'lang="grc" dir="ltr"', cls: 'ws-grk' } };
      const esc = (t) => String(t == null ? '' : t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
      const eraName = (eid) => { const e = typeof ERAS !== 'undefined' ? ERAS.find((x) => x.id === eid) : null; const strip = (t) => String(t || '').replace(/^\d+\.\s*/, ''); return eid === 'era-bridge' ? 'Bridge' + (e && e.title ? ' · ' + strip(e.title) : '') : (e && e.badge ? e.badge : 'Era ' + eid.replace('era-', '')) + (e && e.title ? ' · ' + strip(e.title) : ''); };
      const shown = (w) => typeof canonItem !== 'function' || canonItem(w);
      function ncRender() {
        const host = document.getElementById('ncWsIndex'); if (!host) return;
        let total = 0, html = '';
        NC_ORDER.concat(Object.keys(WORDS_BY_ERA).filter((k) => NC_ORDER.indexOf(k) < 0)).forEach((eid) => {
          const pool = (WORDS_BY_ERA[eid] || []).filter(shown); if (!pool.length) return;
          total += pool.length;
          html += '<section class="nc-ws-era" aria-labelledby="ncWsH-' + eid + '"><h4 id="ncWsH-' + eid + '" class="nc-ws-erah">' + esc(eraName(eid)) + ' <span class="nc-ws-n">' + pool.length + (pool.length === 1 ? ' word' : ' words') + '</span></h4><ul class="nc-ws-list">';
          pool.forEach((w) => {
            const L = NC_LANG[w.lang] || NC_LANG.he;
            html += '<li><button type="button" class="nc-ws-item" data-nc-word="' + esc(eid) + '|' + esc(w.id) + '">' +
              '<span class="nc-ws-term">' + esc(w.term) + '</span>' +
              '<span class="nc-ws-form"><span class="ws-orig ' + L.cls + '" ' + L.attrs + '>' + esc(w.lemma || w.forms) + '</span> <span class="nc-ws-lang">' + L.name + '</span></span>' +
              '<span class="nc-ws-gloss">NLT: ' + esc(w.nlt) + '</span>' +
              '<span class="nc-ws-open" aria-hidden="true">Open →</span></button></li>';
          });
          html += '</ul></section>';
        });
        host.innerHTML = html;
        const c = document.getElementById('ncWsCount'); if (c) c.textContent = total + ' Key Word Studies';
      }
      ncRender();
      if (typeof canonApply === 'function') { const prev = canonApply; canonApply = function () { const r = prev.apply(this, arguments); try { ncRender(); } catch (e) { /* optional */ } return r; }; }
      panel.addEventListener('click', (e) => {
        const b = e.target && e.target.closest ? e.target.closest('[data-nc-word]') : null; if (!b) return;
        const a = b.dataset.ncWord.split('|');
        if (window.ttsSiteSearch && typeof window.ttsSiteSearch.goWord === 'function') window.ttsSiteSearch.goWord(a[0], a[1]);
      });
      // URL hash #word-studies opens Tab 5 on the Word Studies index
      const route = () => { if (/^#word-studies$/i.test(location.hash || '') && typeof refJump === 'function') refJump('wordStudiesCard'); };
      window.addEventListener('hashchange', route); route();
      window.ttsNaming = { render: ncRender, count: () => panel.querySelectorAll('[data-nc-word]').length };
    })();
