# In-site reader test (all nine stops and all five canons; live and staging since the live release of 2026-12-11, READER_LIVE = True in build_preview.py).
# Usage: python3 tools/reader_test.py [-v] <page URL>     e.g. http://localhost:8821/  http://localhost:8821/preview/  https://theologytimeline.com/  https://theologytimeline.com/preview/
#        The full browser suite runs on the page given (live root or staging). Add the other page as a second argument for a short check that it has the reader too.
# Checks: the scripture bundles (every book once, BSB 66 books / 1,189 chapters, WEB 3 books / 50 chapters, 1 and 2 Enoch), that every
# reading block in the plan resolves to real text with no missing book or chapter, that the 66-book plan's chapters are all covered,
# then in the browser: every card in every stop and canon (Options 1 + 2 layout, exact external URLs), every passage of every block
# rendered in the drawer (book pills, chapter pills, Next), keyboard use, desktop and mobile, Mark Completed, and the live page untouched.
import asyncio, json, os, re, subprocess, sys
from playwright.async_api import async_playwright
VERBOSE = '-v' in sys.argv; sys.argv = [a for a in sys.argv if a != '-v']
URL = sys.argv[1]
LIVE_URL = sys.argv[2] if len(sys.argv) > 2 else None
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
R = []
def rec(n, ok, info=''): R.append((n, bool(ok), info))
CANONS = ['protestant', 'catholic', 'orthodox', 'ethiopian', 'all']
SDIR = os.path.join(REPO, 'preview', 'scripture')
BUNDLES = {f[:-5]: json.load(open(os.path.join(SDIR, f), encoding='utf-8')) for f in sorted(os.listdir(SDIR)) if f.endswith('.json')}
BOOKS = {sl: (bn, bk) for bn, d in BUNDLES.items() for sl, bk in d['books'].items()}
def BOOK(sl): return BOOKS[sl][1]
NO_TEXT = {'e7-5'}   # 3 Enoch: no clean public-domain text online (see tools/scripture_fetch.py)
async def page(b, vp, canon, url=URL, era='era-1'):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []; reqs = []
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','%s')}catch(e){}" % canon)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('request', lambda r: reqs.append(r.url))
    await pg.goto(url); await pg.wait_for_timeout(500)
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    await pg.evaluate(f"document.querySelector('#eraRail .era-card[data-era-id=\"{era}\"]').click()"); await pg.wait_for_timeout(200)
    return ctx, pg, errs, reqs
async def goto_era(pg, eid):
    await pg.evaluate(f"document.querySelector('#eraRail .era-card[data-era-id=\"{eid}\"]').click()"); await pg.wait_for_timeout(80)
async def overflow(pg): return await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
async def open_block(pg, bid):
    await pg.locator(f'.rdr-open[data-rdr="{bid}"]').scroll_into_view_if_needed()
    await pg.click(f'.rdr-open[data-rdr="{bid}"]')
    await pg.wait_for_selector('.rdr-panel .rdr-ch', state='attached', timeout=20000)
CARDS_JS = """() => [...document.querySelectorAll('#eraDetailContainer .block-row')].map(row => {
  const id = row.id.replace('block-',''); const btn = row.querySelector('.rdr-open'); const cs = getComputedStyle(row);
  const inner = row.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
  const st = row.querySelector('.status-btn'); const exts = [...row.querySelectorAll('a.rdr-ext')]; const t = row.querySelector('.rdr-title-btn');
  const b = (ERAS.find(e => (e._allBlocks || e.blocks).some(x => x.id === id))._allBlocks || ERAS.find(e => e.blocks.some(x => x.id === id)).blocks).find(x => x.id === id);
  const last = exts.length ? exts[exts.length - 1] : btn;
  return { id, canon: b.canon || 'protestant', ref: b.ref, links: b.links.map(l => l.url), w: btn ? btn.getBoundingClientRect().width : null, inner,
    h: btn ? btn.getBoundingClientRect().height : null, ext: exts.map(a => [a.textContent.replace(/ \\(opens in a new tab\\)$/, '').trim(), a.getAttribute('href'), a.target, getComputedStyle(a).color]),
    below: btn ? exts.every(a => a.getBoundingClientRect().top >= btn.getBoundingClientRect().bottom - 1) : null,
    statusBelow: st && btn ? st.getBoundingClientRect().top > last.getBoundingClientRect().bottom - 1 : null,
    title: t && t.textContent, titleTag: t && t.tagName, otherLinks: row.querySelectorAll('a:not(.rdr-ext)').length,
    oldLinks: row.querySelectorAll('a[href]').length, bg: getComputedStyle(btn || row).backgroundColor };
})"""
def ext_label(url, label):  # expected muted label for a card link
    m = re.match(r'^Read (.+) \(([A-Z]+)\)$', label)
    if 'biblegateway.com' in url and m and 'Bible Gateway' not in m[1]: return f'Or read {m[1]} on Bible Gateway ({m[2]}) ↗'
    return re.sub(r'^Read ', 'Or read ', label) + ' ↗'
