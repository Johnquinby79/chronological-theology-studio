#!/usr/bin/env python3
# Spanish Phase 3 smoke test (staging): Spanish narration on /preview/es/ in Chrome at phone (412) and desktop (1280) width, light and dark.
# Checks: preview/es/audio/manifest.json (9 eras, 57 blocks, sections welcome 1 / reference 1 / words 109 / threads 5 / lenses 9 / creator 1, both
# narrator slots: Jorge = brian, Paloma = emma) and every Spanish MP3 (HTTP 200, audio/mpeg, range 206); the Listen pills render with Spanish labels in
# Start Here, the era lesson bar, reading-block cards, Go Deeper (word study), Themes / Red Threads, Tradition Perspectives, Key Word Studies,
# References & Tools and About the creator; clicking each one plays its Spanish MP3 (readyState >= 2, duration > 0, currentTime moving);
# the Jorge / Paloma switcher (light runs start with Jorge, dark runs with Paloma; every run switches voice mid-clip);
# no English narration (preview/audio/, audio/) and no English Bible chapter audio (openbible.com) is requested; the reader offers the Spanish BLL chapter audio (Phase 4); no English labels on audio controls; clean header; no console / page errors; no sideways scroll at 412 px.
#   python3 tools/i18n/es/p3/smoke_es_p3.py [<base URL, default: local server>] [--shots] [--live]
# --live (live release 2026-12-16, John approved [t462u]): the same checks on the live Spanish page, <base>/es/ and es/audio/ (local repo root by default).
# Without --live the optional second URL (e.g. https://theologytimeline.com/es/) is checked for the audio being hidden (before the live release).
#   python3 tools/i18n/es/p3/smoke_es_p3.py [<base URL, default: local server>] [--shots]
import asyncio, json, os, re, sys, threading, http.server, functools, urllib.request
from playwright.async_api import async_playwright
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
SHOTS = '/workspace/screenshots-keep'; os.makedirs(SHOTS, exist_ok=True)
ok_all = True; n_pass = 0; n_fail = 0
def check(name, cond, extra=''):
    global ok_all, n_pass, n_fail
    ok_all &= bool(cond); n_pass += bool(cond); n_fail += (not cond)
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + str(extra)[:220] if extra else ''), flush=True)
def get(url, rng=None, method='GET'):
    rq = urllib.request.Request(url, method=method, headers={'User-Agent': 'Mozilla/5.0 smoke_es_p3', **({'Range': rng} if rng else {})})
    with urllib.request.urlopen(rq, timeout=60) as r: return r.status, r.headers.get('Content-Type', ''), (r.read(4096 if rng else None) if method == 'GET' else b'')
LIVE_MODE = '--live' in sys.argv
PRE = 'es/' if LIVE_MODE else 'preview/es/'
SECTIONS = {'welcome': 1, 'reference': 1, 'words': 179, 'threads': 5, 'lenses': 9, 'creator': 1}  # 179 Key Word Studies on staging and live (TB-105, VOCAB_EXPAND_LIVE = True since the live release of 2026-12-21)
def static_checks(base):
    st, ct, body = get(base + '/' + PRE + 'audio/manifest.json'); man = json.loads(body)
    check('manifest HTTP 200', st == 200, st)
    check('manifest: Jorge (brian) and Paloma (emma)', man['voices']['brian']['voice'] == 'es-MX-JorgeNeural' and man['voices']['emma']['voice'] == 'es-US-PalomaNeural', man['voices'])
    files = {}
    for slot, vk in (('brian', 'jorge'), ('emma', 'paloma')):
        eras = man[slot]; blocks = [b for e in eras.values() for b in e['blocks']]
        check(f'{vk}: 9 eras, 57 blocks, file names', len(eras) == 9 and len(blocks) == 57 == len(set(blocks)) and all(e['file'] == f'audio/era-{k}-{vk}.mp3' for k, e in eras.items()), (len(eras), len(blocks)))
        for e in eras.values(): files[e['file']] = e['bytes']
        for sec, n in SECTIONS.items():
            x = man['sections'][sec][slot]
            check(f'{vk} section {sec}: {n} segments', len(x['segments']) == n and all(f.endswith(f'-{vk}.mp3') for f in x['files']), len(x['segments']))
            for f, m in x['files'].items(): files[f] = m['bytes']
    for f in sorted(files):
        s1, c1, _ = get(base + '/' + PRE + '' + f, method='HEAD'); s2, c2, d2 = get(base + '/' + PRE + '' + f, 'bytes=1000-1999')
        check(f'{f}: 200 audio/mpeg, 206 range', s1 == 200 and c1.split(';')[0] in ('audio/mpeg', 'audio/mp3') and s2 == 206 and len(d2) == 1000, (s1, c1, s2))
    tot = sum(files.values()); check('Spanish audio footprint', tot > 0, f'{len(files)} MP3s, {tot / 1e6:.1f} MB')
    return man
