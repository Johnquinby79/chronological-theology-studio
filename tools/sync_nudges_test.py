# Automated verification for tools/sync_nudges.py (staging /preview/ and /preview/es/).
import asyncio, http.server, os, re, socketserver, threading
from playwright.async_api import async_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = '/usr/bin/google-chrome'
PASSED = 0

def ok(cond, msg):
    global PASSED
    assert cond, 'FAIL: ' + msg
    PASSED += 1

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=REPO, **kw)
    def log_message(self, *a): pass

def start_server():
    srv = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, port

def check_static():
    for path in ('index.html', 'es/index.html'):
        s = open(os.path.join(REPO, path), encoding='utf-8').read()
        ok('ttsSyncNudgesJs' in s, f'live {path} contains sync_nudges (SYNC_NUDGES_LIVE = True, live release 2026-12-19)')
    for lang, path in (('en', 'preview/index.html'), ('es', 'preview/es/index.html')):
        s = open(os.path.join(REPO, path), encoding='utf-8').read()
        ok('ttsSyncNudgesJs' in s, f'{lang} staging contains sync_nudges')
        # Check forbidden phrases & em/en dashes in our injected block
        m = re.search(r'<script id="ttsSyncNudgesJs">[\s\S]*?</script>', s)
        ok(bool(m), f'{lang} script block present')
        js = m.group(0)
        for bad in ('no ads', 'free forever', 'sin anuncios', 'gratis para siempre', '—', '–'):
            ok(bad not in js.lower(), f'{lang} nudges JS free of {bad!r}')

