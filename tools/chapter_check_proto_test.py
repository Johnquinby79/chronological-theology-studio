#!/usr/bin/env python3
# Chapter-check prototypes test (STAGING, CHAPTER_CHECK_PROTO_LIVE = False). Usage: python3 tools/chapter_check_proto_test.py <staging page URL, e.g. https://theologytimeline.com/preview/> [screenshot_dir] [--shots]
# Option A (block e3-6, 2 Samuel 16-18 + Psalms 5, 25, 41, 69): one chapter at a time, swipe left = complete & advance, swipe right = back & uncheck, buttons + arrow keys.
# Option B (block e3-5, 2 Samuel 13-15 + Psalms 3, 4, 12, 13, 28, 55): stacked reading with a manual "Mark Ch 13 done" button at the end of each chapter/psalm.
# Mobile 390x844 (real touch events via the DevTools protocol) and desktop 1440x900: 0 console/page errors, 0 horizontal overflow (mobile), 0 axe violations, other blocks untouched,
# live root page without the prototypes. --shots also writes proto_a_swipe_mobile.png and proto_b_manual_mobile.png.
import asyncio, os, sys, re, json, subprocess
from playwright.async_api import async_playwright
URL = next(a for a in sys.argv[1:] if a.startswith('http'))
SHOTS = next((a for a in sys.argv[1:] if a.startswith('/')), '/workspace')
TAKE = '--shots' in sys.argv
AXE = os.environ.get('AXE_PATH', '/tmp/a11y-audit/node_modules/axe-core/axe.min.js')
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = []; ERRS = []
def rec(name, ok, detail=''):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:600]))
INIT = "try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}"
MOB = {'width': 390, 'height': 844}; DESK = {'width': 1440, 'height': 900}
async def fresh(b, vp, touch):
    ctx = await b.new_context(viewport=vp, has_touch=touch, is_mobile=touch)
    pg = await ctx.new_page(); errs = []
    await pg.add_init_script(INIT)
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(500)
    cdp = await ctx.new_cdp_session(pg) if touch else None
    ERRS.append(errs)
    return ctx, pg, cdp, errs
async def open_proto(pg, m):
    await pg.click('[data-ccp-go="%s"]' % m)
    await pg.wait_for_selector('.rdr-panel .rdr-ch', state='attached'); await pg.wait_for_selector('.ccp-nav, .ccp-check', state='attached'); await pg.wait_for_timeout(250)
async def reopen(pg, m):  # reload the page (storage persists), then open through the same 1-tap path
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(400); await open_proto(pg, m)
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
async def prog(pg, bid): return await pg.evaluate("(id) => { const o = JSON.parse(localStorage.getItem('tts-reader-progress-v1') || '{}'); return o[id] || null }", bid)
async def chd(pg, bid): return ((await prog(pg, bid)) or {}).get('chDone') or {}
async def status(pg, bid): return await pg.evaluate("(id) => (JSON.parse(localStorage.getItem('theology_studio_state_v2') || '{}').blockStatuses || {})[id] || null", bid)
async def checked(pg): return await pg.evaluate("[...document.querySelectorAll('.rdr-pill.ccp-done')].map(x => x.dataset.rdrCh)")
async def txt(pg, sel): return re.sub(r'\s+', ' ', await pg.evaluate("(s) => [...document.querySelectorAll(s)].map(e => e.textContent).join(' | ')", sel)).strip()
async def vis(pg, sel): return await pg.evaluate("(s) => { const e = document.querySelector(s); if (!e) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden' }", sel)
async def axe(pg, label):
    await pg.add_script_tag(path=AXE)
    r = await pg.evaluate("axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r => r.violations.map(v => v.id + ': ' + v.nodes.slice(0,3).map(n => n.target.join(' ')).join(' | ')))")
    rec(label + ': axe violations = 0', not r, r)
async def overflow(pg, label, vp):
    w = await pg.evaluate('Math.max(document.documentElement.scrollWidth, (document.querySelector(".rdr-body") || {scrollWidth: 0}).scrollWidth)')
    rec(label + ': no horizontal overflow (%d <= %d)' % (w, vp['width']), w <= vp['width'], w)
