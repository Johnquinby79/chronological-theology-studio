# Spanish Phase 1 (staging): John approved 2026-12-16 1:17 PM CST ([pt446u]). Gated by SPANISH_LIVE in build_preview.py.
#   english_additions(s, live): additions to the English page while Spanish is in the build: the first-visit Spanish banner
#       (browser language starts with "es"; never redirects; dismissal remembered in localStorage), the "English · Español"
#       switcher in the footer and inside the Sync pop-up (never in the header), and hreflang links.
#   build_es(s, live): the Spanish page (preview/es/index.html, or es/index.html on a live release), generated from the finished
#       English page with the catalogs in tools/i18n/es/ (static.json: page blocks; ui.json: script strings; eras.json: Timeline
#       and Themes data). Every English string in a catalog must still be found in the page, so an English edit that is not
#       mirrored in Spanish stops the build instead of leaving a stale translation.
# Phase 1 leaves the Go Deeper guides, Key Word Studies, quizzes, Think prompts, Tradition Perspectives and References in English,
# each with a short Spanish note. Audio is hidden on the Spanish page until Phase 3.
import json, os, re
from urllib.parse import quote, unquote
TOOLS = os.path.dirname(os.path.abspath(__file__))
I18N = os.path.join(TOOLS, 'i18n', 'es')
SITE_URL = 'https://theologytimeline.com/'
ES_URL = SITE_URL + 'es/'
HREFLANG = ('  <link rel="alternate" hreflang="en" href="' + SITE_URL + '" />\n'
            '  <link rel="alternate" hreflang="es" href="' + ES_URL + '" />\n'
            '  <link rel="alternate" hreflang="x-default" href="' + SITE_URL + '" />\n')
FOOT_EN = '<button type="button" class="cp-link" data-cp-go="cpCredits">Credits &amp; Privacy</button></p></footer>'
FOOT_ES = '<button type="button" class="cp-link" data-cp-go="cpCredits">Créditos y privacidad</button></p></footer>'

