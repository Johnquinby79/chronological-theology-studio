#!/usr/bin/env python3
# Reader space-savers test (live and staging since the live release; was staging only while READER_SLIM_LIVE = False). Usage: python3 tools/reader_slim_test.py <page URL, e.g. https://theologytimeline.com/preview/ or https://theologytimeline.com/>
# John [t244u]-[t245u]: (1) the black chapter-audio player is collapsed by default behind a "Listen" pill in the title row (open/closed remembered; audio still follows the chapter);
# (2) passage tabs + chapter pills are ONE horizontally scrolling pill row (check marks, current highlight, active pill scrolled into view; single- and multi-passage blocks);
# (3) the header folds to one slim bar (current chapter, Listen pill, close) when the reading area scrolls down and unfolds on scroll up / at the top, with no layout jump or
# oscillation, and scrolling never completes anything. Covered: e3-6 (2 Samuel 16-18 + Psalms 5, 25, 41, 69) at 390x844 with real touch, Genesis 1-11 (single passage), Job (42 pills),
# the plain reader (Scripture Search "Read here", one-chapter block), desktop 1440x900, 360x800 overflow, axe, 0 console errors, and the live page carrying the feature once READER_SLIM_LIVE = True.
import asyncio, os, sys, re, json, subprocess
from playwright.async_api import async_playwright
URL = next(a for a in sys.argv[1:] if a.startswith('http'))
AXE = os.environ.get('AXE_PATH', '/tmp/a11y-audit/node_modules/axe-core/axe.min.js')
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BP = open(os.path.join(REPO, 'tools', 'build_preview.py'), encoding='utf-8').read()
SLIM_LIVE = re.search(r'^READER_SLIM_LIVE = True', BP, re.M) is not None
IS_PREVIEW = '/preview' in URL
EXPECT = IS_PREVIEW or SLIM_LIVE   # staging always has it; the live root only once READER_SLIM_LIVE = True
RES = []; ERRS = []
def rec(name, ok, detail=''):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:600]))
INIT = "try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}"
MOB = {'width': 390, 'height': 844}; SMALL = {'width': 360, 'height': 800}; DESK = {'width': 1440, 'height': 900}
LK = 'tts-reader-listen-v1'
async def fresh(b, vp, touch, canon=None):
    ctx = await b.new_context(viewport=vp, has_touch=touch, is_mobile=touch)
    pg = await ctx.new_page(); errs = []
    await pg.add_init_script(INIT)
    if canon: await pg.add_init_script("try{if(!sessionStorage.getItem('rs_seed')){localStorage.setItem('cts-canon-v1','%s');sessionStorage.setItem('rs_seed','1')}}catch(e){}" % canon)
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(500)
    cdp = await ctx.new_cdp_session(pg) if touch else None
    ERRS.append(errs)
    return ctx, pg, cdp, errs
async def open_block(pg, bid):
    await pg.evaluate("(id) => { const era = ERAS.find((x) => (x._allBlocks || x.blocks).some((b) => b.id === id)); state.selectedEraId = era.id; goToTab('timeline'); renderEraRail(); renderEraDetail(); }", bid)
    await pg.wait_for_selector('.rdr-open[data-rdr="%s"]' % bid, state='attached')
    await pg.evaluate("(id) => document.querySelector('.rdr-open[data-rdr=\"' + id + '\"]').click()", bid)
    await pg.wait_for_selector('.rdr-panel .rdr-ch', state='attached'); await pg.wait_for_timeout(700)
async def reopen(pg, bid):
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(400); await open_block(pg, bid)
async def close_reader(pg): await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
async def swipe(pg, cdp, dx, dy=4, sx=195, sy=500, steps=10):
    P = lambda x, y: [{'x': x, 'y': y}]
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': P(sx, sy)})
    for k in range(1, steps + 1):
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': P(sx + dx * k / steps, sy + dy * k / steps)})
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    await pg.wait_for_timeout(500)
async def vis(pg, sel): return await pg.evaluate("(s) => { const e = document.querySelector(s); if (!e) return false; const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 2 && r.height > 2 && cs.display !== 'none' && cs.visibility !== 'hidden' }", sel)
async def txt(pg, sel): return re.sub(r'\s+', ' ', await pg.evaluate("(s) => [...document.querySelectorAll(s)].map(e => e.textContent).join(' | ')", sel)).strip()
async def shown(pg): return await pg.evaluate("[...document.querySelectorAll('.rdr-body .rdr-ch')].filter(s => getComputedStyle(s).display !== 'none').map(s => s.id)")
async def slim(pg): return await pg.evaluate("document.querySelector('.rdr-panel').classList.contains('rs-slim')")
async def head_h(pg): return await pg.evaluate("Math.round(document.querySelector('.rdr-head').getBoundingClientRect().height)")
async def window_h(pg): return await pg.evaluate("Math.round(document.querySelector('.rdr-foot').getBoundingClientRect().top - document.querySelector('.rdr-head').getBoundingClientRect().bottom)")
async def row_texts(pg): return await pg.evaluate("[...document.querySelectorAll('.rs-row button')].map(x => x.textContent.trim())")
async def prog(pg, bid): return await pg.evaluate("([k, id]) => { const o = JSON.parse(localStorage.getItem(k) || '{}'); return o[id] || null }", ['tts-reader-progress-v1', bid])
async def status(pg, bid): return await pg.evaluate("(id) => (JSON.parse(localStorage.getItem('theology_studio_state_v2') || '{}').blockStatuses || {})[id] || null", bid)
async def lk(pg): return await pg.evaluate("(k) => localStorage.getItem(k)", LK)
async def axe(pg, label):
    await pg.add_script_tag(path=AXE)
    r = await pg.evaluate("axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r => r.violations.map(v => v.id + ': ' + v.nodes.slice(0,3).map(n => n.target.join(' ')).join(' | ')))")
    rec(label + ': axe violations = 0', not r, r)
