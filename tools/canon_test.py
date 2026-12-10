# Canon filter test (STAGING). Usage: python3 tools/canon_test.py http://localhost:8821/preview/
# For every canon setting, on desktop and mobile: picks the canon in Start Here, then walks the reading plan,
# every Go Deeper block (all levels and branches open), every Think It Through guide, every Comprehension Check
# batch, every Key Word Studies batch and every Red Threads thread, and checks that nothing from a book outside
# the chosen canon is shown. It also checks that the choice survives a reload, that both pickers agree, and
# that saved progress for hidden readings is kept.
import asyncio, json, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
MODES = ['protestant', 'catholic', 'orthodox', 'ethiopian', 'all']
ALLOWED = {'protestant': set(), 'catholic': {'1mac', '2mac', 'wis'}, 'orthodox': {'1mac', '2mac', 'wis'},
           'ethiopian': {'1en', 'wis'}, 'all': {'1en', '2en', '3en', '1mac', '2mac', 'wis'}}
VIEWPORTS = {'desktop': {'width': 1280, 'height': 900}, 'mobile': {'width': 390, 'height': 844}}

WALK = r"""async () => {
  const out = {blocks: [], gd: {items: 0, bk: {}, deutero: 0, extra: 0, notices: 0}, think: {guides: 0, items: 0, bk: {}, hiddenMsg: 0},
               quiz: {total: 0, tagged: 0, bk: {}, perEra: {}}, words: {cards: 0, lines: 0, bk: {}}, threads: {nodes: 0, texts: [], countsOk: true},
               timelineBadges: {extra: 0, deutero: 0}, legend: [], quizTexts: [], bridgeSeminar: '', tracked: TRACKED_BLOCKS.length, prompt: [], progress: ''};
  const add = (o, k) => { o[k] = (o[k] || 0) + 1; };
  // reading plan, era by era
  for (const era of ERAS) {
    state.selectedEraId = era.id; renderEraDetail();
    const det = document.getElementById('view-timeline');
    det.querySelectorAll('.status-btn[data-status="completed"]').forEach((b) => out.blocks.push(b.dataset.blockId));
    const txt = det.innerText;
    // block canon badges in the era detail (the Canon Key legend itself is excluded)
    const key = det.innerText.match(/Canon Key:[\s\S]*?400-Yr Context/);
    if (key) out.legend.push(key[0]);
    const body = key ? txt.replace(key[0], '') : txt;
    out.timelineBadges.extra += (body.match(/Extra-Canonical/g) || []).length;
    out.timelineBadges.deutero += (body.match(/Deuterocanonical/g) || []).length;
  }
  out.progress = document.getElementById('progressStatsText').textContent;
  // prompt builder blocks for every era
  const pe = document.getElementById('promptEraSelect'), pb = document.getElementById('promptBlockSelect');
  if (pe && pb) for (const o of [...pe.options]) { pe.value = o.value; pe.dispatchEvent(new Event('change')); out.prompt.push(...[...pb.options].map((x) => x.value)); }
  // Go Deeper: every era and block, everything open
  const es = document.getElementById('gdEraSelect');
  for (const eo of [...es.options].map((o) => o.value)) {
    es.value = eo; es.dispatchEvent(new Event('change'));
    const bs = document.getElementById('gdBlockSelect');
    for (const bo of [...bs.options].map((o) => o.value)) {
      bs.value = bo; bs.dispatchEvent(new Event('change'));
      document.getElementById('gdExpandAll').click();
      document.querySelectorAll('#gdBody .gd-branch-btn').forEach((b) => { if (b.getAttribute('aria-expanded') !== 'true') b.click(); });
      const body = document.getElementById('gdBody');
      body.querySelectorAll('.gd-item').forEach((li) => { out.gd.items++; if (li.dataset.bk) add(out.gd.bk, li.dataset.bk); });
      out.gd.deutero += body.querySelectorAll('.gd-item .gd-b-deutero').length;
      out.gd.extra += body.querySelectorAll('.gd-item .gd-b-extra').length;
      out.gd.notices += body.querySelectorAll('.gd-notice').length;
    }
  }
  // Seminar: guides, quiz batches, word batches
  for (const eid of Object.keys(SEMINAR_MODULES)) {
    state.selectedSeminarId = eid; renderSeminarView();
    const v = document.getElementById('view-seminar');
    v.querySelectorAll('.ti-btn').forEach((b) => { if (b.getAttribute('aria-expanded') !== 'true') b.click(); });
    if (eid === 'era-bridge') out.bridgeSeminar = v.innerText;
    out.think.guides += v.querySelectorAll('.ti-btn').length;
    out.think.hiddenMsg += v.querySelectorAll('.canon-guide-hidden').length;
    v.querySelectorAll('.ti-panel .gd-item, [id^="ti-"] .gd-item').forEach((li) => { out.think.items++; if (li.dataset.bk) add(out.think.bk, li.dataset.bk); });
    if (QUIZ_BY_ERA[eid]) {
      const N = qpVis(eid).length; out.quiz.perEra[eid] = N; out.quiz.total += N;
      const prog = (v.querySelector('#qpProgress') || {}).textContent || '';
      if (!prog.includes(`of ${N} answered`)) out.quiz.badProgress = (out.quiz.badProgress || []).concat([eid + ':' + prog]);
      for (let b = 0; b * 2 < N; b++) {
        state.quizBatch[eid] = b; renderSeminarView();
        document.querySelectorAll('#view-seminar .qp-legend').forEach((p) => {
          const t = p.textContent; out.quizTexts.push(t);
          if (/Deuterocanonical|Extra-canonical/.test(t)) out.quiz.tagged++;
          const q = qpPool(eid).find((x) => t.endsWith(x.q));
          if (q && q.bk) add(out.quiz.bk, q.bk);
        });
      }
      state.quizBatch[eid] = 0;
    }
    if (WORDS_BY_ERA[eid]) {
      const n = WORDS_BY_ERA[eid].length;
      for (let b = 0; b * 2 < n; b++) {
        wsState[eid] = b; renderSeminarView();
        const v2 = document.getElementById('view-seminar');
        v2.querySelectorAll('.ws-card').forEach(() => out.words.cards++);
        v2.querySelectorAll('.gd-item').forEach((li) => { if (li.closest('.ti-panel, [id^="ti-"]')) return; out.words.lines++; if (li.dataset.bk) add(out.words.bk, li.dataset.bk); });
      }
      wsState[eid] = 0;
    }
  }
  renderSeminarView();
  // Red Threads
  state.activeTab = state.activeTab;
  for (const t of THREADS) {
    state.selectedThreadId = t.id; renderThreadsView();
    const c = document.getElementById('threadDetailContainer');
    const m = c.innerText.match(/(\d+) Connected Milestones/);
    if (!m || Number(m[1]) !== t.nodes.length) out.threads.countsOk = false;
    out.threads.nodes += t.nodes.length;
    out.threads.texts.push(c.innerText);
    if (t.id === 'kingdom') out.kingdomText = c.innerText;
  }
  return out;
}"""

