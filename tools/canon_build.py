"""Canon filter (STAGING ONLY). Called by tools/build_preview.py when building preview/index.html.

It does three things to the assembled staging page and never touches the live build:
  1. Adds a book id ("bk") to every tagged item that quotes or reports a non-Protestant book
     (Go Deeper, Comprehension Check, Key Word Studies, Think It Through). The book is derived
     from the item and asserted, so a new tagged item with no clear book fails the build.
  2. Injects tools/canon_ui.js (the picker, canon lists and runtime filter).
  3. Patches the render code so readings, items, quiz pools and Red Threads nodes follow the chosen canon.
Canon lists and sources: docs/CANON_FILTER.md.
"""
import json, os, re, sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
WS_GROUPS_JS = r'''    const WS_GROUP_LABELS = { says: 'The text says', tn: 'Translation notes' };
    const wsGroupOpen = {};
    function wsGroupsHtml(w, eid) {
      const groups = [];
      w.lines.filter(canonItem).forEach((l) => {
        const key = WS_GROUP_LABELS[l.t] ? l.t : null;
        if (!groups.length || groups[groups.length - 1].key !== key) groups.push({ key, lines: [] });
        groups[groups.length - 1].lines.push(l);
      });
      return groups.map((g, gi) => {
        const list = `<ul class="gd-list">${g.lines.map((l) => gdItemHtml(l.t === 'tn' ? Object.assign({}, l, { compare: w.compare }) : l, wsEraLabel(eid) + ' · Word study')).join('')}</ul>`;
        if (!g.key) return list;
        const id = `ws-g-${eid}-${w.id}-${gi}`;
        const open = !!wsGroupOpen[id];
        const n = g.lines.length;
        return `
          <div class="ws-group">
            <button type="button" class="ws-group-btn" data-ws-group="${id}" aria-expanded="${open}" aria-controls="${id}">
              <span aria-hidden="true">${open ? '−' : '+'}</span> ${WS_GROUP_LABELS[g.key]} <span class="ws-group-n">(${n})</span>
            </button>
            <div id="${id}" class="ws-group-body" ${open ? '' : 'hidden'}>${list}</div>
          </div>`;
      }).join('');
    }
    document.addEventListener('click', (e) => {
      const btn = e.target.closest && e.target.closest('.ws-group-btn');
      if (!btn) return;
      const id = btn.dataset.wsGroup;
      wsGroupOpen[id] = !wsGroupOpen[id];
      btn.setAttribute('aria-expanded', String(wsGroupOpen[id]));
      btn.querySelector('span[aria-hidden="true"]').textContent = wsGroupOpen[id] ? '−' : '+';
      const body = document.getElementById(id);
      if (body) body.toggleAttribute('hidden', !wsGroupOpen[id]);
    });
'''

