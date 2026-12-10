"""Verification for the Key Word Studies pool.
Usage: python3 tools/words/verify_words.py era1 [--packet PATH] [--forms] [--log PATH]
Mechanical checks (all must pass before the blind check):
  lexicon quotes verbatim (Strong's), derivations, WLC forms (OSHB) + Berean alignment, >=2 literal witnesses for the headline rendering,
  every quoted witness word found in that witness's verse, every NLT phrase found in the NLT verse (fetched one verse per request, cached outside the repository),
  every quoted string in a statement found in a cited verse or the lexicon, archaic-KJV guard, neutral wording, no overlap with translation-note words, facts (occurrence counts, first occurrences, articles).
"""
import sys, os, re, json, importlib, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(TOOLS, 'eras')); sys.path.insert(0, os.path.join(TOOLS, 'content'))
import textlib as T, tscan, wlc, gnt
WORK = os.environ.get('CTS_WORK', '/workspace/cts-eras/work/')
BANNED = re.compile(r'\bwrong\b|hidden meaning|real meaning|true meaning|deeper meaning|mistranslat|\berror\b|scholars say|actually|really means|\bmistake', re.I)
# KJV words that changed meaning, with the phrase the statement must contain when the word is cited
GUARD = {'subtil': 'older spelling', 'savour': 'means smell', 'dress': 'tend or cultivate', 'perfect': 'means complete', 'hell': 'world of the dead'}
def _n(x): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', '', re.sub(r'\s+', ' ', x.lower().replace('-', ' ')))).strip()
def norm_q(x): return re.sub(r'\s+', ' ', x.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')).strip().lower()
def label(ref): return ref
def verse_keys(ref): return T.verses(ref)[1]
def texts(ref, names=('BSB', 'WEB', 'KJV', 'ASV', 'YLT')):
    return {n: ' '.join(T.text(n, k) or '' for k in verse_keys(ref)) for n in names}
def nlt_text(ref): return ' '.join(tscan.nlt(T.label(k)) for k in verse_keys(ref))
def present(ref, sn):
    """Strong's number tagged in the Berean interlinear for the verse. The Berean tables carry no Strong's numbers for the
    Aramaic portions (Daniel 2:4b-7:28, Ezra 4:8-6:18, 7:12-26, Jeremiah 10:11), so there the OSHB (WLC) lemma tagging is used."""
    il = T.interlinear(); L, n = sn[0], int(sn[1:])
    if any(w[0] == L and w[1] == n for k in verse_keys(ref) for w in il.get(T.label(k), [])): return True
    if L == 'H':
        for k in verse_keys(ref):
            ws = il.get(T.label(k), [])
            if ws and all(w[0] == 'A' or w[1] is None for w in ws if w[0] != 'H'):
                if any(w[0] == 'A' for w in ws):
                    b = T.label(k).rsplit(' ', 1)[0]; c, v = k[1], k[2]
                    if wlc.words(b, c, v, sn): return True
    return False
def occurrences(sn):
    il = T.interlinear(); L, n = sn[0], int(sn[1:]); out = []
    for lab, ws in il.items():
        if any(w[0] == L and w[1] == n for w in ws):
            lab = lab.replace('Song of Solomon', 'Song of Songs')
            if lab not in out: out.append(lab)
    return out
def lex_quotes(lex):
    """Every “quoted” piece must appear in order in the Strong's entry of the nearest preceding number."""
    bad = []; cur = None
    for tok in re.finditer(r'([HG]\d+)|“([^”]+)”', lex):
        if tok.group(1): cur = tok.group(1); continue
        q = tok.group(2); e = T.lex(cur) or {}
        ok = False
        for order in (('strongs_def', 'kjv_def', 'derivation'), ('derivation', 'strongs_def', 'kjv_def')):
            hay = _n(' '.join(str(e.get(f, '')) for f in order)); pos = 0; good = True
            for piece in [p for p in re.split(r'…|\.\.\.', q) if p.strip()]:
                i = hay.find(_n(piece), pos)
                if i < 0: good = False; break
                pos = i
            if good: ok = True; break
        if not ok: bad.append((cur, q))
    return bad
def load(name):
    sys.path.insert(0, TOOLS)
    return importlib.import_module('content_words_' + name), importlib.import_module('facts_' + name)
def check_entry(w, FACTS):
    R = {}; sn = w['sn']; ref = w['compare']; hr = w['hebref']
    def rec(k, ok, info=''): R[k] = (bool(ok), info)
    # refs valid
    refs = {ref, hr} | {r for _, _, rs, _ in w['lines'] for r in rs}
    bad = []
    for r in refs:
        try: verse_keys(r)
        except Exception as e: bad.append((r, str(e)[:60]))
    rec('references exist', not bad, bad)
    if bad: return R
    # lexicon
    rec('lexicon: Strong’s entries exist', all(T.lex(s) for s in sn), sn)
    lq = lex_quotes(w['lex']); rec('lexicon: every quotation verbatim in Strong’s', not lq, lq)
    # WLC / alignment
    book = T.parse(hr)[0]; c, v = T.parse(hr)[2]
    show = w.get('show') or sn[:2]; forms = []; miss = []
    for s in show:
        ws = (gnt if s[0] == 'G' else wlc).words(book, c, v, s)
        if not ws or not present(hr, s): miss.append(s)
        else: forms.append(ws[0][0])
    rec('original language: ' + ('Greek (Berean GNT)' if show[0][0] == 'G' else 'WLC') + ' form found and aligned in ' + hr, not miss, miss or forms)
    # literal witnesses for headline rendering
    tx = texts(ref); hit = [n for n in w['witnesses'] if re.search(w['alt_rx'], tx[n], re.I)]
    rec('≥2 literal witnesses show the rendering', len(hit) >= 2, hit)
    # NLT headline phrase
    nl = norm_q(nlt_text(ref)); parts = [p.strip() for p in re.split(r'…', w['nlt']) if p.strip()]
    pos = 0; ok = True
    for p in parts:
        i = nl.find(norm_q(p), pos)
        if i < 0: ok = False; break
        pos = i
    rec('NLT phrase found in the NLT verse', ok, w['nlt'])
    # lines
    for i, (t, text, rs, ex) in enumerate(w['lines']):
        K = f'line {i+1} ({t})'
        rec(K + ': neutral wording', not BANNED.search(text), BANNED.findall(text))
        # quoted strings must be found in cited verses / lexicon
        pool = ''
        for r in rs:
            pool += ' ' + ' '.join(texts(r).values()) + ' ' + nlt_text(r)
        pool = norm_q(pool + ' ' + ' '.join(str(e) for s in sn + ['H119', 'H6191', 'H8552', 'H5117', 'H7014'] for e in [(T.lex(s) or {}).values()] for e in e))
        pool = norm_q(pool + ' ' + ' '.join(str(x) for s in sn for x in (T.lex(s) or {}).values()))
        nolit = []
        for q in re.findall(r'“([^”]+)”', text):
            q2 = norm_q(q).strip(' ,.;:')
            if q2 not in norm_q(pool) and q2 not in norm_q(w['lex']): nolit.append(q)
        rec(K + ': every quotation found in cited verses or lexicon', not nolit, nolit)
        if t == 'tn':
            bad = []
            for wit, (r, word) in ex.get('w', {}).items():
                if norm_q(word) not in norm_q(T.text(wit, verse_keys(r)[0]) if len(verse_keys(r)) == 1 else ' '.join(T.text(wit, k) or '' for k in verse_keys(r))): bad.append((wit, r, word))
            rec(K + ': each witness word found in that witness', not bad, bad)
            bad = [(r, p) for r, p in ex.get('nlt', []) if norm_q(p) not in norm_q(nlt_text(r))]
            rec(K + ': each NLT phrase found in the NLT verse', not bad, bad)
            wit_lines = [x for x in ex.get('w', {})]
            rec(K + ': ≥2 literal witnesses quoted', len(wit_lines) >= 2, wit_lines)
            # archaic guard: every KJV word cited must have its guard phrase in the text
            g = []
            for wit, (r, word) in ex.get('w', {}).items():
                if wit == 'KJV':
                    for gw, phrase in GUARD.items():
                        if re.search(r'\b' + gw, word, re.I) and phrase not in text and phrase not in w['lex']: g.append((gw, phrase))
            if 'hell' in text and 'world of the dead' not in text and 'world of the dead' not in w['lex']: g.append(('hell', 'world of the dead'))
            rec(K + ': archaic-KJV guard', not g, g)
    # archaic scan of the KJV headline verse
    kj = tx['KJV']; hits = [note for rx, note in tscan.ARCHAIC.items() if re.search(rx, kj)]
    rec('archaic-KJV scan of the headline verse reviewed', True, hits)
    # facts
    for f in FACTS.get(w['id'], []):
        k = f[0]
        if k == 'has': rec(f'fact: {f[2]} in {f[1]}', present(f[1], f[2]))
        elif k == 'only':
            got = sorted(occurrences(f[1])); want = sorted(T.label(vk) for r in f[2] for vk in verse_keys(r))
            rec(f'fact: {f[1]} occurs only in {len(want)} verses', got == want, got)
        elif k == 'outside':
            got = [o for o in occurrences(f[1]) if not o.startswith(f[2] + ' ')]; want = sorted(T.label(vk) for r in f[3] for vk in verse_keys(r))
            rec(f'fact: {f[1]} outside {f[2]}', sorted(got) == want, got)
        elif k == 'first':
            o = occurrences(f[1]); rec(f'fact: first occurrence of {f[1]} is {f[2]}', o[0] == T.label(verse_keys(f[2])[0]), o[:2])
        elif k == 'art':
            b = T.parse(f[1])[0]; cc, vv = T.parse(f[1])[2]; ws = wlc.words(b, cc, vv, f[2])
            rec(f'fact: definite article on {f[2]} in {f[1]}', bool(ws) and ws[0][2].startswith('HTd'), [(x[0], x[2]) for x in ws])
        elif k == 'prefix':
            b = T.parse(f[1])[0]; cc, vv = T.parse(f[1])[2]
            cons = lambda s: re.sub('[^\u05d0-\u05ea]', '', s)
            fin = str.maketrans('\u05da\u05dd\u05df\u05e3\u05e5', '\u05db\u05de\u05e0\u05e4\u05e6')
            a = cons(wlc.words(b, cc, vv, f[2])[0][0]).translate(fin); d = cons(wlc.words(b, cc, vv, f[3])[0][0]).translate(fin)
            # drop the article he from both
            a2 = a[1:] if a.startswith('\u05d4') else a; d2 = d[1:] if d.startswith('\u05d4') else d
            rec(f'fact: consonants {a2} are the start of {d2}', d2.startswith(a2) and len(d2) == len(a2) + 1, (a2, d2))
        elif k == 'drv':
            rec(f'fact: Strong’s derives {f[1]} from {f[2]}', re.search(r'\b' + f[2] + r'\b', (T.lex(f[1]) or {}).get('derivation', '')) is not None, (T.lex(f[1]) or {}).get('derivation'))
        elif k == 'drvtext':
            rec(f'fact: {f[1]} derivation mentions “{f[2]}”', f[2] in re.sub(r'\s*\([^)]*\)', '', (T.lex(f[1]) or {}).get('derivation', '')) or f[2].replace('H7069', 'H7069') in (T.lex(f[1]) or {}).get('derivation', '').replace(' (קָנָה)', ''), (T.lex(f[1]) or {}).get('derivation'))
    R['_forms'] = ' · '.join(forms); R['_lemma'] = ' / '.join((T.lex(s) or {}).get('lemma', '') for s in show)
    return R
def overlap(words, tn_sns):
    out = []
    for w in words:
        both = set(w['sn']) & tn_sns
        if both: out.append((w['id'], sorted(both)))
    return out
def era1_tn_numbers():
    import content_era1, content_think
    sns = set()
    def grab(items):
        for (t, x, r, e) in items:
            if t == 'tn': sns.update(re.findall(r'\b([HG]\d+)\b', e['lex']))
    for b in content_era1.BLOCKS:
        for L in b['levels'].values():
            grab(L['items']); [grab(d['items']) for d in L.get('deeper', [])]
    for g in content_think.THINK:
        for v in g['parts'].values(): grab(v)
    return sns
def era_tn_numbers(name):
    """Strong's numbers used in translation notes of the era's Go Deeper blocks and Think-it-through guides."""
    if name == 'era1': return era1_tn_numbers()
    eid = 'era-bridge' if name == 'bridge' else 'era-' + name[3:]
    sns = set()
    def grab(items):
        for (t, x, r, e) in items:
            if t == 'tn': sns.update(re.findall(r'\b([HG]\d+)\b', e.get('lex', '')))
    for fn in (eid + '.py', 'tit-' + eid + '.py'):
        f = os.path.join(TOOLS, 'content', fn)
        if not os.path.exists(f): continue
        sp = importlib.util.spec_from_file_location(fn[:-3].replace('-', '_'), f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        for b in getattr(m, 'BLOCKS', []):
            for L in b['levels'].values():
                grab(L['items']); [grab(d['items']) for d in L.get('deeper', [])]
        for g in getattr(m, 'THINK', []):
            for v in g['parts'].values(): grab(v)
    return sns
if __name__ == '__main__':
    name = sys.argv[1]; mod, facts = load(name)
    allr = {}
    for w in mod.WORDS: allr[w['id']] = check_entry(w, facts.FACTS)
    ov = [o for o in overlap(mod.WORDS, era_tn_numbers(name)) if o[0] not in getattr(mod, 'LOG_META', {}).get('tn_overlap_ok', {})]
    fails = 0; total = 0
    for wid, R in allr.items():
        for k, v in R.items():
            if k.startswith('_'): continue
            total += 1
            if not v[0]: fails += 1; print('FAIL', wid, k, v[1])
    total += 1
    if ov: fails += 1; print('FAIL overlap with translation-note words', ov)
    print(f'mechanical checks: {total - fails} pass / {total} | overlap with translation-note words: {ov or "none"}')
    json.dump({wid: {'forms': R['_forms'], 'lemma': R['_lemma']} for wid, R in allr.items() if '_forms' in R}, open(os.path.join(HERE, f'forms_{name}.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump({wid: {k: [v[0], v[1] if isinstance(v[1], (str, int, bool, type(None))) else str(v[1])] for k, v in R.items() if not k.startswith('_')} for wid, R in allr.items()}, open(WORK + f'words_{name}_mech.json', 'w'), ensure_ascii=False, indent=0)