async def run(b, mode, vpname):
    ctx = await b.new_context(viewport=VIEWPORTS[vpname])
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.goto(URL)
    # a new visitor starts on Protestant; a saved choice wins
    chk0 = await pg.evaluate('CANON')
    await pg.evaluate("localStorage.setItem('cts-canon-v1', 'catholic')"); await pg.reload()
    chk1 = await pg.evaluate('CANON')
    await pg.evaluate("localStorage.removeItem('cts-canon-v1')"); await pg.reload()
    chk2 = await pg.evaluate('CANON')
    await pg.evaluate("localStorage.setItem('cts-canon-v1', 'bogus')"); await pg.reload()
    chk3 = await pg.evaluate('CANON')
    await pg.evaluate("localStorage.removeItem('cts-canon-v1')"); await pg.reload()
    # mark a hidden-in-some-modes reading as done, to check saved progress is kept
    await pg.evaluate("() => { state.blockStatuses['eb-5'] = 'completed'; state.blockStatuses['e1-2'] = 'completed'; saveState(); }")
    await pg.click('#tab-start')
    await pg.select_option('#canonPick-start', mode)
    await pg.wait_for_timeout(100)
    r = await pg.evaluate(WALK)
    allowed = ALLOWED[mode]
    fails = []
    def chk(cond, msg):
        if not cond: fails.append(msg)
    chk((chk0, chk1, chk2, chk3) == ('protestant', 'catholic', 'protestant', 'protestant'), f'default/saved choice wrong: {(chk0, chk1, chk2, chk3)}')
    chk(await pg.evaluate('CANON') == mode, 'CANON not set')
    for sec in ('gd', 'think', 'quiz', 'words'):
        bad = set(r[sec]['bk']) - allowed
        chk(not bad, f'{sec} shows books outside canon: {bad}')
    hidden_blocks = await pg.evaluate("Object.entries(CANON_BLOCK_BOOK)")
    vis_ids = set(await pg.evaluate("ERAS.flatMap(e => e.blocks.map(b => b.id))"))
    for bid, bk in hidden_blocks:
        chk((bid in vis_ids) == (bk in allowed), f'block {bid} visibility wrong')
        chk((bid in set(r['prompt'])) == (bk in allowed), f'prompt builder block {bid} visibility wrong')
        chk((bid in set(r['blocks'])) == (bk in allowed), f'timeline block {bid} visibility wrong')
    thread_map = await pg.evaluate("CANON_THREAD_BOOK")
    alltxt = '\n'.join(r['threads']['texts'])
    lines = {x.strip() for x in alltxt.split('\n')}
    for ref, bk in thread_map.items():
        chk((ref in lines) == (bk in allowed), f'thread node {ref} visibility wrong')
    chk(r['threads']['countsOk'], 'Connected Milestones count does not match nodes')
    # always shown, in every setting
    chk('eb-3a' in vis_ids and 'eb-3a' in set(r['blocks']) and 'eb-3a' in set(r['prompt']), 'Dead Sea Scrolls block (eb-3a) not shown in every setting')
    chk(('eb-3' in vis_ids) == ('1en' in allowed), 'eb-3 (1 Enoch) visibility wrong')
    kt = r['kingdomText']
    chk('warrior king or priest' in kt, 'Red Threads history node "Maccabees" missing')
    chk(('Jews debate whether the Messiah will be a heavenly Son of Man.' in kt) == ('1en' in allowed), 'Red Threads "1 Enoch" node visibility wrong')
    chk(not any('Maccabees & 1 Enoch' in x for x in r['threads']['texts']), 'old combined node still present')
    chk(any('Jude 14–15 quotes a prophecy of Enoch' in x for x in r['quizTexts']), 'ebq05 (Jude 14–15) not shown')
    chk(not any('Extra-canonical (1 Enoch)' in x for x in r['quizTexts']), 'ebq05 still labelled Extra-canonical')
    chk('Daniel 8 and 11 speak of kingdoms' in r['bridgeSeminar'] and 'Malachi 3' in r['bridgeSeminar'], 'second Bridge guide not shown')
    chk(('1 Maccabees (deuterocanonical) tells how Judas Maccabeus' in r['bridgeSeminar']) == ('1mac' in allowed), 'first Bridge guide visibility wrong')
    want_deut = mode in ('catholic', 'orthodox', 'ethiopian', 'all')
    chk(all(('Extra-Canonical (1–3 Enoch)' in L) == (mode in ('ethiopian', 'all')) for L in r['legend']), f'Canon Key extra badge wrong: {r["legend"][:1]}')
    chk(all(('Deuterocanonical' in L) == want_deut for L in r['legend']), f'Canon Key deuterocanonical badge wrong: {r["legend"][:1]}')
    chk(all('Protestant Canon (66)' in L and '400-Yr Context' in L for L in r['legend']), 'Canon Key base badges missing')
    chk(not r['quiz'].get('badProgress'), f"quiz progress wrong: {r['quiz'].get('badProgress')}")
    if mode == 'protestant':
        chk(r['gd']['deutero'] == 0 and r['gd']['extra'] == 0, f"protestant: Go Deeper tag badges {r['gd']['deutero']}/{r['gd']['extra']}")
        chk(r['timelineBadges'] == {'extra': 0, 'deutero': 0}, f"protestant: timeline badges {r['timelineBadges']}")
        chk(r['quiz']['tagged'] == 0, 'protestant: tagged quiz question shown')
        chk(r['gd']['notices'] == 0, 'protestant: canon notice shown')
    # saved progress kept
    st = await pg.evaluate("() => [state.blockStatuses['eb-5'], state.blockStatuses['e1-2'], JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}').blockStatuses]")
    chk(st[0] == 'completed' and st[1] == 'completed', f'saved progress lost: {st[:2]}')
    # reload keeps the choice; both pickers agree
    await pg.reload(); await pg.wait_for_timeout(100)
    chk(await pg.evaluate('CANON') == mode, 'canon not kept after reload')
    await pg.click('#tab-start')
    chk(await pg.input_value('#canonPick-start') == mode, 'start picker wrong after reload')
    chk(await pg.evaluate('document.documentElement.scrollWidth') <= VIEWPORTS[vpname]['width'], 'Start Here wider than the screen')
    await pg.click('#tab-timeline')
    chk(await pg.input_value('#canonPick-plan') == mode, 'plan picker wrong after reload')
    chk(await pg.evaluate('document.documentElement.scrollWidth') <= VIEWPORTS[vpname]['width'], 'Timeline wider than the screen')
    # switch back to everything from the plan picker; hidden progress is still there
    await pg.select_option('#canonPick-plan', 'all' if mode != 'all' else 'protestant')
    if mode == 'all': await pg.select_option('#canonPick-plan', 'all')
    back = await pg.evaluate("() => [CANON, state.blockStatuses['eb-5'], state.blockStatuses['e1-2'], TRACKED_BLOCKS.length]")
    chk(back[0] == 'all' and back[1] == 'completed' and back[2] == 'completed', f'switch back failed: {back}')
    chk(not errs, f'page errors: {errs[:3]}')
    await ctx.close()
    summary = {'tracked': r['tracked'], 'progress': r['progress'], 'gd_items': r['gd']['items'], 'gd_tagged': sum(r['gd']['bk'].values()),
               'gd_badges': r['gd']['deutero'] + r['gd']['extra'], 'think_guides': r['think']['guides'], 'think_items': r['think']['items'],
               'think_hidden_msg': r['think']['hiddenMsg'], 'quiz_total': r['quiz']['total'], 'quiz_bridge': r['quiz']['perEra'].get('era-bridge'),
               'quiz_era7': r['quiz']['perEra'].get('era-7'), 'quiz_tagged_shown': r['quiz']['tagged'], 'word_lines': r['words']['lines'],
               'word_tagged': sum(r['words']['bk'].values()), 'thread_nodes': r['threads']['nodes'], 'timeline_badges': r['timelineBadges']}
    return fails, summary

async def main():
    allf = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for vp in VIEWPORTS:
            for mode in MODES:
                fails, summ = await run(b, mode, vp)
                allf += len(fails)
                print(('PASS' if not fails else 'FAIL'), vp, mode, json.dumps(summ, ensure_ascii=False))
                for f in fails: print('   -', f)
        await b.close()
    print('canon_test:', 'ALL PASS' if not allf else f'{allf} FAILURES')
    sys.exit(1 if allf else 0)
asyncio.run(main())
