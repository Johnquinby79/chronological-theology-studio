#!/usr/bin/env python3
# Engagement & Achievements Wave 2 smoke test (2026-12-17, John [t504u]-[t506u]): /preview/ and /preview/es/ in Chrome, desktop (1280x800) and
# phone (390x844), light and dark. Checks: Tab 4 order (Weekly Rhythm before the heatmap, Era Passport after it, Completion Certificate after the
# badges, the bottom button last); the bottom button of Tab 4 now works: its label names the lesson the reader is on (new visitor, lesson in
# progress, everything done), it keeps the muted dark style (not orange), and a click opens 1. Timeline & Reading Plan at that era with the
# lesson row in view; Weekly Rhythm: 5 days by default, 3 / 5 / 7 selector, ring count from this week's study days (Monday to Sunday), status
# line, choice saved in localStorage (tts-engagement-v1, synced payload) and kept after a reload, sync merge keeps the newer choice; Era Passport:
# 9 stamps with the page's era labels in order, Not started / In progress (n/N) / Stamped states, a click opens that era on Tab 1; Completion
# Certificate: progress "n of 50", locked state offers only the Sample Preview (dialog marked Sample Preview, non-blank canvas, no print or
# download), the name field is saved, at 100% Print Certificate and Download PNG appear, the PNG downloads, print uses the certificate image;
# header stays clean; no horizontal overflow; text contrast; no em or en dashes; no console or page errors; live index.html and es/index.html
# unchanged and a fresh live build still equals them (local runs).
#   python3 tools/smoke_engagement_w2.py [--live] [--base=<url>] [--shots]
#   --live: run against https://theologytimeline.com (the deployed staging pages /preview/ and /preview/es/).
#   --prod: test / and /es/ instead (local root by default; with --live, the deployed production pages).
import asyncio, json, os, re, sys, subprocess, tempfile, threading, http.server, functools, datetime
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
ARGS = sys.argv[1:]
LIVE = '--live' in ARGS
PROD = '--prod' in ARGS  # --prod: test the live pages / and /es/ instead of /preview/ and /preview/es/
PRE = '/' if PROD else '/preview/'
SHOTS = '--shots' in ARGS
BASE = next((a.split('=', 1)[1] for a in ARGS if a.startswith('--base=')), 'https://theologytimeline.com' if LIVE else None)
SHOT_DIR = '/workspace/screenshots-keep/engagement-w2'
n_pass = 0; n_fail = 0; per = {}
def check(name, cond, extra='', grp='static'):
    global n_pass, n_fail
    n_pass += bool(cond); n_fail += (not cond)
    g = per.setdefault(grp, [0, 0]); g[0 if cond else 1] += 1
    print(('PASS ' if cond else 'FAIL ') + '[' + grp + '] ' + name + (' | ' + str(extra)[:240] if extra else ''), flush=True)

DASH = re.compile('[\u2013\u2014]')
BANNED = re.compile(r'no ads|free forever|sin anuncios|gratis para siempre', re.I)
L = {
    'en': {'start': 'Start Era 1 →', 'backto': 'Back to Era 1: ', 'cont': 'Continue Era 1 →', 'done': 'Back to 1. Timeline & Reading Plan →',
           'goals': ['3 days', '5 days', '7 days'], 'ringsub': 'days this week', 'complete': 'Weekly rhythm complete! Well done.',
           'left': lambda r: '%d more day%s to hit your weekly rhythm' % (r, '' if r == 1 else 's'),
           'eras': ['Era 1', 'Era 2', 'Era 3', 'Era 4', 'Era 5', '400-Yr Bridge', 'Era 6', 'Era 7', 'Era 8'],
           'notStarted': 'Not started', 'prog': 'In progress', 'stamped': 'Stamped', 'certProg': lambda d, t: '%d of %d reading blocks complete' % (d, t),
           'prev': 'Preview Sample Certificate', 'print': 'Print Certificate', 'dl': 'Download PNG', 'sample': 'Sample Preview',
           'h3': ['Weekly rhythm', 'Era Passport', 'Completion Certificate']},
    'es': {'start': 'Comenzar la Era 1 →', 'backto': 'Volver a la Era 1: ', 'cont': 'Continuar la Era 1 →', 'done': 'Volver a 1. Línea de tiempo y plan de lectura →',
           'goals': ['3 días', '5 días', '7 días'], 'ringsub': 'días esta semana', 'complete': '¡Ritmo semanal cumplido! Bien hecho.',
           'left': lambda r: 'Te falta 1 día para cumplir tu ritmo semanal' if r == 1 else 'Te faltan %d días para cumplir tu ritmo semanal' % r,
           'eras': ['Era 1', 'Era 2', 'Era 3', 'Era 4', 'Era 5', 'Puente de 400 años', 'Era 6', 'Era 7', 'Era 8'],
           'notStarted': 'Sin empezar', 'prog': 'En curso', 'stamped': 'Sellado', 'certProg': lambda d, t: '%d de %d bloques completados' % (d, t),
           'prev': 'Vista previa del certificado', 'print': 'Imprimir certificado', 'dl': 'Descargar PNG', 'sample': 'Vista previa de muestra',
           'h3': ['Ritmo semanal', 'Pasaporte de eras', 'Certificado de finalización']},
}
FILES = ['engagement/engagement_w2.js', 'engagement/engagement_w2.css', 'engagement_w2.py', 'smoke_engagement_w2.py']

