#!/usr/bin/env python3
# Brazilian Portuguese staging: builds the Portuguese scripture bundles for the in-site reader on /preview/pt/
# from the Bíblia Livre (BLIVRE / porbr2018, 2018, Diego Santos, Mario Sérgio, e Marco Teles, open license via eBible.org).
# Covers all 66 canonical books. Deuterocanonical books are built by scripture_pt_deutero.py (Bíblia Portuguesa Mundial,
# Public Domain). Extra-canonical books (1-2 Enoch) load from ../scripture/extra-canonical.json with a Portuguese note.
#   python3 tools/i18n/pt/scripture_pt.py [--cache=/path]
import gzip, hashlib, io, json, os, re, sys, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(REPO, 'preview', 'pt', 'scripture')
CACHE = os.path.join(os.path.dirname(REPO), 'reader', 'src')
for a in sys.argv[1:]:
    if a.startswith('--cache='): CACHE = a[8:]
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)

SRC = {
    'porbr2018_vpl.zip': 'https://ebible.org/Scriptures/porbr2018_vpl.zip',
    'helloao_por_blj_complete.json': 'https://bible.helloao.org/api/por_blj/complete.json',
}

def get(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        req = urllib.request.Request(SRC[name], headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=300).read())
    return open(p, 'rb').read()

