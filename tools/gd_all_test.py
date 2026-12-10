# Headless click test of Go Deeper across every era and reading block (desktop + mobile).
# Usage: python3 tools/gd_all_test.py <preview URL>
import asyncio, sys, re
from playwright.async_api import async_playwright
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mode_check import mode_checks
URL = sys.argv[1]
# Staging defaults to the Protestant canon; these counts are for the Show everything setting, so choose it before the page scripts run.
CANON_ALL = "try{localStorage.setItem('cts-canon-v1','all')}catch(e){}"
R = []
def rec(name, ok, info=''):
    R.append((name, bool(ok), info))
VIS = "e=>!!(e.getClientRects().length && getComputedStyle(e).display!=='none' && getComputedStyle(e).visibility!=='hidden')"
DEUT = re.compile(r'^(?:[1-4] ?Maccabees|Wisdom|Sirach|Tobit|Judith|Baruch)')
async def panel_vis(pg, key):
    return await pg.eval_on_selector(f'#gd-panel-{key}', VIS)
async def run(b, vp, name, full):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []
    await pg.add_init_script(CANON_ALL)  # canon filter is live since 2026-12-10; these counts are for Show everything
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
    await pg.goto(URL); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(500)
    await pg.click('#tab-seminar'); await pg.wait_for_timeout(200)
    eras = await pg.eval_on_selector_all('#gdEraSelect option', 'os=>os.map(o=>[o.value,o.textContent])')
    rec(f'[{name}] no era marked "coming later"', not any('coming later' in t for _, t in eras), [t for _, t in eras if 'coming later' in t])
    for eid, _ in eras:
        await pg.select_option('#gdEraSelect', eid); await pg.wait_for_timeout(80)
        blocks = await pg.eval_on_selector_all('#gdBlockSelect option', 'os=>os.map(o=>o.value)')
        for bid in (blocks if full else blocks[:1]):
            P = f'[{name}] {bid}'
            await pg.select_option('#gdBlockSelect', bid); await pg.wait_for_timeout(60)
            rec(P + ' has content (no empty message)', await pg.locator('.gd-empty').count() == 0)
            levels = await pg.eval_on_selector_all('.gd-level-btn', 'bs=>bs.map(b=>b.dataset.level)')
            want_lv = ['observe', 'understand'] if bid == 'eb-3a' else ['observe', 'understand', 'interpret', 'connect', 'reflect']  # eb-3a (Dead Sea Scrolls history, staging) has two levels: its items were moved from eb-3, none added
            rec(P + f' {len(want_lv)} levels', levels == want_lv, levels)
            rec(P + ' observe open at start', await panel_vis(pg, 'observe'))
            ok_lv = True; info = []
            for k in levels[1:]:
                if await panel_vis(pg, k): ok_lv = False; info.append(k + ' open before click')
                await pg.click(f'.gd-level-btn[data-level="{k}"]'); await pg.wait_for_timeout(30)
                if not (await panel_vis(pg, k) and await pg.get_attribute(f'.gd-level-btn[data-level="{k}"]', 'aria-expanded') == 'true'): ok_lv = False; info.append(k + ' not opened')
                await pg.click(f'.gd-level-btn[data-level="{k}"]'); await pg.wait_for_timeout(30)
                if await panel_vis(pg, k): ok_lv = False; info.append(k + ' not closed')
            rec(P + ' level buttons open/close', ok_lv, info)
            # next buttons chain
            ok_nx = True
            for k in levels[1:]:
                nb = pg.locator(f'.gd-next-btn[data-next="{k}"]')
                if await nb.count() != 1: ok_nx = False; break
                await nb.click(); await pg.wait_for_timeout(30)
                if not await panel_vis(pg, k): ok_nx = False
            rec(P + ' "Go Deeper →" chain opens every level', ok_nx)
            # all panels now open; test every branch toggle
            nbr = await pg.locator('.gd-branch-btn').count(); ok_br = True; binfo = []
            for i in range(nbr):
                btn = pg.locator('.gd-branch-btn').nth(i); key = await btn.get_attribute('data-branch')
                lst = f'#gd-br-{key}'
                if await pg.eval_on_selector(lst, VIS): ok_br = False; binfo.append(key + ' visible before')
                await btn.click(); await pg.wait_for_timeout(30)
                if not (await pg.eval_on_selector(lst, VIS) and await pg.get_attribute(f'.gd-branch-btn[data-branch="{key}"]', 'aria-expanded') == 'true'): ok_br = False; binfo.append(key + ' not opened')
                await pg.click(f'.gd-branch-btn[data-branch="{key}"]'); await pg.wait_for_timeout(30)
                if await pg.eval_on_selector(lst, VIS): ok_br = False; binfo.append(key + ' not closed')
                await pg.click(f'.gd-branch-btn[data-branch="{key}"]'); await pg.wait_for_timeout(20)  # leave open for checks below
            rec(P + f' {nbr} "+ Go deeper" toggles open/close', ok_br, binfo)
            d = await pg.evaluate('''()=>{
              const items=[...document.querySelectorAll('#gdBody .gd-item')];
              const emptyScr=items.filter(i=>{const r=i.querySelector('.gd-refs');return r && !r.querySelector('a');}).length;
              const links=[...document.querySelectorAll('#gdBody a.gd-ref')].map(a=>[a.textContent,a.href]);
              const threads=[...document.querySelectorAll('#gdBody .gd-thread-btn')].map(b=>b.dataset.threadId);
              const threadsLabelsEmpty=[...document.querySelectorAll('#gdBody .gd-threads')].filter(t=>!t.querySelector('button')).length;
              const badges=[...document.querySelectorAll('#gdBody .gd-item-head .gd-badge')].map(b=>b.textContent);
              return {n:items.length, emptyScr, links, threads, threadsLabelsEmpty, badges};}''')
            rec(P + ' no empty "Scripture:" lines', d['emptyScr'] == 0, d['emptyScr'])
            badl = [(t, h) for t, h in d['links'] if (('NRSVUE' in h) != bool(DEUT.match(t.replace('–', '-'))))]
            rec(P + ' ref links: deuterocanonical→NRSVUE, others→NLT', not badl and all(('version=NLT' in h) or ('version=NRSVUE' in h) for _, h in d['links']), badl[:3])
            rec(P + ' Red Thread links valid', all(t in ('covenants', 'sacred-space', 'kingdom', 'exile', 'apocalyptic') for t in d['threads']) and d['threadsLabelsEmpty'] == 0, d['threads'])
            rec(P + ' item badges labelled', all(x.strip() for x in d['badges']))
            if 'deuterocanonical' in ' '.join(d['badges']).lower() or any('Deuterocanonical' in x for x in d['badges']):
                pass
            # reset to observe-only
            await pg.click('#gdCollapseAll'); await pg.wait_for_timeout(30)
    # tag badges present somewhere
    await pg.select_option('#gdEraSelect', 'era-bridge'); await pg.wait_for_timeout(60)
    await pg.select_option('#gdBlockSelect', 'eb-5'); await pg.click('#gdExpandAll'); await pg.wait_for_timeout(60)
    rec(f'[{name}] eb-5 shows Deuterocanonical badge', await pg.locator('.gd-b-deutero').count() > 0)
    rec(f'[{name}] eb-5 deuterocanonical link uses NRSVUE', await pg.locator('a.gd-ref[href*="Maccabees"][href*="NRSVUE"]').count() > 0)
    await pg.select_option('#gdBlockSelect', 'eb-3'); await pg.click('#gdExpandAll'); await pg.wait_for_timeout(60)
    rec(f'[{name}] eb-3 shows Extra-Canonical badge', await pg.locator('.gd-b-extra').count() > 0)
    await pg.select_option('#gdBlockSelect', 'eb-1'); await pg.click('#gdExpandAll'); await pg.wait_for_timeout(60)
    rec(f'[{name}] eb-1 historical background items show without empty Scripture line', await pg.locator('.gd-b-bg').count() > 0)
    # Red Thread button navigates
    await pg.select_option('#gdEraSelect', 'era-5'); await pg.select_option('#gdBlockSelect', 'e5-2'); await pg.click('#gdExpandAll'); await pg.wait_for_timeout(60)
    await pg.click('.gd-thread-btn[data-thread-id="covenants"]'); await pg.wait_for_timeout(200)
    rec(f'[{name}] e5-2 Red Thread button opens Threads tab', await pg.get_attribute('#tab-threads', 'aria-selected') == 'true')
    # block reading links for deuterocanonical blocks
    rd = await pg.evaluate("()=>[...document.querySelectorAll('a[href*=\"biblegateway\"]')].filter(a=>/Maccabees|Wisdom/.test(decodeURIComponent(a.href))).map(a=>a.href)")
    rec(f'[{name}] page links to Maccabees/Wisdom all NRSVUE', all('NRSVUE' in h for h in rd), [h for h in rd if 'NRSVUE' not in h][:3])
    for n_, ok_, info_ in await mode_checks(pg, URL): rec(f'[{name}] {n_}', ok_, info_)
    rec(f'[{name}] no page/console errors', not errs, errs[:3])
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        await run(b, {'width': 1280, 'height': 900}, 'desktop', True)
        await run(b, {'width': 390, 'height': 844}, 'mobile', True)
        await b.close()
    fails = [r for r in R if not r[1]]
    for n, ok, info in fails: print('FAIL', n, info)
    print(f'PASS {len(R) - len(fails)} / {len(R)}')
asyncio.run(main())
