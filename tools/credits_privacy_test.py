#!/usr/bin/env python3
# Credits & Licenses / Privacy / OCA quotes / Study Guide AI quote rules test (2026-12-13, John [pt248u] copyright audit).
# Usage: python3 tools/credits_privacy_test.py <page URL, e.g. https://theologytimeline.com/preview/ or http://127.0.0.1:8123/preview/ or the live root>
# Staging always carries the three changes; the live root only once CREDITS_PRIVACY_LIVE / OCA_QUOTES_LIVE / AI_QUOTES_LIVE are True (then it checks they are absent).
import asyncio, os, sys, re, json
from playwright.async_api import async_playwright
URL = next(a for a in sys.argv[1:] if a.startswith('http'))
AXE = os.environ.get('AXE_PATH', '/tmp/a11y-audit/node_modules/axe-core/axe.min.js')
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BP = open(os.path.join(REPO, 'tools', 'build_preview.py'), encoding='utf-8').read()
flag = lambda n: re.search(r'^' + n + r' = True', BP, re.M) is not None
IS_PREVIEW = '/preview' in URL
CP, OCA, AI = (IS_PREVIEW or flag('CREDITS_PRIVACY_LIVE')), (IS_PREVIEW or flag('OCA_QUOTES_LIVE')), (IS_PREVIEW or flag('AI_QUOTES_LIVE'))
RES = []; ERRS = []
def rec(name, ok, detail=''):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:500]))
INIT = "try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}"
async def fresh(b, vp, touch=False):
    ctx = await b.new_context(viewport=vp, has_touch=touch, is_mobile=touch)
    pg = await ctx.new_page(); errs = []
    await pg.add_init_script(INIT)
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(500)
    ERRS.append(errs)
    return ctx, pg, errs
async def axe(pg, label):
    await pg.add_script_tag(path=AXE)
    r = await pg.evaluate("axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r => r.violations.map(v => v.id + ': ' + v.nodes.slice(0, 2).map(n => n.target.join(' ')).join(' | ')))")
    rec(label + ': axe violations = 0', not r, r)
REQUIRED = [
    'Scripture quotations marked (NLT) are taken from the Holy Bible, New Living Translation, copyright © 1996, 2004, 2015 by Tyndale House Ministries. Used by permission. All rights reserved.',
    'Excerpts from the English translation of the Catechism of the Catholic Church for use in the United States of America Copyright © 1994, United States Catholic Conference, Inc. -- Libreria Editrice Vaticana. Used with Permission.',
    'English translation of the Catechism of the Catholic Church: Modifications from the Editio Typica copyright © 1997, United States Conference of Catholic Bishops—Libreria Editrice Vaticana.',
    'dedicated to the public domain', 'Berean Standard Bible', 'Jordan Gilbert', 'Barry Hays', 'Bob Souer', 'openbible.com',
    'World English Bible', 'is a trademark of eBible.org', 'R. H. Charles', '1917', 'Morfill', '1896', 'Heroicons', 'MIT License', "Strong", 'Westminster Confession', 'Thirty-Nine Articles',
    'SIL Open Font License', 'Inter', 'Newsreader', 'Tailwind CSS', 'supabase-js', 'edge-tts', 'Sefaria', 'CC BY-NC', 'CC BY', 'CC0', 'William Davidson Edition',
    '© 2026 John N. Quinby. Original text all rights reserved.']
