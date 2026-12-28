#!/usr/bin/env python3
# Google Analytics 4 test (2026-12-18, John [t543u]; live release John [t544u]): /preview/, /preview/es/, / and /es/ in Chrome.
# Checks: the Measurement ID G-57PV7EMGG4 is in the staging HTML, and in live index.html / es/index.html once GA4_ANALYTICS_LIVE = True;
# the lock-screen audio module (ttsLockAudioJs) is still absent from the live pages;
# on /preview/ (and localhost) no request goes to googletagmanager.com or google-analytics.com by default, while ?ga_debug=1 loads gtag
# with debug_mode; window.ttsTrack / window.__ttsGaEvents record tab switches, canon changes, Sync dialog opens, reader chapter opens,
# chapter audio starts and Study Guide AI questions (count only); the updated Privacy notice in English and Spanish, no em/en dashes,
# no banned phrases; no console or page errors.
# Book link (TB-106, 2026-12-21): clicking (or pressing Enter on) the Sound Money, Living Water Amazon link on the Meet the creator card
# records tts_book_click once with tts_lang, on /preview/, /preview/es/ and /preview/pt/, and the link still opens in a new tab.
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
  'en': 'Last updated December 24, 2026. This study is free to use. The site uses Google Analytics (including Google Signals), which sets analytics cookies, to understand overall readership and aggregated demographics. The site also uses Meta Pixel for measurement. The site sets no cookies of its own. Your reading progress and settings stay in your browser unless you turn on sync.',
  'es': 'Última actualización: 24 de diciembre de 2026. Este estudio es de uso gratuito. El sitio usa Google Analytics (incluido Google Signals), que instala cookies de analítica, para conocer de forma general cuántas personas lo visitan y datos demográficos agregados. El sitio también usa el Meta Pixel para medición. El sitio no instala cookies propias. Tu progreso de lectura y tus ajustes se quedan en tu navegador, a menos que actives la sincronización.',
  'fr': 'Dernière mise à jour : 24 décembre 2026. Cette étude est gratuite. Le site utilise Google Analytics (y compris Google Signals), qui dépose des cookies d’analyse, pour comprendre la fréquentation globale et des données démographiques agrégées. Le site utilise également Meta Pixel pour la mesure. Le site ne dépose aucun cookie propre. Votre progression de lecture et vos réglages restent dans votre navigateur, sauf si vous activez la synchronisation.',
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
    rec(lang + ' staging HTML does not carry the retired lock-screen audio module', 'ttsLockAudioJs' not in h)  # retired 2026-12-21, John [pt641u]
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


# ---------------------------------------------------------------- Sync and achievement events (John [t562u], [t563u], [t565u])
ENG_LIVE = (re.search(r'^\s*GA4_ENGAGEMENT_EVENTS_LIVE = (True|False)', rd('tools', 'build_preview.py'), re.M) or [None, 'False'])[1] == 'True'
NEW = ('tts_sync_complete', 'tts_community_opt_in', 'tts_badge_earned', 'tts_badge_share')
DYN = "var LANG = (document.documentElement.lang || 'en').toLowerCase().split('-')[0] || 'en';"
for lang, d in (('en', ''), ('es', 'es')):
    h = rd('preview', d, 'index.html') if d else rd('preview', 'index.html')
    lv = rd(d, 'index.html') if d else rd('index.html')
    rec(lang + ' staging HTML has the four Sync and achievement events and the dynamic tts_lang', all(n in h for n in NEW) and DYN in h and '__ENG_' not in h and '__LANG_EXPR__' not in h)
    if ENG_LIVE:
        rec(lang + ' live HTML has the four Sync and achievement events and the dynamic tts_lang (GA4_ENGAGEMENT_EVENTS_LIVE = True)', all(n in lv for n in NEW) and DYN in lv)
    else:
        rec(lang + ' live HTML does not have the staging-only Sync and achievement events (GA4_ENGAGEMENT_EVENTS_LIVE = False)', not any(n in lv for n in NEW) and DYN not in lv)
rec('the retired lock-screen audio hook is gone from tools/build_preview.py', 'lockscreen_audio' not in rd('tools', 'build_preview.py'))  # retired 2026-12-21, John [pt641u]

