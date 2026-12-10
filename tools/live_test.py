# Go-live checks for the page at <url> (live root or staging copy): console errors, favicon, progress migration from the v2 page,
# Report a possible error links, deuterocanonical links, export/import round trip.
# Usage: python3 tools/live_test.py <url>
import asyncio, sys, os, json, urllib.parse
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mode_check import mode_checks
URL = sys.argv[1]
# Staging defaults to the Protestant canon; these counts are for the Show everything setting, so choose it before the page scripts run.
CANON_ALL = "try{localStorage.setItem('cts-canon-v1','all')}catch(e){}"
R = []
def rec(n, ok, info=''): R.append((n, bool(ok), info))
# A state saved by the v2 page: v2 quiz keys (era-N-q<small>), no quizBatch, extra unknown keys.
OLD = {'activeTab': 'seminar', 'selectedEraId': 'era-3', 'selectedSeminarId': 'era-2', 'selectedTraditionIdx': 1,
       'blockStatuses': {'e1-1': 'completed', 'e1-2': 'completed', 'e2-1': 'reading'},
       'quizAnswers': {'era-1-q0': 1, 'era-2-q0': 2, 'era-bridge-q0': 1}, 'lastExport': '2026-11-01T00:00:00.000Z'}
async def run(b, vp, name):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []; bad = []
    await pg.add_init_script(CANON_ALL)  # canon filter is live since 2026-12-10; these counts are for Show everything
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
    FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSdhiGi_LgRE845c-CO46hCugIkzW2-B2Y6Km1ARLroY1qgUfA/viewform'
    def q(h): return urllib.parse.parse_qs(urllib.parse.urlparse(h).query)
    attrs = 'els=>els.map(a=>[a.href,a.target,a.rel])'
    # The form's dropdown entry ids are constants in the page (REPORT_ENTRY_ERA / REPORT_ENTRY_SECTION), so this test follows them.
    E_ERA = await pg.evaluate('REPORT_ENTRY_ERA'); E_SEC = await pg.evaluate('REPORT_ENTRY_SECTION'); E_ITEM = await pg.evaluate('REPORT_ENTRY_ITEM')
    ERA_OPTS = ["1. Beginnings & Patriarchs", "2. Exodus & Promised Land", "3. United Kingdom", "4. Divided Kingdom & the Prophets", "5. Exile & Return",
                "The 400-Year Intertestamental Bridge (Second Temple Period)", "6. Life of Jesus (The Gospels)", "7. Early Church & Epistles", "8. The End (Revelation)"]
    SEC_OPTS = ["Reading plan & Scripture links", "Go Deeper", "Think It Through", "Key Word Studies", "Seminar Comprehension Check", "Red Thread themes", "Other / not sure"]
    def era_of(h): return q(h).get(E_ERA, [''])[0]
    def sec_of(h): return q(h).get(E_SEC, [''])[0]
    def item_of(h): return q(h).get(E_ITEM, [''])[0]
    # 4a. Go Deeper layer links (every era)
    gd_links = []
    eras = await pg.eval_on_selector_all('#gdEraSelect option', 'els=>els.map(o=>o.value)')
    for e in eras:
        await pg.select_option('#gdEraSelect', e); await pg.wait_for_timeout(150)
        blocks = await pg.eval_on_selector_all('#gdBlockSelect option', 'els=>els.map(o=>o.value)')
        for b in blocks:
            await pg.select_option('#gdBlockSelect', b); await pg.wait_for_timeout(100)
            gd_links += await pg.eval_on_selector_all('.gd-levels a.gd-report', attrs)
    def prefilled(links):
        return links and all(h.startswith(FORM + '?usp=pp_url&') and era_of(h) in ERA_OPTS and sec_of(h) in SEC_OPTS and item_of(h) and t == '_blank' and 'noopener' in r for h, t, r in links)
    rec(p('Go Deeper Report links open the pre-filled Google Form (era, section and item dropdowns/fields filled)'), prefilled(gd_links), (len(gd_links), gd_links[:1]))
    rec(p('Go Deeper Report links: section = "Go Deeper"; every era option used'), gd_links and all(sec_of(h) == 'Go Deeper' for h, _, _ in gd_links) and {era_of(h) for h, _, _ in gd_links} == set(ERA_OPTS), sorted({era_of(h) for h, _, _ in gd_links}))
    rec(p('Go Deeper Report links: item = reading block and layer'), gd_links and all(' · ' in item_of(h) for h, _, _ in gd_links), [item_of(gd_links[0][0])] if gd_links else '')
    # 4b. Think it through and Key Word Studies links (every seminar era)
    ti_links, ws_links = [], []
    sems = await pg.eval_on_selector_all('[data-sem-id]', 'els=>els.map(e=>e.dataset.semId)')
    for sm in sems:
        await pg.click(f'[data-sem-id="{sm}"]'); await pg.wait_for_timeout(200)
        await pg.evaluate("document.querySelectorAll('.ti-btn[aria-expanded=\"false\"]').forEach(b=>b.click())")
        await pg.wait_for_timeout(200)
        ti_links += await pg.eval_on_selector_all('.ti-panel a.gd-report', attrs)
        ws_links += await pg.eval_on_selector_all('.ws-card a.gd-report', attrs)
    for nm, links, tag in (('Think it through', ti_links, 'Think It Through'), ('Key Word Studies', ws_links, 'Key Word Studies')):
        rec(p(f'{nm} Report links open the pre-filled Google Form; section = "{tag}"'), prefilled(links) and all(sec_of(h) == tag for h, _, _ in links), (len(links), links[:1]))
    # 4c. header link (and staging banner link): plain form
    hdr = await pg.eval_on_selector_all('#headerReportLink', attrs)
    rec(p('header has one small Report link to the plain Google Form'), len(hdr) == 1 and hdr[0][0] == FORM and hdr[0][1] == '_blank' and 'noopener' in hdr[0][2] and await pg.locator('#headerReportLink').is_visible(), hdr)
    banner = await pg.eval_on_selector_all('.gd-preview-banner a', attrs)
    bnr = [x for x in banner if 'forms' in x[0] or 'issues' in x[0]]
    if '/preview' in URL:
        rec(p('staging banner Report link opens the Google Form'), len(bnr) == 1 and bnr[0][0].startswith(FORM), bnr)
    allrep = await pg.eval_on_selector_all('a[href*="issues/new"], a[href*="content-error"]', 'els=>els.length')
    rec(p('no Report link still points to a GitHub issue'), allrep == 0, allrep)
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
        print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and ('Report' in n) else ''))
    print(f'{len(R)-len(bad)}/{len(R)} checks passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
