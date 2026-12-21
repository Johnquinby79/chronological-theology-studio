# Brazilian Portuguese Phase 2 helpers (study content, deuterocanonical reader index, Tab 5 tables, runtime rules).
import json, os, re, sys
TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
I18N = os.path.join(TOOLS, 'i18n', 'pt')
ES_P2 = os.path.join(TOOLS, 'i18n', 'es', 'p2')
if ES_P2 not in sys.path: sys.path.insert(0, ES_P2)
from spec import SPEC, literals, encode

def _j(rel):
    p = os.path.join(I18N, rel)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None

def _rep(s, old, new, count=1):
    n = s.count(old)
    if count:
        assert n == count, ('portuguese_p2', n, count, old[:120])
    elif n == 0:
        return s
    return s.replace(old, new)

def catalog():
    cat = _j(os.path.join('p2', 'strings.json')) or {}
    d1 = _j('dict.json') or {}
    cat.update({k: v for k, v in d1.items() if k in cat})
    cat.update(_j(os.path.join('p2', 'fixes.json')) or {})
    return cat

def translate_data(s):
    cat = catalog(); edits, missing = [], []
    for name in SPEC:
        for i, j, q, en in literals(s, name):
            pt = cat.get(en)
            if pt is None: missing.append((name, en[:80]))
            else: edits.append((i, j, q + encode(pt, q) + q))
    if os.environ.get('TTS_P2_DRAFT'):
        print('portuguese p2: DRAFT build,', len(missing), 'strings left in English'); missing = []
    assert not missing, ('portuguese_p2: strings without a translation', len(missing), missing[:5])
    for i, j, new in sorted(edits, reverse=True): s = s[:i] + new + s[j:]
    for a, b in (
        ('NLT: $' + '{w.nlt}</span>', 'Em português: $' + '{w.nlt}</span>'),
        ('NLT: $' + '{gdEsc(w.nlt)}</span>', 'Em português: $' + '{gdEsc(w.nlt)}</span>'),
        ("text: 'NLT: ' + w.nlt + '. '", "text: 'Em português: ' + w.nlt + '. '"),
        ('<span class="nc-ws-gloss">NLT: \' + esc(w.nlt)', '<span class="nc-ws-gloss">Em português: \' + esc(w.nlt)'),
    ):
        s = _rep(s, a, b, 0)
    return s, len(edits)

def deutero(s, range_fn):
    p = os.path.join(REPO, 'preview', 'pt', 'scripture', 'deuterocanon.json')
    d = json.load(open(p, encoding='utf-8'))['books']
    a, b = range_fn(s); idx = json.loads(s[a:b]); added = 0
    for sl, bk in d.items():
        if sl not in idx: added += 1
        idx[sl] = ['deuterocanon', bk['book'], max(int(k) for k in bk['chapters'])]
    s = s[:a] + json.dumps(idx, ensure_ascii=False) + s[b:]
    old = "const SCR_CANON_CODE = { '1-maccabees': '1mac', '2-maccabees': '2mac', 'wisdom-of-solomon': 'wis', '1-enoch': '1en', '2-enoch': '2en' };"
    codes = {slug: bk['canon'] for slug, bk in d.items()}; codes.update({'1-enoch': '1en', '2-enoch': '2en'})
    s = _rep(s, old, 'const SCR_CANON_CODE = ' + json.dumps(codes) + ';')
    return s, len(d), added

def static(s, live):
    m = _j(os.path.join('p2', 'static_auto.json')) or {}
    m.update(_j(os.path.join('p2', 'static_fixes.json')) or {})
    n = 0
    for en in sorted(m, key=len, reverse=True):
        pt = m[en]
        if not pt: continue
        for a, b in (('>' + en + '<', '>' + pt + '<'), ('="' + en + '"', '="' + pt + '"')):
            if a in s: s = s.replace(a, b); n += 1
    s, nc = code_fixes(s)
    s = ref_tables(s)
    return s, n + nc

def code_fixes(s):
    items = (_j(os.path.join('p2', 'code_p2.json')) or {}).get('items', [])
    applied = 0
    for e in items:
        if e['en'] in s:
            s = _rep(s, e['en'], e['pt'], e.get('n', 0))
            applied += 1
    return s, applied

def ref_tables(s):
    R = _j(os.path.join('p2', 'ref_names.json')) or {}
    a = s.index('id="refKings"'); b = s.index('id="refMeasures"'); c = s.index('</table>', b)
    kings, meas = s[a:b], s[b:c]
    def th(m, M): return '<th scope="row">' + M.get(m.group(1), m.group(1)) + '</th>'
    kings = re.sub(r'<th scope="row">([^<]+)</th>', lambda m: th(m, R['kings']), kings)
    kings = re.sub(r'(</span></td><td>)([^<]+)(</td>)', lambda m: m.group(1) + ', '.join(R['prophets'].get(x.strip(), x.strip()) for x in m.group(2).split(',')) + m.group(3), kings)
    kings = re.sub(r'(</th><td>)([a-z][^<]*)(</td>)', lambda m: m.group(1) + R['roles'].get(m.group(2), m.group(2)) + m.group(3), kings)
    meas = re.sub(r'<th scope="row">([^<]+)</th>', lambda m: th(m, R['units']), meas)
    return s[:a] + kings + meas + s[c:]

def dict_extra():
    return _j('dict_p2.json') or {}

def runtime_patch(js):
    return _rep(js, '  var RULES = [\n', '  var RULES = [\n' + open(os.path.join(I18N, 'pt_p2_rules.js'), encoding='utf-8').read())