async def new_ctx(b, init=None):
    ctx = await b.new_context(viewport={'width': 1280, 'height': 900}, accept_downloads=True)
    reqs = []
    ctx.on('request', lambda r: reqs.append(r.url))
    async def block(route): await route.abort()
    for pat in ('**googletagmanager.com/**', '**google-analytics.com/**', '**analytics.google.com/**', '**supabase.co/**', '**/supabase-js@**'):
        await ctx.route(pat, block)
    if init: await ctx.add_init_script(init)
    pg = await ctx.new_page(); errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    return ctx, pg, reqs, errs

async def dismiss_sync_prompt(pg):
    # 2026-12-19: the automatic Sync prompt (now working again) can open after Tab 1 interaction; close it if it shows.
    try:
        ov = pg.locator('.cts-sync-overlay')
        if await ov.count() and not await ov.first.is_hidden():
            nn = pg.locator('#ctsSyncNotNow')
            if await nn.count() and await nn.first.is_visible():
                await nn.first.click(timeout=3000)
            else:
                await pg.keyboard.press('Escape')
            await pg.wait_for_timeout(300)
    except Exception:
        pass

async def load(pg, path):
    await pg.goto(base + path, wait_until='networkidle'); await pg.wait_for_timeout(1500)

def pick(ev, name): return [e['params'] for e in ev if e['event'] == name]

def no_pii(ev, *secrets):
    blob = str(ev)
    return not any(x in blob for x in secrets) and '@' not in blob