PRIV = ['Supabase', 'sign-in link', 'Google Form', 'Google Fonts', 'Groq', 'private log', 'no analytics']
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx, pg, errs = await fresh(b, {'width': 1280, 'height': 900})
        html = await pg.content()
        if not CP:
            rec('[feature off] page carries no footer, dialog or credits code', 'cpDialog' not in html and 'cpFoot' not in html and 'data-cp-open' not in html)
        else:
            foot = pg.locator('#cpFoot'); await foot.scroll_into_view_if_needed()
            rec('footer is visible after the main content with the copyright line and a small Credits & Privacy link', await foot.is_visible() and '© 2026 John N. Quinby. Original text all rights reserved.' in await foot.inner_text() and await foot.locator('[data-cp-go="cpCredits"]').count() == 1)
            rec('top header is untouched: no credits/privacy controls in the header', await pg.evaluate("![...document.querySelectorAll('header [data-cp-go], header .cp-link, header a[href*=credits]')].length"))
            rec('no dialog and no separate page: the full text is one block (#cpWrap) at the very bottom of 5. References & Tools', await pg.evaluate("(() => { const w = document.getElementById('cpWrap'), v = document.getElementById('view-glossary'); if (!w || !v || !v.contains(w) || document.querySelector('dialog')) return false; const kids = [...v.children]; let last = kids[kids.length - 1]; return last === w || last.contains(w) })()"))
            await pg.click('#tab-glossary'); await pg.wait_for_timeout(300)
            rec('the block is below every Tab 5 card (after the last visible panel)', await pg.evaluate("(() => { const w = document.getElementById('cpWrap').getBoundingClientRect().top + scrollY; return [...document.querySelectorAll('#view-glossary [role=tabpanel]:not([hidden])')].every((e) => e.getBoundingClientRect().bottom + scrollY <= w + 1) })()"))
            txt = re.sub(r'\s+', ' ', await pg.evaluate("document.getElementById('cpCredits').textContent"))
            miss = [r for r in REQUIRED if r not in txt]
            rec('credits text holds every required notice and credit (%d checks)' % len(REQUIRED), not miss, miss)
            rec('every Sefaria quoting version is listed with its license (>= 6 versions)', await pg.evaluate("document.querySelectorAll('#cpCredits details ul li').length >= 6"))
            ext = await pg.evaluate("[...document.querySelectorAll('#cpWrap a[href^=http]')].filter(a => a.target !== '_blank' || !/noopener/.test(a.rel)).map(a => a.href)")
            rec('every external link in the block opens in a new tab with noopener', not ext, ext)
            ptxt = re.sub(r'\s+', ' ', await pg.evaluate("document.getElementById('cpPrivacy').textContent"))
            miss = [r for r in PRIV if r not in ptxt]
            rec('privacy text covers sync email, feedback form, Google Fonts, the AI relay / Groq and logging', not miss, miss)
            rec('Credits comes first and Privacy follows it in the same block', await pg.evaluate("document.getElementById('cpCredits').compareDocumentPosition(document.getElementById('cpPrivacy')) & Node.DOCUMENT_POSITION_FOLLOWING ? true : false"))
            await axe(pg, '[Tab 5 with the block, desktop]')
            await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
            await foot.locator('[data-cp-go]').click(); await pg.wait_for_timeout(900)
            rec('footer link switches to Tab 5 and scrolls to the Credits & Licenses heading', await pg.evaluate("(() => { const v = document.getElementById('view-glossary'); const r = document.getElementById('cpCredits').getBoundingClientRect(); return !v.classList.contains('hidden') && r.top >= 0 && r.top < innerHeight * 0.5 })()"))
            src = html
            bad = [k for k in ('document.cookie', 'googletagmanager', 'google-analytics', 'gtag(', 'adsbygoogle', 'doubleclick', 'fbq(') if k in src]
            rec('page source has no cookies, analytics or ad scripts (the privacy text says there are none)', not bad, bad)
            await ctx.close()
            ctx, pg, errs = await fresh(b, {'width': 390, 'height': 844}, True)
            await pg.evaluate("goToTab('glossary')"); await pg.wait_for_timeout(300)
            w = await pg.evaluate("[document.documentElement.scrollWidth, document.getElementById('cpWrap').scrollWidth, document.getElementById('cpWrap').clientWidth]")
            rec('390px: the block fits the screen with no horizontal overflow', w[0] <= 390 and w[1] <= w[2] + 1, w)
            await axe(pg, '[Tab 5 with the block, mobile]')
            await ctx.close()
            ctx, pg, errs = await fresh(b, {'width': 1280, 'height': 900})
            await pg.goto(URL.split('#')[0] + '#privacy', wait_until='networkidle'); await pg.wait_for_timeout(900)
            rec('#privacy in the address opens Tab 5 at the Privacy section', await pg.evaluate("(() => { const r = document.getElementById('cpPrivacy').getBoundingClientRect(); return !document.getElementById('view-glossary').classList.contains('hidden') && r.top >= 0 && r.top < innerHeight * 0.6 })()"))
            await ctx.close()
            ctx, pg, errs = await fresh(b, {'width': 1280, 'height': 900})
            await pg.evaluate("document.querySelector('[data-cts-sync-open], #ctsSyncOpen, .cts-sync-trigger, [data-sync-open]') && 0")
            opened = await pg.evaluate("(() => { const b = [...document.querySelectorAll('button')].find((x) => /sync progress/i.test(x.textContent)); if (!b) return false; b.click(); return true })()"); await pg.wait_for_timeout(500)
            rec('Sync sign-in box has the small Credits & Privacy link beside its privacy blurb', opened and await pg.evaluate("!!document.querySelector('#ctsSyncPrivacy + #ctsSyncCp [data-cp-go]')"))
            if opened:
                await pg.evaluate("document.querySelector('#ctsSyncCp [data-cp-go]').click()"); await pg.wait_for_timeout(900)
                rec('that link closes the sign-in box and jumps to the Privacy section on Tab 5', await pg.evaluate("(() => { const o = document.querySelector('.cts-sync-overlay'); const r = document.getElementById('cpPrivacy').getBoundingClientRect(); return o.hidden && !document.getElementById('view-glossary').classList.contains('hidden') && r.top >= 0 && r.top < innerHeight * 0.6 })()"))
        await ctx.close()
        # ---- OCA quotes
        ctx, pg, errs = await fresh(b, {'width': 1280, 'height': 900})
        html = await pg.content()
        oca = re.findall(r'"text": "((?:[^"\\]|\\.)*)",\s*"url": "https://www\.oca\.org[^"]*"', html)
        items = re.findall(r'\{[^{}]*?"text": "((?:[^"\\]|\\.)*)"[^{}]*?"src":\s*\{[^{}]*?oca\.org[^{}]*?\}', html, re.S)
        qs = [len(m.split()) for t in items for m in re.findall(r'“([^”]+)”', json.loads('"' + t + '"'))]
        rec('OCA items found on the page (%d)' % len(items), len(items) >= 50, len(items))
        if OCA:
            rec('OCA quotes: longest quotation <= 10 words, total quoted words <= 200 (was 893)', qs and max(qs) <= 10 and sum(qs) <= 200, (max(qs or [0]), sum(qs)))
        else:
            rec('[feature off] OCA quotations unchanged (total quoted words > 600)', sum(qs) > 600, sum(qs))
        await ctx.close()
        # ---- Study Guide AI
        ctx, pg, errs = await fresh(b, {'width': 1280, 'height': 900})
        html = await pg.content()
        if AI:
            rec('Study Guide AI: prompt asks for BSB / WEB quotes, NLT and NRSVUE as links only', 'quote only the Berean Standard Bible (BSB) for the 66 books' in html and 'NLT for the 66 books, NRSVUE' not in html)
            rec('Live Seminar Prompt rule 2 names BSB / WEB', 'Do not quote the NLT or NRSVUE' in html)
            rec('visible AI-generated note in the Ask panel', await pg.evaluate("(() => { const n = document.getElementById('saiAiNote'); return !!n && /AI-generated, check against Scripture/.test(n.textContent) })()"))
            sent = []
            async def route(r):
                try: sent.append(json.loads(r.request.post_data or '{}'))
                except Exception: pass
                await r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'ok': True, 'answer': 'Test answer (Genesis 1:1).', 'model': 'x', 'offTopic': False, 'byok': False, 'limit': 5, 'remaining': 4}))
            await pg.route('**/api/study-chat*', route)
            await pg.route('https://*.vercel.app/**', route)
            try:
                await pg.click('#tab-seminar'); await pg.wait_for_timeout(300)
                await pg.fill('#saiQuestion', 'What does Messiah mean?'); await pg.click('#saiAskBtn'); await pg.wait_for_timeout(900)
            except Exception as e: sent.append({'err': str(e)})
            rec('the live-AI request carries promptV: 2', any(s.get('promptV') == 2 for s in sent), sent)
            rec('the AI-generated caveat under a live answer is readable (>= 12.5px) and says BSB / WEB', await pg.evaluate("(() => { const c = document.querySelector('.sai-caveat'); return !!c && parseFloat(getComputedStyle(c).fontSize) >= 12.5 && /BSB or WEB/.test(c.textContent) })()"))
        else:
            rec('[feature off] Study Guide AI unchanged (old prompt, no promptV, no AI note)', 'NLT for the 66 books, NRSVUE' in html and 'promptV' not in html and 'saiAiNote' not in html)
        qa = await (await ctx.request.get(URL.split('#')[0].rstrip('/') + '/study-ai/qa-bank.json')).text()
        n_nlt = len(re.findall(r'\(NLT\)|NLT:', qa))
        if AI:
            rec('qa-bank answers quote BSB / WEB (no (NLT) or NRSVUE quotes)', n_nlt == 0 and '(NRSVUE)' not in qa and 'NRSVUE:' not in qa, n_nlt)
        else:
            rec('qa-bank still served', len(qa) > 1000)
        await ctx.close(); await b.close()
    rec('0 console/page errors across all scenarios', all(not e for e in ERRS), [e for e in ERRS if e])
    bad = [n for n, ok in RES if not ok]
    print('\n%d/%d passed' % (len(RES) - len(bad), len(RES)))
    sys.exit(1 if bad else 0)
asyncio.run(main())
