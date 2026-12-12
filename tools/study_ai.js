    // =========================================================================
    // STUDY GUIDE AI (staging only; tools/study_ai.js + tools/study_ai.css, added by tools/build_preview.py behind AI_CHAT_LIVE = False)
    // Tier 1: instant, free search of this page's verified content + study-ai/qa-bank.json, respecting the canon setting.
    // Tier 2: live Study Guide AI through the site's relay (api/study-chat.js on Vercel; Groq models with fallback).
    // Tier 3: grounded prompt launchers (Grok, ChatGPT, Claude), the full seminar prompt, and an optional visitor Groq key kept
    //         only in this browser (localStorage 'tts_groq_key').
    // =========================================================================
    const SAI_ENDPOINT = '__SAI_ENDPOINT__';
    const SAI_KEY_STORE = 'tts_groq_key';
    const SAI_MODEL_NAMES = { 'openai/gpt-oss-120b': 'GPT-OSS 120B', 'qwen/qwen3.8-27b': 'Qwen 3.8 27B', 'openai/gpt-oss-20b': 'GPT-OSS 20B', 'llama-3.3-70b-versatile': 'Llama 3.3 70B' };
    const SAI_STOP = new Set('a an and are as at be but by can did do does for from had has have how i if in into is it its me my of on or our so than that the their them then there these they this to was we were what when where which who whom why will with would you your about tell explain mean means meaning say says bible'.split(' '));
    const SAI_SYN = { messiah: ['mashiach', 'anointed', 'christ'], mashiach: ['messiah', 'anointed'], christ: ['messiah', 'christos'], covenant: ['berit', 'covenants'], covenants: ['covenant', 'berit'], berit: ['covenant'], deuterocanonical: ['apocrypha', 'deuterocanon'], apocrypha: ['deuterocanonical'], creation: ['created', 'creator', 'create'], created: ['creation'], threads: ['thread'], thread: ['threads'], temple: ['tabernacle', 'sacred'], tabernacle: ['temple'], enoch: ['enochic'], kingdom: ['king', 'kingship'], exile: ['babylon', 'return'], spirit: ['pentecost'], communion: ['supper', 'eucharist'], eucharist: ['supper', 'communion'] };
    const SAI_BOOKS = 'Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|[12] Samuel|[12] Kings|[12] Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|Ecclesiastes|Song of Songs|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|[12] Corinthians|Galatians|Ephesians|Philippians|Colossians|[12] Thessalonians|[12] Timothy|Titus|Philemon|Hebrews|James|[12] Peter|[123] John|Jude|Revelation|Tobit|Judith|[1-4] Maccabees|Wisdom(?: of Solomon)?|Sirach|Baruch|[12] Esdras';
    const SAI_REF_RX = new RegExp('\\b(' + SAI_BOOKS + ') (\\d{1,3})(?::(\\d{1,3})(?:[-–](\\d{1,3}))?)?', 'g');
    const sai = { bank: [], status: null, busy: false };

    function saiEsc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])); }
    function saiNorm(s) { return String(s || '').normalize('NFD').replace(/[\u0300-\u036f\u0591-\u05c7]/g, '').replace(/[’‘]/g, "'").toLowerCase(); }
    function saiTokens(q) {
      const base = saiNorm(q).replace(/[^a-z0-9\u0590-\u05ff\u0370-\u03ff' ]+/g, ' ').split(/\s+/).map((t) => t.replace(/^'+|'+$/g, '').replace(/'s$/, '')).filter((t) => t.length > 1 && !SAI_STOP.has(t));
      const out = [];
      base.forEach((t) => { if (!out.includes(t)) out.push(t); });
      return out;
    }
    function saiTag(ref) {
      if (!ref) return '';
      if (/Enoch|Jubilees|Meqabyan/i.test(ref)) return 'extra';
      if (DEUTERO_RX.test(ref)) return 'deutero';
      return '';
    }
    function saiTagHtml(kind) {
      if (kind === 'deutero') return '<span class="sai-ctag sai-ctag-dc">Deuterocanonical</span>';
      if (kind === 'extra') return '<span class="sai-ctag sai-ctag-ec">Extra-Canonical</span>';
      return '';
    }
    function saiRefLink(ref) {
      const tag = saiTag(ref);
      return '<a class="sai-ref" href="' + saiEsc(bgUrl(ref.replace(/–/g, '-'))) + '" target="_blank" rel="noopener">' + saiEsc(ref) + '</a>' + (tag ? ' ' + saiTagHtml(tag) : '');
    }
    function saiEraName(id) { const e = ERAS.find((x) => x.id === id); return e ? e.badge + ': ' + e.shortTitle : ''; }

    // ---- Tier 1 index (rebuilt for each search so it follows the canon setting)
    function saiDocs() {
      const docs = [];
      sai.bank.forEach((it) => {
        if (Array.isArray(it.canon) && !it.canon.includes(CANON)) return;
        docs.push({ kind: 'Verified Q&A', w: 1.4, title: it.q, text: it.a, tags: (it.tags || []).join(' '), refs: it.refs || [], jump: it.jump || null,
          tag: it.extra ? 'extra' : it.deutero ? 'deutero' : '', era: it.era });
      });
      ERAS.forEach((e) => {
        docs.push({ kind: 'Era overview', w: 1, title: e.title.replace(/^\d+\.\s*/, '') + ' (' + e.badge + ')', text: [e.overview, e.historicalContext, (e.theologicalAnchors || []).join(' ')].join(' '), tags: e.shortTitle + ' ' + e.dates, refs: [], jump: { tab: 'timeline', era: e.id }, era: e.id });
        e.blocks.forEach((b) => {
          const tag = b.canon === 'deuterocanonical' ? 'deutero' : b.canon === 'extra-canonical' ? 'extra' : '';
          docs.push({ kind: 'Reading block', w: 1, title: b.ref, text: b.note || '', tags: b.ref + ' ' + (b.canon || ''), refs: b.canon === 'extra-canonical' || b.canon === 'historical-context' ? [] : [b.q || b.ref], jump: { tab: 'timeline', era: e.id, block: b.id }, tag, era: e.id });
        });
      });
      THREADS.forEach((t) => {
        docs.push({ kind: 'Red Thread', w: 1.1, title: t.name, text: [t.tagline, t.coreQuestion, t.nodes.map((n) => n.era + ': ' + n.ref + ' (' + n.detail + ')').join(' ')].join(' '), tags: 'red thread threads ' + t.name, refs: [], jump: { tab: 'threads', thread: t.id } });
      });
      Object.values(SEMINAR_MODULES).forEach((m) => {
        docs.push({ kind: 'Tradition Perspectives', w: 1, title: 'How different traditions read ' + m.pill, text: (m.traditions || []).map((tr) => tr.name + ' (' + tr.focus + '): ' + tr.view).join(' '), tags: 'tradition traditions perspectives lens ' + (m.traditions || []).map((tr) => tr.name).join(' '), refs: [], jump: { tab: 'seminar', era: m.id }, era: m.id });
        (m.historicalInsights || []).forEach((h) => docs.push({ kind: 'Seminar insight', w: 0.9, title: h.title + ' (' + m.pill + ')', text: h.body, tags: '', refs: [], jump: { tab: 'seminar', era: m.id }, era: m.id }));
      });
      Object.keys(WORDS_BY_ERA).forEach((eid) => {
        WORDS_BY_ERA[eid].forEach((w) => {
          if (w.block && !canonHas(CANON_BLOCK_BOOK[w.block])) return;
          const lines = (w.lines || []).filter(canonItem);
          docs.push({ kind: 'Key Word Study', w: 1.25, title: w.term + ' (“' + w.nlt + '”)', text: [w.lex].concat(lines.map((l) => l.text)).join(' '), tags: 'word study key word ' + w.term + ' ' + w.nlt + ' ' + (w.lemma || ''), refs: [w.compare].concat(...lines.map((l) => l.refs || [])).filter(Boolean).slice(0, 4), jump: { tab: 'seminar', era: eid }, era: eid });
        });
      });
      Object.keys(GO_DEEPER).forEach((bid) => {
        if (!canonHas(CANON_BLOCK_BOOK[bid])) return;
        const g = GO_DEEPER[bid];
        const era = ERAS.find((e) => (e._allBlocks || e.blocks).some((b) => b.id === bid));
        Object.keys(g.levels || {}).forEach((lv) => {
          (g.levels[lv].items || []).filter(canonItem).forEach((it) => {
            if (!it.text) return;
            docs.push({ kind: 'Go Deeper', w: 0.8, title: g.ref + ' · ' + lv.charAt(0).toUpperCase() + lv.slice(1), text: it.text, tags: '', refs: (it.refs || []).slice(0, 3), jump: { tab: 'gd', era: era ? era.id : '', block: bid }, era: era ? era.id : '' });
          });
        });
      });
      return docs;
    }
    function saiSearch(q, limit) {
      const toks = saiTokens(q);
      if (!toks.length) return [];
      const phrase = saiNorm(q).trim();
      const hits = [];
      saiDocs().forEach((d) => {
        const title = saiNorm(d.title), tags = saiNorm(d.tags), text = saiNorm(d.text);
        let score = 0, matched = 0;
        toks.forEach((t) => {
          const alts = [t].concat(SAI_SYN[t] || []);
          let best = 0;
          alts.forEach((a, i) => {
            const f = i === 0 ? 1 : 0.6;
            let s = 0;
            if (title.includes(a)) s += 6;
            if (tags.includes(a)) s += 5;
            const n = text.split(a).length - 1;
            if (n) s += Math.min(3, n) * 1.2;
            best = Math.max(best, s * f);
          });
          if (best > 0) matched += 1;
          score += best;
        });
        if (!matched) return;
        if (phrase.length > 3 && (title.includes(phrase) || tags.includes(phrase))) score += 8;
        else if (phrase.length > 3 && text.includes(phrase)) score += 4;
        score *= d.w * (matched / toks.length);
        if (score >= 2.5) hits.push({ d, score });
      });
      hits.sort((a, b) => b.score - a.score);
      const out = [], seen = new Set();
      for (const h of hits) { const k = h.d.kind + '|' + h.d.title; if (seen.has(k)) continue; seen.add(k); out.push(h.d); if (out.length >= (limit || 6)) break; }
      return out;
    }
    function saiSnippet(text, q) {
      const t = String(text || '');
      if (t.length <= 300) return t;
      const toks = saiTokens(q), low = saiNorm(t);
      let at = -1;
      for (const k of toks) { const i = low.indexOf(k); if (i >= 0 && (at < 0 || i < at)) at = i; }
      const st = Math.max(0, at - 90);
      return (st > 0 ? '… ' : '') + t.slice(st, st + 300).trim() + (st + 300 < t.length ? ' …' : '');
    }
    function saiMark(html, q) {
      const toks = saiTokens(q).filter((t) => t.length > 2 && /^[a-z0-9']+$/.test(t));
      if (!toks.length) return html;
      return html.replace(new RegExp('(' + toks.join('|') + ')(?![^<]*>)', 'gi'), '<mark>$1</mark>');
    }
    function saiRenderInstant(q, hits) {
      const box = document.getElementById('saiInstant');
      if (!box) return;
      if (!q) { box.innerHTML = ''; return; }
      if (!hits.length) {
        box.innerHTML = '<p class="sai-empty">No instant match on this page for “' + saiEsc(q) + '”. Try a key word (for example a book, person or theme), ask the live Study Guide AI below, or open the question in another assistant.</p>';
        return;
      }
      box.innerHTML = '<p class="sai-h">Instant verified answers from this site <span class="sai-pill">' + hits.length + '</span></p><ol class="sai-hits">' + hits.map((d, i) => {
        const refs = d.refs.length ? '<p class="sai-refs">' + d.refs.map(saiRefLink).join(' · ') + '</p>' : '';
        const era = d.era && saiEraName(d.era) ? '<span class="sai-era">' + saiEsc(saiEraName(d.era)) + '</span>' : '';
        return '<li class="sai-hit"><div class="sai-hit-top"><span class="sai-kind">' + saiEsc(d.kind) + '</span>' + era + saiTagHtml(d.tag) + '</div>' +
          '<p class="sai-hit-title">' + saiMark(saiEsc(d.title), q) + '</p><p class="sai-hit-text">' + saiMark(saiEsc(saiSnippet(d.text, q)), q) + '</p>' + refs +
          (d.jump ? '<button type="button" class="sai-jump" data-i="' + i + '">Go to this section →</button>' : '') + '</li>';
      }).join('') + '</ol>';
      box.querySelectorAll('.sai-jump').forEach((btn) => btn.addEventListener('click', () => saiJump(hits[Number(btn.dataset.i)].jump)));
    }
    function saiJump(j) {
      if (!j) return;
      if (j.tab === 'timeline') {
        if (j.era && ERAS.some((e) => e.id === j.era)) state.selectedEraId = j.era;
        saveState(); goToTab('timeline'); renderEraRail(); renderEraDetail();
        const row = j.block && document.getElementById('block-' + j.block);
        if (row) setTimeout(() => { row.scrollIntoView({ behavior: 'smooth', block: 'center' }); row.classList.add('ring-2', 'ring-amber-500'); setTimeout(() => row.classList.remove('ring-2', 'ring-amber-500'), 2200); }, 200);
      } else if (j.tab === 'seminar') {
        if (j.era && SEMINAR_MODULES[j.era]) { state.selectedSeminarId = j.era; state.selectedTraditionIdx = 0; }
        saveState(); goToTab('seminar'); renderSeminarView();
      } else if (j.tab === 'threads') {
        goToTab('threads');
        const pill = j.thread && document.querySelector('.thread-pill[data-thread-id="' + j.thread + '"]');
        if (pill) pill.click();
      } else if (j.tab === 'gd') {
        goToTab('seminar');
        const es = document.getElementById('gdEraSelect'), bs = document.getElementById('gdBlockSelect');
        if (es && j.era) { es.value = j.era; es.dispatchEvent(new Event('change')); }
        if (bs && j.block) { bs.value = j.block; bs.dispatchEvent(new Event('change')); }
        const sec = document.getElementById('goDeeperSection');
        if (sec) setTimeout(() => sec.scrollIntoView({ behavior: 'smooth', block: 'start' }), 200);
      } else if (j.tab === 'start') {
        goToTab('start');
      }
    }

    // ---- context shared by every tier
    function saiContext() {
      const es = document.getElementById('promptEraSelect'), bs = document.getElementById('promptBlockSelect');
      const era = ERAS.find((e) => es && e.id === es.value);
      const block = era && era.blocks.find((b) => bs && b.id === bs.value);
      const canon = (CANON_OPTIONS.find((o) => o.id === CANON) || {}).label || 'Protestant (66 books)';
      return { canonId: CANON, canon, era: era ? era.title.replace(/^\d+\.\s*/, '') + ' (' + era.badge + ')' : '', block: block ? block.ref + (block.canon && block.canon !== 'historical-context' ? ' [' + block.canon + ']' : '') : '' };
    }
    function saiQuestion() { const t = document.getElementById('saiQuestion'); return t ? t.value.trim().slice(0, 1000) : ''; }
    function saiPrompt(q) {
      const c = saiContext();
      return [
        'I am studying the Bible with Theology Timeline Studio (theologytimeline.com), a free, non-denominational, chronological study site.',
        'Context: canon setting ' + c.canon + (c.era ? '; era ' + c.era : '') + (c.block ? '; reading block ' + c.block : '') + '.',
        'My question: ' + (q || '(type your question here)'),
        '',
        'Please answer as a careful Bible tutor: Scripture first; cite book, chapter and verse (NLT for the 66 books, NRSVUE for deuterocanonical books); label deuterocanonical and extra-canonical texts clearly; separate what the text says, what it implies, and what a tradition teaches; describe Protestant, Catholic, Eastern Orthodox and Ethiopian Orthodox views fairly without ranking them; say plainly when the text is silent; never invent quotations; keep it concise and in plain language.'
      ].join('\n');
    }
    function saiUpdateLaunchers() {
      const p = encodeURIComponent(saiPrompt(saiQuestion()));
      const set = (id, url) => { const a = document.getElementById(id); if (a) a.href = url; };
      set('saiGrok', 'https://grok.com/?q=' + p);
      set('saiChatGPT', 'https://chatgpt.com/?q=' + p);
      set('saiClaude', 'https://claude.ai/new?q=' + p);
      const cl = document.getElementById('saiCanon');
      if (cl) cl.textContent = saiContext().canon;
    }

    // ---- Tier 2
    function saiFormat(txt) {
      const esc = saiEsc(String(txt || '').trim()).replace(/\*\*([^*\n]+)\*\*/g, '<strong>$1</strong>');
      const linked = esc.replace(SAI_REF_RX, (m, book, ch, v1, v2) => '<a class="sai-ref" href="' + saiEsc(bgUrl(book + ' ' + ch + (v1 ? ':' + v1 + (v2 ? '-' + v2 : '') : ''))) + '" target="_blank" rel="noopener">' + m + '</a>');
      return linked.split(/\n{2,}/).map((para) => {
        const lines = para.split('\n');
        if (lines.every((l) => /^\s*([-*•]|\d+[.)])\s+/.test(l))) return '<ul>' + lines.map((l) => '<li>' + l.replace(/^\s*([-*•]|\d+[.)])\s+/, '') + '</li>').join('') + '</ul>';
        return '<p>' + lines.join('<br>') + '</p>';
      }).join('');
    }
    function saiGetKey() { try { return localStorage.getItem(SAI_KEY_STORE) || ''; } catch (e) { return ''; } }
    function saiLiveMsg(kind, html) {
      const box = document.getElementById('saiLive');
      box.hidden = false;
      box.className = 'sai-live sai-live-' + kind;
      box.innerHTML = html;
    }
    async function saiAsk() {
      const q = saiQuestion();
      if (q.length < 3) { saiLiveMsg('note', '<p>Type a question first.</p>'); return; }
      if (sai.busy) return;
      const hits = saiSearch(q, 6);
      saiRenderInstant(q, hits);
      const c = saiContext();
      const key = saiGetKey();
      const body = { question: q, canon: c.canonId, era: c.era, block: c.block, context: hits.slice(0, 4).map((d) => ({ title: d.kind + ': ' + d.title, text: String(d.text).slice(0, 600), cite: d.refs.slice(0, 3).join('; ') })) };
      if (key) body.visitorKey = key;
      sai.busy = true;
      const btn = document.getElementById('saiAskBtn');
      if (btn) { btn.disabled = true; btn.setAttribute('aria-busy', 'true'); }
      saiLiveMsg('loading', '<p class="sai-loading"><span class="sai-dots" aria-hidden="true"><i></i><i></i><i></i></span> The Study Guide AI is reading the Scripture for your question…</p>');
      try {
        const r = await fetch(SAI_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
        let j = null;
        try { j = await r.json(); } catch (e) { j = null; }
        if (r.ok && j && j.ok) {
          const badge = '<span class="sai-model">' + saiEsc(SAI_MODEL_NAMES[j.model] || j.model) + '</span>';
          const left = j.byok ? '<span class="sai-left">Using your own Groq key</span>' : (typeof j.remaining === 'number' ? '<span class="sai-left" id="saiRemaining">' + j.remaining + ' of ' + j.limit + ' live questions left today</span>' : '');
          saiLiveMsg('ok', '<div class="sai-live-top"><span class="sai-live-h">Study Guide AI</span>' + badge + left + '</div><div class="sai-answer">' + saiFormat(j.answer) + '</div>' +
            (j.offTopic ? '' : '<p class="sai-caveat">AI-generated: check every claim against the verses it cites. The instant answers above are pre-written and verified.</p>'));
        } else if (j && j.code === 'NOT_CONFIGURED') {
          saiLiveMsg('note', '<p><strong>Live AI is finishing setup.</strong> Instant verified site search and the prompt launchers are ready now.</p><p>Use the instant answers above, the Grok / ChatGPT / Claude launchers below, or add your own free Groq key.</p>');
        } else if (j && (j.code === 'DAILY_LIMIT' || j.code === 'BAD_KEY')) {
          saiLiveMsg('note', '<p>' + saiEsc(j.message) + '</p>');
        } else {
          saiLiveMsg('note', '<p>' + saiEsc((j && j.message) || 'The live AI could not answer just now.') + ' Instant answers and the launchers below still work.</p>');
        }
      } catch (e) {
        saiLiveMsg('note', '<p>Could not reach the live Study Guide AI (check your connection). Instant answers and the launchers below still work.</p>');
      } finally {
        sai.busy = false;
        if (btn) { btn.disabled = false; btn.removeAttribute('aria-busy'); }
      }
    }
    async function saiCheckStatus() {
      const el = document.getElementById('saiStatus');
      try {
        const r = await fetch(SAI_ENDPOINT, { method: 'GET' });
        const j = await r.json();
        sai.status = j;
        if (el) { el.textContent = j.configured ? 'Live AI ready · ' + j.limit + ' free questions a day' : (saiGetKey() ? 'Live AI: using your own key' : 'Live AI finishing setup'); el.dataset.state = j.configured || saiGetKey() ? 'ready' : 'setup'; }
      } catch (e) {
        if (el) { el.textContent = 'Live AI offline · instant answers ready'; el.dataset.state = 'off'; }
      }
    }

    // ---- BYOK (localStorage only)
    function saiKeyUI() {
      const st = document.getElementById('saiKeyState');
      const k = saiGetKey();
      if (st) st.textContent = k ? 'A key is saved in this browser (ending …' + k.slice(-4) + '). Your questions use it and skip the daily limit.' : 'No key saved. Questions use the site’s free daily allowance.';
      const clr = document.getElementById('saiKeyClear');
      if (clr) clr.disabled = !k;
    }

    function initStudyAi() {
      const sec = document.getElementById('studyAiSection');
      if (!sec) return;
      const q = document.getElementById('saiQuestion');
      const run = () => { const v = saiQuestion(); saiRenderInstant(v, v ? saiSearch(v, 6) : []); saiUpdateLaunchers(); };
      let tmr = null;
      q.addEventListener('input', () => { clearTimeout(tmr); tmr = setTimeout(run, 220); });
      q.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); run(); } });
      document.getElementById('saiSearchBtn').addEventListener('click', run);
      document.getElementById('saiAskBtn').addEventListener('click', saiAsk);
      sec.querySelectorAll('.sai-chip').forEach((b) => b.addEventListener('click', () => { q.value = b.dataset.q; run(); }));
      ['promptEraSelect', 'promptBlockSelect'].forEach((id) => { const el = document.getElementById(id); if (el) el.addEventListener('change', saiUpdateLaunchers); });
      document.addEventListener('change', (e) => { if (e.target && e.target.classList && e.target.classList.contains('canon-select')) setTimeout(run, 0); });
      sec.querySelectorAll('.sai-launch a').forEach((a) => a.addEventListener('click', saiUpdateLaunchers));
      document.getElementById('saiKeySave').addEventListener('click', () => {
        const inp = document.getElementById('saiKeyInput');
        const v = inp.value.trim();
        const msg = document.getElementById('saiKeyMsg');
        if (!/^gsk_[A-Za-z0-9]{20,}$/.test(v)) { msg.textContent = 'That does not look like a Groq API key (they start with gsk_).'; return; }
        try { localStorage.setItem(SAI_KEY_STORE, v); msg.textContent = 'Saved in this browser only.'; } catch (e) { msg.textContent = 'This browser blocks storage, so the key could not be saved.'; }
        inp.value = '';
        saiKeyUI(); saiCheckStatus();
      });
      document.getElementById('saiKeyClear').addEventListener('click', () => {
        try { localStorage.removeItem(SAI_KEY_STORE); } catch (e) { /* storage blocked */ }
        document.getElementById('saiKeyMsg').textContent = 'Key cleared from this browser.';
        saiKeyUI(); saiCheckStatus();
      });
      saiKeyUI();
      saiUpdateLaunchers();
      fetch('study-ai/qa-bank.json').then((r) => (r.ok ? r.json() : { items: [] })).then((j) => { sai.bank = (j && j.items) || []; if (saiQuestion()) run(); }).catch(() => {});
      saiCheckStatus();
    }
