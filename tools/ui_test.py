import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
# Staging defaults to the Protestant canon; these counts are for the Show everything setting, so choose it before the page scripts run.
CANON_ALL = "try{localStorage.setItem('cts-canon-v1','all')}catch(e){}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844})
        await pg.add_init_script(CANON_ALL)  # canon filter is live since 2026-12-10; these counts are for Show everything
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
        await pg.goto(URL); await pg.wait_for_timeout(800)
        await pg.click('#tab-seminar'); await pg.wait_for_timeout(300)
        print('levels:', await pg.locator('.gd-level').count(), '| items visible:', await pg.locator('.gd-panel:not([hidden]) .gd-item').count())
        print('observe expanded:', await pg.get_attribute('.gd-level-btn[data-level="observe"]', 'aria-expanded'))
        await pg.click('.gd-next-btn[data-next="understand"]'); await pg.wait_for_timeout(200)
        print('understand expanded:', await pg.get_attribute('.gd-level-btn[data-level="understand"]', 'aria-expanded'), '| focused:', await pg.evaluate('document.activeElement.dataset.level'))
        btn = pg.locator('#gd-panel-understand .gd-branch-btn').first
        print('branch label:', (await btn.inner_text()).strip())
        await btn.focus(); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(200)
        print('branch expanded via keyboard:', await pg.locator('#gd-panel-understand .gd-branch-btn').first.get_attribute('aria-expanded'))
        print('tn items:', await pg.locator('.gd-b-tn').count())
        await pg.click('#gdExpandAll'); await pg.wait_for_timeout(200)
        print('all panels open:', await pg.locator('.gd-panel:not([hidden])').count())
        for bid in ['e1-2', 'e1-3', 'e1-4', 'e1-5']:
            await pg.select_option('#gdBlockSelect', bid); await pg.wait_for_timeout(150)
            print(bid, 'notice:', await pg.locator('.gd-notice').count(), 'items in observe:', await pg.locator('#gd-panel-observe .gd-item').count())
        await pg.select_option('#gdEraSelect', 'era-2'); await pg.wait_for_timeout(150)
        print('era-2 empty msg:', await pg.locator('.gd-empty').count())
        await pg.select_option('#gdEraSelect', 'era-1'); await pg.wait_for_timeout(150)
        await pg.screenshot(path='/tmp/cts_shot_mobile_gd.png', full_page=False)
        el = pg.locator('#goDeeperSection'); await el.screenshot(path='/tmp/cts_shot_gd_section.png')
        # prompt
        await pg.select_option('#promptBlockSelect', 'e1-2'); await pg.wait_for_timeout(100)
        txt = await pg.input_value('#generatedPromptPreview')
        print('prompt has extra-canonical note:', 'extra-canonical' in txt, '| has rule 8:', 'general search engine' in txt, '| len', len(txt))
        await pg.click('#copyPromptBtn'); await pg.wait_for_timeout(300)
        print('copy status:', await pg.inner_text('#copyPromptStatus'), '| label:', await pg.inner_text('#copyPromptLabel'))
        # thread link
        await pg.select_option('#gdBlockSelect', 'e1-1'); await pg.click('#gdExpandAll'); await pg.wait_for_timeout(100)
        await pg.click('.gd-thread-btn[data-thread-id="covenants"]'); await pg.wait_for_timeout(200)
        print('threads tab active:', await pg.get_attribute('#tab-threads', 'aria-selected'))
        print('errors:', errs)
        await b.close()
        sys.exit(1 if errs else 0)
asyncio.run(main())
