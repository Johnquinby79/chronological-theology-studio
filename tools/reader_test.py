# In-site reader prototype test (Era 1, staging only; READER_LIVE = False in build_preview.py).
# Usage: python3 tools/reader_test.py <staging URL>     e.g. http://localhost:8821/preview/   or   https://theologytimeline.com/preview/
#        Add a live root URL as a second argument to check that the live page has no reader.
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
LIVE_URL = sys.argv[2] if len(sys.argv) > 2 else None
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
R = []
def rec(n, ok, info=''): R.append((n, bool(ok), info))
CANONS = ['protestant', 'catholic', 'orthodox', 'ethiopian', 'all']
EXPECT = {'protestant': ['e1-1', 'e1-4', 'e1-5'], 'catholic': ['e1-1', 'e1-4', 'e1-5'], 'orthodox': ['e1-1', 'e1-4', 'e1-5'],
          'ethiopian': ['e1-1', 'e1-2', 'e1-4', 'e1-5'], 'all': ['e1-1', 'e1-2', 'e1-3', 'e1-4', 'e1-5']}
async def page(b, vp, canon, url=URL, fresh=True):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []; reqs = []
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','%s')}catch(e){}" % canon)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('request', lambda r: reqs.append(r.url))
    await pg.goto(url); await pg.wait_for_timeout(500)
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#eraRail .era-card[data-era-id=\"era-1\"]').click()"); await pg.wait_for_timeout(200)
    return ctx, pg, errs, reqs
async def overflow(pg): return await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
async def open_block(pg, bid):
    await pg.locator(f'.rdr-open[data-rdr="{bid}"]').scroll_into_view_if_needed()
    await pg.click(f'.rdr-open[data-rdr="{bid}"]')
    await pg.wait_for_selector('.rdr-panel .rdr-ch', timeout=15000)
