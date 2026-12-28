# French staging (Week 2 of the 6-week language rollout, 2026-12-28). Gated by FRENCH_LIVE in build_preview.py.
#   build_fr(s, live, p2=True): generates preview/fr/index.html (or fr/index.html when live) from the finished English page
#   with the catalogs in tools/i18n/fr/.
import json, os, re
from urllib.parse import quote, unquote

TOOLS = os.path.dirname(os.path.abspath(__file__))
I18N = os.path.join(TOOLS, 'i18n', 'fr')
ES_I18N = os.path.join(TOOLS, 'i18n', 'es')
SITE_URL = 'https://theologytimeline.com/'
ES_URL = SITE_URL + 'es/'
PT_URL = SITE_URL + 'pt/'
FR_URL = SITE_URL + 'fr/'

HREFLANG_FR = (
    '  <link rel="alternate" hreflang="en" href="' + SITE_URL + '" />\n'
    '  <link rel="alternate" hreflang="es" href="' + ES_URL + '" />\n'
    '  <link rel="alternate" hreflang="pt-BR" href="' + PT_URL + '" />\n'
    '  <link rel="alternate" hreflang="pt" href="' + PT_URL + '" />\n'
    '  <link rel="alternate" hreflang="fr" href="' + FR_URL + '" />\n'
    '  <link rel="alternate" hreflang="x-default" href="' + SITE_URL + '" />\n'
)

