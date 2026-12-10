"""Hebrew (Westminster Leningrad Codex, OSHB) form lookup for the word-study checks. English verse numbers are mapped to WLC numbering."""
import re, os, functools
T = os.environ.get('CTS_TEXTS', '/workspace/theology-v3/texts/')
FILES = {'Genesis':'Gen','Exodus':'Exod','Leviticus':'Lev','Numbers':'Num','Deuteronomy':'Deut','Joshua':'Josh','Judges':'Judg','Ruth':'Ruth','1 Samuel':'1Sam','2 Samuel':'2Sam','1 Kings':'1Kgs','2 Kings':'2Kgs','1 Chronicles':'1Chr','2 Chronicles':'2Chr','Ezra':'Ezra','Nehemiah':'Neh','Esther':'Esth','Job':'Job','Psalm':'Ps','Proverbs':'Prov','Ecclesiastes':'Eccl','Song of Songs':'Song','Isaiah':'Isa','Jeremiah':'Jer','Lamentations':'Lam','Ezekiel':'Ezek','Daniel':'Dan','Hosea':'Hos','Joel':'Joel','Amos':'Amos','Obadiah':'Obad','Jonah':'Jonah','Micah':'Mic','Nahum':'Nah','Habakkuk':'Hab','Zephaniah':'Zeph','Haggai':'Hag','Zechariah':'Zech','Malachi':'Mal'}
OSIS = FILES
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
        out[(int(vm.group(2)), int(vm.group(3)))] = [(w.group(1), w.group(2), re.sub(r'<[^>]+>', '', w.group(3))) for w in re.finditer(r'<w lemma="([^"]+)"[^>]*?morph="([^"]+)"[^>]*>(.*?)</w>', vm.group(4))]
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
    if not res:
        # Hebrew and English verse numbers differ in many chapters (e.g. 1 Samuel 24, Psalm titles): fall back to the WLC words
        # of the Berean interlinear, which are keyed by English verse numbers (built by build_greek.py).
        lab = f"{'Song of Solomon' if ref_book == 'Song of Songs' else ref_book} {c}:{v}"
        for w in _en().get(lab, []):
            if w[1] == int(n): res.append((strip_marks(w[0]).strip('׃־ '), 'H' + n, w[2]))
    return res
@functools.lru_cache(None)
def _en():
    import json
    return json.load(open(os.environ.get('CTS_DATA', '/workspace/cts-eras/data/') + 'hebrew_en.json', encoding='utf-8'))