# Blocks in the reading plan that hold a non-Protestant book (block id -> book id). History blocks are not listed.
PACING_JS = r"""    // Pacing guide summary (staging only). Protestant keeps today's wording; the other settings say which books beyond the 66
    // are counted. "Optional" Bridge readings (eb-5, eb-6, eb-7) are counted in the pacing guide but not in progress.
    function canonPacingSummary(totalCh) {
      const shown = (id) => ERAS.some((e) => e.blocks.some((b) => b.id === id));
      const list = (a) => a.length <= 1 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
      const rates = `1-year plan ≈ ${(totalCh / 365).toFixed(1)} chapters a day; 6-month plan ≈ ${(totalCh / 182).toFixed(1)} chapters a day.`;
      let txt;
      if (CANON === 'protestant') {
        txt = `${totalCh} chapters in the 66-book plan (each psalm counts as one). ${rates} 1–3 Enoch and the optional bridge readings are extra.`;
      } else {
        const counted = [];
        if (shown('e1-2')) counted.push('1 Enoch (e1-2)');
        if (shown('e1-3')) counted.push('2 Enoch');
        if (shown('e7-5')) counted.push('3 Enoch');
        [['eb-5', '1 Maccabees'], ['eb-6', '2 Maccabees'], ['eb-7', 'Wisdom of Solomon']].forEach(([id, n]) => { if (shown(id)) counted.push(n); });
        const missing = ['1 Enoch', '2 Enoch', '3 Enoch', '1 Maccabees', '2 Maccabees', 'Wisdom of Solomon'].filter((n) => !counted.some((c) => c.startsWith(n)));
        txt = `${totalCh} chapters in this setting (each psalm counts as one): the 66-book plan`;
        txt += counted.length ? ` plus ${list(counted.map((c) => c.replace(' (e1-2)', '')))}` : '';
        const opt = [['eb-5', 'eb-6', 'eb-7'].filter(shown).length];
        if (opt[0]) txt += ` (the optional Bridge reading${opt[0] > 1 ? 's are' : ' is'} counted here but not in progress)`;
        txt += `. ${rates}`;
        if (missing.length) txt += ` ${list(missing)} ${missing.length > 1 ? 'are' : 'is'} not shown in this setting.`;
      }
      return txt;
    }
"""
BLOCK_BOOK = {'e1-2': '1en', 'e1-3': '2en', 'eb-3': '1en', 'e7-5': '3en', 'eb-5': '1mac', 'eb-6': '2mac', 'eb-7': 'wis', 'eb-3a': 'dss'}
# eb-3a (Dead Sea Scrolls history) is mapped to 'dss', a book id in no canon list, so it shows and counts only under Show everything (2026-12-22).
# (The old combined node 'Maccabees & 1 Enoch' is split by apply(): 'Maccabees' is history and always shown; '1 Enoch' is filtered.)
# Red Threads nodes that report a non-Protestant book (node ref -> book id).
THREAD_BOOK = {'1 Enoch': '1en', '1 Enoch (300 BCE–1st c. CE)': '1en', '3 Enoch (5th–6th c. CE)': '3en'}
# Tagged items that only mention a book in passing (a tradition's statement about it, no quotation): left visible.
PASSING = {('think', 'era-5-t0', 'traditions', 1)}
# Think It Through guides whose question rests on a non-Protestant book: the whole guide follows that book.
GUIDE_BOOK = {'era-bridge-t0': '1mac'}

def _book_of(blob, tag):
    """Book named by a tagged item. blob = its JSON text (text, refs, source)."""
    found = []
    if re.search(r'3 ?Enoch|3enoch|Hebrew Book of Enoch|Metatron|Odeberg', blob): found.append('3en')
    if re.search(r'2 ?Enoch', blob): found.append('2en')
    if not found and 'Enoch' in blob: found.append('1en')
    if re.search(r'1 Maccabees', blob): found.append('1mac')
    if re.search(r'2 Maccabees', blob): found.append('2mac')
    if re.search(r'\bWisdom \d', blob): found.append('wis')
    return found

def _tag_item(it, where, block=None):
    if not it.get('tag'):
        return
    if where in PASSING:
        SEEN_PASSING.add(where)
        return
    blob = json.dumps(it, ensure_ascii=False)
    if block in BLOCK_BOOK:
        bk = BLOCK_BOOK[block]
        # an item inside a book's block must not name a different non-Protestant book (2/3 Enoch items may say "Enoch")
        others = set(_book_of(blob, it['tag'])) - {bk} - ({'1en'} if bk in ('2en', '3en') else set())
        assert not others, (where, others)
    else:
        found = _book_of(blob, it['tag'])
        assert len(set(found)) == 1, ('tagged item names no single book', where, found, blob[:200])
        bk = found[0]
    it['bk'] = bk
    STATS.setdefault(where[0], {}).setdefault(bk, 0)
    STATS[where[0]][bk] += 1

STATS = {}
SEEN_PASSING = set()

def _swap_json(s, name, fn, indent=None):
    key = '    const ' + name + ' = '
    assert s.count(key) == 1, name
    a = s.index(key) + len(key)
    obj, end = json.JSONDecoder().raw_decode(s, a)
    assert json.dumps(obj, ensure_ascii=False, indent=indent) == s[a:end], name + ' round-trip'
    fn(obj)
    return s[:a] + json.dumps(obj, ensure_ascii=False, indent=indent) + s[end:]