def _read(name): return open(os.path.join(I18N, name), encoding='utf-8').read()
def _read_es(name): return open(os.path.join(ES_I18N, name), encoding='utf-8').read()
def _cat(name):
    p = os.path.join(I18N, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []

def _rep(s, old, new, count=1):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('french', n, count, old[:120])
    return s.replace(old, new)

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
        if not e.get('fr'): continue
        hit = 0
        for k in range(1, len(parts), 2):
            for q in ("'", '"'):
                rx = re.compile(r'(?<!\bq: )(?<!\bid: )(?<!\bv: )' + re.escape(q + e['en'] + q))
                val = e['fr'].replace('\\', '\\\\').replace(q, '\\' + q).replace('\n', '\\n')
                parts[k], n = rx.subn(lambda m, v=val: q + v + q, parts[k]); hit += n
        if not hit: missing.append(e['en'][:90])
    if missing:
        print('french: eras.json strings not matched:', len(missing), missing[:5])
    return ''.join(parts)

def fr_runtime(names, extra=None):
    js = _read('fr.js')
    d = json.dumps(dict(_cat('dict.json') or {}, **(extra or {})), ensure_ascii=False).replace('</', '<\\/')
    b = json.dumps(names['bg'], ensure_ascii=False)
    js = _rep(js, '/*FR_DICT*/{}', d); js = _rep(js, '/*FR_BOOKS*/{}', b)
    return js

def add_fr_to_en_es_pt(s_en, s_es, s_pt):
    """Adds Français to the footer language switcher and hreflang links on staging English, Spanish, and Portuguese pages."""
    fr_href = '  <link rel="alternate" hreflang="fr" href="' + FR_URL + '" />\n'
    xdef = '  <link rel="alternate" hreflang="x-default" href="' + SITE_URL + '" />\n'
    if fr_href not in s_en:
        s_en = s_en.replace(xdef, fr_href + xdef, 1)
    s_en = s_en.replace(
        '<a href="pt/" hreflang="pt-BR" lang="pt-BR" data-lang-set="pt">Português</a></span>',
        '<a href="pt/" hreflang="pt-BR" lang="pt-BR" data-lang-set="pt">Português</a> · <a href="fr/" hreflang="fr" lang="fr" data-lang-set="fr">Français</a></span>',
        1
    )
    if s_es:
        if fr_href not in s_es:
            s_es = s_es.replace(xdef, fr_href + xdef, 1)
        s_es = s_es.replace(
            '<a href="../pt/" hreflang="pt-BR" lang="pt-BR" data-lang-set="pt">Português</a></span>',
            '<a href="../pt/" hreflang="pt-BR" lang="pt-BR" data-lang-set="pt">Português</a> · <a href="../fr/" hreflang="fr" lang="fr" data-lang-set="fr">Français</a></span>',
            1
        )
    if s_pt:
        if fr_href not in s_pt:
            s_pt = s_pt.replace(xdef, fr_href + xdef, 1)
        s_pt = s_pt.replace(
            '<span aria-current="true">Português</span></span>',
            '<span aria-current="true">Português</span> · <a href="../fr/" hreflang="fr" lang="fr" data-lang-set="fr">Français</a></span>',
            1
        )
    return s_en, s_es, s_pt

def build_fr(s, live, p2=True):
    if p2: import french_p2
    head, body = s.split('</head>', 1)
    head = _rep(head, '<html lang="en"', '<html lang="fr"')
    T_EN = 'Theology Timeline Studio – Chronological Bible Study'
    T_FR = 'Theology Timeline Studio : Étude biblique chronologique'
    D_EN = 'Free, non-denominational, chronological Bible study from Creation to Revelation. Readers can choose their canon: Protestant, Catholic, Orthodox, Ethiopian.'
    D_FR = 'Étude biblique chronologique, gratuite et non confessionnelle, de la Création à l’Apocalypse. Chaque lecteur choisit son canon : protestant, catholique, orthodoxe ou éthiopien.'
    head = _rep(head, T_EN, T_FR, 0); head = _rep(head, D_EN, D_FR, 0)
    head = _rep(head, '<link rel="canonical" href="' + SITE_URL + '" />', '<link rel="canonical" href="' + FR_URL + '" />')
    head = _rep(head, '<meta property="og:url" content="' + SITE_URL + '" />', '<meta property="og:url" content="' + FR_URL + '" />')
    head = _rep(head, '<meta property="og:locale" content="en_US" />', '<meta property="og:locale" content="fr_FR" />')
    head = _rep(head, '"inLanguage": "en"', '"inLanguage": "fr"', 0)
    css = '<style id="ttsLangCss">\n' + _read_es('lang.css') + '</style>\n'
    head = head + HREFLANG_FR + css + '<style id="ttsFrCss">\n' + _read('fr.css') + '</style>\n'
    s = head + '</head>' + body

    # Shared assets one folder up
    s = _rep(s, 'src="john-quinby-creator.webp"', 'src="../john-quinby-creator.webp"', 0)
    s = _rep(s, 'src="creator/qr.svg"', 'src="../creator/qr.svg"', 0)
    s = _rep(s, 'href="creator/qr.png"', 'href="../creator/qr.png"', 0)
    s = _rep(s, 'href="creator/"', 'href="creator/"', 0)
    s = _rep(s, "fetch(auUrl('audio/manifest.json')", "fetch(auUrl('../audio/manifest.json')")
    s = _rep(s, "fetch('study-ai/qa-bank.json')", "fetch('../study-ai/qa-bank-fr.json')")

    # Scripture: 66 canonical books (LSG 1910) + 14 deuterocanonical books (SBL / frasbl) in fr/scripture/; extra-canonical in ../scripture/
    FR_SCR = "((b) => (b === 'extra-canonical' ? '../scripture/' : 'scripture/') + b + '.json')"
    s = _rep(s, 'fetch(`scripture/${bundle}.json`)', 'fetch(' + FR_SCR + '(bundle))')
    s = _rep(s, "fetch('scripture/' + bundle + '.json')", 'fetch(' + FR_SCR + '(bundle))')

    # Reader book names in French
    a, b = _range(s, 'READER_INDEX')
    idx = json.loads(s[a:b]); names = json.loads(_read('books.json'))
    for slug, v in idx.items():
        assert slug in names['names'], slug
        v[1] = names['names'][slug]
    s = s[:a] + json.dumps(idx, ensure_ascii=False) + s[b:]
    if p2: s, P2_DEUT, P2_NEW = french_p2.deutero(s, lambda t: _range(t, 'READER_INDEX'))
    anchor = re.search(r"    // Books people may ask for that are not in the Studio.s text files", s).group(0)
    s = _rep(s, anchor, '    (function () { const FR = ' + json.dumps(names['aliases'], ensure_ascii=False)
             + '; Object.keys(FR).forEach((k) => { SCR_ALIASES[k] = (SCR_ALIASES[k] || []).concat(FR[k]); }); })();\n' + anchor)

    s = _rep(s, "out.push({ slug, chs: readerRange(a, z), label: `${m[1]} ${a}${z !== a ? '–' + z : ''}` });",
             "out.push({ slug, chs: readerRange(a, z), label: `${(READER_INDEX[slug] || [])[1] || m[1]} ${a}${z !== a ? '–' + z : ''}` });")
    s = _rep(s, "label: `Psalm${b.psalms.length > 1 ? 's' : ''} ${compressNums(b.psalms).join(', ')}` });",
             "label: `Psaume${b.psalms.length > 1 ? 's' : ''} ${compressNums(b.psalms).join(', ')}` });")

    # Bible Gateway: LSG for the 66 canonical books (French names), NRSVUE for deuterocanonical books (English names)
    s = _rep(s, '''    function bgUrl(query, version) {
      const v = version || (DEUTERO_RX.test(query) ? 'NRSVUE' : 'NLT');
      return `https://www.biblegateway.com/passage/?search=${encodeURIComponent(query)}&version=${v}`;
    }''', '''    const FR_BG_BOOKS = ''' + json.dumps(names['bg'], ensure_ascii=False) + ''';
    const FR_BG_KEYS = Object.keys(FR_BG_BOOKS).sort((x, y) => y.length - x.length);
    function frBgQuery(q) {
      return String(q).split(/(;\\s*)/).map((part) => { const k = FR_BG_KEYS.find((x) => part === x || part.startsWith(x + ' ')); return k ? FR_BG_BOOKS[k] + part.slice(k.length) : part; }).join('');
    }
    function bgUrl(query, version) {
      const v0 = version || (DEUTERO_RX.test(query) ? 'NRSVUE' : 'NLT');
      const v = v0 === 'NLT' ? 'LSG' : v0;
      const qOut = v === 'NRSVUE' ? query : frBgQuery(query);
      return `https://www.biblegateway.com/passage/?search=${encodeURIComponent(qOut)}&version=${v}`;
    }''')

    # Plain-text summary for crawlers (noscript)
    a = s.index('<noscript>\n  <article id="static-summary">'); b = s.index('</noscript>', a) + len('</noscript>')
    s = s[:a] + '<noscript>\n' + _read('summary.html') + '</noscript>' + s[b:]

    # Catalogs: static.json, ui.json, eras.json
    for e in sorted(_cat('static.json'), key=lambda e: -len(e['en'])):
        if live and e.get('staging_only'): continue
        if not e.get('fr'): continue
        if ('>' + e['en'] + '</') in s:
            s = s.replace('>' + e['en'] + '</', '>' + e['fr'] + '</')
    for e in _cat('ui.json'):
        s = _rep(s, e['en'], e['fr'], e.get('n', 0))
    eras = _cat('eras.json')
    if eras: s = _apply_data(s, eras, ['ERAS', 'THREADS', 'CANON_THREAD_BOOK'])

    if p2:
        s, n = french_p2.translate_data(s); s, ns = french_p2.static(s, live)
        print('french p2: translated', n, 'data strings,', ns, 'static strings; deuterocanonical books in French:', P2_DEUT)

    # Static Bible Gateway links (reference tables): LSG for canonical, NRSVUE for deuterocanonical
    bg = names['bg']; keys = sorted(bg, key=len, reverse=True)
    def bglink(m):
        q = unquote(m.group(1))
        ver = 'LSG' if m.group(2) == 'NLT' else 'NRSVUE'
        if ver == 'LSG':
            q = ''.join(next((bg[k] + p[len(k):] for k in keys if p == k or p.startswith(k + ' ')), p) for p in re.split(r'(;\s*)', q))
        return 'biblegateway.com/passage/?search=' + quote(q, safe='') + '&amp;version=' + ver
    s = re.sub(r'biblegateway\.com/passage/\?search=([^"&]*)&amp;version=(NLT|NRSVUE)', bglink, s)

    # Footer switcher & runtime script
    s, _nf = re.subn(
        r'(<button type="button" class="cp-link" data-cp-go="cpCredits">[^<]+</button>)(</p></footer>)',
        r'\1 · <span class="tts-lang-sw"><a href="../" hreflang="en" lang="en" data-lang-set="en">English</a> · <a href="../es/" hreflang="es" lang="es" data-lang-set="es">Español</a> · <a href="../pt/" hreflang="pt-BR" lang="pt-BR" data-lang-set="pt">Português</a> · <span aria-current="true">Français</span></span>\2',
        s, count=1
    )
    assert _nf == 1, ('french footer switcher', _nf)
    s = _rep(s, '</body>',
        '<script id="ttsFrJs">\n' + (french_p2.runtime_patch(fr_runtime(names, french_p2.dict_extra())) if p2 else fr_runtime(names)) + '</script>\n<!-- ttsFrenchPage -->\n</body>')
    return s
