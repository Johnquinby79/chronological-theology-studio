# Scripture Search + Tab 5 rename test (STAGING). Usage: python3 tools/search_test.py http://127.0.0.1:8822/preview/ [screenshot_dir]
# Checks, on desktop (1440x900) and mobile (390x844): zero console / page errors, no sideways scroll, zero scripture/*.json requests on load,
# the 5. References & Tools tab and its embedded search, the Tab 1 Search Scripture button (and a clean header), reference lookups (canonical,
# deuterocanonical, extra-canonical), keyword / exact phrase search with section, book and scope filters, safe highlighting, paging, the dialog
# (Escape, backdrop, Close, Ctrl+K, focus return), Read here (reader opens on the chapter and highlights the verse; no progress written),
# Timeline (switches to Tab 1 and flashes the reading block) and an axe-core audit (path in AXE_PATH, default /tmp/a11y-audit/node_modules/axe-core/axe.min.js).
import asyncio, json, os, sys, re
from playwright.async_api import async_playwright
URL = sys.argv[1]
SHOTS = sys.argv[2] if len(sys.argv) > 2 else '/workspace'
AXE = os.environ.get('AXE_PATH', '/tmp/a11y-audit/node_modules/axe-core/axe.min.js')
RES = []
def rec(name, ok, detail=''):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:300]))

async def run_axe(pg, label):
    if not os.path.exists(AXE):
        rec(label + ': axe-core available', False, AXE); return
    await pg.add_script_tag(path=AXE)
    r = await pg.evaluate("axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r => r.violations.map(v => v.id + ': ' + v.nodes.slice(0,3).map(n => n.target.join(' ')).join(' | ')))")
    rec(label + ': axe violations = 0', not r, r)

async def newpage(b, vp, canon=None):
    ctx = await b.new_context(viewport=vp)
    pg = await ctx.new_page(); errs = []; reqs = []
    await pg.add_init_script("try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}")  # keep the staging Sync prompt (shown after closing the reader) out of the way
    if canon: await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','%s')}catch(e){}" % canon)
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    pg.on('request', lambda r: reqs.append(r.url) if '/scripture/' in r.url and r.url.endswith('.json') else None)
    return ctx, pg, errs, reqs

async def overflow(pg):
    return await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")

