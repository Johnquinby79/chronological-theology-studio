# Audio Reader test (staging and live; AUDIO_LIVE = True in tools/build_preview.py since the live release of 2026-12-11).
# Usage: python3 tools/audio_test.py <staging page URL> [<live page URL>]   e.g. https://theologytimeline.com/preview/  https://theologytimeline.com/
# Checks: audio/manifest.json (9 eras + 57 blocks for Brian and Emma, every segment > 3 s), the 18 era MP3s (HTTP 200, audio/mpeg,
# HTTP 206 range requests), the era lesson bar (play, voice toggle kept in localStorage, voice switch mid-segment), the Listen button on
# block cards (plays only its segment and stops at its end, mini player), one clip at a time, the human BSB audio bar in the reader
# (Genesis 1, Psalm 23, Matthew 1, Revelation 22, chapter pill switch, all narrators' URLs 200/206 for sample chapters including
# multi-word books), the fallback note on deuterocanonical / extra-canonical blocks, no console errors, and no sideways scrolling at 390 px.
# Sections (tools/audio_build_extra.py): manifest "sections" (welcome 1, words 109, threads 5, lenses 9 for both voices), every section MP3
# (200 / 206), the Listen buttons on Start Here, every Tradition Perspectives panel, every Key Word Study card and every Red Thread,
# segment playback and end-stop, voice switch mid-clip, one clip at a time, canon skipping (Protestant: 1 Enoch stop skipped), 390 px.
# With a live URL: the live page has the audio player and serves the same audio/manifest.json (AUDIO_LIVE = True since 2026-12-11).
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
SECTIONS = {'welcome': 1, 'words': 179 if '/preview/' in URL else 109, 'threads': 5, 'lenses': 9, 'reference': 1}  # staging has 70 added Key Word Studies (TB-105, VOCAB_EXPAND_LIVE = False); live still has 109  # reference: 5. Reference overview (2026-12-12)
def section_checks(man):
    S = man.get('sections', {})
    rec('manifest: 5 narrated sections', sorted(S) == sorted(SECTIONS), list(S))
    total = 0; files = set()
    for sec, n in SECTIONS.items():
        for v in ('brian', 'emma'):
            x = S.get(sec, {}).get(v, {'segments': {}, 'files': {}}); segs = x['segments']
            rec(f'{sec} ({v}): {n} segments, each > 3 s, end > start, inside its file', len(segs) == n and all(s['duration'] > 3.0 and s['end'] > s['start'] and s['file'] in x['files'] and s['end'] <= x['files'][s['file']]['duration'] + 0.05 for s in segs.values()), len(segs))
            rec(f'{sec} ({v}): sprite file names', all(f.startswith(f'audio/{sec}') and f.endswith(f'-{v}.mp3') for f in x['files']), list(x['files']))
            for f, meta in x['files'].items(): files.add(f); total += meta['bytes']
        rec(f'{sec}: Brian and Emma cover the same segments', set(S[sec]['brian']['segments']) == set(S[sec]['emma']['segments']))
    for f in sorted(files):
        s1, c1, _ = http(URL + f, method='HEAD'); s2, c2, d2 = http(URL + f, 'bytes=1000-1999')
        rec(f'{f.split("/")[1]}: 200 audio/mpeg (or audio/mp3), 206 range', s1 == 200 and c1.split(';')[0] in ('audio/mpeg', 'audio/mp3') and s2 == 206 and len(d2) == 1000, (s1, c1, s2, len(d2)))
    rec('section audio footprint', total > 0, f'{len(files)} MP3s, {total / 1e6:.2f} MB')
    return files
async def _np(ctx):  # new page with the staging Sync prompt (shown after closing the reader) kept out of the way
    pg = await ctx.new_page()
    await pg.add_init_script("try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}")
    return pg

async def play_ok(pg, sec, sid):
    return await wait_ready(pg, f"AU.mode === 'sec' && AU.eraKey === '{sec}' && AU.blockId === '{sid}' && AU.el.readyState >= 1 && !AU.el.paused && AU.el.currentTime >= AU.seg.start - 0.1 && AU.el.currentTime <= AU.seg.end")
async def end_stop(pg):
    await pg.evaluate("AU.el.currentTime = AU.seg.end - 0.6"); await pg.wait_for_timeout(2000)
    st = await pg.evaluate("[AU.el.paused, AU.el.currentTime, AU.seg.end]")
    return st[0] and st[1] <= st[2] + 0.12, st
