# Site-wide search test (STAGING). Usage: python3 tools/site_search_test.py http://127.0.0.1:8899/preview/ [screenshot_dir]
# Checks, on desktop (1280x900) and phone (390x844):
#  - zero page / console errors, no sideways scroll, clean header (no Search or Sync pill in the header)
#  - every Key Word Study term and every Glossary term returns at least one "On this site" match when searched through the search box,
#    both as written and as its transliteration without diacritics (accents, Hebrew points, modifier letters such as the ayin in Roʿeh)
#  - every row of the Kings & Prophets chart (every king of Israel and Judah, the united monarchy, Exile & Return) and every unit in
#    Weights, Measures & Money returns a site match labeled with where it lives, and tapping it opens that row and highlights it
#  - "Tselem" shows the Era 1 Key Word Study first, then verses for "image" and its key verses; tapping it opens the word card
#  - reference lookups (John 3:16, 1 Macc 2:15), keyword search, canon scope and filters still work
import asyncio, os, sys, unicodedata
from playwright.async_api import async_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8899/preview/'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
RES = []
def rec(name, ok, detail=''):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:400]))

def plain(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c) and unicodedata.category(c) != 'Lm')
    return s.replace('’', "'").replace('‘', "'")

async def newpage(b, vp):
    ctx = await b.new_context(viewport=vp)
    pg = await ctx.new_page(); errs = []
    await pg.add_init_script("try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}")
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    return ctx, pg, errs

async def open_search(pg):
    await pg.click('[data-tab="glossary"]'); await pg.wait_for_timeout(300)
    await pg.click('#fnTab-scriptureSearchCard'); await pg.wait_for_timeout(200)

async def search(pg, q):
    await pg.fill('#scre-q', q); await pg.press('#scre-q', 'Enter')
    await pg.wait_for_function("() => { const o = document.querySelector('#scrEmbed [data-scr-out]'); return o && !o.querySelector('.scr-loading') && o.textContent.trim().length > 0; }", timeout=20000)
    await pg.wait_for_function("(q) => { const s = document.querySelector('#scrEmbed [data-scr-status]'); return s && s.textContent.trim().length > 0 && !/Loading/.test(s.textContent); }", arg=q, timeout=20000)
    await pg.wait_for_timeout(250)
    return await pg.evaluate("""() => ({
        site: Array.from(document.querySelectorAll('#scrEmbed .ss-item .ss-go')).map(b => ({ where: b.querySelector('.ss-where').textContent, title: b.querySelector('.ss-title').textContent })),
        siteHead: !!document.querySelector('#scrEmbed .ss-site .ss-h'),
        rel: Array.from(document.querySelectorAll('#scrEmbed .ss-rel-h')).map(h => h.textContent),
        text: document.querySelector('#scrEmbed [data-scr-out]').textContent,
        status: document.querySelector('#scrEmbed [data-scr-status]').textContent })""")

