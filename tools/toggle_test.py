# Go Deeper toggle test (Era 1 branch toggles collapse/expand). Usage: python3 tools/toggle_test.py <url>
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
# Staging defaults to the Protestant canon; these counts are for the Show everything setting, so choose it before the page scripts run.
CANON_ALL = "try{localStorage.setItem('cts-canon-v1','all')}catch(e){}"
BLOCKS = ['e1-1', 'e1-2', 'e1-3', 'e1-4', 'e1-5']

async def bstate(btn):
    return await btn.evaluate("""b=>{const u=document.getElementById(b.getAttribute('aria-controls'));
      const sp=b.querySelector(':scope > span[aria-hidden="true"]');
      return {aria:b.getAttribute('aria-expanded'), sign:(sp?sp.textContent:'').trim(),
              visible: !!(u && u.getClientRects().length && getComputedStyle(u).visibility!=='hidden' && getComputedStyle(u).display!=='none')};}""")

def ok(st, want_open, is_branch):
    exp_sign = ('−' if want_open else '+') if is_branch else ('▾' if want_open else '▸')
    return st['aria'] == str(want_open).lower() and st['sign'] == exp_sign and st['visible'] == want_open

async def run_mode(b, vp, name):
    pg = await b.new_page(viewport=vp)
    await pg.add_init_script(CANON_ALL)  # canon filter is live since 2026-12-10; these counts are for Show everything
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL); await pg.click('#tab-seminar')
    results = []
    for blk in BLOCKS:
        await pg.select_option('#gdBlockSelect', blk)
        await pg.click('#gdCollapseAll')  # "Start over" state
        # --- level headers ---
        levels = pg.locator('.gd-level-btn')
        n = await levels.count()
        for i in range(n):
            btn = levels.nth(i)
            key = await btn.get_attribute('data-level')
            label = f"{blk} level:{key}"
            before = await bstate(btn)
            default_open = (key == 'observe')
            checks = [('default', ok(before, default_open, False))]
            for action in ('click', 'Enter', 'Space', 'click'):
                prev = await bstate(btn)
                if action == 'click': await btn.click()
                else:
                    await btn.focus(); await pg.keyboard.press(action)
                after = await bstate(btn)
                want = not (prev['aria'] == 'true')
                checks.append((action, ok(after, want, False) and after['visible'] != prev['visible']))
            results.append((label, checks))
        # --- branches: open all levels first ---
        await pg.click('#gdExpandAll')
        branches = pg.locator('.gd-branch-btn')
        m = await branches.count()
        for i in range(m):
            btn = branches.nth(i)
            k = await btn.get_attribute('data-branch')
            txt = (await btn.inner_text()).strip()
            label = f"{blk} branch:{k} [{txt[:60]}]"
            before = await bstate(btn)
            checks = [('default collapsed', ok(before, False, True))]
            for action in ('click', 'click', 'Enter', 'Space', 'click'):
                prev = await bstate(btn)
                if action == 'click': await btn.click()
                else:
                    await btn.focus(); await pg.keyboard.press(action)
                after = await bstate(btn)
                want = not (prev['aria'] == 'true')
                checks.append((action, ok(after, want, True) and after['visible'] != prev['visible']))
            results.append((label, checks))
    await pg.close()
    return results, errs

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for name, vp in (('desktop 1440x900', {'width':1440,'height':900}), ('mobile 390x844', {'width':390,'height':844})):
            res, errs = await run_mode(b, vp, name)
            total = sum(len(c) for _, c in res); passed = sum(1 for _, c in res for _, o in c if o)
            print(f"== {name}: {len(res)} toggles, {passed}/{total} checks passed")
            for label, checks in res:
                bad = [a for a, o in checks if not o]
                print(('  PASS ' if not bad else '  FAIL ') + label + (f"  failed: {bad}" if bad else ''))
            print('  page errors:', errs)
        await b.close()
asyncio.run(main())
