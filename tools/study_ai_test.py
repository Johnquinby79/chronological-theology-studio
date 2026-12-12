# Study Guide AI test (staging): python3 tools/study_ai_test.py [preview URL] [live URL] [relay URL]
# Checks the 3-tier panel on desktop and a 390 px phone, Tier 1 instant search (and the canon setting), the Tier 2 relay (CORS, status,
# NOT_CONFIGURED or a live answer), Tier 3 launchers and the browser-only Groq key, and that the live page has the Study Guide AI and its Q&A bank.
import asyncio, json, sys, os, subprocess, urllib.request, urllib.error
from playwright.async_api import async_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else 'https://theologytimeline.com/preview/'
LIVE = sys.argv[2] if len(sys.argv) > 2 else 'https://theologytimeline.com/'
API = sys.argv[3] if len(sys.argv) > 3 else 'https://chronological-theology-studio.vercel.app/api/study-chat'
ORIGIN = 'https://theologytimeline.com'
ok = fail = 0
def check(name, cond, extra=''):
    global ok, fail
    if cond: ok += 1
    else: fail += 1; print('FAIL', name, extra)
def http(method, url, origin=None, body=None):
    h = {'Content-Type': 'application/json', 'User-Agent': 'tts-study-ai-test'}
    if origin: h['Origin'] = origin
    req = urllib.request.Request(url, method=method, headers=h, data=json.dumps(body).encode() if body is not None else None)
    try:
        r = urllib.request.urlopen(req, timeout=40); return r.status, dict(r.headers), r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode()

def relay_checks():
    s, h, b = http('OPTIONS', API, ORIGIN)
    check('preflight 204', s == 204, s); check('preflight ACAO', h.get('Access-Control-Allow-Origin') == ORIGIN, h)
    check('preflight methods', 'POST' in h.get('Access-Control-Allow-Methods', ''))
    for o in ['https://www.theologytimeline.com', 'https://johnquinby79.github.io', 'http://localhost:8080', 'http://127.0.0.1', 'https://x-y.vercel.app']:
        s, h, b = http('OPTIONS', API, o); check('preflight ' + o, s == 204 and h.get('Access-Control-Allow-Origin') == o, (s, h.get('Access-Control-Allow-Origin')))
    s, h, b = http('OPTIONS', API, 'https://example.com'); check('foreign origin gets no ACAO', 'Access-Control-Allow-Origin' not in h)
    s, h, b = http('POST', API, 'https://example.com', {'question': 'What is grace?'}); check('foreign origin POST 403', s == 403, s)
    s, h, b = http('GET', API, ORIGIN); j = json.loads(b)
    check('status GET 200', s == 200 and j.get('ok') is True and j.get('limit') == 15, b)
    configured = bool(j.get('configured'))
    s, h, b = http('POST', API, ORIGIN, {'question': 'What does Mashiach mean?', 'canon': 'protestant', 'era': 'United Kingdom (Era 3)', 'block': '', 'context': []})
    j = json.loads(b)
    if configured:
        check('live answer 200', s == 200 and j.get('ok') and j.get('model') and j.get('answer'), b[:300])
        s2, h2, b2 = http('POST', API, ORIGIN, {'question': 'What is the best pizza topping?'}); j2 = json.loads(b2)
        check('off-topic guardrail', s2 == 200 and j2.get('offTopic') is True, b2[:300])
    else:
        check('NOT_CONFIGURED 503', s == 503 and j.get('code') == 'NOT_CONFIGURED' and 'finishing setup' in j.get('message', ''), b)
    check('POST ACAO', h.get('Access-Control-Allow-Origin') == ORIGIN)
    s, h, b = http('POST', API, ORIGIN, {'question': 'hi there', 'visitorKey': 'not-a-key'}); check('bad visitor key 400', s == 400 and 'BAD_KEY' in b, b)
    print('relay configured:', configured)
    return configured