async def search(pg, root, q):
    await pg.fill(root + ' .scr-input', q)
    await pg.press(root + ' .scr-input', 'Enter')
    await pg.wait_for_function("(r) => { const o = document.querySelector(r + ' [data-scr-out]'); return o && !o.querySelector('.scr-loading') && o.textContent.trim().length > 0 && !o.querySelector('.scr-intro'); }", arg=root, timeout=15000)
    await pg.wait_for_timeout(120)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for name, vp in (('desktop', {'width': 1440, 'height': 900}), ('mobile', {'width': 390, 'height': 844})):
            P = lambda s: f'[{name}] {s}'
            ctx, pg, errs, reqs = await newpage(b, vp)
            await pg.goto(URL); await pg.wait_for_timeout(1500)
            rec(P('zero scripture/*.json requests on initial load'), len(reqs) == 0, reqs)
            rec(P('header has no search button or pill'), await pg.evaluate("(() => { const h = document.querySelector('header'); return !!h && !h.querySelector('[data-scr-open], .scr-open, #scrOpenBtn') && !/search scripture/i.test(h.innerText); })()"))
            rec(P('tab bar has no search button'), await pg.evaluate("!document.querySelector('.tts-tabbar [data-scr-open]')"))
            lab = (await pg.inner_text('#tab-glossary')).strip()
            rec(P('Tab 5 button reads "5. References & Tools"'), lab == '5. References & Tools', lab)
            # Tab 1
            await pg.click('#tab-timeline'); await pg.wait_for_timeout(250)
            rec(P('Tab 1 has the Search Scripture button in its bar'), await pg.evaluate("(() => { const b = document.querySelector('#view-timeline #scrOpenBtn'); return !!b && b.offsetParent !== null && /Search Scripture/.test(b.innerText); })()"))
            rec(P('Tab 1: no sideways scroll'), await overflow(pg) <= 0, await overflow(pg))
            # Tab 5
            await pg.click('#tab-glossary'); await pg.wait_for_timeout(250)
            h2 = (await pg.inner_text('#view-glossary h2')).strip()
            rec(P('Tab 5 heading is References & Tools'), 'References & Tools' in h2, h2)
            rec(P('Tab 5 shows the embedded Scripture Search at the top, before the Glossary'), await pg.evaluate("(() => { const c = document.getElementById('scriptureSearchCard'), g = document.getElementById('glossaryCard'); return !!c && c.offsetParent !== null && !!c.querySelector('.scr-input') && !!(c.compareDocumentPosition(g) & Node.DOCUMENT_POSITION_FOLLOWING); })()"))
            rec(P('Tab 5 jump pill "Scripture Search" scrolls to the card'), await pg.evaluate("!!document.querySelector('#view-glossary .ref-pill[data-ref-jump=scriptureSearchCard]')"))
            await pg.click('#view-glossary .ref-pill[data-ref-jump=scriptureSearchCard]'); await pg.wait_for_timeout(500)
            rec(P('jump pill focuses the search card'), await pg.evaluate("document.activeElement && document.activeElement.id === 'scriptureSearchCard'"))
            rec(P('Tab 5: no sideways scroll'), await overflow(pg) <= 0, await overflow(pg))
            rec(P('still zero shard requests before any search'), len(reqs) == 0, reqs)
            # embedded: reference + keyword
            E = '#scriptureSearchCard'
            await search(pg, E, 'John 3:16')
            t = await pg.inner_text(E + ' .scr-passage')
            rec(P('embedded: John 3:16 shows the verse'), 'John 3:16' in t and 'loved the world' in t, t[:200])
            rec(P('embedded: only gospels-acts.json fetched for John 3:16'), [u.split('/')[-1] for u in reqs] == ['gospels-acts.json'], reqs)
            await search(pg, E, 'living water')
            n = await pg.locator(E + ' .scr-item').count(); marks = await pg.locator(E + ' .scr-item mark').count()
            rec(P('embedded: "living water" returns highlighted results'), n > 0 and marks > 0, (n, marks))
            rec(P('embedded: count line and book chips'), await pg.locator(E + ' .scr-count').count() == 1 and await pg.locator(E + ' .scr-chip').count() > 0)
            rec(P('embedded: results all contain both words'), await pg.evaluate("(r) => [...document.querySelectorAll(r + ' .scr-item-text')].every(e => /living/i.test(e.textContent) && /water/i.test(e.textContent))", E))
            # chip filter
            chip = pg.locator(E + ' .scr-chip[data-scr-chip]').first
            slug = await chip.get_attribute('data-scr-chip'); await chip.click(); await pg.wait_for_timeout(150)
            rec(P('book chip filters to that book'), await pg.evaluate("(a) => { const r = [...document.querySelectorAll(a[0] + ' .scr-item-ref')]; return r.length > 0 && document.querySelector(a[0] + ' select[data-scr-f=book]').value === a[1]; }", [E, slug]), slug)
            await pg.click(E + ' [data-scr-chip=""]'); await pg.wait_for_timeout(150)
            # exact phrase via quotes
            await search(pg, E, '"fear not"')
            rec(P('"fear not" is not in the BSB: current canon says so and offers All canons'), 'No verses match' in await pg.inner_text(E + ' .scr-msg') and await pg.locator(E + ' [data-scr-allcanons]').count() == 1)
            await pg.click(E + ' [data-scr-allcanons]'); await pg.wait_for_timeout(600)
            rec(P('embedded: "fear not" exact phrase (All canons) finds the Enoch verses, highlighted and tagged Extra-canonical'), await pg.evaluate("(r) => { const m = [...document.querySelectorAll(r + ' .scr-item mark')], it = [...document.querySelectorAll(r + ' .scr-item')]; return m.length > 0 && m.every(e => /fear not/i.test(e.textContent)) && it.every(e => e.querySelector('.scr-b-extra')); }", E))
            await search(pg, E, '"do not fear"')
            rec(P('embedded: "do not fear" exact phrase results'), await pg.evaluate("(r) => { const m = [...document.querySelectorAll(r + ' .scr-item mark')]; return m.length > 3 && m.every(e => /do not fear/i.test(e.textContent)); }", E))
            await pg.select_option(E + ' select[data-scr-f=scope]', 'current'); await pg.wait_for_timeout(300)
            # Exact phrase toggle
            await pg.fill(E + ' .scr-input', 'water living'); await pg.check(E + ' input[value=phrase]'); await pg.wait_for_timeout(60); await pg.press(E + ' .scr-input', 'Enter'); await pg.wait_for_timeout(500)
            rec(P('Exact phrase mode: "water living" in that order has no / few matches (differs from All words)'), await pg.locator(E + ' .scr-item').count() == 0, await pg.locator(E + ' .scr-item').count())
            await pg.check(E + ' input[value=all]'); await pg.wait_for_timeout(500)
            rec(P('All words mode: "water living" matches in any order'), await pg.locator(E + ' .scr-item').count() > 0)
            # Protestant default: no deutero options; scope all adds them
            secs = await pg.eval_on_selector(E + ' select[data-scr-f=section]', "s => [...s.options].map(o => o.textContent)")
            rec(P('Protestant canon: Section filter has no Deuterocanonical / Extra-canonical'), not any('Deutero' in x or 'Extra' in x for x in secs), secs)
            await pg.select_option(E + ' select[data-scr-f=scope]', 'all'); await pg.wait_for_timeout(200)
            secs = await pg.eval_on_selector(E + ' select[data-scr-f=section]', "s => [...s.options].map(o => o.textContent)")
            rec(P('All canons: Section filter adds Deuterocanonical and Extra-canonical'), any('Deutero' in x for x in secs) and any('Extra' in x for x in secs), secs)
            await search(pg, E, 'wisdom')
            await pg.select_option(E + ' select[data-scr-f=section]', 'deutero'); await pg.wait_for_timeout(300)
            rec(P('Deuterocanonical section: every result tagged Deuterocanonical + WEB label'), await pg.evaluate("(r) => { const it = [...document.querySelectorAll(r + ' .scr-item')]; return it.length > 0 && it.every(e => e.querySelector('.scr-b-deutero') && e.querySelector('.scr-tr').textContent === 'WEB'); }", E))
            await pg.select_option(E + ' select[data-scr-f=section]', 'extra'); await pg.wait_for_timeout(300)
            await search(pg, E, 'Enoch'); await pg.wait_for_timeout(300)
            rec(P('Extra-canonical section: every result tagged Extra-canonical with its translation label'), await pg.evaluate("(r) => { const it = [...document.querySelectorAll(r + ' .scr-item')]; return it.length > 0 && it.every(e => e.querySelector('.scr-b-extra') && /Charles|Morfill/.test(e.querySelector('.scr-tr').textContent)); }", E))
            await pg.select_option(E + ' select[data-scr-f=section]', 'nt'); await pg.wait_for_timeout(200)
            await search(pg, E, 'living water')
            rec(P('New Testament section: only NT books'), await pg.evaluate("(r) => [...document.querySelectorAll(r + ' .scr-item-ref')].every(e => /^(Matthew|Mark|Luke|John|Acts|Romans|\\d? ?(Corinthians|Thessalonians|Timothy|Peter|John)|Galatians|Ephesians|Philippians|Colossians|Titus|Philemon|Hebrews|James|Jude|Revelation)/.test(e.textContent))", E))
            await pg.select_option(E + ' select[data-scr-f=section]', 'all'); await pg.select_option(E + ' select[data-scr-f=book]', 'john'); await pg.wait_for_timeout(300)
            rec(P('Book filter: only John'), await pg.evaluate("(r) => { const x = [...document.querySelectorAll(r + ' .scr-item-ref')]; return x.length > 0 && x.every(e => /^John /.test(e.textContent)); }", E))
            await pg.select_option(E + ' select[data-scr-f=book]', ''); 
            # paging
            await search(pg, E, 'Lord')
            n1 = await pg.locator(E + ' .scr-item').count()
            await pg.click(E + ' [data-scr-more]'); await pg.wait_for_timeout(200)
            n2 = await pg.locator(E + ' .scr-item').count()
            rec(P('"Lord": first page is 50, Show 50 more gives 100'), n1 == 50 and n2 == 100, (n1, n2))
            # XSS
            await search(pg, E, '<img src=x onerror="window.__xss=1">')
            await search(pg, E, 'God <b>x</b> <script>window.__xss=1</script>')
            rec(P('HTML in the query is never injected'), await pg.evaluate("!window.__xss && !document.querySelector('#scriptureSearchCard img, #scriptureSearchCard script, #scriptureSearchCard b')"))
            # unavailable books
            await search(pg, E, 'Sirach 2')
            _m = await pg.inner_text(E + ' .scr-msg')
            rec(P('Sirach (not in the built-in text) gets an honest message'), ("isn\u2019t in the built-in text yet" in _m or 'not in the Studio' in _m) and 'Bible Gateway' not in _m and 'reading cards' not in _m, _m)
            for _bk in ('Tobit 1', 'Jubilees 1', '3 Enoch 1'):  # audit polish item 7: no claim of Timeline cards / Bible Gateway links for books that are not built in
                await search(pg, E, _bk)
                _m = await pg.inner_text(E + ' .scr-msg')
                rec(P(_bk + ': honest not-built-in message, no Bible Gateway claim' + (', Era 7 card only for 3 Enoch')), 'Bible Gateway' not in _m and 'reading cards' not in _m and (('Era 7' in _m) == _bk.startswith('3 Enoch') or 'not in the Studio' in _m), _m)
            await search(pg, E, 'Sirach 2')
            await pg.select_option(E + ' select[data-scr-f=scope]', 'current')
            # reference matrix
            cases = [('Psalm 23', 'The LORD is my shepherd', None), ('Ps 23:1', 'shepherd', None), ('1 Cor 13:4', 'Love is patient', None), ('Gen 1:1-5', 'In the beginning', 'Genesis 1:1–5'),
                     ('Song of Solomon 2:1', None, 'Song of Songs 2:1'), ('Romans 8', 'no condemnation', 'Romans 8'), ('Genesis 1', 'In the beginning', 'Genesis 1'), ('Rev 22:21', 'grace', 'Revelation 22:21'),
                     ('Matt 17:21', 'left empty', 'Matthew 17:21'), ('Jude 3', 'Beloved', 'Jude 1:3'), ('1 Macc 2:15', 'officers', '1 Maccabees 2:15'), ('Wisdom 3:1', 'hand of God', 'Wisdom of Solomon 3:1'),
                     ('Wis 3', 'righteous', 'Wisdom of Solomon 3'), ('2 Macc 7', None, '2 Maccabees 7'), ('1 Enoch 1', 'Enoch', '1 Enoch 1'), ('2 Enoch 1:1', 'wise man', '2 Enoch 1:1'), ('First John 4:8', 'God is love', '1 John 4:8')]
            for q, must, title in cases:
                await search(pg, E, q)
                if await pg.locator(E + ' .scr-passage').count() != 1:
                    rec(P('reference ' + q), False, await pg.inner_text(E + ' [data-scr-out]')); continue
                tx = await pg.inner_text(E + ' .scr-passage'); tt = (await pg.inner_text(E + ' .scr-passage-t')).strip()
                ok = (must is None or must.lower() in tx.lower()) and (title is None or tt == title)
                if q.lower().startswith(('1 macc', 'wis', '2 macc')): ok = ok and await pg.locator(E + ' .scr-passage .scr-b-deutero').count() == 1
                if q.lower().startswith(('1 enoch', '2 enoch')): ok = ok and await pg.locator(E + ' .scr-passage .scr-b-extra').count() == 1
                rec(P('reference ' + q + ' -> ' + tt), ok, (tt, tx[:120]))
            await search(pg, E, 'Gen 1:1-5')
            rec(P('Gen 1:1-5 shows exactly five verses'), await pg.locator(E + ' .scr-passage .scr-vn').count() == 5)
            await search(pg, E, '1 Macc 2:15')
            rec(P('deuterocanonical reference outside your canon is shown with a note and no Timeline button'), await pg.locator(E + ' .scr-passage .scr-note').count() >= 1 and await pg.locator(E + ' .scr-passage [data-scr-tl]').count() == 0)
            await search(pg, E, 'Psalm 119')
            rec(P('long chapter is clamped with a Show the whole chapter button'), await pg.locator(E + ' [data-scr-expand]').count() == 1)
            await search(pg, E, 'Psalm 151')
            rec(P('out-of-range chapter explains the limit'), 'has 150 chapters' in await pg.inner_text(E + ' .scr-msg'))
            # Read here from embedded
            await search(pg, E, 'John 3:16')
            await pg.click(E + ' .scr-passage [data-scr-read]'); await pg.wait_for_selector('.rdr-overlay', timeout=5000)
            await pg.wait_for_selector('#rdr-3-16.scr-vhit', timeout=8000)
            info = await pg.evaluate("(() => { const body = document.querySelector('.rdr-body'), v = document.getElementById('rdr-3-16'); const br = body.getBoundingClientRect(), vr = v.getBoundingClientRect(); return {title: document.querySelector('.rdr-title').textContent, vis: vr.top >= br.top - 2 && vr.bottom <= br.bottom + 2, foot: document.querySelector('.rdr-foot-btns').innerText, progHidden: document.querySelector('.rdr-prog').hidden}; })()")
            rec(P('Read here opens the reader on John 3 and highlights verse 16 in view'), info['title'] == 'John 3:16' and info['vis'] and 'Mark Completed' not in info['foot'] and info['progHidden'], info)
            await pg.wait_for_timeout(500)
            st = await pg.evaluate("[localStorage.getItem('tts-reader-progress-v1') || '', localStorage.getItem('theology_studio_state_v2') || '']")
            rec(P('virtual reader writes no progress or status'), 'scr-' not in st[0] and 'scr-' not in st[1], st)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
            rec(P('closing the reader returns focus to the Read here button'), await pg.evaluate("document.activeElement && document.activeElement.hasAttribute('data-scr-read')"))
            # Timeline from embedded
            await pg.click(E + ' .scr-passage [data-scr-tl]'); await pg.wait_for_timeout(900)
            tl = await pg.evaluate("(() => ({tab: state.activeTab, flash: !!document.querySelector('.block-row.scr-flash'), ref: (document.querySelector('.block-row.scr-flash') || {}).id, vis: !!document.querySelector('.block-row.scr-flash') && document.querySelector('.block-row.scr-flash').getBoundingClientRect().top < window.innerHeight}))()")
            rec(P('Timeline switches to Tab 1 and flashes the reading block'), tl['tab'] == 'timeline' and tl['flash'] and tl['vis'], tl)
            era = await pg.evaluate("state.selectedEraId")
            rec(P('Timeline: no sideways scroll (Era 6 at 390 px has a known pre-existing 608 px Gospel-harmony table overflow; not from the search)'), await overflow(pg) <= 0 or (name == 'mobile' and era == 'era-6' and await pg.evaluate("document.documentElement.scrollWidth") == 608), (era, await overflow(pg)))
            rec(P('John shard fetched only once (cache shared with reader)'), reqs.count([u for u in reqs if u.endswith('gospels-acts.json')][0]) == 1, reqs)
            # ---- modal
            await pg.evaluate("state.selectedEraId = 'era-1'; renderEraRail(); renderEraDetail();")
            await pg.click('#tab-timeline'); await pg.wait_for_timeout(200)
            btn = pg.locator('#scrOpenBtn'); await btn.click(); await pg.wait_for_timeout(250)
            rec(P('modal opens with focus in the search box'), await pg.evaluate("(() => { const d = document.querySelector('.scr-panel'); return d.offsetParent !== null && d.getAttribute('role') === 'dialog' && document.activeElement.classList.contains('scr-input'); })()"))
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
            rec(P('Escape closes the modal and returns focus to the button'), await pg.evaluate("document.querySelector('.scr-overlay').hidden && document.activeElement.id === 'scrOpenBtn'"))
            await pg.evaluate("document.activeElement.blur()")
            await pg.keyboard.press('Control+k'); await pg.wait_for_timeout(250)
            rec(P('Ctrl+K opens the modal'), await pg.evaluate("!document.querySelector('.scr-overlay').hidden"))
            await pg.mouse.click(5, 5) if name == 'desktop' else await pg.click('.scr-x')
            await pg.wait_for_timeout(200)
            rec(P('backdrop / Close button closes the modal'), await pg.evaluate("document.querySelector('.scr-overlay').hidden"))
            await pg.click('#tab-start'); await pg.wait_for_timeout(150)
            await pg.keyboard.press('Control+k'); await pg.wait_for_timeout(250)
            rec(P('Ctrl+K works from any tab (Start Here)'), await pg.evaluate("!document.querySelector('.scr-overlay').hidden"))
            await pg.click('.scr-x'); await pg.wait_for_timeout(150)
            # regression (2026-12-13): the hidden Sync dialog (aria-modal inside overlay[hidden]) must not block Ctrl+K after Sync was opened and closed
            if await pg.locator('[data-cts-sync]:visible').count() > 0:
                await pg.locator('[data-cts-sync]:visible').first.click(); await pg.wait_for_timeout(300)
                await pg.evaluate("document.querySelector('.cts-sync-x').click()"); await pg.wait_for_timeout(250)
                await pg.evaluate("document.activeElement && document.activeElement.blur()")
                await pg.keyboard.press('Control+k'); await pg.wait_for_timeout(250)
                rec(P('Ctrl+K still opens the modal after Sync was opened and closed'), await pg.evaluate("!document.querySelector('.scr-overlay').hidden && document.querySelector('.cts-sync-overlay').hidden"))
                await pg.click('.scr-x'); await pg.wait_for_timeout(150)
            await pg.click('#tab-timeline'); await pg.wait_for_timeout(150)
            await pg.click('#scrOpenBtn'); await pg.wait_for_timeout(200)
            M = '.scr-overlay'
            await pg.select_option(M + ' select[data-scr-f=scope]', 'all')
            await search(pg, M, 'living water')
            rec(P('modal: keyword results with highlights'), await pg.locator(M + ' .scr-item mark').count() > 0)
            rec(P('modal: no sideways scroll (page and dialog)'), await overflow(pg) <= 0 and await pg.evaluate("(() => { const b = document.querySelector('.scr-panel-body'); return b.scrollWidth <= b.clientWidth; })()"), await overflow(pg))
            await pg.select_option(M + ' select[data-scr-f=scope]', 'current')
            await run_axe(pg, P('modal with results'))
            await pg.screenshot(path=os.path.join(SHOTS, f'search_preview_{name}_modal.png'))
            # tab trap
            for _ in range(60): await pg.keyboard.press('Tab')
            rec(P('Tab stays inside the open modal'), await pg.evaluate("!!document.activeElement.closest('.scr-panel')"))
            await search(pg, M, 'Wisdom 3:1')
            await pg.click(M + ' .scr-passage [data-scr-read]'); await pg.wait_for_selector('#rdr-3-1.scr-vhit', timeout=8000)
            rec(P('modal: Read here on a deuterocanonical verse opens the reader (WEB, tagged)'), await pg.evaluate("document.querySelector('.rdr-title').textContent === 'Wisdom of Solomon 3:1' && /WEB/.test(document.querySelector('.rdr-meta').textContent) && /Deuterocanonical/.test(document.querySelector('.rdr-meta').textContent)"))
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
            rec(P('modal still open (and usable) after the reader closes'), await pg.evaluate("!document.querySelector('.scr-overlay').hidden && !document.querySelector('.scr-overlay').inert && document.activeElement.hasAttribute('data-scr-read')"))
            await search(pg, M, 'John 3:16')
            await pg.click(M + ' .scr-passage [data-scr-tl]'); await pg.wait_for_timeout(900)
            rec(P('modal: Timeline closes the modal and flashes the block on Tab 1'), await pg.evaluate("document.querySelector('.scr-overlay').hidden && state.activeTab === 'timeline' && !!document.querySelector('.block-row.scr-flash') && !document.documentElement.classList.contains('scr-lock')"))
            # Axe: Tab 5 with results, plain Tab 1
            await run_axe(pg, P('Tab 1'))
            await pg.click('#tab-glossary'); await pg.wait_for_timeout(200)
            await search(pg, E, 'covenant'); await run_axe(pg, P('Tab 5 with results'))
            rec(P('no console / page errors'), not errs, errs)
            if name == 'mobile':
                await pg.evaluate("document.getElementById('scriptureSearchCard').scrollIntoView()"); await pg.wait_for_timeout(300)
            await ctx.close()
            # Catholic canon: Current-canon scope includes Wisdom / Maccabees, Timeline from them
            ctx, pg, errs, reqs = await newpage(b, vp, 'catholic')
            await pg.goto(URL); await pg.wait_for_timeout(900)
            await pg.click('#tab-glossary'); await pg.wait_for_timeout(200)
            secs = await pg.eval_on_selector(E + ' select[data-scr-f=section]', "s => [...s.options].map(o => o.textContent)")
            rec(P('Catholic canon: current scope offers Deuterocanonical but not Extra-canonical'), any('Deutero' in x for x in secs) and not any('Extra' in x for x in secs), secs)
            await search(pg, E, '"his people"')
            if await pg.locator(E + ' [data-scr-chips-all]').count(): await pg.click(E + ' [data-scr-chips-all]'); await pg.wait_for_timeout(150)
            chips = await pg.eval_on_selector_all(E + ' .scr-chip[data-scr-chip]', "e => e.map(x => x.dataset.scrChip)")
            rec(P('Catholic canon: current-canon results include 1 Maccabees but no Enoch'), '1-maccabees' in chips and not any('enoch' in c for c in chips), chips)
            await search(pg, E, '1 Macc 2:15')
            rec(P('Catholic canon: 1 Macc 2:15 is in canon (no note) and offers Timeline'), await pg.locator(E + ' .scr-passage .scr-note').count() == 0 and await pg.locator(E + ' .scr-passage [data-scr-tl]').count() == 1)
            await pg.click(E + ' .scr-passage [data-scr-tl]'); await pg.wait_for_timeout(900)
            rec(P('Timeline to 1 Maccabees block works'), await pg.evaluate("state.activeTab === 'timeline' && /1 Maccabees/.test((document.querySelector('.block-row.scr-flash') || {innerText: ''}).innerText)"))
            rec(P('catholic: no console / page errors'), not errs, errs)
            await ctx.close()
        # screenshots
        ctx, pg, errs, reqs = await newpage(b, {'width': 1440, 'height': 900}, 'all')
        await pg.goto(URL); await pg.wait_for_timeout(900)
        await pg.click('#tab-timeline'); await pg.click('#scrOpenBtn'); await pg.wait_for_timeout(200)
        await pg.select_option('.scr-overlay select[data-scr-f=scope]', 'all')
        await search(pg, '.scr-overlay', 'living water')
        await pg.screenshot(path=os.path.join(SHOTS, 'search_preview_desktop.png')); await ctx.close()
        ctx, pg, errs, reqs = await newpage(b, {'width': 390, 'height': 844}, 'all')
        await pg.goto(URL); await pg.wait_for_timeout(900)
        await pg.click('#tab-glossary'); await pg.wait_for_timeout(200)
        await search(pg, '#scriptureSearchCard', 'wisdom')
        await pg.select_option('#scriptureSearchCard select[data-scr-f=section]', 'deutero'); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelector('#scriptureSearchCard .scr-count').scrollIntoView()"); await pg.wait_for_timeout(300)
        await pg.screenshot(path=os.path.join(SHOTS, 'search_preview_mobile.png')); await ctx.close()
        await b.close()
    bad = [n for n, ok in RES if not ok]
    print(f'\n{len(RES) - len(bad)}/{len(RES)} checks passed')
    sys.exit(1 if bad else 0)
asyncio.run(main())
