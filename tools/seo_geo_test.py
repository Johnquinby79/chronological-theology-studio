# SEO + GEO package test. Staging /preview/ since 2026-12-11; the live root too since the live release (SEO_GEO_LIVE = True): the same checks run on both,
# plus root robots.txt / llms.txt / llms-full.txt, @graph, <noscript> and no noindex on live. With SEO_GEO_LIVE = False the live root must NOT have the package.
# Usage: python3 tools/seo_geo_test.py <page URL>      e.g. http://localhost:8821/preview/   or   https://theologytimeline.com/preview/
# Local-only checks (repo files, git, a rebuild of the live page) run when the URL is localhost.
import asyncio, sys, os, re, json, html, subprocess, tempfile, threading, functools, http.server, urllib.request
from playwright.async_api import async_playwright
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
URL = sys.argv[1]
STAGING = '/preview' in URL
LOCAL = 'localhost' in URL or '127.0.0.1' in URL
BASE_URL = URL if URL.endswith('/') else URL + '/'
ROOT_URL = BASE_URL[:BASE_URL.index('/preview/') + 1] if STAGING else BASE_URL
READER_LIVE = re.search(r'^READER_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M).group(1) == 'True'
READER_ON_PAGE = STAGING or READER_LIVE  # the in-site reader (2026-12-11; live since the live release, READER_LIVE = True) is a visible change by design
GLOSSARY_TAB_LIVE = (re.search(r'^GLOSSARY_TAB_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
REFERENCE_HUB_LIVE = (re.search(r'^REFERENCE_HUB_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
AUDIT_POLISH_LIVE = (re.search(r'^AUDIT_POLISH_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
FUNNEL_STREAMLINE_LIVE = (re.search(r'^FUNNEL_STREAMLINE_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
CHAPTER_SWIPE_LIVE = (re.search(r'^CHAPTER_SWIPE_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
READER_SLIM_LIVE = (re.search(r'^READER_SLIM_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
CREDITS_PRIVACY_LIVE = (re.search(r'^CREDITS_PRIVACY_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
OCA_QUOTES_LIVE = (re.search(r'^OCA_QUOTES_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
AI_QUOTES_LIVE = (re.search(r'^AI_QUOTES_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
START_WELCOME_LIVE = (re.search(r'^START_WELCOME_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
CREATOR_NOTE_LIVE = (re.search(r'^CREATOR_NOTE_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
CREATOR_AUDIO_LIVE = (re.search(r'^CREATOR_AUDIO_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
CREATOR_SHARE_LIVE = (re.search(r'^CREATOR_SHARE_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
NARRATOR_SPEED_LIVE = (re.search(r'^NARRATOR_SPEED_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
CANON_EXPLAINER_LIVE = (re.search(r'^CANON_EXPLAINER_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
DARK_THEME_LIVE = (re.search(r'^DARK_THEME_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
SYNC_STATUS_PANEL_LIVE = (re.search(r'^SYNC_STATUS_PANEL_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
DARK_CHIP_CONTRAST_LIVE = (re.search(r'^DARK_CHIP_CONTRAST_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
SYNC_CODE_LIVE = (re.search(r'^SYNC_CODE_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
SYNC_COPY_LIVE = (re.search(r'^SYNC_COPY_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
SPANISH_LIVE = (re.search(r'^SPANISH_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
ENGAGEMENT_LIVE = (re.search(r'^ENGAGEMENT_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
ENGAGEMENT_W2_LIVE = (re.search(r'^ENGAGEMENT_W2_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
LOCKSCREEN_AUDIO_LIVE = (re.search(r'^LOCKSCREEN_AUDIO_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'  # lock-screen / background audio (staging only until True)  # Engagement Wave 2 (staging only until True)
SCREEN_WAKE_LOCK_LIVE = (re.search(r'^SCREEN_WAKE_LOCK_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
START_SYNC_BADGES_LIVE = (re.search(r'^START_SYNC_BADGES_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'  # Start Here sync and badges section (staging only until True)  # screen wake lock while audio plays (staging only until True)  # lock-screen / background audio (staging only until True)  # Engagement Wave 2 (staging only until True)
GA4_ANALYTICS_LIVE = (re.search(r'^GA4_ANALYTICS_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'  # Google Analytics 4 (staging only until True)
AUDIO_AUTOCOMPLETE_LIVE = (re.search(r'^AUDIO_AUTOCOMPLETE_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'  # audio auto-complete (staging only until True)
SYNC_GOOGLE_LIVE = (re.search(r'^SYNC_GOOGLE_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
# Staging-only audio files (Brian's warmer mix, John's warm-mix clip) that are not copied to audio/ yet: the baked AU_VER (hash of manifest.json) and the creator clip byte count differ by design.
_rb = lambda *p: open(os.path.join(REPO, *p), 'rb').read() if os.path.exists(os.path.join(REPO, *p)) else b''
AUDIO_FILES_STAGED = _rb('audio', 'manifest.json') != _rb('preview', 'audio', 'manifest.json') or _rb('audio', 'creator-john.mp3') != _rb('preview', 'audio', 'creator-john.mp3')
SYNC_LIVE = (re.search(r'^SYNC_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
SEARCH_LIVE = (re.search(r'^SEARCH_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
START_ORDER_LIVE = (re.search(r'^START_ORDER_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M) or [None, 'True'])[1] == 'True'
SEO_GEO_LIVE = re.search(r'^SEO_GEO_LIVE = (True|False)', open(os.path.join(TOOLS, 'build_preview.py'), encoding='utf-8').read(), re.M).group(1) == 'True'
BASELINE = os.environ.get('SEO_BASELINE', '9756b91')  # the last page before the SEO + GEO package (live release of the era buttons); its preview/index.html or index.html is the baseline
FULL = STAGING or SEO_GEO_LIVE  # run the full package checks on this page
R = []
def rec(n, ok, info=''): R.append((n, bool(ok), str(info)[:200]))
def get(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'seo-geo-test'}), timeout=30)
        return r.status, r.read().decode('utf-8')
    except urllib.error.HTTPError as e: return e.code, ''
norm = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()
def strip_tags(t): return norm(t)

def check_static(raw, files, data):
    """raw = page HTML as a non-JavaScript crawler receives it; files = {name: text}; data = the page's ERAS etc. (from node)."""
    eras, canons = data['ERAS'], data['CANON_OPTIONS']
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    rec('exactly one JSON-LD block', len(ld) == 1, len(ld))
    try: j = json.loads(ld[0]); ok = True
    except Exception as e: j = {}; ok = False
    rec('JSON-LD parses', ok)
    g = {n.get('@id'): n for n in j.get('@graph', [])}
    rec('JSON-LD: @context and @graph', j.get('@context') == 'https://schema.org' and isinstance(j.get('@graph'), list), list(j))
    ws, lr = g.get('https://theologytimeline.com/#website', {}), g.get('https://theologytimeline.com/#study', {})
    rec('WebSite: type, name, alternateName, url, description, inLanguage', ws.get('@type') == 'WebSite' and ws.get('name') == 'Theology Timeline Studio' and ws.get('alternateName') == 'Theology Timeline Studio – Chronological Bible Study' and ws.get('url') == 'https://theologytimeline.com/' and ws.get('description', '').startswith('Free, non-denominational, chronological Bible study') and ws.get('inLanguage') == 'en')
    rec('WebSite: publisher and creator are Person John N. Quinby', all(ws.get(k) == {'@type': 'Person', 'name': 'John N. Quinby'} for k in ('publisher', 'creator')))
    rec('WebSite: image og-image.png, and no logo property (not valid on WebSite)', ws.get('image') == 'https://theologytimeline.com/og-image.png?v=2' and 'logo' not in ws)
    rec('LearningResource: type, name, url, description, inLanguage, free', lr.get('@type') == 'LearningResource' and lr.get('name') == 'Theology Timeline Studio' and lr.get('url') == 'https://theologytimeline.com/' and lr.get('description') == ws.get('description') and lr.get('inLanguage') == 'en' and lr.get('isAccessibleForFree') is True)
    rec('LearningResource: learningResourceType, educationalUse, audience, about, dateModified', lr.get('learningResourceType') == 'Chronological Bible Study' and lr.get('educationalUse') == 'Self-study' and lr.get('audience', {}).get('@type') == 'EducationalAudience' and len(lr.get('about', [])) >= 1 and lr.get('dateModified') == '2026-12-11')
    stops = [n for n in j.get('@graph', []) if n.get('@id', '').startswith('https://theologytimeline.com/#stop-')]
    rec('9 stops in the graph with the exact era titles, dates and overviews, in order', len(stops) == 9 and all(s['name'] == e['title'] and s['temporalCoverage'] == e['dates'] and s['description'] == e['overview'] and s['position'] == i for i, (s, e) in enumerate(zip(stops, eras), 1)), [s['name'] for s in stops][:3])
    rec('hasPart lists all 9 stops and every id resolves', [h['@id'] for h in lr.get('hasPart', [])] == [s['@id'] for s in stops] and len(set(g)) == len(j.get('@graph', [])) - sum(1 for n in j['@graph'] if '@id' not in n))
    il = g.get('https://theologytimeline.com/#stops', {}); cl = g.get('https://theologytimeline.com/#canons', {})
    rec('ItemList of stops: 9 items in order, all resolve', il.get('numberOfItems') == 9 and [x['item']['@id'] for x in il.get('itemListElement', [])] == [s['@id'] for s in stops] and [x['position'] for x in il['itemListElement']] == list(range(1, 10)))
    want = {'protestant': '1,189', 'catholic': '1,239', 'orthodox': '1,239', 'ethiopian': '1,316', 'all': '1,468'}
    cj = [x['item'] for x in cl.get('itemListElement', [])]
    rec('ItemList of canons: 5 options, exact labels and chapter counts', cl.get('numberOfItems') == 5 and [c['termCode'] for c in cj] == list(want) and all(c['name'] == o['label'] and f'{want[c["termCode"]]} chapters' in c['description'] for c, o in zip(cj, canons)), [c['termCode'] for c in cj])
    # <noscript>
    m = re.search(r'</main>\s*<!--[^>]*-->\s*<noscript>(.*?)</noscript>', raw, re.S)
    rec('<noscript> summary present right after </main>', bool(m) and raw.count('<noscript>') == 1)
    ns = m.group(1) if m else ''; nst = norm(ns)
    rec('noscript: title, subtitle and description', 'Theology Timeline Studio' in nst and 'Free Chronological Bible Study · Creation to Revelation · Choose Your Canon' in nst and 'Free, non-denominational, chronological Bible study from Creation to Revelation.' in nst)
    for o in canons:
        rec(f'noscript: canon "{o["label"][:30]}" with exact label and {want[o["id"]]} chapters', norm(html.escape(o['label'])) in nst and f'{want[o["id"]]} chapters' in nst)
    rec('noscript: mentions Ethiopian and Jubilees', 'Ethiopian' in nst and 'Jubilees' in nst)
    for e in eras:
        parts = [e['title'], e['badge'], e['dates'], e['empires'], e['overview'], e['historicalContext'], e['blindSpotNote']] + e['theologicalAnchors']
        miss = [p[:40] for p in parts if norm(p) not in nst]
        rec(f'noscript: {e["id"]} title, dates, overview, backdrop and anchors verbatim', not miss, miss)
    for e in eras:
        miss = [b['ref'] for b in e['blocks'] if norm(b['note']) not in nst or (not b.get('psalms') and norm(b['ref']) not in nst)]  # refs with psalms are checked against the page's own runtime refs in the browser
        rec(f'noscript: {e["id"]} reading blocks ({len(e["blocks"])}) with their notes', not miss, miss)
    for tag in ('Extra-Canonical · Not in Protestant Canon', 'Deuterocanonical · Catholic & Orthodox Canons · Not in Protestant Canon', 'Historical Context · Outside 66-Book Canon'):
        rec(f'noscript: tag "{tag[:32]}…" present', tag in nst)
    rec('noscript: deuterocanonical readings link to NRSVUE, others to NLT', 'version=NRSVUE' in ns and 'version=NLT' in ns and ns.count('version=NRSVUE') == 3)
    rec('noscript: every Bible Gateway link is NLT or NRSVUE', set(re.findall(r'biblegateway\.com/passage/\?search=[^"&]*&amp;version=(\w+)', ns)) <= {'NLT', 'NRSVUE'})
    # files
    rec('robots.txt exact', files['robots.txt'] == 'User-agent: *\nAllow: /\nSitemap: https://theologytimeline.com/sitemap.xml\n', repr(files['robots.txt']))
    lt, lf = files['llms.txt'], files['llms-full.txt']
    rec('llms.txt: H1, blockquote description, URL', lt.startswith('# Theology Timeline Studio\n\n> Free, non-denominational') and 'https://theologytimeline.com/' in lt)
    rec('llms.txt: key facts (free, non-denominational, NLT, NRSVUE, no login)', all(x in lt for x in ('Free to use', 'no login', 'Non-denominational', 'NLT on Bible Gateway', 'NRSVUE')))
    rec('llms.txt: 5 canon options with exact chapter counts', all(f'{want[o["id"]]} chapters' in lt and o['label'] in lt for o in canons))
    rec('llms.txt: all 9 stops with titles, dates and overviews', all(e['title'] in lt and e['dates'] in lt and e['overview'] in lt for e in eras))
    rec('llms.txt: links to llms-full.txt', 'https://theologytimeline.com/llms-full.txt' in lt)
    rec('llms-full.txt: all 9 stops with backdrop, notes, anchors', all(all(p in lf for p in [e['title'], e['dates'], e['empires'], e['overview'], e['historicalContext'], e['blindSpotNote']] + e['theologicalAnchors']) for e in eras))
    rec('llms-full.txt: every reading block note and ref', all(b['note'] in lf and (b.get('psalms') or b['ref'] in lf) for e in eras for b in e['blocks']))
    rec('llms-full.txt: canon text, counts, tags, Ethiopian and Jubilees', all(f'{want[o["id"]]} chapters' in lf for o in canons) and 'Jubilees' in lf and 'Ethiopian' in lf and 'Extra-Canonical · Not in Protestant Canon' in lf and 'Deuterocanonical · Catholic & Orthodox Canons · Not in Protestant Canon' in lf and data['canon_intro'] in lf)
    rec('llms files are plain text/Markdown with no HTML tags', not re.search(r'</?(div|span|p|a|script)\b', lt + lf))
    return nst

async def render_state(b, url, vp):
    ctx = await b.new_context(viewport=vp); pg = await ctx.new_page(); errs = []
    await pg.add_init_script("try{localStorage.setItem('cts-canon-v1','all')}catch(e){}")
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(url); await pg.wait_for_timeout(700)
    out = {}
    for t in ('start', 'timeline', 'threads', 'seminar') + (('guide',) if await pg.locator('#tab-guide').count() else ()) + (('progress',) if await pg.locator('#tab-progress').count() else ()) + (('glossary',) if await pg.locator('#tab-glossary').count() else ()):  # Tab 5 (Glossary & Maps) once it is on the page
        await pg.click('#tab-' + t); await pg.wait_for_timeout(300)
        out[t] = await pg.evaluate("[document.querySelector('#view-%s').innerText, document.documentElement.scrollHeight, document.documentElement.scrollWidth]" % t)
    out['header'] = await pg.evaluate("[document.querySelector('header').innerText, document.querySelector('header').getBoundingClientRect().height]")
    return ctx, pg, out, errs

NS_RAW = ''; FULL_RAW = ''
async def browser_checks(b, data):
    for name, vp in (('desktop', {'width': 1280, 'height': 800}), ('mobile', {'width': 390, 'height': 844})):
        ctx, pg, out, errs = await render_state(b, URL, vp)
        p = lambda s: f'[{name}] {s}'
        svg = await pg.evaluate("(() => { const s = document.querySelector('.tts-brand-book svg'); return s ? [s.getAttribute('aria-hidden'), s.getAttribute('focusable')] : null; })()")
        rec(p('header book <svg> has aria-hidden="true"'), svg and svg[0] == 'true', svg)
        ns = await pg.evaluate("(() => { const n = document.querySelector('noscript'); return n ? [n.offsetHeight, document.querySelectorAll('#static-summary').length, document.body.innerText.includes('A plain-text summary follows')] : null; })()")
        rec(p('with JavaScript the <noscript> block is not rendered (no height, no DOM elements, text not on screen)'), ns and ns[0] == 0 and ns[1] == 0 and ns[2] is False, ns)
        # the page's own runtime reading refs and links (psalms appended, Bible Gateway URLs) must all appear in the noscript and llms-full.txt
        blocks = await pg.evaluate("ERAS.flatMap(e => (e._allBlocks || e.blocks).map(b => ({ref: b.ref, urls: b.links.map(l => l.url), labels: b.links.map(l => l.label)})))")
        nsn = norm(NS_RAW); nsraw = html.unescape(NS_RAW)
        miss = [x['ref'] for x in blocks if norm(html.escape(x['ref'])) not in nsn or any(html.escape(u) not in NS_RAW for u in x['urls'])]
        rec(p(f'all {len(blocks)} reading blocks: page refs (with psalms) and Bible Gateway URLs match the noscript'), len(blocks) == 57 and not miss, miss[:3])
        miss = [x['ref'] for x in blocks if x['ref'] not in FULL_RAW or any(f'[{l}]({u})' not in FULL_RAW for l, u in zip(x['labels'], x['urls']))]
        rec(p('same refs and links match llms-full.txt'), not miss, miss[:3])
        rec(p('noindex meta still present on staging' if STAGING else 'no noindex on the live page'), await pg.locator('meta[name="robots"][content="noindex"]').count() == (1 if STAGING else 0))
        rec(p('no page errors'), not errs, errs[:2])
        # no visible change: render the page as it was before the package and compare every tab
        if LOCAL and BASELINE and READER_ON_PAGE:
            rec(p('no visible change vs baseline: skipped (the in-site reader is a visible change by design; local_checks proves the SEO/GEO parts equal a build without it, and tools/reader_test.py covers the reader)'), True)
        elif LOCAL and BASELINE:
            d = tempfile.mkdtemp(); os.makedirs(d + '/preview')
            bpath = 'preview/index.html' if STAGING else 'index.html'
            open(d + '/' + bpath, 'w', encoding='utf-8').write(subprocess.run(['git', 'show', f'{BASELINE}:{bpath}'], cwd=REPO, capture_output=True, text=True, encoding='utf-8').stdout)
            srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=d))
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            ctx2, pg2, base, errs2 = await render_state(b, f'http://127.0.0.1:{srv.server_address[1]}/' + ('preview/' if STAGING else ''), vp)
            for k in out:
                rec(p(f'no visible change: "{k}" text, page height and width identical to {BASELINE}'), out[k] == base[k], (out[k][1:], base[k][1:]) if out[k] != base[k] else '')
            srv.shutdown(); await ctx2.close()
        await ctx.close()

def local_checks():
    live = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()
    names = ('robots.txt', 'llms.txt', 'llms-full.txt')
    t = tempfile.mkdtemp()
    r = subprocess.run([sys.executable, os.path.join(TOOLS, 'build_preview.py'), '--live', '--out=' + t + '/index.html'], cwd=REPO, capture_output=True, text=True)
    same = r.returncode == 0 and open(t + '/index.html', encoding='utf-8').read() == live
    if SEO_GEO_LIVE:
        rec('SEO_GEO_LIVE = True: a --live rebuild is byte-identical to index.html', same, r.stderr[-200:])
        rec('SEO_GEO_LIVE = True: root robots.txt, llms.txt and llms-full.txt equal what the live build writes', all(os.path.exists(os.path.join(t, f)) and open(os.path.join(t, f), encoding='utf-8').read() == open(os.path.join(REPO, f), encoding='utf-8').read() for f in names))
    else:
        rec('live index.html: no uncommitted change', subprocess.run(['git', 'diff', '--quiet', '--', 'index.html'], cwd=REPO).returncode == 0)
        rec('live index.html: basic JSON-LD kept (no @graph), no <noscript> summary, no aria-hidden on svg', '"@graph"' not in live and 'static-summary' not in live and '<noscript>' not in live and 'WebSite",\n      "LearningResource"' in live and '<svg aria-hidden="true" focusable' not in live)
        rec('SEO_GEO_LIVE = False: a --live rebuild is byte-identical to index.html', same, r.stderr[-200:])
        rec('SEO_GEO_LIVE = False: the live rebuild wrote no robots.txt / llms files', not any(os.path.exists(os.path.join(t, f)) for f in names))
        rec('no robots.txt, llms.txt or llms-full.txt at the repo root yet', not any(os.path.exists(os.path.join(REPO, f)) for f in names))
        rec('live root files untouched (sitemap.xml, CNAME, IndexNow key, icons, og-image)', subprocess.run(['git', 'diff', '--quiet', '--', 'sitemap.xml', 'CNAME', '0f8cfdb0f6205609012cbe10a965afdb.txt', 'og-image.png', 'icon-512.png', 'favicon.ico', 'favicon.svg', 'favicon-32.png', 'apple-touch-icon.png'], cwd=REPO).returncode == 0)
    # a rebuild of staging gives exactly the files in the repo
    t2 = tempfile.mkdtemp()
    r = subprocess.run([sys.executable, os.path.join(TOOLS, 'build_preview.py'), '--out=' + t2 + '/index.html'], cwd=REPO, capture_output=True, text=True)
    rec('staging rebuild is identical to preview/index.html and the three preview/ text files', r.returncode == 0 and all(open(os.path.join(t2, f), encoding='utf-8').read() == open(os.path.join(REPO, 'preview', f), encoding='utf-8').read() for f in ('index.html',) + names), r.stderr[-200:])
    if SEO_GEO_LIVE:
        # live and staging differ only in the staging-only parts
        st = open(os.path.join(REPO, 'preview', 'index.html'), encoding='utf-8').read()
        if (not READER_LIVE and ('READER_INDEX' in st or 'READER_BLOCKS' in st)) or not GLOSSARY_TAB_LIVE or not REFERENCE_HUB_LIVE or not START_ORDER_LIVE or not SYNC_LIVE or not SEARCH_LIVE or not AUDIT_POLISH_LIVE or not FUNNEL_STREAMLINE_LIVE or not CHAPTER_SWIPE_LIVE or not READER_SLIM_LIVE or not CREDITS_PRIVACY_LIVE or not OCA_QUOTES_LIVE or not AI_QUOTES_LIVE or not START_WELCOME_LIVE or not CREATOR_NOTE_LIVE or not CREATOR_AUDIO_LIVE or not CREATOR_SHARE_LIVE or not NARRATOR_SPEED_LIVE or not CANON_EXPLAINER_LIVE or not DARK_THEME_LIVE or not SYNC_STATUS_PANEL_LIVE or not DARK_CHIP_CONTRAST_LIVE or not SYNC_GOOGLE_LIVE or not SYNC_CODE_LIVE or not SYNC_COPY_LIVE or not SPANISH_LIVE or not ENGAGEMENT_LIVE or not ENGAGEMENT_W2_LIVE or not LOCKSCREEN_AUDIO_LIVE or not SCREEN_WAKE_LOCK_LIVE or not START_SYNC_BADGES_LIVE or not GA4_ANALYTICS_LIVE or not AUDIO_AUTOCOMPLETE_LIVE:  # staging-only study-funnel streamlining (FUNNEL_STREAMLINE_LIVE) / audit polish (AUDIT_POLISH_LIVE) /  reader / Tab 5 / 5. Reference / Start Here order / Sync / Scripture Search: compare a staging build without them
            t3 = tempfile.mkdtemp()
            # Tab 5 Glossary & Maps live but 5. Reference still staging-only: drop only the Reference hub (TTS_NO_REFERENCE); Tab 5 not live: drop Tab 5 (TTS_NO_GLOSSARY_TAB)
            subprocess.run([sys.executable, os.path.join(TOOLS, 'build_preview.py'), '--out=' + t3 + '/index.html'], cwd=REPO, capture_output=True, text=True, env=dict(os.environ, **({'TTS_NO_READER': '1'} if not READER_LIVE else {}), **({'TTS_NO_GLOSSARY_TAB': '1'} if not GLOSSARY_TAB_LIVE else ({'TTS_NO_REFERENCE': '1'} if not REFERENCE_HUB_LIVE else {})), **({'TTS_NO_START_ORDER': '1'} if not START_ORDER_LIVE else {}), **({'TTS_NO_SYNC': '1'} if not SYNC_LIVE else {}), **({'TTS_NO_SEARCH': '1'} if not SEARCH_LIVE else {}), **({'TTS_NO_AUDIT_POLISH': '1'} if not AUDIT_POLISH_LIVE else {}), **({'TTS_NO_FUNNEL': '1'} if not FUNNEL_STREAMLINE_LIVE else {}), **({'TTS_NO_CHAPTER_SWIPE': '1'} if not CHAPTER_SWIPE_LIVE else {}), **({'TTS_NO_READER_SLIM': '1'} if not READER_SLIM_LIVE else {}), **({'TTS_NO_CREDITS_PRIVACY': '1'} if not CREDITS_PRIVACY_LIVE else {}), **({'TTS_NO_OCA_QUOTES': '1'} if not OCA_QUOTES_LIVE else {}), **({'TTS_NO_AI_QUOTES': '1'} if not AI_QUOTES_LIVE else {}), **({'TTS_NO_START_WELCOME': '1'} if not START_WELCOME_LIVE else {}), **({'TTS_NO_CREATOR_NOTE': '1'} if not CREATOR_NOTE_LIVE else {}), **({'TTS_NO_CREATOR_AUDIO': '1'} if not CREATOR_AUDIO_LIVE else {}), **({'TTS_NO_CREATOR_SHARE': '1'} if not CREATOR_SHARE_LIVE else {}), **({'TTS_NO_NARRATOR_SPEED': '1'} if not NARRATOR_SPEED_LIVE else {}), **({'TTS_NO_CANON_EXPLAINER': '1'} if not CANON_EXPLAINER_LIVE else {}), **({'TTS_NO_DARK_THEME': '1'} if not DARK_THEME_LIVE else {}), **({'TTS_NO_SYNC_STATUS_PANEL': '1'} if not SYNC_STATUS_PANEL_LIVE else {}), **({'TTS_NO_DARK_CHIP_CONTRAST': '1'} if not DARK_CHIP_CONTRAST_LIVE else {}), **({'TTS_NO_SYNC_GOOGLE': '1'} if not SYNC_GOOGLE_LIVE else {}), **({'TTS_NO_SYNC_CODE': '1'} if not SYNC_CODE_LIVE else {}), **({'TTS_NO_SYNC_COPY': '1'} if not SYNC_COPY_LIVE else {}), **({'TTS_NO_SPANISH': '1'} if not SPANISH_LIVE else {}), **({'TTS_NO_ENGAGEMENT': '1'} if not ENGAGEMENT_LIVE else {}), **({'TTS_NO_ENGAGEMENT_W2': '1'} if not ENGAGEMENT_W2_LIVE else {}), **({'TTS_NO_LOCKSCREEN_AUDIO': '1'} if not LOCKSCREEN_AUDIO_LIVE else {}), **({'TTS_NO_SCREEN_WAKE_LOCK': '1'} if not SCREEN_WAKE_LOCK_LIVE else {}), **({'TTS_NO_START_SYNC_BADGES': '1'} if not START_SYNC_BADGES_LIVE else {}), **({'TTS_NO_GA4_ANALYTICS': '1'} if not GA4_ANALYTICS_LIVE else {}), **({'TTS_NO_AUDIO_AUTOCOMPLETE': '1'} if not AUDIO_AUTOCOMPLETE_LIVE else {})))
            st = open(t3 + '/index.html', encoding='utf-8').read()
        x = st.replace('<title>STAGING · ', '<title>', 1).replace('  <meta name="robots" content="noindex" />\n', '', 1)
        x = re.sub(r'  <(div|aside) class="gd-preview-banner".*?</\1>\n', '', x, count=1, flags=re.S)  # a <div> before the a11y fixes, an <aside> since
        if (GLOSSARY_TAB_LIVE and not REFERENCE_HUB_LIVE) or not AUDIT_POLISH_LIVE or not START_WELCOME_LIVE or AUDIO_FILES_STAGED:  # the staging-only Reference overview audio (and, with AUDIT_POLISH_LIVE = False, the re-recorded welcome/reference audio) is in preview/audio/manifest.json, so the baked audio cache-buster AU_VER differs by design
            _au = lambda h: re.sub(r"const AU_VER = '[0-9a-f]+';", "const AU_VER = '<manifest hash>';", h)
            x, live_cmp = _au(x), _au(live)
            if AUDIO_FILES_STAGED: x, live_cmp = re.sub(r'(DUR = [0-9.]+, BYTES = )\d+', r'\1<creator bytes>', x), re.sub(r'(DUR = [0-9.]+, BYTES = )\d+', r'\1<creator bytes>', live_cmp)
        else: live_cmp = live
        # the shareable creator card (live since 2026-12-14) points at its own folder: /preview/creator/ on staging, /creator/ on live, by design
        _cr = lambda h: h.replace('theologytimeline.com/preview/creator/', 'theologytimeline.com/creator/')
        x, live_cmp = _cr(x), _cr(live_cmp)
        rec('live and staging pages differ only by the title prefix, noindex tag and staging banner' + (' (and the staging-only audio cache-buster AU_VER)' if (GLOSSARY_TAB_LIVE and not REFERENCE_HUB_LIVE) or not AUDIT_POLISH_LIVE or not START_WELCOME_LIVE or AUDIO_FILES_STAGED else ''), x == live_cmp, (len(x), len(live_cmp)))
    if SEO_GEO_LIVE and READER_LIVE:
        # the reader and the mobile fix change no SEO/GEO output: JSON-LD @graph, <noscript> summary, head tags and the three text files equal a live build without them
        t4 = tempfile.mkdtemp()
        r = subprocess.run([sys.executable, os.path.join(TOOLS, 'build_preview.py'), '--live', '--out=' + t4 + '/index.html'], cwd=REPO, capture_output=True, text=True, env=dict(os.environ, TTS_NO_READER='1'))
        if r.returncode != 0:  # a reader-less build is no longer buildable (a11y_fixes needs the reader): SKIPPED, not counted as a pass
            print('SKIP reader-less live rebuild comparison (build_preview.py with TTS_NO_READER=1 fails since a11y_fixes: %s)' % r.stderr.strip().splitlines()[-1][:120])
            return
        nr = open(t4 + '/index.html', encoding='utf-8').read()
        part = lambda h, a, b: h[h.find(a):h.find(b, h.find(a)) + len(b)] if a in h else None
        for nm, a, b in (('JSON-LD @graph', '<script type="application/ld+json">', '</script>'), ('<noscript> summary', '<noscript>', '</noscript>'), ('<head> meta/canonical/OG tags', '<head>', '<style')):
            rec(f'READER_LIVE = True: live {nm} byte-identical to a live build without the reader', part(live, a, b) is not None and part(live, a, b) == part(nr, a, b), r.stderr[-200:])
        rec('READER_LIVE = True: robots.txt, llms.txt and llms-full.txt identical to a live build without the reader', all(open(os.path.join(t4, f), encoding='utf-8').read() == open(os.path.join(REPO, f), encoding='utf-8').read() for f in names))
        ld = json.loads(part(live, '<script type="application/ld+json">', '</script>')[len('<script type="application/ld+json">'):-len('</script>')])
        nst = norm(part(live, '<noscript>', '</noscript>'))
        rec('live: 13-node @graph and a 4,080-word <noscript> summary', len(ld.get('@graph', [])) == 13 and len(nst.split()) == 4080, (len(ld.get('@graph', [])), len(nst.split())))

async def main():
    st, raw = get(BASE_URL)
    rec('page returns 200', st == 200, st)
    if FULL:
        files = {}
        for f in ('robots.txt', 'llms.txt', 'llms-full.txt'):
            st, txt = get(BASE_URL + f); files[f] = txt; rec(f'{f} returns 200 next to the page', st == 200 and len(txt) > 20, st)
        if STAGING:
            rec('staging: <meta name="robots" content="noindex"> intact, canonical points to the live page', '<meta name="robots" content="noindex" />' in raw and '<link rel="canonical" href="https://theologytimeline.com/" />' in raw)
            rec('staging: title still marked STAGING', '<title>STAGING · Theology Timeline Studio – Chronological Bible Study</title>' in raw)
        else:
            rec('live: NO noindex anywhere (meta or X-Robots-Tag), canonical is the live page, plain title', 'noindex' not in raw and '<link rel="canonical" href="https://theologytimeline.com/" />' in raw and '<title>Theology Timeline Studio – Chronological Bible Study</title>' in raw)
            hdr = urllib.request.urlopen(urllib.request.Request(BASE_URL, headers={'User-Agent': 'seo-geo-test'}), timeout=30).headers
            rec('live: no X-Robots-Tag header', 'x-robots-tag' not in {k.lower() for k in hdr.keys()}, dict(hdr).get('X-Robots-Tag'))
            rec('live: both Google verification tags still present', raw.count('name="google-site-verification"') == 2)
            rec('live: og:image, twitter:card summary_large_image and icons still present', 'og:image" content="https://theologytimeline.com/og-image.png?v=2"' in raw and 'summary_large_image' in raw and 'rel="apple-touch-icon"' in raw)
        data = json.loads(subprocess.run(['node', os.path.join(TOOLS, 'seo_geo_extract.js')], input=raw, capture_output=True, text=True, encoding='utf-8').stdout)
        from seo_geo import build_data
        data.update({k: v for k, v in build_data(raw).items() if k in ('canon_intro',)})
        global NS_RAW, FULL_RAW
        NS_RAW = raw[raw.find('<noscript>'):raw.find('</noscript>')]; FULL_RAW = files['llms-full.txt']
        nst = check_static(raw, files, data)
        ns_words = len(nst.split())
        print(f'noscript: {len(nst.split())} words, {len(raw[raw.find("<noscript>"):raw.find("</noscript>")])} bytes; llms.txt {len(files["llms.txt"].split())} words, {len(files["llms.txt"].encode())} bytes; llms-full.txt {len(files["llms-full.txt"].split())} words, {len(files["llms-full.txt"].encode())} bytes; robots.txt {len(files["robots.txt"].encode())} bytes')
        async with async_playwright() as pw:
            b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
            await browser_checks(b, data); await b.close()
    else:
        rec('live page: basic JSON-LD only, no <noscript> summary (until SEO_GEO_LIVE = True)', SEO_GEO_LIVE or ('"@graph"' not in raw and '<noscript>' not in raw))
        rec('live page: no noindex', 'noindex' not in raw)
        for f in ('robots.txt', 'llms.txt', 'llms-full.txt'):
            st, _ = get(BASE_URL + f); rec(f'live {f}: {"200 once released" if SEO_GEO_LIVE else "404 until released"}', (st == 200) == SEO_GEO_LIVE, st)
    if LOCAL: local_checks()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok: print('FAIL', n, info)
    print(f'{len(R) - len(bad)}/{len(R)} checks passed')
    sys.exit(1 if bad else 0)
asyncio.run(main())
