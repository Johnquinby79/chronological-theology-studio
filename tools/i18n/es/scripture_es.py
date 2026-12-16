#!/usr/bin/env python3
# Spanish Phase 1 (staging): builds the Spanish scripture bundles for the in-site reader on /preview/es/ from the
# Santa Biblia libre Latinoamericano (BLL), public domain, eBible.org. Only the 66 canonical books; the deuterocanonical and
# extra-canonical bundles stay the English ones in scripture/ (the Spanish page loads those from ../scripture/).
# Never writes to scripture/ or preview/scripture/. Output: preview/es/scripture/<bundle>.json, same schema as tools/scripture_fetch.py.
#   python3 tools/i18n/es/scripture_es.py [--cache=/path]   (default cache: ../reader/src beside the repo)
# Checks: 66 books, 1,189 chapters, 31,103 verse numbers (Romans doxology at 14:24-26, see below), chapter and verse numbering in order, every verse non-empty or listed,
# and an independent cross-check of every verse against HelloAO's copy of the same translation (bible.helloao.org/api/spa_bll).
import gzip, hashlib, json, os, re, sys, urllib.request, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(REPO, 'preview', 'es', 'scripture')
CACHE = os.path.join(os.path.dirname(REPO), 'reader', 'src')
for a in sys.argv[1:]:
    if a.startswith('--cache='): CACHE = a[8:]
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)
SRC = {
    'spabll_vpl.zip': 'https://ebible.org/Scriptures/spabll_vpl.zip',
    'helloao_spa_bll_complete.json': 'https://bible.helloao.org/api/spa_bll/complete.json',
}
def get(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        req = urllib.request.Request(SRC[name], headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=300).read())
    return open(p, 'rb').read()

# (eBible code, slug used by the site, Spanish name shown in the reader)
BOOKS_ES = [('GEN', 'genesis', 'Génesis'), ('EXO', 'exodus', 'Éxodo'), ('LEV', 'leviticus', 'Levítico'), ('NUM', 'numbers', 'Números'),
    ('DEU', 'deuteronomy', 'Deuteronomio'), ('JOS', 'joshua', 'Josué'), ('JDG', 'judges', 'Jueces'), ('RUT', 'ruth', 'Rut'),
    ('1SA', '1-samuel', '1 Samuel'), ('2SA', '2-samuel', '2 Samuel'), ('1KI', '1-kings', '1 Reyes'), ('2KI', '2-kings', '2 Reyes'),
    ('1CH', '1-chronicles', '1 Crónicas'), ('2CH', '2-chronicles', '2 Crónicas'), ('EZR', 'ezra', 'Esdras'), ('NEH', 'nehemiah', 'Nehemías'),
    ('EST', 'esther', 'Ester'), ('JOB', 'job', 'Job'), ('PSA', 'psalms', 'Salmos'), ('PRO', 'proverbs', 'Proverbios'), ('ECC', 'ecclesiastes', 'Eclesiastés'),
    ('SOL', 'song-of-songs', 'Cantares'), ('ISA', 'isaiah', 'Isaías'), ('JER', 'jeremiah', 'Jeremías'), ('LAM', 'lamentations', 'Lamentaciones'),
    ('EZE', 'ezekiel', 'Ezequiel'), ('DAN', 'daniel', 'Daniel'), ('HOS', 'hosea', 'Oseas'), ('JOE', 'joel', 'Joel'), ('AMO', 'amos', 'Amós'), ('OBA', 'obadiah', 'Abdías'),
    ('JON', 'jonah', 'Jonás'), ('MIC', 'micah', 'Miqueas'), ('NAH', 'nahum', 'Nahúm'), ('HAB', 'habakkuk', 'Habacuc'), ('ZEP', 'zephaniah', 'Sofonías'),
    ('HAG', 'haggai', 'Hageo'), ('ZEC', 'zechariah', 'Zacarías'), ('MAL', 'malachi', 'Malaquías'), ('MAT', 'matthew', 'Mateo'), ('MAR', 'mark', 'Marcos'),
    ('LUK', 'luke', 'Lucas'), ('JOH', 'john', 'Juan'), ('ACT', 'acts', 'Hechos'), ('ROM', 'romans', 'Romanos'), ('1CO', '1-corinthians', '1 Corintios'),
    ('2CO', '2-corinthians', '2 Corintios'), ('GAL', 'galatians', 'Gálatas'), ('EPH', 'ephesians', 'Efesios'), ('PHI', 'philippians', 'Filipenses'),
    ('COL', 'colossians', 'Colosenses'), ('1TH', '1-thessalonians', '1 Tesalonicenses'), ('2TH', '2-thessalonians', '2 Tesalonicenses'),
    ('1TI', '1-timothy', '1 Timoteo'), ('2TI', '2-timothy', '2 Timoteo'), ('TIT', 'titus', 'Tito'), ('PHM', 'philemon', 'Filemón'), ('HEB', 'hebrews', 'Hebreos'),
    ('JAM', 'james', 'Santiago'), ('1PE', '1-peter', '1 Pedro'), ('2PE', '2-peter', '2 Pedro'), ('1JO', '1-john', '1 Juan'), ('2JO', '2-john', '2 Juan'),
    ('3JO', '3-john', '3 Juan'), ('JUD', 'jude', 'Judas'), ('REV', 'revelation', 'Apocalipsis')]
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
]

