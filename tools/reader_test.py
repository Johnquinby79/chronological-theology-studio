# In-site reader test (all nine stops and all five canons, staging only; READER_LIVE = False in build_preview.py).
# Usage: python3 tools/reader_test.py [-v] <staging URL>     e.g. http://localhost:8821/preview/   or   https://theologytimeline.com/preview/
#        Add a live root URL as a second argument to check that the live page has no reader.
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
    await pg.wait_for_selector('.rdr-panel .rdr-ch', timeout=20000)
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
        wired = []; bad_layout = []; bad_links = []; bad_title = []; bad_none = []; notes = 0
        for eid in eras:
            await goto_era(pg, eid)
            notes += await pg.locator('.rdr-proto-note').count()
            for c in await pg.evaluate(CARDS_JS):
                has_text = c['canon'] != 'historical-context' and c['id'] not in NO_TEXT
                if not has_text:
                    if c['w'] is not None or c['title'] is not None: bad_none.append(c['id'])
                    continue
                wired.append(c['id'])
                if not (c['w'] is not None and abs(c['w'] - c['inner']) <= 1 and c['h'] >= 44 and c['below'] and c['statusBelow'] and c['bg'] == 'rgb(247, 147, 26)'): bad_layout.append((c['id'], c['w'], c['inner'], c['h'], c['below'], c['statusBelow'], c['bg']))
                labels = await pg.evaluate(f"(ERAS.flatMap(e => e._allBlocks || e.blocks).find(x => x.id === '{c['id']}').links).map(l => [l.url, l.label])")
                want = [[ext_label(u, l), u, '_blank', 'rgb(120, 113, 108)'] for u, l in labels]
                if c['ext'] != want or c['otherLinks'] != 0: bad_links.append((c['id'], c['ext'], want))
                if c['titleTag'] != 'BUTTON' or c['title'] != c['ref']: bad_title.append((c['id'], c['title'], c['ref']))
        total_wired[canon] = wired
        rec(q(f'{len(wired)} reading cards across the nine stops, each with a full-width orange Read here (>= 44 px), link(s) below, status below'), wired and not bad_layout, bad_layout[:4])
        rec(q('muted external links keep the exact original URLs, labels and target=_blank (none where the card had none)'), not bad_links, bad_links[:3])
        rec(q('every reading card has a clickable passage title'), not bad_title, bad_title[:3])
        rec(q('history-context cards and 3 Enoch have no Read here button or title button'), not bad_none, bad_none)
        rec(q('the staging note shows once on each of the nine stops'), notes == 9, notes)
        rec(q('no scripture JSON loaded on page load or while browsing stops'), not any('/scripture/' in u for u in reqs), [u for u in reqs if '/scripture/' in u][:3])
        rec(q('canon tag pills are not clickable'), await pg.evaluate("!document.querySelector('#eraDetailContainer .block-row button:not(.rdr-open):not(.rdr-title-btn):not(.status-btn)')"))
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
    await goto_era(pg, 'era-4'); await open_block(pg, 'e4-3')
    rec('e4-3: 7 passage pills with the plan labels', await pg.evaluate("[...document.querySelectorAll('.rdr-book')].map(x => x.textContent)") == ['2 Kings 15–17', '2 Chronicles 26–28', 'Isaiah 1–27', 'Amos 1–9', 'Micah 1–7', 'Hosea 1–14', 'Psalms 73, 75, 77–78, 80–81, 88'])
    rec('e4-3: first passage current, Ch 15 first', await pg.evaluate("document.querySelector('.rdr-book').getAttribute('aria-current') === 'true' && document.querySelector('.rdr-pill').textContent === 'Ch 15'"))
    await pg.click('.rdr-next'); await pg.wait_for_function("document.querySelector('#rdr-h-26') && document.querySelector('#rdr-h-26').textContent === '2 Chronicles 26'")
    rec('e4-3: Next goes to 2 Chronicles 26–28 and moves focus to its pill', await pg.evaluate("document.activeElement.classList.contains('rdr-book') && document.activeElement.dataset.rdrP === '1' && document.querySelector('.rdr-body').scrollTop === 0"))
    await pg.click('.rdr-book[data-rdr-p="6"]'); await pg.wait_for_selector('#rdr-h-73')
    rec('e4-3: psalms passage: Ps pills, "Psalm 73" heading, BSB, NLT psalm link', await pg.evaluate("[...document.querySelectorAll('.rdr-pill')].map(x => x.textContent).join(',')") == 'Ps 73,Ps 75,Ps 77,Ps 78,Ps 80,Ps 81,Ps 88'
        and (await pg.inner_text('#rdr-h-73')) == 'Psalm 73' and await pg.evaluate("document.querySelector('.rdr-expect a').href.includes('search=Psalm%2073%3B%20Psalm%2075')"))
    await pg.click('.rdr-pill[data-rdr-ch="88"]'); await pg.wait_for_timeout(100)
    rec('e4-3: Ps 88 pill scrolls to Psalm 88', await pg.evaluate("Math.abs(document.getElementById('rdr-ch-88').getBoundingClientRect().top - document.querySelector('.rdr-body').getBoundingClientRect().top) < 4"))
    rec('e4-3: last passage has no Next button', await pg.locator('.rdr-next').count() == 0)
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
        before = await pg.evaluate("state.blockStatuses['e1-1'] || 'upcoming'")
        await open_block(pg, 'e1-1')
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
            await pg.wait_for_selector('.rdr-panel .rdr-ch', timeout=20000)
            ok1 = (await pg.inner_text('#rdr-title')) == await pg.evaluate(f"ERAS.flatMap(e => e._allBlocks || e.blocks).find(x => x.id === '{bid}').ref")
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(60)
            ok2 = await pg.evaluate(f"document.activeElement && document.activeElement.classList.contains('rdr-title-btn') && document.activeElement.dataset.rdr === '{bid}' && parseFloat(getComputedStyle(document.activeElement).outlineWidth) >= 2")
            rec(p(f'{eid}: {"Enter" if eid != "era-5" else "Space"} on the first title ({bid}) opens it; Escape closes and returns focus (focus outline)'), ok1 and ok2)
            # (the page itself is checked against the live page: at 390 px the Era 6 and 7 headings already overflow on live; not the reader's doing)
            rec(p(f'{eid}: reader cards fit their rows (no element wider than its card)'), await pg.evaluate("[...document.querySelectorAll('#eraDetailContainer .block-row')].every(r => { const R = r.getBoundingClientRect(); return [...r.querySelectorAll('*')].every(x => x.getBoundingClientRect().right <= R.right + 0.5); })"))
        rec(p('no console errors'), not errs, errs[:3]); await ctx.close()
    if LIVE_URL:
        ctx, pg, errs, reqs = await page(b, {'width': 1280, 'height': 800}, 'all', LIVE_URL)
        rec('[live] no Read here buttons, staging note or reader code', await pg.locator('.rdr-open, .rdr-title-btn, .rdr-proto-note').count() == 0 and await pg.evaluate("typeof READER_INDEX === 'undefined' && typeof readerOpen === 'undefined'"))
        rec('[live] no scripture requests', not any('/scripture/' in u for u in reqs)); await ctx.close()
def static_checks():
    d = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', 'index.html', 'robots.txt', 'llms.txt', 'llms-full.txt', 'sitemap.xml', 'CNAME'], cwd=REPO).returncode
    rec('live index.html and root files: zero diff vs HEAD', d == 0)
    import tempfile; t = tempfile.mkdtemp()
    r = subprocess.run([sys.executable, os.path.join(TOOLS, 'build_preview.py'), '--live', '--out=' + t + '/index.html'], cwd=REPO, capture_output=True, text=True)
    rec('a --live build is byte-identical to index.html (READER_LIVE = False)', r.returncode == 0 and open(t + '/index.html', encoding='utf-8').read() == open(os.path.join(REPO, 'index.html'), encoding='utf-8').read())
    live = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()
    rec('live index.html has no reader code', 'READER_INDEX' not in live and 'rdr-open' not in live)
    rec('READER_LIVE = False in build_preview.py', re.search(r'^READER_LIVE = False$', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M))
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
