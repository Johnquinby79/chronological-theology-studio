# Builds the per-book scripture JSON for the in-site reader prototype (staging only): preview/scripture/<slug>.json
# Text is copied verbatim from public-domain sources; nothing is typed by hand. Counts are asserted, so a changed
# or damaged source fails the build instead of shipping wrong text.
#   python3 tools/scripture_fetch.py [--cache=/path]    (default cache: ../reader/src beside the repo)
# Sources (downloaded once into the cache):
#   BSB  https://bereanbible.com/bsb.txt  (official Berean Standard Bible text; dedicated to the public domain)
#   1 Enoch  R. H. Charles, The Book of Enoch (SPCK, 1917), sacred-texts.com plain text boe.txt.gz (via web.archive.org)
#   2 Enoch  W. R. Morfill & R. H. Charles, The Book of the Secrets of Enoch (1896), as reprinted in R. H. Platt,
#            The Forgotten Books of Eden (1926), sacred-texts.com plain text fbe.txt.gz (via web.archive.org)
import gzip, hashlib, json, os, re, sys, urllib.request
TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
OUT = os.path.join(REPO, 'preview', 'scripture')
CACHE = os.path.join(os.path.dirname(REPO), 'reader', 'src')
for a in sys.argv[1:]:
    if a.startswith('--cache='): CACHE = a[8:]
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)
SRC = {
    'bsb.txt': 'https://bereanbible.com/bsb.txt',
    'boe.txt.gz': 'https://web.archive.org/web/2024id_/https://sacred-texts.com/bib/boe/boe.txt.gz',
    'fbe.txt.gz': 'https://web.archive.org/web/2024id_/https://sacred-texts.com/bib/fbe/fbe.txt.gz',
}
def get(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        req = urllib.request.Request(SRC[name], headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=120).read())
    raw = open(p, 'rb').read()
    if name.endswith('.gz'): raw = gzip.decompress(raw)
    return raw, hashlib.sha256(raw).hexdigest()
ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100}
def roman(s):
    n = 0
    for i, ch in enumerate(s):
        v = ROMAN[ch]; n += -v if i + 1 < len(s) and ROMAN[s[i + 1]] > v else v
    return n
def write(slug, d):
    p = os.path.join(OUT, slug + '.json')
    open(p, 'w', encoding='utf-8', newline='\n').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
    nv = sum(len(c) for c in d['chapters'].values())
    print(f'{slug}.json  {len(d["chapters"])} chapters  {nv} {"paragraphs" if d.get("format") == "paragraphs" else "verses"}  {os.path.getsize(p):,} bytes')
    return nv

# ---------- BSB (Genesis, Job)
raw, sha = get('bsb.txt'); txt = raw.decode('utf-8-sig')
assert 'dedicated to the public domain' in txt
BSB_META = dict(translation='BSB', translationName='Berean Standard Bible', license='Public Domain',
                licenseNote='The Berean Standard Bible text has been dedicated to the public domain.',
                source='https://bereanbible.com/bsb.txt', sourceSha256=sha)
EXPECT = {'Genesis': (50, 1533), 'Job': (42, 1070)}
for book, slug in (('Genesis', 'genesis'), ('Job', 'job')):
    ch = {}
    for line in txt.split('\n'):
        m = re.match(r'^' + book + r' (\d+):(\d+)\t(.*?)\s*$', line)
        if m: ch.setdefault(m[1], []).append({'v': int(m[2]), 't': m[3]})
    assert list(ch) == [str(i) for i in range(1, EXPECT[book][0] + 1)], book
    for c, vs in ch.items(): assert [x['v'] for x in vs] == list(range(1, len(vs) + 1)), (book, c)
    assert all(x['t'] for vs in ch.values() for x in vs)
    nv = write(slug, dict(book=book, **BSB_META, canonTag=None, chapters=ch))
    assert nv == EXPECT[book][1], (book, nv)

# ---------- shared clean-up for the sacred-texts plain-text files
def clean_lines(lines, footer):
    out = []
    for l in lines:
        if footer in l: continue
        l = re.sub(r'\s*\[p\. [^\]]+\]', '', l).replace('\t', ' ')
        l = re.sub(r'\s*\[\*\d+\]', '', l)
        out.append(l.rstrip())
    return out
