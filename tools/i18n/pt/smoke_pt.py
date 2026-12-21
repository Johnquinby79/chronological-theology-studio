#!/usr/bin/env python3
# Comprehensive smoke, style, reader, audio, and GA4 verification for Brazilian Portuguese staging (/preview/pt/).
#   python3 tools/i18n/pt/smoke_pt.py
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
    h = rd('preview', 'pt', 'index.html')
    rec('HTML lang is pt-BR', '<html lang="pt-BR"' in h)
    rec('Canonical is https://theologytimeline.com/pt/', '<link rel="canonical" href="https://theologytimeline.com/pt/" />' in h)
    rec('og:locale is pt_BR', '<meta property="og:locale" content="pt_BR" />' in h)
    rec('hreflang pt-BR present', 'hreflang="pt-BR"' in h)
    rec('Staging noindex present', 'noindex' in h)
    rec('GA4 Measurement ID G-57PV7EMGG4 present', 'G-57PV7EMGG4' in h)
    rec('Dynamic tts_lang extractor present', "(document.documentElement.lang || 'en').toLowerCase().split('-')[0] || 'en'" in h)
    rec('All 10 GA4 events present', all(ev in h for ev in (
        'tts_tab_view', 'tts_canon_select', 'tts_chapter_open', 'tts_audio_play', 'tts_sync_open',
        'tts_sync_complete', 'tts_community_opt_in', 'tts_badge_earned', 'tts_badge_share', 'tts_ai_ask'
    )))
    rec('Localized Portuguese Google Signals privacy notice present', 'Google Analytics (incluindo o Google Signals)' in h)
    rec('Bible Gateway uses NVT for canonical books', "v0 === 'NLT' ? 'NVT'" in h)
    rec('Footer language switcher includes Português', 'data-lang-set="en">English</a>' in h and 'Português</span>' in h)

    # Check Portuguese scripture bundles
    scr_dir = os.path.join(REPO, 'preview', 'pt', 'scripture')
    bundles = sorted(f for f in os.listdir(scr_dir) if f.endswith('.json'))
    rec('All 10 Portuguese scripture bundles exist (9 canonical + deuterocanon)', len(bundles) == 10, bundles)
    deut = json.load(open(os.path.join(scr_dir, 'deuterocanon.json'), encoding='utf-8'))
    rec('Deuterocanon bundle has 14 books in Portuguese (BPM)', len(deut['books']) == 14 and 'tobit' in deut['books'] and 'wisdom-of-solomon' in deut['books'])

    # Check audio manifest
    au_man_path = os.path.join(REPO, 'preview', 'pt', 'audio', 'manifest.json')
    rec('Portuguese audio manifest exists', os.path.exists(au_man_path))
    if os.path.exists(au_man_path):
        man = json.load(open(au_man_path, encoding='utf-8'))
        rec('Audio manifest has dual pt-BR voices (Antônio + Francisca)',
            man['voices']['brian']['voice'] == 'pt-BR-AntonioNeural' and man['voices']['emma']['voice'] == 'pt-BR-FranciscaNeural',
            man.get('voices'))
        rec('Audio manifest has all 9 eras for both voices', len(man['brian']) == 9 and len(man['emma']) == 9)

    # Check creator card
    rec('Portuguese creator card exists', os.path.exists(os.path.join(REPO, 'preview', 'pt', 'creator', 'index.html')))

    # Style rules on PT translation catalogs: ZERO em dashes or spaced en dashes, ZERO banned phrases
    ban_rx = re.compile(r'sem anúncios|grátis para sempre|gratuito para sempre|no ads|free forever', re.I)
    dash_hits, ban_hits = [], []
    for rel in ('static.json', 'eras.json', 'dict.json', 'dict_p2.json', 'ui.json',
                os.path.join('p2', 'static_auto.json'), os.path.join('p2', 'code_p2.json'), os.path.join('p2', 'strings.json')):
        p = os.path.join(HERE, rel)
        if not os.path.exists(p): continue
        data = json.load(open(p, encoding='utf-8'))
        vals = []
        if isinstance(data, dict):
            vals = [v for v in data.values() if isinstance(v, str)]
            if 'items' in data: vals += [x.get('pt', '') for x in data['items']]
        elif isinstance(data, list):
            vals = [x.get('pt', '') for x in data if isinstance(x, dict)]
        for v in vals:
            if '—' in v or ' – ' in v: dash_hits.append((rel, v[:80]))
            if ban_rx.search(v): ban_hits.append((rel, v[:80]))
    rec('Zero em dashes or sentence en dashes in PT catalogs', not dash_hits, dash_hits[:5])
    rec('Zero banned phrases in PT catalogs', not ban_hits, ban_hits[:5])

    # Check LOCKSCREEN_AUDIO_LIVE untouched
    bp = rd('tools', 'build_preview.py')
    rec('the retired lock-screen audio hook is gone from tools/build_preview.py', 'lockscreen_audio' not in bp)
    rec('PORTUGUESE_LIVE = True (live release 2026-12-21)', re.search(r'^PORTUGUESE_LIVE = True\b', bp, re.M) is not None)
    rec('PORTUGUESE_P4_LIVE = True and VOCAB_EXPAND_LIVE = True (live release 2026-12-21)', re.search(r'^PORTUGUESE_P4_LIVE = True\b', bp, re.M) is not None and re.search(r'^VOCAB_EXPAND_LIVE = True\b', bp, re.M) is not None)
    rec('Live /pt/ exists (live release 2026-12-21)', os.path.exists(os.path.join(REPO, 'pt', 'index.html')))

    for m in ('audio', os.path.join('es', 'audio'), os.path.join('pt', 'audio')):
        man = json.load(open(os.path.join(REPO, m, 'manifest.json'), encoding='utf-8'))
        n = {slot: len(man['sections']['words'][slot]['segments']) for slot in ('brian', 'emma')}
        rec(f'Live {m}/manifest.json has 179 Key Word Studies for both voices', n == {'brian': 179, 'emma': 179}, n)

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
            reqs, errs = [], []
            async def route(r):
                u = r.request.url
                if 'googletagmanager.com' in u or 'google-analytics.com' in u:
                    reqs.append(u); await r.abort()
                else:
                    await r.continue_()
            await pg.route('**/*', route)
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(f'http://127.0.0.1:{port}/preview/pt/index.html', wait_until='domcontentloaded')
            await pg.wait_for_timeout(1200)

            info = await pg.evaluate("""() => ({
                lang: document.documentElement.lang,
                gaActive: window.__ttsGaActive,
                title: document.title,
                tab4: (document.querySelector('[data-tab="progress"]') || {}).textContent || '',
                bodyLen: document.body.innerText.length
            })""")
            rec('Browser renders /preview/pt/ with lang=pt-BR and GA4 guard active (blocked on staging)',
                info['lang'] == 'pt-BR' and info['gaActive'] is False and not reqs and info['bodyLen'] > 2500, info)
            rec('Tab 4 Progress & Badges localized in Portuguese', 'Progresso' in info['tab4'], info['tab4'])

            # Open reader on Gênesis 1 and verify Portuguese BLIVRE text loads
            await pg.click('[data-tab="timeline"]')
            await pg.wait_for_timeout(800)
            rb = pg.locator('.rdr-open').first
            await rb.scroll_into_view_if_needed()
            await rb.click()
            await pg.wait_for_timeout(2500)
            rdr_txt = await pg.evaluate("() => (document.querySelector('.rdr-body') || {}).innerText || ''")
            rec('In-site reader loads Genesis 1 in Portuguese (Bíblia Livre)', 'No princípio criou Deus' in rdr_txt, rdr_txt[:140])

            # Test ?ga_debug=1 activates GA4 and emits tts_lang = 'pt'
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
            await pg2.goto(f'http://127.0.0.1:{port}/preview/pt/index.html?ga_debug=1', wait_until='domcontentloaded')
            await pg2.wait_for_timeout(1000)
            await pg2.click('[data-tab="progress"]')
            await pg2.wait_for_timeout(400)
            ga_st = await pg2.evaluate("() => ({ active: window.__ttsGaActive, dl: (window.dataLayer || []).map(a => Array.from(a)) })")
            tab_ev = [a for a in ga_st['dl'] if len(a) >= 3 and a[0] == 'event' and a[1] == 'tts_tab_view']
            rec('?ga_debug=1 activates GA4 and emits tts_tab_view with tts_lang="pt"',
                ga_st['active'] is True and len(reqs2) >= 1 and any(e[2].get('tts_lang') == 'pt' for e in tab_ev),
                (ga_st['active'], len(reqs2), tab_ev[:2]))
            rec('No uncaught page errors on /preview/pt/', not errs, errs[:3])

            # Live /pt/ answers HTTP 200 and renders (GA4 requests blocked)
            ctx3 = await b.new_context(viewport={'width': 1280, 'height': 900})
            pg3 = await ctx3.new_page(); errs3 = []; ga3 = []
            async def route3(r):
                u = r.request.url
                if 'googletagmanager.com' in u or 'google-analytics.com' in u:
                    ga3.append(u); await r.abort()
                elif 'supabase.co' in u and r.request.method != 'GET':
                    await r.abort()
                else:
                    await r.continue_()
            await pg3.route('**/*', route3)
            pg3.on('pageerror', lambda e: errs3.append(str(e)))
            resp = await pg3.goto(f'http://127.0.0.1:{port}/pt/index.html', wait_until='domcontentloaded')
            await pg3.wait_for_timeout(1200)
            li = await pg3.evaluate("() => ({ lang: document.documentElement.lang, canon: (document.querySelector('link[rel=canonical]') || {}).href, bodyLen: document.body.innerText.length, noindex: !!document.querySelector('meta[name=robots][content*=noindex]') })")
            rec('Live /pt/ returns HTTP 200 with lang=pt-BR, canonical /pt/, no noindex',
                resp is not None and resp.status == 200 and li['lang'] == 'pt-BR' and li['canon'] == 'https://theologytimeline.com/pt/' and not li['noindex'] and li['bodyLen'] > 2500,
                (resp.status if resp else None, li))
            rec('No uncaught page errors on live /pt/', not errs3, errs3[:3])
            await b.close()
    finally:
        srv.shutdown()

    print(f'SUMMARY: {len(FAIL)} failures')
    sys.exit(1 if FAIL else 0)

if __name__ == '__main__':
    asyncio.run(main())
