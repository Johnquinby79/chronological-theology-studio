#!/usr/bin/env python3
# Audio auto-complete test (2026-12-18, John [t545u]: chapter audio finishes and moves on, but the finished chapter is not checked off).
# /preview/ and /preview/es/ in Chrome at phone size (390x844), reading block e3-8 "2 Samuel 19-24; 1 Chronicles 21-29 + Psalms ..." (37 chapters).
# Real playback: the chapter audio is seeked to its last second and allowed to end naturally.
# Checks, in English and Spanish: a finished chapter gets its chip check mark, the "n of m checked" count goes up by one, and the reader
# moves on to the next chapter; the last chapter of a passage (2 Samuel 24) is checked off; pause, seeking and clicking another chapter chip
# check nothing off; a chapter that is already checked stays checked and is not counted twice; finishing the last chapter of the reading
# (Psalm 145) checks it off and the reading becomes Done; no console or page errors.
# Static (live release 2026-12-18, John [pt547u]): staging and live pages carry the module; live pages still do not carry lock-screen audio.
# Behavior runs on /preview/, /preview/es/, / and /es/; the Ruth 1-4 Done check runs on live /.
#   python3 tools/audio_autocomplete_test.py [--deployed]      local repo, or --deployed for the deployed https://theologytimeline.com pages
import asyncio, json, functools, http.server, threading, sys, os, io, subprocess, tempfile
from playwright.async_api import async_playwright

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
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
DEPLOYED = '--deployed' in sys.argv[1:] or '--live' in sys.argv[1:]
if DEPLOYED:
    base = 'https://theologytimeline.com'
else:
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=REPO))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
R = []
def rec(n, ok, info=''):
    R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + (' ' + str(info) if info else ''), flush=True)

STATE = """(() => ({idx: reader.idx, active: reader.cs && reader.cs.active, ch: BSB.ch, paused: BSB.el ? BSB.el.paused : null,
  pills: [...document.querySelectorAll('.rdr-pill')].map(x => ({c: +x.dataset.rdrCh, done: x.classList.contains('csw-done')})),
  prog: (document.querySelector('.rdr-prog') || {}).textContent.replace(/\\s+/g, ' ').trim(),
  status: state.blockStatuses[reader.blockId], cd: JSON.stringify(reader.prog && reader.prog.chDone),
  saved: localStorage.getItem('tts-reader-progress-v1')}))()"""
def count(s):
    import re
    m = re.search(r'(\d+) (?:of|de) (\d+)', s['prog']); return int(m.group(1)) if m else None
def done_pills(s): return [p['c'] for p in s['pills'] if p['done']]

async def st(pg): return await pg.evaluate(STATE)
async def open_block(pg, bid):
    await pg.evaluate("(id) => readerOpen(id)", bid); await pg.wait_for_timeout(2500)
    lb = pg.locator('.rs-listen-btn')
    if await lb.count() and await lb.first.is_visible(): await lb.first.click(); await pg.wait_for_timeout(300)
async def play(pg):
    if await pg.evaluate("!BSB.el || BSB.el.paused"):
        await pg.click('.rdr-audio [data-bsb-act="play"]')
    await pg.wait_for_timeout(2500)
async def finish(pg):
    # seek to the last second and let the chapter end by itself
    ch = await pg.evaluate("BSB.ch")
    await pg.evaluate("BSB.el.currentTime = Math.max(0, BSB.el.duration - 1.2)")
    for _ in range(30):
        await pg.wait_for_timeout(500)
        if await pg.evaluate("BSB.el.ended") or await pg.evaluate("BSB.ch") != ch: break
    await pg.wait_for_timeout(1500)
    return ch
async def goto_ch(pg, c):
    await pg.click('.rdr-pill[data-rdr-ch="%d"]' % c); await pg.wait_for_timeout(1200)
async def show_passage(pg, i):
    await pg.click('.rdr-book[data-rdr-p="%d"]' % i); await pg.wait_for_timeout(2000)

