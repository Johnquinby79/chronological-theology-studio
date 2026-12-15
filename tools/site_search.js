
    // =========================================================================
    // SITE-WIDE SEARCH (tools/site_search.js + tools/site_search.css; gated by SITE_SEARCH_LIVE in build_preview.py; staging only)
    // Extends the existing Scripture Search (tools/scripture_search.js) so one search also looks through the studio's own content:
    //   Key Word Studies (every era and the Bridge), the Glossary, era lessons and reading blocks on the Timeline, Seminar Tutor modules
    //   (context, insights, tradition perspectives), Go Deeper layers, Think it through guides, Comprehension Check questions,
    //   Red Threads, Maps & Places, the Kings & Prophets chart (every row), Weights, Measures & Money (every unit), the Gospel harmony
    //   and letter-order tables, and the Start Here and How to Use pages.
    // Site matches are listed first under "On this site", each labeled with where it lives; tapping one opens that place and highlights it.
    // Verse results follow. When the query names a Key Word Study, verses for its English gloss and its key verses are added below.
    // Reference lookups, canon scope and filters are unchanged. Matching ignores case and accents. Nothing new is fetched.
    // =========================================================================
    (function siteSearch() {
      if (typeof scrSubmit !== 'function' || typeof SCR === 'undefined' || !document.getElementById('scrEmbed')) return;
      const SS_TOP = 8;
      const ssStrip = (t) => String(t == null ? '' : t).normalize('NFD').replace(/[\p{M}\p{Lm}]+/gu, '').replace(/[ʻʼ‘’'´]/g, '');
      const ssToks = (t) => (ssStrip(t).match(SCR_TOK) || []).map((w) => w.toLowerCase());
      const ssNorm = (t) => ' ' + ssToks(t).join(' ') + ' ';
      const ssEraName = (eid) => (eid === 'era-bridge' ? 'Bridge' : 'Era ' + String(eid).replace('era-', ''));
      const ssEraOfBlock = (bid) => { const e = ERAS.find((x) => (x._allBlocks || x.blocks).some((b) => b.id === bid)); return e ? e.id : 'era-1'; };
      const ssBlockShown = (bid) => typeof canonHas !== 'function' || canonHas(CANON_BLOCK_BOOK[bid]);
      const ssClean = (el) => { if (!el) return ''; const c = el.cloneNode(true); c.querySelectorAll('.sr-only, script, style, [aria-hidden="true"]').forEach((x) => x.remove()); return c.textContent.replace(/\s+/g, ' ').trim(); };
      const SS = { docs: null, nav: {} };

      // ---- index ----
      function ssDoc(list, d) {
        d.title = String(d.title || '').replace(/\s+/g, ' ').trim();
        d.text = String(d.text || '').replace(/\s+/g, ' ').trim();
        d.tn = ssNorm(d.title + ' ' + (d.alias || ''));
        d.n = d.tn + ssNorm(d.text + ' ' + (d.extra || '')).slice(1);
        d.key = list.length; list.push(d);
      }
      function ssPageSections(viewId, where, tab) {
        const view = document.getElementById(viewId); if (!view) return [];
        const secs = []; let cur = null;
        [view].concat(Array.from(view.querySelectorAll('*'))).forEach((e) => {
          if (/^H[234]$/.test(e.tagName)) { cur = { title: ssClean(e), parts: [] }; secs.push(cur); return; }
          if (!cur || /^(SCRIPT|STYLE|BUTTON|SELECT|SVG|NOSCRIPT|INPUT|TEXTAREA|LABEL)$/.test(e.tagName)) return;
          if (e.closest('button, select, script, style, [hidden]') || e.classList.contains('sr-only')) return;
          e.childNodes.forEach((c) => { if (c.nodeType === 3 && c.nodeValue.trim()) cur.parts.push(c.nodeValue.trim()); });
        });
        return secs.filter((s) => s.parts.length).map((s) => ({ title: s.title, text: s.parts.join(' '), where, nav: { kind: 'page', tab, viewId, title: s.title } }));
      }
      const SS_KGROUP = { united: 'United Monarchy', israel: 'Israel', judah: 'Judah', exile: 'Exile & Return' };
      const SS_MCAT = { length: 'Length', volume: 'Volume', weight: 'Weight', money: 'Money' };
      function ssBuild() {
        if (SS.docs) return SS.docs;
        const L = [], ok = (it) => typeof canonItem !== 'function' || canonItem(it);
        if (typeof WORDS_BY_ERA !== 'undefined') Object.keys(WORDS_BY_ERA).forEach((eid) => {
          (WORDS_BY_ERA[eid] || []).forEach((w) => {
            const lines = (w.lines || []).filter(ok);
            const refs = []; [w.compare].concat(lines.reduce((a, l) => a.concat(l.refs || []), [])).forEach((r) => { if (r && !refs.includes(r)) refs.push(r); });
            ssDoc(L, { type: 'word', where: 'Key Word Study · ' + ssEraName(eid), title: w.term, alias: (w.lemma || '') + ' ' + (w.forms || ''),
              text: 'NLT: ' + w.nlt + '. ' + lines.map((l) => l.text).join(' '), extra: (w.lex || '') + ' ' + refs.join(' '),
              gloss: w.nlt, refs, word: w, eid, nav: { kind: 'word', eid, wid: w.id } });
          });
        });
        if (typeof GLOSSARY !== 'undefined') GLOSSARY.forEach((g) => ssDoc(L, { type: 'glossary', where: 'Glossary · 5. References & Tools', title: g[0], text: g[1], nav: { kind: 'glossary', term: g[0] } }));
        ERAS.forEach((e) => {
          const nm = e.badge || ssEraName(e.id);
          ssDoc(L, { type: 'era', where: 'Timeline · ' + nm, title: e.title, text: [e.dates, e.empires, e.overview, e.historicalContext, (e.theologicalAnchors || []).join(' '), e.blindSpotNote].filter(Boolean).join(' '), nav: { kind: 'era', eid: e.id } });
          (e._allBlocks || e.blocks).forEach((b) => ssDoc(L, { type: 'block', where: 'Reading block · ' + nm, title: b.ref, text: b.note || '', nav: { kind: 'block', eid: e.id, bid: b.id } }));
        });
        if (typeof GOSPEL_HARMONY !== 'undefined') GOSPEL_HARMONY.forEach((r, i) => ssDoc(L, { type: 'harmony', where: 'Gospel harmony · Era 6', title: r[0], text: ['Matthew', 'Mark', 'Luke', 'John'].map((g, k) => (r[k + 1] ? g + ' ' + r[k + 1] : '')).filter(Boolean).join('; '), nav: { kind: 'harmony', eid: 'era-6', title: r[0], i } }));
        if (typeof LETTER_ORDER !== 'undefined') LETTER_ORDER.forEach((r, i) => ssDoc(L, { type: 'letters', where: 'Letter order · Era 7', title: r[0], text: [r[1], r[2]].filter(Boolean).join(' · '), nav: { kind: 'letters', eid: 'era-7', title: r[0], i } }));
        if (typeof SEMINAR_MODULES !== 'undefined') Object.keys(SEMINAR_MODULES).forEach((eid) => {
          const m = SEMINAR_MODULES[eid], nm = ssEraName(eid);
          ssDoc(L, { type: 'seminar', where: 'Seminar Tutor · ' + nm, title: m.title, text: m.contextSummary || '', nav: { kind: 'seminar', eid, title: m.title } });
          (m.historicalInsights || []).forEach((h) => ssDoc(L, { type: 'seminar', where: 'Seminar Tutor · ' + nm, title: h.title, text: h.body, nav: { kind: 'seminar', eid, title: h.title } }));
          (m.traditions || []).forEach((t, idx) => ssDoc(L, { type: 'seminar', where: 'Tradition perspective · ' + nm, title: t.name + ': ' + t.focus, text: t.view, nav: { kind: 'trad', eid, idx } }));
        });
        if (typeof GO_DEEPER !== 'undefined') Object.keys(GO_DEEPER).forEach((bid) => {
          if (!ssBlockShown(bid)) return;
          const g = GO_DEEPER[bid], eid = ssEraOfBlock(bid), parts = [];
          if (g.notice) parts.push(g.notice);
          Object.keys(g.levels || {}).forEach((lk) => {
            const lv = g.levels[lk];
            (lv.items || []).filter(ok).forEach((it) => parts.push(it.text));
            (lv.deeper || []).forEach((br) => (br.items || []).filter(ok).forEach((it) => parts.push(it.text)));
          });
          ssDoc(L, { type: 'gd', where: 'Go Deeper · ' + ssEraName(eid), title: g.ref || bid, text: parts.join(' '), nav: { kind: 'gd', eid, bid } });
        });
        if (typeof THINK_BY_ERA !== 'undefined') Object.keys(THINK_BY_ERA).forEach((eid) => {
          (THINK_BY_ERA[eid] || []).filter(ok).forEach((g) => {
            const parts = [];
            Object.keys(g.parts || {}).forEach((pk) => (g.parts[pk] || []).filter(ok).forEach((it) => parts.push(it.text)));
            ssDoc(L, { type: 'think', where: 'Think it through · ' + ssEraName(eid), title: g.q, text: parts.join(' '), nav: { kind: 'think', eid, gid: g.id } });
          });
        });
        if (typeof QUIZ_BY_ERA !== 'undefined') Object.keys(QUIZ_BY_ERA).forEach((eid) => {
          (QUIZ_BY_ERA[eid] || []).filter(ok).forEach((q) => ssDoc(L, { type: 'quiz', where: 'Comprehension Check · ' + ssEraName(eid), title: q.q, text: (q.opts || []).join(' · ') + '. ' + (q.expl || ''), nav: { kind: 'quiz', eid, qid: q.id, q: q.q } }));
        });
        if (typeof THREADS !== 'undefined') THREADS.forEach((t) => {
          ssDoc(L, { type: 'thread', where: 'Red Thread · 2. Red Threads', title: t.name, text: [t.tagline, t.coreQuestion, (t.nodes || []).map((n) => n.era + ': ' + n.ref + '. ' + n.detail).join(' '), t.hyperlinkSpotlight ? t.hyperlinkSpotlight.title + '. ' + t.hyperlinkSpotlight.text : ''].filter(Boolean).join(' '), nav: { kind: 'thread', tid: t.id } });
        });
        if (typeof MAP_LINKS !== 'undefined') MAP_LINKS.forEach((m, i) => ssDoc(L, { type: 'map', where: 'Maps & Places · 5. References & Tools', title: m[0], text: m[2] || '', nav: { kind: 'ref', sec: 'mapsCard', idx: i, sel: '#mapLinks > li' } }));
        // Kings & Prophets: every row, from the table itself
        const kings = document.getElementById('refKings');
        if (kings) {
          ssDoc(L, { type: 'refsec', where: 'Kings & Prophets · 5. References & Tools', title: 'Kings & Prophets chart', text: ssClean(kings.querySelector('p.mt-1')), nav: { kind: 'ref', sec: 'refKings' } });
          kings.querySelectorAll('.ref-block').forEach((blk) => {
            const grp = blk.dataset.refGrp || '', h = ssClean(blk.querySelector('h4'));
            const gname = SS_KGROUP[grp] || h.split('·')[0].trim();
            blk.querySelectorAll('tbody tr').forEach((tr) => {
              const th = tr.querySelector('th[scope="row"]'); if (!th) return;
              const note = th.querySelector('.ref-note'), name = ssClean(th).replace(note ? ssClean(note) : '\u0000', '').trim();
              const cells = Array.from(tr.children).filter((c) => c !== th).map(ssClean).filter(Boolean);
              ssDoc(L, { type: 'king', where: 'Kings · ' + gname, title: name, text: cells.join(' · ') + (note ? ' ' + ssClean(note) : ''), extra: h, nav: { kind: 'ref', sec: 'refKings', row: tr, grp } });
            });
          });
        }
        // Weights, Measures & Money: every unit row
        const meas = document.getElementById('refMeasures');
        if (meas) {
          ssDoc(L, { type: 'refsec', where: 'Measures · 5. References & Tools', title: 'Weights, Measures & Money', text: ssClean(meas.querySelector('p.mt-1')), nav: { kind: 'ref', sec: 'refMeasures' } });
          meas.querySelectorAll('.ref-block[data-ref-mcat]').forEach((blk) => {
            const cat = SS_MCAT[blk.dataset.refMcat] || ssClean(blk.querySelector('h4'));
            blk.querySelectorAll('tbody tr').forEach((tr) => {
              const th = tr.querySelector('th[scope="row"]'); if (!th) return;
              const cells = Array.from(tr.children).filter((c) => c !== th).map(ssClean).filter(Boolean);
              ssDoc(L, { type: 'measure', where: 'Measures · ' + cat, title: ssClean(th), text: cells.join(' · '), nav: { kind: 'ref', sec: 'refMeasures', row: tr, mcat: blk.dataset.refMcat } });
            });
          });
        }
        // any other reference section in Tab 5 (future ref* panels)
        document.querySelectorAll('#view-glossary [id^="ref"]').forEach((sec) => {
          if (sec.getAttribute('role') !== 'tabpanel' || ['refKings', 'refMeasures'].includes(sec.id)) return;
          const h = sec.querySelector('h3, h2');
          ssDoc(L, { type: 'refsec', where: (h ? ssClean(h) : sec.id) + ' · 5. References & Tools', title: h ? ssClean(h) : sec.id, text: ssClean(sec).slice(0, 4000), nav: { kind: 'ref', sec: sec.id } });
        });
        try { ssPageSections('view-start', 'Start Here', 'start').forEach((d) => ssDoc(L, d)); } catch (e) { /* optional */ }
        try { ssPageSections('view-guide', '4. How to Use', 'guide').forEach((d) => ssDoc(L, d)); } catch (e) { /* optional */ }
        SS.docs = L; return L;
      }

      // ---- matching (all units must appear as whole words; trailing * = prefix) ----
      function ssUnits(q, mode) {
        const units = [];
        if (mode === 'phrase') { const t = ssToks(q.replace(/["“”„]/g, ' ')); if (t.length) units.push({ tokens: t, prefix: /\*\s*["“”]?\s*$/.test(q) }); return units; }
        let rest = q.replace(/[“”„]/g, '"');
        rest = rest.replace(/"([^"]+)"/g, (m0, p) => { const t = ssToks(p); if (t.length) units.push({ tokens: t, prefix: false }); return ' '; }).replace(/"/g, ' ');
        rest.split(/\s+/).forEach((w) => { if (!w) return; const t = ssToks(w); if (t.length) units.push({ tokens: t, prefix: /\*$/.test(w) }); });
        return units;
      }
      function ssHas(hay, u) {
        const nd = ' ' + u.tokens.join(' ');
        return u.prefix ? hay.indexOf(nd) !== -1 : hay.indexOf(nd + ' ') !== -1;
      }
      const SS_TYPE_BOOST = { word: 30, glossary: 25, king: 22, measure: 22, era: 8, thread: 8, refsec: 6, block: 4, seminar: 4, map: 4, harmony: 3, letters: 3, gd: 0, think: 0, quiz: 0, page: 2 };
      function ssSearch(q, mode) {
        const units = ssUnits(q, mode); if (!units.length) return [];
        const qn = ssToks(q.replace(/["“”„*]/g, ' ')).join(' ');
        const hits = [];
        ssBuild().forEach((d) => {
          if (!units.every((u) => ssHas(d.n, u))) return;
          let s = SS_TYPE_BOOST[d.type] || 0;
          const tt = d.tn.trim(), head = ssToks(d.title).join(' ');
          if (head === qn || tt === qn) s += 120; else if ((' ' + head + ' ').indexOf(' ' + qn + ' ') !== -1) s += 60;
          units.forEach((u) => { if (ssHas(d.tn, u)) s += 40; });
          hits.push({ d, s });
        });
        hits.sort((a, b) => b.s - a.s || a.d.key - b.d.key);
        return hits.map((h) => h.d);
      }

      // ---- rendering ----
      function ssMark(title, units) {
        const toks = []; const re = new RegExp(SCR_TOK.source, 'gu'); let m;
        while ((m = re.exec(title))) toks.push({ s: m.index, e: m.index + m[0].length, n: ssToks(m[0])[0] || '' });
        const rg = [];
        units.forEach((u) => { const k = u.tokens.length; for (let i = 0; i + k <= toks.length; i++) { let ok2 = true; for (let j = 0; j < k; j++) { const a = toks[i + j].n, b = u.tokens[j]; if (!(a === b || (j === k - 1 && u.prefix && a.startsWith(b)))) { ok2 = false; break; } } if (ok2) rg.push([toks[i].s, toks[i + k - 1].e]); } });
        rg.sort((a, b) => a[0] - b[0]);
        let out = '', pos = 0; rg.forEach((r) => { if (r[0] < pos) return; out += scrEsc(title.slice(pos, r[0])) + '<mark>' + scrEsc(title.slice(r[0], r[1])) + '</mark>'; pos = r[1]; });
        return out + scrEsc(title.slice(pos));
      }
      function ssSiteHtml(inst) {
        const hits = inst.ssHits || []; if (!hits.length) return '';
        const units = ssUnits(inst.q, inst.kind === 'ref' ? 'all' : inst.mode), shown = Math.min(inst.ssShown || SS_TOP, hits.length);
        const snipUnits = units.map((u) => ({ tokens: u.tokens.map(scrTokNorm), prefix: u.prefix }));
        SS.nav[inst.key] = hits;
        let h = '<section class="ss-site" aria-label="On this site"><h3 class="ss-h">On this site <span class="ss-n">' + hits.length + (hits.length === 1 ? ' match' : ' matches') + '</span></h3><ol class="ss-list">';
        hits.slice(0, shown).forEach((d, i) => {
          const snip = d.text ? scrSnippet(d.text, snipUnits) : '';
          h += '<li class="ss-item"><button type="button" class="ss-go" data-ss-go="' + inst.key + '|' + i + '">' +
            '<span class="ss-where">' + scrEsc(d.where) + '</span>' +
            '<span class="ss-title">' + ssMark(d.title, units) + '</span>' +
            (snip ? '<span class="ss-snip">' + snip + '</span>' : '') +
            '<span class="ss-open" aria-hidden="true">Open →</span></button></li>';
        });
        h += '</ol>';
        if (shown < hits.length) h += '<div class="ss-more-row"><button type="button" class="scr-btn" data-ss-more="' + inst.key + '">Show ' + Math.min(SS_TOP * 2, hits.length - shown) + ' more on this site</button><span class="scr-shown">Showing ' + shown + ' of ' + hits.length + '</span></div>';
        return h + '</section>';
      }
      function ssGlossWords(g) { return String(g || '').replace(/\(.*?\)/g, ' ').replace(/[“”"]/g, ' ').replace(/…/g, ' ').replace(/\s+/g, ' ').trim(); }
      function ssRefRows(refStr) {
        const r = scrParseRef(refStr); if (!r || !r.slug || r.missing || r.bookOnly) return null;
        const pb = SCR.proc[READER_INDEX[r.slug][0]] && SCR.proc[READER_INDEX[r.slug][0]].books[r.slug]; if (!pb) return null;
        const rows = pb.rows.filter((x) => x.c === r.ch && (!r.v || pb.para || (x.v >= r.v && x.v <= (r.vEnd && r.vEnd > r.v ? r.vEnd : r.v))));
        return { r, rows: rows.slice(0, pb.para ? 3 : 8), label: refStr.replace(/-/g, '–') };
      }
      async function ssRelated(inst) {
        const hits = inst.ssHits || [];
        const qn = ssToks(inst.q.replace(/["“”„*]/g, ' ')).join(' '); if (!qn) return [];
        const words = hits.filter((d) => { if (d.type !== 'word') return false; const head = ssToks(String(d.word.term).split('(')[0]).join(' '); return head === qn || head.split(' ').includes(qn) || ssToks(d.word.term).join(' ') === qn; });
        const out = [], seenGloss = new Set();
        for (const d of words.slice(0, 2)) {
          const term = String(d.word.term).split('(')[0].replace(/[“”"]/g, '').trim();
          const gloss = ssGlossWords(d.gloss);
          const refBundles = (d.refs || []).map((x) => { const r = scrParseRef(x); return r && r.slug ? READER_INDEX[r.slug][0] : null; }).filter(Boolean);
          const books = scrAvail(inst.scope, inst.section);
          const bundles = Array.from(new Set(books.map((s) => READER_INDEX[s][0]).concat(refBundles)));
          await Promise.all(bundles.map(scrLoad));
          if (gloss && ssToks(gloss).join(' ') !== qn && !seenGloss.has(ssToks(gloss).join(' '))) {
            seenGloss.add(ssToks(gloss).join(' '));
            const units = scrUnits(gloss, 'phrase'), needles = units.map(scrNeedle), vh = [];
            books.forEach((slug) => { const pb = SCR.proc[READER_INDEX[slug][0]].books[slug]; pb.rows.forEach((row) => { if (needles.every((n) => row.n.indexOf(n) !== -1)) vh.push(row); }); });
            if (vh.length) out.push({ kind: 'gloss', label: 'Verses for “' + gloss + '” (from ' + term + ')', gloss, rows: vh, units, total: vh.length });
          }
          const rr = [], labels = [], seenV = new Set(), inScope = new Set(scrAvail(inst.scope, 'all'));
          (d.refs || []).forEach((x) => { if (labels.length >= 4) return; const got = ssRefRows(x); if (got && got.rows.length && inScope.has(got.r.slug) && !labels.includes(got.label)) { const fresh = got.rows.filter((x) => !seenV.has(x.slug + ':' + x.c + ':' + x.v + ':' + x.p)); if (!fresh.length) return; fresh.forEach((x) => seenV.add(x.slug + ':' + x.c + ':' + x.v + ':' + x.p)); labels.push(got.label); rr.push({ r: got.r, label: got.label, rows: fresh }); } });
          if (rr.length) out.push({ kind: 'refs', label: 'Key verses for ' + term + ': ' + labels.join('; '), groups: rr });
        }
        return out;
      }
      function ssRelatedHtml(inst) {
        const rel = inst.ssRel || []; if (!rel.length) return '';
        let h = '';
        rel.forEach((g) => {
          h += '<section class="ss-rel" aria-label="' + scrEsc(g.label) + '"><h4 class="ss-rel-h">' + scrEsc(g.label) + '</h4>';
          if (g.kind === 'gloss') {
            const upto = Math.min(g.rows.length, inst.ssGlossShown || 5);
            h += '<p class="ss-rel-note">' + scrNum(g.total) + (g.total === 1 ? ' verse matches' : ' verses match') + ' in ' + scrEsc(inst.scope === 'all' ? 'all canons' : 'your canon (' + scrCanonName() + ')') + '.</p>';
            h += '<ol class="scr-list">' + g.rows.slice(0, upto).map((x, i) => scrItemHtml(x, g.units, i)).join('') + '</ol>';
            if (upto < g.rows.length) h += '<div class="scr-morerow"><button type="button" class="scr-btn" data-ss-glossmore="' + inst.key + '">Show ' + Math.min(20, g.rows.length - upto) + ' more</button><button type="button" class="scr-ex" data-scr-ex="' + scrEsc(g.gloss) + '">Search “' + scrEsc(g.gloss) + '” on its own</button></div>';
          } else {
            h += '<ol class="scr-list">' + g.groups.map((gr) => gr.rows.map((x) => scrItemHtml(x, [], 0)).join('')).join('') + '</ol>';
          }
          h += '</section>';
        });
        return h;
      }
      function ssDecorate(inst) {
        if (!inst.ssActive) return;
        const out = inst.out; if (!out || out.querySelector('.ss-site, .ss-h-verses')) return;
        const site = ssSiteHtml(inst), rel = inst.kind === 'kw' ? ssRelatedHtml(inst) : '';
        if (!site && !rel) return;
        out.insertAdjacentHTML('afterbegin', site);
        if (inst.kind === 'kw') {
          const html = '<h3 class="ss-h ss-h-verses">Bible verses</h3>' + rel;
          const anchor = out.querySelector('.ss-site');
          if (anchor) anchor.insertAdjacentHTML('afterend', html);
        }
        if (rel) { const msg = Array.from(out.querySelectorAll('p.scr-msg')).find((m) => /^No verses match/.test(m.textContent)); if (msg) { const btn = msg.querySelector('[data-scr-allcanons]'); msg.textContent = 'No verses contain the words “' + inst.q + '” themselves; the verses above are for this word study.'; if (btn) { msg.appendChild(document.createTextNode(' ')); msg.appendChild(btn); } } }
        const n = (inst.ssHits || []).length;
        if (n) inst.status.textContent = n + (n === 1 ? ' match' : ' matches') + ' on this site. ' + (inst.status.textContent || '');
      }
      async function ssAfter(inst, seq) {
        inst.ssActive = false; inst.ssHits = []; inst.ssRel = []; inst.ssShown = SS_TOP; inst.ssGlossShown = 5;
        if (!inst.q || !inst.kind) return;
        try {
          inst.ssHits = ssSearch(inst.q, inst.kind === 'ref' ? 'all' : inst.mode);
          if (inst.kind === 'kw') inst.ssRel = await ssRelated(inst);
          if (seq !== inst.seq) return;
          inst.ssActive = true;
          ssDecorate(inst);
        } catch (e) { /* site search is an addition: never break the Scripture search */ }
      }

      // ---- hooks into the existing search ----
      const ssPrevSubmit = scrSubmit;
      scrSubmit = async function (inst) {
        inst.ssActive = false;  // the previous search's site results must not be re-added by the renders below
        const r = await ssPrevSubmit.apply(this, arguments);
        await ssAfter(inst, inst.seq);
        return r;
      };
      const ssPrevKw = scrRenderKw;
      scrRenderKw = function (inst) { const r = ssPrevKw.apply(this, arguments); ssDecorate(inst); return r; };
      const ssPrevRef = scrRenderRef;
      scrRenderRef = function (inst) { const r = ssPrevRef.apply(this, arguments); ssDecorate(inst); return r; };
      const ssPrevIntro = scrIntroHtml;
      scrIntroHtml = function (inst) {
        return ssPrevIntro.apply(this, arguments).replace('<p class="scr-try">', '<p class="scr-try"><button type="button" class="scr-ex" data-scr-ex="Tselem">Tselem</button> ')
          .replace('<p class="scr-cover">', '<p class="scr-cover ss-cover">Also searches this studio’s own content: Key Word Studies, the Glossary, era lessons, Seminar Tutor, Go Deeper, Red Threads, and References &amp; Tools (Glossary, Maps &amp; Places, Kings &amp; Prophets, Weights, Measures &amp; Money).</p><p class="scr-cover">');
      };

      // ---- navigation: open the place and highlight it ----
      function ssBarH() { const bar = document.querySelector('.tts-tabbar'), pos = bar ? getComputedStyle(bar).position : ''; return (pos === 'sticky' || pos === 'fixed') ? bar.offsetHeight : 0; }
      function ssFlash(el) {
        if (!el) return;
        const r = el.getBoundingClientRect();
        const top = r.top + window.pageYOffset - ssBarH() - Math.max(16, Math.min(120, (window.innerHeight - ssBarH() - r.height) / 3));
        window.scrollTo({ top: Math.max(0, top), behavior: typeof ttsMotion === 'function' ? ttsMotion() : 'auto' });
        try { if (!el.hasAttribute('tabindex') && !/^(BUTTON|A|INPUT|SELECT)$/.test(el.tagName)) el.setAttribute('tabindex', '-1'); el.focus({ preventScroll: true }); } catch (e) { /* ignore */ }
        el.classList.remove('ss-flash'); void el.offsetWidth; el.classList.add('ss-flash');
        setTimeout(() => el.classList.remove('ss-flash'), 3600);
      }
      function ssFindText(root, text, sel) {
        if (!root || !text) return null;
        const want = ssNorm(text).trim(); if (!want) return null;
        const els = Array.from(root.querySelectorAll(sel || 'h2, h3, h4, h5, dt, th, li, p, span, td, div')).filter((e) => e.offsetParent !== null);
        return els.find((e) => ssNorm(e.textContent).trim() === want) || els.find((e) => ssNorm(e.textContent).indexOf(' ' + want + ' ') !== -1 && e.children.length < 6) || null;
      }
      function ssTab(tab) { state.activeTab = tab; saveState(); renderTabs(); }
      function ssGo(d) {
        const nv = d.nav; if (!nv) return;
        scrCloseModal(false);
        const later = (fn, ms) => setTimeout(fn, ms || 180);
        if (nv.kind === 'word') {
          state.selectedSeminarId = nv.eid; state.selectedTraditionIdx = 0;
          const pool = WORDS_BY_ERA[nv.eid] || [], idx = pool.findIndex((w) => w.id === nv.wid);
          wsState[nv.eid] = Math.floor(Math.max(0, idx) / WS_BATCH);
          saveState(); renderSeminarView(); ssTab('seminar');
          later(() => { const t = document.getElementById('ws-t-' + nv.wid); ssFlash(t ? t.closest('.ws-card') || t : document.getElementById('seminarContentContainer')); });
          return;
        }
        if (nv.kind === 'glossary' || nv.kind === 'ref') {
          const sec = nv.kind === 'glossary' ? 'glossaryCard' : nv.sec;
          if (nv.row) { const fb = document.querySelector(sec === 'refKings' ? '#refKings [data-ref-kf="all"]' : '#refMeasures [data-ref-mf="all"]'); if (fb && fb.getAttribute('aria-pressed') !== 'true') fb.click(); }
          refJump(sec);
          later(() => {
            const pan = document.getElementById(sec); let el = null;
            if (nv.kind === 'glossary') { el = Array.from(document.querySelectorAll('#glossaryList dt')).find((x) => x.textContent.trim() === nv.term); if (el) el = el.closest('div') || el; }
            else if (nv.row) el = nv.row;
            else if (nv.sel) el = pan ? pan.querySelectorAll(nv.sel)[nv.idx] : null;
            ssFlash(el || pan);
          }, 280);
          return;
        }
        if (nv.kind === 'era' || nv.kind === 'block' || nv.kind === 'harmony' || nv.kind === 'letters') {
          state.activeTab = 'timeline'; state.selectedEraId = nv.eid; saveState(); renderTabs(); eraNavGo(nv.eid);
          later(() => {
            const c = document.getElementById('eraDetailContainer');
            if (nv.kind === 'block') { ssFlash(document.getElementById('block-' + nv.bid) || c); return; }
            if (nv.kind === 'harmony' || nv.kind === 'letters') { const th = ssFindText(c, nv.title, 'th'); ssFlash(th ? th.closest('tr') || th : c); return; }
            ssFlash(c);
          });
          return;
        }
        if (nv.kind === 'thread') {
          state.selectedThreadId = nv.tid; ssTab('threads'); renderThreadsView();
          later(() => ssFlash(document.getElementById('threadDetailContainer')));
          return;
        }
        if (nv.kind === 'seminar' || nv.kind === 'think' || nv.kind === 'quiz' || nv.kind === 'trad') {
          state.selectedSeminarId = nv.eid; state.selectedTraditionIdx = nv.kind === 'trad' ? nv.idx : 0;
          if (nv.kind === 'quiz') {
            // show the batch that holds this question, unless the check's own progress rule keeps an earlier batch
            try { const vis = qpVis(nv.eid), k = vis.findIndex((x) => x.q.id === nv.qid); if (k >= 0) { state.quizBatch = state.quizBatch || {}; state.quizBatch[nv.eid] = Math.floor(k / QP_BATCH); } } catch (e) { /* optional */ }
          }
          saveState(); renderSeminarView(); ssTab('seminar');
          later(() => {
            const c = document.getElementById('seminarContentContainer');
            if (nv.kind === 'think') {
              const btn = c.querySelector('[data-ti="' + nv.gid + '"]');
              if (btn) { if (btn.getAttribute('aria-expanded') !== 'true') btn.click(); setTimeout(() => ssFlash(btn.closest('.ti-wrap') || btn), 60); return; }
            }
            if (nv.kind === 'trad') { const t = c.querySelector('[data-trad-idx="' + nv.idx + '"]'); ssFlash(t ? (t.parentElement.parentElement || t) : c); return; }
            if (nv.kind === 'quiz') { const q = ssFindText(c, nv.q, '.qp-q, .qp-q *'); ssFlash(q ? (q.closest('.qp-q') || q) : (c.querySelector('.qp-q') || c).parentElement); return; }
            const el = ssFindText(c, nv.title, 'h3, h4, h5, p, li, span');
            ssFlash(el ? (el.closest('li') || el) : c);
          });
          return;
        }
        if (nv.kind === 'gd') {
          ssTab('seminar');
          gd.eraId = nv.eid; gd.blockId = nv.bid; gd.branches = {};
          Object.keys((GO_DEEPER[nv.bid] && GO_DEEPER[nv.bid].levels) || {}).forEach((k) => { gd.open[k] = true; });
          renderGoDeeper();
          later(() => { const b = document.getElementById('gdBody'); if (b) b.querySelectorAll('.gd-branch-list[hidden]').forEach((x) => { const btn = b.querySelector('[aria-controls="' + x.id + '"]'); if (btn) btn.click(); }); ssFlash(document.getElementById('goDeeperSection')); });
          return;
        }
        if (nv.kind === 'page') {
          ssTab(nv.tab);
          later(() => ssFlash(ssFindText(document.getElementById(nv.viewId), nv.title, 'h2, h3, h4') || document.getElementById(nv.viewId)));
        }
      }
      document.addEventListener('click', (e) => {
        const t = e.target && e.target.closest ? e.target : null; if (!t) return;
        let b;
        if ((b = t.closest('[data-ss-go]'))) {
          const a = b.dataset.ssGo.split('|'); const d = (SS.nav[a[0]] || [])[+a[1]];
          if (d) { try { ssGo(d); } catch (err) { /* navigation is best effort */ } const live = document.getElementById('scrLive'); if (live) live.textContent = 'Opened ' + d.where + ': ' + d.title; }
          return;
        }
        if ((b = t.closest('[data-ss-more]'))) { const inst = SCR.insts.find((x) => x.key === b.dataset.ssMore); if (inst) { const before = inst.ssShown || SS_TOP; inst.ssShown = before + SS_TOP * 2; const sec = inst.out.querySelector('.ss-site'); if (sec) sec.outerHTML = ssSiteHtml(inst); const items = inst.out.querySelectorAll('.ss-item .ss-go'); if (items[before]) items[before].focus({ preventScroll: false }); } return; }
        if ((b = t.closest('[data-ss-glossmore]'))) {
          const inst = SCR.insts.find((x) => x.key === b.dataset.ssGlossmore); if (!inst) return;
          inst.ssGlossShown = (inst.ssGlossShown || 5) + 20;
          inst.out.querySelectorAll('.ss-rel, .ss-h-verses').forEach((x) => x.remove());
          const anchor = inst.out.querySelector('.ss-site'), html = '<h3 class="ss-h ss-h-verses">Bible verses</h3>' + ssRelatedHtml(inst);
          if (anchor) anchor.insertAdjacentHTML('afterend', html); else inst.out.insertAdjacentHTML('afterbegin', html);
          return;
        }
      });

      // ---- labels (minimal) ----
      (function labels() {
        const btn = document.querySelector('#scrOpenBtn span'); if (btn && btn.textContent.trim() === 'Search Scripture') btn.textContent = 'Search the Study';
        const h = document.querySelector('#scriptureSearchCard h3'); if (h && h.textContent.trim() === 'Search Scripture') h.textContent = 'Search the Study';
        const eb = document.querySelector('#scriptureSearchCard > p.text-xs'); if (eb && /Scripture Search/.test(eb.textContent)) eb.textContent = eb.textContent.replace('Scripture Search', 'Search the Study');
        const pill = document.querySelector('#fnT5Tabs [data-ref-jump="scriptureSearchCard"]'); if (pill && pill.textContent.trim() === 'Scripture Search') pill.textContent = 'Search';
        SCR.insts.forEach((inst) => {
          const f = inst.host.querySelector('[data-scr-form]'); if (f) f.setAttribute('aria-label', 'Search the study');
          const lb = inst.host.querySelector('.scr-lbl'); if (lb) lb.textContent = 'Word, phrase or reference';
          inst.input.placeholder = 'Tselem · covenant · John 3:16 · "fear not"';
          inst.out.innerHTML = scrIntroHtml(inst);
        });
      })();
      window.ttsSiteSearch = { search: (q, mode) => ssSearch(q, mode || 'all').map((d) => ({ where: d.where, title: d.title, type: d.type })), docs: () => ssBuild().map((d) => ({ where: d.where, title: d.title, type: d.type })) };
    })();
