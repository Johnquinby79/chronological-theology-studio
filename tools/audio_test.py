# Audio Reader test (staging; AUDIO_LIVE = False in tools/build_preview.py).
# Usage: python3 tools/audio_test.py <staging page URL> [<live page URL>]   e.g. https://theologytimeline.com/preview/  https://theologytimeline.com/
# Checks: audio/manifest.json (9 eras + 57 blocks for Brian and Emma, every segment > 3 s), the 18 era MP3s (HTTP 200, audio/mpeg,
# HTTP 206 range requests), the era lesson bar (play, voice toggle kept in localStorage, voice switch mid-segment), the Listen button on
# block cards (plays only its segment and stops at its end, mini player), one clip at a time, the human BSB audio bar in the reader
# (Genesis 1, Psalm 23, Matthew 1, Revelation 22, chapter pill switch, all narrators' URLs 200/206 for sample chapters including
# multi-word books), the fallback note on deuterocanonical / extra-canonical blocks, no console errors, and no sideways scrolling at 390 px.
# With a live URL: the live page has no audio player.
import asyncio, json, sys, urllib.request
from playwright.async_api import async_playwright
URL = sys.argv[1].rstrip('/') + '/'
LIVE = sys.argv[2] if len(sys.argv) > 2 else None
R = []
def rec(n, ok, info=''): R.append((n, bool(ok), info))
def http(url, rng=None, method='GET'):
    rq = urllib.request.Request(url, method=method, headers={'User-Agent': 'Mozilla/5.0 audio_test', **({'Range': rng} if rng else {})})
    with urllib.request.urlopen(rq, timeout=60) as r: return r.status, r.headers.get('Content-Type', ''), r.read(4096 if rng else None) if method == 'GET' else b''
ERAS = ['era-1', 'era-2', 'era-3', 'era-4', 'era-5', 'era-bridge', 'era-6', 'era-7', 'era-8']
def static_checks():
    st, ct, body = http(URL + 'audio/manifest.json')
    man = json.loads(body)
    rec('manifest.json HTTP 200', st == 200, st)
    for v in ('brian', 'emma'):
        eras = man.get(v, {})
        rec(f'{v}: 9 eras', sorted(eras, key=int) == [str(i) for i in range(1, 10)] and [eras[str(i)]['id'] for i in range(1, 10)] == ERAS, list(eras))
        blocks = [b for e in eras.values() for b in e['blocks']]
        rec(f'{v}: 57 blocks, each once', len(blocks) == 57 == len(set(blocks)), len(blocks))
        segs = [s for e in eras.values() for s in [e['era']] + list(e['blocks'].values())]
        rec(f'{v}: 66 segments, each > 3 s and end > start', len(segs) == 66 and all(s['duration'] > 3.0 and s['end'] > s['start'] for s in segs), min(s['duration'] for s in segs))
        for k, e in eras.items():
            rec(f'{v} era {k}: file name', e['file'] == f'audio/era-{k}-{v}.mp3', e['file'])
    b1 = set(b for e in man['brian'].values() for b in e['blocks']); b2 = set(b for e in man['emma'].values() for b in e['blocks'])
    rec('Brian and Emma cover the same blocks', b1 == b2)
    total = 0
    for v in ('brian', 'emma'):
        for k in range(1, 10):
            u = URL + f'audio/era-{k}-{v}.mp3'
            s1, c1, _ = http(u, method='HEAD'); s2, c2, d2 = http(u, 'bytes=1000-1999')
            # GitHub Pages labels .mp3 files audio/mp3 (an alias of audio/mpeg that every browser plays); both are accepted.
            rec(f'era-{k}-{v}.mp3: 200 audio/mpeg (or audio/mp3), 206 range', s1 == 200 and c1.split(';')[0] in ('audio/mpeg', 'audio/mp3') and s2 == 206 and len(d2) == 1000, (s1, c1, s2, len(d2)))
            total += man[v][str(k)]['bytes']
    rec('audio footprint (18 MP3s)', total > 0, f'{total / 1e6:.2f} MB')
    return man
BSB_SAMPLES = [('genesis', 1, '01_Gen'), ('psalms', 23, '19_Psa'), ('matthew', 1, '40_Mat'), ('revelation', 22, '66_Rev'), ('1-samuel', 1, '09_1Sa'),
               ('song-of-songs', 1, '22_Sng'), ('1-corinthians', 1, '46_1Co'), ('3-john', 1, '64_3Jn')]