async def show_all_site(pg):
    for _ in range(12):
        more = pg.locator('#scrEmbed [data-ss-more]')
        if not await more.count(): break
        await more.first.click(); await pg.wait_for_timeout(80)
    return await pg.evaluate("Array.from(document.querySelectorAll('#scrEmbed .ss-item .ss-go')).map(b => ({ where: b.querySelector('.ss-where').textContent, title: b.querySelector('.ss-title').textContent }))")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for name, vp in (('desktop', {'width': 1280, 'height': 900}), ('phone', {'width': 390, 'height': 844})):
            P = lambda s: f'[{name}] {s}'
            ctx, pg, errs = await newpage(b, vp)
            await pg.goto(URL); await pg.wait_for_timeout(1500)
            hdr = await pg.evaluate("(() => { const h = document.querySelector('header'); return h ? h.textContent : ''; })()")
            rec(P('header has no Search or Sync pill'), 'Search' not in hdr and 'Sync' not in hdr, hdr[:200])
            lists = await pg.evaluate("""() => ({
                words: Object.keys(WORDS_BY_ERA).reduce((a, k) => a.concat(WORDS_BY_ERA[k].map(w => w.term)), []),
                glossary: GLOSSARY.map(g => g[0]),
                kings: Array.from(document.querySelectorAll('#refKings tbody tr th[scope="row"]')).map(th => { const c = th.cloneNode(true); c.querySelectorAll('.ref-note').forEach(n => n.remove()); return { name: c.textContent.trim(), grp: th.closest('.ref-block').dataset.refGrp }; }),
                measures: Array.from(document.querySelectorAll('#refMeasures .ref-block[data-ref-mcat] tbody tr th[scope="row"]')).map(th => ({ name: th.textContent.trim(), cat: th.closest('.ref-block').dataset.refMcat })) })""")
            await open_search(pg)
            # Key Word Studies and Glossary
            for kind, terms in (('Key Word Study', lists['words']), ('Glossary', lists['glossary'])):
                miss, missp = [], []
                for t in terms:
                    r = await search(pg, t)
                    site = await show_all_site(pg) if r['site'] else []
                    if not site: miss.append(t)
                    pt = plain(t)
                    if pt != t:
                        r2 = await search(pg, pt)
                        site2 = await show_all_site(pg) if r2['site'] else []
                        if not site2: missp.append(pt)
                    elif kind == 'Key Word Study':
                        r2 = await search(pg, t.lower())
                        if not r2['site']: missp.append(t.lower())
                rec(P(f'every {kind} term returns a site match ({len(terms)} terms)'), not miss, miss)
                rec(P(f'every {kind} term without diacritics / lower case returns a site match'), not missp, missp)
            # Kings & Prophets rows
            miss, badlabel = [], []
            for k in lists['kings']:
                r = await search(pg, k['name'])
                site = await show_all_site(pg) if r['site'] else []
                hit = [s for s in site if s['title'] == k['name'] and s['where'].startswith('Kings · ')]
                if not hit: miss.append(k['name'])
            groups = sorted(set(k['grp'] for k in lists['kings']))
            rec(P(f'every Kings & Prophets row returns a site match labeled "Kings · …" ({len(lists["kings"])} rows; groups {groups})'), not miss, miss)
            miss = []
            for m in lists['measures']:
                r = await search(pg, m['name'])
                site = await show_all_site(pg) if r['site'] else []
                hit = [s for s in site if s['title'] == m['name'] and s['where'].startswith('Measures · ')]
                if not hit: miss.append(m['name'])
            cats = sorted(set(m['cat'] for m in lists['measures']))
            rec(P(f'every Weights, Measures & Money unit returns a site match labeled "Measures · …" ({len(lists["measures"])} units; categories {cats})'), not miss, miss)
            # Tselem
            r = await search(pg, 'Tselem')
            rec(P('"Tselem": "On this site" heading and the Era 1 Key Word Study first'), r['siteHead'] and r['site'] and r['site'][0]['title'] == 'Tselem' and r['site'][0]['where'] == 'Key Word Study · Era 1', r['site'][:2])
            rec(P('"Tselem": verses for "image" (from Tselem) and its key verses are shown'), any('Verses for “image” (from Tselem)' in x for x in r['rel']) and any(x.startswith('Key verses for Tselem') for x in r['rel']) and 'Genesis 1:27' in r['text'], r['rel'])
            rec(P('"Tselem": no bare "No verses match" message'), 'No verses match' not in r['text'])
            if SHOTS:
                await pg.locator('#scrEmbed').scroll_into_view_if_needed(); await pg.screenshot(path=os.path.join(SHOTS, f'site_search_test_{name}_tselem.png'))
            await pg.click('#scrEmbed .ss-go >> nth=0'); await pg.wait_for_timeout(1200)
            nav = await pg.evaluate("(() => { const f = document.querySelector('.ss-flash'); return { seminar: !document.getElementById('view-seminar').classList.contains('hidden'), card: f ? f.textContent.slice(0, 40) : '' }; })()")
            rec(P('tapping the Tselem match opens 3. Seminar Tutor and highlights the word card'), nav['seminar'] and 'Tselem' in nav['card'], nav)
            # row jumps
            for q, want in (('Hezekiah', 'Hezekiah'), ('shekel', 'Shekel')):
                await open_search(pg)
                await search(pg, q)
                await pg.click('#scrEmbed .ss-go >> nth=0'); await pg.wait_for_timeout(1200)
                nav = await pg.evaluate("(() => { const f = document.querySelector('.ss-flash'); return { tag: f ? f.tagName : '', text: f ? f.textContent : '', vis: f ? f.offsetParent !== null : false }; })()")
                rec(P(f'tapping the "{q}" match highlights its table row'), nav['tag'] == 'TR' and want in nav['text'] and nav['vis'], nav)
            # existing behaviour
            await open_search(pg)
            r = await search(pg, 'John 3:16')
            rec(P('reference lookup "John 3:16" still shows the verse'), 'For God so loved the world' in r['text'], r['text'][:200])
            r = await search(pg, '1 Macc 2:15')
            rec(P('reference lookup "1 Macc 2:15" still shows the deuterocanonical verse (tagged)'), 'Deuterocanonical' in r['text'] and 'Modin' in r['text'], r['text'][:200])
            r = await search(pg, 'living water')
            rec(P('keyword search "living water" still lists verses'), 'verses' in r['status'] or 'verse' in r['status'], r['status'])
            await pg.select_option('#scre-scope', 'all'); await pg.wait_for_timeout(1500)
            st = await pg.evaluate("document.querySelector('#scrEmbed [data-scr-status]').textContent")
            tx = await pg.evaluate("document.querySelector('#scrEmbed [data-scr-out]').textContent")
            rec(P('scope "All canons" still works'), 'all canons' in tx, tx[:300])
            await pg.select_option('#scre-scope', 'current'); await pg.wait_for_timeout(800)
            ov = await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            rec(P('no sideways scroll'), ov <= 0, ov)
            rec(P('zero page / console errors'), not errs, errs[:5])
            await ctx.close()
        await b.close()
    fails = [n for n, ok in RES if not ok]
    print(f'\n{len(RES) - len(fails)} passed, {len(fails)} failed')
    sys.exit(1 if fails else 0)
asyncio.run(main())