def main():
    z = zipfile.ZipFile(__import__('io').BytesIO(get('spabll_vpl.zip')))
    about = z.read('spabll_about.htm').decode('utf-8', 'replace')
    assert 'Public Domain' in about or 'public domain' in about, 'BLL licence line not found'
    raw = z.read('spabll_vpl.txt'); sha = hashlib.sha256(raw).hexdigest()
    META = dict(translation='BLL', translationName='Santa Biblia libre Latinoamericano', license='Dominio público',
                licenseNote='La Santa Biblia libre Latinoamericano es de dominio público (eBible.org).',
                source='https://ebible.org/Scriptures/spabll_vpl.zip', sourceSha256=sha)
    vpl = {}
    for line in raw.decode('utf-8-sig').split('\n'):
        m = re.match(r'^([1-4A-Z]{3}) (\d+):(\d+) ?(.*?)\s*$', line)
        if m: vpl.setdefault(m[1], {}).setdefault(m[2], []).append((int(m[3]), m[4]))
    codes = [c for c, _, _ in BOOKS_ES]
    assert all(c in vpl for c in codes), [c for c in codes if c not in vpl]
    hao = json.loads(get('helloao_spa_bll_complete.json'))
    hb_by = {b['id']: b for b in hao['books']}
    norm = lambda t: re.sub(r'[^a-z0-9áéíóúüñ]', '', t.lower())
    BOOKS, total_ch, total_v, empty, mism = {}, 0, 0, {}, []
    for code, slug, show in BOOKS_ES:
        ch = vpl[code]
        assert list(ch) == [str(i) for i in range(1, len(ch) + 1)], (code, 'chapters out of order')
        hcode = {'EZE': 'EZK', 'JOE': 'JOL', 'NAH': 'NAM', 'SOL': 'SNG', 'MAR': 'MRK', 'JOH': 'JHN', 'PHI': 'PHP', 'JAM': 'JAS', '1JO': '1JN', '2JO': '2JN', '3JO': '3JN'}.get(code, code)
        hb = hb_by[hcode]
        assert len(ch) == hb['numberOfChapters'], (code, len(ch), hb['numberOfChapters'])
        hv = {}
        for c in hb['chapters']:
            for it in c['chapter']['content']:
                if it.get('type') == 'verse':
                    hv[(str(c['chapter']['number']), it['number'])] = ' '.join(x if isinstance(x, str) else x.get('text', '') for x in it['content'] if isinstance(x, (str, dict)))
        out = {}
        for c, vs in ch.items():
            assert [v for v, _ in vs] == list(range(1, len(vs) + 1)), (code, c, 'verse numbers out of order')
            for v, t in vs:
                if not t: empty.setdefault(slug, []).append(f'{c}:{v}')
                # HelloAO keeps a psalm's title as a separate heading; the BLL text file puts it at the start of verse 1.
                elif (c, v) in hv and norm(t) != norm(hv[(c, v)]) and not (code == 'PSA' and norm(t).endswith(norm(hv[(c, v)]))): mism.append((code, c, v))
                elif (c, v) not in hv: mism.append((code, c, v, 'missing in HelloAO'))
            out[c] = [t for _, t in vs]
        d = dict(book=show, chapters=out, tr='BLL')
        if slug in empty:
            d['omitted'] = empty[slug]; d['omittedNote'] = 'Este número de versículo queda vacío en la BLL.'
        BOOKS[slug] = d; total_ch += len(out); total_v += sum(len(x) for x in out.values())
    assert total_ch == 1189, total_ch
    # The BLL follows the Byzantine order in Romans: the closing doxology is Romans 14:24-26 (not 16:25-27), and 16:25 is left empty.
    # So it has 31,103 verse numbers (one empty) where the BSB has 31,102.
    assert total_v == 31103 and len(BOOKS['romans']['chapters']['14']) == 26 and len(BOOKS['romans']['chapters']['16']) == 25, total_v
    assert len(mism) <= 5, ('HelloAO cross-check mismatches', len(mism), mism[:10])
    INDEX = {}
    for name, slugs in BUNDLES:
        books = {sl: BOOKS[sl] for sl in slugs}
        d = {'bundle': name, 'translations': {'BLL': META}, 'books': books}
        p = os.path.join(OUT, name + '.json')
        data = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        open(p, 'w', encoding='utf-8', newline='\n').write(data)
        print(f'{name + ".json":26} {len(slugs):2} books {sum(len(b["chapters"]) for b in books.values()):4} chapters  {os.path.getsize(p):9,} bytes  (gzip ~{len(gzip.compress(data.encode("utf-8"), 9)):,})')
        for sl in slugs: INDEX[sl] = BOOKS[sl]['book']
    print(f'BLL: 66 books, {total_ch:,} chapters, {total_v:,} verse numbers; empty verse numbers: {sum(len(x) for x in empty.values())}; HelloAO mismatches: {len(mism)} {mism[:5]}')
    return INDEX

if __name__ == '__main__':
    main()
