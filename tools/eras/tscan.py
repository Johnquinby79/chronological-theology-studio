"""Translation-sensitivity scan for one era (Hebrew or Greek via the Berean interlinear tables, which align
WLC Hebrew / Nestle-base Greek words with Strong's numbers in English verse numbering).
Usage: python3 tscan.py tools/content/era-2.py  -> work/<era>_tflags.json + counts
Step 1: every verse in the era's scope -> Strong's numbers.
Step 2: watch-list word present AND >=2 of KJV/ASV/YLT keep the literal gloss -> flag.
Step 3: archaic-English scan of the KJV (words whose meaning changed).
Step 4 (tn_check): for each published note, NLT is fetched for that ONE verse (cached locally, never committed),
        and criteria (a)-(c) are checked mechanically; (d) background must be labeled in the note text."""
import sys, os, re, json, time, subprocess, urllib.parse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textlib as T
from verify_era import load, all_items
WORK = os.environ.get('CTS_WORK', '/workspace/cts-eras/work/')
WATCH_H = {2233: ('seed (zera)', r'\bseed'), 3045: ('know (yada)', r'\bkn[eo]w'), 3820: ('heart (lev)', r'\bheart'), 3824: ('heart (levav)', r'\bheart'),
  5315: ('soul / life (nephesh)', r'\bsoul'), 7307: ('spirit / wind / breath (ruach)', r'\bspirit|\bwind|\bbreath'), 2617: ('steadfast love (chesed) [held back: needs fuller lexicon]', r'kindness|mercy'),
  6666: ('righteousness (tsedaqah)', r'righteous'), 7854: ('adversary (satan)', r'Satan|adversary'), 5254: ('test (nasah)', r'tempt|prove|tried|try'),
  8549: ('blameless / whole (tamim)', r'perfect|blameless|upright|without blemish'), 1350: ('redeem / kinsman (gaal)', r'redeem|kinsman'),
  3722: ('atone / cover (kaphar)', r'atonement'), 7585: ('Sheol', r'\bhell\b|\bgrave\b|Sheol|\bpit\b'), 2764: ('devoted thing / ban (cherem)', r'accursed|devoted'),
  1892: ('vapor / vanity (hevel)', r'vanity|vapour|vapor|vain'), 4899: ('anointed (mashiach)', r'anointed'), 8451: ('law / instruction (torah)', r'\blaw\b'),
  5769: ('olam (long duration)', r'for ?ever|everlasting|age'), 3519: ('glory / weight (kavod)', r'\bglory|\bhonou?r'), 4941: ('justice / judgment (mishpat)', r'judgment|justice|ordinance'),
  6944: ('holy / holiness (qodesh)', r'\bholy|\bholiness|sanctuary'), 3374: ('fear (yirah)', r'\bfear')}
WATCH_G = {4561: ('flesh (sarx)', r'\bflesh'), 1343: ('righteousness (dikaiosyne)', r'righteous'), 4102: ('faith / faithfulness (pistis)', r'\bfaith'),
  5547: ('Christ / Messiah (christos)', r'\bChrist'), 26: ('love (agape)', r'\blove|charity'), 1577: ('assembly / church (ekklesia)', r'church|assembly|congregation'),
  80: ('brothers (adelphoi)', r'brethren|brothers?\b'), 3875: ('advocate / comforter (parakletos)', r'Comforter|Counselor|Helper|Advocate'),
  165: ('age (aion)', r'\bage\b|\bages\b|\bworld\b|ever'), 5590: ('soul / life (psyche)', r'\bsoul|\blife'), 4151: ('spirit / wind (pneuma)', r'spirit|wind'),
  3056: ('word (logos)', r'\bword'), 932: ('kingdom (basileia)', r'kingdom'), 2889: ('world (kosmos)', r'\bworld'), 5485: ('grace (charis)', r'\bgrace'),
  1484: ('nations / Gentiles (ethne)', r'Gentiles|nations|heathen'), 1249: ('servant / deacon (diakonos)', r'servant|minister|deacon'),
  3341: ('repentance (metanoia)', r'repent'), 3340: ('repent (metanoeo)', r'repent'), 1100: ('tongue / language (glossa)', r'tongue'), 2316: ('God (theos)', r'\bGod')}