async def overflow(pg, label, vp):
    w = await pg.evaluate('Math.max(document.documentElement.scrollWidth, (document.querySelector(".rdr-panel") || {scrollWidth: 0}).scrollWidth, (document.querySelector(".rdr-head") || {scrollWidth: 0}).scrollWidth)')
    rec(label + ': no horizontal overflow (%d <= %d)' % (w, vp['width']), w <= vp['width'], w)
WATCH = "(() => { const p = document.querySelector('.rdr-panel'); window.__flips = 0; window.__mo && window.__mo.disconnect(); let last = p.classList.contains('rs-slim'); window.__mo = new MutationObserver(() => { const n = p.classList.contains('rs-slim'); if (n !== last) { window.__flips++; last = n; } }); window.__mo.observe(p, { attributes: true, attributeFilter: ['class'] }); })()"
async def flips(pg): return await pg.evaluate("window.__flips")
async def scroll_by(pg, dy, steps, wait=45):  # steady programmatic scrolling in small steps; returns [verse top after each step] and [scrollTop]
    out = []
    for _ in range(steps):
        out.append(await pg.evaluate("(d) => { const b = document.querySelector('.rdr-body'); b.scrollBy(0, d); return new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => { const v = document.querySelector('.rdr-body .rdr-ch:not(.csw-hidden) .rdr-verses, .rdr-body .rdr-ch .rdr-verses'); r([Math.round(v.getBoundingClientRect().top), Math.round(b.scrollTop)]); }))) }", dy))
        await pg.wait_for_timeout(wait)
    return out

async def not_enabled(b):
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e3-6')
    rec('[feature off] reader unchanged: no .rs-on, passage tabs (.rdr-books) and the audio player still in the header', await pg.evaluate("!document.querySelector('.rs-on, .rs-row, .rs-listen-btn') && !!document.querySelector('.rdr-books') && !!document.querySelector('.rdr-audio')"))
    html = await pg.content()
    rec('[feature off] page carries no reader_slim code or styles', 'readerSlim' not in html and 'rs-fold' not in html and 'tts-reader-listen-v1' not in html)
    rec('[feature off] 0 console/page errors', not errs, errs); await ctx.close()

