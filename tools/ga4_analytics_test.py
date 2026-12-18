#!/usr/bin/env python3
# Google Analytics 4 test (2026-12-18, John [t543u]; live release John [t544u]): /preview/, /preview/es/, / and /es/ in Chrome.
# Checks: the Measurement ID G-57PV7EMGG4 is in the staging HTML, and in live index.html / es/index.html once GA4_ANALYTICS_LIVE = True;
# the lock-screen audio module (ttsLockAudioJs) is still absent from the live pages;
# on /preview/ (and localhost) no request goes to googletagmanager.com or google-analytics.com by default, while ?ga_debug=1 loads gtag
# with debug_mode; window.ttsTrack / window.__ttsGaEvents record tab switches, canon changes, Sync dialog opens, reader chapter opens,
# chapter audio starts and Study Guide AI questions (count only); the updated Privacy notice in English and Spanish, no em/en dashes,
# no banned phrases; no console or page errors.
#   python3 tools/ga4_analytics_test.py            (local repo, served on 127.0.0.1)
#   python3 tools/ga4_analytics_test.py --deployed  (https://theologytimeline.com: /preview/, /preview/es/, / and /es/)
import asyncio, functools, http.server, threading, sys, os, re
from playwright.async_api import async_playwright

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MID = 'G-57PV7EMGG4'
DEPLOYED = '--deployed' in sys.argv or '--live' in sys.argv
res = []
def rec(name, ok, info=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + (('  ' + str(info)[:400]) if info != '' and not ok else ''))

def rd(*p): return open(os.path.join(REPO, *p), encoding='utf-8').read()
GA4_LIVE = re.search(r'^GA4_ANALYTICS_LIVE = (True|False)', rd('tools', 'build_preview.py'), re.M).group(1) == 'True'

NOTICE = {
  'en': 'Last updated December 18, 2026. This study is free to use. The site uses Google Analytics (including Google Signals), which sets analytics cookies, to understand overall readership and aggregated demographics. The site sets no cookies of its own and runs no advertising scripts. Your reading progress and settings stay in your browser unless you turn on sync.',
  'es': 'Última actualización: 18 de diciembre de 2026. Este estudio es de uso gratuito. El sitio usa Google Analytics (incluido Google Signals), que instala cookies de analítica, para conocer de forma general cuántas personas lo visitan y datos demográficos agregados. El sitio no instala cookies propias ni usa scripts de publicidad. Tu progreso de lectura y tus ajustes se quedan en tu navegador, a menos que actives la sincronización.',
}

for lang, d in (('en', ''), ('es', 'es')):
    h = rd('preview', d, 'index.html') if d else rd('preview', 'index.html')
    lv = rd(d, 'index.html') if d else rd('index.html')
    rec(lang + ' staging HTML has the Measurement ID and GA4 script', MID in h and 'id="ttsGa4"' in h)
    if GA4_LIVE:
        rec(lang + ' live HTML has the Measurement ID and GA4 script (GA4_ANALYTICS_LIVE = True)', MID in lv and 'id="ttsGa4"' in lv)
    else:
        rec(lang + ' live HTML has no Measurement ID or GA4 script', MID not in lv and 'ttsGa4' not in lv and 'ttsTrack' not in lv)
    rec(lang + ' live HTML does not carry the lock-screen audio module (ttsLockAudioJs)', 'ttsLockAudioJs' not in lv)
    rec(lang + ' staging HTML still carries the lock-screen audio module', 'ttsLockAudioJs' in h)
    m = re.search(r'<p class="cp-small">(Última actualización|Last updated).*?</p>', h)
    txt = m.group(0)[len('<p class="cp-small">'):-len('</p>')] if m else ''
    rec(lang + ' staging Privacy notice has the updated Google Analytics wording', txt == NOTICE[lang], txt)
    rec(lang + ' staging Privacy notice has no em or en dash', '\u2014' not in txt and '\u2013' not in txt)
    rec(lang + ' staging Privacy notice avoids banned phrases', not re.search(r'no ads|free forever|sin anuncios|gratis para siempre', h, re.I))
    m = re.search(r'<p class="cp-small">(Última actualización|Last updated).*?</p>', lv)
    ltxt = m.group(0)[len('<p class="cp-small">'):-len('</p>')] if m else ''
    if GA4_LIVE:
        rec(lang + ' live Privacy notice has the updated Google Analytics wording', ltxt == NOTICE[lang], ltxt)
        rec(lang + ' live Privacy notice has no em or en dash', '\u2014' not in ltxt and '\u2013' not in ltxt)
    else:
        rec(lang + ' live Privacy notice unchanged', 'Google Analytics' not in lv)
    rec(lang + ' live page avoids banned phrases', not re.search(r'no ads|free forever|sin anuncios|gratis para siempre', lv, re.I))

