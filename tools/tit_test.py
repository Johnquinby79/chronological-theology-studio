# "Think it through" guides for every era and the Bridge: toggles, parts, links, labels, tags, mobile, console errors.
# Usage: python3 tools/tit_test.py <url>
import asyncio, sys, re
from playwright.async_api import async_playwright
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mode_check import mode_checks
URL = sys.argv[1]
# Staging defaults to the Protestant canon; these counts are for the Show everything setting, so choose it before the page scripts run.
CANON_ALL = "try{localStorage.setItem('cts-canon-v1','all')}catch(e){}"
R = []
def rec(name, ok, info=''): R.append((name, bool(ok), info))
ERAS = ['era-1', 'era-2', 'era-3', 'era-4', 'era-5', 'era-6', 'era-7', 'era-8', 'era-bridge']
PARTS = ['What the text says', 'The tension', 'How traditions have approached it', 'What the text leaves open', 'A next step']

async def run(b, vp, name):
    ctx = await b.new_context(viewport=vp)
    pg = await ctx.new_page()
    await pg.add_init_script(CANON_ALL)  # canon filter is live since 2026-12-10; these counts are for Show everything
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text + ' ' + m.location.get('url', '')) if m.type == 'error' and 'favicon' not in m.text + m.location.get('url', '') else None)
    await pg.goto(URL); await pg.evaluate('localStorage.clear()'); await pg.reload()
    await pg.click('#tab-seminar')
    p = lambda s: f'[{name}] {s}'
    for n_, ok_, info_ in await mode_checks(pg, URL): rec(p(n_), ok_, info_)
    for eid in ERAS:
        if eid != 'era-1':
            await pg.click(f'[data-sem-id="{eid}"]')
        q = lambda s: p(f'{eid}: {s}')
        data = await pg.evaluate(f'THINK_BY_ERA["{eid}"]')
        n = len(data)
        btns = pg.locator('.ti-btn')
        rec(q(f'{n} guide toggle(s) match the data'), n >= 1 and await btns.count() == n, (n, await btns.count()))
        rec(q('framing line present, no coming-later note'), await pg.locator('.ti-framing').count() == 1 and await pg.locator('.ti-later').count() == 0)
        rec(q('guide ids use the era prefix'), all(g['id'].startswith(eid + '-t') for g in data), [g['id'] for g in data])
        txt_all = await pg.inner_text('#seminarContentContainer')
        rec(q('each published question is shown'), all(g['q'][:40] in txt_all for g in data))
        nw = min(2, await pg.evaluate(f'WORDS_BY_ERA["{eid}"].length'))
        rec(q('quiz pool and word pool shown with the guides (no old quiz)'), await pg.locator('.qp-q').count() == 2 and await pg.locator('.ws-card').count() == nw and await pg.locator('.quiz-opt').count() == 0 and 'Key Word Studies' in txt_all)
        for i in range(n):
            btn = btns.nth(i)
            panel = pg.locator(f'#ti-panel-{i}')
            st = lambda: btn.get_attribute('aria-expanded')
            rec(q(f'guide {i+1} starts collapsed'), await st() == 'false' and not await panel.is_visible())
            await btn.click()
            rec(q(f'guide {i+1} click opens'), await st() == 'true' and await panel.is_visible())
            ptxt = await panel.inner_text()
            g = data[i]
            want = [PARTS[k] for k, key in enumerate(['says', 'tension', 'traditions', 'open', 'next']) if g['parts'].get(key)]
            rec(q(f'guide {i+1} shows exactly its parts'), all(h in ptxt for h in want) and sum(h in ptxt for h in PARTS) == len(want), want)
            items = panel.locator('.gd-item')
            nitems = sum(len(v) for v in g['parts'].values())
            rec(q(f'guide {i+1} item count {nitems}'), await items.count() == nitems, await items.count())
            bad = await panel.evaluate("""el=>[...el.querySelectorAll('.gd-ref')].filter(a=>!/^https:\\/\\/www\\.biblegateway\\.com\\/passage\\/\\?search=.+&version=(NLT|NRSVUE)$/.test(a.href)).map(a=>a.href)""")
            rec(q(f'guide {i+1} Scripture links NLT/NRSVUE'), not bad, bad[:2])
            nrs = await panel.evaluate("""el=>[...el.querySelectorAll('.gd-ref')].filter(a=>/version=NRSVUE/.test(a.href)).length""")
            deut_items = sum(1 for v in g['parts'].values() for it in v if it.get('tag') == 'deuterocanonical')
            badges = await panel.locator('.gd-b-deutero').count()
            rec(q(f'guide {i+1} deuterocanonical tags shown ({deut_items})'), badges >= deut_items and (not any(r.split(' ')[0].isdigit() and 'Maccabees' in r for v in g['parts'].values() for it in v for r in it['refs']) or nrs > 0), (badges, nrs))
            bgs = sum(1 for v in g['parts'].values() for it in v if it['t'] == 'bg')
            rec(q(f'guide {i+1} Historical background label ({bgs})'), await panel.locator('.gd-badge', has_text='Historical background').count() >= bgs)
            trads = [it for v in g['parts'].values() for it in v if it['t'] == 'trad']
            rec(q(f'guide {i+1} tradition items labelled and sourced'), await panel.locator('.gd-badge', has_text='Tradition ·').count() == len(trads) and all(t.get('src') for t in trads))
            rec(q(f'guide {i+1} no undefined/NaN/orig/audit text'), not re.search(r'undefined|NaN|\[object', ptxt))
            rep = await panel.locator('.gd-report').get_attribute('href')
            # Google Form pre-fill: "Which era?" = the era's title (dropdown option text), "Which section?" = "Think It Through"
            import urllib.parse as _up
            _qq = _up.parse_qs(_up.urlparse(rep or '').query)
            _era_title = await pg.evaluate("id=>{const e=ERAS.find(x=>x.id===id);return e?e.title:''}", eid)
            ok_rep = (rep or '').startswith('https://docs.google.com/forms/d/e/1FAIpQLSdhiGi_LgRE845c-CO46hCugIkzW2-B2Y6Km1ARLroY1qgUfA/viewform?usp=pp_url&') \
                and _qq.get(await pg.evaluate('REPORT_ENTRY_ERA'), [''])[0] == _era_title \
                and _qq.get(await pg.evaluate('REPORT_ENTRY_SECTION'), [''])[0] == 'Think It Through' \
                and _qq.get(await pg.evaluate('REPORT_ENTRY_ITEM'), [''])[0]
            rec(q(f'guide {i+1} report link opens the pre-filled Google Form (era, Think It Through, item)'), ok_rep, (rep or '')[:160])
            await btn.focus(); await pg.keyboard.press('Enter')
            rec(q(f'guide {i+1} Enter closes'), await st() == 'false' and not await panel.is_visible())
            await pg.keyboard.press('Space')
            rec(q(f'guide {i+1} Space opens'), await st() == 'true' and await panel.is_visible())
            await btn.click()
        # no unpublished keys leaked into page data
        rec(q('page data has no orig/audit/scope keys'), await pg.evaluate(f'THINK_BY_ERA["{eid}"].every(g=>!("orig" in g)&&!("audit" in g)&&!("scope" in g))'))
        ov = await pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
        rec(q('no horizontal overflow'), ov <= 1, ov)
    rec(p('no console errors beyond favicon'), not errs, errs[:3])
    await ctx.close()

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        await run(b, {'width': 1440, 'height': 900}, 'desktop')
        await run(b, {'width': 390, 'height': 844}, 'mobile')
        await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok: print('FAIL', n, info)
    print(f'{len(R)-len(bad)}/{len(R)} checks passed')
    sys.exit(1 if bad else 0)
asyncio.run(main())