def static_checks():
    src = ''.join(open(os.path.join(HERE, f), encoding='utf-8').read() for f in FILES[:3])
    check('no em or en dashes in the Wave 2 copy (js, css, py)', not DASH.search(src), DASH.findall(src)[:5])
    check('no banned phrases (no ads / free forever) in the Wave 2 copy', not BANNED.search(src))
    bp = open(os.path.join(HERE, 'build_preview.py'), encoding='utf-8').read()
    w2_live = re.search(r'^ENGAGEMENT_W2_LIVE = True\b', bp, re.M) is not None
    check('ENGAGEMENT_W2_LIVE flag present in tools/build_preview.py', w2_live or re.search(r'^ENGAGEMENT_W2_LIVE = False\b', bp, re.M) is not None, 'live' if w2_live else 'staging only')
    if LIVE: return
    if not PROD:
        for f in ('preview/index.html', 'preview/es/index.html'):
            s = open(os.path.join(REPO, f), encoding='utf-8').read()
            check('staging ' + f + ' carries Wave 2 (styles + script)', 'id="ttsEngagementW2Css"' in s and 'ttsEngagementW2' in s and s.count('ttsEngagementJs') == 1)
    if not w2_live:
        d = subprocess.run(['git', 'diff', '--stat', 'HEAD', '--', 'index.html', 'es/index.html'], cwd=REPO, capture_output=True, text=True).stdout.strip()
        check('live index.html and es/index.html unchanged (git diff empty)', d == '', d)
        for f in ('index.html', 'es/index.html'):
            s = open(os.path.join(REPO, f), encoding='utf-8').read()
            check('live ' + f + ' has no Wave 2 module', 'ttsEngagementW2' not in s and 'engPassport' not in s)
    else:  # live release: the live pages carry Wave 2
        for f in ('index.html', 'es/index.html'):
            s = open(os.path.join(REPO, f), encoding='utf-8').read()
            check('live ' + f + ' carries Wave 2 (styles + script)', 'id="ttsEngagementW2Css"' in s and 'ttsEngagementW2' in s and s.count('ttsEngagementJs') == 1)
    with tempfile.TemporaryDirectory() as t:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'build_preview.py'), '--live', '--out=' + t + '/index.html'], cwd=REPO, capture_output=True, text=True)
        a = os.path.join(t, 'index.html')  # build_preview.py writes only the English page with --out=
        same = os.path.exists(a) and open(a, 'rb').read() == open(os.path.join(REPO, 'index.html'), 'rb').read()
        check('a fresh live build of index.html is byte-identical to the committed live page' if w2_live else 'a fresh live build of index.html is byte-identical to the committed live page (no Wave 2)', same, r.stderr[-200:])
    d = subprocess.run(['git', 'status', '--short', '--', 'scripture', 'es/scripture', 'preview/scripture', 'preview/es/scripture', 'audio', 'es/audio', 'preview/audio', 'preview/es/audio'], cwd=REPO, capture_output=True, text=True).stdout.strip()
    check('scripture JSON and audio files untouched', d == '', d)

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

