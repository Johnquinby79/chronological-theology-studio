"""Hebrew (Westminster Leningrad Codex, OSHB) form lookup for the word-study checks. English verse numbers are mapped to WLC numbering."""
import re, os, functools
T = os.environ.get('CTS_TEXTS', '/workspace/theology-v3/texts/')
FILES = {'Genesis': 'Gen', 'Exodus': 'Exod', 'Leviticus': 'Lev', 'Numbers': 'Num', 'Ruth': 'Ruth', '1 Samuel': '1Sam', '1 Kings': '1Kgs', 'Job': 'Job', 'Song of Songs': 'Song', 'Isaiah': 'Isa', 'Zechariah': 'Zech', 'Deuteronomy': 'Deut'}
OSIS = {'Genesis': 'Gen', 'Exodus': 'Exod', 'Leviticus': 'Lev', 'Numbers': 'Num', 'Ruth': 'Ruth', '1 Samuel': '1Sam', '1 Kings': '1Kgs', 'Job': 'Job', 'Song of Songs': 'Song', 'Isaiah': 'Isa', 'Zechariah': 'Zech', 'Deuteronomy': 'Deut'}
def to_wlc(book, c, v):
    """English (BSB/KJV) numbering -> WLC numbering for the few books used here."""
    if book == 'Genesis' and c == 31 and v == 55: return 32, 1
    if book == 'Genesis' and c == 32: return 32, v + 1
    if book == 'Song of Songs' and c == 7: return 7, v + 1
    return c, v
@functools.lru_cache(None)
def _book(book):
    s = open(T + f'oshb/{FILES[book]}.xml', encoding='utf-8').read()
    out = {}
    for vm in re.finditer(r'<verse osisID="(\w+)\.(\d+)\.(\d+)">(.*?)</verse>', s, re.S):
        out[(int(vm.group(2)), int(vm.group(3)))] = [(w.group(1), w.group(2), w.group(3)) for w in re.finditer(r'<w lemma="([^"]+)"[^>]*?morph="([^"]+)"[^>]*>([^<]*)</w>', vm.group(4))]
    return out
def strip_marks(s):
    """Remove cantillation (U+0591-U+05AF) and the slash that separates prefixes; keep consonants and vowel points."""
    return re.sub('[\u0591-\u05af\u05bd]', '', s.replace('/', ''))
def words(ref_book, c, v, sn):
    """WLC words in the verse whose lemma includes Strong's number sn (e.g. 'H7854'). Returns [(form, lemma, morph)]."""
    n = sn[1:]
    cc, vv = to_wlc(ref_book, c, v)
    res = []
    for lemma, morph, w in _book(ref_book).get((cc, vv), []):
        parts = [re.match(r'(\d+)', p.strip()).group(1) for p in lemma.split('/') if re.match(r'\d+', p.strip())]
        if n in parts:
            res.append((strip_marks(w), lemma, morph))
    return res
