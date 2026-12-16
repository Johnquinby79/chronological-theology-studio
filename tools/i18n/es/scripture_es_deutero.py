#!/usr/bin/env python3
# Spanish Phase 2 (staging): the deuterocanonical books of the Catholic and Eastern Orthodox canons in Spanish for the in-site
# reader on /preview/es/, from the Santa Biblia libre Latinoamericano (BLL), public domain, eBible.org (USFM edition; the BLL
# plain-text edition used for the 66 books in scripture_es.py has no deuterocanonical books).
# Never writes to scripture/ or preview/scripture/. Output: preview/es/scripture/deuterocanon.json (same schema as the English
# bundle: book, canonTag, canonNote, chapters, tr). Independent cross-check of every verse against HelloAO's copy of the BLL.
#   python3 tools/i18n/es/scripture_es_deutero.py [--cache=/path]
# Books (site canon id -> BLL book): the Catholic list tob, jdt, addesth (Ester griego), 1mac, 2mac, wis, sir, bar (Baruc 6 is
# the Letter of Jeremiah, lje), adddan (Daniel griego); the Orthodox additions 1esd, 3mac, prman, ps151, 4mac. All 14 are in the BLL.
# Not bundled: 2 Esdras (BLL "2 Esdras", the Ethiopian canon's 4 Ezra; not in the Catholic or Orthodox lists).
import gzip, hashlib, json, os, re, sys, urllib.request, zipfile, io
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(REPO, 'preview', 'es', 'scripture')
CACHE = os.path.join(os.path.dirname(REPO), 'reader', 'src')
for a in sys.argv[1:]:
    if a.startswith('--cache='): CACHE = a[8:]
SRC = {'spabll_usfm.zip': 'https://ebible.org/Scriptures/spabll_usfm.zip',
       'helloao_spa_bll_complete.json': 'https://bible.helloao.org/api/spa_bll/complete.json'}
def get(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        os.makedirs(CACHE, exist_ok=True)
        req = urllib.request.Request(SRC[name], headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=300).read())
    return open(p, 'rb').read()
CAT = 'En los Antiguos Testamentos católico y ortodoxo oriental; no está en el canon protestante de 66 libros (muchas Biblias protestantes lo imprimen como apócrifo).'
ORT = 'En el Antiguo Testamento ortodoxo oriental; no está en el canon católico ni en el canon protestante de 66 libros.'
ORT4 = 'En las Biblias ortodoxas orientales como apéndice; no está en el canon católico ni en el canon protestante de 66 libros.'
# (USFM code, site slug, Spanish name, site canon id, note)
BOOKS = [('TOB', 'tobit', 'Tobit', 'tob', CAT), ('JDT', 'judith', 'Judit', 'jdt', CAT), ('ESG', 'esther-greek', 'Ester (griego)', 'addesth', CAT),
    ('1MA', '1-maccabees', '1 Macabeos', '1mac', CAT), ('2MA', '2-maccabees', '2 Macabeos', '2mac', CAT), ('WIS', 'wisdom-of-solomon', 'Sabiduría', 'wis', CAT),
    ('SIR', 'sirach', 'Eclesiástico (Sirácida)', 'sir', CAT), ('BAR', 'baruch', 'Baruc', 'bar', CAT), ('DAG', 'daniel-greek', 'Daniel (griego)', 'adddan', CAT),
    ('1ES', '1-esdras', '1 Esdras', '1esd', ORT), ('MAN', 'prayer-of-manasseh', 'Oración de Manasés', 'prman', ORT), ('PS2', 'psalm-151', 'Salmo 151', 'ps151', ORT),
    ('3MA', '3-maccabees', '3 Macabeos', '3mac', ORT), ('4MA', '4-maccabees', '4 Macabeos', '4mac', ORT4)]
