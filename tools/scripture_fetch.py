# Builds the scripture bundles for the in-site reader (staging only): preview/scripture/<bundle>.json
# Text is copied verbatim from public-domain sources; nothing is typed by hand. Counts are asserted (and the BSB and WEB are
# cross-checked against a second, independent copy), so a changed or damaged source fails the build instead of shipping wrong text.
#   python3 tools/scripture_fetch.py [--cache=/path]    (default cache: ../reader/src beside the repo)
# Sources (downloaded once into the cache):
#   BSB  https://bereanbible.com/bsb.txt  (official Berean Standard Bible text; dedicated to the public domain): all 66 books.
#        Cross-check: https://bible.helloao.org/api/BSB/complete.json (chapter and verse counts and the words of every verse).
#   WEB  https://ebible.org/Scriptures/eng-web_vpl.zip (World English Bible, ecumenical edition; public domain; eBible.org):
#        1 Maccabees, 2 Maccabees, Wisdom of Solomon. Cross-check: https://ebible.org/Scriptures/eng-web_usfm.zip (verse counts).
#   1 Enoch  R. H. Charles, The Book of Enoch (SPCK, 1917), sacred-texts.com plain text boe.txt.gz (via web.archive.org)
#   2 Enoch  W. R. Morfill & R. H. Charles, The Book of the Secrets of Enoch (1896), as reprinted in R. H. Platt,
#            The Forgotten Books of Eden (1926), sacred-texts.com plain text fbe.txt.gz (via web.archive.org)
#   3 Enoch  not included: the only public-domain English translation (H. Odeberg, 1928) exists online only as OCR mixed with its
#            critical apparatus, so no clean, verifiable text is available. Its card keeps no Read here button.
# Bundle format: {"bundle": name, "translations": {code: {...licence...}}, "books": {slug: {"book", "tr", "chapters", ...}}}
#   chapters: {"<n>": ["verse 1", "verse 2", ...]} (verse number = position) for the BSB and WEB; an empty string is a verse number
#   the translation leaves empty (the BSB omits 16 verses found only in later manuscripts; see "omitted").
#   1 Enoch: "format": "paragraphs", chapters {"<n>": [{"t": text, "part"?: true}]}; 2 Enoch: chapters {"<n>": [{"v": label, "t": text}]}.
import gzip, hashlib, io, json, os, re, sys, urllib.request, zipfile
TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
OUT = os.path.join(REPO, 'preview', 'scripture')
CACHE = os.path.join(os.path.dirname(REPO), 'reader', 'src')
for a in sys.argv[1:]:
    if a.startswith('--cache='): CACHE = a[8:]
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)
SRC = {
    'bsb.txt': 'https://bereanbible.com/bsb.txt',
    'helloao_bsb_complete.json': 'https://bible.helloao.org/api/BSB/complete.json',
    'eng-web_vpl.zip': 'https://ebible.org/Scriptures/eng-web_vpl.zip',
    'eng-web_usfm.zip': 'https://ebible.org/Scriptures/eng-web_usfm.zip',
    'boe.txt.gz': 'https://web.archive.org/web/2024id_/https://sacred-texts.com/bib/boe/boe.txt.gz',
    'fbe.txt.gz': 'https://web.archive.org/web/2024id_/https://sacred-texts.com/bib/fbe/fbe.txt.gz',
}
def get(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        req = urllib.request.Request(SRC[name], headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=180).read())
    raw = open(p, 'rb').read()
    if name.endswith('.gz'): raw = gzip.decompress(raw)
    return raw, hashlib.sha256(raw).hexdigest()
ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100}
def roman(s):
    n = 0
    for i, ch in enumerate(s):
        v = ROMAN[ch]; n += -v if i + 1 < len(s) and ROMAN[s[i + 1]] > v else v
    return n
BOOKS, TRANSLATIONS = {}, {}
def write(slug, d):  # collects one book; the bundles are written at the end
    meta = {k: d.pop(k) for k in ('translation', 'translationName', 'license', 'licenseNote', 'source', 'sourceSha256') if k in d}
    code = meta['translation']
    if code in TRANSLATIONS: assert TRANSLATIONS[code] == meta, code
    TRANSLATIONS[code] = meta
    d['tr'] = code; d.pop('canonTag', None) if d.get('canonTag') is None else None
    BOOKS[slug] = d
    nv = sum(len(c) for c in d['chapters'].values())
    print(f'{slug:22} {len(d["chapters"]):4} chapters  {nv:5} {"paragraphs" if d.get("format") == "paragraphs" else "verses"}')
    return nv

