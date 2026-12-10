"""Canon filter (STAGING ONLY). Called by tools/build_preview.py when building preview/index.html.

It does three things to the assembled staging page and never touches the live build:
  1. Adds a book id ("bk") to every tagged item that quotes or reports a non-Protestant book
     (Go Deeper, Comprehension Check, Key Word Studies, Think It Through). The book is derived
     from the item and asserted, so a new tagged item with no clear book fails the build.
  2. Injects tools/canon_ui.js (the picker, canon lists and runtime filter).
  3. Patches the render code so readings, items, quiz pools and Red Threads nodes follow the chosen canon.
Canon lists and sources: docs/CANON_FILTER.md.
"""
import json, os, re

TOOLS = os.path.dirname(os.path.abspath(__file__))

# Blocks in the reading plan that hold a non-Protestant book (block id -> book id). History blocks are not listed.
BLOCK_BOOK = {'e1-2': '1en', 'e1-3': '2en', 'eb-3': '1en', 'e7-5': '3en', 'eb-5': '1mac', 'eb-6': '2mac', 'eb-7': 'wis'}
# Red Threads nodes that report a non-Protestant book (node ref -> book id).
THREAD_BOOK = {'Maccabees & 1 Enoch': '1en', '1 Enoch (300 BCE–1st c. CE)': '1en', '3 Enoch (5th–6th c. CE)': '3en'}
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

def _gd(gd):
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
    for eid, qs in q.items():
        for i, x in enumerate(qs): _tag_item(x, ('quiz', eid, x['id']))

def _words(w):
    for eid, ws in w.items():
        for x in ws:
            assert not x.get('tag'), x.get('id')
            for j, l in enumerate(x.get('lines', [])): _tag_item(l, ('words', eid, x.get('id'), j))

def apply(s):
    def rep(old, new, count=1):
        nonlocal s
        assert s.count(old) == count, (old[:90], s.count(old))
        s = s.replace(old, new)
    STATS.clear(); SEEN_PASSING.clear()
    s = _swap_json(s, 'GO_DEEPER', _gd, indent=1)
    s = _swap_json(s, 'THINK_IT', _think)
    s = _swap_json(s, 'THINK_OTHER', _think)
    s = _swap_json(s, 'QUIZ_BY_ERA', _quiz)
    s = _swap_json(s, 'WORDS_BY_ERA', _words)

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
    .canon-pick select.canon-select { width: 100%; max-width: 100%; border: 1px solid #d6d3d1; border-radius: 0.5rem; background: #fff; padding: 0.4rem 0.5rem; font-size: 0.875rem; color: #292524; }
    .canon-pick-plan { margin-top: 0.5rem; font-size: 0.75rem; color: #57534e; }
    .canon-pick-plan select.canon-select-sm { padding: 0.2rem 0.35rem; font-size: 0.75rem; }
    .canon-pick-plan .canon-status { margin-top: 0.25rem; line-height: 1.5; }
  </style>
</head>''')

    # --- picker: Start Here (static) and beside the Canon Key (rendered per era)
    rep('          <button type="button" data-goto-tab="timeline" class="guide-jump-btn mt-3 rounded-lg bg-stone-900 px-3.5 py-2 text-xs font-semibold text-white transition hover:bg-stone-800">Begin with Era 1 →</button>\n        </div>\n      </div>\n',
        '          <button type="button" data-goto-tab="timeline" class="guide-jump-btn mt-3 rounded-lg bg-stone-900 px-3.5 py-2 text-xs font-semibold text-white transition hover:bg-stone-800">Begin with Era 1 →</button>\n        </div>\n        <div id="canonPickStartWrap" class="canon-pick mt-4 rounded-xl border border-stone-200 bg-stone-50/70 p-4"></div>\n      </div>\n')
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
    return s