ARCHAIC = {r'\breplenish': 'replenish = fill', r'\bmeat\b': 'meat = food in general', r'\bsuffer(ed|eth)?\b(?! (many|loss|thing|affliction|hunger|persecution|for|with|the|these|shame))': 'suffer = allow (check case by case)',
  r'\bprevent': 'prevent = go before / meet', r'\blet\b(?! us| me| him| them| it| the| my| your| her| there| no| not| thy| this| that| all| every| a| his| our| their| none| any| each)': 'let = hinder (check case by case)',
  r'\bconversation': 'conversation = conduct', r'\btempt': 'tempt = test (check case by case)', r'\bcunning\b': 'cunning = skilful', r'\bwot\b|\bwist\b': 'wot/wist = know/knew',
  r'\bpeculiar': 'peculiar = one’s own possession', r'\bquick\b': 'quick = alive', r'\bcharger\b': 'charger = platter', r'\bcarriage': 'carriage = baggage',
  r'\bcharity\b': 'charity = love', r'\bcommunicate': 'communicate = share', r'\bby and by\b': 'by and by = at once', r'\bcareful\b': 'careful = anxious',
  r'\bcorn\b': 'corn = grain', r'\bHoly Ghost\b': 'Ghost = Spirit', r'\bmansions\b': 'mansions = dwelling places', r'\bvirtue\b': 'virtue = power (some verses)',
  r'\bnephews\b': 'nephews = grandchildren', r'\bleasing\b': 'leasing = lying', r'\bartillery\b': 'artillery = weapons', r'\bnaughty\b': 'naughty = worthless',
  r'\bapparently\b': 'apparently = plainly', r'\boccupy\b': 'occupy = do business', r'\bbowels\b': 'bowels = inward feelings / compassion', r'\bharness\b': 'harness = armour',
  r'\bscrip\b': 'scrip = bag', r'\bpenny\b': 'penny = denarius (a day’s wage)', r'\bdivers\b': 'divers = various', r'\bfetch a compass\b': 'fetch a compass = go around'}
def scope_keys(scope):
    ks = []
    for part in scope:
        _, v = T.verses(part); ks += v
    return ks
def scan(era):
    flags = []; arch = []; nverses = 0
    IL = T.interlinear()
    for b in era.BLOCKS:
        for k in scope_keys(b.get('scope', [])):
            nverses += 1; lab = T.label(k)
            ws = IL.get(lab, [])
            nums = {(w[0], w[1]) for w in ws if w[1]}
            if k[0] in {T.CODES[x] for x in T.DEUTERO}: continue
            for (lang, table) in (('H', WATCH_H), ('G', WATCH_G)):
                for n, (term, rx) in table.items():
                    if (lang, n) not in nums: continue
                    wit = [nm for nm in ('KJV', 'ASV', 'YLT') if re.search(rx, T.text(nm, k) or '', re.I)]
                    if len(wit) >= 2: flags.append({'block': b['id'], 'ref': lab, 'strongs': f'{lang}{n}', 'term': term, 'rx': rx, 'witnesses': wit})
            kj = T.text('KJV', k) or ''
            for rx, note in ARCHAIC.items():
                if re.search(rx, kj): arch.append({'block': b['id'], 'ref': lab, 'word': note})
    return nverses, flags, arch