# ---------- BSB: all 66 books (1,189 chapters)
raw, sha = get('bsb.txt'); txt = raw.decode('utf-8-sig')
assert 'dedicated to the public domain' in txt
BSB_META = dict(translation='BSB', translationName='Berean Standard Bible', license='Public Domain',
                licenseNote='The Berean Standard Bible text has been dedicated to the public domain.',
                source='https://bereanbible.com/bsb.txt', sourceSha256=sha)
# (name in bsb.txt, slug, name shown in the reader). The reader uses the plan's names "Psalms" and "Song of Songs".
BSB_BOOKS = [('Genesis', 'genesis', 'Genesis'), ('Exodus', 'exodus', 'Exodus'), ('Leviticus', 'leviticus', 'Leviticus'), ('Numbers', 'numbers', 'Numbers'),
    ('Deuteronomy', 'deuteronomy', 'Deuteronomy'), ('Joshua', 'joshua', 'Joshua'), ('Judges', 'judges', 'Judges'), ('Ruth', 'ruth', 'Ruth'),
    ('1 Samuel', '1-samuel', '1 Samuel'), ('2 Samuel', '2-samuel', '2 Samuel'), ('1 Kings', '1-kings', '1 Kings'), ('2 Kings', '2-kings', '2 Kings'),
    ('1 Chronicles', '1-chronicles', '1 Chronicles'), ('2 Chronicles', '2-chronicles', '2 Chronicles'), ('Ezra', 'ezra', 'Ezra'), ('Nehemiah', 'nehemiah', 'Nehemiah'),
    ('Esther', 'esther', 'Esther'), ('Job', 'job', 'Job'), ('Psalm', 'psalms', 'Psalms'), ('Proverbs', 'proverbs', 'Proverbs'), ('Ecclesiastes', 'ecclesiastes', 'Ecclesiastes'),
    ('Song of Solomon', 'song-of-songs', 'Song of Songs'), ('Isaiah', 'isaiah', 'Isaiah'), ('Jeremiah', 'jeremiah', 'Jeremiah'), ('Lamentations', 'lamentations', 'Lamentations'),
    ('Ezekiel', 'ezekiel', 'Ezekiel'), ('Daniel', 'daniel', 'Daniel'), ('Hosea', 'hosea', 'Hosea'), ('Joel', 'joel', 'Joel'), ('Amos', 'amos', 'Amos'), ('Obadiah', 'obadiah', 'Obadiah'),
    ('Jonah', 'jonah', 'Jonah'), ('Micah', 'micah', 'Micah'), ('Nahum', 'nahum', 'Nahum'), ('Habakkuk', 'habakkuk', 'Habakkuk'), ('Zephaniah', 'zephaniah', 'Zephaniah'),
    ('Haggai', 'haggai', 'Haggai'), ('Zechariah', 'zechariah', 'Zechariah'), ('Malachi', 'malachi', 'Malachi'), ('Matthew', 'matthew', 'Matthew'), ('Mark', 'mark', 'Mark'),
    ('Luke', 'luke', 'Luke'), ('John', 'john', 'John'), ('Acts', 'acts', 'Acts'), ('Romans', 'romans', 'Romans'), ('1 Corinthians', '1-corinthians', '1 Corinthians'),
    ('2 Corinthians', '2-corinthians', '2 Corinthians'), ('Galatians', 'galatians', 'Galatians'), ('Ephesians', 'ephesians', 'Ephesians'), ('Philippians', 'philippians', 'Philippians'),
    ('Colossians', 'colossians', 'Colossians'), ('1 Thessalonians', '1-thessalonians', '1 Thessalonians'), ('2 Thessalonians', '2-thessalonians', '2 Thessalonians'),
    ('1 Timothy', '1-timothy', '1 Timothy'), ('2 Timothy', '2-timothy', '2 Timothy'), ('Titus', 'titus', 'Titus'), ('Philemon', 'philemon', 'Philemon'), ('Hebrews', 'hebrews', 'Hebrews'),
    ('James', 'james', 'James'), ('1 Peter', '1-peter', '1 Peter'), ('2 Peter', '2-peter', '2 Peter'), ('1 John', '1-john', '1 John'), ('2 John', '2-john', '2 John'),
    ('3 John', '3-john', '3 John'), ('Jude', 'jude', 'Jude'), ('Revelation', 'revelation', 'Revelation')]
