# Which string literals in the page's data are Phase 2 study content to translate (by data name and key or tuple index).
# Keys not listed (ids, refs, compare, Hebrew/Greek forms, lemma, transliterated terms, urls, type codes) are never translated:
# the reader, links and code read them in English.
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from jswalk import walk
from spanish import _range
SPEC = {
    'GO_DEEPER': ('text', 'label', 'tradition', 'notice', 'lex'),
    'WORDS_BY_ERA': ('nlt', 'lex', 'text'),
    'QUIZ_BY_ERA': ('q', 'opts', 'expl', 'label'),
    'THINK_IT': ('q', 'text', 'tradition', 'label', 'lex'),
    'THINK_OTHER': ('q', 'text', 'tradition', 'label', 'lex'),
    'SEMINAR_MODULES': ('eyebrow', 'title', 'contextSummary', 'body', 'name', 'focus', 'view', 'term', 'nlt', 'literal', 'socraticQuestions', 'q', 'options', 'explanation'),
    'GLOSSARY': (0, 1), 'MAP_LINKS': (0, 2), 'GOSPEL_HARMONY': (0,), 'LETTER_ORDER': (0, 2),
    'REF_DOCS': ('t', 'x'), 'TI_PARTS': ('title', 'note'), 'GD_LEVELS': ('label', 'purpose'), 'GD_TAGS': ('text',),
    'GD_TYPE_LABELS': ('text',), 'REF_CONV': ('u',), 'WS_GROUP_LABELS': ('says', 'tn'),
}
def decode(raw, q):
    if q == '"': return json.loads('"' + raw + '"')
    return re.sub(r'\\(.)', lambda m: {'n': '\n', 't': '\t'}.get(m.group(1), m.group(1)), raw)
def encode(v, q):
    if q == '"': out = json.dumps(v, ensure_ascii=False)[1:-1]
    else: out = v.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '\\n')
    return out.replace('</', '<\\/')
def literals(page, name):
    """(start, end, quote, english) for each translatable literal of one data name (absolute offsets in page)."""
    a, b = _range(page, name); want = SPEC[name]; out = []
    for path, raw, i, j, q in walk(page[a:b]):
        key = next((x for x in reversed(path) if isinstance(x, str)), None)
        if isinstance(want[0], int):
            if len(path) != 2 or path[1] not in want: continue
        elif key not in want: continue
        if q == '\x60' or not re.search(r'[A-Za-z]', raw) or re.match(r'https?://', raw): continue
        out.append((a + i, a + j, q, decode(raw, q)))
    return out
def extract(page, name):
    return [x[3] for x in literals(page, name)]