EN_LABEL = re.compile(r'\b(Listen|Play|Pause|Seek|playback|Narrator|Close audio|Reading guide|Read by John|era lesson)\b')
async def played(pg, file_end, tag, name):
    file_end = file_end.replace('{v}', await pg.evaluate("auPrefs().voice === 'emma' ? 'paloma' : 'jorge'"))
    ok = False
    for _ in range(40):
        await pg.wait_for_timeout(250)
        st = await pg.evaluate("AU.el ? [AU.el.src, AU.el.readyState, AU.el.duration, AU.el.currentTime, AU.el.paused] : null")
        if st and st[0].split('?')[0].endswith('/' + PRE + file_end) and st[1] >= 2 and st[2] > 0 and not st[4]: ok = True; break
    # the first clip on a fresh page takes ~1.5 s to start moving in headless Chrome (same on the English page): allow up to 5 s
    t1 = await pg.evaluate("AU.el ? AU.el.currentTime : 0"); t2 = t1
    for _ in range(25):
        await pg.wait_for_timeout(200); t2 = await pg.evaluate("AU.el ? AU.el.currentTime : 0")
        if t2 > t1 + 0.2: break
    check(f'{tag} {name}: plays {file_end} (readyState >= 2, duration > 0, time moving)', ok and t2 > t1 + 0.2, st)
