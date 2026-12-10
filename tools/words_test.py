# Key Word Studies pools, every era and the Bridge: batching, cycling, progress text, language labels, links, mobile, console errors.
# Usage: python3 tools/words_test.py <url>
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
# Staging defaults to the Protestant canon; these counts are for the Show everything setting, so choose it before the page scripts run.
CANON_ALL = "try{localStorage.setItem('cts-canon-v1','all')}catch(e){}"
R = []
def rec(name, ok, info=''): R.append((name, bool(ok), info))

async def titles(pg):
    return await pg.eval_on_selector_all('.ws-card .ws-title', 'els=>els.map(e=>e.textContent.trim())')

LANG = {'he': ('Hebrew (WLC)', 'ws-heb', 'rtl'), 'arc': ('Aramaic (WLC)', 'ws-heb', 'rtl'), 'el': ('Greek (Berean GNT)', 'ws-grk', 'ltr')}
async def bad_links(pg):
    return await pg.evaluate("""()=>[...document.querySelectorAll('.ws-card .gd-ref')].filter(a=>{
      const m = /^https:\\/\\/www\\.biblegateway\\.com\\/passage\\/\\?search=(.+)&version=(NLT|NRSVUE)$/.exec(a.href);
      if (!m) return true;
      const deut = /Maccabees|Wisdom|Sirach|Tobit|Judith|Baruch/.test(decodeURIComponent(m[1]));
      return deut !== (m[2] === 'NRSVUE');
    }).map(a=>a.href)""")
async def other_era(pg, eid, p):
    await pg.click(f'[data-sem-id="{eid}"]')
    L = eid.replace('era-', 'E')
    data = await pg.evaluate(f"WORDS_BY_ERA['{eid}'].map(w=>({{id:w.id,term:w.term,lang:w.lang,ok:!!(w.term&&w.nlt&&w.forms&&w.lex&&w.lines.length&&w.lines.every(l=>l.text&&l.refs.length)),tags:w.lines.filter(l=>l.tag).map(l=>l.tag)}}))")
    n = len(data); order = [d['term'] for d in data]
    rec(p(f'{L}: pool not empty, ids unique, every word complete'), n >= 1 and len({d['id'] for d in data}) == n and all(d['ok'] for d in data), n)
    rec(p(f'{L}: starts at words 1-2'), await titles(pg) == order[:2], await titles(pg))
    seen = []; i = 0
    while True:
        t = await titles(pg); seen += t
        cards = pg.locator('.ws-card')
        for k in range(await cards.count()):
            d = data[i * 2 + k]; lab, cls, dr = LANG[d['lang']]
            txt = await cards.nth(k).inner_text()
            rec(p(f'{L} {d["id"]}: label {lab}'), lab in txt and all(x not in txt for x in [v[0] for v in LANG.values() if v[0] != lab]), d['lang'])
            el = cards.nth(k).locator('.ws-orig')
            rec(p(f'{L} {d["id"]}: original text shown with class {cls}, dir {dr}'), await el.count() == 1 and cls in (await el.get_attribute('class')) and await el.get_attribute('dir') == dr and len((await el.inner_text()).strip()) > 1)
            if d['tags']:
                badges = await cards.nth(k).locator('.gd-b-deutero, .gd-b-extra').count()
                rec(p(f'{L} {d["id"]}: tagged lines show their canon badge'), badges == len(d['tags']), badges)
        bad = await bad_links(pg)
        rec(p(f'{L} batch {i+1}: links NLT (NRSVUE for deuterocanonical)'), not bad, bad[:2])
        if await pg.locator('.ws-more').count() == 0: break
        await pg.click('.ws-more'); i += 1
        if i > 20: break
    rec(p(f'{L}: every word shown once'), seen == order, len(seen))
    if n > 2:
        rec(p(f'{L}: last batch has Start over'), await pg.locator('.ws-restart').count() == 1)
        await pg.click('.ws-restart')
        rec(p(f'{L}: cycle back to words 1-2'), await titles(pg) == order[:2])
    else:
        rec(p(f'{L}: small pool shows no more/restart buttons'), await pg.locator('.ws-restart, .ws-more').count() == 0 and 'all the word studies' in await pg.inner_text('.ws-more-row'))

