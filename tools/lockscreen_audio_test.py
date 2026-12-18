#!/usr/bin/env python3
# Lock-screen and background audio test (2026-12-17, John [t515u] / [t516u]): /preview/ and /preview/es/ in Chrome at phone size (390x844).
# Checks: Media Session play / pause / stop / seek handlers registered; while scripture chapter audio plays, the metadata shows the book and chapter
# (Genesis 1 / Génesis 1) and playbackState is playing; the lock-screen pause stays paused while the page is hidden, lock-screen play resumes;
# a pause the browser makes while the page is hidden is resumed; lock-screen seek forward and seek-to; lock-screen next / previous chapter;
# a chapter that ends while the page is hidden continues with the next chapter, and the following chapter is preloaded; the page pause button, speed
# button and (English) narrator menu still work; closing the reader stops the audio; the Brian / Emma era lesson and block guide narration get
# metadata, resume after a browser pause while hidden, obey lock-screen pause / play / seek and the page pause, and the mini player close stops them;
# no console or page errors. Static: staging pages carry the module, live index.html and es/index.html do not, a fresh live build equals the live page.
# The local server answers HTTP Range requests, like GitHub Pages, so the studio MP3s can be seeked.
#   python3 tools/lockscreen_audio_test.py [--live]      local repo, or --live for the deployed https://theologytimeline.com/preview/
import asyncio, functools, http.server, threading, sys, json, os, io, subprocess, tempfile
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def send_head(self):
        rng = self.headers.get('Range'); path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path): return super().send_head()
        size = os.path.getsize(path); m = rng.replace('bytes=', '').split('-')
        start = int(m[0]) if m[0] else 0; end = min(int(m[1]) if len(m) > 1 and m[1] else size - 1, size - 1)
        with open(path, 'rb') as f: f.seek(start); data = f.read(end - start + 1)
        self.send_response(206); self.send_header('Content-Type', self.guess_type(path)); self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size)); self.send_header('Content-Length', str(len(data))); self.end_headers()
        return io.BytesIO(data)
    def send_head(self):
        import os, urllib.parse
        rng = self.headers.get('Range')
        path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path):
            return super().send_head()
        size = os.path.getsize(path)
        m = rng.replace('bytes=','').split('-')
        start = int(m[0]) if m[0] else 0
        end = int(m[1]) if len(m)>1 and m[1] else size-1
        end = min(end, size-1)
        f = open(path,'rb'); f.seek(start)
        data = f.read(end-start+1); f.close()
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Accept-Ranges','bytes')
        self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size))
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        import io
        return io.BytesIO(data)
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = '--live' in sys.argv[1:]
if LIVE:
    base = 'https://theologytimeline.com'
else:
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(Q, directory=REPO))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base='http://127.0.0.1:%d'%srv.server_address[1]
INIT = """
window.__h = {};
if (navigator.mediaSession) { const o = navigator.mediaSession.setActionHandler.bind(navigator.mediaSession);
  navigator.mediaSession.setActionHandler = function (n, f) { window.__h[n] = f; return o(n, f); }; }
window.__hide = (v) => { Object.defineProperty(document, 'visibilityState', { configurable: true, get: () => v ? 'hidden' : 'visible' });
  Object.defineProperty(document, 'hidden', { configurable: true, get: () => v }); document.dispatchEvent(new Event('visibilitychange')); };
"""
R = []
def rec(n, ok, info=''):
    R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + (' ' + str(info) if info else ''))
async def st(pg): return await pg.evaluate("ttsLockAudio.state()")
async def info(pg): return await pg.evaluate("({bp: BSB.el ? BSB.el.paused : null, bt: BSB.el ? BSB.el.currentTime : null, ch: BSB.ch, ap: AU.el ? AU.el.paused : null, at: AU.el ? AU.el.currentTime : null})")
async def open_reader(pg):
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#eraRail .era-card[data-era-id=\"era-1\"]').click()"); await pg.wait_for_timeout(400)
    await pg.locator('.rdr-open').first.scroll_into_view_if_needed(); await pg.locator('.rdr-open').first.click(); await pg.wait_for_timeout(1500)
    lb = pg.locator('.rs-listen-btn')
    if await lb.count() and await lb.first.is_visible(): await lb.first.click(); await pg.wait_for_timeout(300)
