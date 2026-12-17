#!/usr/bin/env python3
# Spanish Phase 4 smoke test: BLL Bible chapter audio in the Scripture reader on /preview/es/ (or live /es/ with --live, since the 2026-12-16 live release, John t477u) in Chrome, phone (412) and desktop (1280), light and dark.
# Checks: SPANISH_P4_LIVE = True and live /es/ has the Phase 4 BLL reader chapter audio; the Internet Archive fallback map in the page equals a fresh mapping
# built from the real IA metadata (https://archive.org/metadata/01-genesis-audio-completo), 66 books / 1,189 chapters, every IA file present;
# every one of the 1,189 AudioBiblia.org chapter URLs answers 200/206 audio (HEAD); live playback + seek of Genesis 1 (GEN01), Psalm 23 (PSA023) and
# John 1 (JHN01) from AudioBiblia.org at 1x, Spanish labels, no narrator menu, attribution line; speed button; chapter-pill switching; next-chapter
# auto-advance; simulated AudioBiblia.org failure (Playwright route abort) falls back once to the exact IA file and keeps playing (also mid-chapter,
# keeping the position); both sources failing shows the Spanish error once (no loop); Sabiduría, 1 Macabeos, 1 Enoc and 2 Enoc show the Spanish note
# without a Listen pill or player; zero requests to openbible.com or English /audio/; no console / page errors; no sideways scroll at 412 px.
#   python3 tools/i18n/es/p4/smoke_es_p4.py [<base URL, default: local server>] [--shots] [--no-head] [--live-es=<url of live /es/>] [--live]
# --live: run every browser check on <base>/es/ (local repo root by default; pass https://theologytimeline.com to check the deployed live page).
import asyncio, json, os, re, sys, threading, http.server, functools, urllib.request, urllib.parse, glob, unicodedata, concurrent.futures as cf
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
SHOTS = '/workspace/screenshots-keep'; os.makedirs(SHOTS, exist_ok=True)
ok_all = True; n_pass = 0; n_fail = 0
def check(name, cond, extra=''):
    global ok_all, n_pass, n_fail
    ok_all &= bool(cond); n_pass += bool(cond); n_fail += (not cond)
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + str(extra)[:240] if extra else ''), flush=True)
UA = {'User-Agent': 'Mozilla/5.0 smoke_es_p4'}
def fetch(url, method='GET', rng=None):
    rq = urllib.request.Request(url, method=method, headers={**UA, **({'Range': rng} if rng else {})})
    with urllib.request.urlopen(rq, timeout=90) as r: return r.status, r.headers.get('Content-Type', ''), r.geturl(), (r.read() if method == 'GET' else b'')
NOTE = 'El audio de capítulos en español cubre los 66 libros canónicos y aún no está disponible para este libro.'
ERRTXT = 'No se pudo cargar el audio de este capítulo.'
AB = 'https://audiobiblia.org/spabll_ab/'; IA = 'https://archive.org/download/01-genesis-audio-completo/'
ARGS = sys.argv[1:]
LIVE_ES = next((a.split('=', 1)[1] for a in ARGS if a.startswith('--live-es=')), None)
LIVE_MODE = '--live' in ARGS  # live release 2026-12-16 (John t477u): the browser checks run on live /es/
PAGE = '/es/index.html' if LIVE_MODE else '/preview/es/index.html'

def expected_map():
    meta = json.loads(fetch('https://archive.org/metadata/01-genesis-audio-completo')[3])
    files = [unicodedata.normalize('NFC', f['name']) for f in meta['files'] if f.get('format') == 'MPEG-4 Audio']
    key = lambda s: re.sub(r'[\s_]+', '', unicodedata.normalize('NFC', s)).lower()
    idx = {}
    for n in files:
        m = re.match(r'^(\d+)[_ ]?(.*?)[_ ]?(\d+)\.m4a$', n); idx.setdefault(key(m.group(2)), {})[int(m.group(3))] = n
    books = {}
    for f in glob.glob(os.path.join(REPO, 'preview', 'es', 'scripture', '*.json')):
        for slug, b in json.load(open(f, encoding='utf-8'))['books'].items(): books[slug] = b
    return meta, files, idx, key, books