async def run(b, vp, name):
    ctx = await b.new_context(viewport=vp)
    pg = await ctx.new_page()
    await pg.add_init_script(CANON_ALL)  # canon filter is live since 2026-12-10; these counts are for Show everything
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text + ' ' + m.location.get('url', '')) if m.type == 'error' and 'favicon' not in m.text + m.location.get('url', '') else None)
    await pg.goto(URL); await pg.evaluate('localStorage.clear()'); await pg.reload()
    await pg.click('#tab-seminar')
    p = lambda s: f'[{name}] {s}'
    N = await pg.evaluate('WORDS_ERA1.length')
    order = await pg.evaluate('WORDS_ERA1.map(w=>w.term)')
    rec(p('pool has 20+ words, all ids unique'), N >= 20 and await pg.evaluate('new Set(WORDS_ERA1.map(w=>w.id)).size') == N, N)
    rec(p('first screen: exactly 2 cards'), len(await titles(pg)) == 2, await titles(pg))
    rec(p('first two are the first two words'), await titles(pg) == order[:2])
    prog = lambda: pg.inner_text('#wsProgress')
    rec(p('progress "Words 1–2 of N"'), (await prog()).strip() == f'Words 1–2 of {N}', await prog())
    rec(p('Show two more present, Start over absent'), await pg.locator('.ws-more').count() == 1 and await pg.locator('.ws-restart').count() == 0)
    rec(p('button label'), (await pg.inner_text('.ws-more')).strip() == 'Show two more')
    # card anatomy
    c = pg.locator('.ws-card').first
    txt = await c.inner_text()
    rec(p('card shows NLT label, Hebrew (WLC), Strong\'s, Lexicon'), all(k in txt for k in ('NLT:', 'Hebrew (WLC)', 'Strong’s', 'Lexicon:', 'Report a possible error')))
    rec(p('card has Hebrew text'), len((await c.locator('.ws-orig.ws-heb').inner_text()).strip()) > 1)
    # quiz interaction must not reset the batch
    seen = list(await titles(pg))
    i = 1
    while True:
        await pg.click('.ws-more'); i += 1
        t = await titles(pg)
        s = (i - 1) * 2
        want = order[s:s + 2]
        exp = f'Words {s+1}–{s+len(want)} of {N}' if len(want) > 1 else f'Words {s+1} of {N}'
        rec(p(f'batch {i}: cards'), t == want, t)
        rec(p(f'batch {i}: progress'), (await prog()).strip() == exp, await prog())
        foc = await pg.evaluate('document.activeElement && document.activeElement.className')
        rec(p(f'batch {i}: focus on new first card'), 'ws-title' in (foc or ''), foc)
        seen += t
        if i == 3:
            await pg.locator('.qp-opt').first.click()
            rec(p('answering a quiz question keeps the word batch'), await titles(pg) == want and (await prog()).strip() == exp)
        if await pg.locator('.ws-more').count() == 0: break
        if i > 40: break
    rec(p('every word shown exactly once across batches'), seen == order, len(seen))
    rec(p('last batch: Start over button, no Show two more'), await pg.locator('.ws-restart').count() == 1 and await pg.locator('.ws-more').count() == 0)
    rec(p('Start over label'), (await pg.inner_text('.ws-restart')).strip() == 'Start over from the first words')
    await pg.click('.ws-restart')
    rec(p('cycle: back to words 1–2'), await titles(pg) == order[:2] and (await prog()).strip() == f'Words 1–2 of {N}')
    await pg.click('.ws-more')
    rec(p('cycle: works again after restart'), await titles(pg) == order[2:4])
    # links
    bad = await bad_links(pg)
    rec(p('Scripture links are NLT Bible Gateway'), not bad, bad[:2])
    nolines = await pg.evaluate("[...document.querySelectorAll('.ws-card')].filter(c=>!c.querySelector('.gd-item')).length")
    rec(p('every card has at least one claim line'), nolines == 0)
    # pool-wide data checks
    chk = await pg.evaluate("""()=>WORDS_ERA1.every(w=>w.term&&w.nlt&&w.forms&&w.lex&&w.lines.length>=1&&w.lines.every(l=>l.text&&l.refs.length))""")
    rec(p('every word has term, NLT phrase, Hebrew form, lexicon, and cited lines'), chk)
    # think-it-through and the 20-question pool still present
    rec(p('Think-it-through and quiz pool still present'), await pg.locator('.ti-btn').count() == 2 and await pg.locator('.qp-q').count() == 2)
    # ---- every other era and the Bridge
    await pg.click('.ws-more')  # move Era 1 on one more batch, then remember where it is
    e1_before = await titles(pg)
    eras = await pg.evaluate("Object.keys(WORDS_BY_ERA).filter(k=>k!=='era-1')")
    rec(p('pools exist for Eras 2-8 and the Bridge'), sorted(eras) == sorted(['era-2', 'era-3', 'era-4', 'era-5', 'era-6', 'era-7', 'era-8', 'era-bridge']), eras)
    for eid in eras:
        await other_era(pg, eid, p)
    await pg.click('[data-sem-id="era-1"]')
    rec(p('back on Era 1: its own batch kept'), await titles(pg) == e1_before and e1_before != order[:2], await titles(pg))
    rec(p('no old-style word cards in any era'), await pg.evaluate("Object.keys(SEMINAR_MODULES).every(k=>!!WORDS_BY_ERA[k])"))
    ov = await pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
    rec(p('no horizontal overflow'), ov <= 1, ov)
    if vp['width'] < 500:
        w = await pg.evaluate("Math.max(...[...document.querySelectorAll('.ws-card, .ws-card *')].map(e=>e.getBoundingClientRect().right))")
        rec(p('mobile: nothing in cards past the viewport'), w <= vp['width'] + 1, w)
        bb = await pg.locator('.ws-more').bounding_box()
        rec(p('mobile: Show two more is tappable (>=40px tall)'), bb and bb['height'] >= 40, bb)
    rec(p('no console errors beyond favicon'), not errs, errs[:3])
    await ctx.close()

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        await run(b, {'width': 1440, 'height': 900}, 'desktop')
        await run(b, {'width': 390, 'height': 844}, 'mobile')
        await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok: print('FAIL', n, info)
    print(f'{len(R)-len(bad)}/{len(R)} checks passed')
    sys.exit(1 if bad else 0)
asyncio.run(main())