def _split_eb3(gd):
    """eb-3 'Second Temple Literature (1 Enoch, Dead Sea Scrolls)' becomes eb-3a (Dead Sea Scrolls history, extra-canonical, shown only under Show everything)
    and eb-3 (1 Enoch reading, filtered). Items are moved, not reworded."""
    b = gd['eb-3']; lv = b['levels']
    obs, und = lv['observe']['items'], lv['understand']['items']
    assert len(obs) == 4 and len(und) == 4, (len(obs), len(und))
    assert [bool(i.get('tag')) for i in obs] == [False, False, False, True], 'eb-3 observe items changed'
    assert [bool(i.get('tag')) for i in und] == [True, True, False, False], 'eb-3 understand items changed'
    assert obs[0]['text'].startswith('In 1947 Bedouin') and obs[2]['text'].startswith('Among the scrolls') and und[3]['text'].startswith('Historical background (views differ)')
    assert 'Enoch' not in json.dumps(obs[:3] + und[3:], ensure_ascii=False), 'a Dead Sea Scrolls item mentions Enoch'
    new = {'ref': 'Dead Sea Scrolls (Second Temple Literature)', 'notice': None, 'levels': {
        'observe': {'items': obs[:3], 'deeper': [], 'threads': []},
        'understand': {'items': und[3:], 'deeper': [], 'threads': []}}}
    lv['observe']['items'] = obs[3:]; lv['understand']['items'] = und[:3]
    b['ref'] = '1 Enoch (Second Temple Literature)'
    pairs = list(gd.items()); gd.clear()
    for k, v in pairs:
        if k == 'eb-3': gd['eb-3a'] = new
        gd[k] = v

def _gd(gd):
    _split_eb3(gd)
    for bid, b in gd.items():
        for lk, L in b['levels'].items():
            for j, it in enumerate(L['items']): _tag_item(it, ('gd', bid, lk, j), bid)
            for k, d in enumerate(L.get('deeper') or []):
                for j, it in enumerate(d['items']): _tag_item(it, ('gd', bid, lk, 'd%d' % k, j), bid)

def _think(arr_or_dict):
    guides = arr_or_dict if isinstance(arr_or_dict, list) else [g for gs in arr_or_dict.values() for g in gs]
    for g in guides:
        if g['id'] in GUIDE_BOOK:
            g['bk'] = GUIDE_BOOK[g['id']]
            STATS.setdefault('think-guide', {}).setdefault(g['bk'], 0); STATS['think-guide'][g['bk']] += 1
        for p, items in g['parts'].items():
            for j, it in enumerate(items): _tag_item(it, ('think', g['id'], p, j))

def _quiz(q):
    # ebq05 asks only what Jude 14-15 says; it was labelled 'Extra-canonical (1 Enoch)'. Relabel as a Jude question, untagged, shown in every setting.
    x = [i for i in q['era-bridge'] if i['id'] == 'ebq05'][0]
    assert x['q'].startswith('Extra-canonical (1 Enoch): Jude 14–15 quotes a prophecy of Enoch.') and x.get('tag') == 'extra-canonical'
    assert 'Enoch 1' not in x['q'] and 'Jude does not name the book' in x['expl']
    x['q'] = x['q'][len('Extra-canonical (1 Enoch): '):]
    del x['tag']
    for eid, qs in q.items():
        for i, x in enumerate(qs): _tag_item(x, ('quiz', eid, x['id']))

def _words(w):
    for eid, ws in w.items():
        for x in ws:
            assert not x.get('tag'), x.get('id')
            for j, l in enumerate(x.get('lines', [])): _tag_item(l, ('words', eid, x.get('id'), j))

def _think_other(t):
    sys.path.insert(0, TOOLS)
    import canon_content
    new = canon_content.page_guides()
    assert [g['id'] for g in new] == ['era-bridge-t1'] and 'era-bridge-t1' not in [g['id'] for g in t['era-bridge']]
    t['era-bridge'].extend(new)
    _think(t)