def static_checks(base, page_html):
    bp = open(os.path.join(REPO, 'tools', 'build_preview.py'), encoding='utf-8').read()
    check('SPANISH_P4_LIVE = True in tools/build_preview.py (live release)', re.search(r'^SPANISH_P4_LIVE = True\b', bp, re.M) is not None)
    m = re.search(r'const ES4_MAP = (\{.*?\});\n', page_html)
    check('staging page carries the BLL chapter audio map', m is not None)
    pm = json.loads(m.group(1)) if m else {}
    meta, files, idx, key, books = expected_map()
    check('Internet Archive item is public domain', meta['metadata'].get('licenseurl') == 'https://creativecommons.org/publicdomain/mark/1.0/', meta['metadata'].get('licenseurl'))
    canon = [s for s in books if s in pm]
    okb = 0; okc = 0; bad = []; used = set()
    for slug, (code, ia) in pm.items():
        b = books.get(slug); chs = sorted(int(c) for c in b['chapters']) if b else []
        exp = [idx.get(key(b['book']), {}).get(c) for c in chs] if b else []
        if b and b['tr'] == 'BLL' and len(ia) == len(chs) and ia == exp and None not in exp: okb += 1; okc += len(chs); used.update(ia)
        else: bad.append(slug)
    check('IA fallback map: 66 books / 1,189 chapters equal the real IA metadata, one-to-one', len(pm) == 66 and okb == 66 and okc == 1189 and len(used) == 1189 and used == set(files) and not bad, (len(pm), okb, okc, len(used), len(files), bad[:5]))
    repo_map = json.load(open(os.path.join(HERE, 'bll_audio_map.json'), encoding='utf-8'))['books']
    check('tools/i18n/es/p4/bll_audio_map.json matches the page map', {s: [v['ab'], v['ia']] for s, v in repo_map.items()} == pm)
    # AudioBiblia.org: every chapter URL
    urls = []
    for slug, (code, ia) in pm.items():
        for c in range(1, len(ia) + 1): urls.append((slug, c, AB + code + str(c).zfill(3 if code == 'PSA' else 2) + '.m4a'))
    check('AudioBiblia.org URLs: 1,189 distinct chapter URLs built', len(urls) == 1189 and len({u for _, _, u in urls}) == 1189, len(urls))
    for s, c, want in (('genesis', 1, AB + 'GEN01.m4a'), ('psalms', 23, AB + 'PSA023.m4a'), ('john', 1, AB + 'JHN01.m4a')):
        check(f'AudioBiblia.org URL {s} {c} = {want.rsplit("/", 1)[1]}', (s, c, want) in urls)
    if '--no-head' not in ARGS:
        def head(u):
            for _ in range(3):
                try:
                    st, ct, _, _ = fetch(u[2], 'GET', 'bytes=0-0'); return u, st, ct
                except Exception as e: err = e
            return u, str(err), ''
        with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(head, urls))
        badh = [r for r in res if r[1] not in (200, 206) or 'audio' not in r[2]]
        check('AudioBiblia.org: all 1,189 chapter files answer 200/206 audio', not badh, (len(res) - len(badh), badh[:4]))
        ia_urls = [IA + urllib.parse.quote(n) for n in sorted(files)]
        with cf.ThreadPoolExecutor(8) as ex: res2 = list(ex.map(head, [(0, 0, u) for u in ia_urls]))
        bad2 = [r for r in res2 if r[1] not in (200, 206) or 'audio' not in r[2]]
        check('Internet Archive: all 1,189 mapped fallback files answer 200/206 audio', not bad2, (len(res2) - len(bad2), bad2[:4]))
    return pm

