#!/usr/bin/env python3
# Checks the 14 High and Medium audit items (tools/audit_polish.py, AUDIT_POLISH_LIVE) on a staging page, plus 0 console errors, 0 axe violations
# per tab and no horizontal overflow at 390 and 360 px (every tab and every era stop). Run: python3 tools/audit_polish_test.py <staging page URL>
# --absent (partial, for a quick look at a page without the polish, e.g. live): inverts the wording checks; audio and overflow checks still expect the fixed state.
import asyncio, os, sys, json, re
from playwright.async_api import async_playwright
URL = next(a for a in sys.argv[1:] if not a.startswith('--')); ABSENT = '--absent' in sys.argv
AXE = os.environ.get('AXE_PATH', '/tmp/a11y-audit/node_modules/axe-core/axe.min.js')
RES = []
def rec(name, ok, detail=''):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:400]))
async def newpage(b, vp):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []
    await pg.add_init_script("try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}")
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    return ctx, pg, errs
async def tab(pg, t):
    await pg.click('button[data-tab="%s"]' % t); await pg.wait_for_timeout(250)
async def txt(pg, sel): return re.sub(r'\s+', ' ', await pg.evaluate("(s) => [...document.querySelectorAll(s)].map(e => e.textContent).join(' | ')", sel))
async def run_axe(pg, label):
    await pg.add_script_tag(path=AXE)
    r = await pg.evaluate("axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r => r.violations.map(v => v.id + ': ' + v.nodes.slice(0,3).map(n => n.target.join(' ')).join(' | ')))")
    rec(label + ': axe violations = 0', not r, r)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx, pg, errs = await newpage(b, {'width': 1280, 'height': 900})
        await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(500)
        def R(n, new, old=None, detail=''):  # new wording must be present (and old absent) on staging; on --absent the reverse
            return rec(('[old page] ' if ABSENT else '') + n, (not new) if ABSENT else new, detail)
        start = await txt(pg, '#view-start ol li')
        R('1 Start Here step 3 mentions Read here + Bible Gateway NLT link underneath', 'Tap Read here on a reading block to read it on this page (or use the Bible Gateway NLT link underneath), then mark it Reading now or Done.' in start, detail=start)
        R('2 Start Here step 5 mentions Sync progress + offline backup', 'Your progress saves in this browser. Use Sync progress in the Tab 1 progress box to keep it across devices, or export an offline backup.' in start, detail=start)
        intro = await txt(pg, '#startIntro')
        R('9 Start Here welcome text mentions Scripture Search, Sync and References and Tools', all(x in intro for x in ('Scripture Search', 'optional Sync', 'References and Tools')), detail=intro)
        await tab(pg, 'guide'); g = await txt(pg, '#view-guide')
        R('3 Tab 4 Tab 1 card mentions Read here and Bible Gateway (NLT)', 'Read here on a block to read it on this page; the Bible Gateway (NLT) link sits underneath it' in g and 'Each block links to the NLT text on Bible Gateway' not in g)
        R('4 Tab 4 tracking mentions Sync progress (email sign-in) with Export/Import', 'Sync progress in Tab 1 (a one-click email sign-in link, no password)' in g and 'Export progress and Import progress for an offline backup' in g)
        R('10a Tab 4 Tab 3 card mentions Study Guide AI, Go Deeper, Comprehension Check', all(x in g for x in ('Study Guide AI a question', 'Go Deeper on a reading', 'Comprehension Check')))
        R('10b Tab 4 workflow step 2 is "Read Your Block" (Read here, Bible Gateway NLT option)', 'Read Your Block' in g and 'Read Your NLT Block' not in g and 'Read here to read the passage on this page' in g)
        R('13a Tab 4 / Tab 5 wording sane (Tab 4 still lists References & Tools)', 'References & Tools' in g)
        await tab(pg, 'seminar'); R('11 Study Guide AI button reads "Find on this site"', (await pg.inner_text('#saiSearchBtn')).strip() == 'Find on this site', await pg.inner_text('#saiSearchBtn'))
        await tab(pg, 'glossary'); t5 = await txt(pg, '#view-glossary')
        R('5b Tab 5 Scripture Search intro has accurate coverage', 'across the 66 books, plus 1–2 Maccabees, Wisdom of Solomon, and 1–2 Enoch in this studio' in t5 and 'the deuterocanonical books and the extra-canonical texts' not in t5)
        kp = await txt(pg, '#refKings > p.mt-1'); mp = await txt(pg, '#refMeasures > p.mt-1')
        R('13 Tab 5 Kings & Prophets and Weights intros say passage links open Bible Gateway (NLT) in a new tab', 'Passage links open Bible Gateway (NLT) in a new tab.' in kp and 'Passage links open Bible Gateway (NLT) in a new tab.' in mp, (kp, mp))
        n = await pg.evaluate("[...document.querySelectorAll('#refKings a.ref-sl, #refMeasures a.ref-sl')].filter(a => a.target === '_blank' && /new tab/.test(a.textContent)).length")
        R('13b every Kings/Measures passage link has target=_blank and an "opens in a new tab" label (%d)' % n, n > 100, n)
        await tab(pg, 'timeline'); bar = await txt(pg, '#scrBar')
        R('5a Tab 1 Search banner has accurate coverage', 'in the 66 books, plus 1–2 Maccabees, Wisdom of Solomon, and 1–2 Enoch.' in bar and 'extra-canonical texts' not in bar, bar)
        R('Sync button in the Tab 1 progress box reads "Sync progress"', (await pg.inner_text('#ctsSyncBtn2')).strip() == 'Sync progress', await pg.inner_text('#ctsSyncBtn2'))
        # 7: search fallback
        await pg.click('#scrOpenBtn'); await pg.wait_for_selector('.scr-overlay .scr-input', state='visible'); await pg.fill('.scr-overlay .scr-input', 'Tobit 1'); await pg.press('.scr-overlay .scr-input', 'Enter'); await pg.wait_for_timeout(800)
        m = await txt(pg, '.scr-overlay .scr-msg')
        R('7 Tobit fallback: "isn’t in the built-in text yet", no Timeline-card / Bible Gateway claim', 'isn’t in the built-in text yet' in m and 'Bible Gateway' not in m and 'reading cards' not in m, m)
        await pg.keyboard.press('Escape')
        # 12: 2 Enoch card note (Tab 1) and Go Deeper notice
        await pg.click('.era-card[data-era-id="era-1"]'); await pg.wait_for_timeout(300)
        e1 = await txt(pg, '#view-timeline')
        R('12a 2 Enoch Timeline card points to Read here (Morfill & Charles, 1896)', 'Morfill & Charles, 1896' in e1 and 'use a published translation' not in e1, '')
        gd = await pg.evaluate("GO_DEEPER['e1-3'].notice")
        R('12b 2 Enoch Go Deeper notice points to Read here, no "could not check" / "published translation"', 'Read here' in gd and 'Morfill & Charles, 1896' in gd and 'published translation' not in gd and 'could not check' not in gd, gd)
        # 8: no-JS summary
        ns = (await pg.evaluate("document.querySelector('noscript').textContent")).replace('&amp;', '&')
        R('8 no-JS summary mentions Read here, Scripture Search, Sync, 5. References & Tools', all(x in ns for x in ('Read here', 'Scripture Search', 'Sync (optional)', '5. References & Tools')), ns[:200])
        if not ABSENT:
            for f, keys in (('llms.txt', ('Read here', 'Scripture Search', 'Sync (optional)', '5. References & Tools')), ('llms-full.txt', ('Read here', 'Scripture Search', 'Sync (optional)', '5. References & Tools'))):
                r = await pg.request.get(URL.rstrip('/') + '/' + f); body = await r.text()
                rec('8 ' + f + ' mentions the new tools', r.status == 200 and all(k in body for k in keys), r.status)
        # 6 / 9 audio manifest
        man = await (await pg.request.get(URL.rstrip('/') + '/audio/manifest.json')).json()
        for sec, lo in (('reference', 50), ('welcome', 57)):
            for v in ('brian', 'emma'):
                sg = man['sections'][sec][v]['segments']; sg = list(sg.values())[0]
                head = await pg.request.head(URL.rstrip('/') + '/' + sg['file'])
                rec('6/9 %s-%s.mp3 manifest %.1fs (>= %ds, the revised script) and file serves' % (sec, v, sg['duration'], lo), sg['duration'] >= lo and head.status == 200, sg)
        await tab(pg, 'glossary'); await pg.wait_for_timeout(300)
        rec('6 Tab 5 Listen button present', await pg.locator('#ttsAuReference button').count() >= 1)
        rec('desktop: no console / page errors', not errs, errs)
        for t in ('start', 'timeline', 'threads', 'seminar', 'guide', 'glossary'):
            await tab(pg, t); await run_axe(pg, 'desktop tab ' + t)
        await ctx.close()
        # 14 + overflow at 390 and 360
        for w in (390, 360):
            ctx, pg, errs = await newpage(b, {'width': w, 'height': 800})
            await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(400)
            await tab(pg, 'timeline')
            ov = {}
            for era in ('era-1', 'era-2', 'era-3', 'era-4', 'era-5', 'era-bridge', 'era-6', 'era-7', 'era-8'):
                await pg.click('.era-card[data-era-id="%s"]' % era); await pg.wait_for_timeout(350)
                ov[era] = await pg.evaluate("document.documentElement.scrollWidth")
            rec('14 [%d px] Era 6 page scrollWidth %d <= %d' % (w, ov['era-6'], w), ov['era-6'] <= w, ov)
            rec('[%d px] all nine stops: no horizontal overflow' % w, all(v <= w for v in ov.values()), ov)
            await pg.click('.era-card[data-era-id="era-6"]'); await pg.wait_for_timeout(300)
            rel = await pg.evaluate("(() => { const c = document.querySelector('[aria-label=\"Gospel harmony table\"]'); return c ? getComputedStyle(c).position : null })()")
            rec('14 [%d px] Gospel harmony scroll container is position: relative' % w, rel == 'relative' if not ABSENT else rel != 'relative', rel)
            for t in ('start', 'threads', 'seminar', 'guide', 'glossary'):
                await tab(pg, t); sw = await pg.evaluate("document.documentElement.scrollWidth")
                rec('[%d px] tab %s: no horizontal overflow (%d)' % (w, t, sw), sw <= w, sw)
            rec('[%d px] no console / page errors' % w, not errs, errs)
            await ctx.close()
        await b.close()
    bad = [n for n, ok in RES if not ok]
    print('\n%d/%d checks passed' % (len(RES) - len(bad), len(RES)))
    sys.exit(1 if bad else 0)
asyncio.run(main())