def verses_from(text, pat):
    """Split a chapter on printed verse numbers. Text before the first number is verse 1 (as printed)."""
    parts = re.split(pat, text)
    vs = []
    head = parts[0].strip()
    if head: vs.append({'v': 1, 't': head})
    for i in range(1, len(parts), 3):
        num, let, body = parts[i], parts[i + 1], parts[i + 2].strip()
        label = int(num) if not let else num + let
        vs.append({'v': label, 't': body})
    return vs
def tidy(t):
    t = re.sub(r'[ \u00a0]+', ' ', t)
    t = re.sub(r' *\n *', '\n', t)
    t = re.sub(r'\n{2,}', '\n', t)
    return t.strip()

# ---------- 1 Enoch (R. H. Charles, 1917)
raw, sha = get('boe.txt.gz'); txt = raw.decode('latin-1')
assert 'R. H. CHARLES' in txt and '[1917]' in txt and 'public domain' in txt
L = clean_lines(txt.split('\n'), 'The Book of Enoch, by R.H. Charles, [1917]')
starts = [i for i, l in enumerate(L) if re.match(r'^ ?CHAPTER [IVXLC]+\.?$', l.strip(), re.I)]
assert len(starts) == 109, len(starts)  # chapter XCI is printed in two parts; one LXXVII is a typo for LXXVIII  # 108 chapters; XCI and (by a printed typo) LXXVII appear twice
# Printed typo: the second "CHAPTER LXXVII." is chapter LXXVIII (its heading reads "LXXVIII. The Sun and Moon...").
nums = []
for k, i in enumerate(starts):
    n = roman(re.search(r'([IVXLC]+)', re.split('CHAPTER', L[i], flags=re.I)[1])[1])
    if n == 77 and 77 in nums: n = 78
    nums.append(n)
# Charles prints 92, 91:1-11 & 18-19, 93, 91:12-17 (his rearrangement); 91 appears twice and is merged in verse order below.
assert sorted(set(nums)) == list(range(1, 109)), [n for n in range(1, 109) if n not in nums]
SECTION_RX = re.compile(r'^\(?[IVXLC]+[\.\-–]|^[A-Z][A-Z \-]{6,}\.?$|^(The Parables|Jerusalem and the Mountains|The Lot of the Apostates|Quaking of Heaven)')
ch1 = {}
for k, i in enumerate(starts):
    end = starts[k + 1] if k + 1 < len(starts) else len(L)
    body = L[i + 1:end]
    # drop the editor's section headings printed between chapters (they sit just before the next CHAPTER line)
    while body and (not body[-1].strip() or SECTION_RX.match(body[-1].strip())): body.pop()
    if k + 1 == len(starts):  # last chapter: stop at the end of the book text
        body = body[:next((j for j, l in enumerate(body) if re.match(r'^(INDEX|APPENDIX|THE END)', l.strip())), len(body))]
    # Paragraphs and poetry stanzas as printed (blank lines separate them; poetry keeps its line breaks).
    paras, cur = [], []
    for l in body + ['']:
        if l.strip(): cur.append(l.strip())
        elif cur: paras.append('\n'.join(cur)); cur = []
    merged = []
    for t in paras:  # rejoin a paragraph split only by a page break ("...showed to me, and" / "their positions...")
        if merged and not re.search(r'[.:;!?\'"\)\]\u2309]$', merged[-1]) and re.match(r'[a-z]', t): merged[-1] += ' ' + t
        else: merged.append(t)
    items = [{'t': tidy(t.replace('[[[[', '\u2308\u2308').replace(']]]]', '\u2309\u2309').replace('[[', '\u2308').replace(']]', '\u2309'))} for t in merged]
    assert items and all(x['t'] for x in items), nums[k]
    if str(nums[k]) in ch1: items[0]['part'] = True   # second printed part of a chapter (Charles's rearrangement of 91)
    ch1.setdefault(str(nums[k]), []).extend(items)
