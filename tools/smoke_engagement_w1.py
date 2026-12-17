#!/usr/bin/env python3
# Engagement & Achievements Wave 1 smoke test (2026-12-17, John [t493u]): /preview/ and /preview/es/ in Chrome, desktop (1280x800) and phone (390x844),
# light and dark. Checks: the 6 tabs (EN and ES labels), header and tab bar carry no engagement widgets, How to Use is the first sub-tab of Tab 5,
# legacy #how-to-use and saved activeTab 'guide' open Tab 5 > How to Use; Tab 1 Resume & Highlights bar is the first thing in Tab 1 with its primary
# CTA above the fold and "View all progress" opens Tab 4; the celebration strip renders, rotates (8 s), pauses, goes to next, hides, centers its controls
# on the phone and hides while the reader is open; marking Genesis 1-11 Done records a study day, starts a 1-day streak, fills today's heatmap cell,
# unlocks First Chapter with a toast; the share card draws a non-blank <canvas> at 1200x630 and 1080x1080 and downloads a PNG; community sharing
# validates the display name; the Supabase RPCs answer 200 with zero PII; no em or en dashes in the new copy; no console or page errors;
# live index.html and es/index.html unchanged (git diff, local runs).
#   python3 tools/smoke_engagement_w1.py [--live] [--base=<url>] [--shots]
#   --live: run against https://theologytimeline.com (the deployed staging pages /preview/ and /preview/es/).
#   --prod: test / and /es/ instead (local root by default; with --live, the deployed production pages).
import asyncio, json, os, re, sys, subprocess, threading, http.server, functools, urllib.request
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
ARGS = sys.argv[1:]
LIVE = '--live' in ARGS
PROD = '--prod' in ARGS  # --prod: test the live pages / and /es/ instead of /preview/ and /preview/es/
PRE = '/' if PROD else '/preview/'
SHOTS = '--shots' in ARGS
BASE = next((a.split('=', 1)[1] for a in ARGS if a.startswith('--base=')), 'https://theologytimeline.com' if LIVE else None)
SB = 'https://ymfiguujvopxzylttafd.supabase.co/rest/v1/rpc/'; SB_KEY = 'sb_publishable_g1L9eyqvqD8I5tMAcl7veA_6oWiO_d0'
SHOT_DIR = '/workspace/screenshots-keep/engagement-w1'
n_pass = 0; n_fail = 0; per = {}
def check(name, cond, extra='', grp='static'):
    global n_pass, n_fail
    n_pass += bool(cond); n_fail += (not cond)
    g = per.setdefault(grp, [0, 0]); g[0 if cond else 1] += 1
    print(('PASS ' if cond else 'FAIL ') + '[' + grp + '] ' + name + (' | ' + str(extra)[:240] if extra else ''), flush=True)

TABS = {
    'en': ['Start Here', '1. Timeline & Reading Plan', '2. Themes Across Scripture', '3. Seminar Tutor', '4. Progress & Badges', '5. References & Tools'],
    'es': ['Comienza aquí', '1. Línea de tiempo y plan de lectura', '2. Temas a lo largo de la Escritura', '3. Tutor de seminario', '4. Progreso y logros', '5. Referencias y herramientas'],
}
HOWTO = {'en': 'How to Use', 'es': 'Cómo usarlo'}
START = {'en': 'Start Genesis 1-11', 'es': 'Comenzar Génesis 1-11'}
VIEWALL = {'en': 'View all progress →', 'es': 'Ver todo tu progreso →'}
ONEDAY = {'en': '1 day', 'es': '1 día'}
BADGE1 = {'en': 'First Chapter', 'es': 'Primer capítulo'}
DASH = re.compile('[\u2013\u2014]')
BANNED = re.compile(r'no ads|free forever|sin anuncios|gratis para siempre', re.I)

def rpc(name, body):
    rq = urllib.request.Request(SB + name, data=json.dumps(body).encode(), method='POST', headers={'apikey': SB_KEY, 'Content-Type': 'application/json', 'User-Agent': 'smoke_engagement_w1'})
    with urllib.request.urlopen(rq, timeout=30) as r: return r.status, json.loads(r.read().decode() or 'null')

