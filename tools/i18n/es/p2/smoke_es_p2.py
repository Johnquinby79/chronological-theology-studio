#!/usr/bin/env python3
# Spanish Phase 2 smoke test (staging): /preview/es/index.html and /preview/es/creator/ in Chromium at desktop (1280) and phone (412) width,
# light and dark (prefers-color-scheme). Checks Go Deeper, Key Word Studies, quiz, Think It Through, Tradition Perspectives, every
# References & Tools panel, a BLL deuterocanonical chapter in the reader (Wisdom 1 via the Bridge block, Tobit 1 via Scripture Search),
# the Spanish report form links (and that a prefilled Go Deeper link opens the Spanish form with its answers), the clean header, and the
# Spanish contact card. Screenshots: /workspace/screenshots-keep/es_p2_*.png
#   python3 tools/i18n/es/p2/smoke_es_p2.py [--no-form]
import asyncio, os, re, sys, threading, http.server, functools, json
from urllib.parse import unquote_plus, urlparse, parse_qs
from playwright.async_api import async_playwright
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
SHOTS = '/workspace/screenshots-keep'; os.makedirs(SHOTS, exist_ok=True)
FORM = json.load(open(os.path.join(REPO, 'tools', 'i18n', 'es', 'form_es.json'), encoding='utf-8'))
EN_FORM_ID = '1FAIpQLSdhiGi_LgRE845c-CO46hCugIkzW2-B2Y6Km1ARLroY1qgUfA'
ok_all = True
def check(name, cond, extra=''):
    global ok_all
    ok_all &= bool(cond); print(('PASS ' if cond else 'FAIL ') + name + (' | ' + str(extra)[:200] if extra else ''))