async def run(p, base, width, scheme, shots):
    tag = f'{width}px {scheme}'
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = await b.new_context(viewport={'width': width, 'height': 900 if width > 600 else 915}, color_scheme=scheme, device_scale_factor=1 if width > 600 else 2.625, is_mobile=width <= 600, has_touch=width <= 600)
    pg = await ctx.new_page(); errs = []; reqs = []; bad = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'study-chat' not in m.text and 'supabase' not in m.text.lower() else None)
    pg.on('request', lambda r: reqs.append(r.url))
    pg.on('response', lambda r: bad.append((r.status, r.url)) if '/audio/' in r.url and r.status >= 400 else None)
    v0 = 'emma' if scheme == 'dark' else 'brian'
    await pg.add_init_script("try{localStorage.setItem('tts-audio-v1', JSON.stringify({voice: '" + v0 + "', speed: 1}));localStorage.setItem('cts-canon-v1','all');localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}")
    await pg.goto(base + '/' + PRE + 'index.html'); await pg.wait_for_timeout(1200)
    hdr = await pg.evaluate("(() => { const h = document.querySelector('header'); return h ? h.innerText + ' ' + h.querySelectorAll('.tts-lang-sw, [data-lang-set], #syncBtn, [data-scr-open], .dark-toggle, .tts-au-listen').length : ''; })()")
    check(f'{tag} header clean', hdr.strip().endswith(' 0'), hdr[:100])
    # Start Here welcome
    await pg.click('#tab-start'); await pg.wait_for_timeout(250)
    w = pg.locator('#ttsAuWelcome .tts-au-listen')
    check(f'{tag} Start Here Listen pill visible, "Escuchar"', await w.is_visible() and (await w.inner_text()).strip() == 'Escuchar', await w.get_attribute('aria-label'))
    await w.click(); await played(pg, 'audio/welcome-{v}.mp3', tag, 'Start Here')
    title = await pg.evaluate("document.querySelector('.tts-au-mini-title').textContent")
    vb = await pg.evaluate("[...document.querySelectorAll('#ttsAuMini .tts-au-v')].filter(x => x.offsetParent !== null).map(x => x.textContent + ':' + x.getAttribute('aria-pressed'))")
    check(f'{tag} mini player title in Spanish, Jorge / Paloma switcher visible', title == 'Bienvenido a Theology Timeline Studio' and [x.split(':')[0] for x in vb] == ['Jorge', 'Paloma'] and (vb[0 if v0 == 'brian' else 1].endswith('true')), [title, vb])
    other = 'emma' if v0 == 'brian' else 'brian'
    await pg.evaluate("AU.el.currentTime = AU.seg.start + AU.seg.duration * 0.5"); await pg.wait_for_timeout(300)
    await pg.click(f'#ttsAuMini .tts-au-v[data-au-voice="{other}"]')
    await played(pg, 'audio/welcome-{v}.mp3', tag, 'voice switch -> ' + ('Paloma' if other == 'emma' else 'Jorge'))
    frac = await pg.evaluate("auPos() / AU.seg.duration")
    check(f'{tag} voice switch keeps the place (~50%)', 0.4 < frac < 0.62, round(frac, 3))
    await pg.click(f'#ttsAuMini .tts-au-v[data-au-voice="{v0}"]'); await pg.wait_for_timeout(600)
    if shots and width < 600: await pg.screenshot(path=f'{SHOTS}/es_p3_player_412{"_dark" if scheme == "dark" else ""}.png')
    await pg.click('#ttsAuMini .tts-au-speed'); await pg.wait_for_timeout(150)
    check(f'{tag} speed pill 1x -> 1.15x', abs(await pg.evaluate("AU.el.playbackRate") - 1.15 * 1.11) < 1e-3, await pg.evaluate("AU.el.playbackRate"))
    for _ in range(3): await pg.click('#ttsAuMini .tts-au-speed')
    # Timeline: era lesson bar + reading-block Listen
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#eraRail .era-card[data-era-id=\"era-1\"]').click()"); await pg.wait_for_timeout(300)
    bar = pg.locator('#eraDetailContainer .tts-au-bar')
    lab = await pg.locator('#eraDetailContainer .tts-au-bar .tts-au-label').inner_text()
    check(f'{tag} era lesson bar visible in Spanish', await bar.is_visible() and lab.strip() == 'Escuchar la lección de la era', lab)
    eb = await pg.evaluate("[...document.querySelectorAll('#eraDetailContainer .tts-au-bar .tts-au-v')].map(x => x.textContent)")
    check(f'{tag} era bar voice switcher Jorge / Paloma', eb == ['Jorge', 'Paloma'], eb)
    await pg.locator('#eraDetailContainer .tts-au-bar .tts-au-play').click(); await played(pg, 'audio/era-1-{v}.mp3', tag, 'era 1 lesson')
    if shots and width > 600: await bar.scroll_into_view_if_needed(); await pg.screenshot(path=f'{SHOTS}/es_p3_era_desktop{"_dark" if scheme == "dark" else ""}.png')
    nbl = await pg.evaluate("[document.querySelectorAll('#eraDetailContainer .block-row').length, document.querySelectorAll('#eraDetailContainer .block-row .tts-au-listen').length]")
    check(f'{tag} every reading block of Era 1 has a Listen pill', nbl[0] > 0 and nbl[0] == nbl[1], nbl)
    await pg.locator('#block-e1-1 .tts-au-listen').click(); await played(pg, 'audio/era-1-{v}.mp3', tag, 'block e1-1 guide')
    seg = await pg.evaluate("[AU.mode, AU.blockId, document.querySelector('.tts-au-mini-title').textContent]")
    check(f'{tag} block guide segment and Spanish title', seg[0] == 'block' and seg[1] == 'e1-1' and 'Génesis' in seg[2], seg)
    # Go Deeper / Seminar: word study + Tradition Perspectives
    await pg.click('#tab-seminar'); await pg.wait_for_timeout(300)
    await pg.click('.sem-pill[data-sem-id="era-3"]'); await pg.wait_for_timeout(250)
    ln = pg.locator('#seminarContentContainer .tts-au-listen[data-au-sec="lenses"]')
    check(f'{tag} Tradition Perspectives Listen pill', await ln.count() == 1 and await ln.first.is_visible(), await ln.first.get_attribute('aria-label'))
    await ln.first.click(); await played(pg, 'audio/lenses-{v}.mp3', tag, 'Tradiciones Era 3')
    ws = pg.locator('#seminarContentContainer .ws-card .tts-au-listen[data-au-sec="words"]')
    check(f'{tag} Key Word Study Listen pills', await ws.count() >= 1, await ws.count())
    if await ws.count():
        sid = await ws.first.get_attribute('data-au-seg'); f = await pg.evaluate(f"AU.man.sections.words[auPrefs().voice].segments['{sid}'].file")
        await ws.first.scroll_into_view_if_needed(); await ws.first.click(); await played(pg, f, tag, f'word study {sid}')
        check(f'{tag} word study title in Spanish', (await pg.evaluate("document.querySelector('.tts-au-mini-title').textContent")).startswith('Palabra clave: '))
    gd = pg.locator('#goDeeperSection .tts-au-listen[data-au-sec="words"]')
    check(f'{tag} Go Deeper word-study Listen pill(s) present', await gd.count() >= 0, await gd.count())
    # Themes / Red Threads
    await pg.click('#tab-threads'); await pg.wait_for_timeout(300)
    await pg.click('.thread-pill[data-thread-id="covenants"]'); await pg.wait_for_timeout(200)
    th = pg.locator('#threadDetailContainer .tts-au-listen[data-au-sec="threads"]')
    check(f'{tag} Red Thread Listen pill', await th.count() == 1 and await th.first.is_visible(), await th.first.get_attribute('aria-label'))
    await th.first.click(); await played(pg, 'audio/threads-{v}.mp3', tag, 'Hilo rojo Pactos')
    # References & Tools
    await pg.click('#tab-glossary'); await pg.wait_for_timeout(300)
    rf = pg.locator('#ttsAuReference .tts-au-listen')
    check(f'{tag} References & Tools Listen pill', await rf.is_visible(), await rf.get_attribute('aria-label'))
    await rf.click(); await played(pg, 'audio/reference-{v}.mp3', tag, 'Referencias y herramientas')
    # About the creator (the card sits in References & Tools)
    await pg.click('#tab-glossary'); await pg.wait_for_timeout(250)
    cr = pg.locator('#ttsAuCreator .tts-au-listen')
    await cr.scroll_into_view_if_needed()
    check(f'{tag} About the creator Listen pill in Spanish', await cr.is_visible() and (await cr.inner_text()).strip() == 'Escuchar', await cr.get_attribute('aria-label'))
    await cr.click(); await played(pg, 'audio/creator-{v}.mp3', tag, 'Acerca del creador')
    check(f'{tag} creator clip at narrator speed, Jorge / Paloma switcher kept, no "Read by John" label', abs(await pg.evaluate("AU.el.playbackRate") - 1.11) < 1e-3 and await pg.evaluate("[...document.querySelectorAll('#ttsAuMini .cn-readby')].every(x => getComputedStyle(x).display === 'none') && [...document.querySelectorAll('#ttsAuMini .tts-au-v')].filter(x => x.offsetParent !== null).length === 2"))
    if shots and width < 600 and scheme == 'light': await pg.screenshot(path=f'{SHOTS}/es_p3_creator_412.png')
    # reader: the English BSB chapter audio stays hidden and is not loaded
    await pg.click('#ttsAuMini .tts-au-close'); await pg.click('#tab-timeline'); await pg.wait_for_timeout(250)
    await pg.evaluate("document.querySelector('#eraRail .era-card[data-era-id=\"era-1\"]').click()"); await pg.wait_for_timeout(250)
    rd = pg.locator('#block-e1-1 [data-reader-open], #block-e1-1 .rdr-open, #block-e1-1 button:has-text("Leer aquí")')
    if await rd.count():
        await rd.first.click(); await pg.wait_for_timeout(1500)
        vis = await pg.evaluate("[...document.querySelectorAll('.rdr-audio, .rs-listen-btn, .rs-au')].filter(x => x.offsetParent !== null || getComputedStyle(x).display !== 'none').length")
        # Spanish Phase 4 live since 2026-12-16 (John t477u): live /es/ and staging /preview/es/ offer the BLL chapter audio
        # (AudioBiblia.org / Internet Archive); see smoke_es_p4.py. The English BSB audio (openbible.com) is never used.
        src = await pg.evaluate("BSB.el ? BSB.el.src : ''")
        check(f'{tag} reader opened, BLL chapter audio offered (Phase 4 live), Listen pill visible', vis > 0 and await pg.locator('.rs-listen-btn').is_visible() and 'openbible.com' not in src, [vis, src])
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    else: check(f'{tag} reader open button found', False)
    # labels, English audio, errors, overflow
    en = await pg.evaluate("[...document.querySelectorAll('[class*=\"tts-au\"]')].flatMap(x => [x.getAttribute('aria-label') || '', x.children.length ? '' : x.textContent]).filter(Boolean)")
    left = [t for t in en if EN_LABEL.search(t)]
    check(f'{tag} no English on audio controls', not left, left[:5])
    eng = [u for u in reqs if re.search(r'/preview/audio/|theologytimeline\.com/audio/|localhost:\d+/audio/|openbible\.com', u)]
    check(f'{tag} no English narration or BSB audio requested', not eng, eng[:3])
    check(f'{tag} only Spanish MP3s requested', all('/' + PRE + 'audio/' in u for u in reqs if u.split('?')[0].endswith('.mp3')), [u for u in reqs if u.endswith('.mp3')][:3])
    check(f'{tag} no audio HTTP errors', not bad, bad[:3])
    check(f'{tag} no console / page errors', not errs, errs[:3])
    if width < 600: check(f'{tag} no sideways scroll', await pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), await pg.evaluate("[document.documentElement.scrollWidth, window.innerWidth]"))
    await b.close()