def _read(name): return open(os.path.join(I18N, name), encoding='utf-8').read()
def _cat(name):
    p = os.path.join(I18N, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []

def _rep(s, old, new, count=1):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('spanish', n, count, old[:120])
    return s.replace(old, new)

def _lang_tags():
    return ('<style id="ttsLangCss">\n' + _read('lang.css') + '</style>\n',
            '<script id="ttsLangJs">\n' + _read('lang.js') + '</script>\n')

def english_additions(s, live):
    assert 'ttsLangJs' not in s
    css, js = _lang_tags()
    s = _rep(s, '</head>', HREFLANG + css + '</head>')
    s = _rep(s, FOOT_EN, FOOT_EN.replace('</p></footer>', ' · <span class="tts-lang-sw"><span aria-current="true">English</span> · <a href="es/" hreflang="es" lang="es" data-lang-set="es">Español</a></span></p></footer>'))
    s = _rep(s, '</body>', js + '</body>')
    return s

def _range(s, name):
    m = re.search(r'(?:const|var|let)\s+' + name + r'\s*=\s*', s)
    assert m, name
    i = m.end(); op = s[i]; cl = {'[': ']', '{': '}'}[op]; d = 0; q = None; j = i
    while j < len(s):
        c = s[j]
        if q:
            if c == '\\': j += 2; continue
            if c == q: q = None
        elif c in '\'"\x60': q = c
        elif c == op: d += 1
        elif c == cl:
            d -= 1
            if d == 0: return i, j + 1
        j += 1
    raise AssertionError(name)

def _apply_data(s, entries, names):
    spans = sorted(_range(s, n) for n in names)
    parts, last = [], 0
    for a, b in spans: parts += [s[last:a], s[a:b]]; last = b
    parts.append(s[last:])
    missing = []
    for e in entries:
        hit = 0
        for k in range(1, len(parts), 2):
            for q in ("'", '"'):
                # never the reader's query (q), ids or version keys: the reader and links still parse English
                rx = re.compile(r'(?<!q: )(?<!id: )(?<!v: )' + re.escape(q + e['en'] + q))
                parts[k], n = rx.subn(lambda m: q + e['es'] + q, parts[k]); hit += n
        if not hit: missing.append(e['en'][:90])
    assert not missing, ('eras.json strings not found', len(missing), missing[:5])
    return ''.join(parts)

def es_runtime(names, extra=None):
    """es.js with its dictionary (dict.json) and the English-to-Spanish book names (books.json "bg") filled in."""
    js = _read('es.js')
    d = json.dumps(dict(_cat('dict.json') or {}, **(extra or {})), ensure_ascii=False).replace('</', '<\\/')  # Phase 2: dict_p2.json over dict.json
    b = json.dumps(names['bg'], ensure_ascii=False)
    js = _rep(js, '/*ES_DICT*/{}', d); js = _rep(js, '/*ES_BOOKS*/{}', b)
    return js

def build_es(s, live, p2=False):
    # p2: Spanish Phase 2 (tools/spanish_p2.py; SPANISH_P2_LIVE in build_preview.py)
    if p2: import spanish_p2
    head, body = s.split('</head>', 1)
    # ---- head: language, title, description, canonical, social tags, hreflang
    head = _rep(head, '<html lang="en"', '<html lang="es"')
    T_EN, T_ES = 'Theology Timeline Studio – Chronological Bible Study', 'Theology Timeline Studio – Estudio bíblico cronológico'
    D_EN = 'Free, non-denominational, chronological Bible study from Creation to Revelation. Readers can choose their canon: Protestant, Catholic, Orthodox, Ethiopian.'
    D_ES = 'Estudio bíblico cronológico, gratuito y no denominacional, de la Creación al Apocalipsis. Cada lector elige su canon: protestante, católico, ortodoxo o etíope.'
    head = _rep(head, T_EN, T_ES, 0); head = _rep(head, D_EN, D_ES, 0)
    head = _rep(head, '<link rel="canonical" href="' + SITE_URL + '" />', '<link rel="canonical" href="' + ES_URL + '" />')
    head = _rep(head, '<meta property="og:url" content="' + SITE_URL + '" />', '<meta property="og:url" content="' + ES_URL + '" />')
    head = _rep(head, '<meta property="og:locale" content="en_US" />', '<meta property="og:locale" content="es_LA" />')
    head = _rep(head, '"inLanguage": "en"', '"inLanguage": "es"', 0)
    css, js = _lang_tags()
    head = head + HREFLANG + css + '<style id="ttsEsCss">\n' + _read('es.css') + '</style>\n'
    s = head + '</head>' + body
    # ---- assets shared with the English page (one folder up)
    s = _rep(s, 'src="john-quinby-creator.webp"', 'src="../john-quinby-creator.webp"', 0)
    s = _rep(s, 'src="creator/qr.svg"', 'src="../creator/qr.svg"', 0)
    s = _rep(s, 'href="creator/qr.png"', 'href="../creator/qr.png"', 0)
    s = _rep(s, 'href="creator/"', 'href="../creator/"', 0)
    s = _rep(s, "fetch(auUrl('audio/manifest.json')", "fetch(auUrl('../audio/manifest.json')")
    s = _rep(s, "fetch('study-ai/qa-bank.json')", "fetch('../study-ai/qa-bank-es.json')")
    # Scripture: the 66 books in Spanish (BLL) from es/scripture/; deuterocanonical and extra-canonical books stay the English bundles.
    ES_SCR = "((b) => (b === 'deuterocanon' || b === 'extra-canonical' ? '../scripture/' : 'scripture/') + b + '.json')"
    if p2: ES_SCR = "((b) => (b === 'extra-canonical' ? '../scripture/' : 'scripture/') + b + '.json')"  # Phase 2: deuterocanonical books in Spanish (BLL)
    s = _rep(s, 'fetch(\x60scripture/${bundle}.json\x60)', 'fetch(' + ES_SCR + '(bundle))')
    s = _rep(s, "fetch('scripture/' + bundle + '.json')", 'fetch(' + ES_SCR + '(bundle))')
    # Reader book names in Spanish (search accepts Spanish and English names)
    a, b = _range(s, 'READER_INDEX')
    idx = json.loads(s[a:b]); names = json.loads(_read('books.json'))
    for slug, v in idx.items():
        assert slug in names['names'], slug
        v[1] = names['names'][slug]
    s = s[:a] + json.dumps(idx, ensure_ascii=False) + s[b:]
    if p2: s, P2_DEUT, P2_NEW = spanish_p2.deutero(s, lambda t: _range(t, 'READER_INDEX'))
    anchor = re.search(r"    // Books people may ask for that are not in the Studio.s text files", s).group(0)
    s = _rep(s, anchor, '    (function () { const ES = ' + json.dumps(names['aliases'], ensure_ascii=False)
             + '; Object.keys(ES).forEach((k) => { SCR_ALIASES[k] = (SCR_ALIASES[k] || []).concat(ES[k]); }); })();\n' + anchor)
    # Reader passage labels use the Spanish book name; Psalms label
    s = _rep(s, "out.push({ slug, chs: readerRange(a, z), label: \x60${m[1]} ${a}${z !== a ? '–' + z : ''}\x60 });",
             "out.push({ slug, chs: readerRange(a, z), label: \x60${(READER_INDEX[slug] || [])[1] || m[1]} ${a}${z !== a ? '–' + z : ''}\x60 });")
    s = _rep(s, "label: \x60Psalm${b.psalms.length > 1 ? 's' : ''} ${compressNums(b.psalms).join(', ')}\x60 });",
             "label: \x60Salmo${b.psalms.length > 1 ? 's' : ''} ${compressNums(b.psalms).join(', ')}\x60 });")
    # Bible Gateway: NTV for the 66 books, DHH for deuterocanonical books, Spanish book names in the query
    s = _rep(s, '''    function bgUrl(query, version) {
      const v = version || (DEUTERO_RX.test(query) ? 'NRSVUE' : 'NLT');
      return \x60https://www.biblegateway.com/passage/?search=${encodeURIComponent(query)}&version=${v}\x60;
    }''', '''    const ES_BG_BOOKS = ''' + json.dumps(names['bg'], ensure_ascii=False) + ''';
    const ES_BG_KEYS = Object.keys(ES_BG_BOOKS).sort((x, y) => y.length - x.length);
    function esBgQuery(q) {
      return String(q).split(/(;\\s*)/).map((part) => { const k = ES_BG_KEYS.find((x) => part === x || part.startsWith(x + ' ')); return k ? ES_BG_BOOKS[k] + part.slice(k.length) : part; }).join('');
    }
    function bgUrl(query, version) {
      const v0 = version || (DEUTERO_RX.test(query) ? 'NRSVUE' : 'NLT');
      const v = v0 === 'NRSVUE' ? 'DHH' : v0 === 'NLT' ? 'NTV' : v0;
      return \x60https://www.biblegateway.com/passage/?search=${encodeURIComponent(esBgQuery(query))}&version=${v}\x60;
    }''')
    # Plain-text summary for crawlers (noscript): a short Spanish summary
    a = s.index('<noscript>\n  <article id="static-summary">'); b = s.index('</noscript>', a) + len('</noscript>')
    s = s[:a] + '<noscript>\n' + _read('summary.html') + '</noscript>' + s[b:]
    # ---- catalogs
    for e in sorted(_cat('static.json'), key=lambda e: -len(e['en'])):  # longest first: a short label can sit inside a longer block
        if live and e.get('staging_only'): continue  # the staging notice is not on the live page
        s = _rep(s, '>' + e['en'] + '</', '>' + e['es'] + '</', 0)
    for e in _cat('ui.json'):
        s = _rep(s, e['en'], e['es'], e.get('n', 0))
    eras = _cat('eras.json')
    if eras: s = _apply_data(s, eras, ['ERAS', 'THREADS', 'CANON_THREAD_BOOK'])
    if p2:
        s, n = spanish_p2.translate_data(s); s, ns = spanish_p2.static(s, live)
        print('spanish p2: translated', n, 'data strings,', ns, 'static strings; deuterocanonical books in Spanish:', P2_DEUT)
    # Static Bible Gateway links (reference tables): NTV / DHH with Spanish book names
    bg = names['bg']; keys = sorted(bg, key=len, reverse=True)
    def bglink(m):
        q = unquote(m.group(1))  # decode fully (%3A too) so quote() below does not double-encode
        q = ''.join(next((bg[k] + p[len(k):] for k in keys if p == k or p.startswith(k + ' ')), p) for p in re.split(r'(;\s*)', q))
        return 'biblegateway.com/passage/?search=' + quote(q, safe='') + '&amp;version=' + {'NLT': 'NTV', 'NRSVUE': 'DHH'}[m.group(2)]
    s = re.sub(r'biblegateway\.com/passage/\?search=([^"&]*)&amp;version=(NLT|NRSVUE)', bglink, s)
    # ---- Phase 2 notes (sections that stay in English for now)
    for e in ([] if p2 else _cat('phase2.json')):
        note = '<p class="es-p2" lang="es"><strong>' + e.get('title', 'Próximamente en español.') + '</strong> ' + e['note'] + '</p>'
        s = _rep(s, e['at'], note + e['at'] if e.get('before', True) else e['at'] + note)
    # ---- footer switcher, scripts
    foot = FOOT_ES if FOOT_ES in s else FOOT_EN
    s = _rep(s, foot, foot.replace('</p></footer>', ' · <span class="tts-lang-sw"><a href="../" hreflang="en" lang="en" data-lang-set="en">English</a> · <span aria-current="true">Español</span></span></p></footer>'))
    if p2:
        s, nf = spanish_p2.form(s); s = spanish_p2.creator(s, live)
        print('spanish p2: Spanish form links', nf)
    s = _rep(s, '</body>', js + '<script id="ttsEsJs">\n' + (spanish_p2.runtime_patch(es_runtime(names, spanish_p2.dict_extra())) if p2 else es_runtime(names)) + '</script>\n<!-- ttsSpanishPage -->\n</body>')
    return s