CONTRAST = """(sel) => {
  const lum = (c) => { const m = c.match(/[\\d.]+/g).map(Number); const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(m[0]) + 0.7152 * f(m[1]) + 0.0722 * f(m[2]); };
  const bgOf = (el) => { while (el) { const b = getComputedStyle(el).backgroundColor; if (b && !/rgba\\(0, 0, 0, 0\\)|transparent/.test(b)) return b; el = el.parentElement; } return 'rgb(255,255,255)'; };
  let worst = 99, at = '';
  document.querySelectorAll(sel).forEach((el) => { if (!el.offsetParent) return; const a = lum(getComputedStyle(el).color), b = lum(bgOf(el)); const r = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); if (r < worst) { worst = r; at = el.className + ': ' + el.textContent.slice(0, 30); } });
  return [Math.round(worst * 100) / 100, at];
}"""

async def hide_toast(page):
    await page.evaluate("() => { document.querySelectorAll('.eng-toast').forEach(t => t.classList.remove('on')); }")

async def run(pw, base, lang, mobile, dark):
    grp = lang + '-' + ('mobile' if mobile else 'desktop') + '-' + ('dark' if dark else 'light')
    url = base.rstrip('/') + ((PRE + 'es/') if lang == 'es' else PRE)
    X = L[lang]
    br = await pw.chromium.launch()
    kw = dict(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2) if mobile else dict(viewport={'width': 1280, 'height': 800})
    ctx = await br.new_context(color_scheme='dark' if dark else 'light', accept_downloads=True, **kw)
    errs = []
    page = await ctx.new_page()
    page.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
    page.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    c = lambda n, ok, x='': check(n, ok, x, grp)
    vh = 844 if mobile else 800
    await page.goto(url + '?v=' + str(os.getpid()), wait_until='load'); await page.wait_for_timeout(1200)
    c('header and tab bar stay clean (no Wave 2 widgets)', await page.evaluate("() => !document.querySelector('.tts-brand [class*=eng-], .tts-tabbar [class*=eng-], header [class*=eng-]')"))
    await page.click('#tab-progress'); await page.wait_for_timeout(500)
    order = await page.evaluate("""() => [...document.getElementById('engProgress').children].map(e => e.id || (e.querySelector('#engHeat') ? 'heat' : e.querySelector('#engBadges') ? 'badges' : e.querySelector('#engStats') ? 'stats' : e.className))""")
    c('Tab 4 order: stats, Weekly Rhythm, heatmap, Era Passport, badges, Certificate, community, bottom button', order == ['stats', 'engRhythm', 'heat', 'engPassport', 'badges', 'engCert', 'engCommunity', 'engBack'], order)
    h3 = await page.evaluate("() => ['engRhythm', 'engPassport', 'engCert'].map(id => document.querySelector('#' + id + ' h3').textContent.trim())")
    c('Wave 2 card titles: ' + ' / '.join(X['h3']), h3 == X['h3'], h3)
    # ---- 1) the bottom button
    back = page.locator('#engBack')
    lbl = (await back.inner_text()).strip()
    c('bottom button, new visitor: "' + X['start'] + '"', lbl == X['start'], lbl)
    sty = await page.evaluate("() => { const s = getComputedStyle(document.getElementById('engBack')); return [s.backgroundColor, s.color, s.borderColor, s.fontSize, s.fontWeight]; }")
    want = ['rgb(43, 39, 36)', 'rgb(219, 216, 212)', 'rgb(80, 76, 71)'] if dark else ['rgb(250, 250, 249)', 'rgb(41, 37, 36)', 'rgb(214, 211, 209)']
    c('bottom button keeps the muted dark style (not orange), same as Wave 1', sty[:3] == want and sty[3] == '12.8px' and sty[4] == '600', sty)
    c('bottom button no longer relies on the load-time data-goto-tab binding', await page.evaluate("() => { const b = document.getElementById('engBack'); return !b.hasAttribute('data-goto-tab') && !b.classList.contains('guide-jump-btn') && b.classList.contains('eng-back'); }"))
    bb = await back.bounding_box()
    c('bottom button label fits on one line', bb and bb['height'] <= 40, bb)
    await back.click(); await page.wait_for_timeout(1300)
    st = await page.evaluate("() => { const r = document.getElementById('block-e1-1'); const b = r ? r.getBoundingClientRect() : null; return { tab: state.activeTab, era: state.selectedEraId, vis: !!b && b.top >= 0 && b.bottom <= innerHeight, shown: !document.getElementById('view-timeline').classList.contains('hidden') }; }")
    c('click (new visitor): opens 1. Timeline & Reading Plan at Era 1 with Genesis 1-11 in view', st['tab'] == 'timeline' and st['shown'] and st['era'] == 'era-1' and st['vis'], st)
    ids = await page.evaluate("() => TRACKED_BLOCKS.map(x => x.block.id)")
    c('50 tracked reading blocks', len(ids) == 50, len(ids))
    await page.evaluate("(ids) => { setBlockStatus(ids[0], 'completed'); setBlockStatus(ids[1], 'completed'); setBlockStatus(ids[2], 'reading'); }", ids)
    await page.click('#tab-progress'); await page.wait_for_timeout(500); await hide_toast(page)
    ref = await page.evaluate("(id) => { const b = ERAS[0].blocks.find(x => x.id === id); return String(b.shortRef || b.ref).replace(/\\s*[\\u2013\\u2014]\\s*/g, '-'); }", ids[2])
    exp = X['backto'] + ref + ' →'
    if len(exp) > 42: exp = X['cont']
    lbl = (await back.inner_text()).strip()
    c('bottom button, lesson in progress: "' + exp + '"', lbl == exp, lbl)
    bb = await back.bounding_box()
    c('lesson label fits on one line (no awkward wrap)', bb and bb['height'] <= 40, bb)
    await back.click(); await page.wait_for_timeout(1300)
    st = await page.evaluate("(id) => { const r = document.getElementById('block-' + id); const b = r ? r.getBoundingClientRect() : null; return { tab: state.activeTab, era: state.selectedEraId, vis: !!b && b.top >= 0 && b.bottom <= innerHeight, focus: document.activeElement === r }; }", ids[2])
    c('click (lesson in progress): opens Era 1 with that lesson in view and focused', st['tab'] == 'timeline' and st['era'] == 'era-1' and st['vis'] and st['focus'], st)
    # ---- 2) Weekly Rhythm
    await page.click('#tab-progress'); await page.wait_for_timeout(400)
    seg = await page.evaluate("() => [...document.querySelectorAll('#engGoalSeg [data-eng-goal]')].map(b => [b.textContent.trim(), b.getAttribute('aria-checked')])")
    c('goal selector: 3 / 5 / 7 days with 5 days selected by default', [s[0] for s in seg] == X['goals'] and [s[1] for s in seg] == ['false', 'true', 'false'], seg)
    w = await page.evaluate("() => window.ttsEngW2.week()")
    ring = await page.evaluate("() => [document.querySelector('.eng-ring-num').textContent, document.querySelector('.eng-ring-sub').textContent, document.querySelector('.eng-ring').getAttribute('aria-label')]")
    c('ring shows this week\'s study days of the goal (today counts)', w['count'] >= 1 and ring[0] == '%d / 5' % w['count'] and ring[1] == X['ringsub'] and ring[2], (ring, w['count']))
    await page.click('#engGoalSeg [data-eng-goal="3"]'); await page.wait_for_timeout(300)
    saved = await page.evaluate("() => JSON.parse(localStorage.getItem('tts-engagement-v1'))")
    c('choosing 3 days updates the ring and saves weeklyGoal in tts-engagement-v1 (synced payload)', ((await page.locator('.eng-ring-num').text_content()) or '').startswith(str(w['count']) + ' / 3') and saved.get('weeklyGoal') == 3 and saved.get('weeklyGoal_t', 0) > 0, saved.get('weeklyGoal'))
    m = await page.evaluate("() => [window.ttsEngMerge({ weeklyGoal: 7, weeklyGoal_t: 5 }, { weeklyGoal: 3, weeklyGoal_t: 9 }).weeklyGoal, window.ttsEngMerge({ weeklyGoal: 7, weeklyGoal_t: 9 }, { weeklyGoal: 3, weeklyGoal_t: 5 }).weeklyGoal, window.ttsEngMerge({ eraStamps: { 'era-1': 'done' } }, { eraStamps: { 'era-1': '2026-12-10' } }).eraStamps['era-1'], window.ttsEngMerge({ certName: 'A', certName_t: 1 }, { certName: 'B', certName_t: 2 }).certName]")
    c('sync merge keeps the newer goal, a real stamp date and the newer certificate name', m == [3, 7, '2026-12-10', 'B'], m)
    # seed every day of this week so far, then reload: the count follows the study-day history
    days = await page.evaluate("""() => { const e = JSON.parse(localStorage.getItem('tts-engagement-v1')); const d = new Date(); const dow = (d.getDay() + 6) % 7; const out = [];
        for (let i = 0; i <= dow; i++) { const x = new Date(d.getFullYear(), d.getMonth(), d.getDate() - dow + i); const k = x.getFullYear() + '-' + String(x.getMonth() + 1).padStart(2, '0') + '-' + String(x.getDate()).padStart(2, '0'); e.studyDays[k] = Object.assign({}, e.studyDays[k], { c: 2 }); out.push(k); }
        const p = new Date(d.getFullYear(), d.getMonth(), d.getDate() - dow - 1); const pk = p.getFullYear() + '-' + String(p.getMonth() + 1).padStart(2, '0') + '-' + String(p.getDate()).padStart(2, '0'); e.studyDays[pk] = { c: 3 };
        localStorage.setItem('tts-engagement-v1', JSON.stringify(e)); return out.length; }""")
    await page.reload(wait_until='load'); await page.wait_for_timeout(1200)
    await page.click('#tab-progress'); await page.wait_for_timeout(400)
    seg = await page.evaluate("() => [...document.querySelectorAll('#engGoalSeg [data-eng-goal]')].map(b => b.getAttribute('aria-checked'))")
    c('the 3-day goal is kept after a reload', seg == ['true', 'false', 'false'], seg)
    num = await page.locator('.eng-ring-num').text_content(); msg = await page.locator('#engRhythmSt').inner_text()
    exp_msg = X['complete'] if days >= 3 else X['left'](3 - days)
    c('ring counts Monday to today only (last Sunday excluded): %d / 3' % days, num == '%d / 3' % days, num)
    c('status line: "' + exp_msg + '"', msg.strip() == exp_msg, msg)
    await page.click('#engGoalSeg [data-eng-goal="7"]'); await page.wait_for_timeout(300)
    left7 = 7 - days; dl_week = await page.evaluate("() => window.ttsEngW2.week().left")
    msg7 = (await page.locator('#engRhythmSt').inner_text()).strip()
    c('7 days: ring and status follow the new goal', (await page.locator('.eng-ring-num').text_content()) == '%d / 7' % days and (msg7 == X['left'](left7) or left7 > dl_week), msg7)
    c('Weekly Rhythm uses the page colors: ring track and bar drawn', await page.evaluate("() => { const b = getComputedStyle(document.querySelector('.eng-ring-bar')).stroke; return /247, 147, 26|180, 83, 9|240, 168, 113/.test(b); }"))
    # ---- 3) Era Passport
    stamps = await page.evaluate("() => [...document.querySelectorAll('#engPassGrid .eng-stamp')].map(s => [s.dataset.engEra, s.querySelector('.eng-st-l').textContent, s.className.replace('eng-stamp ', ''), s.querySelector('.eng-st-s').textContent, !!s.querySelector('svg path.st-ic')])")
    c('9 stamps in chronological order with the page era labels', [s[1] for s in stamps] == X['eras'] and [s[0] for s in stamps] == ['era-1', 'era-2', 'era-3', 'era-4', 'era-5', 'era-bridge', 'era-6', 'era-7', 'era-8'], [s[1] for s in stamps])
    c('each stamp has its own inline SVG emblem', all(s[4] for s in stamps) and len(set(await page.evaluate("() => [...document.querySelectorAll('#engPassGrid .st-ic')].map(p => p.getAttribute('d'))"))) == 9)
    c('Era 1 in progress (2/3), Era 2 not started', stamps[0][2] == 'is-prog' and stamps[0][3] == X['prog'] + ' · 2/3' and stamps[1][2] == 'is-not' and stamps[1][3] == X['notStarted'], stamps[:2])
    await page.evaluate("(ids) => ids.filter(i => /^e1-/.test(i)).forEach(i => setBlockStatus(i, 'completed'))", ids); await page.wait_for_timeout(400); await hide_toast(page)
    s1 = await page.evaluate("() => { const s = document.querySelector('[data-eng-era=\"era-1\"]'); return [s.className, s.querySelector('.eng-st-s').textContent, getComputedStyle(s.querySelector('.eng-stsvg')).transform]; }")
    c('finishing Era 1 stamps it (gold seal, dated today)', 'is-done' in s1[0] and s1[1].startswith(X['stamped']) and s1[2] != 'none', s1)
    ct = await page.evaluate(CONTRAST, '.eng-st-l, .eng-st-s, .eng-rhythm-st, .eng-cert-p, .eng-seg-b, #engBack')
    c('Wave 2 text contrast at least 4.5:1', ct[0] >= 4.5, ct)
    await page.click('[data-eng-era="era-3"]'); await page.wait_for_timeout(1300)
    st = await page.evaluate("() => { const d = document.getElementById('eraDetailContainer').getBoundingClientRect(); return { tab: state.activeTab, era: state.selectedEraId, top: Math.round(d.top), rows: !!document.getElementById('block-e3-1') }; }")
    c('a stamp click opens 1. Timeline & Reading Plan at that era (Era 3)', st['tab'] == 'timeline' and st['era'] == 'era-3' and st['rows'] and -5 <= st['top'] <= vh * 0.6, st)
    # ---- 4) Completion Certificate (locked, sample preview)
    await page.click('#tab-progress'); await page.wait_for_timeout(400)
    done_n = await page.evaluate("() => TRACKED_BLOCKS.filter(x => state.blockStatuses[x.block.id] === 'completed').length")
    cp = (await page.locator('#engCertProg').inner_text()).strip()
    c('certificate progress: "' + X['certProg'](done_n, 50) + '"', cp == X['certProg'](done_n, 50), cp)
    btns = await page.evaluate("() => [...document.querySelectorAll('#engCertBtns button')].map(b => b.textContent.trim())")
    c('locked: only "' + X['prev'] + '" (no print or download yet)', btns == [X['prev']], btns)
    await page.fill('#engCertName', 'Grace Reader'); await page.locator('#engCertName').blur(); await page.wait_for_timeout(600)
    c('the certificate name is saved', await page.evaluate("() => JSON.parse(localStorage.getItem('tts-engagement-v1')).certName === 'Grace Reader'"))
    await page.click('#engCertPreview'); await page.wait_for_timeout(500)
    dl = await page.evaluate("""() => { const o = document.getElementById('engCertOv'), cv = document.getElementById('engCertCanvas'); const x = cv.getContext('2d'); const d = x.getImageData(0, 0, cv.width, cv.height).data; let mn = 255, mx = 0; for (let i = 0; i < d.length; i += 4 * 997) { mn = Math.min(mn, d[i]); mx = Math.max(mx, d[i]); }
        return { open: !o.hidden, t: document.getElementById('engCertDlgT').textContent, tag: !document.getElementById('engCertTag').hidden && document.getElementById('engCertTag').textContent, w: cv.width, h: cv.height, range: mx - mn, btns: o.querySelectorAll('#engCertDlgBtns button').length }; }""")
    c('Sample Preview dialog opens, clearly marked, no print or download', dl['open'] and dl['t'] == X['sample'] and dl['tag'] and dl['btns'] == 0, dl)
    c('certificate canvas is drawn (1650x1275, not blank)', dl['w'] == 1650 and dl['h'] == 1275 and dl['range'] > 80, dl)
    c('dialog fits the viewport (no horizontal overflow)', await page.evaluate("() => { const r = document.querySelector('.eng-cert-dlg').getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth; }"))
    if SHOTS and lang == 'en' and not mobile and not dark:
        os.makedirs(SHOT_DIR, exist_ok=True); await page.screenshot(path=os.path.join(SHOT_DIR, 'certificate-sample-preview-en-desktop.png'))
    await page.keyboard.press('Escape'); await page.wait_for_timeout(200)
    c('Escape closes the dialog', await page.evaluate("() => document.getElementById('engCertOv').hidden"))
    diff = await page.evaluate("() => { const a = window.ttsEngW2.drawCert(true).toDataURL(), b = window.ttsEngW2.drawCert(false).toDataURL(); return a !== b; }")
    c('the unlocked certificate has no Sample Preview watermark (differs from the sample)', diff)
    ow = await page.evaluate("() => document.documentElement.scrollWidth - innerWidth")
    c('Tab 4: no horizontal overflow', ow <= 0, ow)
    if SHOTS and not dark and ((lang == 'en' and not mobile) or (lang == 'es' and mobile)):
        os.makedirs(SHOT_DIR, exist_ok=True)
        await hide_toast(page)
        clip = await page.evaluate("() => { const a = document.getElementById('engRhythm').getBoundingClientRect(), b = document.getElementById('engPassport').getBoundingClientRect(); return { x: 0, y: a.top + scrollY - 12, width: innerWidth, height: b.bottom - a.top + 24 }; }")
        await page.screenshot(path=os.path.join(SHOT_DIR, 'tab4-wave2-%s-%s.png' % (lang, 'phone' if mobile else 'desktop')), full_page=True, clip=clip)
    # ---- 4b) unlocked at 100%
    await page.evaluate("(ids) => ids.forEach(i => setBlockStatus(i, 'completed'))", ids); await page.wait_for_timeout(600); await hide_toast(page)
    cp = (await page.locator('#engCertProg').inner_text()).strip()
    btns = await page.evaluate("() => [...document.querySelectorAll('#engCertBtns button')].map(b => b.textContent.trim())")
    c('100%: "' + X['certProg'](50, 50) + '" with Print Certificate and Download PNG', cp == X['certProg'](50, 50) and btns[:2] == [X['print'], X['dl']], (cp, btns))
    c('all 9 stamps stamped at 100%', await page.evaluate("() => document.querySelectorAll('#engPassGrid .eng-stamp.is-done').length === 9"))
    async with page.expect_download(timeout=15000) as di:
        await page.click('#engCertDl')
    d = await di.value; p = await d.path(); sz = os.path.getsize(p) if p else 0
    head = open(p, 'rb').read(8) if p else b''
    c('Download PNG saves a real PNG certificate', d.suggested_filename.endswith('.png') and head == b'\x89PNG\r\n\x1a\n' and sz > 40000, (d.suggested_filename, sz))
    await page.evaluate("() => { window.__printed = 0; window.print = () => { window.__printed++; }; }")
    await page.click('#engCertPrint'); await page.wait_for_timeout(500)
    pr = await page.evaluate("() => { const i = document.querySelector('#engCertPrintBox img'); return { n: window.__printed, img: !!i && i.src.startsWith('data:image/png'), cls: document.documentElement.classList.contains('eng-printing'), page: !!document.getElementById('engCertPage') }; }")
    c('Print Certificate prints the certificate image only (print view + landscape page)', pr['n'] == 1 and pr['img'] and pr['cls'] and pr['page'], pr)
    await page.emulate_media(media='print')
    pv = await page.evaluate("() => [getComputedStyle(document.getElementById('engCertPrintBox')).display, getComputedStyle(document.querySelector('header, .tts-brand') || document.body.firstElementChild).display]")
    await page.emulate_media(media='screen')
    c('print CSS shows only the certificate', pv[0] == 'block' and pv[1] == 'none', pv)
    await page.evaluate("() => window.dispatchEvent(new Event('afterprint'))")
    c('after printing the page returns to normal', await page.evaluate("() => !document.documentElement.classList.contains('eng-printing') && !document.getElementById('engCertPage')"))
    lbl = (await back.inner_text()).strip()
    c('bottom button, all readings done: "' + X['done'] + '"', lbl == X['done'], lbl)
    await back.click(); await page.wait_for_timeout(1000)
    c('click (all done): opens 1. Timeline & Reading Plan', await page.evaluate("() => state.activeTab === 'timeline' && !document.getElementById('view-timeline').classList.contains('hidden')"))
    if SHOTS and lang == 'es' and mobile and dark:
        os.makedirs(SHOT_DIR, exist_ok=True)
        await page.click('#tab-progress'); await page.wait_for_timeout(500); await hide_toast(page)
        clip = await page.evaluate("() => { const a = document.getElementById('engPassport').getBoundingClientRect(), b = document.getElementById('engBack').getBoundingClientRect(), c = document.getElementById('engCert').getBoundingClientRect(); return { x: 0, y: c.top + scrollY - 12, width: innerWidth, height: b.bottom - c.top + 24 }; }")
        await page.screenshot(path=os.path.join(SHOT_DIR, 'tab4-certificate-back-button-es-phone-dark.png'), full_page=True, clip=clip)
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
                    except Exception as e: check('run completed', False, repr(e)[:300], lang + '-' + ('mobile' if mobile else 'desktop') + '-' + ('dark' if dark else 'light'))
    if srv: srv.shutdown()
    print('\nSUMMARY (' + ('live ' + base if BASE else 'local') + ')')
    for g, (p, f) in per.items(): print('  %-22s %3d passed, %d failed' % (g, p, f))
    print('TOTAL: %d passed, %d failed' % (n_pass, n_fail))
    sys.exit(0 if n_fail == 0 else 1)

asyncio.run(main())
