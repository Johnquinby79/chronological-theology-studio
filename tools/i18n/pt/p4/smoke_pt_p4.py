#!/usr/bin/env python3
# Portuguese Phase 4 smoke test: BPM Bible chapter audio in the Scripture reader on /preview/pt/ in Chrome, phone (412) and desktop (1280), light and dark.
# Checks: PORTUGUESE_P4_LIVE = True, PORTUGUESE_LIVE = True (live release 2026-12-21); the retired lock-screen audio hook stays gone; the page map equals tools/i18n/pt/p4/bpm_audio_map.json
# (80 books / 1,386 chapters: 66 canonical + 14 deuterocanonical); every primary (PublicDomainAudioBibles.com) and backup (Internet Archive) chapter URL answers;
# Genesis 1, Psalm 23, Matthew 1, Revelation 22 and 1 Maccabees 1 play and seek from the primary; Portuguese labels, no narrator menu, attribution;
# speed, chapter pills, next-chapter auto-advance; simulated primary failure falls back once to the Internet Archive copy (also mid-chapter, keeping position);
# both failing shows the Portuguese error once; 1-2 Enoch show the Portuguese note without Listen pill or player; no openbible.com requests;
# GA4 tts_audio_play with tts_lang pt (GA requests blocked); no English player strings; no em/en dashes in the new text; no console / page errors.
#   python3 tools/i18n/pt/p4/smoke_pt_p4.py [<base URL, default: local server>] [--no-head] [--shots]
import asyncio, json, os, re, sys, threading, http.server, functools, urllib.request, urllib.parse, concurrent.futures as cf
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
SHOTS = '/workspace/screenshots-keep'; os.makedirs(SHOTS, exist_ok=True)
ok_all = True; n_pass = 0; n_fail = 0
def check(name, cond, extra=''):
    global ok_all, n_pass, n_fail
    ok_all &= bool(cond); n_pass += bool(cond); n_fail += (not cond)
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + str(extra)[:260] if extra else ''), flush=True)
UA = {'User-Agent': 'Mozilla/5.0 smoke_pt_p4'}
def fetch(url, method='GET', rng=None):
    rq = urllib.request.Request(url, method=method, headers={**UA, **({'Range': rng} if rng else {})})
    with urllib.request.urlopen(rq, timeout=90) as r: return r.status, r.headers.get('Content-Type', ''), r.geturl(), (r.read() if method == 'GET' else b'')
NOTE = 'O áudio dos capítulos em português cobre os 66 livros canônicos e os livros deuterocanônicos. Ainda não está disponível para este livro.'
ERRTXT = 'Não foi possível carregar o áudio deste capítulo.'
PD = 'https://publicdomainaudiobibles.com/content/mp3/PORBSL/'
IA = 'https://archive.org/download/biblia-portugues-do-brazilonline-mp3/A%20B%C3%ADblia%20Sagrada%20em%20portugu%C3%AAs%20do%20Brasil/'
ARGS = sys.argv[1:]
PAGE = '/preview/pt/index.html'
q = urllib.parse.quote