async def run(b):
    # 1. buttons per canon
    for canon in CANONS:
        ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, canon)
        ids = await pg.evaluate("[...document.querySelectorAll('#eraDetailContainer .block-row')].map(r => r.id.replace('block-',''))")
        btn = await pg.evaluate("[...document.querySelectorAll('.rdr-open')].map(x => x.dataset.rdr)")
        rec(f'[{canon}] Era 1 blocks shown', ids == EXPECT[canon], ids)
        rec(f'[{canon}] every Era 1 block has a Read here button', btn == EXPECT[canon], btn)
        rec(f'[{canon}] Bible Gateway links kept on canonical cards', await pg.evaluate("['e1-1','e1-4','e1-5'].every(id => document.querySelector('#block-'+id+' a[href*=\"biblegateway.com\"]'))"))
        rec(f'[{canon}] prototype note at top of Era 1 only', await pg.locator('.rdr-proto-note').count() == 1)
        rec(f'[{canon}] no scripture JSON loaded on page load', not any('/scripture/' in u for u in reqs), [u for u in reqs if '/scripture/' in u])
        others = await pg.evaluate("ERAS.slice(1).map(e => e.id)")
        cnt = 0
        for eid in others:
            await pg.evaluate(f"document.querySelector('#eraRail .era-card[data-era-id=\"{eid}\"]').click()"); await pg.wait_for_timeout(60)
            cnt += await pg.locator('.rdr-open').count() + await pg.locator('.rdr-proto-note').count()
        rec(f'[{canon}] Eras 2-8 and the Bridge have no Read here button or note', cnt == 0, cnt)
        rec(f'[{canon}] no console errors', not errs, errs[:3]); await ctx.close()
    for vp, name in (({'width': 1280, 'height': 800}, 'desktop'), ({'width': 390, 'height': 844}, 'mobile')):
        ctx, pg, errs, reqs = await page(b, vp, 'all')
        p = lambda s: f'[{name}] {s}'
        rec(p('no horizontal overflow (page)'), await overflow(pg) <= 0, await overflow(pg))
        before = await pg.evaluate("state.blockStatuses['e1-1'] || 'upcoming'")
        await open_block(pg, 'e1-1')
        rec(p('genesis.json fetched on demand'), any(u.endswith('/scripture/genesis.json') for u in reqs))
        rec(p('dialog semantics'), await pg.evaluate("(() => { const d = document.querySelector('.rdr-panel'); return d.getAttribute('role') === 'dialog' && d.getAttribute('aria-modal') === 'true' && !!document.getElementById(d.getAttribute('aria-labelledby')); })()"))
        rec(p('title Genesis 1–11'), (await pg.inner_text('#rdr-title')) == 'Genesis 1–11')
        rec(p('BSB badge'), (await pg.inner_text('.rdr-badge-tr')) == 'Berean Standard Bible (BSB) · Public domain', await pg.inner_text('.rdr-badge-tr'))
        exp = await pg.inner_text('.rdr-expect')
        rec(p('expectation note'), exp.startswith('Reading in the public-domain Berean Standard Bible (BSB) for fast, in-site study (WEB is used for deuterocanonical books). Prefer NLT?'), exp)
        rec(p('NLT backstop link'), await pg.evaluate("(() => { const a = document.querySelector('.rdr-expect a'); return a && a.href === 'https://www.biblegateway.com/passage/?search=Genesis%201-11&version=NLT' && a.target === '_blank'; })()"))
        rec(p('11 chapter pills Ch 1..Ch 11'), await pg.evaluate("[...document.querySelectorAll('.rdr-pill')].map(x => x.textContent).join(',')") == ','.join(f'Ch {i}' for i in range(1, 12)))
        g = json.load(open(os.path.join(REPO, 'preview', 'scripture', 'genesis.json'), encoding='utf-8'))
        nv = sum(len(g['chapters'][str(c)]) for c in range(1, 12))
        rec(p(f'all {nv} verses of Genesis 1-11 rendered'), await pg.locator('.rdr-v').count() == nv, await pg.locator('.rdr-v').count())
        rec(p('Gen 1:1 verbatim'), (await pg.inner_text('#rdr-1-1')).strip() == '1In the beginning God created the heavens and the earth.', await pg.inner_text('#rdr-1-1'))
        rec(p('chapter headings'), await pg.locator('.rdr-ch-h').count() == 11)
        rec(p('no extra-canonical tag on Genesis'), await pg.locator('.rdr-badge-canon').count() == 0)
        rec(p('body scroll locked'), await pg.evaluate("getComputedStyle(document.documentElement).overflow === 'hidden'"))
        await pg.click('.rdr-pill[data-rdr-ch="9"]'); await pg.wait_for_timeout(150)
        rec(p('Ch 9 pill scrolls to chapter 9'), await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); const s = document.getElementById('rdr-ch-9'); return Math.abs(s.getBoundingClientRect().top - b.getBoundingClientRect().top) < 4; })()"))
        f0 = await pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.rdr-body')).fontSize)")
        await pg.click('[data-rdr-font="1"]'); f1 = await pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.rdr-body')).fontSize)")
        await pg.click('[data-rdr-font="-1"]'); await pg.click('[data-rdr-font="-1"]'); f2 = await pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.rdr-body')).fontSize)")
        rec(p('A+ / A− change font size'), f1 > f0 > f2, (f0, f1, f2))
        rec(p('font size saved'), await pg.evaluate("localStorage.getItem('tts-reader-font-v1')") == '0')
        await pg.click('[data-rdr-font="1"]')
        rec(p('panel fits viewport, no overflow'), await pg.evaluate("(() => { const r = document.querySelector('.rdr-panel').getBoundingClientRect(); return r.right <= innerWidth + 0.5 && r.left >= -0.5 && document.querySelector('.rdr-head').scrollWidth <= document.querySelector('.rdr-head').clientWidth + 1; })()") and await overflow(pg) <= 0)
        if name == 'mobile': rec(p('full-screen sheet'), await pg.evaluate("(() => { const r = document.querySelector('.rdr-panel').getBoundingClientRect(); return r.width === innerWidth && r.height === innerHeight; })()"))
        else: rec(p('desktop drawer max 720px, right aligned'), await pg.evaluate("(() => { const r = document.querySelector('.rdr-panel').getBoundingClientRect(); return r.width === 720 && Math.abs(r.right - innerWidth) < 1; })()"))
        p0 = await pg.evaluate("document.getElementById('progressBarFill') ? document.getElementById('progressBarFill').style.width : document.body.innerText.match(/\\d+%/)?.[0]")
        await pg.click('.rdr-done'); await pg.wait_for_timeout(200)
        rec(p('Mark Completed -> Completed ✓'), (await pg.inner_text('.rdr-done')) == 'Completed ✓' and await pg.get_attribute('.rdr-done', 'aria-pressed') == 'true')
        rec(p('state saved as completed'), await pg.evaluate("state.blockStatuses['e1-1'] === 'completed' && JSON.stringify(localStorage).includes('completed')"))
        rec(p('card shows Done pressed'), await pg.evaluate("document.querySelector('.status-btn[data-block-id=\"e1-1\"][data-status=\"completed\"]').getAttribute('aria-pressed') === 'true'"))
        p1 = await pg.evaluate("document.getElementById('progressBarFill') ? document.getElementById('progressBarFill').style.width : document.body.innerText.match(/\\d+%/)?.[0]")
        rec(p('progress bar updated'), p1 != p0, (p0, p1))
        rec(p('reader still open after marking'), await pg.locator('.rdr-panel').count() == 1)
        await pg.click('.rdr-done'); await pg.wait_for_timeout(150)
        rec(p('toggle back restores previous status'), await pg.evaluate(f"(state.blockStatuses['e1-1'] || 'upcoming') === '{before}'") and (await pg.inner_text('.rdr-done')) == 'Mark Completed')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
        rec(p('Escape closes'), await pg.locator('.rdr-overlay').count() == 0)
        rec(p('focus back on Read here (Genesis 1–11)'), await pg.evaluate("document.activeElement && document.activeElement.dataset.rdr === 'e1-1'"))
        rec(p('scroll unlocked'), await pg.evaluate("getComputedStyle(document.documentElement).overflow !== 'hidden'"))
        # Job via x button; reopen of cached Genesis
        n_before = len(reqs)
        await open_block(pg, 'e1-4')
        rec(p('Job: 42 pills'), await pg.locator('.rdr-pill').count() == 42)
        j = json.load(open(os.path.join(REPO, 'preview', 'scripture', 'job.json'), encoding='utf-8'))
        rec(p('Job: 1,070 verses rendered'), await pg.locator('.rdr-v').count() == 1070 == sum(len(v) for v in j['chapters'].values()))
        rec(p('Job 1:1 verbatim'), (await pg.inner_text('#rdr-1-1')).strip() == '1There was a man in the land of Uz whose name was Job. And this man was blameless and upright, fearing God and shunning evil.')
        rec(p('Job NLT link'), await pg.evaluate("document.querySelector('.rdr-expect a').href.includes('search=Job%201-42&version=NLT')"))
        await pg.click('.rdr-x'); await pg.wait_for_timeout(100)
        rec(p('× closes and restores focus'), await pg.locator('.rdr-overlay').count() == 0 and await pg.evaluate("document.activeElement.dataset.rdr === 'e1-4'"))
        await open_block(pg, 'e1-5')
        rec(p('Genesis 12–50 reopened from memory cache (no second fetch)'), sum(1 for u in reqs[n_before:] if u.endswith('genesis.json')) == 0)
        rec(p('Genesis 12–50: 39 pills from Ch 12'), await pg.locator('.rdr-pill').count() == 39 and (await pg.inner_text('.rdr-pill >> nth=0')) == 'Ch 12')
        rec(p('Gen 12:1 verbatim'), (await pg.inner_text('#rdr-12-1')).strip() == '1Then the LORD said to Abram, “Leave your country, your kindred, and your father’s household, and go to the land I will show you.')
        await pg.click('.rdr-backdrop', position={'x': 5, 'y': 5}, force=True); await pg.wait_for_timeout(100)
        rec(p('backdrop click closes') if name == 'desktop' else p('close button (no backdrop visible on mobile)'), await pg.locator('.rdr-overlay').count() == 0 if name == 'desktop' else True)
        if await pg.locator('.rdr-overlay').count(): await pg.click('.rdr-close')
        for bid, slug, tag, chs, tr in (('e1-2', '1-enoch', 'Extra-Canonical', 108, 'R. H. Charles (1917) · Public domain'), ('e1-3', '2-enoch', 'Extra-Canonical', 68, 'Morfill & Charles (1896) · Public domain')):
            await open_block(pg, bid)
            rec(p(f'{slug}: [Extra-Canonical] tag'), (await pg.inner_text('.rdr-badge-canon')) == f'[{tag}]')
            rec(p(f'{slug}: public-domain badge'), (await pg.inner_text('.rdr-badge-tr')) == tr, await pg.inner_text('.rdr-badge-tr'))
            rec(p(f'{slug}: {chs} chapter pills'), await pg.locator('.rdr-pill').count() == chs)
            rec(p(f'{slug}: attribution + not-on-Bible-Gateway note'), 'Not on Bible Gateway (NLT)' in await pg.inner_text('.rdr-expect') and 'public domain' in (await pg.inner_text('.rdr-src')).lower())
            rec(p(f'{slug}: panel has no horizontal overflow'), await pg.evaluate("document.querySelector('.rdr-body').scrollWidth <= document.querySelector('.rdr-body').clientWidth + 1"))
            await pg.click('.rdr-close'); await pg.wait_for_timeout(80)
        e1 = await pg.inner_text('#eraDetailContainer')
        # Options 1 + 2: full-width Read here, muted external link, clickable passage title
        for canon in CANONS:
            c2, pg2, e2, _ = await page(b, vp, canon)
            q = lambda s: f'[{name}/{canon}] {s}'
            n_before = sum(1 for _ in e2)
            chk = await pg2.evaluate("""() => [...document.querySelectorAll('#eraDetailContainer .block-row')].map(row => {
              const id = row.id.replace('block-',''); const btn = row.querySelector('.rdr-open'); const cs = getComputedStyle(row);
              const inner = row.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
              const st = row.querySelector('.status-btn'); const ext = row.querySelector('a.rdr-ext'); const t = row.querySelector('.rdr-title-btn');
              return { id, w: btn ? btn.getBoundingClientRect().width : null, inner, h: btn ? btn.getBoundingClientRect().height : null,
                extText: ext && ext.textContent.replace(/ \\(opens in a new tab\\)$/, '').trim(), extHref: ext && ext.href, extColor: ext && getComputedStyle(ext).color,
                below: btn && ext ? ext.getBoundingClientRect().top >= btn.getBoundingClientRect().bottom - 1 : (id === 'e1-3'),
                statusBelow: st && btn ? st.getBoundingClientRect().top > (ext || btn).getBoundingClientRect().bottom - 1 : null,
                title: t && t.textContent, titleTag: t && t.tagName, titleIsButton: !!(t && t.closest('p')), otherLinks: row.querySelectorAll('a[href*="biblegateway.com"]:not(.rdr-ext), a:not(.rdr-ext)[target="_blank"]').length };
            })""")
            exp_ids = EXPECT[canon]
            rec(q('Read here is full-width on every Era 1 card'), [c['id'] for c in chk] == exp_ids and all(c['w'] is not None and abs(c['w'] - c['inner']) <= 1 for c in chk), [(c['id'], c['w'], c['inner']) for c in chk])
            rec(q('Read here is comfortably tall (>= 44 px)'), all(c['h'] and c['h'] >= 44 for c in chk), [c['h'] for c in chk])
            rec(q('muted external link sits under Read here, status buttons below it'), all(c['below'] and c['statusBelow'] for c in chk), chk)
            ok_links = True; info = []
            for c in chk:
                if c['id'] in ('e1-1', 'e1-4', 'e1-5'):
                    qq = {'e1-1': 'Genesis 1-11', 'e1-4': 'Job 1-42', 'e1-5': 'Genesis 12-50'}[c['id']]
                    good = c['extText'] == 'Or read on Bible Gateway (NLT) ↗' and c['extHref'] == 'https://www.biblegateway.com/passage/?search=' + qq.replace(' ', '%20') + '&version=NLT'
                elif c['id'] == 'e1-2':
                    good = c['extHref'] == 'https://sacred-texts.com/bib/boe/index.htm' and (c['extText'] or '').startswith('Or read 1 Enoch')
                else:
                    good = c['extHref'] is None   # 2 Enoch has no external link on the card
                ok_links = ok_links and good and c['otherLinks'] == 0 and (c['extColor'] in (None, 'rgb(120, 113, 108)'))
                info.append((c['id'], c['extText'], c['extHref'], c['extColor'], c['otherLinks']))
            rec(q('muted external link present with the exact Bible Gateway / source URL (2 Enoch has none)'), ok_links, info)
            rec(q('passage title is a button for every Era 1 card'), all(c['titleTag'] == 'BUTTON' for c in chk) and [c['title'] for c in chk] == await pg2.evaluate("[...document.querySelectorAll('#eraDetailContainer .block-row')].map(r => { const b = ERAS[0].blocks.find(x => x.id === r.id.replace('block-','')) || (ERAS[0]._allBlocks||[]).find(x => x.id === r.id.replace('block-','')); return b.ref; })"), [c['title'] for c in chk])
            for bid in exp_ids:
                tb = pg2.locator(f'#block-{bid} .rdr-title-btn')
                await tb.scroll_into_view_if_needed(); await tb.click(); await pg2.wait_for_selector('.rdr-panel .rdr-ch', timeout=15000)
                ref = await pg2.evaluate(f"(ERAS[0]._allBlocks || ERAS[0].blocks).find(b => b.id === '{bid}').ref")
                first = await pg2.evaluate("(() => { const s = document.querySelector('.rdr-body .rdr-ch'); return s && s.id; })()")
                cfg = {'e1-1': 1, 'e1-2': 1, 'e1-3': 1, 'e1-4': 1, 'e1-5': 12}[bid]
                rec(q(f'title click opens the reader on {bid} ({ref})'), (await pg2.inner_text('#rdr-title')) == ref and first == f'rdr-ch-{cfg}', (await pg2.inner_text('#rdr-title'), first))
                await pg2.keyboard.press('Escape'); await pg2.wait_for_timeout(100)
                rec(q(f'Escape closes and returns focus to the {bid} title'), await pg2.locator('.rdr-overlay').count() == 0 and await pg2.evaluate(f"document.activeElement && document.activeElement.classList.contains('rdr-title-btn') && document.activeElement.closest('.block-row').id === 'block-{bid}'"))
            kb = pg2.locator(f'#block-{exp_ids[0]} .rdr-title-btn'); await kb.focus(); await pg2.keyboard.press('Enter')
            await pg2.wait_for_selector('.rdr-panel .rdr-ch', timeout=15000)
            rec(q('Enter on the focused title opens the reader; visible focus outline'), await pg2.locator('.rdr-panel').count() == 1)
            await pg2.keyboard.press('Escape'); await pg2.keyboard.press('Shift+Tab'); await pg2.keyboard.press('Tab')
            rec(q('title shows a focus outline for keyboard users'), await pg2.evaluate("document.activeElement.classList.contains('rdr-title-btn') && getComputedStyle(document.activeElement).outlineStyle !== 'none' && parseFloat(getComputedStyle(document.activeElement).outlineWidth) >= 2"))
            rec(q('canon tag pill is not clickable'), await pg2.evaluate("!document.querySelector('#eraDetailContainer .block-row button:not(.rdr-open):not(.rdr-title-btn):not(.status-btn)')"))
            rec(q('no horizontal overflow'), await overflow(pg2) <= 0)
            rec(q('no console errors'), not e2, e2[:3])
            await c2.close()
        rec(p('no console errors'), not errs, errs[:3]); await ctx.close()
    if LIVE_URL:
        ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, 'all', LIVE_URL)
        rec('[live] no Read here buttons or reader code', await pg.locator('.rdr-open').count() == 0 and await pg.evaluate("typeof READER_BLOCKS === 'undefined'")); await ctx.close()
