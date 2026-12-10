    // =========================================================================
    // ERA 1: KEY WORD STUDIES POOL (pre-written, verified content; shown two at a time)
    // =========================================================================
    const WS_BATCH = 2;
    let wsBatch = 0;
    function wsBlockLabel(id) {
      const era = ERAS.find((e) => e.id === 'era-1');
      const b = era && era.blocks.find((x) => x.id === id);
      return b ? b.ref : '';
    }
    function wsCardHtml(w, i) {
      const items = w.lines.map((l) => gdItemHtml(l.t === 'tn' ? Object.assign({}, l, { compare: w.compare }) : l, 'Era 1 · Word study')).join('');
      const blk = wsBlockLabel(w.block);
      return `
        <div class="ws-card" role="group" aria-labelledby="ws-t-${w.id}">
          <div class="flex items-baseline justify-between gap-2">
            <span id="ws-t-${w.id}" class="ws-title text-sm font-bold text-stone-900" tabindex="-1">${gdEsc(w.term)}</span>
            <span class="text-xs font-medium text-teal-800">NLT: ${gdEsc(w.nlt)}</span>
          </div>
          <div class="ws-meta"><span class="ws-heb" lang="he" dir="rtl">${gdEsc(w.forms)}</span> <span class="ws-sn">Hebrew (WLC) · Strong’s ${gdEsc(w.sn.join(', '))}${blk ? ` · Reading: ${gdEsc(blk)}` : ''}</span></div>
          <div class="gd-src">Lexicon: ${gdEsc(w.lex)}</div>
          <ul class="gd-list">${items}</ul>
          <div class="gd-level-foot"><span></span><a class="gd-report" href="${gdReportUrl('Era 1 · Word study', w.term)}" target="_blank" rel="noopener">Report a possible error</a></div>
        </div>`;
    }
    function wordPoolHtml() {
      const N = WORDS_ERA1.length;
      const last = Math.ceil(N / WS_BATCH) - 1;
      wsBatch = Math.min(Math.max(wsBatch, 0), last);
      const start = wsBatch * WS_BATCH;
      const shown = WORDS_ERA1.slice(start, start + WS_BATCH);
      const end = start + shown.length;
      const range = shown.length > 1 ? `${start + 1}–${end}` : `${start + 1}`;
      const atEnd = start + WS_BATCH >= N;
      return `
        <p class="ws-what">Words where the Hebrew shows something the English can hide. Each one is checked against Scripture, a Strong’s entry, and the Hebrew text. You see two at a time.</p>
        <p class="ws-progress" id="wsProgress">Words ${range} of ${N}</p>
        ${shown.map((w, k) => wsCardHtml(w, start + k)).join('')}
        <div class="ws-more-row">${atEnd
          ? `<p class="ws-end">That is the last word in this set.</p><button type="button" class="gd-tools-btn ws-restart">Start over from the first words</button>`
          : `<button type="button" class="gd-next-btn ws-more">Show two more</button>`}</div>`;
    }
    function bindWordPool(container) {
      const note = (msg) => { if (qpLive) qpLive.textContent = msg; };
      const more = container.querySelector('.ws-more');
      if (more) more.addEventListener('click', () => {
        wsBatch += 1; ti.focus = '.ws-title'; renderSeminarView();
        const s = wsBatch * WS_BATCH;
        note(`Showing words ${s + 1}${s + 2 <= WORDS_ERA1.length ? ' and ' + (s + 2) : ''} of ${WORDS_ERA1.length}.`);
      });
      const restart = container.querySelector('.ws-restart');
      if (restart) restart.addEventListener('click', () => {
        wsBatch = 0; ti.focus = '.ws-title'; renderSeminarView();
        note(`Back to the first words: 1 and 2 of ${WORDS_ERA1.length}.`);
      });
    }