def static_checks(page_html):
    bp = open(os.path.join(REPO, 'tools', 'build_preview.py'), encoding='utf-8').read()
    for flag in ('PORTUGUESE_P4_LIVE', 'PORTUGUESE_LIVE'):
        check(flag + ' = True in tools/build_preview.py (live release 2026-12-21)', re.search(r'^' + flag + r' = True\b', bp, re.M) is not None)
    check('the retired lock-screen audio hook is gone from tools/build_preview.py', 'lockscreen_audio' not in bp)
    m = re.search(r'const PT4_MAP = (\{.*?\});\n', page_html)
    check('staging page carries the BPM chapter audio map', m is not None)
    pm = json.loads(m.group(1)) if m else {}
    rm = json.load(open(os.path.join(HERE, 'bpm_audio_map.json'), encoding='utf-8'))['books']
    check('tools/i18n/pt/p4/bpm_audio_map.json matches the page map', {s: [v['zip'], v['files'], v['tr']] for s, v in rm.items()} == pm)
    nch = sum(len(v[1]) for v in pm.values())
    check('map: 80 books / 1,386 chapters (66 canonical BLIVRE + 14 deuterocanonical BPM)', len(pm) == 80 and nch == 1386 and sum(1 for v in pm.values() if v[2] == 'BLIVRE') == 66 and sum(1 for v in pm.values() if v[2] == 'BPM') == 14, (len(pm), nch))
    check('no request path to openbible.com in the Portuguese reader player code', "pt4Set(a, pt4PdUrl(BSB.slug, ch), play, 0)" in page_html and 'return;  // Portuguese page: the Bible chapter audio is English' not in page_html)
    for bad in ('Play chapter audio', 'Seek in chapter audio', 'rs-au-hide">Hide player', 'Human audio: Berean', 'Human BSB audio covers'):  # the English words "Hide player" survive only inside a code comment
        check('no English player string: ' + bad, bad not in page_html)
    new_texts = re.findall(r'(?:pt4-note">|rdr-au-credit">)([^<]*(?:<a[^>]*>[^<]*</a>[^<]*)*)', page_html) + [NOTE, ERRTXT]
    check('no em/en dash in the new Portuguese player text', not any(('\u2014' in t or ' \u2013 ' in t) for t in new_texts), [t for t in new_texts if '\u2014' in t or ' \u2013 ' in t][:2])
    if '--no-head' not in ARGS:
        prim = [(s, c, PD + q(f)) for s, v in pm.items() for c, f in enumerate(v[1], 1)]
        back = [(s, c, IA + q(v[0]) + '/' + q(f)) for s, v in pm.items() for c, f in enumerate(v[1], 1)]
        def head(u):
            err = ''
            for _ in range(4):
                try:
                    st, ct, _, _ = fetch(u[2], 'GET', 'bytes=0-0'); return u, st, ct
                except Exception as e: err = str(e)
            return u, err, ''
        with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(head, prim))
        bad = [r for r in res if r[1] not in (200, 206) or 'audio' not in r[2]]
        check('PublicDomainAudioBibles.com: all 1,386 chapter files answer 200/206 audio', not bad, (len(res) - len(bad), bad[:3]))
        with cf.ThreadPoolExecutor(3) as ex: res2 = list(ex.map(head, back))
        bad2 = [r for r in res2 if r[1] not in (200, 206) or not ('audio' in r[2] or 'octet-stream' in r[2])]
        check('Internet Archive: all 1,386 backup chapter files answer 200/206 (audio/mpeg or octet-stream)', not bad2, (len(res2) - len(bad2), bad2[:3]))
    return pm

ST = "BSB.el ? {src: decodeURIComponent(BSB.el.src), rs: BSB.el.readyState, d: BSB.el.duration, t: BSB.el.currentTime, paused: BSB.el.paused, fb: PT4.fb, failed: PT4.failed, slug: BSB.slug, ch: BSB.ch, rate: BSB.el.playbackRate} : null"
async def wait_playing(pg, part, secs=25):
    st = None
    for _ in range(int(secs * 4)):
        await pg.wait_for_timeout(250); st = await pg.evaluate(ST)
        if st and part in st['src'] and st['rs'] >= 2 and st['d'] > 0 and not st['paused']:
            t1 = st['t']; await pg.wait_for_timeout(1200); st = await pg.evaluate(ST)
            if st['t'] > t1 + 0.3 and not st['paused']: return True, st
    return False, st
async def open_reader(pg, block):
    await pg.evaluate("(b) => { if (reader.el) readerClose(false); readerOpen(b); }", block)
    await pg.wait_for_selector('.rdr-body .rdr-ch', timeout=20000); await pg.wait_for_timeout(500)
async def show_player(pg):
    if await pg.evaluate("!document.querySelector('.rdr-panel').classList.contains('rs-listen')"):
        await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(400)
async def pick_book(pg, rx):
    await pg.evaluate("(rx) => { const b = [...document.querySelectorAll('.rdr-book')].find(x => new RegExp(rx).test(x.textContent)); if (b) b.click(); }", rx)
    await pg.wait_for_selector('.rdr-body .rdr-ch', timeout=20000); await pg.wait_for_timeout(600)