def apply(s):
    def rep(old, new, count=1):
        nonlocal s
        assert s.count(old) == count, (old[:90], s.count(old))
        s = s.replace(old, new)
    STATS.clear(); SEEN_PASSING.clear()
    s = _swap_json(s, 'GO_DEEPER', _gd, indent=1)
    s = _swap_json(s, 'THINK_IT', _think)
    s = _swap_json(s, 'THINK_OTHER', _think_other)
    s = _swap_json(s, 'QUIZ_BY_ERA', _quiz)
    s = _swap_json(s, 'WORDS_BY_ERA', _words)

    # eb-3 split in the reading plan; the old block's note stays with the 1 Enoch block; the Dead Sea Scrolls block reuses the existing Red Threads wording
    rep('          { id: "eb-3", ref: "Second Temple Literature (1 Enoch, Dead Sea Scrolls)", canon: "extra-canonical", ch: 0, ',
        '          { id: "eb-3a", ref: "Dead Sea Scrolls (Second Temple Literature)", canon: "extra-canonical", ch: 0, note: "Jewish communities debate covenant faithfulness under Greek and Roman rule, awaiting the promised renewal" },\n'
        '          { id: "eb-3", ref: "1 Enoch (Second Temple Literature)", canon: "extra-canonical", ch: 0, ')
    # Red Threads: the combined node becomes a history node (always shown) and a 1 Enoch node (filtered); the sentence is divided, not rewritten
    rep("          { era: '400-Yr Bridge', ref: 'Maccabees & 1 Enoch', detail: 'Under Greek and Roman domination, Jews debate whether the Messiah will be a warrior king, priest, or heavenly Son of Man.' },",
        "          { era: '400-Yr Bridge', ref: 'Maccabees', detail: 'Under Greek and Roman domination, Jews debate whether the Messiah will be a warrior king or priest.' },\n"
        "          { era: '400-Yr Bridge', ref: '1 Enoch', detail: 'Under Greek and Roman domination, Jews debate whether the Messiah will be a heavenly Son of Man.' },")
    # Canon Key: show only the badges that apply to the chosen setting
    rep('                <span class="inline-flex items-center gap-1 rounded border border-fuchsia-300 bg-fuchsia-100 px-1.5 py-0.5 font-medium text-fuchsia-900">Extra-Canonical (1–3 Enoch)</span>\n'
        '                <span class="inline-flex items-center gap-1 rounded border border-orange-300 bg-orange-100 px-1.5 py-0.5 font-medium text-orange-900">Deuterocanonical</span>\n',
        '                ${canonKeyShow(\'extra-canonical\') ? `<span class="inline-flex items-center gap-1 rounded border border-fuchsia-300 bg-fuchsia-100 px-1.5 py-0.5 font-medium text-fuchsia-900">Extra-Canonical (1–3 Enoch)</span>` : \'\'}\n'
        '                ${canonKeyShow(\'deuterocanonical\') ? `<span class="inline-flex items-center gap-1 rounded border border-orange-300 bg-orange-100 px-1.5 py-0.5 font-medium text-orange-900">Deuterocanonical</span>` : \'\'}\n')

    assert SEEN_PASSING == PASSING, ('passing-mention list is stale', PASSING - SEEN_PASSING)
    assert all(g in s for g in GUIDE_BOOK), 'GUIDE_BOOK id missing'
    # every tagged reading block and every Enoch thread node must be mapped to a book
    for bid, canon in re.findall(r'\{ id: "([^"]+)", ref: "[^"]*", canon: "(extra-canonical|deuterocanonical)"', s):
        assert bid in BLOCK_BOOK, ('unmapped tagged block', bid)
    assert set(BLOCK_BOOK) <= set(re.findall(r'\{ id: "([^"]+)", ref: ', s))
    for ref in re.findall(r"ref: '([^']*Enoch[^']*)'", s):
        assert ref in THREAD_BOOK, ('unmapped Enoch thread node', ref)
    for ref in THREAD_BOOK:
        assert s.count("ref: '" + ref + "'") == 1, ref

    cfg = ('    const CANON_BLOCK_BOOK = ' + json.dumps(BLOCK_BOOK) + ';\n'
           '    const CANON_THREAD_BOOK = ' + json.dumps(THREAD_BOOK, ensure_ascii=False) + ';\n')
    js = open(os.path.join(TOOLS, 'canon_ui.js'), encoding='utf-8').read()
    # runtime goes right before the first render
    rep('    renderAll();\n    initPromptBuilder();\n    initGoDeeper();\n  </script>',
        cfg + js + '\n    canonApply();\n    renderAll();\n    initPromptBuilder();\n    initGoDeeper();\n    canonInit();\n  </script>')
    rep('</head>', '''  <style>
    /* "Your canon" panels: indigo, a colour the site already uses for tinted panels and not one of the canon badge colours
       (emerald Protestant, fuchsia Extra-Canonical, orange Deuterocanonical, purple 400-Yr Context). */
    .canon-pick { background: #eef2ff; border: 1px solid #c7d2fe; border-left: 4px solid #4f46e5; border-radius: 0.75rem; color: #1c1917; }
    #canonPickStartWrap { padding: 1rem 1rem 1rem 1.1rem; }
    .canon-pick-plan { margin-top: 0.625rem; padding: 0.625rem 0.75rem 0.625rem 0.8rem; font-size: 0.75rem; color: #44403c; }
    .canon-pick .canon-label { font-weight: 700; color: #312e81; letter-spacing: 0.01em; }
    #canonPickStartWrap .canon-label { font-size: 1rem; }
    .canon-pick select.canon-select { width: 100%; max-width: 100%; border: 2px solid #4f46e5; border-radius: 0.5rem; background-color: #fff; padding: 0.4rem 2rem 0.4rem 0.6rem; font-size: 0.875rem; font-weight: 700; color: #1e1b4b; appearance: none; -webkit-appearance: none; background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20' fill='%234338ca'%3E%3Cpath d='M5.3 7.3a1 1 0 0 1 1.4 0L10 10.6l3.3-3.3a1 1 0 1 1 1.4 1.4l-4 4a1 1 0 0 1-1.4 0l-4-4a1 1 0 0 1 0-1.4z'/%3E%3C/svg%3E"); background-repeat: no-repeat; background-position: right 0.55rem center; background-size: 1.1rem; }
    .canon-pick-plan select.canon-select-sm { padding: 0.3rem 1.9rem 0.3rem 0.5rem; font-size: 0.8125rem; margin-top: 0.25rem; }
    .canon-pick select.canon-select:focus-visible { outline: 3px solid #4338ca; outline-offset: 2px; }
    .canon-pick-plan .canon-status { margin-top: 0.35rem; line-height: 1.5; }
    .canon-pick .canon-status { color: #44403c; }
    /* Key Word Studies: "The text says" / "Translation notes" groups look like the Go Deeper branch buttons but use their own
       classes, so Go Deeper's branch handlers and the Go Deeper toggle test do not pick them up. */
    .ws-group { margin-top: 10px; }
    .ws-group-btn { border: 1px solid #d6d3d1; background: #fafaf9; border-radius: 8px; padding: 8px 12px; font-size: 13px; font-weight: 600; color: #292524; cursor: pointer; min-height: 40px; text-align: left; }
    .ws-group-btn:hover { background: #f5f5f4; }
    .ws-group-n { font-weight: 500; color: #57534e; }
  </style>
</head>''')

    # --- picker: Start Here (static) and beside the Canon Key (rendered per era)
    rep('          <button type="button" data-goto-tab="timeline" class="guide-jump-btn mt-3 rounded-lg bg-stone-900 px-3.5 py-2 text-xs font-semibold text-white transition hover:bg-stone-800">Begin with Era 1 →</button>\n        </div>\n      </div>\n',
        '        </div>\n        <div id="canonPickStartWrap" class="canon-pick mt-4"></div>\n        <div class="canon-begin mt-4">\n          <p class="canon-begin-cue text-sm font-semibold text-stone-800">Choose your canon, then begin.</p>\n          <button type="button" data-goto-tab="timeline" class="guide-jump-btn mt-3 rounded-lg bg-stone-900 px-3.5 py-2 text-xs font-semibold text-white transition hover:bg-stone-800">Begin with Era 1 →</button>\n        </div>\n      </div>\n')
    rep('                <span class="inline-flex items-center gap-1 rounded border border-purple-300 bg-purple-100 px-1.5 py-0.5 font-medium text-purple-900">400-Yr Context</span>\n              </div>\n',
        '                <span class="inline-flex items-center gap-1 rounded border border-purple-300 bg-purple-100 px-1.5 py-0.5 font-medium text-purple-900">400-Yr Context</span>\n              </div>\n              ${canonPickerHtml(\'plan\')}\n')

    # --- reading plan: the "Reading now" badge skips blocks hidden by the canon
    rep("      const reading = ALL_BLOCKS.find(({ block }) => state.blockStatuses[block.id] === 'reading');",
        "      const reading = ALL_BLOCKS.find(({ block }) => state.blockStatuses[block.id] === 'reading' && canonHas(CANON_BLOCK_BOOK[block.id]));")
    # Enoch thread styling still applies to visible nodes; node lists are filtered in canonApply()

    # --- Go Deeper: items carry data-bk; branches with nothing visible are dropped
    rep('        <li class="gd-item">\n          <div class="gd-item-head">',
        '        <li class="gd-item"${it.bk ? ` data-bk="${it.bk}"` : \'\'}>\n          <div class="gd-item-head">')
    rep('        const branches = (L.deeper || []).map((br, bi) => {\n',
        '        const branches = (L.deeper || []).map((br, bi) => {\n          if (!br.items.some(canonItem)) return \'\';\n')
    rep('${br.items.map((it) => gdItemHtml(it, block.ref)).join(\'\')}', '${br.items.filter(canonItem).map((it) => gdItemHtml(it, block.ref)).join(\'\')}')
    rep('<ul class="gd-list">${L.items.map((it) => gdItemHtml(it, block.ref)).join(\'\')}</ul>',
        '<ul class="gd-list">${L.items.filter(canonItem).map((it) => gdItemHtml(it, block.ref)).join(\'\')}</ul>')

    # --- Think It Through
    rep('        const items = (g.parts[p.key] || []);', '        const items = (g.parts[p.key] || []).filter(canonItem);')
    rep('      const guides = THINK_BY_ERA[mod.id];\n      if (!guides || !guides.length) {',
        '      const guidesAll = THINK_BY_ERA[mod.id];\n      const guides = guidesAll ? guidesAll.filter(canonItem) : guidesAll;\n'
        '      if (guidesAll && guidesAll.length && !guides.length) return canonGuideHiddenHtml(guidesAll);\n'
        '      if (!guides || !guides.length) {')

    # --- Comprehension Check: only questions from the chosen canon; saved answers keep their original keys
    rep('    const qpPool = (eid) => QUIZ_BY_ERA[eid] || [];',
        '    const qpPool = (eid) => QUIZ_BY_ERA[eid] || [];\n    const qpVis = (eid) => qpPool(eid).map((q, i) => ({ q, i })).filter((x) => canonHas(x.q.bk));')
    rep('      qpPool(eid).forEach((q, i) => {\n        const a = state.quizAnswers[QP_KEY(i, eid)];\n        if (Number.isInteger(a)) { answered++; maxIdx = i; if (a === q.ok) correct++; }',
        '      qpVis(eid).forEach(({ q, i }, k) => {\n        const a = state.quizAnswers[QP_KEY(i, eid)];\n        if (Number.isInteger(a)) { answered++; maxIdx = k; if (a === q.ok) correct++; }')
    rep('Math.ceil(qpPool(eid).length / QP_BATCH) - 1)', 'Math.max(0, Math.ceil(qpVis(eid).length / QP_BATCH) - 1))')
    rep('    function qpQuestionHtml(q, i, eid) {', '    function qpQuestionHtml(q, i, eid, n) {')
    rep('tabindex="-1">${i + 1}. ${gdEsc(q.q)}</p>', 'tabindex="-1">${(n === undefined ? i : n) + 1}. ${gdEsc(q.q)}</p>')
    rep('      const pool = qpPool(eid);\n      const N = pool.length;', '      const vis = qpVis(eid);\n      const pool = vis.map((x) => x.q);\n      const N = pool.length;')
    rep('      const shown = pool.slice(start, start + QP_BATCH);\n      const batchDone = shown.every((q, k) => Number.isInteger(state.quizAnswers[QP_KEY(start + k, eid)]));',
        '      const shownV = vis.slice(start, start + QP_BATCH);\n      const shown = shownV.map((x) => x.q);\n      const batchDone = shownV.every((x) => Number.isInteger(state.quizAnswers[QP_KEY(x.i, eid)]));')
    rep("        ${shown.map((q, k) => qpQuestionHtml(q, start + k, eid)).join('')}",
        "        ${shownV.map((x, k) => qpQuestionHtml(x.q, x.i, eid, start + k)).join('')}")
    rep("s0 + 2 <= pool.length ? 's' : ''} ${s0 + 1}${s0 + 2 <= pool.length ?", "s0 + 2 <= qpVis(eid).length ? 's' : ''} ${s0 + 1}${s0 + 2 <= qpVis(eid).length ?")
    rep('        pool.forEach((q, i) => { delete state.quizAnswers[QP_KEY(i, eid)]; });',
        '        qpVis(eid).forEach(({ i }) => { delete state.quizAnswers[QP_KEY(i, eid)]; });')

    # --- Key Word Studies: lines quoting a non-selected book are hidden
    rep('      const items = w.lines.map((l) =>', '      const items = w.lines.filter(canonItem).map((l) =>')

    # Key Word Studies (staging only): the "The text says" and "Translation notes" groups start collapsed, with an accessible
    # expand button in the style of the Go Deeper "+ Go deeper" branch buttons. Lines stay in the HTML; only their group is hidden.
    rep("      const items = w.lines.filter(canonItem).map((l) => gdItemHtml(l.t === 'tn' ? Object.assign({}, l, { compare: w.compare }) : l, where)).join('');",
        "      const items = wsGroupsHtml(w, eid);")
    rep("    function wsLangNames(pool) {", WS_GROUPS_JS + "    function wsLangNames(pool) {")


    # --- Pacing guide follows the canon (staging only, John approved). Chapter counts for the canon-filtered blocks; sources in docs/CANON_FILTER.md.
    # eb-3 (Bridge, "1 Enoch (Second Temple Literature)") names no reading range and e1-2 already assigns all of 1 Enoch (1–108),
    # so eb-3 stays at 0 so that 1 Enoch is not counted twice.
    for bid, old, new in [
        ('e1-2', '{ id: "e1-2", ref: "1 Enoch 1–108", canon: "extra-canonical", ch: 0,', '{ id: "e1-2", ref: "1 Enoch 1–108", canon: "extra-canonical", ch: 108,'),
        ('e1-3', '{ id: "e1-3", ref: "2 Enoch", canon: "extra-canonical", ch: 0,', '{ id: "e1-3", ref: "2 Enoch", canon: "extra-canonical", ch: 73,'),
        ('e7-5', '{ id: "e7-5", ref: "3 Enoch", canon: "extra-canonical", ch: 0,', '{ id: "e7-5", ref: "3 Enoch", canon: "extra-canonical", ch: 48,'),
        ('eb-5', 'canon: "deuterocanonical", optional: true, ch: 0, q: "1 Maccabees 1-16"', 'canon: "deuterocanonical", optional: true, ch: 16, q: "1 Maccabees 1-16"'),
        ('eb-6', 'canon: "deuterocanonical", optional: true, ch: 0, q: "2 Maccabees 1-15"', 'canon: "deuterocanonical", optional: true, ch: 15, q: "2 Maccabees 1-15"'),
        ('eb-7', 'canon: "deuterocanonical", optional: true, ch: 0, q: "Wisdom 1-19"', 'canon: "deuterocanonical", optional: true, ch: 19, q: "Wisdom 1-19"'),
    ]:
        rep(old, new)

    # Pacing totals: every visible block, including the optional Bridge readings (eb-5, eb-6, eb-7). Progress tracking still
    # uses TRACKED_BLOCKS, which leaves the optional blocks out.
    rep("""      const totalCh = TRACKED_BLOCKS.reduce((s, x) => s + (x.block.ch || 0), 0);""",
        """      const totalCh = ERAS.reduce((s, e) => s + e.blocks.reduce((t, b) => t + (b.ch || 0), 0), 0);""")
    rep("""        const ch = era.blocks.filter((b) => !b.optional).reduce((s, b) => s + (b.ch || 0), 0);""",
        """        const ch = era.blocks.reduce((s, b) => s + (b.ch || 0), 0);""")
    rep("""        `${totalCh} chapters in the 66-book plan (each psalm counts as one). 1-year plan ≈ ${(totalCh / 365).toFixed(1)} chapters a day; 6-month plan ≈ ${(totalCh / 182).toFixed(1)} chapters a day. 1–3 Enoch and the optional bridge readings are extra.`;""",
        """        canonPacingSummary(totalCh);""")
    rep("""    function renderStartView() {""", PACING_JS + """    function renderStartView() {""")
    return s
