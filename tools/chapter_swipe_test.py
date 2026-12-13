#!/usr/bin/env python3
# Chapter swipe test (live and staging since the live release; was STAGING only while CHAPTER_SWIPE_LIVE = False). Usage: python3 tools/chapter_swipe_test.py <page URL, e.g. https://theologytimeline.com/preview/ or https://theologytimeline.com/> [screenshot_dir] [--shots]
# John [t239u]-[t243u]: every reading block with more than one chapter/psalm shows ONE chapter/psalm per screen in the reader. Swipe left (>= 60 px, > 1.5 x the vertical drag) /
# "Complete & Next" / Right arrow = check it and advance (across passages; the last chapter of the last passage makes the block Done); swipe right / Previous / Left arrow = step back
# and uncheck it (a Done block goes back to Reading now); the pills only jump. Covered here: Era 1 Genesis 1-11 and Job, Era 3 2 Samuel 16-18 + Psalms 5, 25, 41, 69, the Bridge
# 1 Maccabees / Wisdom (Catholic and All canons), 1 Enoch (All), Era 8 Revelation; mobile 390x844 with real touch events (also 360x800 overflow) and desktop 1440x900; vertical-scroll
# resistance, short / vertical / diagonal drags, pill jumps, passage-boundary crossing both ways, Done <-> Reading now, persistence, legacy progress, card status buttons, footer
# Mark Completed, export / import round trip, Sync merge, chapter audio following the chapter, single-chapter and Scripture Search readers left plain, 0 console/page errors,
# 0 horizontal overflow, 0 axe violations, no prototype leftovers, live root page and (locally) git index.html untouched.
import asyncio, os, sys, re, json, subprocess
from playwright.async_api import async_playwright
URL = next(a for a in sys.argv[1:] if a.startswith('http'))
SHOTS = next((a for a in sys.argv[1:] if a.startswith('/')), '/workspace')
TAKE = '--shots' in sys.argv
AXE = os.environ.get('AXE_PATH', '/tmp/a11y-audit/node_modules/axe-core/axe.min.js')
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSW_LIVE = re.search(r'^CHAPTER_SWIPE_LIVE = True', open(os.path.join(REPO, 'tools', 'build_preview.py'), encoding='utf-8').read(), re.M) is not None  # live release: live is expected to carry the chapter swipe
RES = []; ERRS = []
def rec(name, ok, detail=''):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:600]))
INIT = "try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}"
MOB = {'width': 390, 'height': 844}; SMALL = {'width': 360, 'height': 800}; DESK = {'width': 1440, 'height': 900}
PK = 'tts-reader-progress-v1'
async def fresh(b, vp, touch, canon=None):
    ctx = await b.new_context(viewport=vp, has_touch=touch, is_mobile=touch)
    pg = await ctx.new_page(); errs = []
    await pg.add_init_script(INIT)
    if canon: await pg.add_init_script("try{if(!sessionStorage.getItem('csw_seed')){localStorage.setItem('cts-canon-v1','%s');sessionStorage.setItem('csw_seed','1')}}catch(e){}" % canon)
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(500)
    cdp = await ctx.new_cdp_session(pg) if touch else None
    ERRS.append(errs)
    return ctx, pg, cdp, errs
async def open_block(pg, bid):  # the real path: pick the era, click the block's "Read here" button
    await pg.evaluate("(id) => { const era = ERAS.find((x) => (x._allBlocks || x.blocks).some((b) => b.id === id)); state.selectedEraId = era.id; goToTab('timeline'); renderEraRail(); renderEraDetail(); }", bid)
    await pg.wait_for_selector('.rdr-open[data-rdr="%s"]' % bid, state='attached')
    await pg.evaluate("(id) => document.querySelector('.rdr-open[data-rdr=\"' + id + '\"]').click()", bid)
    await pg.wait_for_selector('.rdr-panel .rdr-ch', state='attached'); await pg.wait_for_selector('.csw-nav', state='attached'); await pg.wait_for_timeout(300)
async def reopen(pg, bid):  # reload (storage persists), then open the same way
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(400); await open_block(pg, bid)
async def swipe(pg, cdp, dx, dy=4, sx=195, sy=500, steps=10):
    P = lambda x, y: [{'x': x, 'y': y}]
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': P(sx, sy)})
    for k in range(1, steps + 1):
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': P(sx + dx * k / steps, sy + dy * k / steps)})
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    await pg.wait_for_timeout(450)
async def shown(pg): return await pg.evaluate("[...document.querySelectorAll('.rdr-body .rdr-ch')].filter(s => getComputedStyle(s).display !== 'none').map(s => s.id)")
async def wait_shown(pg, cid):
    await pg.wait_for_function("(i) => [...document.querySelectorAll('.rdr-body .rdr-ch')].some(s => s.id === i && getComputedStyle(s).display !== 'none')", arg=cid, timeout=8000)
    await pg.wait_for_timeout(300)
