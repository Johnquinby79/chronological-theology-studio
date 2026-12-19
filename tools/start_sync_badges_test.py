#!/usr/bin/env python3
# Start Here sync and badges section test (2026-12-18, John [pt540u] "Yes, draft this up"): /preview/ and /preview/es/ in Chrome,
# desktop 1280x900 and phone 390x844, light and dark. Checks: the section sits directly above "Ready to start?"; no horizontal overflow;
# "Set up Sync progress" opens the Sync dialog; "Open Progress & Badges" switches to Tab 4; no console or page errors; no em/en dashes
# or "no ads" / "free forever" wording in the section; live / and /es/ carry the section too once START_SYNC_BADGES_LIVE = True (live release 2026-12-18, John [t544u]), and never carry the
# lock-screen audio module (ttsLockAudioJs, staging only).
#   python3 tools/start_sync_badges_test.py [--live] [--shots=DIR]   (--live: the deployed pages on https://theologytimeline.com)
import asyncio, functools, http.server, threading, sys, os, re
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = '--live' in sys.argv
SSB_LIVE = re.search(r'^START_SYNC_BADGES_LIVE = (True|False)', open(os.path.join(REPO, 'tools', 'build_preview.py'), encoding='utf-8').read(), re.M).group(1) == 'True'
SHOTS = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--shots=')), None)
res = []
def rec(name, ok, info=''):
    res.append(ok); print(('PASS ' if ok else 'FAIL ') + name + (('  ' + str(info)) if info and not ok else ''))

for lang in ('en', 'es'):
    h = open(os.path.join(REPO, 'preview', lang == 'es' and 'es' or '', 'index.html'), encoding='utf-8').read()
    m = re.search(r'<section class="ssb .*?</section>', h, re.S)
    sec = m.group(0) if m else ''
    rec(lang + ' staging has the section', bool(sec))
    rec(lang + ' section has no em or en dash', '\u2014' not in sec and '\u2013' not in sec)
    rec(lang + ' section avoids banned phrases', not re.search(r'no ads|free forever|sin anuncios|gratis para siempre', sec, re.I))
    rec(lang + ' section sits right above the three collapsed drawers (moved by sync nudges, 2026-12-19)', bool(m) and re.match(r'\s*<div class="fn-drawers" id="fnDrawers"', h[m.end():]) is not None)
    lv = open(os.path.join(REPO, lang == 'es' and 'es' or '', 'index.html'), encoding='utf-8').read()
    if SSB_LIVE:
        rec(lang + ' live page has the section (START_SYNC_BADGES_LIVE = True)', 'id="ssbSection"' in lv and 'ssbCss' in lv)
        m2 = re.search(r'<section class="ssb .*?</section>', lv, re.S)
        rec(lang + ' live section sits right above the three collapsed drawers (moved by sync nudges, 2026-12-19)', bool(m2) and re.match(r'\s*<div class="fn-drawers" id="fnDrawers"', lv[m2.end():]) is not None)
    else:
        rec(lang + ' live page has no section', 'ssbSection' not in lv and 'ssbCss' not in lv)
    rec(lang + ' live page does not carry the lock-screen audio module (ttsLockAudioJs)', 'ttsLockAudioJs' not in lv)

if LIVE:
    base = 'https://theologytimeline.com'
else:
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=REPO))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]

PATHS = [('en', '/preview/'), ('es', '/preview/es/')] + ([('en', '/'), ('es', '/es/')] if SSB_LIVE else [])

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang, path in PATHS:
            for dev, vp in (('desktop', {'width': 1280, 'height': 900}), ('mobile', {'width': 390, 'height': 844})):
                for scheme in ('light', 'dark'):
                    tag = '%s %s %s %s' % (lang, path, dev, scheme)
                    ctx = await b.new_context(viewport=vp, color_scheme=scheme, is_mobile=(dev == 'mobile'), has_touch=(dev == 'mobile'))
                    pg = await ctx.new_page(); errs = []
                    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                    pg.on('pageerror', lambda e: errs.append(str(e)))
                    await pg.goto(base + path, wait_until='networkidle')
                    if not path.startswith('/preview'):
                        rec(tag + ' live page has the GA4 script and no lock-screen audio module', await pg.evaluate("!!document.getElementById('ttsGa4') && !document.getElementById('ttsLockAudioJs')"))
                    await pg.wait_for_timeout(800)
                    vis = await pg.evaluate("(() => { const s = document.getElementById('ssbSection'); if (!s) return null; const r = s.getBoundingClientRect(); const c = document.getElementById('startBottomCta').getBoundingClientRect(); return {w: r.width, h: r.height, above: r.bottom <= c.top + 1, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, dark: matchMedia('(prefers-color-scheme: dark)').matches}; })()")
                    rec(tag + ' section visible on Start Here', vis and vis['w'] > 0 and vis['h'] > 0, vis)
                    rec(tag + ' section is above Ready to start', vis and vis['above'], vis)
                    rec(tag + ' no horizontal overflow', vis and vis['sw'] <= vis['cw'] + 1, vis)
                    rec(tag + ' color scheme applied', vis and vis['dark'] == (scheme == 'dark'), vis)
                    if SHOTS:
                        os.makedirs(SHOTS, exist_ok=True)
                        await pg.locator('#ssbSection').scroll_into_view_if_needed()
                        await pg.evaluate("window.scrollBy(0, -70)")
                        await pg.wait_for_timeout(300)
                        await pg.screenshot(path=os.path.join(SHOTS, 'start-sync-badges-%s-%s-%s.png' % (lang, dev, scheme)))
                    await pg.click('#ssbSyncBtn')
                    await pg.wait_for_timeout(500)
                    dlg = await pg.evaluate("(() => { const o = document.querySelector('.cts-sync-overlay'); return !!o && !o.hidden && o.getBoundingClientRect().width > 0; })()")
                    rec(tag + ' sync button opens the Sync dialog', dlg)
                    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
                    await pg.evaluate("(() => { const o = document.querySelector('.cts-sync-overlay'); if (o) o.hidden = true; })()")
                    await pg.click('#ssbProgressBtn')
                    await pg.wait_for_timeout(600)
                    prog = await pg.evaluate("(() => { const v = document.getElementById('view-progress'); return !v.classList.contains('hidden') && document.getElementById('tab-progress').getAttribute('aria-selected') === 'true'; })()")
                    rec(tag + ' progress button opens Tab 4 Progress & Badges', prog)
                    rec(tag + ' no console or page errors', not errs, errs[:3])
                    await ctx.close()
        await b.close()
asyncio.run(main())
print('%d/%d passed' % (sum(res), len(res)))
sys.exit(0 if all(res) else 1)