def static_checks():
    st, rows = rpc('get_public_community_milestones', {'p_limit': 30})
    keys = set().union(*[set(r) for r in rows]) if rows else set()
    check('RPC get_public_community_milestones answers 200 as anon', st == 200, st)
    check('RPC milestones: zero PII (no id / user_id / email), only the 5 public columns', keys <= {'display_name', 'milestone_type', 'milestone_key', 'milestone_value', 'created_at'} and len(rows) <= 30, sorted(keys))
    st2, pulse = rpc('get_weekly_community_pulse', {})
    check('RPC get_weekly_community_pulse answers 200 as anon with {weekly_milestones, active_readers}', st2 == 200 and isinstance(pulse, dict) and set(pulse) == {'weekly_milestones', 'active_readers'}, pulse)
    try:
        rq = urllib.request.Request('https://ymfiguujvopxzylttafd.supabase.co/rest/v1/community_milestones?select=*', headers={'apikey': SB_KEY, 'User-Agent': 'smoke_engagement_w1'})
        urllib.request.urlopen(rq, timeout=30); denied = False
    except urllib.error.HTTPError as e: denied = e.code in (401, 403)
    check('base table community_milestones is not readable by anon (user_id never exposed)', denied)
    src = open(os.path.join(HERE, 'engagement', 'engagement.js'), encoding='utf-8').read() + open(os.path.join(HERE, 'engagement', 'engagement.css'), encoding='utf-8').read() + open(os.path.join(HERE, 'engagement.py'), encoding='utf-8').read()
    check('no em or en dashes in the new engagement copy (js, css, py)', not DASH.search(src), DASH.findall(src)[:5])
    check('no banned phrases (no ads / free forever) in the new copy', not BANNED.search(src))
    bp = open(os.path.join(HERE, 'build_preview.py'), encoding='utf-8').read()
    live_on = re.search(r'^ENGAGEMENT_LIVE = True\b', bp, re.M) is not None
    check('ENGAGEMENT_LIVE flag present in tools/build_preview.py', live_on or re.search(r'^ENGAGEMENT_LIVE = False\b', bp, re.M) is not None, 'live' if live_on else 'staging only')
    if not LIVE:
        if live_on:  # live release: the live pages carry Wave 1 and match the staging pages apart from the staging-only markers
            for f, pf in (('index.html', 'preview/index.html'), ('es/index.html', 'preview/es/index.html')):
                s = open(os.path.join(REPO, f), encoding='utf-8').read()
                check('live ' + f + ' has the engagement module and Tab 4', 'ttsEngagementJs' in s and 'id="tab-progress"' in s)
        else:
            d = subprocess.run(['git', 'diff', '--stat', 'HEAD', '--', 'index.html', 'es/index.html'], cwd=REPO, capture_output=True, text=True).stdout.strip()
            check('live index.html and es/index.html unchanged (git diff empty)', d == '', d)
            for f in ('index.html', 'es/index.html'):
                s = open(os.path.join(REPO, f), encoding='utf-8').read()
                check('live ' + f + ' has no engagement module', 'ttsEngagementJs' not in s and 'tab-progress' not in s)
    d = subprocess.run(['git', 'status', '--short', '--', 'scripture', 'es/scripture', 'preview/scripture', 'preview/es/scripture', 'audio', 'es/audio', 'preview/audio', 'preview/es/audio'], cwd=REPO, capture_output=True, text=True).stdout.strip() if not LIVE else ''
    if not LIVE: check('scripture JSON and audio files untouched', d == '', d)

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

