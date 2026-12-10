    // =========================================================================
    // ERA 1: "THINK IT THROUGH" GUIDES AND COMPREHENSION CHECK (pre-written, verified content)
    // =========================================================================
    const TI_PARTS = [
      { key: 'says', n: 1, title: 'What the text says', note: 'Key verses bearing on the question, linked to the NLT.' },
      { key: 'tension', n: 2, title: 'The tension', note: 'What makes the question hard: passages that seem to pull in different directions.' },
      { key: 'traditions', n: 3, title: 'How traditions have approached it', note: 'Brief and labeled, each from that tradition’s own official or primary source. Listing is not ranking.' },
      { key: 'open', n: 4, title: 'What the text leaves open', note: 'Where Scripture is silent, or where a translation choice matters.' },
      { key: 'next', n: 5, title: 'A next step', note: 'One or two smaller questions to help you reason.' }
    ];
    const TI_FRAMING = 'These questions are for reflection. Many have no single agreed answer; the guides show what Scripture says, where it’s silent, and how traditions have read it, so you can think it through yourself.';
    const THINK_BY_ERA = Object.assign({ 'era-1': THINK_IT }, THINK_OTHER);
    const tiLabel = (id) => (id === 'era-bridge' ? 'Bridge' : 'Era ' + id.replace('era-', '')) + ' · Think it through';
    const ti = { open: {}, focus: null };
    const QP_BATCH = 2;
    const QP_KEY = (i) => `era-1-q${100 + i}`;
    let qpLive = null;

    function tiGuideHtml(g, idx, lbl) {
      const open = !!ti.open[g.id];
      const parts = TI_PARTS.map((p) => {
        const items = (g.parts[p.key] || []);
        if (!items.length) return '';
        return `
          <section class="ti-part" aria-labelledby="ti-h-${idx}-${p.key}">
            <h5 id="ti-h-${idx}-${p.key}" class="ti-part-h"><span class="ti-n">${p.n}</span> ${gdEsc(p.title)}</h5>
            <p class="ti-part-note">${gdEsc(p.note)}</p>
            <ul class="gd-list">${items.map((it) => gdItemHtml(it, lbl)).join('')}</ul>
          </section>`;
      }).join('');
      return `
        <div class="ti-wrap">
          <button type="button" class="ti-btn" data-ti="${g.id}" aria-expanded="${open}" aria-controls="ti-panel-${idx}">
            <span class="ti-sign" aria-hidden="true">${open ? '−' : '+'}</span> Think it through
          </button>
          <div id="ti-panel-${idx}" class="ti-panel" ${open ? '' : 'hidden'}>
            <p class="ti-intro">This is a guide, not an answer. It shows what the text says, where it pulls in different directions, how traditions have approached it, and what is left open.</p>
            ${parts}
            <div class="gd-level-foot"><span></span><a class="gd-report" href="${gdReportUrl(lbl, g.q.slice(0, 70))}" target="_blank" rel="noopener">Report a possible error</a></div>
          </div>
        </div>`;
    }
    function socraticHtml(mod) {
      const guides = THINK_BY_ERA[mod.id];
      if (!guides || !guides.length) {
        return `<ol class="mt-3.5 space-y-3">${mod.socraticQuestions.map((q, i) => `
          <li class="flex gap-3 rounded-xl border border-stone-200 bg-stone-50/50 p-3.5 text-sm leading-relaxed text-stone-700">
            <span class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-amber-100 text-xs font-bold text-amber-900">${i + 1}</span>
            <span>${q}</span>
          </li>`).join('')}</ol>
          <p class="ti-later">Think-it-through guides for this era are coming later.</p>`;
      }
      return `
        <p class="ti-framing">${gdEsc(TI_FRAMING)}</p>
        <ol class="mt-3.5 space-y-3">${guides.map((g, i) => `
          <li class="rounded-xl border border-stone-200 bg-stone-50/50 p-3.5 text-sm leading-relaxed text-stone-700">
            <div class="flex gap-3">
              <span class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-amber-100 text-xs font-bold text-amber-900">${i + 1}</span>
              <span>${gdEsc(g.q)}</span>
            </div>
            ${tiGuideHtml(g, i, tiLabel(mod.id))}
          </li>`).join('')}</ol>`;
    }

    // ---------- Comprehension Check (Era 1 pool, shown two at a time) ----------
    function qpAnswers() {
      let answered = 0, correct = 0, maxIdx = -1;
      QUIZ_ERA1.forEach((q, i) => {
        const a = state.quizAnswers[QP_KEY(i)];
        if (Number.isInteger(a)) { answered++; maxIdx = i; if (a === q.ok) correct++; }
      });
      return { answered, correct, maxIdx };
    }
    function qpBatchIndex() {
      const st = qpAnswers();
      const stored = Number.isInteger(state.quizBatch && state.quizBatch['era-1']) ? state.quizBatch['era-1'] : 0;
      return Math.min(Math.max(stored, st.maxIdx < 0 ? 0 : Math.floor(st.maxIdx / QP_BATCH)), Math.ceil(QUIZ_ERA1.length / QP_BATCH) - 1);
    }
    function qpQuestionHtml(q, i) {
      const chosen = state.quizAnswers[QP_KEY(i)];
      const done = Number.isInteger(chosen);
      const opts = q.opts.map((o, j) => {
        let cls = 'qp-opt';
        if (done) { if (j === q.ok) cls += ' qp-correct'; else if (j === chosen) cls += ' qp-wrong'; }
        return `<button type="button" class="${cls}" data-qid="${q.id}" data-qi="${i}" data-oidx="${j}" aria-pressed="${done && j === chosen}" ${done ? 'aria-disabled="true"' : ''}>
            <span class="qp-letter" aria-hidden="true">${'ABC'[j]}</span><span>${gdEsc(o)}</span>${done && j === q.ok ? '<span class="qp-tag"> (correct answer)</span>' : ''}${done && j === chosen && j !== q.ok ? '<span class="qp-tag"> (your answer)</span>' : ''}
          </button>`;
      }).join('');
      const refs = q.refs.map((r) => `<a class="gd-ref" href="${bgUrl(r)}" target="_blank" rel="noopener">${gdEsc(gdRefLabel(r))}</a>`).join(' ');
      const src = q.src ? ` <span class="gd-src">Source: <a href="${gdEsc(q.src.url)}" target="_blank" rel="noopener">${gdEsc(q.src.label)}</a></span>` : '';
      const fb = done ? `
        <div class="qp-feedback" role="group" aria-label="Answer explanation">
          <p><strong>${chosen === q.ok ? 'Correct.' : 'Not quite.'}</strong> ${gdEsc(q.expl)}</p>
          <div class="gd-refs">Scripture: ${refs}${src}</div>
        </div>` : '';
      return `
        <div class="qp-q" role="group" aria-labelledby="qp-l-${q.id}">
          <p id="qp-l-${q.id}" class="qp-legend" tabindex="-1">${i + 1}. ${gdEsc(q.q)}</p>
          <div class="qp-opts">${opts}</div>
          ${fb}
        </div>`;
    }
    function quizPoolHtml() {
      const N = QUIZ_ERA1.length;
      const b = qpBatchIndex();
      const st = qpAnswers();
      const start = b * QP_BATCH;
      const shown = QUIZ_ERA1.slice(start, start + QP_BATCH);
      const batchDone = shown.every((q, k) => Number.isInteger(state.quizAnswers[QP_KEY(start + k)]));
      const last = start + QP_BATCH >= N;
      let tail = '';
      if (batchDone && !last) tail = `<div class="qp-more-row"><button type="button" class="gd-next-btn qp-more">Want two more?</button></div>`;
      if (batchDone && last) {
        tail = `
          <div class="qp-wrap" role="group" aria-label="Wrap-up">
            <p><strong>That is the whole check.</strong> You answered ${st.answered} of ${N} questions and got ${st.correct} right. Every answer above can be checked in the Scripture linked beside it. For the reasoning behind the passages, open Go Deeper for the same reading block.</p>
            <button type="button" class="gd-tools-btn qp-restart">Start the check over</button>
          </div>`;
      }
      return `
        <p class="qp-what"><strong>What this does:</strong> a short check with one answer per question that can be checked against the Scripture cited. It does not grade interpretations. You see two questions at a time.</p>
        <p class="qp-progress" id="qpProgress">${st.answered} of ${N} answered${st.answered ? ` · ${st.correct} correct` : ''}</p>
        ${shown.map((q, k) => qpQuestionHtml(q, start + k)).join('')}
        ${tail}`;
    }
    function bindEra1Interactions(container) {
      if (!qpLive) {
        qpLive = document.createElement('div');
        qpLive.id = 'qpLive'; qpLive.setAttribute('role', 'status'); qpLive.setAttribute('aria-live', 'polite');
        qpLive.className = 'qp-sr'; document.body.appendChild(qpLive);
      }
      container.querySelectorAll('.ti-btn').forEach((btn) => btn.addEventListener('click', () => {
        const id = btn.dataset.ti; ti.open[id] = !ti.open[id];
        const panel = document.getElementById(btn.getAttribute('aria-controls'));
        btn.setAttribute('aria-expanded', String(!!ti.open[id]));
        btn.querySelector('.ti-sign').textContent = ti.open[id] ? '−' : '+';
        if (ti.open[id]) panel.removeAttribute('hidden'); else panel.setAttribute('hidden', '');
      }));
      container.querySelectorAll('.qp-opt').forEach((btn) => btn.addEventListener('click', () => {
        const i = Number(btn.dataset.qi);
        if (Number.isInteger(state.quizAnswers[QP_KEY(i)])) return;
        const j = Number(btn.dataset.oidx);
        state.quizAnswers[QP_KEY(i)] = j; saveState();
        ti.focus = `.qp-opt[data-qi="${i}"][data-oidx="${j}"]`;
        qpLive.textContent = (j === QUIZ_ERA1[i].ok ? 'Correct. ' : 'Not quite. ') + QUIZ_ERA1[i].expl;
        renderSeminarView();
      }));
      const more = container.querySelector('.qp-more');
      if (more) more.addEventListener('click', () => {
        state.quizBatch = state.quizBatch || {}; state.quizBatch['era-1'] = qpBatchIndex() + 1; saveState();
        ti.focus = '.qp-legend'; renderSeminarView();
        const lg = document.querySelectorAll('.qp-legend'); if (qpLive && lg[0]) qpLive.textContent = `Showing questions ${qpBatchIndex() * QP_BATCH + 1} and ${qpBatchIndex() * QP_BATCH + 2}.`;
      });
      const restart = container.querySelector('.qp-restart');
      if (restart) restart.addEventListener('click', () => {
        QUIZ_ERA1.forEach((q, i) => { delete state.quizAnswers[QP_KEY(i)]; });
        state.quizBatch = state.quizBatch || {}; state.quizBatch['era-1'] = 0; saveState();
        ti.focus = '.qp-legend'; renderSeminarView();
      });
      if (typeof bindWordPool === 'function') bindWordPool(container);
      if (ti.focus) { const el = container.querySelector(ti.focus); ti.focus = null; if (el) el.focus(); }
    }