if DEPLOYED:
    base = 'https://theologytimeline.com'
else:
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=REPO))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]

GA_HOSTS = ('googletagmanager.com', 'google-analytics.com', 'analytics.google.com')
def is_ga(u): return any(x in u for x in GA_HOSTS)

EVENTS = "window.__ttsGaEvents || []"
def names(ev): return [e['event'] for e in ev]

async def open_page(b, path, block_ga=True):
    ctx = await b.new_context(viewport={'width': 1280, 'height': 900})
    reqs = []
    ctx.on('request', lambda r: reqs.append(r.url))
    if block_ga:  # never send real hits from the test, even in debug mode
        async def block(route): await route.abort()
        for pat in ('**googletagmanager.com/**', '**google-analytics.com/**', '**analytics.google.com/**'):
            await ctx.route(pat, block)
    pg = await ctx.new_page(); errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(base + path, wait_until='networkidle')
    await pg.wait_for_timeout(1200)
    return ctx, pg, reqs, errs

async def close_reader(pg):
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelectorAll('.rdr-overlay').forEach(o => o.remove()); document.documentElement.classList.remove('rdr-lock')")

async def flow(b, lang, path, live=False):
    tag = lang + ' ' + path
    ctx, pg, reqs, errs = await open_page(b, path)
    st = await pg.evaluate("({id: window.__ttsGaId, active: window.__ttsGaActive, track: typeof window.ttsTrack, ev: Array.isArray(window.__ttsGaEvents), scripts: [...document.scripts].filter(s => /googletagmanager/.test(s.src)).length})")
    sends = live and DEPLOYED  # live / and /es/ on theologytimeline.com send; locally / and /es/ are on 127.0.0.1, which the guard treats as staging
    if sends:
        rec(tag + ' ttsTrack is exposed and GA4 is active on the live page', st['id'] == MID and st['active'] is True and st['track'] == 'function' and st['ev'] and st['scripts'] == 1, st)
    else:
        rec(tag + ' ttsTrack is exposed and GA4 is inactive by default' + (' (local live page on 127.0.0.1)' if live else ''), st['id'] == MID and st['active'] is False and st['track'] == 'function' and st['ev'] and st['scripts'] == 0, st)

    # tabs
    for t in ('timeline', 'seminar', 'progress', 'start'):
        await pg.click('#tab-' + t); await pg.wait_for_timeout(400)
    await pg.click('#tab-start'); await pg.wait_for_timeout(300)
    ev = await pg.evaluate(EVENTS)
    tabs = [e['params'].get('tts_tab') for e in ev if e['event'] == 'tts_tab_view']
    rec(tag + ' tab switches recorded as tts_tab_view', tabs[:4] == ['timeline', 'seminar', 'progress', 'start'] and len(tabs) == 4, tabs)
    rec(tag + ' tab events carry tts_lang=' + lang, all(e['params'].get('tts_lang') == lang for e in ev if e['event'] == 'tts_tab_view'))

    # canon
    sel = pg.locator('#canonPick-start')
    opts = await sel.evaluate("s => [...s.options].map(o => o.value)")
    cur = await sel.input_value()
    other = next(o for o in opts if o != cur)
    await sel.select_option(other); await pg.wait_for_timeout(600)
    ev = await pg.evaluate(EVENTS)
    can = [e['params'] for e in ev if e['event'] == 'tts_canon_select']
    rec(tag + ' canon change recorded as tts_canon_select', len(can) == 1 and can[0].get('tts_canon') == other and can[0].get('tts_lang') == lang, (can, other))
    await sel.select_option(cur); await pg.wait_for_timeout(500)

    # sync dialog (Start Here section button)
    await pg.click('#ssbSyncBtn'); await pg.wait_for_timeout(500)
    ev = await pg.evaluate(EVENTS)
    sy = [e['params'] for e in ev if e['event'] == 'tts_sync_open']
    rec(tag + ' opening the Sync dialog recorded as tts_sync_open', len(sy) == 1 and sy[0] == {'tts_lang': lang}, sy)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    await pg.evaluate("(() => { const o = document.querySelector('.cts-sync-overlay'); if (o) o.hidden = true; })()")

    # reader chapter
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(700)
    opener = pg.locator('.rdr-open[data-rdr]').first
    n_open = await pg.locator('.rdr-open[data-rdr]').count()
    if n_open:
        await opener.scroll_into_view_if_needed(); await opener.click(); await pg.wait_for_timeout(2500)
    ev = await pg.evaluate(EVENTS)
    ch = [e['params'] for e in ev if e['event'] == 'tts_chapter_open']
    rec(tag + ' opening a reading in the reader recorded as tts_chapter_open', n_open > 0 and len(ch) >= 1 and ch[0].get('tts_chapter') and ch[0].get('tts_lang') == lang, (n_open, ch))
    if ch: print('   chapter event:', ch[0])

    # chapter audio
    lb = pg.locator('.rdr-overlay .rs-listen-btn')  # the reader keeps the chapter audio player folded until Listen is pressed
    if await lb.count() and await lb.first.is_visible() and await lb.first.get_attribute('aria-expanded') != 'true':
        await lb.first.click(); await pg.wait_for_timeout(600)
    play = pg.locator('.rdr-audio [data-bsb-act="play"]')
    if await play.count():
        await play.first.click(); await pg.wait_for_timeout(1500)
        await play.first.click(); await pg.wait_for_timeout(500)  # pause: must not count
    ev = await pg.evaluate(EVENTS)
    au = [e['params'] for e in ev if e['event'] == 'tts_audio_play']
    rec(tag + ' starting chapter audio recorded once as tts_audio_play (pause not counted)', await play.count() > 0 and len(au) == 1 and au[0].get('tts_chapter') and au[0].get('tts_lang') == lang, (await play.count(), au))
    if au: print('   audio event:', au[0])
    await close_reader(pg)

    # Study Guide AI (count only)
    await pg.click('#tab-seminar'); await pg.wait_for_timeout(700)
    qtext = 'What does covenant mean?'
    try:
        await pg.fill('#saiQuestion', qtext)
        await pg.click('#saiAskBtn'); await pg.wait_for_timeout(1500)
    except Exception as ex:
        print('   AI step error', ex)
    ev = await pg.evaluate(EVENTS)
    ai = [e['params'] for e in ev if e['event'] == 'tts_ai_ask']
    rec(tag + ' Study Guide AI question recorded as tts_ai_ask with language only', len(ai) >= 1 and all(a == {'tts_lang': lang} for a in ai), ai)
    rec(tag + ' no question text stored in the event log', qtext not in str(ev) and 'covenant mean' not in str(ev))

    # cap
    cap = await pg.evaluate("(() => { for (let i = 0; i < 250; i++) window.ttsTrack('tts_cap_test', {i}); return window.__ttsGaEvents.length; })()")
    rec(tag + ' event log capped at 200', cap == 200, cap)

    ga = [u for u in reqs if is_ga(u)]
    if sends:
        hits = [u for u in ga if 'google-analytics.com' in u and 'en=tts_' in u]
        forwarded = await pg.evaluate("(window.dataLayer || []).map(a => Array.from(a)).filter(a => a[0] === 'event').map(a => a[1])")
        rec(tag + ' live page requests gtag.js for ' + MID, any('googletagmanager.com/gtag/js' in u and MID in u for u in ga), ga[:3])
        rec(tag + ' live page forwards the custom events to gtag', all(n in forwarded for n in ('tts_tab_view', 'tts_canon_select', 'tts_sync_open', 'tts_chapter_open', 'tts_audio_play')) and 'tts_ai_ask' in forwarded, forwarded)
        print('   GA requests seen (blocked by the test):', len(ga), '| collect hits for custom events:', len(hits))
    else:
        rec(tag + ' no requests to googletagmanager.com or google-analytics.com by default', not ga, ga[:3])
    real_errs = [e for e in errs if not re.search(r'groq|study-ai|Failed to load resource|net::ERR', e, re.I)]
    rec(tag + ' no console or page errors', not real_errs, real_errs[:3])
    if len(real_errs) != len(errs): print('   (ignored network noise:', errs[:3], ')')
    await ctx.close()

    # debug mode: ?ga_debug=1 loads gtag (requests are blocked by the test so nothing reaches Google)
    if live: return
    ctx, pg, reqs, errs = await open_page(b, path + '?ga_debug=1')
    st = await pg.evaluate("({active: window.__ttsGaActive, dl: (window.dataLayer || []).map(a => Array.from(a))})")
    gtag_req = [u for u in reqs if 'googletagmanager.com/gtag/js' in u and MID in u]
    cfg_dbg = any(len(a) >= 3 and a[0] == 'config' and a[1] == MID and isinstance(a[2], dict) and a[2].get('debug_mode') is True for a in st['dl'])
    rec(tag + '?ga_debug=1 activates GA4, requests gtag.js and sets debug_mode', st['active'] is True and len(gtag_req) >= 1 and cfg_dbg, (st, gtag_req))
    await ctx.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang, path in (('en', '/preview/'), ('es', '/preview/es/')):
            await flow(b, lang, path)
        if GA4_LIVE:
            for lang, path in (('en', '/'), ('es', '/es/')):
                await flow(b, lang, path, live=True)
        await b.close()

asyncio.run(main())
print('%d/%d passed' % (sum(res), len(res)))
sys.exit(0 if all(res) else 1)
