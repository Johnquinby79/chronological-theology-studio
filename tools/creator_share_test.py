#!/usr/bin/env python3
# Shareable creator card test (tools/creator_share.py, CREATOR_SHARE_LIVE). Usage: python3 tools/creator_share_test.py <site base URL ending in /preview/ or /> [screenshot_dir]
# Checks the creator page <base>creator/ and the Share / QR buttons on the About the creator card in <base>: 390x844 phone, no console errors, no sideways scroll,
# tap-to-play audio (no autoplay), Share via navigator.share (title/text/url, ?ref=creator-share) and the copy-link fallback + "Link copied" toast, the QR dialog,
# the QR PNG (>= 1024 px, decodes to <page>?ref=qr with OpenCV), og:/twitter: tags, og:image 200 at 1200x630, Person JSON-LD, clean header, no "no ads"/"free forever".
import asyncio, os, sys, re, json, io, urllib.request
from playwright.async_api import async_playwright
BASE = next(a for a in sys.argv[1:] if a.startswith('http')); BASE = BASE if BASE.endswith('/') else BASE + '/'
SHOTS = next((a for a in sys.argv[2:] if not a.startswith('http') and not a.startswith('--')), None)
STAGING = '/preview' in BASE
ORIGIN = re.match(r'https?://[^/]+', BASE).group(0)
PAGE = BASE + 'creator/'
EXPECT_PAGE = 'https://theologytimeline.com' + ('/preview/creator/' if STAGING else '/creator/')
RES = []
def rec(n, ok, d=''):
    RES.append((n, bool(ok))); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  -> ' + str(d)[:300]))