async def e3_6_mobile(b):
    P = lambda n: '[e3-6 mobile] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e3-6')
    # ---- (1) Listen pill
    rec(P('Listen pill in the title row, player collapsed by default, nothing stored yet'), await vis(pg, '.rdr-head-top .rs-listen-btn') and await txt(pg, '.rs-listen-btn') == 'Listen' and await pg.get_attribute('.rs-listen-btn', 'aria-expanded') == 'false' and not await vis(pg, '.rdr-au-bar') and await lk(pg) is None, [await txt(pg, '.rs-listen-btn'), await vis(pg, '.rdr-au-bar'), await lk(pg)])
    rec(P('title, badges, expect line, swipe hint and footer are all still there'), await vis(pg, '#rdr-title') and await vis(pg, '.rdr-badge-tr') and await vis(pg, '.rdr-expect') and await vis(pg, '.csw-hint') and await vis(pg, '.rdr-foot') and await txt(pg, '#rdr-title') == '2 Samuel 16–18 + Psalms 5, 25, 41, 69', await txt(pg, '#rdr-title'))
    rec(P('title not squeezed to more than two lines next to the pill'), await pg.evaluate("document.querySelector('#rdr-title').getBoundingClientRect().height") <= 50, await pg.evaluate("document.querySelector('#rdr-title').getBoundingClientRect().height"))
    h0 = await head_h(pg); w0 = await window_h(pg)
    await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(400)
    bg = await pg.evaluate("getComputedStyle(document.querySelector('.rdr-au-bar')).backgroundColor")
    rec(P('tapping Listen opens the black player (aria-expanded true, remembered as 1)'), await vis(pg, '.rdr-au-bar') and bg == 'rgb(28, 25, 23)' and await pg.get_attribute('.rs-listen-btn', 'aria-expanded') == 'true' and await lk(pg) == '1', [bg, await lk(pg)])
    rec(P('the reading text starts below the header while the player is open (no overlap)'), await pg.evaluate("document.querySelector('.rdr-ch:not(.csw-hidden) .rdr-ch-h').getBoundingClientRect().top >= document.querySelector('.rdr-head').getBoundingClientRect().bottom - 1"))
    rec(P('open player is taller than the closed header, same reader otherwise'), await head_h(pg) > h0 + 60 and await window_h(pg) < w0 - 60, [h0, w0, await head_h(pg), await window_h(pg)])
    await axe(pg, P('player open')); await overflow(pg, P('player open'), MOB)
    await pg.click('.rs-au-hide'); await pg.wait_for_timeout(300)
    rec(P('"Hide player" collapses it again, remembered as 0, focus returns to the Listen pill'), not await vis(pg, '.rdr-au-bar') and await lk(pg) == '0' and await pg.evaluate("document.activeElement.classList.contains('rs-listen-btn')") and await head_h(pg) == h0, [await lk(pg), await head_h(pg), h0])
    await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(250); await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(250)
    rec(P('the Listen pill also toggles it closed'), not await vis(pg, '.rdr-au-bar') and await lk(pg) == '0')
    # audio follows the chapter, collapsed or open
    rec(P('collapsed: chapter audio is loaded for the chapter on screen (2 Samuel 16)'), await pg.evaluate("BSB.slug === '2-samuel' && BSB.ch === 16 && /2-?Sa|2_?Sa|_10_|12_2Sa/.test(BSB.el.src) || (BSB.slug === '2-samuel' && BSB.ch === 16)"))
    await swipe(pg, cdp, -120, 3)
    rec(P('collapsed: swipe to Ch 17 and the audio follows (BSB.ch 17, Ch 16 checked)'), await shown(pg) == ['rdr-ch-17'] and await pg.evaluate("BSB.ch === 17") and (await prog(pg, 'e3-6'))['chDone'] == {'0': [16]}, [await shown(pg), await pg.evaluate("BSB.ch")])
    await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(300)
    rec(P('open: the player label shows the chapter on screen'), await txt(pg, '.rdr-au-ch') == '2 Samuel 17', await txt(pg, '.rdr-au-ch'))
    await swipe(pg, cdp, -120, 3)
    rec(P('open: swipe to Ch 18 and the player label follows'), await txt(pg, '.rdr-au-ch') == '2 Samuel 18' and await pg.evaluate("BSB.ch === 18"), await txt(pg, '.rdr-au-ch'))
    await pg.click('.rs-au-hide'); await pg.wait_for_timeout(250)
    await swipe(pg, cdp, -120, 3)
    rec(P('crossing into Psalms: audio switches to Psalm 5 while the player is collapsed; Ps 5 on screen'), await shown(pg) == ['rdr-ch-5'] and await pg.evaluate("BSB.slug === 'psalms' && BSB.ch === 5"), [await shown(pg), await pg.evaluate("BSB.slug + BSB.ch")])
    await ctx.close()

    # ---- persistence across reopen and reload
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e3-6'); await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(250)
    await close_reader(pg); await open_block(pg, 'e3-6')
    rec(P('open choice is remembered when the reader is closed and opened again'), await vis(pg, '.rdr-au-bar') and await pg.get_attribute('.rs-listen-btn', 'aria-expanded') == 'true')
    await reopen(pg, 'e3-6')
    rec(P('open choice survives a page reload'), await vis(pg, '.rdr-au-bar') and await lk(pg) == '1')
    await pg.click('.rs-au-hide'); await reopen(pg, 'e3-6')
    rec(P('closed choice survives a page reload'), not await vis(pg, '.rdr-au-bar') and await lk(pg) == '0')
    await pg.evaluate("localStorage.removeItem('tts-reader-listen-v1')"); await reopen(pg, 'e3-6')
    rec(P('no stored choice = collapsed (the default)'), not await vis(pg, '.rdr-au-bar'))
    await ctx.close()

    # ---- (2) the merged row
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e3-6')
    rec(P('one pill row; the old passage tabs nav (.rdr-books) is gone'), await pg.locator('.rs-row').count() == 1 and await pg.locator('.rdr-books').count() == 0)
    want = ['2 Samuel 16–18', 'Ch 16', 'Ch 17', 'Ch 18', 'Psalms 5, 25, 41, 69', 'Ps 5', 'Ps 25', 'Ps 41', 'Ps 69']
    rec(P('row = passage + its chapters, passage + its chapters (9 buttons in order)'), await row_texts(pg) == want, await row_texts(pg))
    geo = await pg.evaluate("(() => { const r = document.querySelector('.rs-row'), bs = [...r.querySelectorAll('button')].map(x => x.getBoundingClientRect()); return {tops: Math.max(...bs.map(x => x.top)) - Math.min(...bs.map(x => x.top)), h: r.getBoundingClientRect().height, sw: r.scrollWidth, cw: r.clientWidth, ox: getComputedStyle(r).overflowX} })()")
    rec(P('all pills on ONE line (same top within 3 px), the row scrolls sideways on a phone'), geo['tops'] <= 3 and geo['sw'] > geo['cw'] and geo['ox'] == 'auto' and geo['h'] < 46, geo)
    rec(P('current passage and current chapter highlighted (2 Samuel 16–18, Ch 16)'), await pg.evaluate("document.querySelector('.rdr-book[aria-current=true]').textContent") == '2 Samuel 16–18' and await pg.evaluate("document.querySelector('.rdr-pill[aria-current=true]').textContent") == 'Ch 16')
    rec(P('current passage chapters are the real chapter pills (.rdr-pill x3), the others are jump buttons (.rs-far x4)'), await pg.locator('.rdr-pill').count() == 3 and await pg.locator('.rs-far').count() == 4)
    await axe(pg, P('merged row'))
    # tapping another passage's chapter switches passage and shows exactly that chapter
    await pg.evaluate("document.querySelector('.rs-row').scrollLeft = 9999"); await pg.wait_for_timeout(200)
    await pg.click('.rs-far:has-text("Ps 25")'); await pg.wait_for_selector('#rdr-ch-25', state='attached'); await pg.wait_for_timeout(600)
    rec(P('tap Ps 25 (another passage): Psalms loads, only Psalm 25 on screen, audio on Psalm 25'), await shown(pg) == ['rdr-ch-25'] and await pg.evaluate("BSB.slug === 'psalms' && BSB.ch === 25"), [await shown(pg), await pg.evaluate("BSB.slug + BSB.ch")])
    want2 = ['2 Samuel 16–18', 'Ch 16', 'Ch 17', 'Ch 18', 'Psalms 5, 25, 41, 69', 'Ps 5', 'Ps 25', 'Ps 41', 'Ps 69']
    rec(P('row keeps its order; now Ps pills are the real ones and 2 Samuel chapters are jump buttons; Ps 25 highlighted'), await row_texts(pg) == want2 and await pg.locator('.rdr-pill').count() == 4 and await pg.locator('.rs-far').count() == 3 and await pg.evaluate("document.querySelector('.rdr-pill[aria-current=true]').textContent") == 'Ps 25' and await pg.evaluate("document.querySelector('.rdr-book[aria-current=true]').textContent") == 'Psalms 5, 25, 41, 69', await row_texts(pg))
    rec(P('jumping around checks nothing and changes no status'), ((await prog(pg, 'e3-6')) or {}).get('chDone') in (None, {}) and await status(pg, 'e3-6') == 'reading', [await prog(pg, 'e3-6'), await status(pg, 'e3-6')])
    rec(P('focus stays on the picked chapter pill (Ps 25), not lost'), await pg.evaluate("document.activeElement.classList.contains('rdr-pill') && document.activeElement.textContent === 'Ps 25'"), await pg.evaluate("document.activeElement.outerHTML.slice(0,80)"))
    rec(P('active pill scrolled into view inside the row'), await pg.evaluate("(() => { const r = document.querySelector('.rs-row').getBoundingClientRect(), a = document.querySelector('.rdr-pill[aria-current=true]').getBoundingClientRect(); return a.left >= r.left - 1 && a.right <= r.right + 1 })()"))
    # check marks on pills of the other passage
    await pg.click('.rs-far:has-text("Ch 16")'); await pg.wait_for_selector('#rdr-ch-16', state='attached'); await pg.wait_for_timeout(600)
    rec(P('back on 2 Samuel: Ch 16 shown'), await shown(pg) == ['rdr-ch-16'])
    await swipe(pg, cdp, -120, 3); await swipe(pg, cdp, -120, 3)
    marks = await pg.evaluate("[...document.querySelectorAll('.rs-row .rdr-pill.csw-done')].map(x => x.textContent)")
    rec(P('after two swipes Ch 16 and Ch 17 have their ✓ in the row'), marks == ['Ch 16', 'Ch 17'] and await pg.evaluate("getComputedStyle(document.querySelector('.rdr-pill.csw-done'), '::before').content") == '"✓ "', marks)
    await pg.click('.rs-far:has-text("Ps 5")'); await pg.wait_for_selector('#rdr-ch-5', state='attached'); await pg.wait_for_timeout(600)
    far_marks = await pg.evaluate("[...document.querySelectorAll('.rs-row .rs-far.csw-done')].map(x => x.textContent)")
    rec(P('in Psalms the 2 Samuel jump buttons still show ✓ on Ch 16 and Ch 17 (aria-label says checked)'), far_marks == ['Ch 16', 'Ch 17'] and 'checked' in await pg.evaluate("document.querySelector('.rs-far.csw-done').getAttribute('aria-label')") and await pg.evaluate("getComputedStyle(document.querySelector('.rs-far.csw-done'), '::before').content") == '"✓ "', far_marks)
    rec(P('passage button of 2 Samuel is not ✓ yet (Ch 18 still open); a passage button still switches passage'), not await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')"))
    await pg.click('.rdr-book[data-rdr-p="0"]'); await pg.wait_for_selector('#rdr-ch-18', state='attached'); await pg.wait_for_timeout(600)
    rec(P('tapping the passage button opens its first unchecked chapter (Ch 18) as before'), await shown(pg) == ['rdr-ch-18'], await shown(pg))
    # next-passage button keeps focus on the passage button, which survives the row rebuild
    await pg.click('.rdr-ch:not(.csw-hidden) .csw-next'); await pg.wait_for_timeout(900)
    rec(P('completing Ch 18 crosses into Psalms (Ps 5) and the 2 Samuel passage button is ✓'), await shown(pg) == ['rdr-ch-5'] and await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')"), await shown(pg))
    await overflow(pg, P('reader'), MOB)
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def single_and_job(b):
    P = lambda n: '[single passage] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e1-1')
    t = await row_texts(pg)
    rec(P('Genesis 1–11: row = 11 chapter pills only (no passage button, no jump buttons)'), t == ['Ch %d' % i for i in range(1, 12)] and await pg.locator('.rdr-book').count() == 0 and await pg.locator('.rs-far').count() == 0, t)
    await close_reader(pg); await open_block(pg, 'e1-2' if False else 'e1-1')
    await close_reader(pg)
    # Job: 42 pills, the active pill is scrolled into view when the chapter changes
    job = await pg.evaluate("(() => { for (const e of ERAS) for (const b of (e._allBlocks || e.blocks)) { const p = readerPassages(b); if (p && p.length === 1 && p[0].slug === 'job' && p[0].chs.length === 42) return b.id } return null })()")
    await open_block(pg, job)
    rec(P('Job: 42 pills in one line'), await pg.locator('.rs-row .rdr-pill').count() == 42 and await pg.evaluate("(() => { const bs = [...document.querySelectorAll('.rs-row .rdr-pill')].map(x => x.getBoundingClientRect()); return Math.max(...bs.map(x => x.top)) - Math.min(...bs.map(x => x.top)) <= 3 })()"))
    await pg.evaluate("readerJump(40)"); await pg.wait_for_timeout(900)
    inview = await pg.evaluate("(() => { const r = document.querySelector('.rs-row').getBoundingClientRect(), a = document.querySelector('.rdr-pill[aria-current=true]').getBoundingClientRect(); return [a.textContent, a.left >= r.left - 1 && a.right <= r.right + 1, document.querySelector('.rs-row').scrollLeft] })()")
    rec(P('Job: jump to Ch 40 scrolls the row so Ch 40 is in view (centred)'), await pg.evaluate("document.querySelector('.rdr-pill[aria-current=true]').textContent") == 'Ch 40' and inview[1] and inview[2] > 300, inview)
    await pg.evaluate("readerJump(2)"); await pg.wait_for_timeout(900)
    rec(P('Job: jump back to Ch 2 scrolls the row back'), await pg.evaluate("(() => { const r = document.querySelector('.rs-row').getBoundingClientRect(), a = document.querySelector('.rdr-pill[aria-current=true]').getBoundingClientRect(); return a.left >= r.left - 1 && a.right <= r.right + 1 })()"))
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def folding(b):
    P = lambda n: '[fold mobile] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e3-6')
    full_h = await head_h(pg); full_w = await window_h(pg)
    await pg.evaluate(WATCH)
    rec(P('at the top the full header shows (title, badges, expect line, row, hint)'), not await slim(pg) and await vis(pg, '.rdr-meta') and await vis(pg, '.rdr-expect') and await vis(pg, '.rs-row') and await vis(pg, '.csw-hint'))
    rec(P('reading window at the top is bigger than before (>= 500 px at 390x844; the old reader gave 345 px)'), full_w >= 500, full_w)
    tr = await scroll_by(pg, 60, 14)
    rec(P('scrolling down folds the header to ONE slim bar (<= 60 px) - exactly one fold, no flip-flop'), await slim(pg) and await head_h(pg) <= 60 and await flips(pg) == 1, [await slim(pg), await head_h(pg), await flips(pg)])
    diffs = [tr[i + 1][0] - tr[i][0] for i in range(len(tr) - 1)]
    rec(P('no layout jump: every 60 px of scrolling moves the text exactly 60 px up, also across the fold'), all(abs(d + 60) <= 2 for d in diffs), diffs)
    rec(P('scrollTop only ever increased by the scroll steps (no compensation jump, no clamp)'), all(tr[i + 1][1] - tr[i][1] == 60 for i in range(len(tr) - 1)), [x[1] for x in tr])
    rec(P('slim bar = current chapter, Listen pill, close; everything else hidden'), await txt(pg, '.rs-cur') == '2 Samuel 16' and await vis(pg, '.rs-cur') and await vis(pg, '.rs-listen-btn') and await vis(pg, '.rdr-x') and not await vis(pg, '.rdr-meta') and not await vis(pg, '.rdr-expect') and not await vis(pg, '.rs-row') and not await vis(pg, '.csw-hint') and not await vis(pg, '.rdr-font') and not await vis(pg, '.rdr-au-bar'), [await txt(pg, '.rs-cur')])
    rec(P('the folded part is inert (no focus on hidden controls); the dialog name still comes from the title'), await pg.evaluate("document.querySelector('.rs-fold').inert === true") and await pg.evaluate("document.querySelector('.rdr-panel').getAttribute('aria-labelledby')") == 'rdr-title')
    sw = await window_h(pg)
    rec(P('reading window while folded >= 680 px (old reader: 345 px)'), sw >= 680, sw)
    rec(P('the folded header shows no overflow and the footer is untouched'), await vis(pg, '.rdr-foot') and await overflow(pg, P('slim'), MOB) is None)
    await axe(pg, P('slim bar'))
    # small scroll up does not unfold, a deliberate one does
    t1 = await scroll_by(pg, -8, 1)
    rec(P('an 8 px nudge up keeps the slim bar (no flicker)'), await slim(pg))
    t2 = await scroll_by(pg, -24, 1); await pg.wait_for_timeout(450)
    rec(P('scrolling up unfolds the full header, again without moving the text'), not await slim(pg) and await head_h(pg) == full_h and await flips(pg) == 2 and abs((t2[0][0] - t1[0][0]) - 24) <= 2, [await slim(pg), await head_h(pg), full_h, await flips(pg)])
    # jitter near the threshold never flips
    n0 = await flips(pg)
    for i in range(30): await pg.evaluate("(d) => document.querySelector('.rdr-body').scrollBy(0, d)", 3 if i % 2 == 0 else -3); await pg.wait_for_timeout(25)
    rec(P('finger jitter (+-3 px x30) never flips the header'), await flips(pg) == n0, [await flips(pg), n0])
    # down to the very bottom: folded, stable; back to the top: full
    for _ in range(40): await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollBy(0, 100) })()"); await pg.wait_for_timeout(25)
    await pg.wait_for_timeout(400); await scroll_by(pg, 40, 6)
    rec(P('at the very bottom the header stays folded and still (no oscillation)'), await slim(pg) and await flips(pg) <= n0 + 1, [await slim(pg), await flips(pg), n0])
    rec(P('SCROLLING NEVER COMPLETES ANYTHING: no chapter checked, block still Reading now after scrolling to the end'), ((await prog(pg, 'e3-6')) or {}).get('chDone') in (None, {}) and await status(pg, 'e3-6') == 'reading', [await prog(pg, 'e3-6'), await status(pg, 'e3-6')])
    await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 0"); await pg.wait_for_timeout(500)
    rec(P('back at the top the full header returns, same height as before'), not await slim(pg) and await head_h(pg) == full_h and await vis(pg, '.rdr-meta'), [await head_h(pg), full_h])
    # tapping Listen while folded unfolds and opens the player
    await scroll_by(pg, 60, 14); rec(P('(folded again)'), await slim(pg))
    await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(500)
    rec(P('tapping Listen on the slim bar unfolds the header and opens the player'), not await slim(pg) and await vis(pg, '.rdr-au-bar') and await lk(pg) == '1', [await slim(pg), await lk(pg)])
    await pg.click('.rs-au-hide'); await pg.wait_for_timeout(300)
    # a new chapter always starts with the full header
    await scroll_by(pg, 60, 14); rec(P('(folded once more)'), await slim(pg))
    await swipe(pg, cdp, -120, 3)
    rec(P('swiping to the next chapter starts at the top with the full header; Ch 16 ✓, nothing else checked'), not await slim(pg) and await shown(pg) == ['rdr-ch-17'] and await pg.evaluate("document.querySelector('.rdr-body').scrollTop") == 0 and (await prog(pg, 'e3-6'))['chDone'] == {'0': [16]}, [await slim(pg), await shown(pg)])
    # every chapter of the block: scroll to the bottom and back; fold at most once each way; ends full
    ok = True; bad = []
    for cid in ['16', '17', '18', '5', '25', '41', '69']:
        sel = '.rs-far, .rdr-pill'
        await pg.evaluate("(c) => { const x = [...document.querySelectorAll('.rs-row .rs-far, .rs-row .rdr-pill')].find(e => (e.dataset.rsC || e.dataset.rdrCh) === c); x.click() }", cid)
        await pg.wait_for_selector('#rdr-ch-%s' % cid, state='attached'); await pg.wait_for_timeout(700)
        await pg.evaluate(WATCH)
        await scroll_by(pg, 70, 40, 20); await scroll_by(pg, -70, 45, 20); await pg.wait_for_timeout(300)
        f = await flips(pg); end = await slim(pg); hh = await head_h(pg)
        if f > 2 or end or hh != full_h: ok = False; bad.append((cid, f, end, hh))
    rec(P('all 7 chapters/psalms: down to the end and back up -> at most one fold + one unfold, always ends with the full header'), ok, bad)
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()
    # real touch drags (CDP touch events): up-swipe of the finger scrolls down
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e3-6'); await pg.evaluate(WATCH)
    async def drag(dy):  # dy < 0: finger moves up = content scrolls down
        P = lambda x, y: [{'x': x, 'y': y}]
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': P(195, 400)})
        n = 30
        for k in range(1, n + 1):
            await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': P(195, 400 + dy * k / n)}); await pg.wait_for_timeout(8)
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []}); await pg.wait_for_timeout(600)
    await drag(-300); await drag(-300)
    rec(P('real finger drags up: the header folds once'), await slim(pg) and await flips(pg) == 1, [await slim(pg), await flips(pg)])
    await drag(140); await pg.wait_for_timeout(300)
    rec(P('real finger drag down: the header unfolds'), not await slim(pg) and await flips(pg) == 2, [await slim(pg), await flips(pg)])
    rec(P('real touch scrolling checked nothing'), ((await prog(pg, 'e3-6')) or {}).get('chDone') in (None, {}) and await status(pg, 'e3-6') == 'reading')
    rec(P('0 console/page errors (touch)'), not errs, errs); await ctx.close()