bsb = {}
for line in txt.split('\n'):
    m = re.match(r'^(.+?) (\d+):(\d+)\t(.*?)\s*$', line)
    if m: bsb.setdefault(m[1], {}).setdefault(m[2], []).append((int(m[3]), m[4]))
assert list(bsb) == [x[0] for x in BSB_BOOKS], list(bsb)
# Independent cross-check: HelloAO's BSB (built from the BSB USFM). Same chapters, same verse numbers, same words in every verse.
# Its copy leaves out the 16 verse numbers the BSB leaves empty, and has two known faults of its own (Gen 35:18 has a stray "vvv";
# Hab 3:19 drops the BSB's closing "For the choirmaster. With stringed instruments.").
hao = json.loads(get('helloao_bsb_complete.json')[0])
assert [b['commonName'] for b in hao['books']][18] == 'Psalms' and len(hao['books']) == 66
HAO_FAULTS = {('Genesis', '35', 18), ('Habakkuk', '3', 19)}
norm = lambda t: re.sub(r'[^a-z0-9]', '', t.lower())
OMITTED, total_ch, total_v = {}, 0, 0
for (name, slug, show), hb in zip(BSB_BOOKS, hao['books']):
    ch = bsb[name]
    assert list(ch) == [str(i) for i in range(1, len(ch) + 1)] and len(ch) == hb['numberOfChapters'], name
    hv = {}
    for c in hb['chapters']:
        for it in c['chapter']['content']:
            if it.get('type') == 'verse':
                hv[(str(c['chapter']['number']), it['number'])] = ' '.join(x if isinstance(x, str) else x.get('text', '') for x in it['content'])
    out = {}
    for c, vs in ch.items():
        assert [v for v, _ in vs] == list(range(1, len(vs) + 1)), (name, c)
        for v, t in vs:
            if not t:
                assert (c, v) not in hv, (name, c, v); OMITTED.setdefault(slug, []).append(f'{c}:{v}')
            elif (name, c, v) not in HAO_FAULTS:
                assert norm(t) == norm(hv[(c, v)]), (name, c, v)
        out[c] = [t for _, t in vs]
    assert sum(len(x) for x in out.values()) - len(OMITTED.get(slug, [])) == hb['totalNumberOfVerses'], name
    d = dict(book=show, **BSB_META, chapters=out)
    if slug in OMITTED:
        d['omitted'] = OMITTED[slug]
        d['omittedNote'] = 'This verse number is left empty in the BSB: its words are found in later manuscripts but not in the earliest ones.'
    total_ch += len(out); total_v += write(slug, d)
assert total_ch == 1189 and total_v == 31102 and sum(len(x) for x in OMITTED.values()) == 16, (total_ch, total_v)
print('BSB: 66 books, 1,189 chapters, 31,102 verse numbers (16 left empty by the BSB), cross-checked against HelloAO')

# ---------- WEB: deuterocanonical books in the plan (1 Maccabees, 2 Maccabees, Wisdom of Solomon)
get('eng-web_vpl.zip')
vpl = zipfile.ZipFile(os.path.join(CACHE, 'eng-web_vpl.zip')).read('eng-web_vpl.txt')
vsha = hashlib.sha256(vpl).hexdigest(); vpl = vpl.decode('utf-8-sig')
get('eng-web_usfm.zip'); UZ = zipfile.ZipFile(os.path.join(CACHE, 'eng-web_usfm.zip'))
assert 'Public Domain' in UZ.read('copr.htm').decode('utf-8')
WEB_META = dict(translation='WEB', translationName='World English Bible (ecumenical edition with the deuterocanonical books)', license='Public Domain',
                licenseNote='The World English Bible is in the public domain ("World English Bible" is a trademark of eBible.org).',
                source='https://ebible.org/Scriptures/eng-web_vpl.zip (eng-web_vpl.txt)', sourceSha256=vsha)