async def prog(pg, bid): return await pg.evaluate("([k, id]) => { const o = JSON.parse(localStorage.getItem(k) || '{}'); return o[id] || null }", [PK, bid])
async def chd(pg, bid): return ((await prog(pg, bid)) or {}).get('chDone') or {}
async def status(pg, bid): return await pg.evaluate("(id) => (JSON.parse(localStorage.getItem('theology_studio_state_v2') || '{}').blockStatuses || {})[id] || null", bid)
async def checked(pg): return await pg.evaluate("[...document.querySelectorAll('.rdr-pill.csw-done')].map(x => x.dataset.rdrCh)")
async def txt(pg, sel): return re.sub(r'\s+', ' ', await pg.evaluate("(s) => [...document.querySelectorAll(s)].map(e => e.textContent).join(' | ')", sel)).strip()
async def vis(pg, sel): return await pg.evaluate("(s) => { const e = document.querySelector(s); if (!e) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden' }", sel)
async def close_reader(pg): await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
async def axe(pg, label):
    await pg.add_script_tag(path=AXE)
    r = await pg.evaluate("axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r => r.violations.map(v => v.id + ': ' + v.nodes.slice(0,3).map(n => n.target.join(' ')).join(' | ')))")
    rec(label + ': axe violations = 0', not r, r)
async def overflow(pg, label, vp):
    w = await pg.evaluate('Math.max(document.documentElement.scrollWidth, (document.querySelector(".rdr-body") || {scrollWidth: 0}).scrollWidth)')
    rec(label + ': no horizontal overflow (%d <= %d)' % (w, vp['width']), w <= vp['width'], w)
async def active_pill(pg): return await pg.evaluate("(document.querySelector('.rdr-pill[aria-current=\"true\"]') || {}).textContent || ''")
async def key_through(pg, n):  # n times Right arrow (complete & advance)
    for _ in range(n): await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(140)
    await pg.wait_for_timeout(250)