ST = "BSB.el ? {src: BSB.el.src, rs: BSB.el.readyState, d: BSB.el.duration, t: BSB.el.currentTime, paused: BSB.el.paused, fb: ES4.fb, failed: ES4.failed, slug: BSB.slug, ch: BSB.ch, rate: BSB.el.playbackRate} : null"
async def wait_playing(pg, host, secs=20):
    st = None
    for _ in range(int(secs * 4)):
        await pg.wait_for_timeout(250); st = await pg.evaluate(ST)
        if st and host in st['src'] and st['rs'] >= 2 and st['d'] > 0 and not st['paused']:
            t1 = st['t']; await pg.wait_for_timeout(1200); st = await pg.evaluate(ST)
            if st['t'] > t1 + 0.3 and not st['paused']: return True, st
    return False, st
async def open_reader(pg, block):
    await pg.evaluate("(b) => { if (reader.el) readerClose(false); readerOpen(b); }", block)
    await pg.wait_for_selector('.rdr-body .rdr-ch', timeout=20000); await pg.wait_for_timeout(500)
async def show_player(pg):
    if await pg.evaluate("!document.querySelector('.rdr-panel').classList.contains('rs-listen')"):
        await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(400)
VIS = "(s) => { const e = document.querySelector(s); return !!e && e.offsetParent !== null && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden'; }"