WEB_BOOKS = [('1MA', '52-1MAeng-web.usfm', '1-maccabees', '1 Maccabees', 16, 924), ('2MA', '53-2MAeng-web.usfm', '2-maccabees', '2 Maccabees', 15, 555),
             ('WIS', '45-WISeng-web.usfm', 'wisdom-of-solomon', 'Wisdom of Solomon', 19, 436)]
for code, ufile, slug, show, nch, nverses in WEB_BOOKS:
    ch = {}
    for line in vpl.split('\n'):
        m = re.match(r'^' + code + r' (\d+):(\d+) (.*?)\s*$', line)
        if m: ch.setdefault(m[1], []).append((int(m[2]), m[3]))
    assert list(ch) == [str(i) for i in range(1, nch + 1)], code
    for c, vs in ch.items(): assert [v for v, _ in vs] == list(range(1, len(vs) + 1)) and all(t for _, t in vs), (code, c)
    # cross-check the verse numbers against the USFM edition of the same text
    u = UZ.read(ufile).decode('utf-8'); uc = {}
    parts = re.split(r'\\c (\d+)\s', u)
    for i in range(1, len(parts), 2): uc[parts[i]] = len(re.findall(r'\\v (\d+)\s', parts[i + 1]))
    assert {c: len(vs) for c, vs in ch.items()} == uc, (code, uc)
    out = {c: [t for _, t in vs] for c, vs in ch.items()}
    assert write(slug, dict(book=show, **WEB_META, canonTag='Deuterocanonical',
        canonNote='In the Catholic and Eastern Orthodox Old Testaments; not in the 66-book Protestant canon (printed by many Protestant Bibles as Apocrypha).',
        chapters=out)) == nverses, code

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

# ---------- bundles: each book appears once; the reader fetches a bundle only when a passage in it is opened
BUNDLES = [
    ('pentateuch-1', ['genesis', 'exodus']),
    ('pentateuch-2', ['leviticus', 'numbers', 'deuteronomy']),
    ('history-1', ['joshua', 'judges', 'ruth', '1-samuel', '2-samuel']),
    ('history-2', ['1-kings', '2-kings', '1-chronicles', '2-chronicles', 'ezra', 'nehemiah', 'esther']),
    ('wisdom', ['job', 'psalms', 'proverbs', 'ecclesiastes', 'song-of-songs']),
    ('major-prophets', ['isaiah', 'jeremiah', 'lamentations', 'ezekiel', 'daniel']),
    ('minor-prophets', ['hosea', 'joel', 'amos', 'obadiah', 'jonah', 'micah', 'nahum', 'habakkuk', 'zephaniah', 'haggai', 'zechariah', 'malachi']),
    ('gospels-acts', ['matthew', 'mark', 'luke', 'john', 'acts']),
    ('epistles-revelation', ['romans', '1-corinthians', '2-corinthians', 'galatians', 'ephesians', 'philippians', 'colossians', '1-thessalonians', '2-thessalonians',
                             '1-timothy', '2-timothy', 'titus', 'philemon', 'hebrews', 'james', '1-peter', '2-peter', '1-john', '2-john', '3-john', 'jude', 'revelation']),
    ('deuterocanon', ['1-maccabees', '2-maccabees', 'wisdom-of-solomon']),
    ('extra-canonical', ['1-enoch', '2-enoch']),
]
listed = [b for _, bs in BUNDLES for b in bs]
assert sorted(listed) == sorted(BOOKS) and len(listed) == len(set(listed)) == 71, (len(listed), set(BOOKS) ^ set(listed))
INDEX = {}
for name, slugs in BUNDLES:
    books = {sl: BOOKS[sl] for sl in slugs}
    trs = sorted({b['tr'] for b in books.values()})
    d = {'bundle': name, 'translations': {t: TRANSLATIONS[t] for t in trs}, 'books': books}
    p = os.path.join(OUT, name + '.json')
    data = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    open(p, 'w', encoding='utf-8', newline='\n').write(data)
    gz = len(gzip.compress(data.encode('utf-8'), 9))
    print(f'{name + ".json":26} {len(slugs):2} books {sum(len(b["chapters"]) for b in books.values()):4} chapters  {os.path.getsize(p):9,} bytes  (gzip ~{gz:,})')
    for sl in slugs: INDEX[sl] = [name, BOOKS[sl]['book'], len(BOOKS[sl]['chapters'])]
print('book index for tools/reader.js:', json.dumps(INDEX, ensure_ascii=False)[:200], '...')