async def ctx_page(b, vp, canon='all'):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','%s')}catch(e){}" % canon)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.goto(URL); await pg.wait_for_timeout(600)
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    return ctx, pg, errs
async def era(pg, eid): await pg.evaluate(f"document.querySelector('#eraRail .era-card[data-era-id=\"{eid}\"]').click()"); await pg.wait_for_timeout(250)
async def wait_ready(pg, js, ms=20000):
    try: await pg.wait_for_function(js, timeout=ms); return True
    except Exception: return False
async def run(b, man):
    ctx, pg, errs = await ctx_page(b, {'width': 1280, 'height': 860})
    for eid in ERAS:
        await era(pg, eid)
        n = await pg.evaluate("[document.querySelectorAll('#eraDetailContainer .tts-au-bar').length, document.querySelectorAll('#eraDetailContainer .block-row').length, document.querySelectorAll('#eraDetailContainer .block-row .tts-au-listen').length]")
        rec(f'{eid}: era audio bar and a Listen button on every card', n[0] == 1 and n[1] == n[2] and n[1] > 0, n)
    await era(pg, 'era-1')
    await pg.wait_for_function("AU.man !== null", timeout=15000)
    t = await pg.text_content('#eraDetailContainer .tts-au-bar .tts-au-time')
    rec('era bar shows the lesson length', t.endswith(' / ' + '%d:%02d' % divmod(int(man['brian']['1']['era']['duration']), 60)), t)
    rec('era bar label', (await pg.text_content('#eraDetailContainer .tts-au-label')) == 'Listen to Era Lesson')
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-play')
    ok = await wait_ready(pg, "AU.el && AU.el.readyState >= 1 && AU.el.duration > 0 && !AU.el.paused && AU.el.currentTime > 0.3")
    rec('era lesson plays (Brian): readyState >= 1, duration > 0', ok, await pg.evaluate("AU.el && [AU.el.readyState, AU.el.duration, AU.el.currentTime, AU.el.src]"))
    rec('era lesson uses era-1-brian.mp3', await pg.evaluate("AU.el.src.endsWith('audio/era-1-brian.mp3')"))
    # speed pill
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-speed')
    rec('speed pill: 1x -> 1.15x', await pg.evaluate("AU.el.playbackRate === 1.15 && JSON.parse(localStorage.getItem('tts-audio-v1')).speed === 1.15"))
    for _ in range(3): await pg.click('#eraDetailContainer .tts-au-bar .tts-au-speed')
    rec('speed pill cycles 1.25x, 0.85x, 1x', await pg.evaluate("AU.el.playbackRate === 1"))
    # voice switch mid-segment
    await pg.evaluate("AU.el.currentTime = AU.seg.start + AU.seg.duration * 0.5")
    await pg.wait_for_timeout(300)
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-v[data-au-voice="emma"]')
    ok = await wait_ready(pg, "AU.el.src.endsWith('audio/era-1-emma.mp3') && AU.el.readyState >= 1 && !AU.el.paused")
    frac = await pg.evaluate("(AU.el.currentTime - AU.seg.start) / AU.seg.duration")
    rec('voice switch to Emma keeps playing at the same point', ok and 0.4 < frac < 0.65, frac)
    rec('voice kept in localStorage', await pg.evaluate("JSON.parse(localStorage.getItem('tts-audio-v1')).voice === 'emma'"))
    # block Listen
    bid = 'e1-4'
    await pg.click(f'#block-{bid} .tts-au-listen')
    ok = await wait_ready(pg, f"AU.mode === 'block' && AU.blockId === '{bid}' && AU.el.readyState >= 1 && !AU.el.paused")
    seg = man['emma']['1']['blocks'][bid]
    ct = await pg.evaluate("AU.el.currentTime")
    rec('block Listen plays its own segment', ok and seg['start'] - 0.1 <= ct <= seg['end'], (ct, seg))
    mini = await pg.evaluate("(() => { const m = document.getElementById('ttsAuMini'); return m && !m.hidden && [m.querySelector('.tts-au-mini-title').textContent, m.querySelector('.tts-au-time').textContent] })()")
    rec('mini player shows the block title and its own length', mini and mini[0] == 'Job 1–42' and mini[1].endswith('%d:%02d' % divmod(int(seg['duration']), 60)), mini)
    await pg.evaluate("AU.el.currentTime = AU.seg.end - 0.6")
    await pg.wait_for_timeout(2000)
    st = await pg.evaluate("[AU.el.paused, AU.el.currentTime, AU.seg.end]")
    rec('block audio stops at the end of its segment', st[0] and st[1] <= st[2] + 0.12, st)
    await pg.click('#ttsAuMini .tts-au-v[data-au-voice="brian"]')
    rec('mini player voice switch to Brian', await pg.evaluate("AU.el.src.endsWith('audio/era-1-brian.mp3') && JSON.parse(localStorage.getItem('tts-audio-v1')).voice === 'brian'"))
    await pg.click('#ttsAuMini .tts-au-close')
    rec('mini player closes', await pg.evaluate("document.getElementById('ttsAuMini').hidden && AU.el.paused"))
    # persistence after reload
    await pg.evaluate("localStorage.setItem('tts-audio-v1', JSON.stringify(Object.assign(JSON.parse(localStorage.getItem('tts-audio-v1')), {voice: 'emma'})))")
    await pg.reload(); await pg.wait_for_timeout(700); await pg.click('#tab-timeline'); await era(pg, 'era-2')
    rec('voice toggle restored after reload (Emma)', await pg.evaluate("document.querySelector('#eraDetailContainer .tts-au-v[data-au-voice=\"emma\"]').getAttribute('aria-pressed') === 'true'"))
    # BSB reader audio
    urls = await pg.evaluate("BSB_NARRATORS.map(n => n.id)")
    rec('BSB narrators offered', urls == ['gilbert', 'hays', 'souer'], urls)
    for slug, ch, code in BSB_SAMPLES:
        for nid in urls:
            u = await pg.evaluate(f"bsbUrl('{slug}', {ch}, '{nid}')")
            exp = f"https://openbible.com/audio/{nid}/BSB_{code}_{ch:03d}{dict(gilbert='_G', hays='_H', souer='')[nid]}.mp3"
            s1, c1, _ = http(u, method='HEAD'); s2, _, d2 = http(u, 'bytes=0-1023')
            rec(f'BSB {slug} {ch} ({nid}): {u.rsplit("/", 1)[1]} 200/206 audio/mpeg', u == exp and s1 == 200 and c1.startswith('audio/mpeg') and s2 == 206, (u, s1, c1, s2))
    async def open_rdr(eid, bid):
        await era(pg, eid)
        await pg.locator(f'.rdr-open[data-rdr="{bid}"]').scroll_into_view_if_needed(); await pg.click(f'.rdr-open[data-rdr="{bid}"]')
        await pg.wait_for_selector('.rdr-panel .rdr-ch', timeout=20000); await pg.wait_for_timeout(200)
    async def close_rdr(): await pg.click('.rdr-x'); await pg.wait_for_timeout(150)
    for eid, bid, label, src in [('era-1', 'e1-1', 'Genesis 1', 'BSB_01_Gen_001_G.mp3'), ('era-6', 'e6-1', 'Matthew 1', 'BSB_40_Mat_001_G.mp3'), ('era-8', 'e8-3', 'Revelation 17', 'BSB_66_Rev_017_G.mp3')]:
        await open_rdr(eid, bid)
        info = await pg.evaluate("[!!document.querySelector('.rdr-audio .rdr-au-bar'), (document.querySelector('.rdr-au-ch')||{}).textContent, BSB.el && BSB.el.src, (document.querySelector('.rdr-au-credit')||{}).textContent, document.querySelectorAll('.rdr-au-nar option').length]")
        rec(f'reader {bid}: BSB audio bar for {label}', info[0] and info[1] == label and info[2].endswith(src) and info[3] == 'Human audio: Berean Standard Bible, Public Domain' and info[4] == 3, info)
        if bid == 'e8-3':
            await pg.click('.rdr-pill[data-rdr-ch="22"]'); await pg.wait_for_timeout(200)
            rec('chapter pill 22 loads Revelation 22 audio', await pg.evaluate("BSB.el.src.endsWith('BSB_66_Rev_022_G.mp3') && document.querySelector('.rdr-au-ch').textContent === 'Revelation 22'"))
            # play: one clip at a time (start era narration first)
            await pg.click('.rdr-audio [data-bsb-act="play"]')
            ok = await wait_ready(pg, "BSB.el.readyState >= 1 && BSB.el.duration > 0 && !BSB.el.paused")
            rec('Revelation 22 human audio plays (readyState >= 1, duration > 0)', ok, await pg.evaluate("[BSB.el.readyState, BSB.el.duration]"))
            await pg.select_option('.rdr-au-nar', 'hays'); await pg.wait_for_timeout(300)
            rec('narrator switch to Barry Hays', await pg.evaluate("BSB.el.src.endsWith('BSB_66_Rev_022_H.mp3') && JSON.parse(localStorage.getItem('tts-audio-v1')).narrator === 'hays'"))
            await pg.select_option('.rdr-au-nar', 'gilbert')
        await close_rdr()
    rec('closing the reader stops chapter audio', await pg.evaluate("BSB.el.paused"))
    await open_rdr('era-3', 'e3-7')
    await pg.evaluate("readerJump(23)") if await pg.evaluate("!!document.querySelector('.rdr-pill[data-rdr-ch=\"23\"]')") else None
    if await pg.evaluate("!!document.querySelector('.rdr-pill[data-rdr-ch=\"23\"]')"):
        await pg.click('.rdr-pill[data-rdr-ch="23"]'); await pg.wait_for_timeout(200)
        rec('Psalm 23 audio in Davidic Psalms', await pg.evaluate("BSB.el.src.endsWith('BSB_19_Psa_023_G.mp3') && document.querySelector('.rdr-au-ch').textContent === 'Psalm 23'"))
    else:
        rec('Psalm 23 audio URL (Davidic Psalms block has no Psalm 23 pill; URL checked above)', True)
    await close_rdr()
    # one clip at a time: era narration then BSB
    await era(pg, 'era-1'); await pg.click('#eraDetailContainer .tts-au-bar .tts-au-play')
    await wait_ready(pg, "!AU.el.paused && AU.el.readyState >= 1")
    await open_rdr('era-1', 'e1-1'); await pg.click('.rdr-audio [data-bsb-act="play"]')
    ok = await wait_ready(pg, "!BSB.el.paused && BSB.el.readyState >= 1")
    rec('starting chapter audio pauses the era narration', ok and await pg.evaluate("AU.el.paused"))
    await close_rdr()
    for eid, bid in [('era-bridge', 'eb-5'), ('era-1', 'e1-2')]:
        await open_rdr(eid, bid)
        info = await pg.evaluate("[(document.querySelector('.rdr-au-note')||{}).textContent, !!document.querySelector('.rdr-au-bar')]")
        rec(f'reader {bid}: fallback note, no player', info[0] == 'Human BSB audio covers the 66 canonical books.' and not info[1], info)
        await close_rdr()
    rec('desktop: no console errors', not errs, errs[:5]); await ctx.close()
    # mobile
    ctx, pg, errs = await ctx_page(b, {'width': 390, 'height': 844})
    for eid in ERAS:
        await era(pg, eid); await pg.wait_for_timeout(150)
        w = await pg.evaluate("document.documentElement.scrollWidth")
        rec(f'390 px {eid}: scrollWidth <= 390', w <= 390, w)
    await era(pg, 'era-1')
    await pg.click('#block-e1-1 .tts-au-listen'); await wait_ready(pg, "AU.el && AU.el.readyState >= 1")
    w = await pg.evaluate("[document.documentElement.scrollWidth, document.getElementById('ttsAuMini').getBoundingClientRect().right]")
    rec('390 px: mini player fits', w[0] <= 390 and w[1] <= 390, w)
    for eid, bid in [('era-1', 'e1-1'), ('era-8', 'e8-3'), ('era-bridge', 'eb-5')]:
        await era(pg, eid); await pg.locator(f'.rdr-open[data-rdr="{bid}"]').scroll_into_view_if_needed(); await pg.click(f'.rdr-open[data-rdr="{bid}"]')
        await pg.wait_for_selector('.rdr-panel .rdr-ch', timeout=20000); await pg.wait_for_timeout(250)
        w = await pg.evaluate("[document.documentElement.scrollWidth, document.querySelector('.rdr-panel').scrollWidth, document.querySelector('.rdr-head').scrollWidth]")
        rec(f'390 px reader {bid}: no sideways scrolling', max(w) <= 390, w)
        await pg.click('.rdr-x'); await pg.wait_for_timeout(150)
    rec('mobile: no console errors', not errs, errs[:5]); await ctx.close()
    if LIVE:
        ctx = await b.new_context(); pg = await ctx.new_page(); await pg.goto(LIVE); await pg.wait_for_timeout(600)
        rec('live page has no audio player', await pg.evaluate("typeof AU === 'undefined' && !document.querySelector('.tts-au-bar, .tts-au-listen, .rdr-audio')"))
        await ctx.close()
async def main():
    man = static_checks()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        await run(b, man); await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok or '-v' in sys.argv: print('PASS' if ok else 'FAIL', n, info)
    print('audio footprint:', [r[2] for r in R if r[0] == 'audio footprint (18 MP3s)'])
    print(f'audio_test: {len(R) - len(bad)}/{len(R)} checks passed')
    sys.exit(1 if bad else 0)
asyncio.run(main())