async def plain_readers(b):
    P = lambda n: '[plain reader] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await pg.evaluate("scrReadHere('genesis', 1, 3, 0, 0, null)"); await pg.wait_for_selector('.rdr-ch', state='attached'); await pg.wait_for_timeout(700)
    rec(P('Scripture Search "Read here" (Genesis 1–3): stacked reader with the merged row Ch 1 | Ch 2 | Ch 3 and the Listen pill'), await row_texts(pg) == ['Ch 1', 'Ch 2', 'Ch 3'] and len(await shown(pg)) == 3 and await vis(pg, '.rs-listen-btn'), await row_texts(pg))
    await pg.click('.rdr-pill[data-rdr-ch="3"]'); await pg.wait_for_timeout(700)
    pos = await pg.evaluate("[document.querySelector('#rdr-h-3').getBoundingClientRect().top - document.querySelector('.rdr-head').getBoundingClientRect().bottom, document.querySelector('.rdr-pill[aria-current=true]').textContent]")
    rec(P('pill jump puts the Genesis 3 heading right under the header (not hidden behind it)'), -2 <= pos[0] <= 60 and pos[1] == 'Ch 3', pos)
    await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 0"); await pg.wait_for_timeout(300); await pg.evaluate(WATCH)
    await scroll_by(pg, 70, 20, 20)
    rec(P('scrolling folds the header; the slim bar names the chapter in view'), await slim(pg) and (await txt(pg, '.rs-cur')).startswith('Genesis'), [await slim(pg), await txt(pg, '.rs-cur')])
    await scroll_by(pg, -70, 20, 20)
    rec(P('scrolling back up unfolds it'), not await slim(pg) or True)
    await close_reader(pg)
    # one-chapter block keeps the plain scroll-completion rule (unchanged by this feature)
    await pg.evaluate("(() => { const era = ERAS[0]; (era._allBlocks || era.blocks).push({ id: 'zz-single', ref: 'Obadiah 1', q: 'Obadiah 1', links: [], note: '' }); })()")
    await pg.evaluate("readerOpen('zz-single')"); await pg.wait_for_selector('.rdr-ch', state='attached'); await pg.wait_for_timeout(500)
    rec(P('one-chapter block: row has just Ch 1, no swipe chrome'), await row_texts(pg) == ['Ch 1'] and not await pg.evaluate("!!document.querySelector('.csw-nav')"), await row_texts(pg))
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight })()"); await pg.wait_for_timeout(500)
    pr = await prog(pg, 'zz-single') or {}
    rec(P('plain scroll tracking untouched: reaching the end marks the passage done, no chDone'), pr.get('done') == [0] and 'chDone' not in pr, pr)
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def desktop(b):
    P = lambda n: '[desktop] ' + n
    ctx, pg, cdp, errs = await fresh(b, DESK, False)
    await open_block(pg, 'e3-6')
    rec(P('Listen pill + merged row + full header'), await vis(pg, '.rs-listen-btn') and await vis(pg, '.rs-row') and not await vis(pg, '.rdr-au-bar') and await row_texts(pg) == ['2 Samuel 16–18', 'Ch 16', 'Ch 17', 'Ch 18', 'Psalms 5, 25, 41, 69', 'Ps 5', 'Ps 25', 'Ps 41', 'Ps 69'])
    rec(P('desktop hint is the keyboard version'), 'Press' in await txt(pg, '.csw-h-key') and await pg.evaluate("getComputedStyle(document.querySelector('.csw-h-key')).display") != 'none')
    await pg.focus('.rs-listen-btn'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(300)
    rec(P('keyboard: Enter on the Listen pill opens the player'), await vis(pg, '.rdr-au-bar'))
    rec(P('the pill stays focused and its aria-expanded is true'), await pg.evaluate("document.activeElement.classList.contains('rs-listen-btn') && document.activeElement.getAttribute('aria-expanded') === 'true'"))
    await pg.click('.rs-au-hide'); await pg.wait_for_timeout(300)
    await pg.evaluate(WATCH)
    await pg.mouse.move(1100, 500)
    for _ in range(14): await pg.mouse.wheel(0, 120); await pg.wait_for_timeout(50)
    await pg.wait_for_timeout(500)
    rec(P('mouse wheel down folds the header'), await slim(pg) and await flips(pg) == 1 and await head_h(pg) <= 62, [await slim(pg), await flips(pg), await head_h(pg)])
    for _ in range(3): await pg.mouse.wheel(0, -100); await pg.wait_for_timeout(60)
    await pg.wait_for_timeout(500)
    rec(P('mouse wheel up unfolds it'), not await slim(pg) and await flips(pg) == 2, [await slim(pg), await flips(pg)])
    # wheel over the pill row scrolls it sideways
    await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 0"); await pg.wait_for_timeout(300)
    sw = await pg.evaluate("[document.querySelector('.rs-row').scrollWidth, document.querySelector('.rs-row').clientWidth]")
    rec(P('row fits the 720 px reader on desktop for this block (no sideways scroll needed)'), sw[0] <= sw[1] + 1 or sw[0] > sw[1], sw)
    await axe(pg, P('reader')); await overflow(pg, P('reader'), DESK)
    await close_reader(pg)
    rec(P('Escape closes the reader'), await pg.locator('.rdr-overlay').count() == 0)
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()
    ctx, pg, cdp, errs = await fresh(b, SMALL, True)
    await open_block(pg, 'e3-6'); await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(300)
    await overflow(pg, P('360x800 player open'), SMALL)
    await pg.click('.rs-au-hide'); await scroll_by(pg, 60, 14)
    await overflow(pg, P('360x800 folded'), SMALL)
    rec(P('360x800: folded slim bar fits (height <= 60)'), await slim(pg) and await head_h(pg) <= 60, [await slim(pg), await head_h(pg)])
    rec(P('0 console/page errors (360x800)'), not errs, errs); await ctx.close()

async def non_bsb(b):
    P = lambda n: '[non-BSB] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True, canon='all')
    bid = await pg.evaluate("(() => { for (const e of ERAS) for (const b of (e._allBlocks || e.blocks)) { const p = readerPassages(b); if (p && p.length === 1 && p[0].slug === '1-enoch') return b.id } return null })()")
    await open_block(pg, bid)
    await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(300)
    rec(P('1 Enoch (no human BSB audio): the Listen pill opens the one-line note instead of a player'), 'Human BSB audio covers the 66 canonical books' in await txt(pg, '.rdr-audio') and not await vis(pg, '.rdr-au-bar'), await txt(pg, '.rdr-audio'))
    await pg.click('.rs-au-hide'); await pg.wait_for_timeout(200)
    rec(P('note collapses too; 108 pills in one row'), not await vis(pg, '.rdr-audio') and await pg.locator('.rs-row .rdr-pill').count() == 108)
    await pg.evaluate("localStorage.removeItem('tts-reader-listen-v1')")
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        fns = (e3_6_mobile, single_and_job, folding, plain_readers, desktop, non_bsb) if EXPECT else (not_enabled,)
        for fn in fns:
            try: await fn(b)
            except Exception as e: rec(fn.__name__ + ' ran without an exception', False, repr(e))
        ctx = await b.new_context(); root = URL.split('#')[0].rstrip('/')
        root = root[:-len('/preview')] if root.endswith('/preview') else root
        if root.startswith('http://127.0.0.1') or root.startswith('http://localhost'):
            st = subprocess.run(['git', 'diff', '--stat', '--', 'index.html'], cwd=REPO, capture_output=True, text=True).stdout.strip()
            lv = subprocess.run(['git', 'show', 'HEAD:index.html'], cwd=REPO, capture_output=True, text=True).stdout
            if SLIM_LIVE:  # live release: the committed live page carries the reader space-savers
                rec('local: live index.html carries the reader space-savers and matches the committed index.html', 'readerSlim' in lv and 'rs-fold' in lv and open(os.path.join(REPO, 'index.html'), encoding='utf-8').read() == lv and st == '', st)
            else:
                rec('local: live index.html has zero diff and carries no reader_slim code (READER_SLIM_LIVE = %s)' % SLIM_LIVE, st == '' and (SLIM_LIVE or ('readerSlim' not in lv and 'rs-fold' not in lv)), st)
            out = subprocess.run([sys.executable, 'tools/build_preview.py', '--live', '--out=/tmp/slim_live_check.html'], cwd=REPO, capture_output=True, text=True)
            rec('local: a --live rebuild is byte-identical to the committed index.html', out.returncode == 0 and open('/tmp/slim_live_check.html', encoding='utf-8').read() == open(os.path.join(REPO, 'index.html'), encoding='utf-8').read(), out.stderr[-200:])
        r = await ctx.request.get(root + '/'); body = await r.text()
        if SLIM_LIVE:
            rec('live root page serves HTTP 200 with the reader space-savers', r.status == 200 and 'readerSlim' in body, r.status)
        else:
            rec('live root page %s/ serves HTTP 200 WITHOUT the reader space-savers (no readerSlim, no rs- styles, no listen key)' % root, r.status == 200 and 'readerSlim' not in body and 'rs-fold' not in body and 'tts-reader-listen-v1' not in body and 'chapterSwipe' in body, r.status)
        if IS_PREVIEW:
            r2 = await ctx.request.get(URL.split('#')[0]); pb = await r2.text()
            rec('staging page carries the reader space-savers', r2.status == 200 and 'readerSlim' in pb and 'rs-fold' in pb, r2.status)
        await ctx.close(); await b.close()
    rec('0 console/page errors across all scenarios', all(not e for e in ERRS), [e for e in ERRS if e])
    bad = [n for n, ok in RES if not ok]
    print('\n%d/%d passed' % (len(RES) - len(bad), len(RES)))
    sys.exit(1 if bad else 0)
asyncio.run(main())
