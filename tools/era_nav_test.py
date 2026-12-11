# Previous / Next era buttons, bottom of each era reading list (staging, and live since the LIVE RELEASE of 2026-12-10, ERA_NAV_LIVE = True).
# Usage: python3 tools/era_nav_test.py <url>   (staging copy: /preview/ or the live root; the same checks run on both since the live release)
import asyncio, sys, json
from playwright.async_api import async_playwright
URL = sys.argv[1]
STAGING = '/preview' in URL
R = []
def rec(n, ok, info=''): R.append((n, bool(ok), info))
CANONS = ['protestant', 'catholic', 'orthodox', 'ethiopian', 'all']
async def new_page(b, vp, canon):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','%s')}catch(e){}" % canon)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.goto(URL); await pg.wait_for_timeout(500)
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    return ctx, pg, errs
async def settle(pg):  # wait for the smooth scroll to finish (it takes longer on a long page, e.g. Era 7 on a phone) instead of a fixed wait
    await pg.wait_for_timeout(300); last = None; same = 0
    for _ in range(100):
        y = await pg.evaluate("window.scrollY")
        same = same + 1 if y == last else 0; last = y
        if same >= 4: return
        await pg.wait_for_timeout(100)
async def tabbar_bottom(pg):
    return await pg.evaluate("(() => { const b = document.querySelector('.tts-tabbar'); return b ? b.getBoundingClientRect().bottom : 0; })()")
async def run(b, vp, name, canon='protestant'):
    p = lambda s: f'[{name}/{canon}] {s}'
    ctx, pg, errs = await new_page(b, vp, canon)
    if not STAGING:
        rec(p('live: era navigation buttons present (live release 2026-12-10)'), await pg.locator('.era-nav').count() == 1, await pg.locator('.era-nav').count())
    ids = await pg.evaluate("ERAS.filter(e => e.blocks.length).map(e => e.id)")
    allids = await pg.evaluate("ERAS.map(e => e.id)")
    rec(p('rail lists the same eras (every era has readings in this canon)'), ids == allids and len(ids) == 9, ids)
    before = await pg.evaluate("JSON.stringify(state.blockStatuses)")
    # first era
    await pg.evaluate("document.querySelector('#eraRail .era-card[data-era-id=\"era-1\"]').click()"); await pg.wait_for_timeout(150)
    rec(p('first era: no Previous button'), await pg.locator('.era-nav-prev').count() == 0)
    rec(p('first era: Next names Era 2'), 'Era 2' in (await pg.locator('.era-nav-next').inner_text()) and 'Exodus' in (await pg.locator('.era-nav-next').inner_text()), await pg.locator('.era-nav-next').inner_text())
    rec(p('nav sits inside the reading list card, after the last reading'), await pg.evaluate("(() => { const n = document.querySelector('.era-nav'); const rows = document.querySelectorAll('#eraDetailContainer .block-row'); const card = n.closest('.rounded-2xl'); return card.contains(rows[rows.length-1]) && (rows[rows.length-1].compareDocumentPosition(n) & 4) === 4; })()"))
    # walk forward with Next
    seen = ['era-1']
    for i in range(8):
        lab = await pg.get_attribute('.era-nav-next', 'aria-label')
        await pg.locator('.era-nav-next').scroll_into_view_if_needed()
        await pg.click('.era-nav-next'); await settle(pg)
        sel = await pg.evaluate("state.selectedEraId"); seen.append(sel)
        stored = await pg.evaluate("JSON.parse(localStorage.getItem(STORAGE_KEY)).selectedEraId")
        railsel = await pg.evaluate("(() => { const c = document.querySelector('#eraRail .era-card.ring-1'); return c && c.dataset.eraId; })()")
        top = await pg.evaluate("document.getElementById('eraDetailContainer').getBoundingClientRect().top")
        bar = await tabbar_bottom(pg)
        h = await pg.evaluate("document.activeElement && document.activeElement.tagName")
        ok_label = await pg.evaluate("([l, id]) => { const e = ERAS.find(x => x.id === id); return l.startsWith('Next era: ') && l.includes(e.badge) && l.includes(e.shortTitle); }", [lab, sel])
        rec(p(f'Next -> {sel}: label, state, saved choice and rail active state agree'), ok_label and stored == sel and railsel == sel, (lab, stored, railsel))
        rec(p(f'Next -> {sel}: new era header lands just below the sticky tab bar'), bar - 1 <= top <= bar + 40, (round(top), round(bar)))
        rec(p(f'Next -> {sel}: focus moved to the era title'), h == 'H3', h)
    rec(p('Next visits all 9 eras in order'), seen == allids, seen)
    rec(p('last era: no Next button, end note shown'), await pg.locator('.era-nav-next').count() == 0 and "You've reached the end of the reading plan." in (await pg.locator('.era-nav-end').inner_text()))
    rec(p('last era: Previous names Era 7'), 'Era 7' in (await pg.locator('.era-nav-prev').inner_text()), await pg.locator('.era-nav-prev').inner_text())
    # walk back with Previous
    back = ['era-8']
    for i in range(8):
        await pg.locator('.era-nav-prev').scroll_into_view_if_needed()
        await pg.click('.era-nav-prev'); await pg.wait_for_timeout(700)
        back.append(await pg.evaluate("state.selectedEraId"))
    rec(p('Previous walks back to Era 1'), back == allids[::-1], back)
    rec(p('Era 1 again: no Previous'), await pg.locator('.era-nav-prev').count() == 0)
    after = await pg.evaluate("JSON.stringify(state.blockStatuses)")
    rec(p('reading progress unchanged by navigation'), before == after)
    # status buttons still work and do not move the era
    await pg.click('.status-btn[data-status="completed"] >> nth=0'); await pg.wait_for_timeout(150)
    rec(p('status buttons still work'), (await pg.evaluate("Object.values(state.blockStatuses).filter(v => v === 'completed').length")) == 1)
    # keyboard
    await pg.locator('.era-nav-next').focus(); await pg.keyboard.press('Tab'); await pg.keyboard.press('Shift+Tab')
    outline = await pg.evaluate("(() => { const s = getComputedStyle(document.activeElement); return [s.outlineStyle, s.outlineWidth]; })()")
    rec(p('keyboard: Next shows a visible focus outline'), outline[0] != 'none' and outline[1] != '0px', outline)
    await pg.keyboard.press('Enter'); await pg.wait_for_timeout(700)
    rec(p('keyboard: Enter on Next selects Era 2'), (await pg.evaluate("state.selectedEraId")) == 'era-2')
    # focusable names
    lab = await pg.get_attribute('.era-nav-prev', 'aria-label')
    rec(p('Previous has an accessible name'), lab.startswith('Previous era: Era 1'), lab)
    rec(p('no console errors'), not errs, errs[:3])
    await ctx.close()
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for canon in CANONS:
            await run(b, {'width': 1280, 'height': 800}, 'desktop', canon)
            await run(b, {'width': 390, 'height': 844}, 'mobile', canon)
        await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok: print('FAIL', n, info)
    print(f'{len(R) - len(bad)}/{len(R)} checks passed')
    sys.exit(1 if bad else 0)
asyncio.run(main())