VIS = "(s) => { const e = document.querySelector(s); return !!e && e.offsetParent !== null && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden'; }"
async def seek(pg, v):
    await pg.evaluate("(v) => { const s = document.querySelector('.rdr-au-bar .tts-au-seek'); s.value = v; s.dispatchEvent(new Event('input', {bubbles: true})); }", v); await pg.wait_for_timeout(1500)
    return await pg.evaluate(ST)
def pdurl(pm, slug, ch): return PD + q(pm[slug][1][ch - 1])

async def run(p, base, width, scheme, pm):
    tag = f'{width}px {scheme}'
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = await b.new_context(viewport={'width': width, 'height': 900 if width > 600 else 915}, color_scheme=scheme, device_scale_factor=1 if width > 600 else 2.625, is_mobile=width <= 600, has_touch=width <= 600)
    pg = await ctx.new_page(); errs = []; reqs = []; ga = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'study-chat' not in m.text and 'supabase' not in m.text.lower() else None)
    pg.on('request', lambda r: reqs.append(r.url))
    async def ga_route(route):
        u = route.request.url; body = route.request.post_data or ''
        ga.append(u + ' ' + body); await route.abort()
    await pg.route(re.compile(r'google-analytics\.com|analytics\.google\.com|googletagmanager\.com/g/collect'), ga_route)
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','all');localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}")
    await pg.add_init_script("window.__ev=[];const _g=window.gtag;window.ttsTrack_seen=0;")
    await pg.goto(base + PAGE); await pg.wait_for_timeout(1200)
    await pg.evaluate("(() => { const o = window.ttsTrack; window.__ev = []; window.ttsTrack = function (n, p) { window.__ev.push([n, p]); return o && o.apply(this, arguments); }; })()")
    # Genesis 1
    await open_reader(pg, 'e1-1')
    check(f'{tag} Genesis: Listen pill visible, Portuguese aria label', await pg.evaluate(VIS, '.rs-listen-btn') and await pg.get_attribute('.rs-listen-btn', 'aria-label') == 'Ouvir o áudio do capítulo', await pg.get_attribute('.rs-listen-btn', 'aria-label'))
    await show_player(pg)
    ui = await pg.evaluate("""(() => { const q = (s) => document.querySelector(s); return {bar: !!q('.rdr-au-bar'), ch: q('.rdr-au-ch') && q('.rdr-au-ch').textContent, speed: q('.rdr-au-bar .tts-au-speed') && q('.rdr-au-bar .tts-au-speed').textContent,
        nar: [...document.querySelectorAll('.rdr-au-nar')].filter(x => x.offsetParent !== null).length, credit: q('.rdr-au-credit') && q('.rdr-au-credit').innerText.replace(/\\s+/g, ' '), links: [...document.querySelectorAll('.rdr-au-credit a')].map(a => a.href),
        hide: q('.rs-au-hide') && q('.rs-au-hide').textContent, seek: q('.rdr-au-bar .tts-au-seek') && q('.rdr-au-bar .tts-au-seek').getAttribute('aria-label'), play: q('.rdr-au-bar .tts-au-play').getAttribute('aria-label'), src: BSB.el && decodeURIComponent(BSB.el.src), paused: BSB.el && BSB.el.paused}; })()""")
    check(f'{tag} Genesis 1 player: Gênesis 1, speed 1×, no narrator menu, not autoplaying, primary src', ui['bar'] and ui['ch'] == 'Gênesis 1' and ui['speed'] == '1×' and ui['nar'] == 0 and ui['paused'] and ui['src'] == urllib.parse.unquote(pdurl(pm, 'genesis', 1)), ui)  # ST-style src is decodeURIComponent'd
    check(f'{tag} attribution line names BPM, PublicDomainAudioBibles.com / Internet Archive, domínio público, and the Bíblia Livre difference', ui['credit'].startswith('Áudio: Bíblia Portuguesa Mundial (BPM), português do Brasil · PublicDomainAudioBibles.com / Internet Archive · Domínio público') and 'Bíblia Livre' in ui['credit'] and ui['links'] == ['https://publicdomainaudiobibles.com/PORBSL.html', 'https://archive.org/details/biblia-portugues-do-brazilonline-mp3'], [ui['credit'], ui['links']])
    check(f'{tag} Portuguese labels (play, seek, hide player)', ui['play'] == 'Reproduzir o áudio do capítulo' and ui['seek'] == 'Posição no áudio do capítulo' and ui['hide'].startswith('Ocultar o reprodutor'), [ui['play'], ui['seek'], ui['hide']])
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'publicdomainaudiobibles.com/content/mp3/PORBSL/')
    check(f'{tag} Genesis 1 plays from PublicDomainAudioBibles.com at 1×', ok and abs(st['rate'] - 1) < 1e-6 and not st['fb'], st)
    ev = await pg.evaluate("window.__ev.filter(e => e[0] === 'tts_audio_play')")
    check(f'{tag} GA4 tts_audio_play recorded with tts_lang pt', len(ev) >= 1 and all(e[1] and e[1].get('tts_lang') == 'pt' for e in ev), ev[:3])
    if '--shots' in ARGS: await pg.screenshot(path=f'{SHOTS}/pt_p4_reader_audio_{width}_{scheme}.png')
    st = await seek(pg, 500)
    check(f'{tag} seek to the middle works', st['d'] > 0 and abs(st['t'] - st['d'] / 2) < 6, (round(st['t'], 1), round(st['d'], 1)))
    await pg.click('.rdr-au-bar .tts-au-speed'); await pg.wait_for_timeout(300)
    sp = await pg.evaluate("[BSB.el.playbackRate, document.querySelector('.rdr-au-bar .tts-au-speed').textContent]")
    check(f'{tag} speed button changes speed', abs(sp[0] - 1) > 1e-6, sp)
    for _ in range(6):
        if abs((await pg.evaluate("BSB.el.playbackRate")) - 1) < 1e-6: break
        await pg.click('.rdr-au-bar .tts-au-speed'); await pg.wait_for_timeout(150)
    check(f'{tag} speed button back to 1×', abs((await pg.evaluate("BSB.el.playbackRate")) - 1) < 1e-6)
    await pg.click('.rdr-pill[data-rdr-ch="2"]')
    ok, st = await wait_playing(pg, urllib.parse.unquote(q(pm['genesis'][1][1])))  # st src is decoded
    check(f'{tag} chapter pill 2 switches to Genesis 2 and keeps playing', ok and st['ch'] == 2 and (await pg.evaluate("document.querySelector('.rdr-au-ch').textContent")) == 'Gênesis 2', st)
    await pg.evaluate("BSB.el.currentTime = BSB.el.duration - 1.2")
    ok, st = await wait_playing(pg, urllib.parse.unquote(q(pm['genesis'][1][2])), 25)  # st src is decoded
    check(f'{tag} end of chapter 2 auto-advances to Genesis 3', ok and st['ch'] == 3, st)
    if width < 600: check(f'{tag} no sideways scroll in the reader', await pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1 && document.querySelector('.rdr-panel').scrollWidth <= document.querySelector('.rdr-panel').clientWidth + 1"))
    # Psalm 23
    await open_reader(pg, 'e3-3'); await pick_book(pg, 'Salmo'); await show_player(pg)
    pills = await pg.evaluate("[...document.querySelectorAll('.rdr-pill')].map(x => +x.dataset.rdrCh)")
    if 23 in pills: await pg.click('.rdr-pill[data-rdr-ch="23"]'); await pg.wait_for_timeout(400)
    st = await pg.evaluate(ST)
    check(f'{tag} Psalm 23 loaded: primary src, label Salmo 23', 23 in pills and st['src'] == urllib.parse.unquote(pdurl(pm, 'psalms', 23)) and (await pg.evaluate("document.querySelector('.rdr-au-ch').textContent")) == 'Salmo 23', [pills[:3], st])
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'publicdomainaudiobibles.com')
    check(f'{tag} Psalm 23 plays', ok, st)
    st = await seek(pg, 600)
    check(f'{tag} Psalm 23 seek works', st['d'] > 0 and abs(st['t'] - st['d'] * 0.6) < 6, (round(st['t'], 1), round(st['d'], 1)))
    # Matthew 1
    await open_reader(pg, 'e6-1'); await show_player(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'publicdomainaudiobibles.com')
    check(f'{tag} Matthew 1 plays', ok and st['slug'] == 'matthew' and st['src'] == urllib.parse.unquote(pdurl(pm, 'matthew', 1)), st)
    st = await seek(pg, 400)
    check(f'{tag} Matthew 1 seek works', st['d'] > 0 and abs(st['t'] - st['d'] * 0.4) < 6, (round(st['t'], 1), round(st['d'], 1)))
    # Revelation 22
    await open_reader(pg, 'e8-3'); await show_player(pg)
    if await pg.evaluate("!!document.querySelector('.rdr-pill[data-rdr-ch=\"22\"]')"): await pg.click('.rdr-pill[data-rdr-ch="22"]'); await pg.wait_for_timeout(400)
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'publicdomainaudiobibles.com')
    check(f'{tag} Revelation 22 plays', ok and st['slug'] == 'revelation' and st['ch'] == 22 and st['src'] == urllib.parse.unquote(pdurl(pm, 'revelation', 22)), st)
    st = await seek(pg, 500)
    check(f'{tag} Revelation 22 seek works', st['d'] > 0 and abs(st['t'] - st['d'] * 0.5) < 6, (round(st['t'], 1), round(st['d'], 1)))
    # deuterocanonical: 1 Maccabees 1 (BPM text, same translation as the audio)
    await open_reader(pg, 'eb-5'); await show_player(pg)
    cr = await pg.evaluate("document.querySelector('.rdr-au-credit') && document.querySelector('.rdr-au-credit').innerText")
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'publicdomainaudiobibles.com')
    check(f'{tag} 1 Macabeus 1 (deuterocanonical) plays, credit without the Bíblia Livre note', ok and st['slug'] == '1-maccabees' and cr and 'Bíblia Livre' not in cr, [st, cr])
    if '--shots' in ARGS: await pg.screenshot(path=f'{SHOTS}/pt_p4_maccabees_{width}_{scheme}.png')
    # extra-canonical: 1-2 Enoch
    for block, name in (('e1-2', '1 Enoque'), ('e1-3', '2 Enoque')):
        try:
            await open_reader(pg, block); await pg.wait_for_timeout(400)
            r = await pg.evaluate("""(() => { const q = (s) => document.querySelector(s); const vis = %s; const n = q('.pt4-note');
                return {title: q('.rdr-title') && q('.rdr-title').textContent, listen: vis('.rs-listen-btn'), bar: vis('.rdr-au-bar'), note: n && n.textContent, noteVis: vis('.pt4-note'), hide: vis('.rs-au-hide'), slug: BSB.slug}; })()""" % VIS)
            check(f'{tag} {name}: Portuguese note shown, no Listen pill, no player', r['note'] == NOTE and r['noteVis'] and not r['listen'] and not r['bar'] and not r['hide'] and r['slug'] is None, r)
        except Exception as e:
            check(f'{tag} {name}: reader opened', False, str(e)[:200])
    eng = [u for u in reqs if re.search(r'openbible\.com/audio', u)]
    check(f'{tag} zero requests to openbible.com', not eng, eng[:3])
    check(f'{tag} chapter audio requested from PublicDomainAudioBibles.com (primary worked), not the backup', any('publicdomainaudiobibles.com' in u for u in reqs) and not any('archive.org' in u and '.mp3' in urllib.parse.unquote(u) for u in reqs), [u for u in reqs if 'archive.org' in u][:3])
    check(f'{tag} no console / page errors', not errs, errs[:3])
    await b.close()

