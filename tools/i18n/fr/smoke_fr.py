#!/usr/bin/env python3
# Comprehensive smoke, style, reader, audio, and GA4 verification for French staging (/preview/fr/).
#   python3 tools/i18n/fr/smoke_fr.py
import asyncio, functools, http.server, json, os, re, sys, threading
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
FAIL = []

def rec(name, ok, detail=''):
    print(('PASS' if ok else 'FAIL') + '  ' + name + ('' if ok or not detail else '  -> ' + str(detail)[:220]))
    if not ok: FAIL.append((name, detail))

def rd(*parts): return open(os.path.join(REPO, *parts), encoding='utf-8').read()

async def main():
    h = rd('preview', 'fr', 'index.html')
    rec('HTML lang is fr', '<html lang="fr"' in h)
    rec('Canonical is https://theologytimeline.com/fr/', '<link rel="canonical" href="https://theologytimeline.com/fr/" />' in h)
    rec('og:locale is fr_FR', '<meta property="og:locale" content="fr_FR" />' in h)
    rec('hreflang fr present', 'hreflang="fr"' in h)
    rec('Staging noindex present', 'noindex' in h)
    rec('GA4 Measurement ID G-57PV7EMGG4 present', 'G-57PV7EMGG4' in h)
    rec('Dynamic tts_lang extractor present', "(document.documentElement.lang || 'en').toLowerCase().split('-')[0] || 'en'" in h)
    rec('All 10 GA4 events present', all(ev in h for ev in (
        'tts_tab_view', 'tts_canon_select', 'tts_chapter_open', 'tts_audio_play', 'tts_sync_open',
        'tts_sync_complete', 'tts_community_opt_in', 'tts_badge_earned', 'tts_badge_share', 'tts_ai_ask'
    )))
    rec('Localized French Google Signals + Meta Pixel privacy notice present',
        'Google Analytics (y compris Google Signals)' in h and 'Meta Pixel' in h)
    rec('Bible Gateway uses LSG for canonical books', "v0 === 'NLT' ? 'LSG'" in h)
    rec('Footer language switcher includes Français',
        'data-lang-set="en">English</a>' in h and 'data-lang-set="pt">Português</a>' in h and 'Français</span>' in h)

    # Check French scripture bundles
    scr_dir = os.path.join(REPO, 'preview', 'fr', 'scripture')
    expected_bundles = [
        'pentateuch-1.json', 'pentateuch-2.json', 'history-1.json', 'history-2.json',
        'wisdom.json', 'major-prophets.json', 'minor-prophets.json', 'gospels-acts.json',
        'epistles-revelation.json', 'deuterocanon.json'
    ]
    rec('All 10 French scripture bundles exist', all(os.path.exists(os.path.join(scr_dir, b)) for b in expected_bundles))
    deut = json.load(open(os.path.join(scr_dir, 'deuterocanon.json'), encoding='utf-8'))
    rec('Deuterocanon bundle has all 14 books in French (SBL)', len(deut['books']) == 14)

    # Check audio manifest
    au_man_path = os.path.join(REPO, 'preview', 'fr', 'audio', 'manifest.json')
    rec('French audio manifest exists', os.path.exists(au_man_path))
    if os.path.exists(au_man_path):
        man = json.load(open(au_man_path, encoding='utf-8'))
        rec('Audio manifest has dual fr-FR voices (Henri + Denise)',
            man['voices']['brian']['voice'] == 'fr-FR-HenriNeural' and man['voices']['emma']['voice'] == 'fr-FR-DeniseNeural',
            man.get('voices'))
        rec('Audio manifest has all 9 eras for both voices', len(man['brian']) == 9 and len(man['emma']) == 9)
        wn = {slot: len(man['sections']['words'][slot]['segments']) for slot in ('brian', 'emma')}
        rec('French audio manifest has 179 Key Word Studies for both voices', wn == {'brian': 179, 'emma': 179}, wn)

    # Check creator card and /start page
    rec('French creator card exists', os.path.exists(os.path.join(REPO, 'preview', 'fr', 'creator', 'index.html')))
    rec('French /start page exists', os.path.exists(os.path.join(REPO, 'preview', 'fr', 'start', 'index.html')))
    rec('French QA bank exists', os.path.exists(os.path.join(REPO, 'preview', 'study-ai', 'qa-bank-fr.json')))

    # Style rules on FR translation catalogs: ZERO em dashes or spaced en dashes, ZERO banned phrases
    ban_rx = re.compile(r'sans publicité|gratuit pour toujours|gratuit à jamais|no ads|free forever', re.I)
    dash_hits, ban_hits = [], []
    for rel in ('static.json', 'eras.json', 'dict.json', 'dict_p2.json', 'ui.json',
                os.path.join('p2', 'static_auto.json'), os.path.join('p2', 'code_p2.json'), os.path.join('p2', 'strings.json')):
        p = os.path.join(HERE, rel)
        if not os.path.exists(p): continue
        data = json.load(open(p, encoding='utf-8'))
        vals = []
        if isinstance(data, dict):
            vals = [v for v in data.values() if isinstance(v, str)]
            if 'items' in data: vals += [x.get('fr', '') for x in data['items']]
        elif isinstance(data, list):
            vals = [x.get('fr', '') for x in data if isinstance(x, dict)]
        for v in vals:
            if '—' in v or ' – ' in v: dash_hits.append((rel, v[:80]))
            if ban_rx.search(v): ban_hits.append((rel, v[:80]))
    rec('Zero em dashes or sentence en dashes in FR catalogs', not dash_hits, dash_hits[:5])
    rec('Zero banned phrases in FR catalogs', not ban_hits, ban_hits[:5])

    # Staging-only guard checks
    bp = rd('tools', 'build_preview.py')
    rec('FRENCH_LIVE = True (live release 2026-12-28)', re.search(r'^FRENCH_LIVE = True\b', bp, re.M) is not None)
    rec('Live /fr/ exists (live release 2026-12-28)', os.path.exists(os.path.join(REPO, 'fr', 'index.html')))

    # Playwright browser smoke test
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=REPO)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True); t.start()
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={'width': 1280, 'height': 900})
            pg = await ctx.new_page()
            errs, reqs = [], []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            async def route(r):
                u = r.request.url
                if 'googletagmanager.com' in u or 'google-analytics.com' in u or 'fbevents.js' in u:
                    reqs.append(u); await r.abort()
                elif 'supabase.co' in u and r.request.method != 'GET':
                    await r.abort()
                else:
                    await r.continue_()
            await pg.route('**/*', route)
            await pg.goto(f'http://127.0.0.1:{port}/preview/fr/index.html', wait_until='domcontentloaded')
            await pg.wait_for_timeout(1200)
            info = await pg.evaluate("""() => ({
                lang: document.documentElement.lang,
                gaActive: window.__ttsGaActive,
                title: document.title,
                tab4: (document.querySelector('[data-tab="progress"]') || {}).textContent || '',
                bodyLen: document.body.innerText.length
            })""")
            rec('Browser renders /preview/fr/ with lang=fr and GA4 guard active (blocked on staging)',
                info['lang'] == 'fr' and info['gaActive'] is False and not reqs and info['bodyLen'] > 2500, info)
            rec('Tab 4 Progress & Badges localized in French', 'Progrès' in info['tab4'], info['tab4'])

            # Open reader on Genèse 1 and verify French LSG text loads
            await pg.click('[data-tab="timeline"]')
            await pg.wait_for_timeout(800)
            rb = pg.locator('.rdr-open').first
            await rb.scroll_into_view_if_needed()
            await rb.click()
            await pg.wait_for_timeout(2500)
            rdr_txt = await pg.evaluate("() => (document.querySelector('.rdr-body') || {}).innerText || ''")
            rec('In-site reader loads Genesis 1 in French (Louis Segond 1910)', 'Au commencement, Dieu créa' in rdr_txt, rdr_txt[:140])

            # Test ?ga_debug=1 activates GA4 and emits tts_lang = 'fr'
            ctx2 = await b.new_context(viewport={'width': 1280, 'height': 900})
            pg2 = await ctx2.new_page()
            reqs2 = []
            async def route2(r):
                u = r.request.url
                if 'googletagmanager.com' in u or 'google-analytics.com' in u:
                    reqs2.append(u); await r.abort()
                else:
                    await r.continue_()
            await pg2.route('**/*', route2)
            await pg2.goto(f'http://127.0.0.1:{port}/preview/fr/index.html?ga_debug=1', wait_until='domcontentloaded')
            await pg2.wait_for_timeout(1000)
            await pg2.click('[data-tab="progress"]')
            await pg2.wait_for_timeout(400)
            ga_st = await pg2.evaluate("() => ({ active: window.__ttsGaActive, dl: (window.dataLayer || []).map(a => Array.from(a)) })")
            tab_ev = [a for a in ga_st['dl'] if len(a) >= 3 and a[0] == 'event' and a[1] == 'tts_tab_view']
            rec('?ga_debug=1 activates GA4 and emits tts_tab_view with tts_lang="fr"',
                ga_st['active'] is True and len(reqs2) >= 1 and any(e[2].get('tts_lang') == 'fr' for e in tab_ev),
                (ga_st['active'], len(reqs2), tab_ev[:2]))
            rec('No uncaught page errors on /preview/fr/', not errs, errs[:3])

            # Live /fr/ answers HTTP 200 and renders (GA4 requests blocked)
            ctx3 = await b.new_context(viewport={'width': 1280, 'height': 900})
            pg3 = await ctx3.new_page(); errs3 = []
            async def route3(r):
                u = r.request.url
                if 'googletagmanager.com' in u or 'google-analytics.com' in u or 'fbevents.js' in u:
                    await r.abort()
                elif 'supabase.co' in u and r.request.method != 'GET':
                    await r.abort()
                else:
                    await r.continue_()
            await pg3.route('**/*', route3)
            pg3.on('pageerror', lambda e: errs3.append(str(e)))
            lvh = rd('fr', 'index.html')
            resp = await pg3.goto(f'http://127.0.0.1:{port}/fr/index.html', wait_until='domcontentloaded')
            await pg3.wait_for_timeout(1200)
            li = await pg3.evaluate("() => ({ lang: document.documentElement.lang, canon: (document.querySelector('link[rel=canonical]') || {}).href, bodyLen: document.body.innerText.length, noindex: !!document.querySelector('meta[name=robots][content*=noindex]'), ga: window.__ttsGaActive, sub: (document.querySelector('.fn-scr-sub') || {}).textContent || '' })")
            rec('Live /fr/ returns HTTP 200 with lang=fr, canonical /fr/, no noindex, GA4 G-57PV7EMGG4 present (localhost keeps GA4 off)',
                resp is not None and resp.status == 200 and li['lang'] == 'fr' and li['canon'] == 'https://theologytimeline.com/fr/' and not li['noindex'] and li['ga'] is False and 'G-57PV7EMGG4' in lvh and li['bodyLen'] > 2500,
                (resp.status if resp else None, li))
            rec('Live /fr/ search sub-label is French', 'verset, chapitre ou mot' in li['sub'] and 'Maccabées' in li['sub'], li['sub'])
            rec('No uncaught page errors on live /fr/', not errs3, errs3[:3])
            await b.close()
    finally:
        srv.shutdown()

    print(f'SUMMARY: {len(FAIL)} failures')
    sys.exit(1 if FAIL else 0)

if __name__ == '__main__':
    asyncio.run(main())