async def run_sections(b, man):
    S = man['sections']
    ctx = await b.new_context(viewport={'width': 1280, 'height': 860}); pg = await _np(ctx); errs = []
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','all');localStorage.setItem('tts-audio-v1',JSON.stringify({voice:'brian',speed:1}))}catch(e){}")
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.goto(URL); await pg.wait_for_timeout(700)
    # welcome
    await pg.click('#tab-start'); await pg.wait_for_timeout(200)
    rec('Start Here: one welcome Listen button', await pg.locator('#view-start .tts-au-listen[data-au-sec="welcome"][data-au-seg="start"]').count() == 1)
    await pg.click('#view-start .tts-au-listen[data-au-sec="welcome"]')
    ok = await play_ok(pg, 'welcome', 'start')
    rec('welcome plays welcome-brian.mp3 in the mini player', ok and await pg.evaluate("AU.el.src.split('?')[0].endsWith('audio/welcome-brian.mp3') && !document.getElementById('ttsAuMini').hidden && document.querySelector('.tts-au-mini-title').textContent === 'Welcome to Theology Timeline Studio'"))
    d = S['welcome']['brian']['segments']['start']['duration']
    rec('welcome length 35-60 s (Brian)', 35 <= d <= 60, d)
    await pg.evaluate("AU.el.currentTime = AU.seg.start + AU.seg.duration * 0.5"); await pg.wait_for_timeout(300)
    await pg.click('#ttsAuMini .tts-au-v[data-au-voice="emma"]')
    ok = await wait_ready(pg, "AU.el.src.split('?')[0].endsWith('audio/welcome-emma.mp3') && AU.el.readyState >= 1 && !AU.el.paused")
    frac = await pg.evaluate("(AU.el.currentTime - AU.seg.start) / AU.seg.duration")
    rec('welcome: voice switch to Emma mid-clip keeps the point', ok and 0.4 < frac < 0.65, frac)
    ok, st = await end_stop(pg); rec('welcome stops at the end of its segment', ok, st)
    # lenses: every era
    await pg.click('#tab-seminar'); await pg.wait_for_timeout(250)
    for eid in ERAS:
        await pg.click(f'.sem-pill[data-sem-id="{eid}"]'); await pg.wait_for_timeout(200)
        n = await pg.evaluate(f"document.querySelectorAll('#seminarContentContainer .tts-au-listen[data-au-sec=\"lenses\"][data-au-seg=\"{eid}\"]').length")
        cards = await pg.evaluate("[...document.querySelectorAll('#seminarContentContainer .ws-card')].map(c => { const b = c.querySelector('.tts-au-listen[data-au-sec=\"words\"]'); return b ? b.dataset.auSeg : null; })")
        rec(f'{eid}: Tradition Perspectives Listen button', n == 1, n)
        rec(f'{eid}: a Listen button on every Key Word Study card shown, each in the manifest', cards and all(c and c in S['words']['emma']['segments'] for c in cards), cards)
    await pg.click('.sem-pill[data-sem-id="era-3"]'); await pg.wait_for_timeout(200)
    await pg.click('#seminarContentContainer .tts-au-listen[data-au-sec="lenses"]')
    ok = await play_ok(pg, 'lenses', 'era-3')
    rec('lenses era-3 plays (Emma) with the mini title', ok and await pg.evaluate("AU.el.src.split('?')[0].endsWith('audio/lenses-emma.mp3') && document.querySelector('.tts-au-mini-title').textContent === 'Traditions: Era 3'"))
    rec('lenses Listen button shows as on', await pg.evaluate("document.querySelector('#seminarContentContainer .tts-au-listen[data-au-sec=\"lenses\"]').getAttribute('aria-pressed') === 'true'"))
    ok, st = await end_stop(pg); rec('lenses stops at the end of its segment', ok, st)
    # every word study id in the page has a segment
    allw = await pg.evaluate("Object.entries(WORDS_BY_ERA).flatMap(([e, p]) => p.map(w => e + '/' + w.id))")
    rec('every Key Word Study in WORDS_BY_ERA has a segment (both voices)', len(allw) == SECTIONS['words'] and all(w in S['words']['brian']['segments'] and w in S['words']['emma']['segments'] for w in allw), len(allw))
    btn = '#seminarContentContainer .ws-card .tts-au-listen'
    sid = await pg.get_attribute(btn, 'data-au-seg'); await pg.click(btn)
    ok = await play_ok(pg, 'words', sid)
    rec(f'word study {sid} plays its own segment', ok, await pg.evaluate("[AU.el.src, AU.el.currentTime, AU.seg.start, AU.seg.end]"))
    await pg.evaluate("AU.el.currentTime = AU.seg.start + AU.seg.duration * 0.5"); await pg.wait_for_timeout(300)
    await pg.click('#ttsAuMini .tts-au-v[data-au-voice="brian"]')
    ok = await wait_ready(pg, "/audio\\/words(-\\d)?-brian\\.mp3(\\?|$)/.test(AU.el.src) && AU.el.readyState >= 1 && !AU.el.paused")
    frac = await pg.evaluate("(AU.el.currentTime - AU.seg.start) / AU.seg.duration")
    rec('word study: voice switch to Brian mid-clip keeps the point', ok and 0.4 < frac < 0.65, frac)
    ok, st = await end_stop(pg); rec('word study stops at the end of its segment', ok, st)
    # a word study in the last sprite, if split
    last = sorted(S['words']['brian']['files'])[-1]
    lid = [k for k, s in S['words']['brian']['segments'].items() if s['file'] == last][-1]
    await pg.evaluate(f"auStart('sec', 'words', '{lid}')"); ok = await play_ok(pg, 'words', lid)
    rec(f'word study {lid} plays from {last.split("/")[1]}', ok and await pg.evaluate(f"AU.el.src.split('?')[0].endsWith('{last}')"))
    # starting one clip pauses the other: era lesson while a word study plays
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(250); await era(pg, 'era-1')
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-play')
    ok = await wait_ready(pg, "AU.mode === 'era' && AU.el.src.split('?')[0].endsWith('audio/era-1-brian.mp3') && !AU.el.paused")
    rec('era lesson takes over from the word study (one clip at a time), mini player hidden', ok and await pg.evaluate("document.getElementById('ttsAuMini').hidden"))
    # threads
    await pg.click('#tab-threads'); await pg.wait_for_timeout(250)
    for th in S['threads']['brian']['segments']:
        await pg.click(f'.thread-pill[data-thread-id="{th}"]'); await pg.wait_for_timeout(150)
        n = await pg.evaluate(f"document.querySelectorAll('#threadDetailContainer .tts-au-listen[data-au-sec=\"threads\"][data-au-seg=\"{th}\"]').length")
        rec(f'Red Thread {th}: Listen button', n == 1, n)
    await pg.click('.thread-pill[data-thread-id="kingdom"]'); await pg.wait_for_timeout(150)
    await pg.click('#threadDetailContainer .tts-au-listen')
    ok = await play_ok(pg, 'threads', 'kingdom')
    rec('Red Thread kingdom plays threads-brian.mp3, title in mini player', ok and await pg.evaluate("AU.el.src.split('?')[0].endsWith('audio/threads-brian.mp3') && document.querySelector('.tts-au-mini-title').textContent === 'Red Thread: Kingdom & Messianic Kingship'"))
    rec('Show everything: no parts skipped', await pg.evaluate("AU.seg.skips.length === 0"))
    await pg.evaluate("AU.el.currentTime = AU.seg.start + AU.seg.duration * 0.4"); await pg.wait_for_timeout(300)
    await pg.click('#ttsAuMini .tts-au-v[data-au-voice="emma"]')
    ok = await wait_ready(pg, "AU.el.src.split('?')[0].endsWith('audio/threads-emma.mp3') && AU.el.readyState >= 1 && !AU.el.paused")
    frac = await pg.evaluate("auPos() / AU.seg.duration")
    rec('Red Thread: voice switch to Emma mid-clip keeps the point', ok and 0.3 < frac < 0.55, frac)
    ok, st = await end_stop(pg); rec('Red Thread stops at the end of its segment', ok, st)
    await pg.click('#ttsAuMini .tts-au-close')
    rec('desktop sections: no console errors', not errs, errs[:5]); await ctx.close()
    # Protestant canon: the 1 Enoch stop of the kingdom thread is skipped
    ctx = await b.new_context(); pg = await _np(ctx)
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','protestant')}catch(e){}")
    await pg.goto(URL); await pg.wait_for_timeout(700); await pg.click('#tab-threads'); await pg.wait_for_timeout(200)
    await pg.click('.thread-pill[data-thread-id="kingdom"]'); await pg.wait_for_timeout(150); await pg.click('#threadDetailContainer .tts-au-listen')
    ok = await play_ok(pg, 'threads', 'kingdom')
    sk = await pg.evaluate("[AU.seg.skips, AU.seg.duration, AU.man.sections.threads[auPrefs().voice].segments.kingdom.duration]")
    rec('Protestant canon: the hidden 1 Enoch stop is skipped (1 range, shorter length)', ok and len(sk[0]) == 1 and sk[1] < sk[2] - 3, sk)
    await pg.evaluate(f"AU.el.currentTime = {sk[0][0][0]} + 0.05" if sk[0] else "0"); await pg.wait_for_timeout(900)
    ct = await pg.evaluate("AU.el.currentTime")
    rec('Protestant canon: playback jumps over the hidden stop', bool(sk[0]) and ct >= sk[0][0][1] - 0.05, (ct, sk[0]))
    await ctx.close()
    # 390 px
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}); pg = await _np(ctx)
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','all')}catch(e){}")
    await pg.goto(URL); await pg.wait_for_timeout(700)
    await pg.click('#tab-start'); await pg.wait_for_timeout(200); await pg.click('#view-start .tts-au-listen')
    await wait_ready(pg, "AU.el && AU.el.readyState >= 1")
    w = await pg.evaluate("[document.documentElement.scrollWidth, document.getElementById('ttsAuMini').getBoundingClientRect().right]")
    rec('390 px Start Here with the mini player: no sideways scrolling', w[0] <= 390 and w[1] <= 390, w)
    await pg.click('#tab-seminar'); await pg.wait_for_timeout(200)
    for eid in ERAS:
        await pg.click(f'.sem-pill[data-sem-id="{eid}"]'); await pg.wait_for_timeout(150)
        w = await pg.evaluate("document.documentElement.scrollWidth")
        rec(f'390 px seminar {eid} (traditions + word studies): scrollWidth <= 390', w <= 390, w)
    await pg.click('#tab-threads'); await pg.wait_for_timeout(200)
    for th in S['threads']['brian']['segments']:
        await pg.click(f'.thread-pill[data-thread-id="{th}"]'); await pg.wait_for_timeout(150)
        w = await pg.evaluate("document.documentElement.scrollWidth")
        rec(f'390 px Red Thread {th}: scrollWidth <= 390', w <= 390, w)
    await ctx.close()
