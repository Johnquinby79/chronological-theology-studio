# Go-live checks for the page at <url> (live root or staging copy): console errors, favicon, progress migration from the v2 page,
# Report a possible error links, deuterocanonical links, export/import round trip.
# Usage: python3 tools/live_test.py <url>
import asyncio, sys, os, json, urllib.parse
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mode_check import mode_checks
URL = sys.argv[1]
R = []
def rec(n, ok, info=''): R.append((n, bool(ok), info))
# A state saved by the v2 page: v2 quiz keys (era-N-q<small>), no quizBatch, extra unknown keys.
OLD = {'activeTab': 'seminar', 'selectedEraId': 'era-3', 'selectedSeminarId': 'era-2', 'selectedTraditionIdx': 1,
       'blockStatuses': {'e1-1': 'completed', 'e1-2': 'completed', 'e2-1': 'reading'},
       'quizAnswers': {'era-1-q0': 1, 'era-2-q0': 2, 'era-bridge-q0': 1}, 'lastExport': '2026-11-01T00:00:00.000Z'}
async def run(b, vp, name):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []; bad = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text + ' ' + m.location.get('url', '')) if m.type == 'error' else None)
    pg.on('response', lambda r: bad.append((r.status, r.url[:80])) if r.status >= 400 else None)
    p = lambda s: f'[{name}] {s}'
    # 1. migration: seed v2 data before the page script runs
    await pg.add_init_script("if(!localStorage.getItem('theology_studio_state_v2')) localStorage.setItem('theology_studio_state_v2', %s)" % json.dumps(json.dumps(OLD)))
    await pg.goto(URL); await pg.wait_for_timeout(800)
    st = await pg.evaluate('JSON.parse(JSON.stringify(state))')
    rec(p('v2 progress kept: block statuses'), st['blockStatuses'].get('e1-1') == 'completed' and st['blockStatuses'].get('e1-2') == 'completed' and st['blockStatuses'].get('e2-1') == 'reading', st['blockStatuses'].get('e1-1'))
    rec(p('v2 progress kept: selected era and seminar'), st['selectedEraId'] == 'era-3' and st['selectedSeminarId'] == 'era-2' and st['activeTab'] == 'seminar', (st['selectedEraId'], st['selectedSeminarId']))
    rec(p('v2 progress kept: old quiz answers'), st['quizAnswers'].get('era-2-q0') == 2 and st['quizAnswers'].get('era-1-q0') == 1, st['quizAnswers'])
    rec(p('no clash: new quiz keys start at q100; no pool answer is pre-filled'), not any(int(k.rsplit('q', 1)[1]) >= 100 for k in st['quizAnswers']))
    rec(p('quizBatch starts empty (nothing breaks)'), st.get('quizBatch') in ({}, None))
    rec(p('Era 2 shows its new pool starting unanswered'), await pg.locator('.qp-q').count() == 2 and (await pg.inner_text('#qpProgress')).startswith('0 of'))
    await pg.locator('.qp-opt').first.click()
    saved = await pg.evaluate("JSON.parse(localStorage.getItem('theology_studio_state_v2'))")
    rec(p('saving writes the same key and keeps the old data next to the new'), saved['quizAnswers'].get('era-2-q0') == 2 and 'era-2-q100' in saved['quizAnswers'] and saved['blockStatuses'].get('e1-1') == 'completed', list(saved['quizAnswers']))
    await pg.reload(); await pg.wait_for_timeout(500)
    rec(p('reload keeps both'), (await pg.inner_text('#qpProgress')).startswith('1 of'))
    # 2. export / import round trip including a v2-format export (no quizBatch)
    exp = await pg.evaluate('JSON.stringify(buildExportObject())')
    obj = json.loads(exp)
    rec(p('export keeps v2 fields and adds quizBatch'), all(k in obj for k in ('app', 'version', 'blockStatuses', 'quizAnswers', 'selectedSeminarId', 'quizBatch')))
    v2 = json.dumps({k: v for k, v in obj.items() if k != 'quizBatch'})
    await pg.evaluate("t=>{state=sanitizeState({...state,...JSON.parse(t)},{...state,quizAnswers:{},quizBatch:{}});saveState();renderSeminarView()}", v2)
    rec(p('importing a v2-format export works'), (await pg.evaluate('state.blockStatuses["e1-1"]')) == 'completed')
    # 3. mode, favicon, console
    for n_, ok_, info_ in await mode_checks(pg, URL): rec(p(n_), ok_, info_)
    # 4. report links
    await pg.click('#tab-seminar')
    hrefs = await pg.eval_on_selector_all('a.gd-report', 'els=>els.map(a=>a.href)')
    ok = hrefs and all(h.startswith('https://github.com/Johnquinby79/chronological-theology-studio/issues/new?') and 'labels=content-error' in h for h in hrefs)
    rec(p('Report a possible error links open a prefilled content-error issue'), ok, hrefs[:1])
    body = urllib.parse.parse_qs(urllib.parse.urlparse(hrefs[0]).query)['body'][0] if hrefs else ''
    want = 'staging copy' if '/preview' in URL else 'live site'
    rec(p(f'issue body says "{want}"'), want in body and 'preview' not in body.lower(), body[:90])
    rec(p('no HTTP errors for any resource'), not bad, bad[:3])
    rec(p('no console or page errors (including favicon)'), not errs, errs[:3])
    await ctx.close()
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        await run(b, {'width': 1440, 'height': 900}, 'desktop'); await run(b, {'width': 390, 'height': 844}, 'mobile')
        await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok: print('FAIL', n, info)
    print(f'{len(R)-len(bad)}/{len(R)} checks passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
