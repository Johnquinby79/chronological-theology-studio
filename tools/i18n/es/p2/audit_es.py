#!/usr/bin/env python3
# Spanish Phase 2 audit: opens the Spanish page in Chromium, walks every tab, every Seminar Module (with each tradition), every Go Deeper
# era and reading block (all levels open), and every References & Tools panel, and lists visible text and aria-label / title /
# placeholder values that still read as English. Bible text in the reader, what a reader types, Hebrew/Greek, and items marked
# lang="en" (the 1-2 Enoch texts and the book line marked "en inglés") are skipped.
#   python3 tools/i18n/es/p2/audit_es.py [url]     (default: serves the repo and opens /preview/es/index.html)
import asyncio, json, re, sys, threading, http.server, functools, os, collections
from playwright.async_api import async_playwright
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
EN = set('the and of to is are with for your you this that from what how which it was by as be not or at its their they his her who when where why into about than these those has have will would there each only also'.split())
ES = set('el la los las de del y que en un una por para con es se su sus lo al no tu le les más como pero o sobre entre este esta estos estas cada'.split())
UI_EN = set('close open next previous back show hide more less read here done start search menu share copy listen pause resume loading answer check correct wrong try again all none reset save cancel continue tradition traditions view expand collapse level levels key word words study studies quiz question questions sources source notes note says implies tension'.split())
KEEP = re.compile(r'^(Go Deeper|Theology Timeline Studio|BLL|NTV|DHH|BSB|WEB|KJV|ASV|YLT|NLT|NRSVUE|LXX|Era \d|OpenBible\.info.*|Wikipedia.*|Sefaria.*|Strong.*|Bible Gateway.*|English|John Quinby|Facebook|Google|GitHub.*|Supabase.*)$')
COLLECT = r'''() => {
  const SKIP = 'script, style, textarea, input, .rdr-body, [lang="en"], .tts-lang-sw, noscript';
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) {
    const t = n.nodeValue.replace(/\s+/g, ' ').trim(); if (!t || !/[A-Za-z]{3}/.test(t)) continue;
    const p = n.parentElement; if (!p || p.closest(SKIP)) continue;
    if (p.checkVisibility && !p.checkVisibility()) continue;
    out.push(t);
  }
  document.querySelectorAll('[aria-label],[title],[placeholder],[alt]').forEach((el) => {
    if (el.closest('.rdr-body, [lang="en"], script')) return;
    ['aria-label', 'title', 'placeholder', 'alt'].forEach((a) => { const v = el.getAttribute(a); if (v && /[A-Za-z]{3}/.test(v)) out.push('@' + a + ': ' + v.trim()); });
  });
  return out;
}'''
def english(t):
    raw = t.split(': ', 1)[1] if t.startswith('@') else t
    if KEEP.match(raw.strip()): return False
    if re.search(r'[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]', raw) and len(raw) < 40: return False
    words = re.findall(r"[A-Za-zÀ-ÿ’']+", raw.lower())
    if not words: return False
    en = sum(w in EN for w in words); es = sum(w in ES for w in words)
    if re.search(r'[áéíóúñ¿¡]', raw): es += 1
    if en >= 2 and en > es: return True
    if len(words) <= 4 and es == 0 and all(w in UI_EN for w in words): return True
    return False
async def main(url):
    found = collections.OrderedDict()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 900})
        await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','all')}catch(e){}")
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(url); await pg.wait_for_timeout(1200)
        async def grab(where):
            for t in await pg.evaluate(COLLECT):
                if english(t): found.setdefault(t, where)
        for tab in ['start', 'timeline', 'threads', 'seminar', 'guide', 'glossary']:
            await pg.click('#tab-' + tab); await pg.wait_for_timeout(400); await grab('tab ' + tab)
        await pg.click('#tab-seminar'); await pg.wait_for_timeout(300)
        for sid in await pg.eval_on_selector_all('.sem-pill', 'els => els.map(e => e.dataset.semId)'):
            await pg.click(f'.sem-pill[data-sem-id="{sid}"]'); await pg.wait_for_timeout(250)
            trads = await pg.locator('#seminarContentContainer [data-trad-idx], #seminarContentContainer .trad-btn').count()
            for i in range(trads):
                await pg.locator('#seminarContentContainer [data-trad-idx], #seminarContentContainer .trad-btn').nth(i).click(); await pg.wait_for_timeout(120)
                await grab('seminar ' + sid)
            await grab('seminar ' + sid)
            if await pg.locator('#seminarContentContainer .qp-opt').count():
                await pg.locator('#seminarContentContainer .qp-opt').first.click(); await pg.wait_for_timeout(200); await grab('quiz ' + sid)
        for era in await pg.eval_on_selector_all('#gdEraSelect option', 'els => els.map(e => e.value)'):
            await pg.select_option('#gdEraSelect', era); await pg.wait_for_timeout(200)
            for blk in await pg.eval_on_selector_all('#gdBlockSelect option', 'els => els.map(e => e.value)'):
                await pg.select_option('#gdBlockSelect', blk); await pg.wait_for_timeout(120)
                if await pg.locator('#gdExpandAll').count(): await pg.click('#gdExpandAll'); await pg.wait_for_timeout(120)
                await grab('go deeper ' + blk)
        await pg.click('#tab-glossary'); await pg.wait_for_timeout(300)
        for btn in await pg.eval_on_selector_all('#fnT5Tabs [role="tab"]', 'els => els.map(e => e.id)'):
            await pg.click('#' + btn); await pg.wait_for_timeout(300); await grab('tab5 ' + btn)
        await b.close()
    print('page errors:', errs[:5])
    print('possible English strings:', len(found))
    for t, w in found.items(): print(f'  [{w}] {t[:220]}')
    return found
if __name__ == '__main__':
    url = sys.argv[1] if len(sys.argv) > 1 else None
    if not url:
        h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=REPO)
        h.log_message = lambda *a: None
        srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
        url = 'http://127.0.0.1:%d/preview/es/index.html' % srv.server_address[1]
    asyncio.run(main(url))