async def run(p, base, width, scheme, shots, pm):
    tag = f'{width}px {scheme}'
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = await b.new_context(viewport={'width': width, 'height': 900 if width > 600 else 915}, color_scheme=scheme, device_scale_factor=1 if width > 600 else 2.625, is_mobile=width <= 600, has_touch=width <= 600)
    pg = await ctx.new_page(); errs = []; reqs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'study-chat' not in m.text and 'supabase' not in m.text.lower() else None)
    pg.on('request', lambda r: reqs.append(r.url))
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','all');localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}")
    await pg.goto(base + PAGE); await pg.wait_for_timeout(1200)
    # Genesis 1
    await open_reader(pg, 'e1-1')
    check(f'{tag} Genesis: Listen pill visible, "Escuchar capítulo"', await pg.evaluate(VIS, '.rs-listen-btn') and await pg.get_attribute('.rs-listen-btn', 'aria-label') == 'Escuchar capítulo', await pg.get_attribute('.rs-listen-btn', 'aria-label'))
    await show_player(pg)
    ui = await pg.evaluate("""(() => { const q = (s) => document.querySelector(s); return {bar: !!q('.rdr-au-bar'), ch: q('.rdr-au-ch') && q('.rdr-au-ch').textContent, speed: q('.rdr-au-bar .tts-au-speed') && q('.rdr-au-bar .tts-au-speed').textContent,
        nar: [...document.querySelectorAll('.rdr-au-nar')].filter(x => x.offsetParent !== null).length, credit: q('.rdr-au-credit') && q('.rdr-au-credit').innerText.replace(/\\s+/g, ' '), links: [...document.querySelectorAll('.rdr-au-credit a')].map(a => a.href),
        hide: q('.rs-au-hide') && q('.rs-au-hide').textContent, seek: q('.rdr-au-bar .tts-au-seek') && q('.rdr-au-bar .tts-au-seek').getAttribute('aria-label'), play: q('.rdr-au-bar .tts-au-play').getAttribute('aria-label'), src: BSB.el && BSB.el.src, paused: BSB.el && BSB.el.paused}; })()""")
    check(f'{tag} Genesis 1 player: Génesis 1, speed 1×, no narrator menu, not autoplaying, src GEN01.m4a', ui['bar'] and ui['ch'] == 'Génesis 1' and ui['speed'] == '1×' and ui['nar'] == 0 and ui['paused'] and ui['src'] == AB + 'GEN01.m4a', ui)
    check(f'{tag} attribution line with AudioBiblia.org / eBible.org links', ui['credit'] == 'Audio: Santa Biblia libre Latinoamericana (BLL) · AudioBiblia.org / eBible.org · Dominio público' and ui['links'] == ['https://audiobiblia.org/', 'https://ebible.org/'], [ui['credit'], ui['links']])
    check(f'{tag} Spanish labels (play, seek, hide player)', ui['play'] == 'Reproducir el audio del capítulo' and ui['seek'] == 'Posición en el audio del capítulo' and ui['hide'].startswith('Ocultar el reproductor'), [ui['play'], ui['seek'], ui['hide']])
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'audiobiblia.org/spabll_ab/GEN01.m4a')
    check(f'{tag} Genesis 1 plays from AudioBiblia.org at 1×', ok and abs(st['rate'] - 1) < 1e-6 and not st['fb'], st)
    if shots and width < 600 and scheme == 'light': await pg.screenshot(path=f'{SHOTS}/es_p4_reader_audio_412.png')
    if shots and width < 600 and scheme == 'dark': await pg.screenshot(path=f'{SHOTS}/es_p4_reader_audio_412_dark.png')
    if shots and width > 600 and scheme == 'light': await pg.screenshot(path=f'{SHOTS}/es_p4_reader_audio_desktop.png')
    # seek
    await pg.evaluate("(() => { const s = document.querySelector('.rdr-au-bar .tts-au-seek'); s.value = 500; s.dispatchEvent(new Event('input', {bubbles: true})); })()"); await pg.wait_for_timeout(1500)
    st = await pg.evaluate(ST)
    check(f'{tag} seek to the middle works', st['d'] > 0 and abs(st['t'] - st['d'] / 2) < 6, (round(st['t'], 1), round(st['d'], 1)))
    # speed button
    await pg.click('.rdr-au-bar .tts-au-speed'); await pg.wait_for_timeout(300)
    sp = await pg.evaluate("[BSB.el.playbackRate, document.querySelector('.rdr-au-bar .tts-au-speed').textContent]")
    check(f'{tag} speed button 1× -> 1.15×', abs(sp[0] - 1.15) < 1e-6 and sp[1] == '1.15×', sp)
    for _ in range(3): await pg.click('.rdr-au-bar .tts-au-speed'); await pg.wait_for_timeout(150)
    check(f'{tag} speed button back to 1×', abs((await pg.evaluate("BSB.el.playbackRate")) - 1) < 1e-6)
    # chapter pill switching (keeps playing)
    await pg.click('.rdr-pill[data-rdr-ch="2"]')
    ok, st = await wait_playing(pg, 'audiobiblia.org/spabll_ab/GEN02.m4a')
    check(f'{tag} chapter pill 2 switches to GEN02.m4a and keeps playing', ok and (await pg.evaluate("document.querySelector('.rdr-au-ch').textContent")) == 'Génesis 2', st)
    # next-chapter auto-advance
    await pg.evaluate("BSB.el.currentTime = BSB.el.duration - 1.2")
    ok, st = await wait_playing(pg, 'audiobiblia.org/spabll_ab/GEN03.m4a', 25)
    check(f'{tag} end of chapter 2 auto-advances to GEN03.m4a', ok and st['ch'] == 3, st)
    if width < 600: check(f'{tag} no sideways scroll in the reader', await pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1 && document.querySelector('.rdr-panel').scrollWidth <= document.querySelector('.rdr-panel').clientWidth + 1"))
    # Psalm 23
    await open_reader(pg, 'e3-3')
    await pg.evaluate("[...document.querySelectorAll('.rdr-book')].find(x => /Salmo/.test(x.textContent)).click()"); await pg.wait_for_selector('.rdr-body .rdr-ch', timeout=20000); await pg.wait_for_timeout(600)
    await show_player(pg)
    pills = await pg.evaluate("[...document.querySelectorAll('.rdr-pill')].map(x => +x.dataset.rdrCh)")
    if 23 in pills: await pg.click('.rdr-pill[data-rdr-ch="23"]'); await pg.wait_for_timeout(400)
    st = await pg.evaluate(ST)
    check(f'{tag} Psalm 23 loaded: src PSA023.m4a, label Salmo 23', 23 in pills and st['src'] == AB + 'PSA023.m4a' and (await pg.evaluate("document.querySelector('.rdr-au-ch').textContent")) == 'Salmo 23', [pills, st])
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'audiobiblia.org/spabll_ab/PSA023.m4a')
    check(f'{tag} Psalm 23 plays from AudioBiblia.org', ok, st)
    await pg.evaluate("(() => { const s = document.querySelector('.rdr-au-bar .tts-au-seek'); s.value = 600; s.dispatchEvent(new Event('input', {bubbles: true})); })()"); await pg.wait_for_timeout(1500)
    st = await pg.evaluate(ST)
    check(f'{tag} Psalm 23 seek works', st['d'] > 0 and abs(st['t'] - st['d'] * 0.6) < 6, (round(st['t'], 1), round(st['d'], 1)))
    # John 1
    await open_reader(pg, 'e6-1')
    await pg.evaluate("[...document.querySelectorAll('.rdr-book')].find(x => /^Juan/.test(x.textContent)).click()"); await pg.wait_for_selector('.rdr-body .rdr-ch', timeout=20000); await pg.wait_for_timeout(600)
    await show_player(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'audiobiblia.org/spabll_ab/JHN01.m4a')
    check(f'{tag} John 1 plays from AudioBiblia.org', ok and st['slug'] == 'john', st)
    await pg.evaluate("(() => { const s = document.querySelector('.rdr-au-bar .tts-au-seek'); s.value = 400; s.dispatchEvent(new Event('input', {bubbles: true})); })()"); await pg.wait_for_timeout(1500)
    st = await pg.evaluate(ST)
    check(f'{tag} John 1 seek works', st['d'] > 0 and abs(st['t'] - st['d'] * 0.4) < 6, (round(st['t'], 1), round(st['d'], 1)))
    # missing books: deuterocanon and Enoch
    for block, name in (('eb-7', 'Sabiduría'), ('eb-5', '1 Macabeos'), ('e1-2', '1 Enoc'), ('e1-3', '2 Enoc')):
        await open_reader(pg, block); await pg.wait_for_timeout(400)
        r = await pg.evaluate("""(() => { const q = (s) => document.querySelector(s); const vis = %s; const n = q('.es4-note');
            return {title: q('.rdr-title').textContent, listen: vis('.rs-listen-btn'), bar: vis('.rdr-au-bar'), note: n && n.textContent, noteVis: vis('.es4-note'), hide: vis('.rs-au-hide'), slug: BSB.slug}; })()""" % VIS)
        check(f'{tag} {name}: Spanish note shown, no Listen pill, no player', r['title'].startswith(name) and r['note'] == NOTE and r['noteVis'] and not r['listen'] and not r['bar'] and not r['hide'] and r['slug'] is None, r)
        if shots and width < 600 and scheme == 'light' and block == 'eb-7': await pg.screenshot(path=f'{SHOTS}/es_p4_reader_note_412.png')
    eng = [u for u in reqs if re.search(r'openbible\.com/audio|/preview/audio/|theologytimeline\.com/audio/|127\.0\.0\.1:\d+/audio/|localhost:\d+/audio/', u)]
    check(f'{tag} zero requests to openbible.com or English /audio/', not eng, eng[:3])
    check(f'{tag} chapter audio requested only from AudioBiblia.org (primary worked)', any('audiobiblia.org' in u for u in reqs) and not any('archive.org' in u and '.m4a' in urllib.parse.unquote(u) for u in reqs), [u for u in reqs if 'archive.org' in u][:3])
    check(f'{tag} no console / page errors', not errs, errs[:3])
    await b.close()