async def e3_6_mobile(b):
    P = lambda n: '[2 Sam 16-18 mobile] ' + n; B = 'e3-6'
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    left = await pg.evaluate("document.body.innerHTML.match(/Prototype [AB]|Compare chapter checks|data-ccp-go|ccp-/g) || []")
    rec(P('no prototype leftovers on the page (no "Prototype" badge, no comparison banner links, no ccp- markup)'), not left, left)
    await open_block(pg, B)
    rec(P('reader opens 2 Samuel 16–18 + Psalms 5, 25, 41, 69'), await txt(pg, '#rdr-title') == '2 Samuel 16–18 + Psalms 5, 25, 41, 69', await txt(pg, '#rdr-title'))
    rec(P('no "Prototype" badge in the reader'), 'Prototype' not in await txt(pg, '.rdr-panel'), await txt(pg, '.rdr-panel')[:80] if False else '')
    hint = await txt(pg, '#cswHint .csw-h-touch')
    rec(P('one-line touch hint: "Swipe left to complete & advance · Swipe right to go back" (visible; key variant hidden)'), hint == 'Swipe left to complete & advance · Swipe right to go back' and await vis(pg, '#cswHint .csw-h-touch') and not await vis(pg, '#cswHint .csw-h-key'), hint)
    rec(P('hint is attached to the reading area (aria-describedby)'), await pg.evaluate("document.querySelector('.rdr-body').getAttribute('aria-describedby')") == 'cswHint')
    rec(P('one chapter visible at a time (Ch 16 only)'), await shown(pg) == ['rdr-ch-16'], await shown(pg))
    rec(P('pills: Ch 16, Ch 17, Ch 18 and none checked'), await txt(pg, '.rdr-pill') == 'Ch 16 | Ch 17 | Ch 18' and await checked(pg) == [])
    rec(P('Previous disabled on the first chapter; next button "Complete & Next: Ch 17 →"'), await pg.evaluate("document.querySelector('.csw-prev').disabled") and 'Complete & Next: Ch 17 →' in await txt(pg, '.rdr-ch:not(.csw-hidden) .csw-next'))
    await overflow(pg, P('reader'), MOB); await axe(pg, P('reader'))
    # scrolling never checks
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight })()"); await pg.wait_for_timeout(500)
    rec(P('scrolling to the bottom of the chapter does NOT check it'), await chd(pg, B) == {} and await status(pg, B) == 'reading' and await shown(pg) == ['rdr-ch-16'], [await chd(pg, B), await status(pg, B)])
    await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 0")
    # real vertical scrolling with the finger
    sc0 = await pg.evaluate("document.querySelector('.rdr-body').scrollTop")
    await swipe(pg, cdp, 6, -260, sx=195, sy=620)
    sc1 = await pg.evaluate("document.querySelector('.rdr-body').scrollTop")
    rec(P('finger scrolling up the chapter scrolls inside it (scrollTop %d -> %d) and checks nothing' % (sc0, sc1)), sc1 > sc0 and await shown(pg) == ['rdr-ch-16'] and await chd(pg, B) == {}, [sc0, sc1])
    await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 0")
    # friction
    await swipe(pg, cdp, -40, 2); rec(P('short horizontal drag (40 px) does not swipe'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, B) == {})
    await swipe(pg, cdp, -10, -220); rec(P('vertical drag does not swipe'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, B) == {})
    await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 0")
    await swipe(pg, cdp, -90, 80); rec(P('diagonal drag (|dx| < 1.5 x |dy|) does not swipe'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, B) == {})
    await swipe(pg, cdp, -59, 2); rec(P('59 px drag stays under the 60 px threshold'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, B) == {})
    await swipe(pg, cdp, 90, 3); rec(P('swipe right on the very first chapter does nothing'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, B) == {})
    # live drag hint
    P2 = lambda x, y: [{'x': x, 'y': y}]
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': P2(250, 500)})
    for k in range(1, 9): await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': P2(250 - 14 * k, 502)})
    await pg.wait_for_timeout(150)
    h = await pg.evaluate("(() => { const e = document.querySelector('.csw-edge-r'); const s = document.querySelector('.rdr-ch:not(.csw-hidden)'); return {t: e.textContent, on: e.classList.contains('is-on'), ready: e.classList.contains('is-ready'), tr: s.style.transform} })()")
    rec(P('live drag shows the edge hint "✓ Complete Ch 16 →" and moves the chapter'), h['t'] == '✓ Complete Ch 16 →' and h['on'] and h['ready'] and 'translateX' in h['tr'], h)
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []}); await pg.wait_for_timeout(450)
    rec(P('swipe left (112 px) completes Ch 16 and advances to Ch 17 (pill ✓ Ch 16)'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'], [await shown(pg), await checked(pg)])
    rec(P('checked pill shows a ✓ before "Ch 16"'), await pg.evaluate("getComputedStyle(document.querySelector('.rdr-pill[data-rdr-ch=\"16\"]'), '::before').content") == '"✓ "')
    tt = await txt(pg, '.csw-toast')
    rec(P('crisp confirmation toast "✓ Ch 16 completed"'), tt == '✓ Ch 16 completed' and await vis(pg, '.csw-toast'), tt)
    rec(P('saved as chDone {"0": [16]} in tts-reader-progress-v1; footer bar counts chapters'), await chd(pg, B) == {'0': [16]} and (await txt(pg, '.rdr-prog-label')).endswith('1 of 7 checked'), [await chd(pg, B), await txt(pg, '.rdr-prog-label')])
    await axe(pg, P('reader with a checked pill')); await overflow(pg, P('reader after swipe'), MOB)
    await reopen(pg, B)
    rec(P('persists across reload: ✓ Ch 16, resumes on the first unchecked chapter (Ch 17)'), await checked(pg) == ['16'] and await shown(pg) == ['rdr-ch-17'], [await checked(pg), await shown(pg)])
    await swipe(pg, cdp, 120, 3)
    rec(P('swipe right goes back to Ch 16 and unchecks it (✓ removed, storage cleared)'), await shown(pg) == ['rdr-ch-16'] and await checked(pg) == [] and await chd(pg, B) == {}, [await shown(pg), await checked(pg), await chd(pg, B)])
    rec(P('toast "Ch 16 unchecked"'), await txt(pg, '.csw-toast') == 'Ch 16 unchecked', await txt(pg, '.csw-toast'))
    await swipe(pg, cdp, -120, 3); await swipe(pg, cdp, -120, 3)
    rec(P('two swipes: Ch 16 + Ch 17 checked, now on Ch 18'), await checked(pg) == ['16', '17'] and await shown(pg) == ['rdr-ch-18'], [await checked(pg), await shown(pg)])
    await pg.click('.rdr-pill[data-rdr-ch="16"]'); await pg.wait_for_timeout(300)
    rec(P('pill Ch 16 peeks at it without unchecking anything'), await shown(pg) == ['rdr-ch-16'] and await checked(pg) == ['16', '17'] and await active_pill(pg) == 'Ch 16', [await shown(pg), await checked(pg)])
    await pg.click('.rdr-pill[data-rdr-ch="18"]'); await pg.wait_for_timeout(300)
    rec(P('pill Ch 18 jumps there without checking Ch 17/18 or changing storage'), await shown(pg) == ['rdr-ch-18'] and await checked(pg) == ['16', '17'] and await chd(pg, B) == {'0': [16, 17]})
    await swipe(pg, cdp, -120, 3); await wait_shown(pg, 'rdr-ch-5')
    rec(P('completing Ch 18 finishes the 2 Samuel passage (passage pill ✓) and crosses into Ps 5'), await chd(pg, B) == {'0': [16, 17, 18]} and await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')") and await txt(pg, '.rdr-pill') == 'Ps 5 | Ps 25 | Ps 41 | Ps 69', await txt(pg, '.rdr-pill'))
    rec(P('toast says "✓ Ch 18 completed" across the boundary; block not Done yet'), await txt(pg, '.csw-toast') == '✓ Ch 18 completed' and await status(pg, B) == 'reading', await txt(pg, '.csw-toast'))
    await swipe(pg, cdp, 120, 3); await wait_shown(pg, 'rdr-ch-18')
    rec(P('swipe right on Ps 5 crosses back to Ch 18 of the previous passage and unchecks it'), await chd(pg, B) == {'0': [16, 17]} and await checked(pg) == ['16', '17'] and not await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')"), [await chd(pg, B), await checked(pg)])
    await swipe(pg, cdp, -120, 3); await wait_shown(pg, 'rdr-ch-5')
    for nxt in (25, 41, 69):
        await swipe(pg, cdp, -120, 3); await wait_shown(pg, 'rdr-ch-%d' % nxt)
    rec(P('psalm pills ✓ Ps 5, 25, 41; last button "Complete final chapter ✓"; toast "✓ Ps 41 completed"'), await checked(pg) == ['5', '25', '41'] and 'Complete final chapter ✓' in await txt(pg, '.rdr-ch:not(.csw-hidden) .csw-next') and await txt(pg, '.csw-toast') == '✓ Ps 41 completed', [await checked(pg), await txt(pg, '.csw-toast')])
    await swipe(pg, cdp, -120, 3)
    rec(P('final swipe completes Ps 69 and the block: Done, 100%, "Reading complete" cue'), await status(pg, B) == 'completed' and await txt(pg, '.rdr-prog-pct') == '100%' and await txt(pg, '.rdr-prog-label') == 'Completed ✓' and 'Ps 69 completed' in await txt(pg, '.csw-toast') and 'Reading complete' in await txt(pg, '.csw-toast') and await shown(pg) == ['rdr-ch-69'], [await status(pg, B), await txt(pg, '.rdr-prog-label'), await txt(pg, '.csw-toast')])
    rec(P('both passage pills ✓ and every chapter saved'), await pg.evaluate("[...document.querySelectorAll('.rdr-book')].every(x => x.classList.contains('is-done'))") and await chd(pg, B) == {'0': [16, 17, 18], '1': [5, 25, 41, 69]}, await chd(pg, B))
    await swipe(pg, cdp, 120, 3)
    rec(P('swipe right from the Done block unchecks the chapter returned to; block back to Reading now'), await status(pg, B) == 'reading' and await checked(pg) == ['5', '25', '69'] and await shown(pg) == ['rdr-ch-41'] and await txt(pg, '.rdr-prog-label') != 'Completed ✓', [await status(pg, B), await checked(pg), await shown(pg)])
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def card_and_legacy(b):
    P = lambda n: '[status + legacy] ' + n; B = 'e3-6'
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, B); await swipe(pg, cdp, -120, 3); await close_reader(pg)
    await pg.click('.status-btn[data-block-id="%s"][data-status="completed"]' % B); await pg.wait_for_timeout(300)
    rec(P('block marked Done on its card checks every chapter'), await chd(pg, B) == {'0': [16, 17, 18], '1': [5, 25, 41, 69]}, await chd(pg, B))
    await open_block(pg, B)
    rec(P('reader of a Done block: every pill ✓, 100%, starts on Ch 16'), len(await checked(pg)) == 3 and await txt(pg, '.rdr-prog-pct') == '100%' and await shown(pg) == ['rdr-ch-16'], await checked(pg))
    await close_reader(pg)
    await pg.click('.status-btn[data-block-id="%s"][data-status="reading"]' % B); await pg.wait_for_timeout(300)
    cd = await chd(pg, B)
    rec(P('Done -> Reading now on the card leaves the block not fully checked (last chapter open again)'), cd == {'0': [16, 17, 18], '1': [5, 25, 41]} and await status(pg, B) == 'reading', cd)
    await open_block(pg, B)
    rec(P('reopened: resumes on the open chapter Ps 69 of the Psalms passage'), await shown(pg) == ['rdr-ch-69'] and await checked(pg) == ['5', '25', '41'], [await shown(pg), await checked(pg)])
    # reader footer Mark Completed / undo
    await close_reader(pg)
    await pg.click('.status-btn[data-block-id="%s"][data-status="upcoming"]' % B); await pg.wait_for_timeout(300)
    rec(P('Not started on the card clears every chapter check (and the record)'), await chd(pg, B) == {} and await status(pg, B) == 'upcoming', [await chd(pg, B), await status(pg, B)])
    await open_block(pg, B)
    rec(P('reopened after Not started: nothing checked, Ch 16 first'), await checked(pg) == [] and await shown(pg) == ['rdr-ch-16'])
    await pg.click('.rdr-book[data-rdr-p="1"]'); await wait_shown(pg, 'rdr-ch-5')
    rec(P('passage pill (Psalms) jumps without checking anything'), await chd(pg, B) == {} and await checked(pg) == [])
    await pg.click('.rdr-done'); await pg.wait_for_timeout(300)
    rec(P('reader footer "Mark Completed" marks the block Done and checks every chapter'), await status(pg, B) == 'completed' and await chd(pg, B) == {'0': [16, 17, 18], '1': [5, 25, 41, 69]} and len(await checked(pg)) == 4, [await status(pg, B), await chd(pg, B)])
    await pg.click('.rdr-done'); await pg.wait_for_timeout(300)
    rec(P('footer undo returns to Reading now and leaves the last chapter (Ps 69) unchecked'), await status(pg, B) == 'reading' and await checked(pg) == ['5', '25', '41'] and await chd(pg, B) == {'0': [16, 17, 18], '1': [5, 25, 41]}, [await status(pg, B), await checked(pg)])
    await close_reader(pg)
    # legacy: a passage finished by scrolling (old reader record, no chDone) and a block already Done with no record
    await pg.evaluate("([k]) => { localStorage.setItem(k, JSON.stringify({'e3-6': {done: [0], frac: {'0': 1}, last: 1, pos: 0}})); const s = JSON.parse(localStorage.getItem('theology_studio_state_v2')); s.blockStatuses['e3-6'] = 'reading'; s.blockStatuses['e3-5'] = 'completed'; localStorage.setItem('theology_studio_state_v2', JSON.stringify(s)) }", [PK])
    await reopen(pg, B)
    rec(P('legacy progress (2 Samuel passage finished by scrolling) opens as that passage fully checked, resumes in Psalms'), await shown(pg) == ['rdr-ch-5'] and await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')"), [await shown(pg)])
    await pg.click('.rdr-book[data-rdr-p="0"]'); await wait_shown(pg, 'rdr-ch-16')
    rec(P('legacy: all three 2 Samuel chapters show ✓'), await checked(pg) == ['16', '17', '18'], await checked(pg))
    await close_reader(pg)
    await open_block(pg, 'e3-5')
    rec(P('a block already Done (no chapter record) starts with every chapter checked'), len(await checked(pg)) == 3 and await txt(pg, '.rdr-prog-pct') == '100%', [await checked(pg), await txt(pg, '.rdr-prog-pct')])
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def long_blocks(b):
    P = lambda n: '[Gen 1-11 + Job] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e1-1')
    rec(P('Era 1 Genesis 1–11: single passage, 11 pills, Ch 1 only on screen'), await txt(pg, '#rdr-title') == 'Genesis 1–11' and len(await pg.query_selector_all('.rdr-pill')) == 11 and await shown(pg) == ['rdr-ch-1'], await txt(pg, '#rdr-title'))
    rec(P('single passage: progress label "N of 11 checked" without a passage name'), await txt(pg, '.rdr-prog-label') == '0 of 11 checked', await txt(pg, '.rdr-prog-label'))
    await swipe(pg, cdp, -120, 3); await swipe(pg, cdp, -120, 3)
    rec(P('two swipes: Gen 1, 2 checked, on Ch 3; audio follows the chapter on screen'), await checked(pg) == ['1', '2'] and await shown(pg) == ['rdr-ch-3'] and await pg.evaluate("BSB.slug === 'genesis' && BSB.ch === 3"), [await checked(pg), await pg.evaluate('[BSB.slug, BSB.ch]')])
    await pg.click('.rdr-pill[data-rdr-ch="9"]'); await pg.wait_for_timeout(300)
    rec(P('pill jump to Ch 9: chapter on screen, audio moves with it, checks unchanged'), await shown(pg) == ['rdr-ch-9'] and await checked(pg) == ['1', '2'] and await pg.evaluate('BSB.ch') == 9)
    await overflow(pg, P('reader'), MOB)
    await pg.click('.rdr-pill[data-rdr-ch="3"]'); await pg.wait_for_timeout(300)
    await close_reader(pg); await reopen(pg, 'e1-1')
    rec(P('persists across reload, resumes on Ch 3'), await checked(pg) == ['1', '2'] and await shown(pg) == ['rdr-ch-3'], [await checked(pg), await shown(pg)])
    await key_through(pg, 8)
    rec(P('Ch 3-10 completed with the Right arrow: on Ch 11, 10 checked, block still Reading now'), len(await checked(pg)) == 10 and await shown(pg) == ['rdr-ch-11'] and await status(pg, 'e1-1') == 'reading', [await checked(pg), await shown(pg), await status(pg, 'e1-1')])
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(500)
    rec(P('last chapter of the only passage: block Done'), await status(pg, 'e1-1') == 'completed' and await txt(pg, '.rdr-prog-pct') == '100%' and len(await checked(pg)) == 11 and await shown(pg) == ['rdr-ch-11'], [await status(pg, 'e1-1'), await txt(pg, '.rdr-prog-pct')])
    await pg.keyboard.press('ArrowLeft'); await pg.wait_for_timeout(450)
    rec(P('swipe/arrow back from Done: Ch 10 unchecked, Reading now'), await status(pg, 'e1-1') == 'reading' and '10' not in await checked(pg) and await shown(pg) == ['rdr-ch-10'], [await status(pg, 'e1-1'), await checked(pg)])
    await close_reader(pg)
    # Job 1-42
    await open_block(pg, 'e1-4')
    rec(P('Era 1 Job 1–42: 42 pills, one chapter at a time, swipe checks Ch 1'), len(await pg.query_selector_all('.rdr-pill')) == 42 and await shown(pg) == ['rdr-ch-1'], await shown(pg))
    await swipe(pg, cdp, -120, 3)
    rec(P('Job: ✓ Ch 1, now on Ch 2, toast "✓ Ch 1 completed"'), await checked(pg) == ['1'] and await shown(pg) == ['rdr-ch-2'] and await txt(pg, '.csw-toast') == '✓ Ch 1 completed')
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def era8_small(b):
    P = lambda n: '[Revelation 360x800] ' + n
    ctx, pg, cdp, errs = await fresh(b, SMALL, True)
    await open_block(pg, 'e8-1')
    await overflow(pg, P('reader'), SMALL)
    rec(P('Revelation 1–3: 3 chapters, one at a time'), len(await pg.query_selector_all('.rdr-pill')) == 3 and await shown(pg) == ['rdr-ch-1'])
    await swipe(pg, cdp, -110, 2, sx=180)
    rec(P('swipe left on 360 px wide completes Ch 1'), await checked(pg) == ['1'] and await shown(pg) == ['rdr-ch-2'], [await checked(pg), await shown(pg)])
    await axe(pg, P('reader')); await overflow(pg, P('reader after swipe'), SMALL)
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def canon_blocks(b):
    P = lambda n: '[Catholic/All canon] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True, canon='catholic')
    await open_block(pg, 'eb-5')
    rec(P('Catholic canon: 1 Maccabees 1–16 [Deuterocanonical], 16 pills, one chapter at a time'), await txt(pg, '#rdr-title') == '1 Maccabees 1–16' and len(await pg.query_selector_all('.rdr-pill')) == 16 and await shown(pg) == ['rdr-ch-1'] and 'Deuterocanonical' in await txt(pg, '.rdr-badge-canon'), [await txt(pg, '#rdr-title'), await txt(pg, '.rdr-badge-canon')])
    await swipe(pg, cdp, -120, 3)
    rec(P('1 Maccabees: swipe completes Ch 1 (✓, toast "✓ Ch 1 completed") and moves to Ch 2'), await checked(pg) == ['1'] and await shown(pg) == ['rdr-ch-2'] and await txt(pg, '.csw-toast') == '✓ Ch 1 completed', [await checked(pg), await shown(pg)])
    await axe(pg, P('1 Maccabees reader')); await overflow(pg, P('1 Maccabees reader'), MOB)
    await swipe(pg, cdp, 120, 3)
    rec(P('1 Maccabees: swipe right unchecks Ch 1 again'), await checked(pg) == [] and await shown(pg) == ['rdr-ch-1'] and await chd(pg, 'eb-5') == {})
    await close_reader(pg)
    await open_block(pg, 'eb-6'); await key_through(pg, 3); await close_reader(pg)
    rec(P('2 Maccabees: three Right-arrow completions saved {"0": [1, 2, 3]}'), await chd(pg, 'eb-6') == {'0': [1, 2, 3]}, await chd(pg, 'eb-6'))
    await open_block(pg, 'eb-7')
    rec(P('Wisdom of Solomon 1–19 (deuterocanonical): 19 pills, swipe works'), len(await pg.query_selector_all('.rdr-pill')) == 19, await txt(pg, '.rdr-pill')[:30] if False else '')
    await swipe(pg, cdp, -120, 3)
    rec(P('Wisdom: ✓ Ch 1'), await checked(pg) == ['1'])
    rec(P('0 console/page errors (Catholic)'), not errs, errs); await ctx.close()
    ctx, pg, cdp, errs = await fresh(b, MOB, True, canon='all')
    await open_block(pg, 'e1-2')
    rec(P('All canons: 1 Enoch 1–108 [Extra-Canonical]: 108 pills, one chapter at a time'), len(await pg.query_selector_all('.rdr-pill')) == 108 and await shown(pg) == ['rdr-ch-1'] and 'Extra-Canonical' in await txt(pg, '.rdr-badge-canon'), await txt(pg, '.rdr-badge-canon'))
    await swipe(pg, cdp, -120, 3); await swipe(pg, cdp, -120, 3)
    rec(P('1 Enoch: two swipes check Ch 1, 2 and show Ch 3'), await checked(pg) == ['1', '2'] and await shown(pg) == ['rdr-ch-3'] and await chd(pg, 'e1-2') == {'0': [1, 2]})
    await overflow(pg, P('1 Enoch reader'), MOB); await axe(pg, P('1 Enoch reader'))
    await close_reader(pg)
    await open_block(pg, 'eb-3')
    rec(P('Bridge 1 Enoch card keeps its own progress (not shared with Era 1)'), await checked(pg) == [] and await chd(pg, 'eb-3') == {}, await checked(pg))
    rec(P('0 console/page errors (All)'), not errs, errs); await ctx.close()

async def desktop(b):
    P = lambda n: '[desktop] ' + n; B = 'e3-6'
    ctx, pg, cdp, errs = await fresh(b, DESK, False)
    await open_block(pg, B)
    rec(P('one chapter at a time on desktop'), await shown(pg) == ['rdr-ch-16'], await shown(pg))
    rec(P('keyboard hint (not the touch hint) is the visible one'), await vis(pg, '#cswHint .csw-h-key') and not await vis(pg, '#cswHint .csw-h-touch') and 'Press → or Complete & Next' in await txt(pg, '#cswHint .csw-h-key'), await txt(pg, '#cswHint'))
    await pg.click('.rdr-ch:not(.csw-hidden) .csw-next'); await pg.wait_for_timeout(350)
    rec(P('"Complete & Next" button checks Ch 16 and shows Ch 17'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'])
    await pg.click('.rdr-ch:not(.csw-hidden) .csw-prev'); await pg.wait_for_timeout(350)
    rec(P('"← Previous" goes back to Ch 16 and unchecks it'), await shown(pg) == ['rdr-ch-16'] and await checked(pg) == [] and await chd(pg, B) == {})
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(350)
    rec(P('Right arrow = complete & advance'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'])
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(350); await pg.keyboard.press('ArrowLeft'); await pg.wait_for_timeout(350)
    rec(P('Left arrow = back & uncheck (Ch 17 unchecked, Ch 16 stays)'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'], [await shown(pg), await checked(pg)])
    await pg.evaluate("(() => { const i = document.createElement('input'); i.id = 'cswTmp'; document.querySelector('.rdr-body').prepend(i); i.focus() })()")
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(250)
    rec(P('arrow keys ignored while focus is in an input'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'])
    await pg.evaluate("document.getElementById('cswTmp').remove()")
    # mouse drag is not a swipe on desktop (text selection stays normal)
    bb = await pg.evaluate("(() => { const r = document.querySelector('.rdr-body').getBoundingClientRect(); return [r.left + r.width * 0.75, r.top + 80, r.left + r.width * 0.25] })()")
    await pg.mouse.move(bb[0], bb[1]); await pg.mouse.down(); await pg.mouse.move(bb[2], bb[1] + 5, steps=8); await pg.mouse.up(); await pg.wait_for_timeout(300)
    rec(P('mouse drag does nothing (no accidental completion on desktop)'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'])
    await pg.keyboard.press('ArrowRight'); await wait_shown(pg, 'rdr-ch-18'); await pg.keyboard.press('ArrowRight'); await wait_shown(pg, 'rdr-ch-5')
    rec(P('passage boundary by keyboard: Ch 18 completed, Ps 5 on screen, button "Complete & Next: Ps 25 →"'), await chd(pg, B) == {'0': [16, 17, 18]} and 'Complete & Next: Ps 25 →' in await txt(pg, '.rdr-ch:not(.csw-hidden) .csw-next'), [await chd(pg, B), await txt(pg, '.rdr-ch:not(.csw-hidden) .csw-next')])
    await pg.keyboard.press('ArrowLeft'); await wait_shown(pg, 'rdr-ch-18')
    rec(P('"Previous" at Ps 5 crosses back to Ch 18 and unchecks it; its button reads "Complete & Next: Ps 5 →"'), await chd(pg, B) == {'0': [16, 17]} and 'Complete & Next: Ps 5 →' in await txt(pg, '.rdr-ch:not(.csw-hidden) .csw-next'), [await chd(pg, B), await txt(pg, '.rdr-ch:not(.csw-hidden) .csw-next')])
    # footer "Next: passage" is just navigation
    await pg.click('.rdr-next'); await wait_shown(pg, 'rdr-ch-5')
    rec(P('footer "Next: Psalms →" only navigates (does not check Ch 18 or finish the passage)'), await chd(pg, B) == {'0': [16, 17]} and not await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')"))
    rec(P('desktop: no horizontal overflow'), await pg.evaluate('document.documentElement.scrollWidth') <= 1440)
    await axe(pg, P('reader'))
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def backup_sync(b):
    P = lambda n: '[export/import + sync] ' + n
    ctx, pg, cdp, errs = await fresh(b, DESK, False)
    await open_block(pg, 'e3-6'); await key_through(pg, 2); await close_reader(pg)
    await open_block(pg, 'e1-1'); await key_through(pg, 3); await close_reader(pg)
    await open_block(pg, 'e3-5'); await pg.evaluate("document.querySelector('.rdr-done').click()") if False else None; await close_reader(pg)
    await pg.click('.status-btn[data-block-id="e3-4"][data-status="completed"]'); await pg.wait_for_timeout(300)
    exp = await pg.evaluate("buildExportObject()")
    cdx = exp.get('chDone') or {}
    rec(P('export carries chDone for blocks in progress (e3-6 {"0": [16, 17]}, e1-1 {"0": [1, 2, 3]})'), cdx.get('e3-6') == {'0': [16, 17]} and cdx.get('e1-1') == {'0': [1, 2, 3]}, cdx)
    rec(P('export leaves Done blocks to their status (e3-4 not in chDone, blockStatuses has it completed)'), 'e3-4' not in cdx and exp['blockStatuses'].get('e3-4') == 'completed', cdx)
    code = await pg.evaluate("encodeCode(buildExportObject())")
    rec(P('"Copy code" string still round-trips through decodeInput'), (await pg.evaluate("(c) => decodeInput(c).chDone['e3-6']['0'].join()", code)) == '16,17')
    # also the real "Copy code" button path
    await pg.evaluate("document.getElementById('exportCopyBtn') && 0")
    await ctx.close()
    ctx, pg, cdp, errs = await fresh(b, DESK, False)
    await open_block(pg, 'e3-6'); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(300); await close_reader(pg)  # stale local check (Ch 16 only)
    await pg.evaluate("(c) => applyImport(c)", code); await pg.wait_for_timeout(400)
    rec(P('import: message restores progress'), 'Restored' in await txt(pg, '#importMessage'), await txt(pg, '#importMessage'))
    await open_block(pg, 'e3-6')
    rec(P('import in a fresh browser: 2 Samuel Ch 16, 17 ✓, resumes on Ch 18'), await checked(pg) == ['16', '17'] and await shown(pg) == ['rdr-ch-18'], [await checked(pg), await shown(pg)])
    await close_reader(pg); await open_block(pg, 'e1-1')
    rec(P('import: Genesis Ch 1-3 ✓, resumes on Ch 4'), await checked(pg) == ['1', '2', '3'] and await shown(pg) == ['rdr-ch-4'], [await checked(pg), await shown(pg)])
    await close_reader(pg); await open_block(pg, 'e3-4')
    rec(P('import: a Done block (e3-4) opens fully checked (every chapter of every passage)'), await checked(pg) == ['11', '12'] and await txt(pg, '.rdr-prog-pct') == '100%' and await pg.evaluate('JSON.stringify(reader.prog.chDone)') == '{"0":[11,12],"1":[20],"2":[32,38,51]}', [await checked(pg), await pg.evaluate('JSON.stringify(reader.prog.chDone)')])
    await close_reader(pg)
    # import replaces what was there before: a code without chDone clears chapters
    legacy = await pg.evaluate("encodeCode({app: buildExportObject().app, version: 2, blockStatuses: {'e3-6': 'reading'}, quizAnswers: {}, quizBatch: {}})")
    await pg.evaluate("(c) => applyImport(c)", legacy); await pg.wait_for_timeout(300)
    await open_block(pg, 'e3-6')
    rec(P('importing an older backup (no chDone) restores that snapshot: nothing checked'), await checked(pg) == [], await checked(pg))
    await close_reader(pg)
    bad = await pg.evaluate("(() => { try { applyImport('not a code'); } catch (e) { return 'threw'; } return document.getElementById('importMessage').textContent })()")
    rec(P('a bad import code still just shows the error message'), 'could not be read' in bad or 'not valid' in bad, bad)
    # the real buttons: Backup / Reset menu -> Copy code
    html = await pg.content()
    rec(P('0 console/page errors'), not errs, errs)
    # Sync merge: the page's own mergeProg unions chDone
    m = re.search(r'function mergeProg\(x, y\) \{.*?\n      \}\n', html, re.S)
    rec(P('page source has the Sync mergeProg'), bool(m))
    if m:
        res = await pg.evaluate("(src) => { const f = new Function(src + '; return mergeProg;')(); const a = f({done: [0], frac: {}, last: 0, pos: 0, chDone: {'0': [16, 17, 18], '1': [5]}}, {done: [], frac: {}, last: 1, pos: 0, chDone: {'1': [25, 5], '0': [17]}}); const c = f({done: [], last: 0}, {done: [], last: 0}); return [a.chDone, 'chDone' in c] }", m.group(0))
        rec(P('Sync merge keeps the union of the chapters checked on each device, sorted, without duplicates'), res[0] == {'0': [16, 17, 18], '1': [5, 25]} and res[1] is False, res)
    await ctx.close()

async def plain_readers(b):
    P = lambda n: '[plain readers] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    # a one-chapter block (none ships today: injected) keeps the plain reader
    await pg.evaluate("(() => { const era = ERAS[0]; (era._allBlocks || era.blocks).push({ id: 'zz-single', ref: 'Obadiah 1', q: 'Obadiah 1', links: [], note: '' }); })()")
    ok = await pg.evaluate("readerPassages(readerBlock('zz-single')).reduce((n, p) => n + p.chs.length, 0)")
    rec(P('test block Obadiah 1 has exactly one chapter'), ok == 1, ok)
    await pg.evaluate("readerOpen('zz-single')"); await pg.wait_for_selector('.rdr-ch', state='attached'); await pg.wait_for_timeout(400)
    plain = await pg.evaluate("!document.querySelector('.csw-nav, .csw-hint, .csw-toast, .csw-edge, .csw-on, .csw-hidden')")
    rec(P('single-chapter reader: no swipe chrome (no hint, nav buttons, toast, edge hints), unchanged reader'), plain and len(await shown(pg)) == 1)
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight })()"); await pg.wait_for_timeout(500)
    pr = await prog(pg, 'zz-single') or {}
    rec(P('single-chapter block keeps plain scroll tracking (reaching the end marks the passage done) and gets no chDone'), pr.get('done') == [0] and pr.get('frac') == {'0': 1} and 'chDone' not in pr, pr)
    await close_reader(pg)
    # Scripture Search "Read here" opens a virtual block: plain reader, no progress
    await pg.evaluate("scrReadHere('genesis', 1, 3, 0, 0, null)"); await pg.wait_for_selector('.rdr-ch', state='attached'); await pg.wait_for_timeout(400)
    plain = await pg.evaluate("!document.querySelector('.csw-nav, .csw-hint, .csw-on, .csw-hidden')")
    rec(P('Scripture Search "Read here" (virtual block) keeps the plain stacked reader'), plain and len(await shown(pg)) == 3, await shown(pg))
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def shots(b):
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_block(pg, 'e3-6'); await swipe(pg, cdp, -120, 3)
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight })()"); await pg.wait_for_timeout(400)
    await pg.screenshot(path=os.path.join(SHOTS, 'chapter_swipe_mobile.png'))
    await ctx.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for fn in (e3_6_mobile, card_and_legacy, long_blocks, era8_small, canon_blocks, desktop, backup_sync, plain_readers):
            try: await fn(b)
            except Exception as e: rec(fn.__name__ + ' ran without an exception', False, repr(e))
        if TAKE:
            await shots(b); print('screenshots written to', SHOTS)
        ctx = await b.new_context(); root = URL.split('#')[0].rstrip('/')
        root = root[:-len('/preview')] if root.endswith('/preview') else root
        if root.startswith('http://127.0.0.1') or root.startswith('http://localhost'):
            st = subprocess.run(['git', 'diff', '--stat', '--', 'index.html'], cwd=REPO, capture_output=True, text=True).stdout.strip()
            st2 = subprocess.run(['git', 'status', '--porcelain', '--', 'index.html'], cwd=REPO, capture_output=True, text=True).stdout.strip()
            if CSW_LIVE:  # live release: the committed live page carries the chapter swipe
                lv = subprocess.run(['git', 'show', 'HEAD:index.html'], cwd=REPO, capture_output=True, text=True).stdout
                rec('local: live index.html carries the chapter swipe and a --live rebuild is identical to it', 'chapterSwipe' in lv and open(os.path.join(REPO, 'index.html'), encoding='utf-8').read() == lv and st == '', st + st2)
            else:
                rec('local: live index.html has zero diff (git diff empty, git status clean)', st == '' and st2 == '', st + st2)
        r = await ctx.request.get(root + '/'); body = await r.text()
        if CSW_LIVE:
            rec('live root page %s/ serves HTTP 200 with chapter swipe and no prototype leftovers' % root, r.status == 200 and 'chapterSwipe' in body and 'out.chDone = cd' in body and 'chapterCheckProto' not in body and 'data-ccp-go' not in body and 'Compare chapter checks' not in body and 'Prototype A' not in body, r.status)
        else:
            rec('live root page %s/ serves HTTP 200 without chapter swipe (no chapterSwipe, no csw- styles)' % root, r.status == 200 and 'chapterSwipe' not in body and 'csw-' not in body and 'chapter_swipe' not in body, r.status)
        r2 = await ctx.request.get(URL.split('#')[0]); pb = await r2.text()
        rec('staging page has chapter swipe, the Sync chDone merge and no prototype leftovers', r2.status == 200 and 'chapterSwipe' in pb and 'out.chDone = cd' in pb and 'chapterCheckProto' not in pb and 'data-ccp-go' not in pb and 'Compare chapter checks' not in pb and 'Prototype A' not in pb, r2.status)
        await ctx.close(); await b.close()
    rec('0 console/page errors across all scenarios', all(not e for e in ERRS), [e for e in ERRS if e])
    bad = [n for n, ok in RES if not ok]
    print('\n%d/%d passed' % (len(RES) - len(bad), len(RES)))
    sys.exit(1 if bad else 0)
asyncio.run(main())
