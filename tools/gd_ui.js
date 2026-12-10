    // =========================================================================
    // GO DEEPER: BUILT-IN GUIDED SEMINARS (pre-written, verified content)
    // =========================================================================
    const GD_LEVELS = [
      { key: 'observe', label: 'Observe', purpose: 'What the text says' },
      { key: 'understand', label: 'Understand', purpose: 'Context, word notes, and cross-references within Scripture' },
      { key: 'interpret', label: 'Interpret', purpose: 'How major traditions read it, each labeled' },
      { key: 'connect', label: 'Connect', purpose: 'Red Threads forward and back in the canon' },
      { key: 'reflect', label: 'Reflect', purpose: 'Personal and group questions' }
    ];
    const GD_TYPE_LABELS = {
      says: { text: 'The text says', cls: 'gd-b-says' },
      implies: { text: 'The text implies', cls: 'gd-b-implies' },
      trad: { text: 'Tradition', cls: 'gd-b-trad' },
      bg: { text: 'Historical background', cls: 'gd-b-bg' },
      silent: { text: 'The text is silent', cls: 'gd-b-silent' },
      q: { text: 'Question', cls: 'gd-b-q' },
      tn: { text: 'Translation note', cls: 'gd-b-tn' }
    };
    // Canon / content tags. Every non-Protestant-canon or non-Scripture statement carries one of these labels.
    const GD_TAGS = {
      'extra-canonical': { text: 'Extra-Canonical · Not in Protestant Canon', cls: 'gd-b-extra' },
      'deuterocanonical': { text: 'Deuterocanonical · Catholic &amp; Orthodox Canons · Not in Protestant Canon', cls: 'gd-b-deutero' },
      'historical-background': { text: 'Historical Background · Not Scripture', cls: 'gd-b-hist' },
      'historical-context': { text: 'Historical Background · Not Scripture', cls: 'gd-b-hist' }
    };
    function gdTagBadge(tag) {
      const t = GD_TAGS[tag];
      return t ? `<span class="gd-badge ${t.cls}">${t.text}</span>` : '';
    }
    // "Report a possible error" links open John's Google Form, pre-filled with the era, the section and the item.
    // The form's "Which era?" and "Which section?" are dropdowns: pre-filled values must match an option's text exactly.
    // >>> Form entry ids: if the form changes, swap REPORT_ENTRY_ERA / REPORT_ENTRY_SECTION / REPORT_ENTRY_ITEM here. <<<
    const REPORT_FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSdhiGi_LgRE845c-CO46hCugIkzW2-B2Y6Km1ARLroY1qgUfA/viewform';
    const REPORT_ENTRY_ERA = 'entry.1070561459';         // "Which era?" (dropdown)
    const REPORT_ENTRY_SECTION = 'entry.1814019426'; // "Which section?" (dropdown)
    const REPORT_ENTRY_ITEM = 'entry.459049632';          // "Which item?"
    const gd = { eraId: 'era-1', blockId: 'e1-1', open: { observe: true }, branches: {} };

    function gdEsc(s) {
      return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    }
    function gdRefLabel(r) { return r.replace(/-/g, '–'); }
    // Dropdown option texts of the form (must match exactly). Era option = ERAS[].title ("1. Beginnings & Patriarchs", ...).
    const REPORT_SECTIONS = {
      plan: 'Reading plan & Scripture links', gd: 'Go Deeper', ti: 'Think It Through', ws: 'Key Word Studies',
      quiz: 'Seminar Comprehension Check', threads: 'Red Thread themes', other: 'Other / not sure'
    };
    function gdReportEraOption(eraId) {
      const e = ERAS.find((x) => x.id === eraId);
      return e ? e.title : '';
    }
    function gdReportUrl(eraId, section, item) {
      const parts = [];
      if (eraId && gdReportEraOption(eraId)) parts.push(`${REPORT_ENTRY_ERA}=${encodeURIComponent(gdReportEraOption(eraId))}`);
      if (section) parts.push(`${REPORT_ENTRY_SECTION}=${encodeURIComponent(REPORT_SECTIONS[section] || section)}`);
      if (item) parts.push(`${REPORT_ENTRY_ITEM}=${encodeURIComponent(item)}`);
      return parts.length ? `${REPORT_FORM}?usp=pp_url&${parts.join('&')}` : REPORT_FORM;
    }
    function gdItemHtml(it, blockRef) {
      const meta = GD_TYPE_LABELS[it.t] || GD_TYPE_LABELS.says;
      const label = it.t === 'trad' ? `Tradition · ${gdEsc(it.tradition)}` : meta.text;
      const tag = it.tag ? gdTagBadge(it.tag) : '';
      const refs = (it.refs || []).map((r) => `<a class="gd-ref" href="${bgUrl(r)}" target="_blank" rel="noopener">${gdEsc(gdRefLabel(r))}</a>`).join(' ');
      const src = it.src ? `<div class="gd-src">Source: <a href="${gdEsc(it.src.url)}" target="_blank" rel="noopener">${gdEsc(it.src.label)}</a></div>` : '';
      const tn = it.t === 'tn' ? `
          ${it.lex ? `<div class="gd-src">Lexicon: ${gdEsc(it.lex)}</div>` : ''}
          <div class="gd-src">Compare side by side: ${['NLT', 'KJV', 'YLT'].map((v) => `<a href="${bgUrl(it.compare, v)}" target="_blank" rel="noopener">${gdEsc(gdRefLabel(it.compare))} (${v})</a>`).join(' · ')}</div>` : '';
      return `
        <li class="gd-item">
          <div class="gd-item-head"><span class="gd-badge ${meta.cls}">${label}</span>${tag}</div>
          <p class="gd-text">${gdEsc(it.text)}</p>
          ${refs ? `<div class="gd-refs">${it.t === 'q' ? 'Read: ' : 'Scripture: '}${refs}</div>` : ''}
          ${src}${tn}
        </li>`;
    }
    function gdThreadsHtml(ids) {
      const valid = (ids || []).map((id) => THREADS.find((x) => x.id === id)).filter(Boolean);
      if (!valid.length) return '';
      return `<div class="gd-threads">Red Threads: ${valid.map((t) => `<button type="button" class="gd-thread-btn" data-thread-id="${t.id}">${gdEsc(t.name)} →</button>`).join(' ')}</div>`;
    }
    function renderGoDeeper() {
      const eraSel = document.getElementById('gdEraSelect');
      const blockSel = document.getElementById('gdBlockSelect');
      const body = document.getElementById('gdBody');
      if (!eraSel) return;
      eraSel.innerHTML = ERAS.map((e) => {
        const has = e.blocks.some((b) => GO_DEEPER[b.id]);
        return `<option value="${e.id}">${e.badge}: ${gdEsc(e.shortTitle)}${has ? '' : ' (coming later)'}</option>`;
      }).join('');
      eraSel.value = gd.eraId;
      const era = ERAS.find((e) => e.id === gd.eraId) || ERAS[0];
      blockSel.innerHTML = era.blocks.map((b) => `<option value="${b.id}">${gdEsc(b.ref)}${b.canon === 'extra-canonical' ? ' [Extra-Canonical]' : b.canon === 'deuterocanonical' ? ' [Deuterocanonical]' : b.canon === 'historical-context' ? ' [Historical Background]' : ''}</option>`).join('');
      if (!era.blocks.some((b) => b.id === gd.blockId)) gd.blockId = era.blocks[0].id;
      blockSel.value = gd.blockId;
      const block = era.blocks.find((b) => b.id === gd.blockId);
      const data = GO_DEEPER[gd.blockId];
      if (!data) {
        body.innerHTML = `<div class="gd-empty">The guided seminar for this reading is not written yet. Each reading is added only after it passes the same verification process.</div>`;
        return;
      }
      const notice = data.notice ? `<div class="gd-notice">${gdTagBadge(block.canon || 'extra-canonical')}<p>${gdEsc(data.notice)}</p></div>` : '';
      const levelsHtml = GD_LEVELS.map((lv, idx) => {
        const L = data.levels[lv.key];
        if (!L) return '';
        const isOpen = !!gd.open[lv.key];
        const panelId = `gd-panel-${lv.key}`;
        const next = GD_LEVELS[idx + 1];
        const branches = (L.deeper || []).map((br, bi) => {
          const bKey = `${lv.key}-${bi}`;
          const bOpen = !!gd.branches[bKey];
          return `
            <div class="gd-branch">
              <button type="button" class="gd-branch-btn" data-branch="${bKey}" aria-expanded="${bOpen}" aria-controls="gd-br-${bKey}">
                <span aria-hidden="true">${bOpen ? '−' : '+'}</span> Go deeper: ${gdEsc(br.label)}
              </button>
              <ul id="gd-br-${bKey}" class="gd-list gd-branch-list" ${bOpen ? '' : 'hidden'}>${br.items.map((it) => gdItemHtml(it, block.ref)).join('')}</ul>
            </div>`;
        }).join('');
        return `
          <section class="gd-level ${isOpen ? 'gd-open' : ''}">
            <h4 class="gd-level-h">
              <button type="button" class="gd-level-btn" data-level="${lv.key}" aria-expanded="${isOpen}" aria-controls="${panelId}">
                <span class="gd-step">${idx + 1}</span>
                <span class="gd-level-name">${lv.label}</span>
                <span class="gd-level-purpose">${lv.purpose}</span>
                <span class="gd-chev" aria-hidden="true">${isOpen ? '▾' : '▸'}</span>
              </button>
            </h4>
            <div id="${panelId}" class="gd-panel" ${isOpen ? '' : 'hidden'}>
              ${lv.key === 'interpret' ? '<p class="gd-hint">Each statement below is one tradition’s reading, checked against that tradition’s own official or primary source. Listing is not ranking.</p>' : ''}
              <ul class="gd-list">${L.items.map((it) => gdItemHtml(it, block.ref)).join('')}</ul>
              ${gdThreadsHtml(L.threads)}
              ${branches}
              <div class="gd-level-foot">
                ${next && data.levels[next.key] ? `<button type="button" class="gd-next-btn" data-next="${next.key}">Go Deeper → ${next.label}</button>` : '<span class="gd-done">End of this guided seminar.</span>'}
                <a class="gd-report" href="${gdReportUrl(era.id, 'gd', `${block.ref} · ${lv.label}`)}" target="_blank" rel="noopener">Report a possible error</a>
              </div>
            </div>
          </section>`;
      }).join('');
      body.innerHTML = `${notice}<div class="gd-levels">${levelsHtml}</div>`;

      body.querySelectorAll('.gd-level-btn').forEach((btn) => btn.addEventListener('click', () => {
        const k = btn.dataset.level; gd.open[k] = !gd.open[k]; renderGoDeeper();
        const again = document.querySelector(`.gd-level-btn[data-level="${k}"]`); if (again) again.focus();
      }));
      body.querySelectorAll('.gd-branch-btn').forEach((btn) => btn.addEventListener('click', () => {
        const k = btn.dataset.branch; gd.branches[k] = !gd.branches[k]; renderGoDeeper();
        const again = document.querySelector(`.gd-branch-btn[data-branch="${k}"]`); if (again) again.focus();
      }));
      body.querySelectorAll('.gd-next-btn').forEach((btn) => btn.addEventListener('click', () => {
        const k = btn.dataset.next; gd.open[k] = true; renderGoDeeper();
        const target = document.querySelector(`.gd-level-btn[data-level="${k}"]`);
        if (target) { target.focus(); target.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
      }));
      body.querySelectorAll('.gd-thread-btn').forEach((btn) => btn.addEventListener('click', () => {
        state.selectedThreadId = btn.dataset.threadId; saveState(); renderThreadsView(); goToTab('threads');
      }));
    }
    function initGoDeeper() {
      const eraSel = document.getElementById('gdEraSelect');
      const blockSel = document.getElementById('gdBlockSelect');
      eraSel.addEventListener('change', () => { gd.eraId = eraSel.value; gd.blockId = ''; gd.open = { observe: true }; gd.branches = {}; renderGoDeeper(); });
      blockSel.addEventListener('change', () => { gd.blockId = blockSel.value; gd.open = { observe: true }; gd.branches = {}; renderGoDeeper(); });
      document.getElementById('gdExpandAll').addEventListener('click', () => { GD_LEVELS.forEach((l) => { gd.open[l.key] = true; }); renderGoDeeper(); });
      document.getElementById('gdCollapseAll').addEventListener('click', () => { gd.open = { observe: true }; gd.branches = {}; renderGoDeeper(); });
      renderGoDeeper();
    }