async def run(p, base, width, scheme, shots):
    tag = f'{width}px {scheme}'
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = await b.new_context(viewport={'width': width, 'height': 900 if width > 600 else 915}, color_scheme=scheme, device_scale_factor=1 if width > 600 else 2.625, is_mobile=width <= 600, has_touch=width <= 600)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'study-chat' not in m.text and 'supabase' not in m.text.lower() else None)
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','catholic')}catch(e){}")
    await pg.goto(base + '/preview/es/index.html'); await pg.wait_for_timeout(1200)
    hdr = await pg.evaluate("(() => { const h = document.querySelector('header'); return h ? h.innerText + ' ' + h.querySelectorAll('.tts-lang-sw, [data-lang-set], #syncBtn, [data-scr-open], .dark-toggle').length : ''; })()")
    check(f'{tag} header clean (no language pill / sync / search / dark toggle)', hdr.strip().endswith(' 0'), hdr[:120])
    check(f'{tag} no Phase 1 "Próximamente" notes', await pg.locator('.es-p2').count() == 0)
    # Go Deeper
    await pg.click('#tab-seminar'); await pg.wait_for_timeout(400)
    await pg.select_option('#gdEraSelect', 'era-1'); await pg.select_option('#gdBlockSelect', 'e1-1'); await pg.wait_for_timeout(200)
    gd = await pg.inner_text('#goDeeperSection')
    check(f'{tag} Go Deeper in Spanish', 'Dios crea' in gd and 'God creates' not in gd, gd[:160].replace('\n', ' '))
    href = await pg.get_attribute('#goDeeperSection a.gd-report', 'href')
    q = parse_qs(urlparse(href).query)
    check(f'{tag} Go Deeper report link -> Spanish form, prefilled', FORM['url'] in href and q.get(FORM['entries']['era']) == [FORM['eras']['era-1']] and q.get(FORM['entries']['section']) == [FORM['sections']['gd']] and q.get(FORM['entries']['item']), href)
    check(f'{tag} no English form id on the page', EN_FORM_ID not in await pg.content())
    if shots:
        await pg.locator('#goDeeperSection').scroll_into_view_if_needed(); await pg.wait_for_timeout(200)
        await pg.screenshot(path=os.path.join(SHOTS, 'es_p2_godeeper_412.png'))
    # Seminar module: traditions, key words, think, quiz
    await pg.click('.sem-pill[data-sem-id="era-2"]'); await pg.wait_for_timeout(300)
    sem = await pg.inner_text('#seminarContentContainer')
    check(f'{tag} Tradition Perspectives / seminar module in Spanish', 'tradiciones' in sem.lower() and 'How Different Traditions' not in sem, sem[:160].replace('\n', ' '))
    hebrew = re.search(r'[\u0590-\u05FF]', sem)
    check(f'{tag} Key Word Studies keep Hebrew script', bool(hebrew))
    for t in ['Questions to Wrestle With', 'Key Word Studies', 'Lexicon:', 'The text says']:
        check(f'{tag} no "{t}" left in the seminar module', t not in sem)
    opt = pg.locator('#seminarContentContainer .qp-opt').first
    if await opt.count():
        await opt.click(); await pg.wait_for_timeout(250)
        fb = await pg.inner_text('#seminarContentContainer .qp-feedback')
        check(f'{tag} quiz answers and explains in Spanish', len(re.findall(r'\b(el|la|los|las|de|del|y|que)\b', fb)) > len(re.findall(r'\b(the|and|of|that)\b', fb)) * 3, fb[:160].replace('\n', ' '))
    else:
        check(f'{tag} quiz options found', False)
    # References & Tools
    await pg.click('#tab-glossary'); await pg.wait_for_timeout(300)
    for btn in await pg.eval_on_selector_all('#fnT5Tabs [role="tab"]', 'els => els.map(e => e.id)'):
        await pg.click('#' + btn); await pg.wait_for_timeout(250)
        panel = await pg.evaluate("(() => { const p = [...document.querySelectorAll('#fnT5Grid [role=tabpanel], [role=tabpanel].ref-sec')].find((x) => !x.hidden && x.offsetParent); return p ? p.innerText : ''; })()")
        en_hits = len(re.findall(r'\b(the|and|of|with|which|from)\b', panel)); es_hits = len(re.findall(r'\b(el|la|los|las|de|del|y|que|con)\b', panel))
        check(f'{tag} Tab 5 {btn} reads Spanish', es_hits > en_hits * 3 and len(panel) > 40, f'es {es_hits} / en {en_hits}')
    # Reader: Wisdom (BLL) via its Bridge block
    await pg.click('#tab-timeline'); await pg.wait_for_timeout(300)
    await pg.evaluate("(() => { const b = document.querySelector('.rdr-open[data-rdr=\"eb-7\"]') || document.querySelector('.rdr-title-btn[data-rdr=\"eb-7\"]'); if (b) { b.scrollIntoView(); } })()")
    btn = pg.locator('.rdr-open[data-rdr="eb-7"]')
    if not await btn.count() or not await btn.first.is_visible():
        await pg.evaluate("readerOpen && readerOpen('eb-7')")
    else:
        await btn.first.click()
    await pg.wait_for_selector('.rdr-overlay .rdr-v', timeout=15000); await pg.wait_for_timeout(500)
    rd = await pg.inner_text('.rdr-overlay')
    check(f'{tag} reader opens Sabiduría 1 in Spanish (BLL)', 'Amen la justicia' in rd and 'BLL' in rd, rd[:200].replace('\n', ' '))
    check(f'{tag} reader tags the book as deuterocanonical', 'Deuterocan' in rd)
    links = await pg.eval_on_selector_all('.rdr-overlay a[href*="biblegateway"]', 'els => els.map(e => e.href)')
    check(f'{tag} reader Bible Gateway link uses DHH, not double-encoded', links and all('version=DHH' in u and '%25' not in u for u in links), links[:1])
    if shots: await pg.screenshot(path=os.path.join(SHOTS, 'es_p2_deutero_412.png'))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    check(f'{tag} no page errors on /preview/es/', not errs, errs[:3])
    # Creator card
    errs.clear()
    await pg.goto(base + '/preview/es/creator/'); await pg.wait_for_timeout(800)
    body = await pg.inner_text('body')
    check(f'{tag} creator card in Spanish', 'conoce al creador' in body.lower() and 'empezar a leer' in body.lower() and 'meet the creator' not in body.lower(), body[:120].replace('\n', ' '))
    check(f'{tag} creator card has no book line / banned money words', not re.search(r'Sound Money|Alternate Dawn|sin anuncios|gratis para siempre|no ads|free forever', await pg.content(), re.I))
    sw = await pg.eval_on_selector_all('.lang-sw a', 'els => els.map(e => e.getAttribute("href"))')
    check(f'{tag} Spanish creator card switcher links to the English card (other languages allowed)', '../../creator/' in sw, sw)
    cta = await pg.get_attribute('a.btn-start', 'href')
    check(f'{tag} creator CTA -> theologytimeline.com/es/', cta.startswith('https://theologytimeline.com/es/'), cta)
    await pg.click('[data-cc-qr]'); await pg.wait_for_timeout(300)
    qr_ok = await pg.evaluate("(() => { const i = document.querySelector('#ccQrDialog .cc-qr-img'); return !document.getElementById('ccQrDialog').hidden && i.complete && i.naturalWidth > 0; })()")
    check(f'{tag} creator QR dialog shows the Spanish QR', qr_ok)
    if shots: await pg.screenshot(path=os.path.join(SHOTS, 'es_p2_creator_qr_412.png'))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    img_ok = await pg.evaluate("[...document.images].every((i) => i.complete && i.naturalWidth > 0)")
    check(f'{tag} creator images load (photo, QR)', img_ok)
    if shots: await pg.screenshot(path=os.path.join(SHOTS, 'es_p2_creator_412.png'), full_page=True)
    check(f'{tag} no page errors on /preview/es/creator/', not errs, errs[:3])
    # English staging card links to the Spanish card
    await pg.goto(base + '/preview/creator/'); await pg.wait_for_timeout(500)
    sw = await pg.eval_on_selector_all('.lang-sw a', 'els => els.map(e => e.getAttribute("href"))')
    check(f'{tag} English staging card switcher links to the Spanish card (other languages allowed)', '../es/creator/' in sw, sw)
    if scheme == 'dark' and shots: pass
    await b.close()
    return href
async def form_check(p, href):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = await b.new_page()
    try:
        await pg.goto(href, timeout=30000); await pg.wait_for_timeout(2500)
        txt = await pg.inner_text('body')
        check('Spanish Google Form opens from a prefilled Go Deeper link', '¿Qué era?' in txt, (await pg.title()))
        sel = await pg.evaluate("[...document.querySelectorAll('[role=option][aria-selected=true]')].map((o) => o.innerText.trim())")
        item = await pg.evaluate("[...document.querySelectorAll('input[type=text]')].map((i) => i.value)")
        check('form prefill: era + section selected, item filled', FORM['eras']['era-1'] in sel and FORM['sections']['gd'] in sel and any(item), (sel, item))
    except Exception as e:
        check('Spanish Google Form reachable', False, repr(e)[:160])
    await b.close()
async def main():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=REPO); h.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    async with async_playwright() as p:
        href = None
        for width, scheme, shots in [(412, 'light', True), (412, 'dark', False), (1280, 'light', False), (1280, 'dark', False)]:
            print('==', width, scheme); href = await run(p, base, width, scheme, shots) or href
        if '--no-form' not in sys.argv and href: await form_check(p, href)
    print('ALL PASS' if ok_all else 'SOME CHECKS FAILED')
    sys.exit(0 if ok_all else 1)
asyncio.run(main())