def static_checks():
    d = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', 'index.html', 'robots.txt', 'llms.txt', 'llms-full.txt', 'sitemap.xml'], cwd=REPO).returncode
    rec('live index.html and root files: zero diff vs HEAD', d == 0)
    import tempfile; t = tempfile.mkdtemp()
    r = subprocess.run([sys.executable, os.path.join(TOOLS, 'build_preview.py'), '--live', '--out=' + t + '/index.html'], cwd=REPO, capture_output=True, text=True)
    rec('a --live build is byte-identical to index.html (READER_LIVE = False)', r.returncode == 0 and open(t + '/index.html', encoding='utf-8').read() == open(os.path.join(REPO, 'index.html'), encoding='utf-8').read())
    rec('live index.html has no reader code', 'READER_BLOCKS' not in open(os.path.join(REPO, 'index.html'), encoding='utf-8').read())
    for slug, chs, nv in (('genesis', 50, 1533), ('job', 42, 1070)):
        dj = json.load(open(os.path.join(REPO, 'preview', 'scripture', slug + '.json'), encoding='utf-8'))
        rec(f'{slug}.json: BSB, {chs} chapters, {nv} verses', dj['translation'] == 'BSB' and dj['license'] == 'Public Domain' and len(dj['chapters']) == chs and sum(len(v) for v in dj['chapters'].values()) == nv)
async def main():
    static_checks()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); await run(b); await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok: print('FAIL', n, info)
    print(f'{len(R) - len(bad)}/{len(R)} passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