BSB_SAMPLES = [('genesis', 1, '01_Gen'), ('psalms', 23, '19_Psa'), ('matthew', 1, '40_Mat'), ('revelation', 22, '66_Rev'), ('1-samuel', 1, '09_1Sa'),
               ('song-of-songs', 1, '22_Sng'), ('1-corinthians', 1, '46_1Co'), ('3-john', 1, '64_3Jn')]
async def ctx_page(b, vp, canon='all'):
    ctx = await b.new_context(viewport=vp); pg = await _np(ctx); errs = []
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
    rec('era lesson uses era-1-brian.mp3', await pg.evaluate("AU.el.src.split('?')[0].endsWith('audio/era-1-brian.mp3')"))
    # speed pill
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-speed')
    rec('speed pill: 1x -> 1.15x', await pg.evaluate("Math.abs(AU.el.playbackRate - 1.15 * (typeof AU_NARR_RATE === 'number' ? AU_NARR_RATE : 1)) < 1e-6 && JSON.parse(localStorage.getItem('tts-audio-v1')).speed === 1.15"))
    for _ in range(3): await pg.click('#eraDetailContainer .tts-au-bar .tts-au-speed')
    rec('speed pill cycles 1.25x, 0.85x, 1x', await pg.evaluate("Math.abs(AU.el.playbackRate - (typeof AU_NARR_RATE === 'number' ? AU_NARR_RATE : 1)) < 1e-6"))
    # voice switch mid-segment
    await pg.evaluate("AU.el.currentTime = AU.seg.start + AU.seg.duration * 0.5")
    await pg.wait_for_timeout(300)
    await pg.click('#eraDetailContainer .tts-au-bar .tts-au-v[data-au-voice="emma"]')
    ok = await wait_ready(pg, "AU.el.src.split('?')[0].endsWith('audio/era-1-emma.mp3') && AU.el.readyState >= 1 && !AU.el.paused")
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
    rec('mini player voice switch to Brian', await pg.evaluate("AU.el.src.split('?')[0].endsWith('audio/era-1-brian.mp3') && JSON.parse(localStorage.getItem('tts-audio-v1')).voice === 'brian'"))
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
        await pg.wait_for_selector('.rdr-panel .rdr-ch', state='attached', timeout=20000); await pg.wait_for_timeout(200)
    async def close_rdr(): await pg.click('.rdr-x'); await pg.wait_for_timeout(150)
    async def show_audio():  # reader space-savers (READER_SLIM_LIVE): the chapter-audio player is collapsed behind the Listen pill until it is opened
        if await pg.evaluate("(() => { const b = document.querySelector('.rs-listen-btn'); return !!b && b.getAttribute('aria-expanded') !== 'true'; })()"):
            await pg.click('.rs-listen-btn'); await pg.wait_for_timeout(400)
    for eid, bid, label, src in [('era-1', 'e1-1', 'Genesis 1', 'BSB_01_Gen_001_G.mp3'), ('era-6', 'e6-1', 'Matthew 1', 'BSB_40_Mat_001_G.mp3'), ('era-8', 'e8-3', 'Revelation 17', 'BSB_66_Rev_017_G.mp3')]:
        await open_rdr(eid, bid)
        info = await pg.evaluate("[!!document.querySelector('.rdr-audio .rdr-au-bar'), (document.querySelector('.rdr-au-ch')||{}).textContent, BSB.el && BSB.el.src, (document.querySelector('.rdr-au-credit')||{}).textContent, document.querySelectorAll('.rdr-au-nar option').length]")
        rec(f'reader {bid}: BSB audio bar for {label}', info[0] and info[1] == label and info[2].endswith(src) and info[3] == 'Human audio: Berean Standard Bible, Public Domain · Occasional phrasing may vary slightly from the updated text.' and info[4] == 3, info)
        if bid == 'e8-3':
            await pg.click('.rdr-pill[data-rdr-ch="22"]'); await pg.wait_for_timeout(200)
            rec('chapter pill 22 loads Revelation 22 audio', await pg.evaluate("BSB.el.src.endsWith('BSB_66_Rev_022_G.mp3') && document.querySelector('.rdr-au-ch').textContent === 'Revelation 22'"))
            # play: one clip at a time (start era narration first)
            await show_audio(); await pg.click('.rdr-audio [data-bsb-act="play"]')
            ok = await wait_ready(pg, "BSB.el.readyState >= 1 && BSB.el.duration > 0 && !BSB.el.paused")
            rec('Revelation 22 human audio plays (readyState >= 1, duration > 0)', ok, await pg.evaluate("[BSB.el.readyState, BSB.el.duration]"))
            await show_audio(); await pg.select_option('.rdr-au-nar', 'hays'); await pg.wait_for_timeout(300)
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
    await open_rdr('era-1', 'e1-1'); await show_audio(); await pg.click('.rdr-audio [data-bsb-act="play"]')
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
        await pg.wait_for_selector('.rdr-panel .rdr-ch', state='attached', timeout=20000); await pg.wait_for_timeout(250)
        w = await pg.evaluate("[document.documentElement.scrollWidth, document.querySelector('.rdr-panel').scrollWidth, document.querySelector('.rdr-head').scrollWidth]")
        rec(f'390 px reader {bid}: no sideways scrolling', max(w) <= 390, w)
        await pg.click('.rdr-x'); await pg.wait_for_timeout(150)
    rec('mobile: no console errors', not errs, errs[:5]); await ctx.close()
    if LIVE:
        ctx = await b.new_context(); pg = await _np(ctx); await pg.goto(LIVE); await pg.wait_for_timeout(600)
        # AUDIO_LIVE = True (live release 2026-12-11, John approved [pt173u]): the live page has the audio player and its own audio/manifest.json
        await pg.evaluate("document.getElementById('tab-timeline') && document.getElementById('tab-timeline').click()")
        rec('live page has the audio player', await pg.evaluate("typeof AU !== 'undefined' && typeof audioEraBarHtml === 'function'"))
        st, ct, body = http(LIVE.rstrip('/') + '/audio/manifest.json')
        # Audit polish (AUDIT_POLISH_LIVE = False in tools/build_preview.py): staging has the re-recorded welcome and reference narration, the live audio/ copies are not touched yet;
        # everything else in the manifest must be identical.
        _lm = json.loads(body) if st == 200 else {}
        _strip = lambda m: dict(m, sections={k: v for k, v in m.get('sections', {}).items() if k not in ('welcome', 'reference')})
        rec('live audio/manifest.json HTTP 200 and equals staging (except the welcome and reference sections of the audit polish)', st == 200 and (_lm == man or _strip(_lm) == _strip(man)), st)
        await ctx.close()
async def main():
    man = static_checks()
    section_checks(man)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        await run(b, man); await run_sections(b, man); await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok or '-v' in sys.argv: print('PASS' if ok else 'FAIL', n, info)
    print('audio footprint:', [r[2] for r in R if r[0] in ('audio footprint (18 MP3s)', 'section audio footprint')])
    print(f'audio_test: {len(R) - len(bad)}/{len(R)} checks passed')
    sys.exit(1 if bad else 0)
asyncio.run(main())