BGCODE = {'Psalm': 'Ps'}
def nlt(ref):
    """Fetch ONE NLT verse from Bible Gateway for comparison; cached locally (not in the repository)."""
    fn = WORK + 'nlt_cache.json'; c = json.load(open(fn)) if os.path.exists(fn) else {}
    if ref in c: return c[ref]
    from bs4 import BeautifulSoup
    url = 'https://www.biblegateway.com/passage/?search=' + urllib.parse.quote(ref) + '&version=NLT'
    out = subprocess.run(['curl', '-s', '-A', 'Mozilla/5.0 (X11; Linux x86_64) Chrome/124', url], capture_output=True, text=True).stdout
    soup = BeautifulSoup(out, 'html.parser')
    for sup in soup.select('sup, h3, h4, .footnotes, .crossrefs'): sup.decompose()
    parts = [sp.get_text(' ', strip=True) for sp in soup.select('div.passage-text span.text') if not sp.find_parent('span', class_='text')]
    t = re.sub(r'\s+', ' ', ' '.join(parts)).strip()
    c[ref] = t; json.dump(c, open(fn, 'w'), indent=0, ensure_ascii=False); time.sleep(1.5)
    return t
BANNED = re.compile(r'\bwrong\b|hidden meaning|real meaning|mistranslat|\berror\b|scholars say|actually means', re.I)
def _n(x): return re.sub(r'[^a-z0-9 ]', '', re.sub(r'\s+', ' ', x.lower().replace('(-', '').replace('-', ' ')))
def lex_quotes_ok(lex):
    """Every quoted gloss in a lex string must appear (in order, split at …) in the Strong's entry it follows."""
    for num, q in re.findall(r'([HG]\d+)[^“]*?“([^”]+)”', lex):
        e = T.lex(num) or {}
        hay = _n(' '.join(str(e.get(f, '')) for f in ('strongs_def', 'kjv_def', 'derivation')))
        pos = 0
        for piece in [p for p in re.split(r'…|\.\.\.', q) if p.strip()]:
            i = hay.find(_n(piece).strip(), pos)
            if i < 0: return False
            pos = i
    return True
def tn_check(era):
    """Mechanical criteria for every published translation note. Returns list of (cid, ok, detail)."""
    res = []
    for b, lk, cid, (typ, text, refs, ex), br in all_items(era.BLOCKS):
        if typ != 'tn': continue
        k = T.verses(ex['compare'])[1][0]; lab = T.label(k)
        sn = re.findall(r'\b([HG])(\d+)\b', ex['lex'])
        il = {(w[0], w[1]) for w in T.interlinear().get(lab, [])}
        a = bool(sn) and all(T.lex(l + n) for l, n in sn) and any((l, int(n)) in il for l, n in sn)
        lit = [nm for nm in ('KJV', 'ASV', 'YLT', 'BSB') if re.search(ex['alt_rx'], T.text(nm, k) or '', re.I)]
        b_ok = len(lit) >= 2
        c_ok = not BANNED.search(text)
        d_ok = ('background' not in text.lower()) or ('Historical background' in text)
        n = nlt(ex['compare'])
        nlt_note = 'NLT fetched' if n else 'NLT fetch empty'
        if ex.get('kind') == 'translation': nlt_lacks = not re.search(ex['alt_rx'], n, re.I) if n else None
        else: nlt_lacks = 'n/a (%s note)' % ex.get('kind')
        lq = lex_quotes_ok(ex['lex'])
        ok = a and lq and b_ok and c_ok and d_ok and (nlt_lacks is not False)
        res.append((cid, ok, {'a_lexicon': a, 'a2_lex_quotes_verbatim': lq, 'b_literal_witnesses': lit, 'c_neutral': c_ok, 'd_background_labeled': d_ok, 'nlt_lacks_literal': nlt_lacks, 'nlt': nlt_note}))
    return res
if __name__ == '__main__':
    era = load(sys.argv[1]); tag = os.path.basename(sys.argv[1]).replace('.py', '')
    nv, flags, arch = scan(era)
    json.dump({'verses': nv, 'flags': flags, 'archaic': arch}, open(WORK + tag + '_tflags.json', 'w'), indent=0, ensure_ascii=False)
    print('verses scanned:', nv, '| word flags:', len(flags), '| archaic hits:', len(arch))
    print(collections.Counter(f['term'] for f in flags).most_common())
    print(collections.Counter(a['word'] for a in arch).most_common())
    if '--check' in sys.argv:
        for cid, ok, d in tn_check(era): print('TN', cid, 'PASS' if ok else 'FAIL', d)