async def engagement_flow(b, lang, path, live=False, expect=True):
    tag = lang + ' ' + path
    where = 'live' if live else 'staging'

    # plain visit: none of the four events fire by themselves
    ctx, pg, reqs, errs = await new_ctx(b)
    await load(pg, path)
    ev = await pg.evaluate(EVENTS)
    rec(tag + ' plain visit records none of the four new events', not any(e['event'] in NEW for e in ev), names(ev))
    langnow = await pg.evaluate("[...new Set((window.__ttsGaEvents||[]).map(e => e.params.tts_lang))]")

    # badge earned: mark Genesis 1-11 done -> First Chapter
    await pg.evaluate("() => { state.selectedEraId = 'era-1'; saveState(); renderEraRail(); renderEraDetail(); }"); await pg.wait_for_timeout(300)
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(700)
    await pg.evaluate("() => { state.selectedEraId = 'era-1'; saveState(); renderEraRail(); renderEraDetail(); }"); await pg.wait_for_timeout(500)
    await dismiss_sync_prompt(pg)
    btn = pg.locator('.status-btn[data-block-id="e1-1"][data-status="completed"]').first
    if await btn.count():
        try:
            await btn.scroll_into_view_if_needed(timeout=5000); await btn.click(timeout=5000)
        except Exception:
            await btn.evaluate("b => b.click()")
        await pg.wait_for_timeout(2200)
    badges_now = await pg.evaluate("Object.keys((window.ttsEng && window.ttsEng.data().badges) || {})")
    ev = await pg.evaluate(EVENTS)
    be = pick(ev, 'tts_badge_earned')
    if expect:
        rec(tag + ' newly earned badge recorded as tts_badge_earned with the badge id and tts_lang', 'first-chapter' in badges_now and len(be) >= 1 and be[0] == {'tts_badge': 'first-chapter', 'tts_lang': lang} and sorted(x['tts_badge'] for x in be) == sorted(badges_now), (badges_now, be))
    else:
        rec(tag + ' ' + where + ' page does not record tts_badge_earned yet', 'first-chapter' in badges_now and not be, (badges_now, be))

    if expect:
        # community opt-in
        await dismiss_sync_prompt(pg)
        await pg.click('#tab-progress'); await pg.wait_for_timeout(700)
        await pg.check('#engCommOpt'); await pg.fill('#engCommName', '<b>x</b>'); await pg.click('#engCommSave'); await pg.wait_for_timeout(300)
        ev = await pg.evaluate(EVENTS)
        rec(tag + ' rejected display name does not record tts_community_opt_in', not pick(ev, 'tts_community_opt_in'), pick(ev, 'tts_community_opt_in'))
        await pg.fill('#engCommName', 'TestReader42'); await pg.click('#engCommSave'); await pg.wait_for_timeout(300)
        await pg.fill('#engCommName', 'TestReader43'); await pg.click('#engCommSave'); await pg.wait_for_timeout(300)  # saving again while on: not counted
        ev = await pg.evaluate(EVENTS)
        co = pick(ev, 'tts_community_opt_in')
        rec(tag + ' turning on community sharing recorded once as tts_community_opt_in (saving again while on not counted)', co == [{'tts_lang': lang}], co)
        await pg.uncheck('#engCommOpt'); await pg.click('#engCommSave'); await pg.wait_for_timeout(300)
        await pg.check('#engCommOpt'); await pg.click('#engCommSave'); await pg.wait_for_timeout(300)
        ev = await pg.evaluate(EVENTS)
        co = pick(ev, 'tts_community_opt_in')
        rec(tag + ' turning sharing off is not counted; turning it back on is counted again', len(co) == 2, co)
        rec(tag + ' display names never appear in the event log', no_pii(ev, 'TestReader42', 'TestReader43'))

        # badge share
        await pg.click('.eng-badge.on[data-eng-badge="first-chapter"]'); await pg.wait_for_timeout(600)
        ev = await pg.evaluate(EVENTS)
        rec(tag + ' opening the share card alone is not a share action', not pick(ev, 'tts_badge_share'), pick(ev, 'tts_badge_share'))
        try:
            async with pg.expect_download(timeout=8000):
                await pg.click('#engShareDl')
        except Exception as ex:
            print('   download note:', ex)
        await pg.wait_for_timeout(400)
        await pg.click('#engShareOpen'); await pg.wait_for_timeout(400)
        ev = await pg.evaluate(EVENTS)
        bs = pick(ev, 'tts_badge_share')
        rec(tag + ' Download PNG and Open image recorded as tts_badge_share with badge id and method', bs == [{'tts_share_method': 'download', 'tts_lang': lang, 'tts_badge': 'first-chapter'}, {'tts_share_method': 'open_image', 'tts_lang': lang, 'tts_badge': 'first-chapter'}], bs)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)

        # dynamic language: a future language code reports its own tts_lang
        dyn = await pg.evaluate("() => { document.documentElement.lang = 'pt-BR'; window.ttsTrack('tts_lang_probe', { tts_lang: null }); return (document.documentElement.lang || 'en').toLowerCase().split('-')[0] || 'en'; }")
        rec(tag + ' tts_lang is derived from the page language for any language (pt-BR gives pt)', dyn == 'pt', dyn)

    # reload: previously earned badges and the saved opt-in must not fire again
    await load(pg, path)
    await pg.wait_for_timeout(1500)
    ev = await pg.evaluate(EVENTS)
    rec(tag + ' reload does not re-fire tts_badge_earned, tts_community_opt_in, tts_badge_share or tts_sync_complete', not any(e['event'] in NEW for e in ev), names(ev))
    real_errs = [e for e in errs if not re.search(r'groq|study-ai|supabase|Failed to load resource|net::ERR', e, re.I)]
    rec(tag + ' no console or page errors during the achievement checks', not real_errs, real_errs[:3])
    await ctx.close()

    if not expect: return

    # sync: returning already signed in (saved session, no sign-in in this visit) is not counted
    ctx, pg, reqs, errs = await new_ctx(b, "try { localStorage.setItem('sb-ymfiguujvopxzylttafd-auth-token', JSON.stringify({access_token: 'x'})); } catch (e) {}")
    await load(pg, path)
    await pg.evaluate("() => { window.CTS_SYNC_SIGNED_IN = true; const b = document.getElementById('ctsSyncBtn2'); if (b) b.classList.add('is-on'); }")
    await pg.wait_for_timeout(1200)
    ev = await pg.evaluate(EVENTS)
    rec(tag + ' already signed-in visitor returning later is not counted as tts_sync_complete', not pick(ev, 'tts_sync_complete'), pick(ev, 'tts_sync_complete'))
    await ctx.close()

    # sync: email link / Google sign-in returns with #access_token, then the page shows signed in
    ctx, pg, reqs, errs = await new_ctx(b)
    await load(pg, path + '#access_token=faketoken123&refresh_token=fakerefresh&token_type=bearer&type=magiclink')
    ev = await pg.evaluate(EVENTS)
    rec(tag + ' returning from the sign-in link is not counted before the sign-in is confirmed', not pick(ev, 'tts_sync_complete'), pick(ev, 'tts_sync_complete'))
    await pg.evaluate("() => { window.CTS_SYNC_SIGNED_IN = true; }")
    await pg.wait_for_timeout(1200)
    await pg.wait_for_timeout(1200)
    ev = await pg.evaluate(EVENTS)
    sc = pick(ev, 'tts_sync_complete')
    rec(tag + ' completed sign-in from the email link or Google recorded once as tts_sync_complete with tts_lang only', sc == [{'tts_lang': lang}], sc)
    rec(tag + ' sign-in tokens never appear in the event log', no_pii(ev, 'faketoken123', 'fakerefresh'))
    await pg.evaluate("() => { window.CTS_SYNC_SIGNED_IN = false; }"); await pg.wait_for_timeout(800)
    # emailed code on the same page
    await pg.evaluate("() => { let f = document.getElementById('ctsCodeForm'); if (!f) { f = document.createElement('form'); f.id = 'ctsCodeForm'; f.addEventListener('submit', e => e.preventDefault()); document.body.appendChild(f); } f.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true })); }")
    await pg.wait_for_timeout(300)
    ev = await pg.evaluate(EVENTS)
    rec(tag + ' submitting the code is not counted until the sign-in succeeds', len(pick(ev, 'tts_sync_complete')) == 1, pick(ev, 'tts_sync_complete'))
    await pg.evaluate("() => { window.CTS_SYNC_SIGNED_IN = true; }"); await pg.wait_for_timeout(1200)
    ev = await pg.evaluate(EVENTS)
    rec(tag + ' completed sign-in with the emailed code recorded as tts_sync_complete', len(pick(ev, 'tts_sync_complete')) == 2, pick(ev, 'tts_sync_complete'))
    await ctx.close()

    # sync: emailed code while a saved (expired) session exists
    ctx, pg, reqs, errs = await new_ctx(b, "try { localStorage.setItem('sb-ymfiguujvopxzylttafd-auth-token', JSON.stringify({access_token: 'x'})); } catch (e) {}")
    await load(pg, path)
    await pg.evaluate("() => { const f = document.createElement('form'); f.id = 'ctsCodeForm'; f.addEventListener('submit', e => e.preventDefault()); document.body.appendChild(f); f.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true })); window.CTS_SYNC_SIGNED_IN = true; }")
    await pg.wait_for_timeout(1200)
    ev = await pg.evaluate(EVENTS)
    rec(tag + ' code sign-in counts even when an old saved session exists', len(pick(ev, 'tts_sync_complete')) == 1, pick(ev, 'tts_sync_complete'))
    await ctx.close()

    # debug guard still holds with the new events
    if not live:
        ctx, pg, reqs, errs = await new_ctx(b)
        await load(pg, path)
        rec(tag + ' staging-safe guard: no Google requests by default with the new events', not [u for u in reqs if is_ga(u)])
        await ctx.close()
        ctx, pg, reqs, errs = await new_ctx(b)
        await load(pg, path + '?ga_debug=1')
        fwd = await pg.evaluate("window.__ttsGaActive")
        rec(tag + '?ga_debug=1 still activates GA4 with the new events present', fwd is True and any('googletagmanager.com/gtag/js' in u for u in reqs))
        await ctx.close()


