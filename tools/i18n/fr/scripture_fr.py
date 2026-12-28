#!/usr/bin/env python3
# French staging: builds the French scripture bundles for the in-site reader on /preview/fr/
# from Louis Segond 1910 (LSG / fraLSG, public domain, eBible.org).
# Covers all 66 canonical books. Deuterocanonical books are built by scripture_fr_deutero.py
# (La Sainte Bible Libre pour le monde / frasbl, public domain, eBible.org).
# Extra-canonical books (1-2 Enoch) load from ../scripture/extra-canonical.json with a French note.
#   python3 tools/i18n/fr/scripture_fr.py [--cache=/path]
import gzip, hashlib, io, json, os, re, sys, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(REPO, 'preview', 'fr', 'scripture')
CACHE = os.path.join(os.path.dirname(REPO), 'reader', 'src')
for a in sys.argv[1:]:
    if a.startswith('--cache='): CACHE = a[8:]
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)

SRC = 'https://ebible.org/Scriptures/fraLSG_vpl.zip'

def get(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        req = urllib.request.Request(SRC, headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=300).read())
    return open(p, 'rb').read()

BOOKS_FR = [
    ('GEN', 'genesis', 'Genèse'), ('EXO', 'exodus', 'Exode'), ('LEV', 'leviticus', 'Lévitique'), ('NUM', 'numbers', 'Nombres'),
    ('DEU', 'deuteronomy', 'Deutéronome'), ('JOS', 'joshua', 'Josué'), ('JDG', 'judges', 'Juges'), ('RUT', 'ruth', 'Ruth'),
    ('1SA', '1-samuel', '1 Samuel'), ('2SA', '2-samuel', '2 Samuel'), ('1KI', '1-kings', '1 Rois'), ('2KI', '2-kings', '2 Rois'),
    ('1CH', '1-chronicles', '1 Chroniques'), ('2CH', '2-chronicles', '2 Chroniques'), ('EZR', 'ezra', 'Esdras'), ('NEH', 'nehemiah', 'Néhémie'),
    ('EST', 'esther', 'Esther'), ('JOB', 'job', 'Job'), ('PSA', 'psalms', 'Psaumes'), ('PRO', 'proverbs', 'Proverbes'), ('ECC', 'ecclesiastes', 'Ecclésiaste'),
    ('SOL', 'song-of-songs', 'Cantique des Cantiques'), ('ISA', 'isaiah', 'Ésaïe'), ('JER', 'jeremiah', 'Jérémie'), ('LAM', 'lamentations', 'Lamentations'),
    ('EZE', 'ezekiel', 'Ézéchiel'), ('DAN', 'daniel', 'Daniel'), ('HOS', 'hosea', 'Osée'), ('JOE', 'joel', 'Joël'), ('AMO', 'amos', 'Amos'), ('OBA', 'obadiah', 'Abdias'),
    ('JON', 'jonah', 'Jonas'), ('MIC', 'micah', 'Michée'), ('NAH', 'nahum', 'Nahum'), ('HAB', 'habakkuk', 'Habacuc'), ('ZEP', 'zephaniah', 'Sophonie'),
    ('HAG', 'haggai', 'Aggée'), ('ZEC', 'zechariah', 'Zacharie'), ('MAL', 'malachi', 'Malachie'), ('MAT', 'matthew', 'Matthieu'), ('MAR', 'mark', 'Marc'),
    ('LUK', 'luke', 'Luc'), ('JOH', 'john', 'Jean'), ('ACT', 'acts', 'Actes'), ('ROM', 'romans', 'Romains'), ('1CO', '1-corinthians', '1 Corinthiens'),
    ('2CO', '2-corinthians', '2 Corinthiens'), ('GAL', 'galatians', 'Galates'), ('EPH', 'ephesians', 'Éphésiens'), ('PHI', 'philippians', 'Philippiens'),
    ('COL', 'colossians', 'Colossiens'), ('1TH', '1-thessalonians', '1 Thessaloniciens'), ('2TH', '2-thessalonians', '2 Thessaloniciens'),
    ('1TI', '1-timothy', '1 Timothée'), ('2TI', '2-timothy', '2 Timothée'), ('TIT', 'titus', 'Tite'), ('PHM', 'philemon', 'Philémon'), ('HEB', 'hebrews', 'Hébreux'),
    ('JAM', 'james', 'Jacques'), ('1PE', '1-peter', '1 Pierre'), ('2PE', '2-peter', '2 Pierre'), ('1JO', '1-john', '1 Jean'), ('2JO', '2-john', '2 Jean'),
    ('3JO', '3-john', '3 Jean'), ('JUD', 'jude', 'Jude'), ('REV', 'revelation', 'Apocalypse'),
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
    z = zipfile.ZipFile(io.BytesIO(get('fraLSG_vpl.zip')))
    vpl_name = [n for n in z.namelist() if n.endswith('_vpl.txt')][0]
    raw = z.read(vpl_name); sha = hashlib.sha256(raw).hexdigest()
    META = dict(
        translation='LSG',
        translationName='Bible Louis Segond (1910)',
        license='Domaine public',
        licenseNote='La Bible Louis Segond 1910 est dans le domaine public (eBible.org).',
        source=SRC,
        sourceSha256=sha,
    )
    vpl = {}
    for line in raw.decode('utf-8-sig').split('\n'):
        m = re.match(r'^([1-4A-Z]{3}) (\d+):(\d+) ?(.*?)\s*$', line)
        if m: vpl.setdefault(m[1], {}).setdefault(m[2], []).append((int(m[3]), m[4]))
    codes = [c for c, _, _ in BOOKS_FR]
    assert all(c in vpl for c in codes), [c for c in codes if c not in vpl]

    BOOKS, total_ch, total_v, empty = {}, 0, 0, {}
    for code, slug, show in BOOKS_FR:
        ch = vpl[code]
        assert list(ch) == [str(i) for i in range(1, len(ch) + 1)], (code, 'chapters out of order')
        out = {}
        for c, vs in ch.items():
            byn = {}
            for v, t in vs:
                byn[v] = (byn[v] + ' ' + t).strip() if v in byn else t
            maxv = max(byn)
            arr = []
            for n in range(1, maxv + 1):
                t = byn.get(n, '').strip()
                if not t:
                    empty.setdefault(slug, []).append(f'{c}:{n}')
                arr.append(t)
            out[c] = arr
        d = dict(book=show, chapters=out, tr='LSG')
        if slug in empty:
            d['omitted'] = empty[slug]; d['omittedNote'] = 'Ce numéro de verset ne figure pas dans la Bible Louis Segond 1910.'
        BOOKS[slug] = d; total_ch += len(out); total_v += sum(len(x) for x in out.values())
    assert total_ch == 1189, total_ch
    for name, slugs in BUNDLES:
        books = {sl: BOOKS[sl] for sl in slugs}
        d = {'bundle': name, 'translations': {'LSG': META}, 'books': books}
        p = os.path.join(OUT, name + '.json')
        data = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        open(p, 'w', encoding='utf-8', newline='\n').write(data)
        print(f'{name + ".json":26} {len(slugs):2} books {sum(len(b["chapters"]) for b in books.values()):4} chapters  {os.path.getsize(p):9,} bytes  (gzip ~{len(gzip.compress(data.encode("utf-8"), 9)):,})')
    print(f'LSG: 66 books, {total_ch:,} chapters, {total_v:,} verse numbers; empty: {sum(len(x) for x in empty.values())}')

if __name__ == '__main__':
    main()