async def run_browser(port):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for lang, url in (('en', f'http://127.0.0.1:{port}/preview/'), ('es', f'http://127.0.0.1:{port}/preview/es/')):
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
            pg = await ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(url, wait_until='domcontentloaded')
            await pg.wait_for_timeout(1000)

            mf = await pg.evaluate("() => !!document.getElementById('mfJs')")  # mobile first-screen update (staging, 2026-12-24): Sync card retitled as an optional backup
            # A1-A6: Start Here order, hero link, Sync card title, Community link, Step 5 copy
            start_info = await pg.evaluate("""() => {
                const kids = [...document.getElementById('view-start').children].map(c => c.id);
                const sl = document.getElementById('ctsSyncStartLink');
                const h4 = document.querySelector('#ssbSyncCard h4');
                const commBtn = document.querySelector('#ssbTrackCard [data-sn-go-comm]');
                const step5 = [...document.querySelectorAll('#fnDrawerHow li')].pop();
                return {
                    kids,
                    heroLink: sl ? sl.textContent.trim() : '',
                    syncH4: h4 ? h4.textContent.trim() : '',
                    hasCommBtn: !!commBtn,
                    step5: step5 ? step5.textContent.trim() : '',
                    overflow: document.documentElement.scrollWidth > window.innerWidth
                };
            }""")
            ok(start_info['kids'].index('ssbSection') < start_info['kids'].index('fnDrawers'), f'{lang} A2 #ssbSection above #fnDrawers: {start_info["kids"]}')
            ok(start_info['kids'].index('fnHero') < start_info['kids'].index('ssbSection'), f'{lang} A2 #ssbSection after #fnHero')
            expected_hero = 'Save your progress across devices' if lang == 'en' else 'Guarda tu progreso en todos tus dispositivos'
            ok(start_info['heroLink'] == expected_hero, f'{lang} A1 heroLink={start_info["heroLink"]!r}')
            if mf:
                ok(('optional' in start_info['syncH4'].lower()) if lang == 'en' else ('opcional' in start_info['syncH4'].lower()), f'{lang} A3 syncH4 framed as optional backup={start_info["syncH4"]!r}')
            else:
                ok(('badges safe' in start_info['syncH4'].lower()) if lang == 'en' else ('insignias' in start_info['syncH4'].lower()), f'{lang} A3 syncH4={start_info["syncH4"]!r}')
            ok(start_info['hasCommBtn'], f'{lang} A4 Community link on Start Here')
            if mf:  # the Sync card now follows the progress card, so the step points to the section before it on this tab
                ok(('in the section above on this tab' in start_info['step5']) if lang == 'en' else ('en la sección anterior de esta pestaña' in start_info['step5']), f'{lang} A6 step5 directional copy (mobile first)={start_info["step5"]!r}')
            else:
                ok(('above on this tab' in start_info['step5']) if lang == 'en' else ('arriba en esta pestaña' in start_info['step5']), f'{lang} A6 step5 directional copy')
            ok(not start_info['overflow'], f'{lang} 390px no horizontal overflow')

            # A4 click -> jumps to Tab 4 #engCommunity, and B3 order (#engCommunity directly below Badges, above Certificate)
            await pg.click('#ssbTrackCard [data-sn-go-comm]')
            await pg.wait_for_timeout(400)
            tab4 = await pg.evaluate("""() => {
                const cards = [...document.querySelectorAll('#engProgress > .eng-card')];
                const idxBadges = cards.findIndex(c => c.querySelector('#engBadges'));
                const idxComm = cards.findIndex(c => c.id === 'engCommunity');
                const idxCert = cards.findIndex(c => c.id === 'engCert');
                return { idxBadges, idxComm, idxCert, active: document.getElementById('tab-progress').getAttribute('aria-selected') };
            }""")
            ok(tab4['active'] == 'true', f'{lang} A4 jumped to Tab 4')
            adaptive = await pg.evaluate("() => !!document.getElementById('ttsTab4AdaptiveJs')")
            if mf:  # progress and badges come before the Community card, which asks for Sync
                ok(tab4['idxBadges'] >= 0 and tab4['idxComm'] == tab4['idxBadges'] + 1 and tab4['idxCert'] == tab4['idxComm'] + 1, f'{lang} mobile first: Community card directly below Badges, above Certificate: {tab4}')
            elif adaptive:
                ok(tab4['idxComm'] == 1 and tab4['idxBadges'] < tab4['idxCert'], f'{lang} adaptive: unenrolled Community card is first after the Tab 4 intro: {tab4}')
            else:
                ok(tab4['idxBadges'] >= 0 and tab4['idxComm'] == tab4['idxBadges'] + 1 and tab4['idxCert'] == tab4['idxComm'] + 1, f'{lang} B3 Tab 4 order: {tab4}')

            # B4: Accented Latin letters accepted + accented profanity blocked
            b4 = await pg.evaluate("""() => {
                const r1 = window.ttsEng.setCommunity('José María');
                const d1 = window.ttsEng.data();
                const r2 = window.ttsEng.setCommunity('Sofía Ángel-Ñ');
                const r3 = window.ttsEng.setCommunity('Púta123');
                // Reset opt-in for subsequent tests
                const e = JSON.parse(localStorage.getItem('tts-engagement-v1') || '{}');
                e.community_opt_in = false; e.community_display_name = '';
                localStorage.setItem('tts-engagement-v1', JSON.stringify(e));
                return { r1, d1name: d1.community_display_name, r2, r3 };
            }""")
            ok(b4['r1']['ok'] and b4['d1name'] == 'José María', f'{lang} B4 José María accepted: {b4}')
            ok(b4['r2']['ok'], f'{lang} B4 Sofía Ángel-Ñ accepted')
            ok(not b4['r3']['ok'], f'{lang} B4 accented profanity blocked')

            # Reload fresh to test B1 auto-prompt + P3.1 toast Sync + P3.2 Tab 1 inline card + cooldown + P2 post-Sync
            await pg.reload(wait_until='domcontentloaded')
            await pg.wait_for_timeout(800)
            await pg.click('#tab-timeline')
            await pg.wait_for_timeout(600)

            # B1: Mark first reading Done -> automatic Sync prompt MUST appear now!
            done1 = pg.locator('.status-btn[data-block-id="e1-1"][data-status="completed"]').first
            await done1.scroll_into_view_if_needed()
            await done1.click()
            await pg.wait_for_timeout(700)
            b1 = await pg.evaluate("""() => {
                const ov = document.querySelector('.cts-sync-overlay');
                const dlg = ov && !ov.hidden ? ov.querySelector('.cts-sync-dialog') : null;
                const toastSync = document.querySelector('.eng-toast .eng-toast-sync[data-cts-sync]');
                return { promptVisible: !!(dlg && dlg.classList.contains('is-prompt')), hasToastSync: !!toastSync };
            }""")
            ok(b1['promptVisible'], f'{lang} B1 automatic Sync prompt appeared on first Done click!')
            ok(b1['hasToastSync'], f'{lang} P3.1 badge toast has Sync link with data-cts-sync')

            # Dismiss auto prompt with Not now
            await pg.click('#ctsSyncNotNow')
            await pg.wait_for_timeout(300)

            # P3.2: Mark 2nd reading Done -> #snTab1Card appears; test 44px button + 1st dismissal (7d cooldown) + 2nd dismissal (permanent stop)
            done2 = pg.locator('.status-btn[data-status="completed"]').nth(1)
            await done2.scroll_into_view_if_needed()
            await done2.click()
            await pg.wait_for_timeout(1200)
            p3 = await pg.evaluate("""() => {
                const card = document.getElementById('snTab1Card');
                const btn = card && card.querySelector('.sn-btn-primary[data-cts-sync]');
                return { visible: !!(card && !card.hidden), btnH: btn ? btn.getBoundingClientRect().height : 0 };
            }""")
            ok(p3['visible'] and p3['btnH'] >= 44, f'{lang} P3.2 Tab 1 inline card visible with >=44px button: {p3}')

            # Dismiss once -> hidden (7-day cooldown); simulate 8 days later -> eligible; dismiss 2nd time -> permanently stopped
            await pg.click('#snTab1Card .sn-btn-quiet')
            await pg.wait_for_timeout(200)
            cd = await pg.evaluate("""() => {
                const after1 = window.ttsSyncNudges.canShow('tab1Inline');
                const d = JSON.parse(localStorage.getItem('tts-nudge-dismiss-v1') || '{}');
                d.tab1Inline.at = Date.now() - 8 * 86400000;
                localStorage.setItem('tts-nudge-dismiss-v1', JSON.stringify(d));
                const after8d = window.ttsSyncNudges.canShow('tab1Inline');
                window.ttsSyncNudges.dismiss('tab1Inline');
                const d2 = JSON.parse(localStorage.getItem('tts-nudge-dismiss-v1') || '{}');
                d2.tab1Inline.at = Date.now() - 30 * 86400000;
                localStorage.setItem('tts-nudge-dismiss-v1', JSON.stringify(d2));
                const after2 = window.ttsSyncNudges.canShow('tab1Inline');
                return { after1, after8d, after2 };
            }""")
            ok(not cd['after1'] and cd['after8d'] and not cd['after2'], f'{lang} P3 cooldown & 2-dismissal stop: {cd}')

            # A5: Return to Start Here -> returning-visitor quiet line visible
            await pg.click('#tab-start')
            await pg.wait_for_timeout(400)
            a5 = await pg.evaluate("() => { const el = document.getElementById('snStartReturn'); return !!(el && !el.hidden); }")
            ok(a5, f'{lang} A5 Start Here returning-visitor quiet line visible')

            # P2: Post-Sync display-name step inside #ctsSyncIn + GA4 tts_community_opt_in hook
            p2 = await pg.evaluate("""() => {
                const tracked = [];
                const orig = window.ttsTrack;
                window.ttsTrack = function (ev, params) { tracked.push([ev, params]); if (orig) orig(ev, params); };
                // Open Sync dialog & simulate signed-in panel visible
                window.ttsSyncOpen();
                window.CTS_SYNC_SIGNED_IN = true;
                const panel = document.getElementById('ctsSyncIn');
                if (panel) panel.hidden = false;
                const out = document.getElementById('ctsSyncOut');
                if (out) out.hidden = true;
                window.ttsSyncNudges.render();
                const box = document.getElementById('snPostSyncBox');
                const visible = !!(box && !box.hidden);
                const inp = document.getElementById('snPostSyncName');
                inp.value = 'María';
                document.getElementById('snPostSyncJoin').click();
                const eng = window.ttsEng.data();
                return { visible, optIn: eng.community_opt_in, name: eng.community_display_name, tracked };
            }""")
            ok(p2['visible'] and p2['optIn'] and p2['name'] == 'María', f'{lang} P2 post-Sync Join works: {p2}')
            ok(any(t[0] == 'tts_community_opt_in' for t in p2['tracked']), f'{lang} P2 GA4 tts_community_opt_in fired: {p2["tracked"]}')
            ok(len(errs) == 0, f'{lang} zero page errors: {errs}')

            # Tab 4 adaptive Community card (staging only): unenrolled -> top of Tab 4; enrolled -> below Badges, above Certificate
            if await pg.evaluate("() => !!document.getElementById('ttsTab4AdaptiveJs')"):
                order_js = "() => { const cards=[...document.querySelectorAll('#engProgress > .eng-card')]; return cards.map(c=>c.id||(c.querySelector('#engBadges')?'badges':(c===cards[0]?'intro':'x'))); }"
                await pg.evaluate("""() => { const e = JSON.parse(localStorage.getItem('tts-engagement-v1') || '{}'); e.community_opt_in = false; e.community_display_name = ''; localStorage.setItem('tts-engagement-v1', JSON.stringify(e)); }""")
                await pg.reload(wait_until='domcontentloaded'); await pg.wait_for_timeout(1500)
                await pg.click('#tab-progress'); await pg.wait_for_timeout(1300)
                o1 = await pg.evaluate(order_js)
                if mf:
                    ok(o1.index('engCommunity') == o1.index('badges') + 1, f'{lang} mobile first: unenrolled Community card below Badges: {o1}')
                else:
                    ok(o1[0] == 'intro' and o1[1] == 'engCommunity', f'{lang} adaptive: unenrolled Community card at top of Tab 4: {o1}')
                await pg.evaluate("() => { localStorage.setItem('sb-ymfiguujvopxzylttafd-auth-token', '{}'); window.CTS_SYNC_SIGNED_IN = true; }")
                await pg.check('#engCommOpt'); await pg.fill('#engCommName', 'Jos\u00e9 Mar\u00eda'); await pg.click('#engCommSave')
                await pg.wait_for_timeout(300)
                o2 = await pg.evaluate(order_js)
                ib, ic, ik = o2.index('badges'), o2.index('engCommunity'), o2.index('engCert')
                ok(ic == ib + 1 and ik == ic + 1, f'{lang} adaptive: enrolled Community card below Badges and above Certificate: {o2}')
                await pg.uncheck('#engCommOpt'); await pg.click('#engCommSave')
                await pg.wait_for_timeout(200)
                o3 = await pg.evaluate(order_js)
                if mf:
                    ok(o3.index('engCommunity') == o3.index('badges') + 1, f'{lang} mobile first: turning sharing off keeps the Community card below Badges: {o3}')
                else:
                    ok(o3[1] == 'engCommunity', f'{lang} adaptive: turning sharing off moves the card back to the top: {o3}')

            # Compact Tab 4 header (staging only): 390x844 at scroll Y = 0, unenrolled, Community card starts high and its Save CTA is on screen
            if await pg.evaluate("() => !!document.getElementById('ttsTab4CompactJs')"):
                ctx2 = await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
                pg2 = await ctx2.new_page()
                await pg2.goto(url, wait_until='domcontentloaded'); await pg2.wait_for_timeout(1200)
                await pg2.click('#tab-progress'); await pg2.wait_for_timeout(1300)
                await pg2.evaluate("() => window.scrollTo(0, 0)"); await pg2.wait_for_timeout(200)
                m = await pg2.evaluate("""() => { const c = document.getElementById('engCommunity'), sv = document.getElementById('engCommSave');
                    const cb = c.getBoundingClientRect(), sb = sv.getBoundingClientRect(); const intro = document.querySelector('#engProgress > .eng-card');
                    return { y: window.scrollY, top: Math.round(cb.top), bottom: Math.round(cb.bottom), saveTop: Math.round(sb.top), saveBottom: Math.round(sb.bottom),
                             topPos: c.classList.contains('sn-comm-top'), slim: intro.classList.contains('sn-slim'), stats: !!document.getElementById('snStatsCard') }; }""")
                print(f'{lang} compact Tab 4 at 390x844 scroll Y={m["y"]}: #engCommunity top {m["top"]}px, bottom {m["bottom"]}px, Save {m["saveTop"]}-{m["saveBottom"]}px')
                if mf:
                    ok(m['y'] == 0 and m['slim'] and m['stats'] and not m['topPos'], f'{lang} compact: slim intro, stats card moved out, Community card below the progress cards: {m}')
                    st = await pg2.evaluate("() => Math.round(document.getElementById('snStatsCard').getBoundingClientRect().top)")
                    ok(st < 844, f'{lang} mobile first: streak stats start above the fold at scroll Y=0 (top {st}px)')
                else:
                    ok(m['y'] == 0 and m['slim'] and m['stats'] and m['topPos'], f'{lang} compact: slim intro, stats card moved out, Community card in top position: {m}')
                    limit = 420 if lang == 'en' else 520
                    ok(m['top'] < limit, f'{lang} compact: #engCommunity starts well above the fold at scroll Y=0 (top {m["top"]}px < {limit}px): {m}')
                    ok(m['saveTop'] > 0 and m['saveBottom'] <= 844, f'{lang} compact: Community Save CTA visible within 844px: {m}')
                await ctx2.close()
                await pg.evaluate("() => localStorage.removeItem('sb-ymfiguujvopxzylttafd-auth-token')")
            await ctx.close()
        await b.close()

def main():
    check_static()
    srv, port = start_server()
    try:
        asyncio.run(run_browser(port))
    finally:
        srv.shutdown()
    print(f'sync_nudges_test: {PASSED}/{PASSED} passed')

if __name__ == '__main__':
    main()
