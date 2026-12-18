#!/usr/bin/env python3
# Screen wake lock test (2026-12-18, John [pt530u] "The other option is to stop the screen from sleeping if thats an option."): /preview/ and /preview/es/ in Chrome at phone size (390x844).
# A stub of navigator.wakeLock records requests and releases. Checks: no request before audio plays; a 'screen' request while the reader chapter audio plays;
# release on the page pause button and on lock-screen pause; request again on play; the lock is kept across an automatic move to the next chapter and released when the
# last chapter ends; release when the reader closes; the lock is requested again when the page becomes visible if audio is still playing, but not if it is paused;
# the Brian / Emma era lesson narration and the block guide mini player request and release the lock, including when the mini player is closed;
# a browser without navigator.wakeLock and a rejected request leave playback working with no page errors. Static: staging pages carry the module, live pages do not,
# a fresh live build equals the live page.
#   python3 tools/screen_wake_lock_test.py [--live]      local repo, or --live for the deployed https://theologytimeline.com/preview/
import asyncio, functools, http.server, threading, sys, os, io, re, subprocess, tempfile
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
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = '--live' in sys.argv[1:]
PROD = '--prod' in sys.argv[1:]  # --prod: test the live pages / and /es/ instead of /preview/ and /preview/es/ (live release 2026-12-18)
PRE = '/' if PROD else '/preview/'
if LIVE:
    base = 'https://theologytimeline.com'
else:
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(Q, directory=REPO))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base='http://127.0.0.1:%d'%srv.server_address[1]
STUB = """
window.__wl = { requests: [], locks: [], reject: false };
Object.defineProperty(navigator, 'wakeLock', { configurable: true, value: { request: (type) => {
  window.__wl.requests.push(type);
  if (window.__wl.reject) return Promise.reject(new DOMException('denied', 'NotAllowedError'));
  const lock = new EventTarget(); lock.released = false; lock.type = type;
  lock.release = () => { if (!lock.released) { lock.released = true; lock.dispatchEvent(new Event('release')); } return Promise.resolve(); };
  window.__wl.locks.push(lock); return Promise.resolve(lock);
} } });
window.__held = () => window.__wl.locks.filter(l => !l.released).length;
window.__n = () => window.__wl.requests.length;
window.__hide = (v) => {
  Object.defineProperty(document, 'visibilityState', { configurable: true, get: () => v ? 'hidden' : 'visible' });
  Object.defineProperty(document, 'hidden', { configurable: true, get: () => v });
  if (v) window.__wl.locks.forEach(l => { if (!l.released) { l.released = true; l.dispatchEvent(new Event('release')); } });  // browsers release screen wake locks when hidden
  document.dispatchEvent(new Event('visibilitychange'));
};
window.__h = {};
if (navigator.mediaSession) { const o = navigator.mediaSession.setActionHandler.bind(navigator.mediaSession);
  navigator.mediaSession.setActionHandler = function (n, f) { window.__h[n] = f; return o(n, f); }; }
"""
UNSUPPORTED = "Object.defineProperty(navigator, 'wakeLock', { configurable: true, value: undefined });"
REJECT = "window.__wl && (window.__wl.reject = true);"
R = []
def rec(n, ok, info=''):
    R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + (' ' + str(info) if info else ''))
async def wl(pg): return await pg.evaluate("({n: __n(), held: __held(), types: [...new Set(__wl.requests)], st: ttsWakeLock ? ttsWakeLock.state() : null})")
async def bp(pg): return await pg.evaluate("BSB.el ? !BSB.el.paused : false")
async def ap(pg): return await pg.evaluate("AU.el ? !AU.el.paused : false")
async def open_reader(pg):
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#eraRail .era-card[data-era-id=\"era-1\"]').click()"); await pg.wait_for_timeout(400)
    await pg.locator('.rdr-open').first.scroll_into_view_if_needed(); await pg.locator('.rdr-open').first.click(); await pg.wait_for_timeout(1500)
    lb = pg.locator('.rs-listen-btn')
    if await lb.count() and await lb.first.is_visible(): await lb.first.click(); await pg.wait_for_timeout(300)