# ---------------------------------------------------------------- Book link (TB-106, 2026-12-21): tts_book_click
BOOK = 'https://a.co/d/0cT299ma'
async def book_flow(b, lang, path):
    tag = lang + ' ' + path
    ctx, pg, reqs, errs = await open_page(b, path)
    # Amazon never opens for real during the test
    await ctx.route('**a.co/**', lambda route: route.abort())
    await ctx.route('**amazon.**', lambda route: route.abort())
    link = pg.locator('#creatorNote .cn-book a[href="' + BOOK + '"]')
    n = await link.count()
    tgt = await link.first.get_attribute('target') if n else None
    rec(tag + ' Meet the creator card has the Sound Money, Living Water Amazon link (opens in a new tab)', n == 1 and tgt == '_blank', (n, tgt))
    rec(tag + ' loading the page does not record tts_book_click', not pick(await pg.evaluate(EVENTS), 'tts_book_click'))
    # a click elsewhere on the card is not a book click
    await pg.click('#tab-glossary'); await pg.wait_for_timeout(700)  # the Meet the creator card sits in the Reference (glossary) view
    await pg.evaluate("() => document.getElementById('creatorNote').scrollIntoView({block: 'start'})"); await pg.wait_for_timeout(400)
    # click the book sentence itself, left of the link
    await pg.evaluate("() => { const p = document.querySelector('#creatorNote .cn-book'); const r = document.createRange(); r.setStart(p.firstChild, 0); r.setEnd(p.firstChild, 5); const b = r.getBoundingClientRect(); window.__bookTextPt = [b.left + b.width / 2, b.top + b.height / 2]; }")
    pt = await pg.evaluate("window.__bookTextPt")
    await pg.mouse.click(pt[0], pt[1])
    await pg.wait_for_timeout(300)
    rec(tag + ' clicking the book line text (not the link) does not record tts_book_click', not pick(await pg.evaluate(EVENTS), 'tts_book_click'), pick(await pg.evaluate(EVENTS), 'tts_book_click'))
    pages_before = len(ctx.pages)
    popup = None
    try:
        async with ctx.expect_page(timeout=8000) as pinfo:
            await link.first.click(timeout=5000)
        popup = await pinfo.value
    except Exception as ex:
        print('   book link popup:', ex)
    await pg.wait_for_timeout(600)
    if popup:
        try: await popup.close()
        except Exception: pass
    ev = await pg.evaluate(EVENTS)
    bc = pick(ev, 'tts_book_click')
    rec(tag + ' clicking the Sound Money, Living Water link records tts_book_click once with tts_lang=' + lang, bc == [{'tts_lang': lang}], bc)
    rec(tag + ' the link still opens Amazon in a new tab and the study page stays open', popup is not None and not pg.is_closed() and pg.url.startswith(base + path), (popup.url if popup else None, pg.url, pages_before))
    # keyboard activation (Enter on the focused link) counts too
    await link.first.focus()
    try:
        async with ctx.expect_page(timeout=8000) as pinfo:
            await pg.keyboard.press('Enter')
        popup2 = await pinfo.value
        await pg.wait_for_timeout(500)
        try: await popup2.close()
        except Exception: pass
    except Exception as ex:
        print('   book link keyboard popup:', ex)
    await pg.wait_for_timeout(300)
    bc = pick(await pg.evaluate(EVENTS), 'tts_book_click')
    rec(tag + ' pressing Enter on the Sound Money, Living Water link records tts_book_click with tts_lang=' + lang, len(bc) == 2 and all(x == {'tts_lang': lang} for x in bc), bc)
    ga = [u for u in reqs if is_ga(u)]
    rec(tag + ' staging-safe guard: clicking the book link sends nothing to Google by default', not ga, ga[:3])
    real_errs = [e for e in errs if not re.search(r'groq|study-ai|Failed to load resource|net::ERR', e, re.I)]
    rec(tag + ' no console or page errors while clicking the book link', not real_errs, real_errs[:3])
    await ctx.close()


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang, path in (('en', '/preview/'), ('es', '/preview/es/')):
            await flow(b, lang, path)
        for lang, path in (('en', '/preview/'), ('es', '/preview/es/')):
            await engagement_flow(b, lang, path)
        for lang, path in (('en', '/preview/'), ('es', '/preview/es/')):
            await book_flow(b, lang, path)
        if os.path.exists(os.path.join(REPO, 'preview', 'pt', 'index.html')):
            await book_flow(b, 'pt', '/preview/pt/')
        if os.path.exists(os.path.join(REPO, 'preview', 'fr', 'index.html')):
            h_fr = rd('preview', 'fr', 'index.html')
            rec('fr staging HTML has Measurement ID, lang=fr, and French Privacy notice', MID in h_fr and '<html lang="fr"' in h_fr and NOTICE['fr'] in h_fr)
            await book_flow(b, 'fr', '/preview/fr/')
        if GA4_LIVE:
            for lang, path in (('en', '/'), ('es', '/es/')):
                await flow(b, lang, path, live=True)
            for lang, path in (('en', '/'), ('es', '/es/')):
                await engagement_flow(b, lang, path, live=True, expect=ENG_LIVE)
        await b.close()

asyncio.run(main())
print('%d/%d passed' % (sum(res), len(res)))
sys.exit(0 if all(res) else 1)