ch1 = {str(n): ch1[str(n)] for n in range(1, 109)}
# 91: Charles prints 91:1-11 & 18-19 after 92, and 91:12-17 after 93; both parts are kept, in that printed order.
ENOCH1_NOTE = ("R. H. Charles's 1917 translation from the Ethiopic. His brackets are kept: \u2308 \u2309 words found in the Greek (Gizeh) text but not the Ethiopic; "
               "\u2308\u2308 \u2309\u2309 words in the Ethiopic but not the Greek; [ ] interpolations; ( ) words supplied by the editor; < > restored words; + + a corrupt text; . . . lost words. "
               "Verse numbers are shown inside the text exactly as Charles printed them, including his split and reordered verses (e.g. 5:6a\u20137c). Charles prints chapters 91\u201393 in the order 92, 91:1\u201311 and 18\u201319, 93, 91:12\u201317; both parts of chapter 91 are shown under chapter 91.")
nv = write('1-enoch', dict(book='1 Enoch', translation='R. H. Charles (1917)', translationName='The Book of Enoch, translated by R. H. Charles (SPCK, 1917)',
                          license='Public Domain', licenseNote='Published in 1917; in the public domain in the United States.',
                          source='https://sacred-texts.com/bib/boe/ (plain text boe.txt.gz, via web.archive.org)', sourceSha256=sha,
                          canonTag='Extra-Canonical', canonNote='Canonical in the Ethiopian Orthodox Tewahedo Church; not in the Protestant, Catholic or Eastern Orthodox canons.',
                          textNote=ENOCH1_NOTE, format='paragraphs', chapters=ch1))

# ---------- 2 Enoch (Morfill & Charles, 1896; Platt 1926 reprint)
raw, sha = get('fbe.txt.gz'); txt = raw.decode('latin-1')
assert 'Rutherford H. Platt' in txt and '[1926]' in txt
a = txt.index('THE BOOK OF THE SECRETS OF ENOCH.'); b = txt.index('THE PSALMS OF SOLOMON', a)
L = clean_lines(txt[a:b].split('\n'), 'The Forgotten Books of Eden, by Rutherford H. Platt')
starts = [i for i, l in enumerate(L) if re.fullmatch(r'[IVXLC]+\.', l.strip())]
assert len(starts) == 68, len(starts)  # printed "XLIV." for LXIV is a typo: chapters are numbered by sequence and checked here
for k, i in enumerate(starts):
    n = roman(L[i].strip()[:-1]); assert n == k + 1 or (k + 1 == 64 and L[i].strip() == 'XLIV.'), (k, L[i])
ch2, summ, irregular = {}, {}, []
for k, i in enumerate(starts):
    end = starts[k + 1] if k + 1 < len(starts) else len(L)
    body = [l for l in L[i + 1:end] if l.strip()]
    has_summary = body[0].startswith(' ')   # Platt's italic chapter summary (editorial; indented in the source), shown as a heading
    if has_summary: summ[str(k + 1)] = body[0].strip()
    text = '\n'.join(body[1:] if has_summary else body)
    vs = verses_from(text, r'(?:(?<=^)|(?<=\n))(\d{1,3})()\.?\s')
    for x in vs: x['t'] = tidy(x['t']).replace('\n', ' ')
    ks = [x['v'] for x in vs]
    if ks != list(range(1, len(ks) + 1)): irregular.append((k + 1, ks))
    ch2[str(k + 1)] = vs
nv = write('2-enoch', dict(book='2 Enoch', translation='Morfill & Charles (1896)', translationName='The Book of the Secrets of Enoch, translated by W. R. Morfill, edited by R. H. Charles (1896), as reprinted in R. H. Platt, The Forgotten Books of Eden (1926)',
                          license='Public Domain', licenseNote='Translation published in 1896; the 1926 reprint is in the public domain in the United States.',
                          source='https://sacred-texts.com/bib/fbe/ (plain text fbe.txt.gz, via web.archive.org)', sourceSha256=sha,
                          canonTag='Extra-Canonical', canonNote='Not in the canon of any church; preserved in Old Church Slavonic.',
                          textNote='This 1896 translation has 68 chapters. The plan counts 73 because modern editions add an appendix on Melchizedek (chapters 69\u201373), which this public-domain translation does not include. Chapter summaries are the 1926 editor\u2019s.',
                          chapterSummaries=summ, chapters=ch2))
print('2 Enoch verse numbering as printed, irregular chapters:', irregular)