BOOKS_PT = [
    ('GEN', 'genesis', 'Gênesis'), ('EXO', 'exodus', 'Êxodo'), ('LEV', 'leviticus', 'Levítico'), ('NUM', 'numbers', 'Números'),
    ('DEU', 'deuteronomy', 'Deuteronômio'), ('JOS', 'joshua', 'Josué'), ('JDG', 'judges', 'Juízes'), ('RUT', 'ruth', 'Rute'),
    ('1SA', '1-samuel', '1 Samuel'), ('2SA', '2-samuel', '2 Samuel'), ('1KI', '1-kings', '1 Reis'), ('2KI', '2-kings', '2 Reis'),
    ('1CH', '1-chronicles', '1 Crônicas'), ('2CH', '2-chronicles', '2 Crônicas'), ('EZR', 'ezra', 'Esdras'), ('NEH', 'nehemiah', 'Neemias'),
    ('EST', 'esther', 'Ester'), ('JOB', 'job', 'Jó'), ('PSA', 'psalms', 'Salmos'), ('PRO', 'proverbs', 'Provérbios'), ('ECC', 'ecclesiastes', 'Eclesiastes'),
    ('SOL', 'song-of-songs', 'Cantares'), ('ISA', 'isaiah', 'Isaías'), ('JER', 'jeremiah', 'Jeremias'), ('LAM', 'lamentations', 'Lamentações'),
    ('EZE', 'ezekiel', 'Ezequiel'), ('DAN', 'daniel', 'Daniel'), ('HOS', 'hosea', 'Oseias'), ('JOE', 'joel', 'Joel'), ('AMO', 'amos', 'Amós'), ('OBA', 'obadiah', 'Obadias'),
    ('JON', 'jonah', 'Jonas'), ('MIC', 'micah', 'Miqueias'), ('NAH', 'nahum', 'Naum'), ('HAB', 'habakkuk', 'Habacuque'), ('ZEP', 'zephaniah', 'Sofonias'),
    ('HAG', 'haggai', 'Ageu'), ('ZEC', 'zechariah', 'Zacarias'), ('MAL', 'malachi', 'Malaquias'), ('MAT', 'matthew', 'Mateus'), ('MAR', 'mark', 'Marcos'),
    ('LUK', 'luke', 'Lucas'), ('JOH', 'john', 'João'), ('ACT', 'acts', 'Atos'), ('ROM', 'romans', 'Romanos'), ('1CO', '1-corinthians', '1 Coríntios'),
    ('2CO', '2-corinthians', '2 Coríntios'), ('GAL', 'galatians', 'Gálatas'), ('EPH', 'ephesians', 'Efésios'), ('PHI', 'philippians', 'Filipenses'),
    ('COL', 'colossians', 'Colossenses'), ('1TH', '1-thessalonians', '1 Tessalonicenses'), ('2TH', '2-thessalonians', '2 Tessalonicenses'),
    ('1TI', '1-timothy', '1 Timóteo'), ('2TI', '2-timothy', '2 Timóteo'), ('TIT', 'titus', 'Tito'), ('PHM', 'philemon', 'Filemom'), ('HEB', 'hebrews', 'Hebreus'),
    ('JAM', 'james', 'Tiago'), ('1PE', '1-peter', '1 Pedro'), ('2PE', '2-peter', '2 Pedro'), ('1JO', '1-john', '1 João'), ('2JO', '2-john', '2 João'),
    ('3JO', '3-john', '3 João'), ('JDE', 'jude', 'Judas'), ('REV', 'revelation', 'Apocalipse'),
]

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
    z = zipfile.ZipFile(io.BytesIO(get('porbr2018_vpl.zip')))
    vpl_name = [n for n in z.namelist() if n.endswith('_vpl.txt')][0]
    raw = z.read(vpl_name); sha = hashlib.sha256(raw).hexdigest()
    META = dict(
        translation='BLIVRE',
        translationName='Bíblia Livre (2018)',
        license='Licença aberta (CC BY 3.0 Brasil / eBible.org)',
        licenseNote='Bíblia Livre, Copyright 2018 Diego Santos, Mario Sérgio e Marco Teles, distribuída sob licença aberta (eBible.org).',
        source='https://ebible.org/Scriptures/porbr2018_vpl.zip',
        sourceSha256=sha,
    )
    vpl = {}
    for line in raw.decode('utf-8-sig').split('\n'):
        m = re.match(r'^([1-4A-Z]{3}) (\d+):(\d+) ?(.*?)\s*$', line)
        if m: vpl.setdefault(m[1], {}).setdefault(m[2], []).append((int(m[3]), m[4]))
    # Normalize alternate VPL book codes if needed
    alt = {'SNG': 'SOL', 'EZK': 'EZE', 'JOL': 'JOE', 'NAM': 'NAH', 'MRK': 'MAR', 'JHN': 'JOH', 'PHP': 'PHI', 'JAS': 'JAM', '1JN': '1JO', '2JN': '2JO', '3JN': '3JO', 'JUD': 'JDE'}
    for k, v in alt.items():
        if k in vpl and v not in vpl: vpl[v] = vpl[k]
    codes = [c for c, _, _ in BOOKS_PT]
    assert all(c in vpl for c in codes), [c for c in codes if c not in vpl]

    hao = json.loads(get('helloao_por_blj_complete.json'))
    hb_by = {b['id']: b for b in hao['books']}
    norm = lambda t: re.sub(r'[^a-z0-9áéíóúâêôãõàç]', '', t.lower())
    BOOKS, total_ch, total_v, empty, mism = {}, 0, 0, {}, []
    for code, slug, show in BOOKS_PT:
        ch = vpl[code]
        assert list(ch) == [str(i) for i in range(1, len(ch) + 1)], (code, 'chapters out of order')
        hcode = {'EZE': 'EZK', 'JOE': 'JOL', 'NAH': 'NAM', 'SOL': 'SNG', 'MAR': 'MRK', 'JOH': 'JHN', 'PHI': 'PHP', 'JAM': 'JAS', '1JO': '1JN', '2JO': '2JN', '3JO': '3JN', 'JDE': 'JUD'}.get(code, code)
        hb = hb_by[hcode]
        assert len(ch) == hb['numberOfChapters'], (code, len(ch), hb['numberOfChapters'])
        hv = {}
        for c in hb['chapters']:
            for it in c['chapter']['content']:
                if it.get('type') == 'verse':
                    hv[(str(c['chapter']['number']), it['number'])] = ' '.join(x if isinstance(x, str) else x.get('text', '') for x in it['content'] if isinstance(x, (str, dict)))
        out = {}
        for c, vs in ch.items():
            nums = [v for v, _ in vs]
            byn = dict(vs)
            maxv = max(nums)
            arr = []
            for n in range(1, maxv + 1):
                t = byn.get(n, '').strip()
                if not t:
                    empty.setdefault(slug, []).append(f'{c}:{n}')
                elif (c, n) in hv and norm(t) != norm(hv[(c, n)]) and not (code == 'PSA' and norm(t).endswith(norm(hv[(c, n)]))):
                    mism.append((code, c, n))
                arr.append(t)
            out[c] = arr
        d = dict(book=show, chapters=out, tr='BLIVRE')
        if slug in empty:
            d['omitted'] = empty[slug]; d['omittedNote'] = 'Este número de versículo não consta na Bíblia Livre.'
        BOOKS[slug] = d; total_ch += len(out); total_v += sum(len(x) for x in out.values())
    assert total_ch == 1189, total_ch
    for name, slugs in BUNDLES:
        books = {sl: BOOKS[sl] for sl in slugs}
        d = {'bundle': name, 'translations': {'BLIVRE': META}, 'books': books}
        p = os.path.join(OUT, name + '.json')
        data = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        open(p, 'w', encoding='utf-8', newline='\n').write(data)
        print(f'{name + ".json":26} {len(slugs):2} books {sum(len(b["chapters"]) for b in books.values()):4} chapters  {os.path.getsize(p):9,} bytes  (gzip ~{len(gzip.compress(data.encode("utf-8"), 9)):,})')
    print(f'BLIVRE: 66 books, {total_ch:,} chapters, {total_v:,} verse numbers; empty: {sum(len(x) for x in empty.values())}; HelloAO mismatches: {len(mism)} {mism[:5]}')

if __name__ == '__main__':
    main()
