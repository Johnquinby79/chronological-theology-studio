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
    const REPO_ISSUES = 'https://github.com/Johnquinby79/chronological-theology-studio/issues/new';
    const gd = { eraId: 'era-1', blockId: 'e1-1', open: { observe: true }, branches: {} };

    function gdEsc(s) {
      return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    }
    function gdRefLabel(r) { return r.replace(/-/g, '–'); }
    function gdReportUrl(blockRef, where) {
      const title = `Possible error: ${blockRef}${where ? ' · ' + where : ''}`;
      const body = [
        `Page: Chronological Theology Studio (${location.pathname.indexOf('/preview/') >= 0 ? 'staging copy' : 'live site'})`,
        `Reading block: ${blockRef}`,
        `Level / statement: ${where || '(general)'}`,
        '',
        'What looks wrong?',
        '',
        'Which Scripture reference shows it (book chapter:verse)?',
        ''
      ].join('\n');
      return `${REPO_ISSUES}?title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}&labels=${encodeURIComponent('content-error')}`;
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
                <a class="gd-report" href="${gdReportUrl(block.ref, lv.label)}" target="_blank" rel="noopener">Report a possible error</a>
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
