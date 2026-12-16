# Spanish Phase 2 (staging): John approved 2026-12-16 ([pt454u] "yes, phase 2 with the form and card"). Gated by SPANISH_P2_LIVE in
# tools/build_preview.py; called by tools/spanish.py build_es(..., p2=True). On top of Phase 1 it:
#   1. translates the study content Phase 1 left in English (Go Deeper guides, Key Word Studies, quizzes, Think It Through,
#      Tradition Perspectives / Seminar Modules, References & Tools data) from tools/i18n/es/p2/strings.json, by data name and key
#      (tools/i18n/es/p2/spec.py). Ids, references, Hebrew/Greek forms and urls are never touched. Every string the page has must
#      have a translation, so an English edit that is not mirrored in Spanish stops the build;
#   2. opens the deuterocanonical books of the Catholic and Orthodox canons in Spanish (BLL, preview/es/scripture/deuterocanon.json,
#      tools/i18n/es/scripture_es_deutero.py) in the reader and the Scripture Search; 1-2 Enoch stay the English public-domain texts;
#   3. points every "Report a possible error" link to the Spanish Google Form (tools/i18n/es/form_es.json: url, entry ids, the
#      Spanish dropdown answers for era and section prefills);
#   4. links the Meet the Creator card to the Spanish contact card (/es/creator/, tools/i18n/es/creator_es.py);
#   5. adds runtime strings (tools/i18n/es/dict_p2.json, merged over dict.json) and static page strings (static_p2.json).
import json, os, re, sys
TOOLS = os.path.dirname(os.path.abspath(__file__))
I18N = os.path.join(TOOLS, 'i18n', 'es')
sys.path.insert(0, os.path.join(I18N, 'p2'))
from spec import SPEC, literals, encode
EN_FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSdhiGi_LgRE845c-CO46hCugIkzW2-B2Y6Km1ARLroY1qgUfA/viewform'
def _j(name):
    p = os.path.join(I18N, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None
def _rep(s, old, new, count=1):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('spanish_p2', n, count, old[:120])
    return s.replace(old, new)
def catalog():
    """Drafts (p2/strings.json), then Phase 1's reviewed runtime wording for the same English (dict.json, so a label reads the same
    everywhere), then hand corrections (p2/fixes.json), each winning over the one before."""
    cat = _j(os.path.join('p2', 'strings.json')) or {}
    d1 = _j('dict.json') or {}
    cat.update({k: v for k, v in d1.items() if k in cat})
    cat.update(_j(os.path.join('p2', 'fixes.json')) or {})
    return cat
def translate_data(s):
    cat = catalog(); edits, missing = [], []
    for name in SPEC:
        for i, j, q, en in literals(s, name):
            es = cat.get(en)
            if es is None: missing.append((name, en[:80]))
            else: edits.append((i, j, q + encode(es, q) + q))
    if os.environ.get('TTS_P2_DRAFT'): print('spanish p2: DRAFT build,', len(missing), 'strings left in English'); missing = []
    assert not missing, ('spanish_p2: strings without a translation (run tools/i18n/es/p2/translate_p2.py)', len(missing), missing[:5])
    for i, j, new in sorted(edits, reverse=True): s = s[:i] + new + s[j:]
    # The word studies' gloss is the NLT's English word on the English page; on the Spanish page it is a Spanish gloss, not NTV wording.
    for a, b in (('NLT: $' + '{w.nlt}</span>', 'En español: $' + '{w.nlt}</span>'), ('NLT: $' + '{gdEsc(w.nlt)}</span>', 'En español: $' + '{gdEsc(w.nlt)}</span>'),
                 ("text: 'NLT: ' + w.nlt + '. '", "text: 'En español: ' + w.nlt + '. '"), ('<span class="nc-ws-gloss">NLT: \' + esc(w.nlt)', '<span class="nc-ws-gloss">En español: \' + esc(w.nlt)')):
        s = _rep(s, a, b, 0)
    return s, len(edits)
DEUTERO_ALIASES = {
    'tobit': ['tob', 'tobit', 'tobías', 'tobias'], 'judith': ['jdt', 'judit', 'judith'],
    'esther-greek': ['ester griego', 'ester (griego)', 'est gr', 'greek esther', 'esther (greek)', 'additions to esther', 'adiciones a ester'],
    'sirach': ['sir', 'sirach', 'sirácida', 'siracida', 'eclesiástico', 'eclesiastico', 'eclo', 'ecclesiasticus', 'ben sira'],
    'baruch': ['bar', 'baruc', 'baruch'], 'daniel-greek': ['daniel griego', 'daniel (griego)', 'dn gr', 'greek daniel'],
    '1-esdras': ['1 esd', '1 esdras'], 'prayer-of-manasseh': ['oración de manasés', 'oracion de manases', 'prayer of manasseh', 'man'],
    'psalm-151': ['salmo 151', 'sal 151', 'psalm 151', 'ps 151'], '3-maccabees': ['3 mac', '3 macc', '3 macabeos', '3 maccabees'],
    '4-maccabees': ['4 mac', '4 macc', '4 macabeos', '4 maccabees'],
}
def deutero(s, read_index):
    """Adds the Spanish deuterocanonical books (BLL) to READER_INDEX (search + reader), the canon codes and the search aliases."""
    REPO = os.path.dirname(TOOLS)
    d = json.load(open(os.path.join(REPO, 'preview', 'es', 'scripture', 'deuterocanon.json'), encoding='utf-8'))
    a, b = read_index(s); idx = json.loads(s[a:b]); new = []
    for slug, bk in d['books'].items():
        n = len(bk['chapters'])
        if slug in idx: assert idx[slug][0] == 'deuterocanon' and idx[slug][2] == n, (slug, idx[slug], n); idx[slug][1] = bk['book']
        else: idx[slug] = ['deuterocanon', bk['book'], n]; new.append(slug)
    s = s[:a] + json.dumps(idx, ensure_ascii=False) + s[b:]
    old = "const SCR_CANON_CODE = { '1-maccabees': '1mac', '2-maccabees': '2mac', 'wisdom-of-solomon': 'wis', '1-enoch': '1en', '2-enoch': '2en' };"
    codes = {slug: bk['canon'] for slug, bk in d['books'].items()}; codes.update({'1-enoch': '1en', '2-enoch': '2en'})
    s = _rep(s, old, 'const SCR_CANON_CODE = ' + json.dumps(codes) + ';')
    anchor = re.search(r"    // Books people may ask for that are not in the Studio.s text files", s).group(0)
    s = _rep(s, anchor, '    (function () { const ES = ' + json.dumps(DEUTERO_ALIASES, ensure_ascii=False)
             + '; Object.keys(ES).forEach((k) => { SCR_ALIASES[k] = (SCR_ALIASES[k] || []).concat(ES[k]); }); })();\n' + anchor)
    return s, len(d['books']), new
def form(s):
    f = _j('form_es.json'); e = f['entries']
    s = _rep(s, "    const REPORT_FORM = '" + EN_FORM + "';", "    const REPORT_FORM = '" + f['url'] + "';  // Spanish form (tools/i18n/es/form_es.json)")
    for k, eng in (('era', 'REPORT_ENTRY_ERA'), ('section', 'REPORT_ENTRY_SECTION'), ('item', 'REPORT_ENTRY_ITEM')):
        s, n = re.subn(r"const " + eng + r" = 'entry\.\d+';", "const " + eng + " = '" + e[k] + "';", s); assert n == 1, eng
    a = s.index('    const REPORT_SECTIONS = {'); b = s.index('};', a) + 2
    s = s[:a] + '    const REPORT_SECTIONS = ' + json.dumps(f['sections'], ensure_ascii=False) + ';' + s[b:]
    old = "    function gdReportEraOption(eraId) {\n      const e = ERAS.find((x) => x.id === eraId);\n      return e ? e.title : '';\n    }"
    s = _rep(s, old, "    const REPORT_ERAS_ES = " + json.dumps(f['eras'], ensure_ascii=False) + ";\n    function gdReportEraOption(eraId) { return REPORT_ERAS_ES[eraId] || ''; }")
    n = s.count(EN_FORM); s = s.replace(EN_FORM, f['url'])
    assert 'entry.' not in f['url'] and '%25' not in s[s.index(f['url']) - 5: s.index(f['url']) + 200]
    return s, n
def creator(s, live):
    s = _rep(s, 'href="../creator/"', 'href="creator/"', 0)
    s = _rep(s, 'src="../creator/qr.svg"', 'src="creator/qr.svg"', 0)
    s = _rep(s, 'href="../creator/qr.png"', 'href="creator/qr.png"', 0)
    en = 'https://theologytimeline.com/' + ('' if live else 'preview/') + 'creator/'
    es = 'https://theologytimeline.com/' + ('' if live else 'preview/') + 'es/creator/'
    s = _rep(s, en, es, 0); s = s.replace(en.replace('https://', ''), es.replace('https://', ''))
    s = _rep(s, 'download="theology-timeline-studio-creator-qr.png"', 'download="theology-timeline-studio-creador-qr.png"', 0)
    s = _rep(s, '"John Quinby: creator of Theology Timeline Studio"', '"John Quinby: creador de Theology Timeline Studio"', 0)
    s = _rep(s, '"Meet John, the creator of Theology Timeline Studio, a free-to-use, chronological Bible study. Tap to hear his note."',
             '"Conoce a John, el creador de Theology Timeline Studio, un estudio bíblico cronológico de uso gratuito. Toca para escuchar su nota (en inglés)."', 0)
    return s
def static(s, live=False):
    """static_p2.json (hand-written: Phase 1 Spanish lines that change with Phase 2) and p2/static_auto.json (the page's remaining
    English text blocks and attributes, tools/i18n/es/p2/static_extract.py). Longest first; every English block must be found."""
    if os.environ.get('TTS_P2_DUMP'): open(os.environ['TTS_P2_DUMP'], 'w', encoding='utf-8').write(s)
    n = 0
    for e in sorted(_j('static_p2.json') or [], key=lambda e: -len(e['en'])):
        s = _rep(s, e['en'], e['es'], e.get('n', 0)); n += 1
    fixes = _j(os.path.join('p2', 'static_fixes.json')) or {}
    def tidy(t):  # wording the drafts keep in English: screen-reader hint, and the Bible Gateway version (NTV on /es/)
        return t.replace(' (opens in a new tab)', ' (se abre en una pestaña nueva)').replace('Bible Gateway (NLT)', 'Bible Gateway (NTV)').replace('la NLT', 'la NTV')
    auto = [dict(e, es=fixes.get(e['en'], tidy(e['es']))) for e in (_j(os.path.join('p2', 'static_auto.json')) or [])]
    if live:  # the extracted catalog was made from staging (preview/); on live the creator QR alt names theologytimeline.com/creator/
        auto = [dict(e, en=e['en'].replace('theologytimeline.com/preview/', 'theologytimeline.com/'), es=e['es'].replace('theologytimeline.com/preview/', 'theologytimeline.com/')) for e in auto]
    miss = []
    for e in sorted(auto, key=lambda e: -len(e['en'])):
        en = e['en']; attr = re.match(r'^[a-z-]+="', en)
        old, new = ((' ' + en, ' ' + e['es']) if attr else ('>' + en + '<', '>' + e['es'] + '<'))
        if old not in s: miss.append(en[:80]); continue
        s = s.replace(old, new); n += 1
    if miss and not os.environ.get('TTS_P2_DRAFT'): raise AssertionError(('spanish_p2: static strings not found', len(miss), miss[:5]))
    s, nc = code_fixes(s); s = ref_tables(s)
    return s, n + nc
def code_fixes(s):
    """p2/code_p2.json: exact replacements in render code and Tab 5 (text the catalogs and runtime dictionary do not reach)."""
    items = (_j(os.path.join('p2', 'code_p2.json')) or {}).get('items', [])
    for e in items: s = _rep(s, e['en'], e['es'], e.get('n', 1))
    return s, len(items)
def ref_tables(s):
    """Names in the Tab 5 Kings & Prophets and Weights & Measures tables (p2/ref_names.json)."""
    R = _j(os.path.join('p2', 'ref_names.json')) or {}
    a = s.index('id="refKings"'); b = s.index('id="refMeasures"'); c = s.index('</table>', b)
    kings, meas = s[a:b], s[b:c]
    def th(m, M): return '<th scope="row">' + M.get(m.group(1), m.group(1)) + '</th>'
    kings = re.sub(r'<th scope="row">([^<]+)</th>', lambda m: th(m, R['kings']), kings)
    kings = re.sub(r'(</span></td><td>)([^<]+)(</td>)', lambda m: m.group(1) + ', '.join(R['prophets'].get(x.strip(), x.strip()) for x in m.group(2).split(',')) + m.group(3), kings)
    kings = re.sub(r'(</th><td>)([a-z][^<]*)(</td>)', lambda m: m.group(1) + R['roles'].get(m.group(2), m.group(2)) + m.group(3), kings)
    meas = re.sub(r'<th scope="row">([^<]+)</th>', lambda m: th(m, R['units']), meas)
    left = [x for x in re.findall(r'<th scope="row">([^<]+)</th>', kings + meas) if x in R['kings'] and R['kings'][x] != x or x in R['units'] and R['units'][x] != x]
    assert not left, ('spanish_p2: table names left in English', left[:5])
    return s[:a] + kings + meas + s[c:]
def dict_extra(): return _j('dict_p2.json') or {}
def runtime_patch(js):
    """Adds Phase 2's pattern rules (tools/i18n/es/es_p2_rules.js) to the Spanish runtime (es.js) on the Phase 2 page only."""
    return _rep(js, '  var RULES = [\n', '  var RULES = [\n' + open(os.path.join(I18N, 'es_p2_rules.js'), encoding='utf-8').read())