async def page_checks(p, configured):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for name, vp in [('desktop', {'width': 1280, 'height': 900}), ('mobile', {'width': 390, 'height': 844})]:
        ctx = await b.new_context(viewport=vp)
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'study-chat' not in m.text and '503' not in m.text else None)
        await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(600)
        await pg.click('#tab-seminar'); await pg.wait_for_timeout(300)
        sec = pg.locator('#studyAiSection')
        await sec.scroll_into_view_if_needed()
        check(name + ' panel visible', await sec.is_visible())
        check(name + ' old companion gone', await pg.locator('text=Live Chat Companion · Take It With You').count() == 0)
        check(name + ' status pill', (await pg.inner_text('#saiStatus')).strip() not in ('', 'Checking live AI…'))
        await sec.screenshot(path='/tmp/sai_' + name + '.png')
        sw = await pg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
        check(name + ' no sideways scroll', sw <= 1, sw)
        bw = await pg.evaluate("document.getElementById('studyAiSection').getBoundingClientRect().right <= window.innerWidth + 1")
        check(name + ' panel fits', bw)
        for q, must in [('Mashiach', 'mashiach'), ('covenant', 'covenant'), ('deuterocanonical', 'deuterocanonical'), ('creation', 'creat'), ('Red Thread', 'red thread')]:
            await pg.fill('#saiQuestion', q); await pg.click('#saiSearchBtn'); await pg.wait_for_timeout(250)
            n = await pg.locator('#saiInstant .sai-hit').count()
            txt = (await pg.inner_text('#saiInstant')).lower()
            check(name + ' tier1 ' + q, n >= 1 and must in txt, (n, txt[:200]))
            check(name + ' tier1 refs/jump ' + q, await pg.locator('#saiInstant .sai-jump').count() >= 1)
        await pg.fill('#saiQuestion', 'Mashiach'); await pg.click('#saiSearchBtn'); await pg.wait_for_timeout(200)
        first = (await pg.locator('#saiInstant .sai-hit').first.inner_text()).lower()
        check(name + ' Mashiach top hit is the verified Q&A or word study', 'messiah' in first or 'mashiach' in first, first[:160])
        bg = await pg.get_attribute('#saiInstant .sai-ref >> nth=0', 'href')
        check(name + ' Bible Gateway NLT link', bg and 'biblegateway.com' in bg and 'version=NLT' in bg, bg)
        await pg.fill('#saiQuestion', 'Hanukkah Maccabees'); await pg.click('#saiSearchBtn'); await pg.wait_for_timeout(200)
        check(name + ' deuterocanonical tag', await pg.locator('#saiInstant .sai-ctag-dc').count() >= 1)
        dc = await pg.locator('#saiInstant a.sai-ref[href*="NRSVUE"]').count()
        check(name + ' NRSVUE for deuterocanonical', dc >= 1, dc)
        # Tier 3
        await pg.fill('#saiQuestion', 'What is the new covenant?'); await pg.dispatch_event('#saiQuestion', 'input'); await pg.wait_for_timeout(400)
        for sel, host in [('#saiGrok', 'https://grok.com/?q='), ('#saiChatGPT', 'https://chatgpt.com/?q='), ('#saiClaude', 'https://claude.ai/new?q=')]:
            href = await pg.get_attribute(sel, 'href')
            check(name + ' launcher ' + sel, href.startswith(host) and 'new%20covenant' in href and 'NRSVUE' in href and 'canon%20setting' in href, href[:120])
            check(name + ' launcher new tab ' + sel, await pg.get_attribute(sel, 'target') == '_blank')
        await pg.click('#saiByok summary'); await pg.wait_for_timeout(150)
        await pg.fill('#saiKeyInput', 'nope'); await pg.click('#saiKeySave'); await pg.wait_for_timeout(100)
        check(name + ' byok rejects bad key', 'does not look like' in await pg.inner_text('#saiKeyMsg'))
        fake = 'gsk_' + 'T' * 48
        await pg.fill('#saiKeyInput', fake); await pg.click('#saiKeySave'); await pg.wait_for_timeout(150)
        check(name + ' byok saved to localStorage', await pg.evaluate("localStorage.getItem('tts_groq_key')") == fake)
        check(name + ' byok input cleared', await pg.input_value('#saiKeyInput') == '')
        check(name + ' byok state', 'TTTT' in await pg.inner_text('#saiKeyState'))
        await pg.click('#saiKeyClear'); await pg.wait_for_timeout(100)
        check(name + ' byok cleared', await pg.evaluate("localStorage.getItem('tts_groq_key')") is None)
        # full seminar prompt still works
        await pg.select_option('#promptBlockSelect', index=0); await pg.wait_for_timeout(100)
        check(name + ' seminar prompt filled', len(await pg.input_value('#generatedPromptPreview')) > 200)
        # Tier 2 through the page
        await pg.fill('#saiQuestion', 'What does Mashiach mean?')
        await pg.click('#saiAskBtn')
        await pg.wait_for_selector('#saiLive.sai-live-ok, #saiLive.sai-live-note', timeout=45000)
        live_txt = await pg.inner_text('#saiLive')
        if configured:
            check(name + ' tier2 answer + model badge', await pg.locator('#saiLive .sai-model').count() == 1 and 'questions left today' in live_txt, live_txt[:200])
        else:
            check(name + ' tier2 NOT_CONFIGURED message', 'finishing setup' in live_txt, live_txt[:200])
        # jump to a section
        await pg.fill('#saiQuestion', 'Red Thread'); await pg.click('#saiSearchBtn'); await pg.wait_for_timeout(200)
        await pg.locator('#saiInstant .sai-jump').first.click(); await pg.wait_for_timeout(400)
        check(name + ' jump changes tab', await pg.evaluate("!document.getElementById('view-seminar').classList.contains('hidden') ? 'seminar' : 'other'") == 'other')
        check(name + ' no console/page errors', not errs, errs[:5])
        await ctx.close()
    # canon filter: 1 Maccabees reading block only outside the Protestant setting
    for canon, expect in [('protestant', False), ('catholic', True)]:
        ctx = await b.new_context(); pg = await ctx.new_page()
        await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','%s')}catch(e){}" % canon)
        await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(500)
        await pg.click('#tab-seminar'); await pg.fill('#saiQuestion', '1 Maccabees'); await pg.click('#saiSearchBtn'); await pg.wait_for_timeout(250)
        titles = [t.strip() for t in await pg.locator('#saiInstant .sai-hit-title').all_inner_texts()]
        has = any(t.startswith('1 Maccabees 1') for t in titles)
        check('canon ' + canon + ' 1 Maccabees block ' + ('shown' if expect else 'hidden'), has == expect, titles)
        check('canon ' + canon + ' label', canon[:5] in (await pg.inner_text('#saiCanon')).lower())
        await ctx.close()
    # live page (AI_CHAT_LIVE = True since the live release of 2026-12-11, John approved [pt173u]): has the Study Guide AI and its own Q&A bank
    ctx = await b.new_context(); pg = await ctx.new_page()
    await pg.goto(LIVE, wait_until='networkidle'); await pg.wait_for_timeout(500)
    check('live page has Study Guide AI', await pg.locator('#studyAiSection').count() == 1)
    try:
        bank = json.loads(urllib.request.urlopen(urllib.request.Request(LIVE + ('' if LIVE.endswith('/') else '/') + 'study-ai/qa-bank.json', headers={'User-Agent': 'tts-test'}), timeout=30).read())
        check('live study-ai/qa-bank.json has items', len(bank.get('items', [])) > 0, len(bank.get('items', [])))
    except Exception as e:
        check('live study-ai/qa-bank.json fetch', False, e)
    await ctx.close(); await b.close()

def live_bytes():
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    head = subprocess.run(['git', 'show', 'HEAD:index.html'], cwd=repo, capture_output=True).stdout
    try:
        served = urllib.request.urlopen(urllib.request.Request(LIVE + ('' if LIVE.endswith('/') else '/') + 'index.html', headers={'User-Agent': 'tts-test'}), timeout=30).read()
        check('live index.html served == repo HEAD', served == head, (len(served), len(head)))
    except Exception as e:
        check('live index.html fetch', False, e)
    st = subprocess.run(['git', 'status', '--porcelain', 'index.html'], cwd=repo, capture_output=True, text=True).stdout.strip()
    check('index.html unchanged in working tree', st == '', st)

async def main():
    configured = relay_checks()
    async with async_playwright() as p:
        await page_checks(p, configured)
    live_bytes()
    print('study_ai_test: %d/%d passed' % (ok, ok + fail))
    sys.exit(1 if fail else 0)
asyncio.run(main())