async def run_lang(b, lang):
    path = PRE + 'es/' if lang == 'es' else PRE
    ctx = await b.new_context(viewport={'width':390,'height':844}); await ctx.add_init_script(STUB)
    pg = await ctx.new_page()
    errs=[]; pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(base+path); await pg.wait_for_timeout(800)
    s = await wl(pg); rec(lang+' no wake lock request before audio plays', s['n'] == 0 and s['held'] == 0, s)
    await open_reader(pg)
    s = await wl(pg); rec(lang+' reader open, not playing: no lock held', s['held'] == 0, s)
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(3000)
    s = await wl(pg); rec(lang+' chapter audio playing: screen wake lock requested and held', await bp(pg) and s['held'] == 1 and s['types'] == ['screen'], s)
    n1 = s['n']
    await pg.wait_for_timeout(2500)
    s = await wl(pg); rec(lang+' no repeated requests while it keeps playing', s['n'] == n1 and s['held'] == 1, s)
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(1500)
    s = await wl(pg); rec(lang+' page pause button: lock released', not await bp(pg) and s['held'] == 0, s)
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(2000)
    s = await wl(pg); rec(lang+' play again: lock requested again', await bp(pg) and s['held'] == 1 and s['n'] > n1, s)
    # hidden while playing: browser releases; visible again: reacquired
    await pg.evaluate("__hide(true)"); await pg.wait_for_timeout(800)
    s = await wl(pg); rec(lang+' page hidden: lock released by the browser', s['held'] == 0, s)
    await pg.evaluate("__hide(false)"); await pg.wait_for_timeout(800)
    s = await wl(pg); rec(lang+' page visible again, audio still playing: lock requested again', await bp(pg) and s['held'] == 1, s)
    # lock-screen pause (the live pages have no lock-screen module, so the page pause button is used there)
    if PROD: await pg.click('.rdr-audio [data-bsb-act="play"]')
    else: await pg.evaluate("__h.pause && __h.pause()")
    await pg.wait_for_timeout(1500)
    s = await wl(pg); rec(lang+(' page pause button again' if PROD else ' lock-screen pause')+': lock released', not await bp(pg) and s['held'] == 0, s)
    # hidden and paused, then visible: no request
    n2 = s['n']
    await pg.evaluate("__hide(true)"); await pg.wait_for_timeout(300); await pg.evaluate("__hide(false)"); await pg.wait_for_timeout(800)
    s = await wl(pg); rec(lang+' page visible again while paused: no request', s['n'] == n2 and s['held'] == 0, s)
    if PROD: await pg.click('.rdr-audio [data-bsb-act="play"]')
    else: await pg.evaluate("__h.play && __h.play()")
    await pg.wait_for_timeout(2000)
    s = await wl(pg); rec(lang+(' page play button again' if PROD else ' lock-screen play')+': lock requested again', await bp(pg) and s['held'] == 1, s)
    # automatic next chapter keeps the lock
    await pg.evaluate("BSB.el.currentTime = BSB.el.duration - 1.5"); await pg.wait_for_timeout(5000)
    ch = await pg.evaluate("BSB.ch"); s = await wl(pg)
    rec(lang+' chapter ends and the next chapter plays: lock still held', ch == 2 and await bp(pg) and s['held'] == 1, (ch, s))
    # last chapter ends
    await pg.evaluate("""(() => { const last = BSB.chs[BSB.chs.length - 1]; bsbLoad(last, true); })()"""); await pg.wait_for_timeout(3000)
    s = await wl(pg); rec(lang+' last chapter playing: lock held', await bp(pg) and s['held'] == 1, s)
    await pg.evaluate("BSB.el.currentTime = BSB.el.duration - 1.5"); await pg.wait_for_timeout(4500)
    s = await wl(pg); rec(lang+' last chapter ends: lock released', not await bp(pg) and s['held'] == 0, s)
    # close the reader while playing
    await pg.evaluate("""(() => { bsbLoad(BSB.chs[0], true); })()"""); await pg.wait_for_timeout(2500)
    s = await wl(pg); rec(lang+' chapter 1 playing again: lock held', await bp(pg) and s['held'] == 1, s)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(1500)
    s = await wl(pg); rec(lang+' reader closed: audio stopped and lock released', not await bp(pg) and s['held'] == 0, s)
    rec(lang+' no console or page errors', not errs, errs)
    await ctx.close()

async def run_narr(b, lang):
    path = PRE + 'es/' if lang == 'es' else PRE
    ctx = await b.new_context(viewport={'width':390,'height':844}); await ctx.add_init_script(STUB)
    pg = await ctx.new_page()
    errs=[]; pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(base+path); await pg.wait_for_timeout(800)
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#eraRail .era-card[data-era-id=\"era-1\"]').click()"); await pg.wait_for_timeout(500)
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-play'); await pg.wait_for_timeout(3000)
    s = await wl(pg); rec(lang+' era lesson narration playing: lock held', await ap(pg) and s['held'] == 1, s)
    await pg.evaluate("__hide(true)"); await pg.wait_for_timeout(500); await pg.evaluate("__hide(false)"); await pg.wait_for_timeout(800)
    s = await wl(pg); rec(lang+' narration: visible again while playing, lock requested again', await ap(pg) and s['held'] == 1, s)
    await pg.wait_for_timeout(3500)  # the lock-screen module treats a pause within 3 s of the page being hidden as a browser pause and resumes it
    await pg.locator('#eraDetailContainer .tts-au-bar .tts-au-play').click(); await pg.wait_for_timeout(5000)
    s = await wl(pg); rec(lang+' narration paused: lock released', not await ap(pg) and s['held'] == 0, s)
    await pg.locator('.tts-au-listen[data-au-block]').first.scroll_into_view_if_needed()
    await pg.locator('.tts-au-listen[data-au-block]').first.click(); await pg.wait_for_timeout(3000)
    s = await wl(pg); rec(lang+' block guide mini player playing: lock held', await ap(pg) and s['held'] == 1, s)
    await pg.click('#ttsAuMini .tts-au-close'); await pg.wait_for_timeout(1500)
    s = await wl(pg); rec(lang+' mini player closed: lock released', not await ap(pg) and s['held'] == 0, s)
    rec(lang+' narration: no console or page errors', not errs, errs)
    await ctx.close()