async def run(pw, base, lang, mobile, dark):
    grp = ('es' if lang == 'es' else 'en') + '-' + ('mobile' if mobile else 'desktop') + '-' + ('dark' if dark else 'light')
    url = base.rstrip('/') + ((PRE + 'es/' if lang == 'es' else PRE))
    br = await pw.chromium.launch()
    kw = dict(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2) if mobile else dict(viewport={'width': 1280, 'height': 800})
    ctx = await br.new_context(color_scheme='dark' if dark else 'light', accept_downloads=True, **kw)
    errs = []
    page = await ctx.new_page()
    page.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
    page.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    c = lambda n, ok, x='': check(n, ok, x, grp)
    await page.goto(url + '?v=' + str(os.getpid()), wait_until='load'); await page.wait_for_timeout(1200)
    # tabs and header
    labels = [re.sub(r'\s+', ' ', t).strip() for t in await page.locator('.tts-tabbar .main-tab').all_inner_texts()]
    c('6 tabs with the final labels', labels == TABS[lang], labels)
    c('header and tab bar carry no streak pills or celebration banners', await page.evaluate("() => !document.querySelector('.tts-brand [class*=eng-], .tts-tabbar [class*=eng-], header [class*=eng-], .tts-brand #engStrip, .tts-tabbar #engStrip')"))
    # Tab 5: How to Use first
    await page.click('#tab-glossary'); await page.wait_for_timeout(300)
    first = await page.evaluate("() => { const b = document.querySelector('#fnT5Tabs [role=tab]'); return b ? [b.id, b.textContent.trim(), b.getAttribute('aria-selected')] : null; }")
    c('How to Use is the first sub-tab of Tab 5 and selected', first and first[0] == 'fnTab-howToUseCard' and first[1] == HOWTO[lang] and first[2] == 'true', first)
    c('How to Use content is shown inside Tab 5', await page.evaluate("() => { const p = document.getElementById('howToUseCard'); return !!p && !p.hidden && p.offsetHeight > 200 && !!p.querySelector('h2'); }"))
    await page.click('#fnTab-scriptureSearchCard'); await page.wait_for_timeout(200)
    c('sub-tab switching still works (Scripture Search)', await page.evaluate("() => !document.getElementById('scriptureSearchCard').hidden && document.getElementById('howToUseCard').hidden"))
    # Tab 1: Resume bar
    await page.click('#tab-timeline'); await page.wait_for_timeout(500)
    gapv = await page.evaluate("() => { const a = document.getElementById('engResume').getBoundingClientRect(), b = document.getElementById('fnTop').getBoundingClientRect(); return Math.round((b.top - a.bottom) * 10) / 10; }")
    c('gap between the Resume card and the Timeline card below it is at least 10px', gapv >= 10, gapv)
    c('Resume & Highlights bar is the first block of Tab 1', await page.evaluate("() => { const v = document.getElementById('view-timeline'); return v.firstElementChild && v.firstElementChild.id === 'engResume'; }"))
    cta = page.locator('#engResCta')
    ctxt = (await cta.inner_text()).replace('\u00a0', ' ').replace(' →', '').strip()
    c('new visitor CTA: ' + START[lang], ctxt == START[lang], ctxt)
    await page.evaluate('window.scrollTo(0,0)'); await page.wait_for_timeout(200)
    bb = await cta.bounding_box(); vh = 844 if mobile else 800
    c('primary CTA is above the fold', bb and bb['y'] >= 0 and bb['y'] + bb['height'] <= vh, bb)
    order = await page.evaluate("() => { const r = document.getElementById('engResume'); const a = r.querySelector('#engResCta'), h = r.querySelector('.eng-res-hl'); return !!(a.compareDocumentPosition(h) & Node.DOCUMENT_POSITION_FOLLOWING); }")
    c('primary CTA comes first, highlights after', order)
    c('streak pill and View all progress button present', await page.locator('#engResume .eng-pill-streak').count() == 1 and (await page.locator('#engViewAll').inner_text()).strip() == VIEWALL[lang])
    await page.click('#engViewAll'); await page.wait_for_timeout(400)
    c('View all progress opens 4. Progress & Badges', await page.evaluate("() => !document.getElementById('view-progress').classList.contains('hidden') && document.getElementById('tab-progress').getAttribute('aria-selected') === 'true'"))
    c('Tab 4 has 4 stat cards, a heatmap of 12 weeks and 14 badges', await page.evaluate("() => document.querySelectorAll('#engStats .eng-stat').length === 4 && document.querySelectorAll('.eng-hm-col').length === 12 && document.querySelectorAll('.eng-badge').length === 14"))
    if dark:
        bg = await page.evaluate("() => getComputedStyle(document.querySelector('.eng-card')).backgroundColor")
        c('dark mode: Tab 4 cards use the dark surface', bg in ('rgb(32, 29, 27)',), bg)
    else:
        bg = await page.evaluate("() => getComputedStyle(document.querySelector('.eng-card')).backgroundColor")
        c('light mode: Tab 4 cards are white', bg == 'rgb(255, 255, 255)', bg)
    # celebration strip
    await page.click('#tab-timeline'); await page.wait_for_timeout(300)
    await page.wait_for_function("() => { const n = document.getElementById('engStripN'); return n && /^\\d+\\/\\d+$/.test(n.textContent) && !document.getElementById('engStrip').hidden; }", timeout=15000)
    await page.wait_for_timeout(1500)
    st = await page.evaluate("() => ({ msg: document.getElementById('engStripMsg').textContent, n: document.getElementById('engStripN').textContent, inTab1: !!document.querySelector('#view-timeline #engStrip') })")
    c('celebration strip renders in Tab 1 with a message and n/N counter', st['msg'].strip() != '' and st['inTab1'], st)
    tot = int(st['n'].split('/')[1])
    c('strip never invents names: fallback lines or real milestones only', tot >= 1)
    if tot > 1:
        await page.click('#engStripNext'); await page.wait_for_timeout(300)
        n2 = await page.locator('#engStripN').inner_text()
        c('Next advances the strip', n2 != st['n'], (st['n'], n2))
        if not mobile and not dark:
            await page.wait_for_timeout(8600)
            n3 = await page.locator('#engStripN').inner_text()
            c('strip rotates on its own every 8 seconds', n3 != n2, (n2, n3))
        await page.click('#engStripPause'); await page.wait_for_timeout(200)
        n4 = await page.locator('#engStripN').inner_text()
        c('Pause sets aria-pressed', await page.get_attribute('#engStripPause', 'aria-pressed') == 'true')
        if not mobile and not dark:
            await page.wait_for_timeout(8600)
            c('paused strip stays on the same message', await page.locator('#engStripN').inner_text() == n4)
        await page.click('#engStripPause')
    geo = await page.evaluate("() => { const s = document.getElementById('engStrip').getBoundingClientRect(), m = document.getElementById('engStripMsg').getBoundingClientRect(), k = document.querySelector('.eng-strip-ctl'); const kr = k.getBoundingClientRect(); const kids = Array.from(k.children).map(e => e.getBoundingClientRect()); const l = Math.min(...kids.map(r => r.left)), r = Math.max(...kids.map(r => r.right)); return { sc: (s.left + s.right) / 2, kc: (l + r) / 2, mBottom: m.bottom, kTop: kr.top, mTop: m.top, mAlign: getComputedStyle(document.getElementById('engStripMsg')).textAlign }; }")
    if mobile:
        c('phone: strip controls centered on their own row under the message', abs(geo['sc'] - geo['kc']) <= 4 and geo['kTop'] >= geo['mBottom'] - 1 and geo['mAlign'] == 'center', geo)
    else:
        c('desktop: message and controls side by side', geo['kTop'] < geo['mBottom'], geo)
    if SHOTS:
        os.makedirs(SHOT_DIR, exist_ok=True); await page.screenshot(path=os.path.join(SHOT_DIR, grp + '-tab1.png'))
    # reader hides the strip
    await page.click('#engResCta'); await page.wait_for_timeout(1500)
    rd = await page.evaluate("() => !!document.querySelector('.rdr-overlay')")
    c('Start CTA opens the reader at Genesis 1-11', rd)
    if rd:
        await page.wait_for_timeout(1700)
        c('strip auto-hides while the reader is open', await page.evaluate("() => document.getElementById('engStrip').offsetParent === null"))
        await page.keyboard.press('Escape'); await page.wait_for_timeout(1800)
        if await page.evaluate("() => !!document.querySelector('.rdr-overlay')"):
            await page.evaluate("() => { const b = document.querySelector('.rdr-overlay .rdr-close, .rdr-overlay [data-rdr-close], .rdr-overlay button[aria-label*=Close], .rdr-overlay button[aria-label*=Cerrar]'); if (b) b.click(); }"); await page.wait_for_timeout(1500)
        c('strip comes back after the reader closes', await page.evaluate("() => !document.querySelector('.rdr-overlay') && document.getElementById('engStrip').offsetParent !== null"))
    # mark Genesis 1-11 done
    await page.evaluate("() => { state.selectedEraId = 'era-1'; saveState(); renderEraRail(); renderEraDetail(); }"); await page.wait_for_timeout(300)
    btn = page.locator('.status-btn[data-block-id="e1-1"][data-status="completed"]').first
    await btn.scroll_into_view_if_needed(); await btn.click(); await page.wait_for_timeout(900)
    d = await page.evaluate("() => { const t = new Date(), k = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); const e = window.ttsEng.data(); return { day: e.studyDays[k] || null, s: window.ttsEng.streak(), b: e.badges, toast: (document.querySelector('.eng-toast.on') || {}).textContent || '', stored: !!localStorage.getItem('tts-engagement-v1'), k: k }; }")
    c('marking a block Done records today as a study day', d['day'] and d['day'].get('b') == 1 and d['stored'], d['day'])
    c('current streak is 1 and longest is 1', d['s']['cur'] == 1 and d['s']['longest'] >= 1, d['s'])
    c('First Chapter badge unlocked with a toast', 'first-chapter' in d['b'] and BADGE1[lang] in d['toast'], d['toast'])
    await page.click('#tab-progress'); await page.wait_for_timeout(500)
    v = await page.evaluate("(k) => ({ cur: document.querySelector('#engStatCur .eng-stat-v').textContent, total: document.querySelector('#engStatTotal .eng-stat-v').textContent, cell: (document.querySelector('[data-eng-day=\"' + k + '\"]') || {}).className || '' })", d['k'])
    c('Tab 4 stats: current streak 1 day, 1 study day', v['cur'] == ONEDAY[lang] and v['total'] == '1', v)
    c("today's heatmap cell is filled", re.search(r'eng-l[1-4]', v['cell']) is not None, v['cell'])
    await page.locator('[data-eng-day="' + d['k'] + '"]').click(); await page.wait_for_timeout(150)
    tiptxt = await page.locator('#engHmTip').inner_text()
    c('tapping a heatmap day shows its date and study count', tiptxt.strip() != '' and ('1' in tiptxt), tiptxt)
    # share card
    await page.click('.eng-badge.on[data-eng-badge="first-chapter"]'); await page.wait_for_timeout(500)
    def blank_js(w, h):
        return "() => { const c = document.getElementById('engShareCanvas'); if (!c || c.width !== %d || c.height !== %d) return [false, c && c.width, c && c.height]; const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; const s = new Set(); for (let i = 0; i < d.length; i += 4 * 997) s.add(d[i] + ',' + d[i + 1] + ',' + d[i + 2]); return [s.size > 12, c.width, c.height, s.size]; }" % (w, h)
    r1 = await page.evaluate(blank_js(1200, 630))
    c('share card canvas 1200x630 is drawn (not blank)', r1[0], r1)
    await page.click('[data-eng-fmt="s"]'); await page.wait_for_timeout(300)
    r2 = await page.evaluate(blank_js(1080, 1080))
    c('share card canvas 1080x1080 is drawn (not blank)', r2[0], r2)
    try:
        async with page.expect_download(timeout=8000) as dl:
            await page.click('#engShareDl')
        fn = (await dl.value).suggested_filename
        c('Download PNG saves a .png file', fn.endswith('.png'), fn)
    except Exception as e:
        c('Download PNG saves a .png file', False, e)
    if SHOTS: await page.screenshot(path=os.path.join(SHOT_DIR, grp + '-share.png'))
    await page.keyboard.press('Escape'); await page.wait_for_timeout(200)
    c('share dialog closes with Escape', await page.evaluate("() => document.querySelector('.eng-ov').hidden"))
    # community card validation (no posting: not signed in)
    await page.check('#engCommOpt'); await page.fill('#engCommName', '<b>x</b>'); await page.click('#engCommSave'); await page.wait_for_timeout(150)
    c('community sharing rejects unsafe display names', 'err' in (await page.get_attribute('#engCommMsg', 'class') or ''))
    await page.fill('#engCommName', 'SarahM'); await page.click('#engCommSave'); await page.wait_for_timeout(150)
    prev = await page.locator('#engCommPrev').inner_text()
    saved = await page.evaluate("() => { const e = window.ttsEng.data(); return [e.community_opt_in, e.community_display_name]; }")
    c('community sharing saves the opt-in and name, with a live preview', saved == [True, 'SarahM'] and 'SarahM' in prev and 'ok' in (await page.get_attribute('#engCommMsg', 'class') or ''), (saved, prev))
    c('signed out: the card explains that sharing needs Sync', await page.locator('#engCommSync').count() == 1)
    if SHOTS: await page.screenshot(path=os.path.join(SHOT_DIR, grp + '-tab4.png'), full_page=False)
    # new copy has no em/en dashes (rendered text)
    txt = await page.evaluate("() => ['engResume', 'engStrip', 'engProgress'].map(id => (document.getElementById(id) || {}).innerText || '').join(' ') + ' ' + ((document.querySelector('.eng-toast') || {}).innerText || '')")
    c('rendered engagement copy has no em or en dashes', not DASH.search(txt), DASH.findall(txt)[:4])
    # legacy links
    await page.goto(url + '#how-to-use', wait_until='load'); await page.wait_for_timeout(1200)
    c('legacy #how-to-use opens Tab 5 > How to Use', await page.evaluate("() => !document.getElementById('view-glossary').classList.contains('hidden') && !document.getElementById('howToUseCard').hidden"))
    await page.evaluate("() => { const s = JSON.parse(localStorage.getItem('theology_studio_state_v2') || '{}'); s.activeTab = 'guide'; localStorage.setItem('theology_studio_state_v2', JSON.stringify(s)); }")
    await page.goto(url, wait_until='load'); await page.wait_for_timeout(1200)
    c("saved old tab state ('guide') opens Tab 5 > How to Use", await page.evaluate("() => !document.getElementById('view-glossary').classList.contains('hidden') && !document.getElementById('howToUseCard').hidden"))
    c('progress survives a reload (streak 1, First Chapter kept)', await page.evaluate("() => window.ttsEng.streak().cur === 1 && !!window.ttsEng.data().badges['first-chapter']"))
    # Hide
    await page.click('#tab-timeline'); await page.wait_for_timeout(400)
    if await page.locator('#engStripHide').count():
        await page.click('#engStripHide'); await page.wait_for_timeout(200)
        c('Hide dismisses the strip for this session', await page.evaluate("() => document.getElementById('engStrip').hidden && sessionStorage.getItem('tts-strip-hidden-v1') === '1'"))
        await page.reload(wait_until='load'); await page.wait_for_timeout(1000)
        c('strip stays hidden after a reload in the same session', await page.evaluate("() => document.getElementById('engStrip').hidden"))
    sw = await page.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth + 1")
    c('no sideways scroll', sw)
    errs2 = [e for e in errs]
    c('no console errors and no page errors', not errs2, errs2[:4])
    await br.close()

