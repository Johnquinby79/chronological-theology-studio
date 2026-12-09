"""Shared open-text library for Go Deeper eras 2-8 and the Intertestamental Bridge.
Loads public-domain witnesses and validates references. Paths: set CTS_TEXTS (default below)."""
import re, os, json, collections, functools
T = os.environ.get('CTS_TEXTS', '/workspace/theology-v3/texts/')
DATA = os.environ.get('CTS_DATA', '/workspace/cts-eras/data/')
# Book name -> ebible VPL code
CODES = {'Genesis':'GEN','Exodus':'EXO','Leviticus':'LEV','Numbers':'NUM','Deuteronomy':'DEU','Joshua':'JOS','Judges':'JDG','Ruth':'RUT',
 '1 Samuel':'1SA','2 Samuel':'2SA','1 Kings':'1KI','2 Kings':'2KI','1 Chronicles':'1CH','2 Chronicles':'2CH','Ezra':'EZR','Nehemiah':'NEH',
 'Esther':'EST','Job':'JOB','Psalm':'PSA','Proverbs':'PRO','Ecclesiastes':'ECC','Song of Songs':'SOL','Isaiah':'ISA','Jeremiah':'JER',
 'Lamentations':'LAM','Ezekiel':'EZE','Daniel':'DAN','Hosea':'HOS','Joel':'JOE','Amos':'AMO','Obadiah':'OBA','Jonah':'JON','Micah':'MIC',
 'Nahum':'NAH','Habakkuk':'HAB','Zephaniah':'ZEP','Haggai':'HAG','Zechariah':'ZEC','Malachi':'MAL','Matthew':'MAT','Mark':'MAR','Luke':'LUK',
 'John':'JOH','Acts':'ACT','Romans':'ROM','1 Corinthians':'1CO','2 Corinthians':'2CO','Galatians':'GAL','Ephesians':'EPH','Philippians':'PHI',
 'Colossians':'COL','1 Thessalonians':'1TH','2 Thessalonians':'2TH','1 Timothy':'1TI','2 Timothy':'2TI','Titus':'TIT','Philemon':'PHM',
 'Hebrews':'HEB','James':'JAM','1 Peter':'1PE','2 Peter':'2PE','1 John':'1JO','2 John':'2JO','3 John':'3JO','Jude':'JUD','Revelation':'REV',
 # deuterocanonical (not in BSB): checked in WEB + KJV-with-Apocrypha / Douay-Rheims
 '1 Maccabees':'1MA','2 Maccabees':'2MA','Wisdom':'WIS','Sirach':'SIR','Tobit':'TOB'}
DEUTERO = {'1 Maccabees','2 Maccabees','Wisdom','Sirach','Tobit'}
BSB_NAME = {'Psalms':'Psalm', 'Song of Solomon':'Song of Songs'}
def _vpl(fn):
    d = {}
    for line in open(fn, encoding='utf-8-sig'):
        m = re.match(r'^(\w+) (\d+):(\d+) (.*)$', line.rstrip('\n'))
        if m: d[(m.group(1), int(m.group(2)), int(m.group(3)))] = m.group(4).strip()
    return d
@functools.lru_cache(None)
def bsb():
    d = collections.OrderedDict()
    for line in open(T+'bsb.txt', encoding='utf-8-sig'):
        m = re.match(r'^(.+?) (\d+):(\d+)\t(.*)$', line.rstrip('\n'))
        if m:
            b = BSB_NAME.get(m.group(1), m.group(1))
            d[(CODES[b], int(m.group(2)), int(m.group(3)))] = m.group(4).strip()
    return d
@functools.lru_cache(None)
def wit(name):
    return _vpl({'WEB': T+'eng-web_vpl.txt', 'KJV': T+'eng-kjv2006_vpl.txt', 'ASV': T+'eng-asv_vpl.txt', 'YLT': T+'engylt_vpl.txt',
                 'KJVA': T+'extra/eng-kjv_vpl.txt', 'DRA': T+'extra/engDRA_vpl.txt', 'BRENTON': T+'extra/eng-Brenton_vpl.txt'}[name])
def text(name, key):
    if name == 'BSB': return bsb().get(key)
    return wit(name).get(key)
@functools.lru_cache(None)
def keys_for(code):
    src = wit('WEB') if code in {CODES[b] for b in DEUTERO} else bsb()
    return [k for k in src if k[0] == code]
def maxv(code, c): return max([k[2] for k in keys_for(code) if k[1] == c] or [0])
REF_RX = re.compile(r'^(.+?) (\d+)(?::(\d+))?(?:-(\d+)(?::(\d+))?)?$')
def parse(ref):
    m = REF_RX.match(ref)
    if not m: raise ValueError('unparseable ' + ref)
    book, c1, v1, x, v2 = m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(5)
    if book not in CODES: raise ValueError('unknown book ' + book)
    code = CODES[book]
    if v1 is None:
        c2 = int(x) if x else c1
        return book, code, (c1, 1), (c2, maxv(code, c2))
    v1 = int(v1)
    if x is None: return book, code, (c1, v1), (c1, v1)
    if v2 is None: return book, code, (c1, v1), (c1, int(x))
    return book, code, (c1, v1), (int(x), int(v2))
def verses(ref):
    """Return (book, [keys]) for a reference; raises if any endpoint is missing."""
    book, code, s, e = parse(ref)
    ks = keys_for(code)
    a, b = (code,)+s, (code,)+e
    if a not in ks or b not in ks: raise ValueError(f'{ref}: endpoint not found ({a} / {b})')
    i, j = ks.index(a), ks.index(b)
    if j < i: raise ValueError(ref + ': range reversed')
    return book, ks[i:j+1]
def primary_pair(book):
    """(primary, second) witness names for claim checking."""
    return ('WEB', 'KJVA') if book in DEUTERO else ('BSB', 'WEB')
NAME_OF = {v: k for k, v in CODES.items()}
def label(k): return f'{NAME_OF[k[0]]} {k[1]}:{k[2]}'
@functools.lru_cache(None)
def interlinear():
    d = json.load(open(DATA + 'interlinear.json', encoding='utf-8'))
    # the Berean tables say 'Song of Solomon'; this library labels the book 'Song of Songs'
    d.update({'Song of Songs' + k[len('Song of Solomon'):]: v for k, v in list(d.items()) if k.startswith('Song of Solomon ')})
    return d
@functools.lru_cache(None)
def strongs(lang):
    fn = T + ('oshb/strongs-hebrew.js' if lang == 'H' else 'strongs-greek.js')
    s = open(fn, encoding='utf-8').read()
    s = s[s.index('{'): s.rindex('}')+1]
    return json.loads(s)
def lex(sn):
    lang = sn[0]; d = strongs(lang)
    return d.get(sn)