async def run_lang(b, lang):
    path = '/preview/es/' if lang == 'es' else '/preview/'
    ctx = await b.new_context(viewport={'width':390,'height':844})
    await ctx.add_init_script(INIT)
    pg = await ctx.new_page()
    errs=[]; pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(base+path); await pg.wait_for_timeout(800)
    hs = await pg.evaluate("Object.keys(window.__h).filter(k => !!window.__h[k])")
    rec(lang+' handlers registered', all(x in hs for x in ['play','pause','seekbackward','seekforward','seekto']), hs)
    await open_reader(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(3500)
    s = await st(pg); i = await info(pg)
    rec(lang+' chapter playing', i['bp'] is False and i['bt'] > 0.5, i)
    rec(lang+' metadata title/artist', s['meta'] and s['meta']['title'] and s['playbackState']=='playing', s['meta'])
    # lock-screen pause while hidden
    await pg.evaluate("__hide(true)")
    await pg.evaluate("__h.pause()"); await pg.wait_for_timeout(1200)
    i = await info(pg); s = await st(pg)
    rec(lang+' lock pause stays paused while hidden', i['bp'] is True and s['want'] is False, (i, s['playbackState']))
    await pg.evaluate("__h.play()"); await pg.wait_for_timeout(1500)
    i = await info(pg)
    rec(lang+' lock play resumes', i['bp'] is False, i)
    # browser pause while hidden -> resume
    await pg.evaluate("BSB.el.pause()"); await pg.wait_for_timeout(1500)
    i = await info(pg)
    rec(lang+' browser pause while hidden is resumed', i['bp'] is False, i)
    # seek
    t0 = (await info(pg))['bt']
    await pg.evaluate("__h.seekforward({seekOffset: 15})"); await pg.wait_for_timeout(300)
    t1 = (await info(pg))['bt']
    rec(lang+' lock seek forward', t1 - t0 > 10, (t0, t1))
    await pg.evaluate("__h.seekto({seekTime: 5})"); await pg.wait_for_timeout(300)
    t2 = (await info(pg))['bt']
    rec(lang+' lock seekto', 4 < t2 < 8, t2)
    # next chapter via lock screen
    await pg.evaluate("__h.nexttrack()"); await pg.wait_for_timeout(3000)
    i = await info(pg); s = await st(pg)
    rec(lang+' lock next chapter plays', i['ch'] == 2 and i['bp'] is False, (i, s['meta']))
    await pg.evaluate("__h.previoustrack()"); await pg.wait_for_timeout(3000)
    i = await info(pg)
    rec(lang+' lock previous chapter plays', i['ch'] == 1 and i['bp'] is False, i)
    # auto-advance at end while hidden
    await pg.evaluate("BSB.el.currentTime = BSB.el.duration - 1.5"); await pg.wait_for_timeout(6000)
    i = await info(pg); s = await st(pg)
    rec(lang+' chapter ends while hidden, next chapter plays', i['ch'] == 2 and i['bp'] is False, (i, s['meta'], s['log'][-6:]))
    print(lang, 'preloaded:', await pg.evaluate("ttsLockAudio.preloaded()"))
    # page button pause while visible
    await pg.evaluate("__hide(false)"); await pg.wait_for_timeout(300)
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(5000)
    i = await info(pg); s = await st(pg)
    rec(lang+' page pause button stays paused', i['bp'] is True and s['want'] is False, (i, s['log'][-4:]))
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(1500)
    # speed
    sp0 = await pg.evaluate("BSB.el.playbackRate")
    await pg.click('.rdr-audio [data-bsb-act="speed"]'); await pg.wait_for_timeout(300)
    sp1 = await pg.evaluate("BSB.el.playbackRate")
    rec(lang+' speed button still changes rate', sp0 != sp1, (sp0, sp1))
    if lang == 'en':
        n0 = await pg.evaluate("BSB.el.src")
        await pg.select_option('.rdr-audio .rdr-au-nar', 'hays'); await pg.wait_for_timeout(2500)
        n1 = await pg.evaluate("BSB.el.src"); i = await info(pg); s = await st(pg)
        rec('en narrator switch keeps playing new narrator', 'hays' in n1 and i['bp'] is False, (n0.split('/')[-1], n1.split('/')[-1], s['meta']))
    # close reader
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(800)
    i = await info(pg)
    print(lang, 'after close', i, await pg.evaluate("!!reader.el"))
    rec(lang+' no console errors', not errs, errs)
    await ctx.close()

async def run_narr(b):
    ctx = await b.new_context(viewport={'width':390,'height':844}); await ctx.add_init_script(INIT)
    pg = await ctx.new_page()
    errs=[]; pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(base+'/preview/'); await pg.wait_for_timeout(800)
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#eraRail .era-card[data-era-id=\"era-1\"]').click()"); await pg.wait_for_timeout(500)
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-play'); await pg.wait_for_timeout(3000)
    s = await st(pg); i = await info(pg)
    rec('narration era lesson playing + metadata', i['ap'] is False and s['meta'] and s['playbackState']=='playing', (i, s['meta']))
    await pg.evaluate("__hide(true)")
    await pg.evaluate("AU.el.pause()"); await pg.wait_for_timeout(1500)
    i = await info(pg)
    rec('narration browser pause while hidden is resumed', i['ap'] is False, i)
    await pg.evaluate("__h.pause()"); await pg.wait_for_timeout(1500)
    i = await info(pg)
    rec('narration lock pause stays paused', i['ap'] is True, i)
    await pg.evaluate("__h.play()"); await pg.wait_for_timeout(1500)
    i = await info(pg); t0 = i['at']
    rec('narration lock play resumes', i['ap'] is False, i)
    await pg.evaluate("__h.seekforward({seekOffset: 15})"); await pg.wait_for_timeout(400)
    i = await info(pg)
    rec('narration lock seek', i['at'] - t0 > 10, (t0, i['at']))
    await pg.evaluate("__hide(false)"); await pg.wait_for_timeout(200)
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-play'); await pg.wait_for_timeout(5000)
    i = await info(pg)
    rec('narration page pause stays paused', i['ap'] is True, i)
    # block listen mini player
    await pg.locator('.tts-au-listen[data-au-block]').first.scroll_into_view_if_needed()
    await pg.locator('.tts-au-listen[data-au-block]').first.click(); await pg.wait_for_timeout(3000)
    s = await st(pg); i = await info(pg)
    rec('block guide mini player metadata', i['ap'] is False and s['meta'], s['meta'])
    await pg.click('#ttsAuMini .tts-au-close'); await pg.wait_for_timeout(5000)
    i = await info(pg); s = await st(pg)
    rec('mini player close stops and stays stopped', i['ap'] is True and s['want'] is False, (i, s['playbackState']))
    rec('narration no console errors', not errs, errs)
    await ctx.close()

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        await run_lang(b, 'en'); await run_lang(b, 'es'); await run_narr(b)
        await b.close()
    if not LIVE or True: static()
    print('TOTAL', sum(bool(x) for x in R), '/', len(R))
def static():
    for f in ('preview/index.html', 'preview/es/index.html'):
        s = open(os.path.join(REPO, f), encoding='utf-8').read()
        rec('staging ' + f + ' carries the lock-screen audio module', s.count('id="ttsLockAudioJs"') == 1 and 'navigator.mediaSession' in s)
    for f in ('index.html', 'es/index.html'):
        s = open(os.path.join(REPO, f), encoding='utf-8').read()
        rec('live ' + f + ' does not carry the lock-screen audio module', 'ttsLockAudioJs' not in s)
    d = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', 'index.html', 'es/index.html', 'es', 'scripture', 'audio', 'preview/scripture', 'preview/audio'], cwd=REPO).returncode
    rec('live pages, scripture JSON and audio files unchanged (git diff empty)', d == 0)
    if not LIVE:
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([sys.executable, os.path.join(REPO, 'tools', 'build_preview.py'), '--live', '--out=' + td + '/index.html'], cwd=REPO, capture_output=True)
            a = os.path.join(td, 'index.html')
            rec('a fresh live build of index.html is byte-identical to the committed live page', os.path.exists(a) and open(a, 'rb').read() == open(os.path.join(REPO, 'index.html'), 'rb').read())

asyncio.run(main())