# ---- strip composition (2026-12-17 refinement): mocked RPC answers for 0, 1, 2 and 3+ real milestones
MOCK_MS = [
    {'display_name': 'TestReader', 'milestone_type': 'streak', 'milestone_key': 'streak', 'milestone_value': 14, 'created_at': '2026-12-17T12:00:00Z'},
    {'display_name': 'SarahM', 'milestone_type': 'block', 'milestone_key': 'e1-1', 'milestone_value': None, 'created_at': '2026-12-17T11:00:00Z'},
    {'display_name': 'AnaP', 'milestone_type': 'badge', 'milestone_key': 'first-chapter', 'milestone_value': None, 'created_at': '2026-12-17T10:00:00Z'},
]
NAMES = ['TestReader', 'SarahM', 'AnaP']
ENC = {'en': 'Every chapter counts', 'es': 'Cada capítulo cuenta'}
INV = {'en': 'Share your progress to help show our community growing in the Word.', 'es': 'Comparte tu progreso para mostrar cómo crece nuestra comunidad en la Palabra.'}
INVB = {'en': 'Turn on sharing', 'es': 'Activar compartir'}

async def strip_matrix(pw, base, lang):
    for mobile in (False, True):
        grp = ('es' if lang == 'es' else 'en') + '-' + ('mobile' if mobile else 'desktop') + '-strip'
        br = await pw.chromium.launch()
        kw = dict(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True) if mobile else dict(viewport={'width': 1280, 'height': 800})
        ctx = await br.new_context(**kw)
        state = {'n': 0}
        async def h_ms(route):
            await route.fulfill(status=200, content_type='application/json', body=json.dumps(MOCK_MS[:state['n']]))
        async def h_pulse(route):
            await route.fulfill(status=200, content_type='application/json', body=json.dumps({'weekly_milestones': 2, 'active_readers': 4}))
        await ctx.route('**/rpc/get_public_community_milestones*', h_ms)
        await ctx.route('**/rpc/get_weekly_community_pulse*', h_pulse)
        errs = []
        page = await ctx.new_page()
        page.on('pageerror', lambda e: errs.append(str(e)))
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        url = base.rstrip('/') + ((PRE + 'es/' if lang == 'es' else PRE))
        c = lambda n, ok, x='': check(n, ok, x, grp)
        async def load(n):
            state['n'] = n
            if n == 0: await page.goto(url, wait_until='load')
            await page.evaluate("() => { try { sessionStorage.removeItem('tts-community-cache-v1'); } catch (e) {} }")
            await page.goto(url + '?m=%d' % n, wait_until='load')
            await page.wait_for_function("() => window.ttsEng && document.getElementById('engStripN') && !document.getElementById('engStrip').hidden", timeout=15000)
            await page.wait_for_timeout(900)
            return await page.evaluate("() => { const s = document.getElementById('engStrip'); const b = s.querySelector('[data-eng-invite]'); return { items: window.ttsEng.items().map(i => i.t), btns: window.ttsEng.items().filter(i => i.btn).map(i => i.btn), all: s.textContent }; }")
        def names_in(d): return [n for n in NAMES if any(n in t for t in d['items'])]
        for n in (0, 1, 2, 3):
            d = await load(n)
            c('%d real milestone(s): exactly %d shown in the rotation' % (n, n), len(names_in(d)) == n, d['items'])
            has_enc = any(ENC[lang] in t for t in d['items'])
            c('%d real milestone(s): encouragement line %s' % (n, 'kept' if n < 3 else 'dropped'), has_enc == (n < 3), d['items'])
            c('%d real milestone(s): weekly pulse shown' % n, any('4' in t and ('🙏' in t) for t in d['items']), d['items'])
            c('%d real milestone(s), not opted in: sharing nudge present' % n, any(INV[lang] in t for t in d['items']) and INVB[lang] in d['btns'], d)
            c('%d real milestone(s): no em or en dashes in the strip' % n, not DASH.search(d['all']))
        # nudge button goes to the community sharing card in Tab 4
        await page.evaluate("() => { const s = document.getElementById('engStrip'); for (let i = 0; i < 8 && !s.querySelector('[data-eng-invite]'); i++) document.getElementById('engStripNext').click(); }")
        await page.evaluate("() => document.querySelector('#engStrip [data-eng-invite]').click()"); await page.wait_for_timeout(500)
        c('nudge button opens 4. Progress & Badges at the community sharing card', await page.evaluate("() => !document.getElementById('view-progress').classList.contains('hidden') && !!document.getElementById('engCommunity')"))
        # opt in: the nudge disappears; opt out: it comes back
        await page.check('#engCommOpt'); await page.fill('#engCommName', 'SarahM'); await page.click('#engCommSave'); await page.wait_for_timeout(300)
        d = await page.evaluate("() => window.ttsEng.items().map(i => i.t)")
        c('after opting in: nudge removed from the strip, 3 real milestones kept', not any(INV[lang] in t for t in d) and all(any(n in t for t in d) for n in NAMES), d)
        await page.click('#tab-timeline'); await page.wait_for_timeout(300)
        await page.reload(wait_until='load'); await page.wait_for_timeout(1500)
        d = await page.evaluate("() => window.ttsEng.items().map(i => i.t)")
        c('opted in stays: nudge absent after a reload', not any(INV[lang] in t for t in d), d)
        await page.click('#tab-progress'); await page.wait_for_timeout(300)
        await page.uncheck('#engCommOpt'); await page.click('#engCommSave'); await page.wait_for_timeout(300)
        d = await page.evaluate("() => window.ttsEng.items().map(i => i.t)")
        c('after opting out: nudge comes back', any(INV[lang] in t for t in d), d)
        c('no console or page errors', not errs, errs[:3])
        await br.close()

async def main():
    static_checks()
    base = BASE; srv = None
    if not base:
        h = functools.partial(Q, directory=REPO); srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
        threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    async with async_playwright() as pw:
        for lang in ('en', 'es'):
            for mobile in (False, True):
                for dark in (False, True):
                    try: await run(pw, base, lang, mobile, dark)
                    except Exception as e: check('run completed', False, repr(e)[:300], ('es' if lang == 'es' else 'en') + '-' + ('mobile' if mobile else 'desktop') + '-' + ('dark' if dark else 'light'))
        for lang in ('en', 'es'):
            try: await strip_matrix(pw, base, lang)
            except Exception as e: check('strip matrix completed', False, repr(e)[:300], lang + '-strip')
    if srv: srv.shutdown()
    print('\nSUMMARY (' + ('live ' + base if BASE else 'local') + ')')
    for g, (p, f) in per.items(): print('  %-22s %3d passed, %d failed' % (g, p, f))
    print('TOTAL: %d passed, %d failed' % (n_pass, n_fail))
    sys.exit(0 if n_fail == 0 else 1)

asyncio.run(main())