async def active_pill(pg): return await pg.evaluate("(document.querySelector('.rdr-pill[aria-current=\"true\"]') || {}).textContent || ''")

async def mobile_a(b):
    P = lambda n: '[A mobile] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    # staging banner links
    links = await pg.evaluate("[...document.querySelectorAll('.gd-preview-banner a[data-ccp-go]')].map(a => a.textContent.trim())")
    rec(P('staging banner has the two 1-tap links'), links == ['Try Option A (Swipe)', 'Try Option B (Manual check)'], links)
    rec(P('banner row text "Compare chapter checks:"'), 'Compare chapter checks:' in await txt(pg, '.gd-preview-banner'))
    await overflow(pg, P('page with banner'), MOB)
    await axe(pg, P('page with banner'))
    await open_proto(pg, 'a')
    rec(P('banner link A opens 2 Samuel 16–18 + Psalms 5, 25, 41, 69 in the reader'), await txt(pg, '#rdr-title') == '2 Samuel 16–18 + Psalms 5, 25, 41, 69', await txt(pg, '#rdr-title'))
    rec(P('prototype A pill text'), await txt(pg, '.ccp-proto') == 'Prototype A · Swipe left to complete & advance · Swipe right to go back & uncheck', await txt(pg, '.ccp-proto'))
    rec(P('one chapter visible at a time (Ch 16 only)'), await shown(pg) == ['rdr-ch-16'], await shown(pg))
    rec(P('pills: Ch 16, Ch 17, Ch 18 and none checked'), await txt(pg, '.rdr-pill') == 'Ch 16 | Ch 17 | Ch 18' and await checked(pg) == [])
    rec(P('Previous disabled on the first chapter; next button says Complete & Next: Ch 17 →'), await pg.evaluate("document.querySelector('.ccp-prev').disabled") and 'Complete & Next: Ch 17 →' in await txt(pg, '.rdr-ch:not(.ccp-hidden) .ccp-next'))
    await overflow(pg, P('reader A'), MOB)
    # scrolling never checks
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight })()"); await pg.wait_for_timeout(500)
    rec(P('scrolling to the bottom of the chapter does NOT check it'), await chd(pg, 'e3-6') == {} and await status(pg, 'e3-6') == 'reading' and await shown(pg) == ['rdr-ch-16'], [await chd(pg, 'e3-6'), await status(pg, 'e3-6')])
    await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 0")
    # friction: small, vertical and diagonal drags do nothing
    await swipe(pg, cdp, -40, 2); rec(P('short horizontal drag (40px) does not swipe'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, 'e3-6') == {})
    await swipe(pg, cdp, -10, -220); rec(P('vertical drag does not swipe'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, 'e3-6') == {})
    await pg.evaluate("document.querySelector('.rdr-body').scrollTop = 0")
    await swipe(pg, cdp, -90, 80); rec(P('diagonal drag (|dx| < 1.5 x |dy|) does not swipe'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, 'e3-6') == {})
    await swipe(pg, cdp, 90, 3); rec(P('swipe right on the very first chapter does nothing'), await shown(pg) == ['rdr-ch-16'] and await chd(pg, 'e3-6') == {})
    # live drag hint
    P2 = lambda x, y: [{'x': x, 'y': y}]
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': P2(250, 500)})
    for k in range(1, 9): await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': P2(250 - 14 * k, 502)})
    await pg.wait_for_timeout(150)
    hint = await pg.evaluate("(() => { const h = document.querySelector('.ccp-hint-r'); const s = document.querySelector('.rdr-ch:not(.ccp-hidden)'); return {t: h.textContent, on: h.classList.contains('is-on'), ready: h.classList.contains('is-ready'), tr: s.style.transform} })()")
    rec(P('live drag shows the edge hint "✓ Complete Ch 16 →" and moves the chapter (translateX)'), hint['t'] == '✓ Complete Ch 16 →' and hint['on'] and hint['ready'] and 'translateX' in hint['tr'], hint)
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []}); await pg.wait_for_timeout(450)
    # that was a 112px left drag: it completed Ch 16 and advanced
    rec(P('swipe left completes Ch 16 and advances to Ch 17 (pill ✓ Ch 16)'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'], [await shown(pg), await checked(pg)])
    rec(P('checked pill shows a ✓ before "Ch 16"'), await pg.evaluate("getComputedStyle(document.querySelector('.rdr-pill[data-rdr-ch=\"16\"]'), '::before').content") == '"✓ "')
    rec(P('confirmation toast "✓ Ch 16 completed"'), await txt(pg, '.ccp-toast') == '✓ Ch 16 completed' and await vis(pg, '.ccp-toast'), await txt(pg, '.ccp-toast'))
    rec(P('saved as chDone {"0": [16]} in tts-reader-progress-v1 and the footer bar moves'), await chd(pg, 'e3-6') == {'0': [16]} and (await txt(pg, '.rdr-prog-label')).endswith('1 of 7 checked'), [await chd(pg, 'e3-6'), await txt(pg, '.rdr-prog-label')])
    await axe(pg, P('reader A with a checked pill'))
    await overflow(pg, P('reader A after swipe'), MOB)
    # persists across reload
    await reopen(pg, 'a')
    rec(P('persists across reload: ✓ Ch 16, resumes on first unchecked chapter (Ch 17)'), await checked(pg) == ['16'] and await shown(pg) == ['rdr-ch-17'], [await checked(pg), await shown(pg)])
    # swipe right: back and uncheck the chapter returned to
    await swipe(pg, cdp, 120, 3)
    rec(P('swipe right goes back to Ch 16 and unchecks it (pill ✓ removed, storage cleared)'), await shown(pg) == ['rdr-ch-16'] and await checked(pg) == [] and await chd(pg, 'e3-6') == {}, [await shown(pg), await checked(pg), await chd(pg, 'e3-6')])
    rec(P('toast "Ch 16 unchecked"'), await txt(pg, '.ccp-toast') == 'Ch 16 unchecked', await txt(pg, '.ccp-toast'))
    # pill jumps never change checks
    await swipe(pg, cdp, -120, 3); await swipe(pg, cdp, -120, 3)  # Ch 16 and Ch 17 checked, now on Ch 18
    rec(P('two swipes: Ch 16 + Ch 17 checked, on Ch 18'), await checked(pg) == ['16', '17'] and await shown(pg) == ['rdr-ch-18'], [await checked(pg), await shown(pg)])
    await pg.click('.rdr-pill[data-rdr-ch="16"]'); await pg.wait_for_timeout(300)
    rec(P('tapping pill Ch 16 peeks at it without unchecking anything'), await shown(pg) == ['rdr-ch-16'] and await checked(pg) == ['16', '17'] and await active_pill(pg) == 'Ch 16', [await shown(pg), await checked(pg)])
    await pg.click('.rdr-pill[data-rdr-ch="18"]'); await pg.wait_for_timeout(300)
    rec(P('tapping pill Ch 18 jumps there without checking Ch 17/18'), await shown(pg) == ['rdr-ch-18'] and await checked(pg) == ['16', '17'] and await chd(pg, 'e3-6') == {'0': [16, 17]})
    # complete the passage: next is Psalm 5
    await swipe(pg, cdp, -120, 3); await wait_shown(pg, 'rdr-ch-5')
    rec(P('completing Ch 18 marks the 2 Samuel passage done and advances to Ps 5'), await chd(pg, 'e3-6') == {'0': [16, 17, 18]} and await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')") and await txt(pg, '.rdr-pill') == 'Ps 5 | Ps 25 | Ps 41 | Ps 69', await txt(pg, '.rdr-pill'))
    rec(P('block not Done yet'), await status(pg, 'e3-6') == 'reading', await status(pg, 'e3-6'))
    # cross-passage back
    await swipe(pg, cdp, 120, 3); await wait_shown(pg, 'rdr-ch-18')
    rec(P('swipe right on Ps 5 returns to Ch 18 of the previous passage and unchecks it'), await chd(pg, 'e3-6') == {'0': [16, 17]} and await checked(pg) == ['16', '17'] and not await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')"), [await chd(pg, 'e3-6'), await checked(pg)])
    await swipe(pg, cdp, -120, 3); await wait_shown(pg, 'rdr-ch-5')
    for c in (5, 25, 41):
        await swipe(pg, cdp, -120, 3); await wait_shown(pg, 'rdr-ch-%d' % {5: 25, 25: 41, 41: 69}[c])
    rec(P('psalm pills ✓ Ps 5, 25, 41; last button says "Complete final chapter ✓"'), await checked(pg) == ['5', '25', '41'] and 'Complete final chapter ✓' in await txt(pg, '.rdr-ch:not(.ccp-hidden) .ccp-next'), [await checked(pg), await txt(pg, '.rdr-ch:not(.ccp-hidden) .ccp-next')])
    await swipe(pg, cdp, -120, 3)
    rec(P('final swipe completes Ps 69, the passage and the block (status Done, 100%, "Reading complete" cue)'), await status(pg, 'e3-6') == 'completed' and await txt(pg, '.rdr-prog-pct') == '100%' and await txt(pg, '.rdr-prog-label') == 'Completed ✓' and 'Reading complete' in await txt(pg, '.ccp-toast') and await shown(pg) == ['rdr-ch-69'], [await status(pg, 'e3-6'), await txt(pg, '.rdr-prog-label'), await txt(pg, '.ccp-toast')])
    rec(P('both passage pills ✓ and every chapter saved'), await pg.evaluate("[...document.querySelectorAll('.rdr-book')].every(x => x.classList.contains('is-done'))") and await chd(pg, 'e3-6') == {'0': [16, 17, 18], '1': [5, 25, 41, 69]}, await chd(pg, 'e3-6'))
    await swipe(pg, cdp, 120, 3)
    rec(P('swipe right from a Done block unchecks the chapter returned to and the block goes back to Reading now'), await status(pg, 'e3-6') == 'reading' and await checked(pg) == ['5', '25', '69'] and await shown(pg) == ['rdr-ch-41'], [await status(pg, 'e3-6'), await checked(pg), await shown(pg)])
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def mobile_a_card(b):
    P = lambda n: '[A card] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_proto(pg, 'a'); await swipe(pg, cdp, -120, 3)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    await pg.click('.status-btn[data-block-id="e3-6"][data-status="completed"]'); await pg.wait_for_timeout(300)
    cd = await chd(pg, 'e3-6')
    rec(P('block marked Done on its card checks all chapters'), cd == {'0': [16, 17, 18], '1': [5, 25, 41, 69]}, cd)
    await open_proto(pg, 'a')
    rec(P('reader shows every pill ✓ and 100%'), len(await checked(pg)) == 3 and await txt(pg, '.rdr-prog-pct') == '100%', await checked(pg))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    await pg.click('.status-btn[data-block-id="e3-6"][data-status="upcoming"]'); await pg.wait_for_timeout(300)
    rec(P('Not started on the card clears chDone (and the whole record)'), await chd(pg, 'e3-6') == {} and await status(pg, 'e3-6') == 'upcoming', [await chd(pg, 'e3-6'), await status(pg, 'e3-6')])
    await open_proto(pg, 'a')
    rec(P('reopened after Not started: nothing checked, Ch 16 first'), await checked(pg) == [] and await shown(pg) == ['rdr-ch-16'])
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def mobile_b(b):
    P = lambda n: '[B mobile] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_proto(pg, 'b')
    rec(P('banner link B opens 2 Samuel 13–15 + Psalms 3–4, 12–13, 28, 55 in the reader'), await txt(pg, '#rdr-title') == '2 Samuel 13–15 + Psalms 3–4, 12–13, 28, 55', await txt(pg, '#rdr-title'))
    rec(P('prototype B pill text'), await txt(pg, '.ccp-proto') == 'Prototype B · Manual check button at the end of each chapter', await txt(pg, '.ccp-proto'))
    rec(P('all chapters stacked vertically (Ch 13, 14, 15 visible; no swipe pill/nav)'), await shown(pg) == ['rdr-ch-13', 'rdr-ch-14', 'rdr-ch-15'] and not await vis(pg, '.ccp-nav'), await shown(pg))
    rec(P('a "Mark Ch N done" button at the bottom of every chapter'), await txt(pg, '.ccp-check-t') == 'Mark Ch 13 done | Mark Ch 14 done | Mark Ch 15 done', await txt(pg, '.ccp-check-t'))
    await overflow(pg, P('reader B'), MOB)
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight })()"); await pg.wait_for_timeout(600)
    rec(P('scrolling past every chapter does NOT check anything or complete the passage/block'), await checked(pg) == [] and await chd(pg, 'e3-6') == {} and await chd(pg, 'e3-5') == {} and await status(pg, 'e3-5') == 'reading' and await pg.evaluate("document.querySelectorAll('.rdr-book.is-done').length") == 0, [await checked(pg), await prog(pg, 'e3-5'), await status(pg, 'e3-5')])
    await overflow(pg, P('reader B scrolled to the bottom'), MOB)
    btn = '.ccp-check[data-ccp-ch="13"]'
    await pg.click(btn); await pg.wait_for_timeout(300)
    t = await txt(pg, btn)
    rec(P('tap toggles the button green: "✓ Ch 13 done · Tap to undo"'), t.startswith('✓') and 'Ch 13 done' in t and 'Tap to undo' in t and await pg.evaluate("document.querySelector('%s').classList.contains('is-on')" % btn), t)
    rec(P('top pill ✓ Ch 13 and chDone {"0": [13]} saved; footer bar updates'), await checked(pg) == ['13'] and await chd(pg, 'e3-5') == {'0': [13]} and (await txt(pg, '.rdr-prog-label')).endswith('1 of 9 checked'), [await checked(pg), await chd(pg, 'e3-5'), await txt(pg, '.rdr-prog-label')])
    await axe(pg, P('reader B with a checked chapter'))
    await reopen(pg, 'b')
    rec(P('persists across reload (button + pill)'), await checked(pg) == ['13'] and await pg.evaluate("document.querySelector('%s').classList.contains('is-on')" % btn))
    await pg.click('.rdr-pill[data-rdr-ch="15"]'); await pg.wait_for_timeout(500)
    rec(P('top pill still scrolls to the chapter and changes no checks'), await checked(pg) == ['13'] and await pg.evaluate("document.querySelector('.rdr-body').scrollTop") > 100 and await chd(pg, 'e3-5') == {'0': [13]})
    # Next must not mark an unfinished passage done
    await pg.click('.rdr-next'); await pg.wait_for_selector('#rdr-ch-3', state='attached'); await pg.wait_for_timeout(400)
    rec(P('Next: Psalms does not mark the 2 Samuel passage done while chapters are unchecked'), await pg.evaluate("document.querySelectorAll('.rdr-book.is-done').length") == 0 and await chd(pg, 'e3-5') == {'0': [13]}, await prog(pg, 'e3-5'))
    rec(P('psalms passage: Ps 3, 4, 12, 13, 28, 55 each with a check button'), await txt(pg, '.rdr-pill') == 'Ps 3 | Ps 4 | Ps 12 | Ps 13 | Ps 28 | Ps 55' and await txt(pg, '.ccp-check-t') == 'Mark Ps 3 done | Mark Ps 4 done | Mark Ps 12 done | Mark Ps 13 done | Mark Ps 28 done | Mark Ps 55 done', await txt(pg, '.ccp-check-t'))
    for c in (3, 4, 12, 13, 28, 55):
        await pg.click('.ccp-check[data-ccp-ch="%d"]' % c); await pg.wait_for_timeout(120)
    rec(P('all psalms checked: psalms passage done, block still not Done (Ch 14, 15 unchecked)'), await chd(pg, 'e3-5') == {'0': [13], '1': [3, 4, 12, 13, 28, 55]} and await status(pg, 'e3-5') == 'reading')
    await pg.click('.rdr-book[data-rdr-p="0"]'); await pg.wait_for_selector('#rdr-ch-13', state='attached'); await pg.wait_for_timeout(400)
    await pg.click('.ccp-check[data-ccp-ch="14"]'); await pg.click('.ccp-check[data-ccp-ch="15"]'); await pg.wait_for_timeout(300)
    rec(P('checking the last chapter completes the passages and marks the block Done'), await status(pg, 'e3-5') == 'completed' and await txt(pg, '.rdr-prog-label') == 'Completed ✓' and await txt(pg, '.rdr-prog-pct') == '100%' and await pg.evaluate("[...document.querySelectorAll('.rdr-book')].every(x => x.classList.contains('is-done'))"), [await status(pg, 'e3-5'), await txt(pg, '.rdr-prog-label')])
    await pg.click('.ccp-check[data-ccp-ch="14"]'); await pg.wait_for_timeout(300)
    rec(P('unchecking a chapter in a Done block: unchecked, passage no longer done, block back to Reading now'), await status(pg, 'e3-5') == 'reading' and await checked(pg) == ['13', '15'] and not await pg.evaluate("document.querySelector('.rdr-book[data-rdr-p=\"0\"]').classList.contains('is-done')"), [await status(pg, 'e3-5'), await checked(pg)])
    rec(P('Option A block untouched by Option B (no chDone for e3-6)'), await chd(pg, 'e3-6') == {})
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def mobile_other(b):
    P = lambda n: '[other block] ' + n
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_proto(pg, 'a'); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    await pg.click('.rdr-open[data-rdr="e3-4"]'); await pg.wait_for_selector('.rdr-ch', state='attached'); await pg.wait_for_timeout(400)
    rec(P('2 Samuel 11–12 reader has no prototype UI (no pill, nav, check buttons, ccp- classes)'), not await pg.evaluate("!!document.querySelector('.ccp-proto, .ccp-nav, .ccp-check, .ccp-hidden, .ccp-hint, .ccp-toast, .ccp-on')"))
    rec(P('all chapters still stacked'), len(await shown(pg)) == 2, await shown(pg))
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight })()"); await pg.wait_for_timeout(500)
    pr = await prog(pg, 'e3-4') or {}
    rec(P('scroll tracking unchanged: passage done by scrolling, no chDone key'), 0 in pr.get('done', []) and 'chDone' not in pr, pr)
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def desktop_a(b):
    P = lambda n: '[A desktop] ' + n
    ctx, pg, cdp, errs = await fresh(b, DESK, False)
    await open_proto(pg, 'a')
    rec(P('one chapter at a time on desktop'), await shown(pg) == ['rdr-ch-16'], await shown(pg))
    await pg.click('.rdr-ch:not(.ccp-hidden) .ccp-next'); await pg.wait_for_timeout(350)
    rec(P('Complete & Next button checks Ch 16 and shows Ch 17'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'])
    await pg.click('.rdr-ch:not(.ccp-hidden) .ccp-prev'); await pg.wait_for_timeout(350)
    rec(P('← Previous (uncheck) goes back to Ch 16 and unchecks it'), await shown(pg) == ['rdr-ch-16'] and await checked(pg) == [] and await chd(pg, 'e3-6') == {})
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(350)
    rec(P('ArrowRight = complete & advance'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'])
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(350)
    await pg.keyboard.press('ArrowLeft'); await pg.wait_for_timeout(350)
    rec(P('ArrowLeft = back & uncheck (Ch 17 unchecked, Ch 16 stays)'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'], [await shown(pg), await checked(pg)])
    await pg.evaluate("(() => { const i = document.createElement('input'); i.id = 'ccpTmp'; document.querySelector('.rdr-body').prepend(i); i.focus() })()")
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(250)
    rec(P('arrow keys ignored while focus is in an input'), await shown(pg) == ['rdr-ch-17'] and await checked(pg) == ['16'])
    await pg.evaluate("document.getElementById('ccpTmp').remove()")
    rec(P('desktop swipe UI: no horizontal overflow'), await pg.evaluate('document.documentElement.scrollWidth') <= 1440)
    await axe(pg, P('reader A'))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def desktop_b(b):
    P = lambda n: '[B desktop] ' + n
    ctx, pg, cdp, errs = await fresh(b, DESK, False)
    await open_proto(pg, 'b')
    await pg.click('.ccp-check[data-ccp-ch="14"]'); await pg.wait_for_timeout(250)
    rec(P('click toggles Ch 14 on, pill ✓'), await checked(pg) == ['14'])
    await axe(pg, P('reader B'))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    rec(P('0 console/page errors'), not errs, errs); await ctx.close()

async def hash_links(b):
    P = lambda n: '[hash] ' + n
    for m, title in (('a', '2 Samuel 16–18 + Psalms 5, 25, 41, 69'), ('b', '2 Samuel 13–15 + Psalms 3–4, 12–13, 28, 55')):
        ctx = await b.new_context(viewport=MOB); pg = await ctx.new_page(); errs = []
        await pg.add_init_script(INIT); pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda x: errs.append(x.text) if x.type == 'error' else None)
        await pg.goto(URL.split('#')[0] + '#chapter-check-' + m, wait_until='networkidle'); await pg.wait_for_selector('.rdr-panel .rdr-ch', timeout=8000)
        rec(P('direct link #chapter-check-%s opens %s' % (m, title)), await txt(pg, '#rdr-title') == title and await vis(pg, '.ccp-proto'), await txt(pg, '#rdr-title'))
        rec(P('#%s: 0 console/page errors' % m), not errs, errs); await ctx.close()

async def shots(b):
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_proto(pg, 'a'); await swipe(pg, cdp, -120, 3)
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'); b.scrollTop = b.scrollHeight })()"); await pg.wait_for_timeout(400)
    await pg.screenshot(path=os.path.join(SHOTS, 'proto_a_swipe_mobile.png'))
    await ctx.close()
    ctx, pg, cdp, errs = await fresh(b, MOB, True)
    await open_proto(pg, 'b')
    await pg.click('.ccp-check[data-ccp-ch="13"]'); await pg.wait_for_timeout(300)
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-body'), bar = document.querySelector('.ccp-check[data-ccp-ch=\"13\"]'); b.scrollTop = bar.getBoundingClientRect().top - b.getBoundingClientRect().top + b.scrollTop - b.clientHeight * 0.55 })()"); await pg.wait_for_timeout(400)
    await pg.screenshot(path=os.path.join(SHOTS, 'proto_b_manual_mobile.png'))
    await ctx.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for fn in (mobile_a, mobile_a_card, mobile_b, mobile_other, desktop_a, desktop_b, hash_links):
            try: await fn(b)
            except Exception as e: rec(fn.__name__ + ' ran without an exception', False, repr(e))
        if TAKE:
            await shots(b); print('screenshots written to', SHOTS)
        # live root page carries none of it; local: git sees no change in index.html
        ctx = await b.new_context(); root = URL.split('#')[0].rstrip('/')
        root = root[:-len('/preview')] if root.endswith('/preview') else root
        if root.startswith('http://localhost'):
            st = subprocess.run(['git', 'status', '--porcelain', '--', 'index.html'], cwd=REPO, capture_output=True, text=True).stdout.strip()
            rec('local: live index.html has zero diff (git status clean)', st == '', st)
        r = await ctx.request.get(root + '/'); body = await r.text()
        rec('live root page %s/ serves HTTP 200 without the prototypes (no chapterCheckProto, no ccp- styles, no banner links)' % root, r.status == 200 and 'chapterCheckProto' not in body and 'ccp-' not in body and 'data-ccp-go' not in body, r.status)
        r2 = await ctx.request.get(URL.split('#')[0]); pb = await r2.text()
        rec('staging page has the prototypes and the Sync merge keeps chDone', 'chapterCheckProto' in pb and 'out.chDone = cd' in pb, r2.status)
        await ctx.close(); await b.close()
    rec('0 console/page errors across all scenarios', all(not e for e in ERRS), [e for e in ERRS if e])
    bad = [n for n, ok in RES if not ok]
    print('\n%d/%d passed' % (len(RES) - len(bad), len(RES)))
    sys.exit(1 if bad else 0)
asyncio.run(main())