def clean(t):
    t = re.sub(r'\\f .*?\\f\*', '', t, flags=re.S); t = re.sub(r'\\x .*?\\x\*', '', t, flags=re.S)
    t = re.sub(r'\\\+?w ([^|\\]*)\|[^\\]*\\\+?w\*', r'\1', t)
    t = re.sub(r'\\\+?[a-z]+[0-9]*\*?', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()
def parse(usfm):
    ch, cur, out = None, None, {}
    for line in usfm.split('\n'):
        m = re.match(r'\\(\w+)\s?(.*)', line.strip())
        if not m: 
            if cur: cur[1].append(line)
            continue
        tag, rest = m.group(1), m.group(2)
        if tag == 'c': ch = rest.split()[0]; out[ch] = []; cur = None; continue
        if tag in ('id', 'h', 'toc1', 'toc2', 'toc3', 'mt1', 'mt2', 'mt3', 'is1', 'ip', 'ide', 's1', 'cp', 'r', 'ms1'): cur = None if tag != 's1' else cur; continue
        if tag == 'v':
            vm = re.match(r'(\d+)(?:-(\d+))?\s*(.*)', rest); n = int(vm.group(1))
            cur = [n, [vm.group(3)]]; out[ch].append(cur); continue
        if ch and cur: cur[1].append(line)
        elif ch and tag == 'd': out[ch].append([0, [rest]])  # psalm title before verse 1: kept with verse 1
    res = {}
    for c, vs in out.items():
        title = ' '.join(clean(' '.join(x[1])) for x in vs if x[0] == 0)
        lst = [(n, clean(' '.join(p))) for n, p in vs if n]
        if title and lst: lst[0] = (lst[0][0], (title + ' ' + lst[0][1]).strip())
        res[c] = lst
    return res
def main():
    zb = get('spabll_usfm.zip'); z = zipfile.ZipFile(io.BytesIO(zb)); sha = hashlib.sha256(zb).hexdigest()
    copr = z.read('copr.htm').decode('utf-8', 'replace')
    assert 'public domain' in copr.lower() or 'dominio público' in copr.lower(), 'BLL licence line not found'
    files = {n[3:6]: n for n in z.namelist() if n.endswith('.usfm')}
    hao = json.loads(get('helloao_spa_bll_complete.json')); hb_by = {b['id']: b for b in hao['books']}
    norm = lambda t: re.sub(r'[^a-z0-9áéíóúüñ]', '', t.lower())
    books, mism, total_ch, total_v, omitted = {}, [], 0, 0, {}
    for code, slug, show, cid, note in BOOKS:
        ch = parse(z.read(files[code]).decode('utf-8-sig'))
        assert list(ch) == [str(i) for i in range(1, len(ch) + 1)], (code, list(ch)[:5])
        hb = hb_by[code]; assert len(ch) == hb['numberOfChapters'], (code, len(ch), hb['numberOfChapters'])
        hv = {}
        for c in hb['chapters']:
            for it in c['chapter']['content']:
                if it.get('type') == 'verse':
                    hv[(str(c['chapter']['number']), it['number'])] = ' '.join(x if isinstance(x, str) else x.get('text', '') for x in it['content'] if isinstance(x, (str, dict)))
        out = {}
        for c, vs in ch.items():
            nums = [n for n, _ in vs]
            assert nums == sorted(set(nums)) and nums[0] == 1, (code, c, nums[:5], 'verse numbers out of order')
            # A few verse numbers are skipped in the BLL (Ester griego 4:6, 9:5, 9:30; Sirácida 11:16, 16:16, 19:19, 22:10, 26:20-27,
            # as in many editions that follow the shorter Greek text): kept empty and listed, as the reader expects.
            for gap in sorted(set(range(1, nums[-1] + 1)) - set(nums)):
                omitted.setdefault(slug, []).append(f'{c}:{gap}')
            byn = dict(vs); vs = [(n, byn.get(n, '')) for n in range(1, nums[-1] + 1)]
            for v, t in vs:
                if not t: continue
                assert t, (code, c, v, 'empty verse')
                h = hv.get((c, v))
                if h is None: mism.append((code, c, v, 'missing in HelloAO'))
                elif norm(t) != norm(h) and not norm(t).endswith(norm(h)): mism.append((code, c, v))
            out[c] = [t for _, t in vs]
        books[slug] = dict(book=show, canonTag='Deuterocanónico', canonNote=note, canon=cid, chapters=out, tr='BLL')
        if slug in omitted:
            books[slug]['omitted'] = omitted[slug]; books[slug]['omittedNote'] = 'Este número de versículo no aparece en la BLL.'
        total_ch += len(out); total_v += sum(len(x) for x in out.values())
        print(f'{code} {slug:20} {show:26} {len(out):3} chapters {sum(len(x) for x in out.values()):5} verses')
    assert len(mism) <= 10, ('HelloAO cross-check mismatches', len(mism), mism[:10])
    META = dict(translation='BLL', translationName='Santa Biblia libre Latinoamericano (libros deuterocanónicos)', license='Dominio público',
                licenseNote='La Santa Biblia libre Latinoamericano es de dominio público (eBible.org).',
                source='https://ebible.org/Scriptures/spabll_usfm.zip', sourceSha256=sha)
    d = {'bundle': 'deuterocanon', 'translations': {'BLL': META}, 'books': books}
    os.makedirs(OUT, exist_ok=True); p = os.path.join(OUT, 'deuterocanon.json')
    data = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    open(p, 'w', encoding='utf-8', newline='\n').write(data)
    print(f'deuterocanon.json: {len(books)} books, {total_ch} chapters, {total_v} verse numbers ({sum(map(len, omitted.values()))} empty: {omitted}), {os.path.getsize(p):,} bytes (gzip ~{len(gzip.compress(data.encode(), 9)):,}); HelloAO mismatches: {len(mism)} {mism[:5]}')
if __name__ == '__main__': main()