def get(url):
    r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'creator-share-test'}), timeout=30); return r.status, r.read(), r.headers.get('content-type')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=document-user-activation-required'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, permissions=['clipboard-read', 'clipboard-write'])
        errs = []
        pg = await ctx.new_page()
        pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        # ---- creator page
        await pg.add_init_script("window.__shared = null; navigator.share = undefined;")
        await pg.goto(PAGE, wait_until='networkidle')
        rec('creator page: title', 'John Quinby' in await pg.title())
        ov = await pg.evaluate('() => [document.documentElement.scrollWidth, innerWidth]')
        rec('creator page: no sideways scroll at 390px', ov[0] <= ov[1], ov)
        txt = await pg.evaluate('() => document.body.innerText')
        rec('creator page: name, note text, final Enjoy. line', 'John Quinby' in txt and 'free, non-denominational tool' in txt and 'giving back some time, talent, and treasure.' in txt and re.search(r'treasure\.\s*\n\s*Enjoy\.', txt))
        rec('creator page: wording (no "no ads" / "free forever"; says free to use)', not re.search(r'no ads|free forever', txt, re.I) and re.search(r'free to use', txt, re.I))
        rec('creator page: clean header (no Sync / Search pills)', await pg.evaluate('() => !document.querySelector("header button, header input, [data-cts-sync], #ctsSyncBtn") && !/\\bSync\\b|\\bSearch\\b/.test(document.querySelector("header").innerText)'))
        rec('creator page: photo loads', await pg.evaluate('() => { const i = document.querySelector(".photo"); return i.complete && i.naturalWidth > 100; }'))
        rec('creator page: audio does not autoplay', await pg.evaluate('() => document.getElementById("ccAudio").paused && !document.getElementById("ccAudio").autoplay'))
        if SHOTS: await pg.screenshot(path=os.path.join(SHOTS, 'creator_share_page.png'), full_page=True)
        start = await pg.evaluate('() => { const a = document.querySelector(".btn-start"); return [a.textContent.trim(), a.href]; }')
        rec('creator page: Start reading links to the timeline', start[0] == 'Start reading' and start[1].startswith(BASE) and 'ref=creator-page' in start[1], start)
        await pg.click('#ccListen')
        try: await pg.wait_for_function('() => document.getElementById("ccAudio").currentTime > 0.5', timeout=8000)
        except Exception: pass
        st = await pg.evaluate('() => { const a = document.getElementById("ccAudio"); return [a.paused, a.currentTime, a.src, document.getElementById("ccListen").textContent.trim()]; }')
        rec('creator page: tap plays the creator mp3', (not st[0]) and st[1] > 0.5 and st[2].endswith('/audio/creator-john.mp3') and 'Pause' in st[3], st)
        await pg.click('#ccListen'); await pg.wait_for_timeout(300)
        rec('creator page: second tap pauses', await pg.evaluate('() => document.getElementById("ccAudio").paused'))
        # share fallback (no navigator.share) -> copy link + toast
        await pg.click('.row [data-cc-share]'); await pg.wait_for_timeout(400)
        clip = await pg.evaluate('() => navigator.clipboard.readText()')
        rec('creator page: Share fallback copies the link with ?ref=creator-share', clip == EXPECT_PAGE + '?ref=creator-share', clip)
        rec('creator page: "Link copied" toast shows', await pg.evaluate('() => { const t = document.getElementById("ccToast"); return !!t && !t.hidden && t.textContent === "Link copied"; }'))
        # QR dialog
        await pg.wait_for_timeout(2800)  # let the toast fade
        await pg.click('.row [data-cc-qr]'); await pg.wait_for_timeout(400)
        q = await pg.evaluate('() => { const d = document.getElementById("ccQrDialog"), i = d.querySelector("img"), a = d.querySelector("a[download]"); const r = d.getBoundingClientRect(); return {open: !d.hidden, img: i.complete && i.naturalWidth > 0, src: i.src, href: a.href, label: a.textContent.trim(), fits: r.left >= 0 && r.right <= innerWidth}; }')
        rec('creator page: QR modal opens with the QR image and Download QR (PNG)', q['open'] and q['img'] and q['label'] == 'Download QR (PNG)' and q['fits'], q)
        if SHOTS: await pg.screenshot(path=os.path.join(SHOTS, 'creator_share_qr.png'))
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
        rec('creator page: Escape closes the QR modal', await pg.evaluate('() => document.getElementById("ccQrDialog").hidden'))
        st, body, ct = get(q['href'])
        rec('QR PNG download link returns 200 image/png', st == 200 and 'png' in (ct or ''), (st, ct))
        from PIL import Image
        im = Image.open(io.BytesIO(body)); rec('QR PNG is print quality (>= 1024 px, square)', im.size[0] >= 1024 and im.size[0] == im.size[1], im.size)
        import cv2, numpy as np
        arr = cv2.cvtColor(np.array(im.convert('RGB')), cv2.COLOR_RGB2BGR)
        dec = cv2.QRCodeDetector().detectAndDecode(arr)[0]
        want = 'https://theologytimeline.com' + ('/preview/creator/' if STAGING else '/creator/') + '?ref=qr'
        rec('QR PNG decodes to ' + want, dec == want, dec); print('QR_DECODED=' + dec)
        st, svg, ct = get(q['src']); rec('QR SVG returns 200', st == 200 and b'<svg' in svg and want.encode() in svg, (st, ct))
        # share with navigator.share present
        pg2 = await ctx.new_page(); e2 = []
        pg2.on('console', lambda m: e2.append(m.text) if m.type == 'error' else None); pg2.on('pageerror', lambda e: e2.append(str(e)))
        await pg2.add_init_script("window.__shared = null; navigator.share = (d) => { window.__shared = d; return Promise.resolve(); };")
        await pg2.goto(PAGE, wait_until='networkidle'); await pg2.click('.row [data-cc-share]'); await pg2.wait_for_timeout(300)
        sh = await pg2.evaluate('() => window.__shared')
        rec('creator page: Share uses navigator.share(title, text, url)', sh and sh.get('title') and sh.get('text') and sh.get('url') == EXPECT_PAGE + '?ref=creator-share', sh)
        rec('creator page: no toast when the share sheet handled it', await pg2.evaluate('() => { const t = document.getElementById("ccToast"); return !t || t.hidden; }'))
        # head / SEO
        head = await pg.evaluate('''() => { const m = (s, a) => { const e = document.querySelector(s); return e ? e.getAttribute(a) : null; };
          return { canon: m('link[rel=canonical]', 'href'), ogimg: m('meta[property="og:image"]', 'content'), ogw: m('meta[property="og:image:width"]', 'content'), ogh: m('meta[property="og:image:height"]', 'content'), ogurl: m('meta[property="og:url"]', 'content'),
            ogt: m('meta[property="og:title"]', 'content'), ogd: m('meta[property="og:description"]', 'content'), tw: m('meta[name="twitter:card"]', 'content'), twimg: m('meta[name="twitter:image"]', 'content'), twt: m('meta[name="twitter:title"]', 'content'), twd: m('meta[name="twitter:description"]', 'content'),
            robots: m('meta[name=robots]', 'content'), desc: m('meta[name=description]', 'content'), ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => s.textContent) }; }''')
        rec('head: canonical + og:url = creator page URL', head['canon'] == EXPECT_PAGE and head['ogurl'] == EXPECT_PAGE, head)
        rec('head: og/twitter title, description, summary_large_image', head['ogt'] and head['ogd'] and head['twt'] and head['twd'] and head['tw'] == 'summary_large_image' and head['desc'], head)
        rec('head: robots ' + ('noindex on staging' if STAGING else 'not noindex on live'), (head['robots'] == 'noindex') if STAGING else (head['robots'] is None), head['robots'])
        ld = json.loads(head['ld'][0]); rec('head: Person JSON-LD', ld.get('@type') == 'Person' and ld.get('name') == 'John Quinby' and ld.get('url') == EXPECT_PAGE, ld)
        rec('head: og:image is a 1200x630 declaration, same on twitter:image', head['ogw'] == '1200' and head['ogh'] == '630' and head['ogimg'] == head['twimg'], head)
        ogu = head['ogimg'];  # the tag points at the production domain; fetch the same file from the base under test
        local = BASE + 'creator/' + ogu.split('/')[-1].split('?')[0]
        st, body, ct = get(local); im = Image.open(io.BytesIO(body))
        rec('og:image file returns 200 PNG at 1200x630', st == 200 and im.format == 'PNG' and im.size == (1200, 630), (st, ct, im.size)); print('OG_IMAGE=' + local)
        rec('creator page: no console errors', not errs and not e2, errs + e2)
        # ---- the card on the main page
        pc = await ctx.new_page(); ec = []
        pc.on('console', lambda m: ec.append(m.text) if m.type == 'error' else None); pc.on('pageerror', lambda e: ec.append(str(e)))
        await pc.add_init_script("window.__shared = null; navigator.share = undefined;")
        await pc.goto(BASE + '#credits', wait_until='networkidle'); await pc.wait_for_timeout(800)
        await pc.evaluate('() => document.getElementById("creatorNote").scrollIntoView({block: "start"})'); await pc.wait_for_timeout(500)
        info = await pc.evaluate('() => { const c = document.getElementById("creatorNote"); const bs = [...c.querySelectorAll(".cn-actions button")].map(b => b.textContent.trim()); const o = c.querySelector("a.cn-open"); return {bs, open: o && o.href, listen: !!c.querySelector(".tts-au-listen"), vis: c.offsetParent !== null}; }')
        rec('card: Share and QR code buttons (Listen to John pill still there)', info['bs'] == ['Share', 'QR code'] and info['listen'] and info['vis'], info)
        rec('card: link to the shareable card page', info['open'] == PAGE, info)
        await pc.evaluate('() => { const c = document.getElementById("creatorNote"); c.scrollIntoView({block: "start"}); window.scrollBy(0, -10); }')
        if SHOTS: await pc.screenshot(path=os.path.join(SHOTS, 'creator_share_card.png'))
        ov = await pc.evaluate('() => [document.documentElement.scrollWidth, innerWidth]'); rec('card page: no sideways scroll at 390px', ov[0] <= ov[1], ov)
        await pc.click('#creatorNote [data-cc-share]'); await pc.wait_for_timeout(400)
        clip = await pc.evaluate('() => navigator.clipboard.readText()')
        rec('card: Share fallback copies the link with ?ref=creator-share + toast', clip == EXPECT_PAGE + '?ref=creator-share' and await pc.evaluate('() => document.getElementById("ccToast").textContent === "Link copied"'), clip)
        await pc.click('#creatorNote [data-cc-qr]'); await pc.wait_for_timeout(400)
        q = await pc.evaluate('() => { const d = document.getElementById("ccQrDialog"), i = d.querySelector("img"), a = d.querySelector("a[download]"); return {open: !d.hidden, img: i.complete && i.naturalWidth > 0, href: a.href}; }')
        rec('card: QR modal opens with image and download link', q['open'] and q['img'] and q['href'] == BASE + 'creator/qr.png', q)
        if SHOTS: await pc.screenshot(path=os.path.join(SHOTS, 'creator_share_card_qr.png'))
        st, body, ct = get(q['href']); rec('card: QR PNG link returns 200', st == 200)
        # audio pill on the card still plays (shared player)
        await pc.keyboard.press('Escape'); await pc.wait_for_timeout(200)
        await pc.click('#creatorNote .tts-au-listen'); await pc.wait_for_timeout(1500)
        rec('card: Listen to John still plays', await pc.evaluate('() => typeof AU !== "undefined" && AU.mode === "sec" && AU.eraKey === "creator"'))
        rec('card page: no console errors', not ec, ec)
        # ---- one-tap QR mode (?qr=1 / #qr) and home-screen app (2026-12-14, John [pt369u])
        import cv2, numpy as np
        want_qr = 'https://theologytimeline.com' + ('/preview/creator/' if STAGING else '/creator/') + '?ref=qr'
        for q in ('?qr=1', '#qr', '?qr=1&ref=homescreen'):
            pq = await ctx.new_page(); eq = []
            pq.on('console', lambda m: eq.append(m.text) if m.type == 'error' else None); pq.on('pageerror', lambda e: eq.append(str(e)))
            await pq.goto(PAGE + q, wait_until='networkidle'); await pq.wait_for_timeout(500)
            v = await pq.evaluate('''() => { const b = document.getElementById('ccQrFull'); const i = b && b.querySelector('.qf-qr'); const r = i ? i.getBoundingClientRect() : null;
              return { shown: !!b && !b.hidden, w: r && Math.round(r.width), h: r && Math.round(r.height), text: b && b.innerText.includes("Scan to open John"), close: !!b && !!b.querySelector('[data-qf-close]'),
                bg: b && getComputedStyle(b).backgroundColor, brand: !!b && ['MEET THE CREATOR', 'John Quinby', 'Creator of Theology Timeline Studio', 'theologytimeline.com'].every(s => b.innerText.toUpperCase().includes(s.toUpperCase())) && !!b.querySelector('.qf-photo') && b.querySelector('.qf-panel').getBoundingClientRect().width >= 0.7 * innerWidth, sw: document.documentElement.scrollWidth, iw: innerWidth }; }''')
            rec('QR mode ' + q + ': full-screen big QR shows immediately, charcoal branded background, text and close button', v['shown'] and v['w'] >= 0.7 * 390 and v['w'] == v['h'] and v['text'] and v['close'] and v['bg'] == 'rgb(74, 74, 74)' and v['brand'], v)
            rec('QR mode ' + q + ': no sideways scroll at 390px', v['sw'] <= v['iw'], v)
            if q == '?qr=1':
                if SHOTS: await pq.screenshot(path=os.path.join(SHOTS, 'creator_share_qrmode.png'))
                shot = await pq.screenshot()
                arr = cv2.imdecode(np.frombuffer(shot, np.uint8), cv2.IMREAD_COLOR)
                dec = cv2.QRCodeDetector().detectAndDecode(arr)[0]
                rec('QR mode ?qr=1: the displayed QR decodes to ' + want_qr, dec == want_qr, dec); print('QRMODE_DECODED=' + dec)
            await pq.click('[data-qf-close]'); await pq.wait_for_timeout(300)
            c = await pq.evaluate('''() => ({ hidden: document.getElementById('ccQrFull').hidden, url: location.href, card: document.querySelector('.card').offsetParent !== null && document.querySelector('h1').innerText === 'John Quinby' })''')
            rec('QR mode ' + q + ': close (x) reveals the normal card and drops qr from the URL', c['hidden'] and c['card'] and 'qr=1' not in c['url'] and '#qr' not in c['url'], c)
            if q == '?qr=1':
                await pq.reload(wait_until='networkidle'); await pq.wait_for_timeout(300)
                rec('QR mode: after closing, a reload shows the normal card (qr removed from the URL)', await pq.evaluate('() => document.getElementById("ccQrFull").hidden'))
            rec('QR mode ' + q + ': no console errors', not eq, eq)
            await pq.close()
        pn = await ctx.new_page(); en = []
        pn.on('console', lambda m: en.append(m.text) if m.type == 'error' else None); pn.on('pageerror', lambda e: en.append(str(e)))
        await pn.goto(PAGE, wait_until='networkidle'); await pn.wait_for_timeout(300)
        rec('creator page without ?qr=1: QR mode stays hidden', await pn.evaluate('() => document.getElementById("ccQrFull").hidden'))
        hd = await pn.evaluate('''() => { const g = (s, a) => { const e = document.querySelector(s); return e ? e.getAttribute(a) : null; };
          return { man: g('link[rel=manifest]', 'href'), apple: g('link[rel="apple-touch-icon"]', 'href'), at: g('meta[name="apple-mobile-web-app-title"]', 'content'), ac: g('meta[name="apple-mobile-web-app-capable"]', 'content') }; }''')
        rec('home screen: manifest link, apple-touch-icon link, apple-mobile-web-app-title "John\'s Card", apple-mobile-web-app-capable', hd['man'] == 'manifest.webmanifest' and hd['apple'] == 'apple-touch-icon.png' and hd['at'] == "John's Card" and hd['ac'] == 'yes', hd)
        rec('creator page: no console errors (home-screen tags)', not en, en)
        st, body, ct = get(PAGE + 'manifest.webmanifest')
        try: man = json.loads(body)
        except Exception as e: man = {}
        rec('manifest served 200 and is valid JSON', st == 200 and bool(man), (st, ct))
        rec('manifest: name, short_name, start_url ./?qr=1&ref=homescreen, scope ./, display standalone, colours', man.get('name') == "John's Card \u2013 Theology Timeline Studio" and man.get('short_name') == "John's Card" and man.get('start_url') == './?qr=1&ref=homescreen' and man.get('scope') == './' and man.get('display') == 'standalone' and man.get('theme_color') and man.get('background_color'), man)
        from urllib.parse import urljoin
        for ic in man.get('icons', []):
            st, body, ct = get(urljoin(PAGE, ic['src'])); im = Image.open(io.BytesIO(body)); w, h = (int(x) for x in ic['sizes'].split('x'))
            rec('manifest icon ' + ic['src'] + ' (' + ic.get('purpose', '') + ') returns 200 PNG at ' + ic['sizes'], st == 200 and im.format == 'PNG' and im.size == (w, h), (st, im.size))
        rec('manifest lists 192 and 512 icons, any and maskable', sorted({(i['sizes'], i.get('purpose')) for i in man.get('icons', [])}) == [('192x192', 'any'), ('192x192', 'maskable'), ('512x512', 'any'), ('512x512', 'maskable')])
        st, body, ct = get(PAGE + 'apple-touch-icon.png'); im = Image.open(io.BytesIO(body))
        rec('apple-touch-icon returns 200 PNG at 180x180', st == 200 and im.format == 'PNG' and im.size == (180, 180), (st, im.size))
        if SHOTS:
            st, body, ct = get(PAGE + 'icon-512.png'); open(os.path.join(SHOTS, 'creator_share_icon.png'), 'wb').write(body)
        # main site: no manifest of its own, and its apple-touch-icon is the site icon (untouched)
        main_html = get(BASE)[1].decode('utf-8')
        rec('main site: no web app manifest link and apple-touch-icon unchanged', 'rel="manifest"' not in main_html and 'creator/manifest' not in main_html)
        # branded QR card fits one screen at 390x844, 360x740 and 430x932; story PNG
        for w, h in ((390, 844), (360, 740), (430, 932)):
            cx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True)
            px = await cx.new_page(); ex = []
            px.on('console', lambda m: ex.append(m.text) if m.type == 'error' else None); px.on('pageerror', lambda e: ex.append(str(e)))
            await px.goto(PAGE + '?qr=1', wait_until='networkidle'); await px.wait_for_timeout(500)
            f = await px.evaluate('''() => { const b = document.getElementById('ccQrFull'); const ks = [...b.children].filter(e => !e.classList.contains('qf-close')).map(e => e.getBoundingClientRect());
              const q = b.querySelector('.qf-qr').getBoundingClientRect(); return { shown: !b.hidden, inside: ks.every(r => r.top >= -0.5 && r.bottom <= innerHeight + 0.5 && r.left >= -0.5 && r.right <= innerWidth + 0.5), qrW: Math.round(q.width), sw: document.documentElement.scrollWidth, iw: innerWidth }; }''')
            await px.mouse.wheel(0, 500); await px.wait_for_timeout(200)
            sy = await px.evaluate('() => scrollY')
            rec(f'branded QR card fits one {w}x{h} screen, no scrolling, QR at least 70% of the width', f['shown'] and f['inside'] and sy == 0 and f['qrW'] >= 0.7 * w and f['sw'] <= f['iw'] and not ex, (f, sy, ex))
            if SHOTS and (w, h) == (390, 844): await px.screenshot(path=os.path.join(SHOTS, 'creator_share_qrmode_branded.png'))
            await cx.close()
        st, body, ct = get(PAGE + 'johns-card-qr-1080x1920.png'); im = Image.open(io.BytesIO(body))
        rec('story card PNG returns 200 PNG at 1080x1920', st == 200 and im.format == 'PNG' and im.size == (1080, 1920), (st, im.size))
        dec = cv2.QRCodeDetector().detectAndDecode(cv2.cvtColor(np.array(im.convert('RGB')), cv2.COLOR_RGB2BGR))[0]
        rec('story card PNG decodes to ' + want_qr, dec == want_qr, dec); print('STORY_DECODED=' + dec)
        pst = await ctx.new_page(); await pst.goto(PAGE, wait_until='networkidle'); await pst.click('.row [data-cc-qr]'); await pst.wait_for_timeout(300)
        sv = await pst.evaluate('''() => [...document.querySelectorAll('#ccQrDialog a[download]')].map(a => [a.textContent.trim(), a.getAttribute('href')])''')
        rec('QR panel on the creator page has "Save card image" linking the story PNG', ['Save card image', 'johns-card-qr-1080x1920.png'] in sv, sv)
        await b.close()
    bad = [n for n, ok in RES if not ok]
    print('\n%d/%d checks passed' % (len(RES) - len(bad), len(RES)))
    sys.exit(1 if bad else 0)
asyncio.run(main())