async def run_lang(b, lang, staging=True):
    path = ('/preview/' if staging else '/') + ('es/' if lang == 'es' else '')
    lang = lang + (' staging' if staging else ' live')
    ctx = await b.new_context(viewport={'width': 390, 'height': 844})
    pg = await ctx.new_page()
    errs = []; pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(base + path); await pg.wait_for_timeout(1000)
    rec(lang + ' page carries the audio auto-complete module', await pg.evaluate("!!document.getElementById('ttsAudioAutoCompleteJs') && typeof window.ttsAudioChapterDone === 'function'"))
    await open_block(pg, 'e3-8')
    s = await st(pg)
    rec(lang + ' reader opens 2 Samuel 19-24 at chapter 19, nothing checked', s['active'] == 19 and count(s) == 0, (s['active'], s['prog']))

    # pause does not check off
    await play(pg)
    playing = await pg.evaluate("BSB.el && !BSB.el.paused && BSB.el.currentTime > 0")
    rec(lang + ' chapter audio plays', playing, await pg.evaluate("BSB.el && BSB.el.src"))
    await pg.click('.rdr-audio [data-bsb-act="play"]'); await pg.wait_for_timeout(800)
    s = await st(pg)
    rec(lang + ' pausing does not check off the chapter', s['paused'] is True and count(s) == 0 and not done_pills(s), (s['paused'], s['prog']))

    # seeking (not to the end) does not check off
    await pg.evaluate("BSB.el.currentTime = 30"); await pg.wait_for_timeout(800)
    s = await st(pg)
    rec(lang + ' seeking does not check off the chapter', count(s) == 0 and not done_pills(s), s['prog'])

    # manual chapter chip switch does not check off
    await play(pg)
    await goto_ch(pg, 20)
    s = await st(pg)
    rec(lang + ' clicking another chapter chip moves there and checks nothing off', s['active'] == 20 and count(s) == 0 and not done_pills(s), (s['active'], s['prog']))
    await goto_ch(pg, 19)

    # natural end of chapter 19
    await play(pg)
    ch = await finish(pg)
    s = await st(pg)
    rec(lang + ' chapter 19 audio ends: Ch 19 chip checked', ch == 19 and 19 in done_pills(s), (ch, done_pills(s)))
    rec(lang + ' chapter 19 audio ends: count goes to 1', count(s) == 1, s['prog'])
    rec(lang + ' chapter 19 audio ends: reader moves on to chapter 20', s['active'] == 20 and s['ch'] == 20, (s['active'], s['ch']))
    saved = json.loads(s['saved'] or '{}').get('e3-8', {}).get('chDone', {})
    rec(lang + ' chapter 19 check is saved in progress storage (Sync reads the same record)', saved.get('0') == [19], saved)

    # chapter 20 ends -> 21
    await play(pg)
    ch = await finish(pg)
    s = await st(pg)
    rec(lang + ' chapter 20 audio ends: Ch 20 checked, count 2, moves on to 21', ch == 20 and 20 in done_pills(s) and count(s) == 2 and s['active'] == 21, (ch, done_pills(s), s['prog'], s['active']))

    # already checked chapter: check 21 with the CTA, go back to 21, let its audio end
    await pg.click('.rdr-pill[data-rdr-ch="21"]'); await pg.wait_for_timeout(800)
    # mark 22? instead mark 21 via keyboard Right arrow (same path as swipe / CTA), which moves to 22
    await pg.evaluate("document.querySelector('.rdr-body').focus()")
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(1000)
    s = await st(pg)
    rec(lang + ' Right arrow (CTA path) checks 21 and moves to 22', 21 in done_pills(s) and count(s) == 3 and s['active'] == 22, (done_pills(s), s['prog'], s['active']))
    await goto_ch(pg, 21)
    await play(pg)
    ch = await finish(pg)
    s = await st(pg)
    rec(lang + ' already-checked chapter 21 ends: stays checked, count still 3', ch == 21 and 21 in done_pills(s) and count(s) == 3, (ch, done_pills(s), s['prog']))
    rec(lang + ' already-checked chapter 21 ends: moves on to 22', s['active'] == 22, s['active'])

    # last chapter of the passage: 2 Samuel 24
    await goto_ch(pg, 24)
    await play(pg)
    ch = await finish(pg)
    s = await st(pg)
    rec(lang + ' last chapter of the passage (2 Samuel 24) ends: checked, count 4', ch == 24 and 24 in done_pills(s) and count(s) == 4, (ch, done_pills(s), s['prog']))

    # last chapter of the whole reading: Psalm 145
    await show_passage(pg, 2)
    s = await st(pg)
    last = s['pills'][-1]['c'] if s['pills'] else None
    await goto_ch(pg, last)
    before = count(await st(pg))
    await play(pg)
    ch = await finish(pg)
    s = await st(pg)
    rec(lang + ' last chapter of the reading (Psalm %s) ends: checked' % last, ch == last and last in done_pills(s), (ch, done_pills(s)))
    rec(lang + ' last chapter of the reading ends: count goes up by one', count(s) == before + 1, (before, s['prog']))
    rec(lang + ' no console or page errors', not errs, errs[:5])
    await ctx.close()

async def run_block_done(b):
    # a short reading whose every chapter is checked: finishing the last chapter's audio makes the reading Done, as the CTA does
    ctx = await b.new_context(viewport={'width': 390, 'height': 844})
    pg = await ctx.new_page()
    errs = []; pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(base + '/'); await pg.wait_for_timeout(1000)
    bid = 'e2-8'  # Ruth 1-4
    rec('short multi-chapter block found for the Done check', bool(bid), bid)
    if bid:
        await open_block(pg, bid)
        pills = [p['c'] for p in (await st(pg))['pills']]
        for c in pills[:-1]:
            await goto_ch(pg, c); await pg.evaluate("document.querySelector('.rdr-body').focus()"); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(800)
        await goto_ch(pg, pills[-1])
        s = await st(pg)
        rec('all but the last chapter checked by the CTA path', count(s) == len(pills) - 1 and s['status'] != 'completed', (pills, s['prog'], s['status']))
        await play(pg)
        ch = await finish(pg)
        s = await st(pg)
        rec('last chapter audio ends: checked and the reading becomes Done', ch == pills[-1] and s['status'] == 'completed', (ch, s['prog'], s['status']))
    rec('Done check: no console or page errors', not errs, errs[:5])
    await ctx.close()

def static():
    for f in ('preview/index.html', 'preview/es/index.html', 'index.html', 'es/index.html'):
        s = open(os.path.join(REPO, f), encoding='utf-8').read()
        rec(f + ' carries the audio auto-complete module', s.count('id="ttsAudioAutoCompleteJs"') == 1 and s.count('window.ttsAudioChapterDone = function') == 1)
    for f in ('index.html', 'es/index.html'):
        s = open(os.path.join(REPO, f), encoding='utf-8').read()
        rec('live ' + f + ' does not carry the lock-screen audio module (ttsLockAudioJs, staging only)', 'ttsLockAudioJs' not in s)
    d = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', 'scripture', 'audio', 'preview/scripture', 'preview/audio'], cwd=REPO).returncode
    rec('scripture JSON and audio files unchanged (git diff empty)', d == 0)

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        await run_lang(b, 'en'); await run_lang(b, 'es'); await run_lang(b, 'en', False); await run_lang(b, 'es', False); await run_block_done(b)
        await b.close()
    static()
    print('TOTAL', sum(R), '/', len(R))
asyncio.run(main())