async def run_unsupported(b, lang, mode):
    path = PRE + 'es/' if lang == 'es' else PRE
    ctx = await b.new_context(viewport={'width':390,'height':844})
    await ctx.add_init_script(STUB)
    if mode == 'unsupported': await ctx.add_init_script(UNSUPPORTED)
    else: await ctx.add_init_script(REJECT)
    pg = await ctx.new_page()
    errs=[]; pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
    rej=[]; pg.on('console', lambda m: rej.append(m.text) if 'ncaught' in m.text else None)
    await pg.goto(base+path); await pg.wait_for_timeout(800)
    await open_reader(pg)
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(3000)
    t0 = await pg.evaluate("BSB.el.currentTime"); await pg.wait_for_timeout(1500); t1 = await pg.evaluate("BSB.el.currentTime")
    st = await pg.evaluate("ttsWakeLock.state()")
    n = await pg.evaluate("__n()")
    ok = await bp(pg) and t1 > t0 and not st['held'] and (n == 0 if mode == 'unsupported' else n >= 1)
    rec(lang+' ' + mode + ': chapter audio plays normally, no lock, no errors', ok and not errs and not rej, (t0, t1, st, n, errs, rej))
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(1000)
    rec(lang+' ' + mode + ': pause still works', not await bp(pg) and not errs, errs)
    await ctx.close()

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for lang in ('en', 'es'):
            await run_lang(b, lang); await run_narr(b, lang)
            await run_unsupported(b, lang, 'unsupported'); await run_unsupported(b, lang, 'rejected')
        await b.close()
    static()
    print('TOTAL', sum(bool(x) for x in R), '/', len(R))
def static():
    for f in ('preview/index.html', 'preview/es/index.html'):
        s = open(os.path.join(REPO, f), encoding='utf-8').read()
        rec('staging ' + f + ' carries the screen wake lock module', s.count('id="ttsWakeLockJs"') == 1 and "wakeLock.request('screen')" in s)
    wl_live = re.search(r'^SCREEN_WAKE_LOCK_LIVE = True\b', open(os.path.join(REPO, 'tools', 'build_preview.py'), encoding='utf-8').read(), re.M) is not None
    for f in ('index.html', 'es/index.html'):
        s = open(os.path.join(REPO, f), encoding='utf-8').read()
        if wl_live:  # live release 2026-12-18: the live pages carry the screen wake lock module
            rec('live ' + f + ' carries the screen wake lock module', s.count('id="ttsWakeLockJs"') == 1 and "wakeLock.request('screen')" in s)
        else:
            rec('live ' + f + ' does not carry the screen wake lock module', 'ttsWakeLockJs' not in s and 'wakeLock' not in s)
        rec('live ' + f + ' does not carry the lock-screen audio module', 'ttsLockAudioJs' not in s)
    if not wl_live:
        d = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', 'index.html', 'es/index.html', 'es', 'scripture', 'audio', 'preview/scripture', 'preview/audio'], cwd=REPO).returncode
        rec('live pages, scripture JSON and audio files unchanged (git diff empty)', d == 0)
    d = subprocess.run(['git', 'status', '--short', '--', 'es/scripture', 'scripture', 'audio', 'es/audio', 'preview/scripture', 'preview/es/scripture', 'preview/audio', 'preview/es/audio'], cwd=REPO, capture_output=True, text=True).stdout.strip()
    rec('scripture JSON and audio files unchanged', d == '', d)
    if not LIVE:
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([sys.executable, os.path.join(REPO, 'tools', 'build_preview.py'), '--live', '--out=' + td + '/index.html'], cwd=REPO, capture_output=True)
            a = os.path.join(td, 'index.html')
            rec('a fresh live build of index.html is byte-identical to the committed live page', os.path.exists(a) and open(a, 'rb').read() == open(os.path.join(REPO, 'index.html'), 'rb').read())

asyncio.run(main())
