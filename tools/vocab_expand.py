# TB-105 (2026-12-21): Monday "Expand Site Vocabulary and Word Studies". Staging only until VOCAB_EXPAND_LIVE = True
# in tools/build_preview.py. Adds the verified Word Studies in tools/vocab_expand_words.py (EXTRA) to the end of each era's
# Key Word Studies pool (WORDS_BY_ERA) and the new Glossary terms in tools/vocab_expand_glossary.py to GLOSSARY (kept
# alphabetically sorted). Called on the finished English page after the Brazilian Portuguese page has been built from it,
# and before the Spanish page is built, so /preview/ and /preview/es/ get the expansion and /preview/pt/ does not.
import json, os, sys
TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
ERA_ID = {'era1': 'era-1', 'era2': 'era-2', 'era3': 'era-3', 'era4': 'era-4', 'era5': 'era-5', 'bridge': 'era-bridge', 'era6': 'era-6', 'era7': 'era-7', 'era8': 'era-8'}

def _grab(s, name):
    i = s.index(name); j = i + len(name)
    k = s.index('\n', j)
    line = s[j:k]
    assert line.endswith(';'), (name, line[-20:])
    return j, k - 1, json.loads(line[:-1])

def extra_words():
    import vocab_expand_words as X
    out = {}
    for era, words in X.EXTRA.items():
        forms = json.load(open(os.path.join(TOOLS, 'vocab_expand', f'forms_extra_{era}.json'), encoding='utf-8'))
        out[ERA_ID[era]] = [{'id': w['id'], 'block': w['block'], 'term': w['term'], 'nlt': w['nlt'], 'forms': forms[w['id']]['forms'], 'lemma': forms[w['id']]['lemma'],
             'sn': w['sn'], 'lex': w['lex'], 'compare': w['compare'], 'lang': 'el' if w['sn'][0].startswith('G') else 'he',
             'lines': [dict({'t': t, 'text': x, 'refs': r}, **({'tag': e['tag']} if e.get('tag') else {})) for (t, x, r, e) in w['lines']]} for w in words]
    return out

def apply(s):
    a, b, W = _grab(s, '    const WORDS_BY_ERA = ')
    added = 0
    for eid, ws in extra_words().items():
        have = {w['id'] for w in W[eid]}
        for w in ws:
            assert w['id'] not in have, (eid, w['id'])
            W[eid].append(w); added += 1
    s = s[:a] + json.dumps(W, ensure_ascii=False) + s[b:]
    import vocab_expand_glossary as G
    a = s.index('    const GLOSSARY = [')
    b = s.index('\n    ];', a) + len('\n    ];')
    block = s[a:b]
    import re
    rows = re.findall(r"^      \[('(?:[^'\\]|\\.)*'), ('(?:[^'\\]|\\.)*')\],?$", block, re.M)
    assert len(rows) == block.count('\n      ['), ('glossary rows parsed', len(rows))
    gl = [[r[0][1:-1].replace("\\'", "'"), r[1][1:-1].replace("\\'", "'")] for r in rows]
    names = {g[0] for g in gl}
    for t, d in G.NEW:
        assert t not in names, t
        gl.append([t, d])
    gl.sort(key=lambda g: G.sort_key(g[0]))
    q = lambda x: "'" + x.replace('\\', '\\\\').replace("'", "\\'") + "'"
    new = '    const GLOSSARY = [\n' + '\n'.join(f'      [{q(t)}, {q(d)}],' for t, d in gl) + '\n    ];'
    s = s[:a] + new + s[b:]
    old_blurb = 'All 109 Key Word Studies from 3. Seminar Tutor'
    if old_blurb in s:
        s = s.replace(old_blurb, f'All {sum(len(v) for v in W.values())} Key Word Studies from 3. Seminar Tutor')
    print(f'vocab expand: +{added} Key Word Studies, glossary {len(rows)} -> {len(gl)} terms')
    return s