async def fallback_runs(p, base, pm):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # 1) primary fails at start
    ctx = await b.new_context(viewport={'width': 412, 'height': 915}, is_mobile=True, has_touch=True)
    pg = await ctx.new_page(); errs = []; reqs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('request', lambda r: reqs.append(r.url))
    await pg.route('**://publicdomainaudiobibles.com/**', lambda route: route.abort())
    await pg.goto(base + PAGE); await pg.wait_for_timeout(1200)
    await open_reader(pg, 'e1-1'); await show_player(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'blob:', 40)  # the backup is played from a blob: URL of the downloaded Internet Archive file
    want = IA + q(pm['genesis'][0]) + '/' + q(pm['genesis'][1][0])
    check('primary fails: falls back once to the Internet Archive copy of Genesis 1 and plays', ok and st['fb'] and (st['src'].startswith('blob:') or urllib.parse.unquote(st['src']) == urllib.parse.unquote(want)), st)
    st = await seek(pg, 500)
    check('Internet Archive backup: seek to the middle works', st['d'] > 0 and abs(st['t'] - st['d'] / 2) < 8, (round(st['t'], 1), round(st['d'], 1)))
    check('primary fails: no page errors', not errs, errs[:3])
    await ctx.close()
    # 2) primary fails mid-chapter
    ctx = await b.new_context(viewport={'width': 412, 'height': 915}, is_mobile=True, has_touch=True)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(base + PAGE); await pg.wait_for_timeout(1200)
    await open_reader(pg, 'e1-1'); await show_player(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok, st = await wait_playing(pg, 'publicdomainaudiobibles.com')
    await pg.evaluate("BSB.el.currentTime = 120"); await pg.wait_for_timeout(2500)
    before = await pg.evaluate(ST)
    await pg.evaluate("BSB.el.dispatchEvent(new Event('error'))")
    ok2, st = await wait_playing(pg, 'blob:', 40)  # backup played from memory
    check('fallback mid-chapter: a media error at ~2:00 switches to the IA copy and resumes near the same spot', ok and ok2 and st['fb'] and st['ch'] == 1 and before['t'] - 1 <= st['t'] <= before['t'] + 8, [before and round(before['t'], 1), st and round(st['t'], 1), st and st['src']])
    check('fallback mid-chapter: no page errors', not errs, errs[:3])
    await ctx.close()
    # 3) both fail
    ctx = await b.new_context(viewport={'width': 412, 'height': 915}, is_mobile=True, has_touch=True)
    pg = await ctx.new_page(); errs = []; reqs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('request', lambda r: reqs.append(r.url))
    await pg.route('**://publicdomainaudiobibles.com/**', lambda route: route.abort())
    await pg.route('**archive.org/**', lambda route: route.abort())
    await pg.goto(base + PAGE); await pg.wait_for_timeout(1200)
    await open_reader(pg, 'e1-1'); await show_player(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(6000)
    st = await pg.evaluate(ST); msg = await pg.evaluate("(() => { const m = document.querySelector('.rdr-au-err'); return m && !m.hidden ? m.textContent : null; })()")
    n1 = len([u for u in reqs if 'archive.org' in u or 'publicdomainaudiobibles.com' in u])
    await pg.wait_for_timeout(4000)
    n2 = len([u for u in reqs if 'archive.org' in u or 'publicdomainaudiobibles.com' in u])
    check('both sources fail: Portuguese error shown, playback stopped', st['failed'] and st['paused'] and msg and msg.startswith(ERRTXT), [st, msg])
    check('both sources fail: no retry loop', n1 == n2, (n1, n2))
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(1500)
    check('both sources fail: a new tap on play tries again from the primary', len([u for u in reqs if 'publicdomainaudiobibles.com' in u]) >= 2, len([u for u in reqs if 'publicdomainaudiobibles.com' in u]))
    await b.close()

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
def serve():
    class Srv(http.server.ThreadingHTTPServer):
        def handle_error(self, *a): pass
    srv = Srv(('127.0.0.1', 0), functools.partial(Quiet, directory=REPO)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    return 'http://127.0.0.1:%d' % srv.server_address[1]
async def main():
    args = [a for a in ARGS if not a.startswith('--')]
    base = args[0].rstrip('/') if args else serve()
    page_html = fetch(base + PAGE)[3].decode('utf-8')
    pm = static_checks(page_html)
    async with async_playwright() as p:
        for width, scheme in ((412, 'light'), (412, 'dark'), (1280, 'light'), (1280, 'dark')):
            await run(p, base, width, scheme, pm)
        await fallback_runs(p, base, pm)
    print(('ALL PASS' if ok_all else 'SOME FAILED'), n_pass, 'passed,', n_fail, 'failed')
    sys.exit(0 if ok_all else 1)
asyncio.run(main())