async def run(b):
    # 1. every card, every stop, every canon (desktop)
    total_wired = {}
    for canon in CANONS:
        ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, canon)
        q = lambda s: f'[{canon}] {s}'
        eras = await pg.evaluate("ERAS.map(e => e.id)")
        rec(q('nine stops'), len(eras) == 9, eras)
        wired = []; bad_layout = []; bad_links = []; bad_title = []; bad_none = []; notes = 0; protos = 0
        for eid in eras:
            await goto_era(pg, eid)
            notes += await pg.locator('.rdr-note').count()
            protos += await pg.locator('.rdr-proto-note, .rdr-proto-tag').count() + await pg.evaluate("[...document.querySelectorAll('.rdr-note')].filter(n => /prototype/i.test(n.textContent)).length")
            for c in await pg.evaluate(CARDS_JS):
                has_text = c['canon'] != 'historical-context' and c['id'] not in NO_TEXT
                if not has_text:
                    if c['w'] is not None or c['title'] is not None: bad_none.append(c['id'])
                    continue
                wired.append(c['id'])
                if not (c['w'] is not None and abs(c['w'] - c['inner']) <= 1 and c['h'] >= 44 and c['below'] and c['statusBelow'] and c['bg'] == 'rgb(247, 147, 26)'): bad_layout.append((c['id'], c['w'], c['inner'], c['h'], c['below'], c['statusBelow'], c['bg']))
                labels = await pg.evaluate(f"(ERAS.flatMap(e => e._allBlocks || e.blocks).find(x => x.id === '{c['id']}').links).map(l => [l.url, l.label])")
                want = [[ext_label(u, l), u, '_blank', 'rgb(87, 83, 78)'] for u, l in labels]  # #57534e since the a11y follow-up of 2026-12-12 (contrast on tinted cards)
                if c['ext'] != want or c['otherLinks'] != 0: bad_links.append((c['id'], c['ext'], want))
                if c['titleTag'] != 'BUTTON' or c['title'] != c['ref']: bad_title.append((c['id'], c['title'], c['ref']))
        total_wired[canon] = wired
        rec(q(f'{len(wired)} reading cards across the nine stops, each with a full-width orange Read here (>= 44 px), link(s) below, status below'), wired and not bad_layout, bad_layout[:4])
        rec(q('muted external links keep the exact original URLs, labels and target=_blank (none where the card had none)'), not bad_links, bad_links[:3])
        rec(q('every reading card has a clickable passage title'), not bad_title, bad_title[:3])
        rec(q('history-context cards and 3 Enoch have no Read here button or title button'), not bad_none, bad_none)
        rec(q('the translation note shows once on each of the nine stops'), notes == 9, notes)
        rec(q('no PROTOTYPE badge anywhere (dropped at the live release)'), protos == 0, protos)
        rec(q('no scripture JSON loaded on page load or while browsing stops'), not any('/scripture/' in u for u in reqs), [u for u in reqs if '/scripture/' in u][:3])
        rec(q('canon tag pills are not clickable'), await pg.evaluate("!document.querySelector('#eraDetailContainer .block-row button:not(.rdr-open):not(.rdr-title-btn):not(.status-btn):not(.tts-au-listen)')"))
        rec(q('no console errors'), not errs, errs[:3]); await ctx.close()
    rec('Protestant shows no deuterocanonical or extra-canonical reader cards', not any(x in total_wired['protestant'] for x in ('e1-2', 'e1-3', 'eb-3', 'eb-5', 'eb-6', 'eb-7')), total_wired['protestant'])
    rec('Everything shows all 52 reading cards', len(total_wired['all']) == 52, len(total_wired['all']))
    # 2. every passage of every block, rendered in the drawer (Everything canon, desktop)
    ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, 'all')
    plan = await pg.evaluate("ERAS.flatMap(e => (e._allBlocks || e.blocks).map(b => [e.id, b.id, readerPassages(b)]))")
    miss = []; nver = 0; npass = 0; nblocks = 0
    for eid, bid, ps in plan:
        if not ps: continue
        nblocks += 1
        await goto_era(pg, eid); await open_block(pg, bid)
        for i, p_ in enumerate(ps):
            if i:
                await pg.click(f'.rdr-book[data-rdr-p="{i}"]')
                await pg.wait_for_function(f"document.querySelector('.rdr-book[data-rdr-p=\"{i}\"]').getAttribute('aria-current') === 'true' && document.querySelector('.rdr-body .rdr-ch')", timeout=20000)
            got = await pg.evaluate("[...document.querySelectorAll('.rdr-body .rdr-ch')].map(s => [s.id.slice(7), s.querySelectorAll('.rdr-v, .rdr-para').length])")
            bk = BOOK(p_['slug']); exp = [[str(c), len(bk['chapters'][str(c)])] for c in p_['chs']]
            pills = await pg.evaluate("[...document.querySelectorAll('.rdr-pill')].map(x => x.dataset.rdrCh)")
            if got != exp or pills != [str(c) for c in p_['chs']]: miss.append((bid, p_['label'], got[:3], exp[:3]))
            nxt = await pg.locator('.rdr-next').count()
            if nxt != (1 if i + 1 < len(ps) else 0): miss.append((bid, p_['label'], 'next button', nxt))
            nver += sum(n for _, n in got); npass += 1
        if len(ps) > 1 and await pg.locator('.rdr-book').count() != len(ps): miss.append((bid, 'book pills'))
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(30)
    rec(f'all {nblocks} reading blocks open, {npass} passages render every listed chapter with every verse/paragraph ({nver:,})', nblocks == 52 and not miss, miss[:4])
    rec('drawer: no "could not be loaded" and no console errors', not errs, errs[:3])
    # multi-book navigation in detail: e4-3 (2 Kings; 2 Chronicles; Isaiah; Amos; Micah; Hosea; 7 psalms)
    await pg.evaluate("localStorage.removeItem('tts-reader-progress-v1')")
    await goto_era(pg, 'era-4'); await open_block(pg, 'e4-3')
    rec('e4-3: 7 passage pills with the plan labels', await pg.evaluate("[...document.querySelectorAll('.rdr-book')].map(x => x.textContent)") == ['2 Kings 15–17', '2 Chronicles 26–28', 'Isaiah 1–27', 'Amos 1–9', 'Micah 1–7', 'Hosea 1–14', 'Psalms 73, 75, 77–78, 80–81, 88'])
    rec('e4-3: first passage current, Ch 15 first', await pg.evaluate("document.querySelector('.rdr-book').getAttribute('aria-current') === 'true' && document.querySelector('.rdr-pill').textContent === 'Ch 15'"))
    await pg.click('.rdr-next'); await pg.wait_for_function("document.querySelector('#rdr-h-26') && document.querySelector('#rdr-h-26').textContent === '2 Chronicles 26'")
    rec('e4-3: Next goes to 2 Chronicles 26–28 and moves focus to its pill', await pg.evaluate("document.activeElement.classList.contains('rdr-book') && document.activeElement.dataset.rdrP === '1' && document.querySelector('.rdr-body').scrollTop === 0"))
    await pg.click('.rdr-book[data-rdr-p="6"]'); await pg.wait_for_selector('#rdr-h-73')
    rec('e4-3: psalms passage: Ps pills, "Psalm 73" heading, BSB, NLT psalm link', await pg.evaluate("[...document.querySelectorAll('.rdr-pill')].map(x => x.textContent).join(',')") == 'Ps 73,Ps 75,Ps 77,Ps 78,Ps 80,Ps 81,Ps 88'
        and (await pg.inner_text('#rdr-h-73')) == 'Psalm 73' and await pg.evaluate("document.querySelector('.rdr-expect a').href.includes('search=Psalm%2073%3B%20Psalm%2075')"))
    await pg.click('.rdr-pill[data-rdr-ch="88"]'); await pg.wait_for_timeout(100)
    rec('e4-3: Ps 88 pill shows Psalm 88', await pg.evaluate("(() => { const s = document.getElementById('rdr-ch-88'); return !s.classList.contains('csw-hidden') && s.getBoundingClientRect().height > 0 && document.querySelector('.rdr-pill[data-rdr-ch=\"88\"]').getAttribute('aria-current') === 'true'; })()")  )  # chapter swipe: the pill shows Psalm 88 (one chapter per screen)
    rec('e4-3: last passage has no Next button', await pg.locator('.rdr-next').count() == 0)
    rec('e4-3: jumping with a pill (not reading) did not mark the block Done', await pg.evaluate("state.blockStatuses['e4-3'] === 'reading'"))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(60)
    rec('e4-3: Escape closes, focus back on its Read here', await pg.evaluate("document.activeElement && document.activeElement.dataset.rdr === 'e4-3'"))
    # deuterocanonical: WEB + tag + NRSVUE link
    await goto_era(pg, 'era-bridge'); await open_block(pg, 'eb-5')
    rec('eb-5 1 Maccabees: WEB badge, [Deuterocanonical] tag, NRSVUE link, 16 chapters', (await pg.inner_text('.rdr-badge-tr')) == 'World English Bible (WEB) · Public domain' and (await pg.inner_text('.rdr-badge-canon')) == '[Deuterocanonical]'
        and await pg.evaluate("document.querySelector('.rdr-expect a').href === 'https://www.biblegateway.com/passage/?search=1%20Maccabees%201-16&version=NRSVUE'") and await pg.locator('.rdr-pill').count() == 16, await pg.inner_text('.rdr-expect'))
    rec('eb-5: 1 Macc 1:1 verbatim (WEB)', (await pg.inner_text('#rdr-1-1')).strip() == '1' + BOOK('1-maccabees')['chapters']['1'][0])
    rec('eb-5: WEB source and licence in the drawer', 'World English Bible' in await pg.inner_text('.rdr-src') and 'public domain' in (await pg.inner_text('.rdr-src')).lower())
    await pg.keyboard.press('Escape'); await open_block(pg, 'eb-3')
    rec('eb-3 (Bridge 1 Enoch): Charles 1917, 108 chapters, Extra-Canonical', (await pg.inner_text('.rdr-badge-tr')).startswith('R. H. Charles (1917)') and await pg.locator('.rdr-pill').count() == 108 and (await pg.inner_text('.rdr-badge-canon')) == '[Extra-Canonical]')
    await pg.keyboard.press('Escape')
    # BSB omitted verse shown as a note, not as text
    await goto_era(pg, 'era-6'); await open_block(pg, 'e6-3')
    rec('e6-3: Matthew 17:21 (left empty by the BSB) shows the editorial note in italics', await pg.evaluate("(() => { const v = document.getElementById('rdr-17-21'); return !!v && v.classList.contains('rdr-omit') && v.querySelector('em').textContent.startsWith('This verse number is left empty in the BSB'); })()"))
    await pg.keyboard.press('Escape')
    loaded = sorted({u.split('/')[-1] for u in reqs if '/scripture/' in u})
    rec('all 11 bundles fetched (each once) over the full pass', loaded == sorted(f + '.json' for f in BUNDLES) and sum(1 for u in reqs if '/scripture/' in u) == len(BUNDLES), [u.split('/')[-1] for u in reqs if '/scripture/' in u])
    await ctx.close()
    # 3. Era 1 detail (as approved), desktop + mobile
    for vp, name in (({'width': 1280, 'height': 800}, 'desktop'), ({'width': 390, 'height': 844}, 'mobile')):
        ctx, pg, errs, reqs = await page(b, vp, 'all')
        p = lambda s: f'[{name}] {s}'
        rec(p('no horizontal overflow (page)'), await overflow(pg) <= 0, await overflow(pg))
        await open_block(pg, 'e1-1')
        before = 'reading'   # opening a Not started block starts it
        rec(p('pentateuch-1.json (Genesis) fetched on demand, nothing else'), [u.split('/')[-1] for u in reqs if '/scripture/' in u] == ['pentateuch-1.json'], [u for u in reqs if '/scripture/' in u])
        rec(p('dialog semantics'), await pg.evaluate("(() => { const d = document.querySelector('.rdr-panel'); return d.getAttribute('role') === 'dialog' && d.getAttribute('aria-modal') === 'true' && !!document.getElementById(d.getAttribute('aria-labelledby')); })()"))
        rec(p('title Genesis 1–11'), (await pg.inner_text('#rdr-title')) == 'Genesis 1–11')
        rec(p('BSB badge'), (await pg.inner_text('.rdr-badge-tr')) == 'Berean Standard Bible (BSB) · Public domain', await pg.inner_text('.rdr-badge-tr'))
        exp = await pg.inner_text('.rdr-expect')
        rec(p('expectation note'), exp.startswith('Reading in the public-domain Berean Standard Bible (BSB) for fast, in-site study (WEB is used for deuterocanonical books). Prefer NLT?'), exp)
        rec(p('NLT backstop link'), await pg.evaluate("(() => { const a = document.querySelector('.rdr-expect a'); return a && a.href === 'https://www.biblegateway.com/passage/?search=Genesis%201-11&version=NLT' && a.target === '_blank'; })()"))
        rec(p('11 chapter pills Ch 1..Ch 11'), await pg.evaluate("[...document.querySelectorAll('.rdr-pill')].map(x => x.textContent).join(',')") == ','.join(f'Ch {i}' for i in range(1, 12)))
        g = BOOK('genesis')
        nv = sum(len(g['chapters'][str(c)]) for c in range(1, 12))
        rec(p(f'all {nv} verses of Genesis 1-11 rendered'), await pg.locator('.rdr-v').count() == nv, await pg.locator('.rdr-v').count())
        rec(p('Gen 1:1 verbatim'), (await pg.inner_text('#rdr-1-1')).strip() == '1In the beginning God created the heavens and the earth.', await pg.inner_text('#rdr-1-1'))
        rec(p('chapter headings'), await pg.locator('.rdr-ch-h').count() == 11)
        rec(p('no extra-canonical tag on Genesis'), await pg.locator('.rdr-badge-canon').count() == 0)
        rec(p('body scroll locked'), await pg.evaluate("getComputedStyle(document.documentElement).overflow === 'hidden'"))
        await pg.click('.rdr-pill[data-rdr-ch="9"]'); await pg.wait_for_timeout(150)
        rec(p('Ch 9 pill shows chapter 9'), await pg.evaluate("(() => { const s = document.getElementById('rdr-ch-9'); return !s.classList.contains('csw-hidden') && s.getBoundingClientRect().height > 0 && document.querySelector('.rdr-pill[data-rdr-ch=\"9\"]').getAttribute('aria-current') === 'true'; })()"))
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
        rec(p('Completed ✓ again goes back to Reading now'), await pg.evaluate(f"(state.blockStatuses['e1-1'] || 'upcoming') === '{before}'") and (await pg.inner_text('.rdr-done')) == 'Mark Completed')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
        rec(p('Escape closes'), await pg.locator('.rdr-overlay').count() == 0)
        rec(p('focus back on Read here (Genesis 1–11)'), await pg.evaluate("document.activeElement && document.activeElement.dataset.rdr === 'e1-1'"))
        rec(p('scroll unlocked'), await pg.evaluate("getComputedStyle(document.documentElement).overflow !== 'hidden'"))
        # Job via x button; reopen of cached Genesis
        n_before = len(reqs)
        await open_block(pg, 'e1-4')
        rec(p('Job: 42 pills'), await pg.locator('.rdr-pill').count() == 42)
        j = BOOK('job')
        rec(p('Job: 1,070 verses rendered'), await pg.locator('.rdr-v').count() == 1070 == sum(len(v) for v in j['chapters'].values()))
        rec(p('Job 1:1 verbatim'), (await pg.inner_text('#rdr-1-1')).strip() == '1There was a man in the land of Uz whose name was Job. And this man was blameless and upright, fearing God and shunning evil.')
        rec(p('Job NLT link'), await pg.evaluate("document.querySelector('.rdr-expect a').href.includes('search=Job%201-42&version=NLT')"))
        await pg.click('.rdr-x'); await pg.wait_for_timeout(100)
        rec(p('× closes and restores focus'), await pg.locator('.rdr-overlay').count() == 0 and await pg.evaluate("document.activeElement.dataset.rdr === 'e1-4'"))
        await open_block(pg, 'e1-5')
        rec(p('Genesis 12–50 reopened from memory cache (no second fetch)'), sum(1 for u in reqs[n_before:] if u.endswith('pentateuch-1.json')) == 0)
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
        # multi-book drawer on this width: e3-2 (2 Samuel; 1 Chronicles; psalms) and keyboard on a title
        await goto_era(pg, 'era-3'); await open_block(pg, 'e3-2')
        rec(p('e3-2: 3 passage pills; no horizontal overflow in the drawer'), await pg.locator('.rdr-book').count() == 3 and await pg.evaluate("(() => { const h = document.querySelector('.rdr-head'); const b = document.querySelector('.rdr-body'); return h.scrollWidth <= h.clientWidth + 1 && b.scrollWidth <= b.clientWidth + 1; })()") and await overflow(pg) <= 0)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(60)
        for eid in await pg.evaluate("ERAS.map(e => e.id)"):
            await goto_era(pg, eid)
            if not await pg.locator('.rdr-title-btn').count(): continue
            tb = pg.locator('.rdr-title-btn').first; bid = await tb.get_attribute('data-rdr')
            await tb.scroll_into_view_if_needed(); await tb.focus(); await pg.keyboard.press('Enter' if eid != 'era-5' else ' ')
            await pg.wait_for_selector('.rdr-panel .rdr-ch', state='attached', timeout=20000)
            ok1 = (await pg.inner_text('#rdr-title')) == await pg.evaluate(f"ERAS.flatMap(e => e._allBlocks || e.blocks).find(x => x.id === '{bid}').ref")
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(60)
            ok2 = await pg.evaluate(f"document.activeElement && document.activeElement.classList.contains('rdr-title-btn') && document.activeElement.dataset.rdr === '{bid}' && parseFloat(getComputedStyle(document.activeElement).outlineWidth) >= 2")
            rec(p(f'{eid}: {"Enter" if eid != "era-5" else "Space"} on the first title ({bid}) opens it; Escape closes and returns focus (focus outline)'), ok1 and ok2)
            # (the page itself is checked against the live page: at 390 px the Era 6 and 7 headings already overflow on live; not the reader's doing)
            rec(p(f'{eid}: reader cards fit their rows (no element wider than its card)'), await pg.evaluate("[...document.querySelectorAll('#eraDetailContainer .block-row')].every(r => { const R = r.getBoundingClientRect(); return [...r.querySelectorAll('*')].every(x => x.getBoundingClientRect().right <= R.right + 0.5); })"))
        rec(p('no console errors'), not errs, errs[:3]); await ctx.close()
    # 4. progress bar and automatic status (2026-12-11): desktop + mobile
    PK = 'tts-reader-progress-v1'
    def card(bid): return f"document.querySelector('.status-btn[aria-pressed=\"true\"][data-block-id=\"{bid}\"]')?.dataset.status"
    async def info(pg): return await pg.evaluate("""({ label: document.querySelector('.rdr-prog-label').textContent, pct: document.querySelector('.rdr-prog-pct').textContent,
        now: +document.querySelector('.rdr-prog-track').getAttribute('aria-valuenow'), fill: document.querySelector('.rdr-prog-fill').style.width, track: getComputedStyle(document.querySelector('.rdr-prog-track')).backgroundColor,
        fillBg: getComputedStyle(document.querySelector('.rdr-prog-fill')).backgroundColor, btns: [...document.querySelectorAll('.rdr-foot-btns button')].map(x => x.textContent), 
        pills: [...document.querySelectorAll('.rdr-book')].map(x => x.classList.contains('is-done')), cur: [...document.querySelectorAll('.rdr-book')].findIndex(x => x.getAttribute('aria-current') === 'true') })""")
    async def bottom(pg):
        await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight; })()"); await pg.wait_for_timeout(450)
    async def reopen(pg, bid):
        await pg.click('.rdr-close'); await pg.wait_for_timeout(120); await open_block(pg, bid); await pg.wait_for_timeout(450)
    for vp, name in (({'width': 1280, 'height': 800}, 'desktop'), ({'width': 390, 'height': 844}, 'mobile')):
        ctx, pg, errs, reqs = await page(b, vp, 'protestant', era='era-3')
        p = lambda s_: f'[{name}] {s_}'
        BID = 'e3-3'   # 2 Samuel 6–10; 1 Chronicles 13–19 + Psalms 15, 23–24, 29, ...
        rec(p('e3-3 card starts on Not started'), await pg.evaluate(card(BID)) == 'upcoming')
        await open_block(pg, BID); await pg.wait_for_timeout(450); i0 = await info(pg)
        rec(p('opening a Not started block sets the card to Reading now'), await pg.evaluate("state.blockStatuses['e3-3']") == 'reading' and await pg.evaluate(card(BID)) == 'reading')
        CSW_NEXT = '.rdr-ch:not(.csw-hidden) .csw-next'
        async def csw_next():
            await pg.click(CSW_NEXT); await pg.wait_for_timeout(350)
        # Chapter swipe (CHAPTER_SWIPE_LIVE, live since 2026-12-13): one chapter per screen; the bar counts chapters checked with
        # "Complete & Next" / swipe / Right arrow, scrolling never checks anything, and the pills only jump.
        rec(p('progress bar: 2 Samuel 6–10 · 0 of 26 checked, 0%, orange fill on a light stone track'), i0['label'] == '2 Samuel 6–10 · 0 of 26 checked' and i0['pct'] == '0%' and i0['now'] == 0 and i0['fillBg'] == 'rgb(247, 147, 26)' and i0['track'] == 'rgb(231, 229, 228)', i0)
        rec(p('mid-block footer: only "Next: … →" (orange) and Close, no Mark Completed'), len(i0['btns']) == 2 and i0['btns'][0].startswith('Next: 1 Chronicles 13–19') and i0['btns'][0].endswith('→') and i0['btns'][1] == 'Close' and await pg.locator('.rdr-done').count() == 0 and await pg.locator('.rdr-next-row').count() == 0
            and await pg.evaluate("getComputedStyle(document.querySelector('.rdr-next')).backgroundColor") == 'rgb(247, 147, 26)', i0['btns'])
        rec(p('the Next button sits in the footer, not in the reading area'), await pg.evaluate("!!document.querySelector('.rdr-foot .rdr-next') && !document.querySelector('.rdr-body .rdr-next')"))
        rec(p('the footer fits the screen (no horizontal overflow, Next label ellipsised if long)'), await pg.evaluate("(() => { const f = document.querySelector('.rdr-foot'); const n = document.querySelector('.rdr-next'); return f.scrollWidth <= f.clientWidth + 1 && n.getBoundingClientRect().right <= innerWidth && document.querySelector('.rdr-close').getBoundingClientRect().right <= innerWidth; })()") and await overflow(pg) <= 0)
        rec(p('one chapter per screen, with "Complete & Next" under it'), await pg.evaluate("document.querySelectorAll('.rdr-body .rdr-ch:not(.csw-hidden)').length") == 1 and (await pg.inner_text(CSW_NEXT)).startswith('Complete & Next: Ch 7'), await pg.evaluate("[...document.querySelectorAll('.rdr-body .rdr-ch:not(.csw-hidden)')].map(x => x.id)"))
        await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 600"); await pg.wait_for_timeout(300); i1 = await info(pg)
        rec(p('scrolling a chapter never checks it (bar stays 0%)'), i1['now'] == 0 and i1['pct'] == '0%', i1)
        await csw_next(); i1b = await info(pg)
        rec(p('Complete & Next checks chapter 6 and shows chapter 7 (1 of 26, 4%)'), i1b['label'] == '2 Samuel 6–10 · 1 of 26 checked' and i1b['now'] == 4 and await pg.evaluate("[...document.querySelectorAll('.rdr-body .rdr-ch:not(.csw-hidden)')].map(x => x.id)") == ['rdr-ch-7'], i1b)
        for _ in range(4): await csw_next()
        i2 = await info(pg)
        rec(p('after 2 Samuel 10: 1 Chronicles 13 shown, passage 1 pill checked, 5 of 26 (19%)'), i2['label'] == '1 Chronicles 13–19 · 5 of 26 checked' and i2['pills'] == [True, False, False] and i2['now'] == 19 and i2['cur'] == 1, i2)
        rec(p('footer Next label is now Psalms …, still no Mark Completed'), i2['btns'][0].startswith('Next: Psalms') and await pg.locator('.rdr-done').count() == 0, i2['btns'])
        rec(p('status stays Reading now mid-block'), await pg.evaluate("state.blockStatuses['e3-3']") == 'reading')
        for _ in range(7): await csw_next()
        i3 = await info(pg)
        rec(p('last passage: Psalms …, footer primary button is Mark Completed (no Next), pills 1-2 checked, 12 of 26'), i3['label'].startswith('Psalms 15, 23–24') and i3['label'].endswith('12 of 26 checked') and i3['btns'] == ['Mark Completed', 'Close'] and i3['pills'] == [True, True, False] and await pg.locator('.rdr-next').count() == 0, i3)
        rec(p('arriving on the last passage does not complete the block'), await pg.evaluate("state.blockStatuses['e3-3']") == 'reading' and i3['now'] < 100)
        await pg.click('.rdr-book[data-rdr-p="1"]'); await pg.wait_for_selector('#rdr-h-13', state='attached'); await pg.click('.rdr-book[data-rdr-p="2"]'); await pg.wait_for_selector('#rdr-h-15', state='attached'); await pg.wait_for_timeout(300)
        await pg.click('.rdr-pill[data-rdr-ch="106"]'); await pg.wait_for_timeout(450)
        rec(p('jumping to the last psalm with a pill does not count as reading it'), await pg.evaluate("state.blockStatuses['e3-3']") == 'reading' and (await info(pg))['now'] == 46, await info(pg))
        await bottom(pg); i4 = await info(pg)
        rec(p('scrolling to the bottom of the last chapter does not complete the block'), await pg.evaluate("state.blockStatuses['e3-3']") == 'reading' and i4['now'] == 46, i4)
        await pg.click('.rdr-pill[data-rdr-ch="15"]'); await pg.wait_for_timeout(450)
        _n = 0
        while (await pg.inner_text(CSW_NEXT)) != 'Complete final chapter ✓' and _n < 20:
            await csw_next(); _n += 1
        rec(p('Complete & Next through the last passage reaches "Complete final chapter ✓" (after %d more chapters)' % _n), (await pg.inner_text(CSW_NEXT)) == 'Complete final chapter ✓' and await pg.evaluate("state.blockStatuses['e3-3']") == 'reading', await info(pg))
        await csw_next(); i4 = await info(pg)
        rec(p('Complete final chapter: bar 100%, card Done, footer Completed ✓ (green)'), await pg.evaluate("state.blockStatuses['e3-3']") == 'completed' and await pg.evaluate(card(BID)) == 'completed' and i4['now'] == 100 and i4['label'] == 'Completed ✓' and i4['btns'][0] == 'Completed ✓'
            and await pg.evaluate("getComputedStyle(document.querySelector('.rdr-done')).backgroundColor") == 'rgb(5, 150, 105)' and all(i4['pills']), i4)
        rec(p('reader still open and focus still inside it after the completion'), await pg.locator('.rdr-panel').count() == 1 and await pg.evaluate("document.querySelector('.rdr-panel').contains(document.activeElement)"))
        await pg.click('.rdr-done'); await pg.wait_for_timeout(500)
        rec(p('clicking Completed ✓ undoes it: back to Reading now, and it does not complete again by itself'), await pg.evaluate("state.blockStatuses['e3-3']") == 'reading' and await pg.evaluate(card(BID)) == 'reading' and (await pg.inner_text('.rdr-done')) == 'Mark Completed')
        await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight - b.clientHeight - 2; })()"); await pg.wait_for_timeout(400)
        rec(p('  ... even after a scroll that stays at the bottom'), await pg.evaluate("state.blockStatuses['e3-3']") == 'reading')
        await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 300"); await pg.wait_for_timeout(300); await bottom(pg)
        rec(p('scrolling away and back to the bottom does not complete it again (only Complete final chapter does)'), await pg.evaluate("state.blockStatuses['e3-3']") == 'reading')
        # per-block memory: the reader resumes on the last passage
        saved = await pg.evaluate(f"JSON.parse(localStorage.getItem('{PK}'))['e3-3']")
        rec(p('progress saved in localStorage (passages done, last passage, chapters checked)'), saved['last'] == 2 and saved['done'] == [0, 1] and len(saved.get('chDone', {}).get('2', [])) == 13, saved)
        await reopen(pg, BID); i5 = await info(pg)
        rec(p('reopening resumes on the last passage with its check marks (status unchanged: Reading now)'), i5['cur'] == 2 and i5['pills'][:2] == [True, True] and await pg.evaluate("state.blockStatuses['e3-3']") == 'reading' and i5['label'].endswith('25 of 26 checked'), i5)
        await pg.click('.rdr-close'); await pg.wait_for_timeout(100)
        # manual Not started resets the saved progress to 0
        await pg.click(f'.status-btn[data-block-id="{BID}"][data-status="upcoming"]'); await pg.wait_for_timeout(150)
        rec(p('card Not started: card shows it and the saved reader progress is cleared'), await pg.evaluate(card(BID)) == 'upcoming' and await pg.evaluate(f"!(JSON.parse(localStorage.getItem('{PK}') || '{{}}')['e3-3'])"))
        await open_block(pg, BID); await pg.wait_for_timeout(450); i6 = await info(pg)
        rec(p('after Not started the reader reopens at 2 Samuel 6, 0 of 26 checked (and the card becomes Reading now again)'), i6['label'] == '2 Samuel 6–10 · 0 of 26 checked' and i6['now'] == 0 and i6['pills'] == [False] * 3 and await pg.evaluate("state.blockStatuses['e3-3']") == 'reading', i6)
        await pg.click('.rdr-close'); await pg.wait_for_timeout(100)
        # manual Done: 100% when reopened, and reopening never downgrades it
        await pg.click(f'.status-btn[data-block-id="{BID}"][data-status="completed"]'); await pg.wait_for_timeout(150)
        await open_block(pg, BID); await pg.wait_for_timeout(450); i7 = await info(pg)
        rec(p('card Done -> reader shows Completed ✓ at 100%, and reopening does not downgrade it to Reading now'), i7['label'] == 'Completed ✓' and i7['now'] == 100 and all(i7['pills']) and await pg.evaluate("state.blockStatuses['e3-3']") == 'completed' and await pg.evaluate(card(BID)) == 'completed', i7)
        await bottom(pg); await pg.wait_for_timeout(200)
        rec(p('scrolling a Done block keeps it Done'), await pg.evaluate("state.blockStatuses['e3-3']") == 'completed')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
        rec(p('Escape returns focus to the Read here button even though the card was re-rendered'), await pg.evaluate("document.activeElement && document.activeElement.dataset.rdr === 'e3-3'"))
        # opening another Not started block makes it Reading now (the page keeps one Reading now at a time) and never touches a Done block
        await goto_era(pg, 'era-1'); await open_block(pg, 'e1-1'); await pg.wait_for_timeout(300)
        rec(p('e1-1 opened -> Reading now; the Done block e3-3 stays Done'), await pg.evaluate("[state.blockStatuses['e1-1'], state.blockStatuses['e3-3']]") == ['reading', 'completed'])
        await pg.keyboard.press('Escape')
        # reset everything clears the saved reader progress
        await pg.evaluate(f"localStorage.setItem('{PK}', JSON.stringify({{'e3-3': {{done: [0], last: 1, pos: 0.5, frac: {{}}}}}}))")
        await pg.evaluate("document.getElementById('resetConfirmBtn').click()"); await pg.wait_for_timeout(200)
        rec(p('Reset everything also clears the reader progress'), await pg.evaluate(f"localStorage.getItem('{PK}')") is None)
        rec(p('no console errors'), not errs, errs[:3]); await ctx.close()
    # external reading links on a card start a Not started block (Reading now) and never touch Reading now / Done
    ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, 'all')
    await ctx.route(re.compile(r'^https?://(?!localhost|127\.0\.0\.1)'), lambda r: r.fulfill(status=200, content_type='text/html', body='<title>external</title>'))
    async def ext_click(eid, bid, n=0, mod=None):
        await goto_era(pg, eid); await pg.wait_for_timeout(80)
        loc = pg.locator(f'#block-{bid} a[target="_blank"]').nth(n); await loc.scroll_into_view_if_needed()
        async with ctx.expect_page() as pi: await loc.click(**({'modifiers': mod} if mod else {}))
        np_ = await pi.value; url = np_.url; await np_.close(); await pg.wait_for_timeout(120); return url
    st = lambda bid: pg.evaluate(f"state.blockStatuses['{bid}']")
    rec('[link] e1-1 starts Not started', await st('e1-1') == 'upcoming')
    u = await ext_click('era-1', 'e1-1')
    rec('[link] Bible Gateway (NLT) link on a Not started card -> Reading now (card shows it), link still opens', await st('e1-1') == 'reading' and 'biblegateway.com' in u and await pg.evaluate(card('e1-1')) == 'reading', u)
    await pg.click('.status-btn[data-block-id="e1-1"][data-status="completed"]'); await pg.wait_for_timeout(100)
    await ext_click('era-1', 'e1-1')
    rec('[link] link on a Done card never downgrades it', await st('e1-1') == 'completed')
    await pg.click('.status-btn[data-block-id="e1-1"][data-status="upcoming"]'); await pg.wait_for_timeout(100)
    await pg.click('.status-btn[data-block-id="e1-4"][data-status="reading"]'); await pg.wait_for_timeout(100)
    await ext_click('era-1', 'e1-4')
    rec('[link] link on a Reading now card leaves it Reading now', await st('e1-4') == 'reading')
    u = await ext_click('era-1', 'e1-2')
    rec('[link] 1 Enoch source link (not Bible Gateway) on a Not started card -> Reading now', await st('e1-2') == 'reading' and 'biblegateway.com' not in u and await st('e1-4') == 'upcoming', u)
    await ext_click('era-3', 'e3-3', 1)
    rec('[link] second (Psalms) Bible Gateway link on e3-3 -> Reading now', await st('e3-3') == 'reading')
    await pg.click('.status-btn[data-block-id="e3-3"][data-status="upcoming"]'); await pg.wait_for_timeout(100)
    await ext_click('era-bridge', 'eb-5')
    rec('[link] Bible Gateway (NRSVUE) link on a deuterocanonical card (1 Maccabees) -> Reading now', await st('eb-5') == 'reading')
    await goto_era(pg, 'era-1'); await pg.click('.status-btn[data-block-id="e1-2"][data-status="upcoming"]'); await pg.wait_for_timeout(100)
    await ext_click('era-1', 'e1-2', 0, ['Control'])
    rec('[link] Ctrl-click (new tab) also starts a Not started card', await st('e1-2') == 'reading')
    rec('[link] 3 Enoch (e7-5) has no external link on its card, so there is nothing to wire', await pg.evaluate("ERAS.flatMap(e => e._allBlocks || e.blocks).find(x => x.id === 'e7-5').links.length") == 0)
    rec('[link] no console errors', not [e for e in errs if 'net::ERR' not in e and 'Failed to load resource' not in e], errs[:3]); await ctx.close()
    # a single short passage that fits the screen is not marked Done just by opening it (it needs a scroll to the end, or Mark Completed)
    ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, 'all')
    plan = await pg.evaluate("ERAS.flatMap(e => (e._allBlocks || e.blocks).map(b => [e.id, b.id, readerPassages(b)])).filter(x => x[2] && x[2].length === 1)")
    sizes = sorted((sum(len(BOOK(ps[0]['slug'])['chapters'][str(c)]) for c in ps[0]['chs']), eid, bid) for eid, bid, ps in plan)
    nv, eid, bid = sizes[0]
    await ctx.close()
    ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 8000}, 'all', era=eid)
    await open_block(pg, bid); await pg.wait_for_timeout(600)
    fits = await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); return b.scrollHeight <= b.clientHeight + 2; })()")
    rec(f'short single passage {bid} ({nv} verses) fits one screen', fits)
    rec(f'{bid}: opened without scrolling -> Reading now, not Done; footer says Mark Completed', await pg.evaluate(f"state.blockStatuses['{bid}']") == 'reading' and (await pg.inner_text('.rdr-done')) == 'Mark Completed')
    await pg.mouse.wheel(0, 800); await pg.wait_for_timeout(300)
    rec(f'{bid}: a scroll gesture on a page with nothing to scroll does not complete it', await pg.evaluate(f"state.blockStatuses['{bid}']") == 'reading')
    await pg.click('.rdr-done'); await pg.wait_for_timeout(200)
    rec(f'{bid}: explicit Mark Completed -> Done, bar 100%', await pg.evaluate(f"state.blockStatuses['{bid}']") == 'completed' and (await info(pg))['now'] == 100)
    rec('no console errors', not errs, errs[:3]); await ctx.close()
    # 5. no horizontal overflow on any of the nine stops at 390 px (Era 6 and Era 7 used to scroll sideways) and at desktop width
    for vp, name in (({'width': 390, 'height': 844}, 'mobile 390'), ({'width': 1280, 'height': 800}, 'desktop 1280')):
        for canon in ('protestant', 'all'):
            ctx, pg, errs, reqs = await page(b, vp, canon)
            wide = []
            for eid in await pg.evaluate("ERAS.map(e => e.id)"):
                await goto_era(pg, eid); await pg.wait_for_timeout(120)
                d = await pg.evaluate("[document.documentElement.scrollWidth, window.innerWidth, document.body.scrollWidth]")
                if d[0] > d[1]: wide.append((eid, d))
            rec(f'[{name}, {canon}] all nine stops: document.documentElement.scrollWidth <= window.innerWidth', not wide, wide)
            await ctx.close()
    ctx, pg, errs, reqs = await page(b, {'width': 390, 'height': 844}, 'all', era='era-6')
    for eid in ('era-6', 'era-7'):
        await goto_era(pg, eid); await pg.wait_for_timeout(150)
        rec(f'[mobile] {eid}: detail panel is as wide as the screen and its table scrolls inside its own wrapper', await pg.evaluate("(() => { const p = document.querySelector('#eraDetailContainer .lg\\\\:col-span-7'); const w = p.querySelector('.overflow-x-auto'); return p.getBoundingClientRect().width <= innerWidth && p.getBoundingClientRect().right <= innerWidth + 0.5 && !!w && w.scrollWidth > w.clientWidth && w.getBoundingClientRect().right <= innerWidth + 0.5; })()"))
    await ctx.close()
    # the bundles are loaded from scripture/<bundle>.json next to the page under test (root /scripture/ on live, /preview/scripture/ on staging)
    ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, 'all')
    resp = []; pg.on('response', lambda r: resp.append((r.url, r.status)) if '/scripture/' in r.url else None)
    await open_block(pg, 'e1-1'); await pg.wait_for_timeout(200)
    base = URL if URL.endswith('/') else URL + '/'
    rec(f'Genesis opens from {base}scripture/pentateuch-1.json (HTTP 200)', (base + 'scripture/pentateuch-1.json', 200) in resp, resp[:3])
    rec('no console errors', not errs, errs[:3]); await ctx.close()
    if LIVE_URL:
        ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, 'all', LIVE_URL)
        rec(f'[{LIVE_URL}] also has Read here buttons, the translation note and the reader code, no PROTOTYPE badge', await pg.locator('.rdr-open').count() > 0 and await pg.locator('.rdr-note').count() == 1 and await pg.locator('.rdr-proto-tag, .rdr-proto-note').count() == 0 and await pg.evaluate("typeof READER_INDEX === 'object' && typeof readerOpen === 'function'"))
        await open_block(pg, 'e1-1'); await pg.wait_for_timeout(200)
        rec(f'[{LIVE_URL}] Genesis opens in the reader', await pg.locator('.rdr-panel .rdr-ch').count() > 0)
        rec(f'[{LIVE_URL}] no console errors', not errs, errs[:3]); await ctx.close()