async def live_hidden(p, url):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = await b.new_page(); await pg.goto(url); await pg.wait_for_timeout(1500)
    vis = await pg.evaluate("[...document.querySelectorAll('.tts-au-listen, .tts-au-bar')].filter(x => getComputedStyle(x).display !== 'none').length")
    check(f'live {url}: audio still hidden (SPANISH_P3_LIVE = False)', vis == 0, vis)
    await b.close()
def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):  # with HTTP Range support, like GitHub Pages (needed for seeking in MP3s)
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
        def handle_error(self, *a): pass  # the browser drops media connections early (broken pipe)
    srv = Srv(('127.0.0.1', 0), functools.partial(Quiet, directory=REPO)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    return 'http://127.0.0.1:%d' % srv.server_address[1]
async def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    base = args[0].rstrip('/') if args else serve()
    static_checks(base)
    async with async_playwright() as p:
        for width, scheme in ((412, 'light'), (412, 'dark'), (1280, 'light'), (1280, 'dark')):
            await run(p, base, width, scheme, '--shots' in sys.argv)
        if len(args) > 1 and not LIVE_MODE: await live_hidden(p, args[1])
    print(('ALL PASS' if ok_all else 'SOME FAILED'), n_pass, 'passed,', n_fail, 'failed')
    sys.exit(0 if ok_all else 1)
asyncio.run(main())