async def fallback_runs(p, base):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # 1) AudioBiblia.org blocked from the start: Genesis 1 falls back to IA 01_Génesis_01.m4a
    ctx = await b.new_context(viewport={'width': 412, 'height': 915}, is_mobile=True, has_touch=True)
    pg = await ctx.new_page(); errs = []; reqs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text and 'favicon' not in m.text and 'study-chat' not in m.text and 'supabase' not in m.text.lower() else None)
    pg.on('request', lambda r: reqs.append(r.url))
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','all')}catch(e){}")
    blocked = {'on': True}
    async def ab_route(route):
        if blocked['on']: await route.abort()
        else: await route.continue_()
    await pg.route('**://audiobiblia.org/**', ab_route)
    await pg.goto(base + PAGE); await pg.wait_for_timeout(1200)
    await open_reader(pg, 'e1-1'); await show_player(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'archive.org', 25)
    src = urllib.parse.unquote(st['src']) if st else ''
    check('fallback: AudioBiblia.org blocked -> Genesis 1 plays from Internet Archive 01_Génesis_01.m4a', ok and st['fb'] and src.endswith('/01-genesis-audio-completo/01_Génesis_01.m4a'), st)
    await pg.evaluate("(() => { const s = document.querySelector('.rdr-au-bar .tts-au-seek'); s.value = 500; s.dispatchEvent(new Event('input', {bubbles: true})); })()"); await pg.wait_for_timeout(1500)
    st = await pg.evaluate(ST)
    check('fallback: seek works on the Internet Archive copy', st['d'] > 0 and abs(st['t'] - st['d'] / 2) < 6 and not st['paused'], (round(st['t'], 1), round(st['d'], 1)))
    await pg.click('.rdr-pill[data-rdr-ch="3"]')
    ok, st = await wait_playing(pg, 'archive.org', 25)
    nab = len([u for u in reqs if 'audiobiblia.org' in u])
    check('fallback: next chapter tries AudioBiblia.org first, then falls back to IA 01_Génesis_03.m4a', ok and urllib.parse.unquote(st['src']).endswith('01_G%C3%A9nesis_03.m4a'.replace('%C3%A9', 'é')) and nab >= 2, [st, nab])
    check('fallback: no page errors', not errs, errs[:3])
    await ctx.close()
    # 2) mid-chapter failure: AudioBiblia.org works, then the connection drops on a later range request -> IA continues at the same position
    ctx = await b.new_context(viewport={'width': 1280, 'height': 900})
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    state = {'drop': False}
    async def ab_mid(route):
        if state['drop']: await route.abort()
        else: await route.continue_()
    await pg.route('**://audiobiblia.org/**', ab_mid)
    await pg.goto(base + PAGE); await pg.wait_for_timeout(1200)
    await open_reader(pg, 'e1-1'); await show_player(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'audiobiblia.org')
    await pg.evaluate("BSB.el.currentTime = 120"); await pg.wait_for_timeout(1500)
    before = await pg.evaluate(ST)
    state['drop'] = True
    # Chrome buffers a whole chapter ahead, so a dropped connection does not raise an error mid-chapter; fire the media error event instead
    await pg.evaluate("BSB.el.dispatchEvent(new Event('error'))")
    ok2, st = await wait_playing(pg, 'archive.org', 25)
    check('fallback mid-chapter: a media error at ~2:00 switches to the IA copy of the same chapter and resumes near the same spot', ok and ok2 and st['fb'] and st['ch'] == 1 and before['t'] - 1 <= st['t'] <= before['t'] + 8, [before and round(before['t'], 1), st and round(st['t'], 1), st and urllib.parse.unquote(st['src'])])
    check('fallback mid-chapter: no page errors', not errs, errs[:3])
    await ctx.close()
    # 3) both sources fail: Spanish error once, no loop
    ctx = await b.new_context(viewport={'width': 412, 'height': 915}, is_mobile=True, has_touch=True)
    pg = await ctx.new_page(); errs = []; reqs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('request', lambda r: reqs.append(r.url))
    await pg.route('**://audiobiblia.org/**', lambda route: route.abort())
    await pg.route('**archive.org/**', lambda route: route.abort())
    await pg.goto(base + PAGE); await pg.wait_for_timeout(1200)
    await open_reader(pg, 'e1-1'); await show_player(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(6000)
    st = await pg.evaluate(ST); msg = await pg.evaluate("(() => { const m = document.querySelector('.rdr-au-err'); return m && !m.hidden ? m.textContent : null; })()")
    n_ia = len([u for u in reqs if 'archive.org' in u]); n_ab = len([u for u in reqs if 'audiobiblia.org' in u])
    await pg.wait_for_timeout(4000)
    n_ia2 = len([u for u in reqs if 'archive.org' in u]); n_ab2 = len([u for u in reqs if 'audiobiblia.org' in u])
    check('both sources fail: Spanish error shown, playback stopped', st['failed'] and st['paused'] and msg and msg.startswith(ERRTXT), [st, msg])
    check('both sources fail: no retry loop', n_ia == n_ia2 and n_ab == n_ab2 and n_ia <= 2 and n_ab <= 2, (n_ab, n_ia, n_ab2, n_ia2))
    check('both sources fail: no page errors', not errs, errs[:3])
    await ctx.close(); await b.close()

async def live_es_has_p4(p, base):
    url = LIVE_ES or (base + '/es/index.html')
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = await b.new_page(viewport={'width': 412, 'height': 915}); reqs = []
    pg.on('request', lambda r: reqs.append(r.url))
    html = fetch(url)[3].decode('utf-8')
    check(f'live {url}: Phase 4 code present (ES4_MAP, AudioBiblia.org BLL audio)', 'ES4_MAP' in html and 'audiobiblia.org/spabll_ab' in html)
    check(f'live {url}: Credits name the BLL chapter audio from AudioBiblia.org with the Internet Archive backup', 'AudioBiblia.org' in html and '(copia de respaldo en Internet Archive)' in html and 'el audio en español estará disponible próximamente' not in html)
    await pg.goto(url); await pg.wait_for_timeout(1500)
    await pg.evaluate("readerOpen('e1-1')"); await pg.wait_for_selector('.rdr-body .rdr-ch', timeout=20000); await pg.wait_for_timeout(800)
    vis = await pg.evaluate("[...document.querySelectorAll('.rdr-audio, .rs-listen-btn, .rs-au')].filter(x => x.offsetParent !== null || getComputedStyle(x).display !== 'none').length")
    check(f'live {url}: reader offers the BLL chapter audio (Phase 4 live), Listen pill visible', vis > 0 and await pg.locator('.rs-listen-btn').is_visible(), vis)
    eng = [u for u in reqs if re.search(r'openbible\.com/audio|/preview/audio/|theologytimeline\.com/audio/|127\.0\.0\.1:\d+/audio/|localhost:\d+/audio/', u)]
    check(f'live {url}: zero requests to openbible.com or English /audio/', not eng, eng[:3])
    await b.close()

def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def send_head(self):
            rng = self.headers.get('Range'); path = self.translate_path(self.path)
            m = re.match(r'bytes=(\d+)-(\d*)$', rng or '')
            if not m or not os.path.isfile(path): return super().send_head()
            size = os.path.getsize(path); a = int(m.group(1)); b = min(int(m.group(2)) if m.group(2) else size - 1, size - 1)
            if a >= size: self.send_error(416); return None
            f = open(path, 'rb'); f.seek(a); self._left = b - a + 1
            self.send_response(206); self.send_header('Content-type', self.guess_type(path)); self.send_header('Accept-Ranges', 'bytes')
            self.send_header('Content-Range', f'bytes {a}-{b}/{size}'); self.send_header('Content-Length', str(self._left)); self.end_headers()
            return f
        def copyfile(self, src, dst):
            left = getattr(self, '_left', None)
            if left is None: return super().copyfile(src, dst)
            while left > 0:
                buf = src.read(min(65536, left))
                if not buf: break
                dst.write(buf); left -= len(buf)
            self._left = None
    class Srv(http.server.ThreadingHTTPServer):
        def handle_error(self, *a): pass
    srv = Srv(('127.0.0.1', 0), functools.partial(Quiet, directory=REPO)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    return 'http://127.0.0.1:%d' % srv.server_address[1]
async def main():
    args = [a for a in ARGS if not a.startswith('--')]
    base = args[0].rstrip('/') if args else serve()
    page_html = fetch(base + PAGE)[3].decode('utf-8')
    pm = static_checks(base, page_html)
    async with async_playwright() as p:
        for width, scheme in ((412, 'light'), (412, 'dark'), (1280, 'light'), (1280, 'dark')):
            await run(p, base, width, scheme, '--shots' in ARGS, pm)
        await fallback_runs(p, base)
        await live_es_has_p4(p, base)
    print(('ALL PASS' if ok_all else 'SOME FAILED'), n_pass, 'passed,', n_fail, 'failed')
    sys.exit(0 if ok_all else 1)
asyncio.run(main())