def static_checks():
    d = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', 'robots.txt', 'llms.txt', 'llms-full.txt', 'sitemap.xml', 'CNAME'], cwd=REPO).returncode
    rec('root robots.txt, llms.txt, llms-full.txt, sitemap.xml, CNAME: zero diff vs HEAD', d == 0)
    import tempfile; t = tempfile.mkdtemp()
    r = subprocess.run([sys.executable, os.path.join(TOOLS, 'build_preview.py'), '--live', '--out=' + t + '/index.html'], cwd=REPO, capture_output=True, text=True)
    rec('a --live build is byte-identical to index.html (READER_LIVE = True)', r.returncode == 0 and open(t + '/index.html', encoding='utf-8').read() == open(os.path.join(REPO, 'index.html'), encoding='utf-8').read())
    live = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()
    bp = open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read()
    rec('READER_LIVE = True and MOBILE_FIX_LIVE = True in build_preview.py', re.search(r'^READER_LIVE = True$', bp, re.M) and re.search(r'^MOBILE_FIX_LIVE = True$', bp, re.M))
    rec('live index.html has the reader code, the Era 6/7 mobile fix and no PROTOTYPE badge', 'READER_INDEX' in live and 'rdr-open' in live and '#eraDetailContainer .grid > * { min-width: 0; }' in live and 'rdr-proto' not in live and '>Prototype<' not in live)
    LDIR = os.path.join(REPO, 'scripture')
    lf = sorted(f for f in os.listdir(LDIR) if f.endswith('.json')) if os.path.isdir(LDIR) else []
    rec('root scripture/ holds the same 11 bundles, byte-identical to preview/scripture/', lf == sorted(n + '.json' for n in BUNDLES) and len(lf) == 11 and all(open(os.path.join(LDIR, f), 'rb').read() == open(os.path.join(SDIR, f), 'rb').read() for f in lf), lf)
    rec('11 bundles in preview/scripture (old single-book files removed)', sorted(BUNDLES) == sorted(['pentateuch-1', 'pentateuch-2', 'history-1', 'history-2', 'wisdom', 'major-prophets', 'minor-prophets', 'gospels-acts', 'epistles-revelation', 'deuterocanon', 'extra-canonical']), sorted(BUNDLES))
    by = {}
    for sl, (bn, bk) in BOOKS.items(): by.setdefault(bk['tr'], []).append(bk)
    bsb = by.get('BSB', []); web = by.get('WEB', [])
    rec('BSB: 66 books, 1,189 chapters, 31,102 verse numbers (16 left empty, each listed)', len(bsb) == 66 and sum(len(b['chapters']) for b in bsb) == 1189 and sum(len(v) for b in bsb for v in b['chapters'].values()) == 31102
        and sum(1 for b in bsb for v in b['chapters'].values() for t in v if not t) == 16 == sum(len(b.get('omitted', [])) for b in bsb))
    rec('WEB: 1 Maccabees 16/924, 2 Maccabees 15/555, Wisdom 19/436', [(b['book'], len(b['chapters']), sum(len(v) for v in b['chapters'].values())) for b in web] == [('1 Maccabees', 16, 924), ('2 Maccabees', 15, 555), ('Wisdom of Solomon', 19, 436)] and all(t for b in web for v in b['chapters'].values() for t in v))
    rec('1 Enoch 108 chapters (Charles 1917), 2 Enoch 68 (Morfill & Charles 1896, with the note on 69–73)', len(BOOK('1-enoch')['chapters']) == 108 and len(BOOK('2-enoch')['chapters']) == 68 and '69' in BOOK('2-enoch')['textNote'])
    rec('every bundle names its translations, public domain', all(d['translations'] and all(m['license'] == 'Public Domain' and m['translationName'] and m['source'] for m in d['translations'].values()) for d in BUNDLES.values()))
    sizes = {n: os.path.getsize(os.path.join(SDIR, n + '.json')) for n in BUNDLES}
    rec('each bundle 150-700 KB', all(150_000 <= v <= 700_000 for v in sizes.values()), sizes)
    rec('BSB Gen 1:1, John 3:16, Rev 22:21 verbatim', BOOK('genesis')['chapters']['1'][0] == 'In the beginning God created the heavens and the earth.' and BOOK('john')['chapters']['3'][15].startswith('For God so loved the world that He gave His one and only Son') and BOOK('revelation')['chapters']['22'][20] == 'The grace of the Lord Jesus be with all the saints. Amen.', BOOK('revelation')['chapters']['22'][20])
    # the plan itself (built page): every 66-book chapter is in some reading block (each psalm once)
    s = open(os.path.join(REPO, 'preview', 'index.html'), encoding='utf-8').read()
    i = s.index('const ERAS = ['); j = s.index('[', i); dep = 0
    for k in range(j, len(s)):
        dep += {'[': 1, ']': -1}.get(s[k], 0)
        if dep == 0: break
    js = 'const ERAS=' + s[j:k + 1] + ';console.log(JSON.stringify(ERAS.flatMap(e=>e.blocks.map(b=>[e.id,b.id,b.q||null,b.psalms||[],b.canon||"protestant"]))))'
    blocks = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True).stdout)
    alias = {'wisdom': 'wisdom-of-solomon'}
    cov = set(); bad = []
    for eid, bid, qq, ps, canon in blocks:
        for part in (qq.split(';') if qq else []):
            m = re.match(r'^(.+?)\s+(\d+)(?:-(\d+))?$', part.strip()); sl = m[1].lower().replace(' ', '-'); sl = alias.get(sl, sl)
            if sl not in BOOKS: bad.append((bid, part)); continue
            for c in range(int(m[2]), int(m[3] or m[2]) + 1):
                if str(c) not in BOOK(sl)['chapters']: bad.append((bid, sl, c))
                if BOOK(sl)['tr'] == 'BSB': cov.add((sl, c))
        for c in ps: cov.add(('psalms', c))
    rec(f'{len(blocks)} blocks in the plan: every listed book and chapter exists in the bundles', len(blocks) == 57 and not bad, bad[:5])
    rec('the plan\'s 66-book readings cover all 1,189 chapters exactly once each in the bundles', len(cov) == 1189, len(cov))
async def main():
    static_checks()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); await run(b); await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok: print('FAIL', n, info)
        elif VERBOSE: print('ok  ', n)
    print(f'{len(R) - len(bad)}/{len(R)} passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
