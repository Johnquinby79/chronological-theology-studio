#!/usr/bin/env python3
# Spanish Phase 4: builds bll_audio_map.json, the Internet Archive fallback file name of every BLL chapter, taken from the REAL
# Internet Archive item metadata (https://archive.org/metadata/01-genesis-audio-completo). No file name is guessed: each chapter is
# matched to a file that exists in the metadata by its Spanish book name (spaces / underscores ignored, accents kept) and chapter number,
# which also separates the duplicate prefixes (05_ Exodus / Deuteronomy, 34_ Nehemiah / Nahum) and the odd names 62_1Juan01.m4a and
# 64_3_Juan_01.m4a. Fails unless all 66 canonical books / 1,189 chapters map one-to-one.
#   python3 tools/i18n/es/p4/build_map.py [metadata.json | URL]
import json, os, re, sys, glob, unicodedata, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
SRC = sys.argv[1] if len(sys.argv) > 1 else 'https://archive.org/metadata/01-genesis-audio-completo'
ITEM = '01-genesis-audio-completo'
if SRC.startswith('http'):
    meta = json.loads(urllib.request.urlopen(urllib.request.Request(SRC, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read())
else:
    meta = json.load(open(SRC, encoding='utf-8'))
assert meta['metadata']['identifier'] == ITEM, meta['metadata'].get('identifier')
files = [unicodedata.normalize('NFC', f['name']) for f in meta['files'] if f.get('format') == 'MPEG-4 Audio']
assert len(files) == 1189, len(files)
AB = {'genesis':'GEN','exodus':'EXO','leviticus':'LEV','numbers':'NUM','deuteronomy':'DEU','joshua':'JOS','judges':'JDG','ruth':'RUT','1-samuel':'1SA','2-samuel':'2SA','1-kings':'1KI','2-kings':'2KI','1-chronicles':'1CH','2-chronicles':'2CH','ezra':'EZR','nehemiah':'NEH','esther':'EST','job':'JOB','psalms':'PSA','proverbs':'PRO','ecclesiastes':'ECC','song-of-songs':'SNG','isaiah':'ISA','jeremiah':'JER','lamentations':'LAM','ezekiel':'EZK','daniel':'DAN','hosea':'HOS','joel':'JOL','amos':'AMO','obadiah':'OBA','jonah':'JON','micah':'MIC','nahum':'NAM','habakkuk':'HAB','zephaniah':'ZEP','haggai':'HAG','zechariah':'ZEC','malachi':'MAL','matthew':'MAT','mark':'MRK','luke':'LUK','john':'JHN','acts':'ACT','romans':'ROM','1-corinthians':'1CO','2-corinthians':'2CO','galatians':'GAL','ephesians':'EPH','philippians':'PHP','colossians':'COL','1-thessalonians':'1TH','2-thessalonians':'2TH','1-timothy':'1TI','2-timothy':'2TI','titus':'TIT','philemon':'PHM','hebrews':'HEB','james':'JAS','1-peter':'1PE','2-peter':'2PE','1-john':'1JN','2-john':'2JN','3-john':'3JN','jude':'JUD','revelation':'REV'}
books = {}
for f in sorted(glob.glob(os.path.join(REPO, 'preview', 'es', 'scripture', '*.json'))):
    for slug, b in json.load(open(f, encoding='utf-8'))['books'].items():
        if slug in AB: books[slug] = b
assert set(books) == set(AB) and len(AB) == 66
key = lambda s: re.sub(r'[\s_]+', '', unicodedata.normalize('NFC', s)).lower()
idx = {}
for n in files:
    m = re.match(r'^(\d+)[_ ]?(.*?)[_ ]?(\d+)\.m4a$', n); assert m, n
    idx.setdefault(key(m.group(2)), {})[int(m.group(3))] = n
out = {}; used = set(); total = 0
for slug in AB:
    b = books[slug]; chs = sorted(int(c) for c in b['chapters'])
    assert chs == list(range(1, len(chs) + 1)), slug
    k = key(b['book']); assert k in idx, (slug, b['book'])
    got = idx[k]; assert sorted(got) == chs, (slug, sorted(got)[:3], len(got), len(chs))
    out[slug] = {'ab': AB[slug], 'name': b['book'], 'ia': [got[c] for c in chs]}
    used.update(got.values()); total += len(chs)
assert total == 1189 and len(used) == 1189 and used == set(files), (total, len(used))
res = {'source': 'https://archive.org/metadata/' + ITEM, 'item': ITEM, 'license': meta['metadata'].get('licenseurl'), 'books': out}
json.dump(res, open(os.path.join(HERE, 'bll_audio_map.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('mapped', len(out), 'books,', total, 'chapters; IA audio files', len(files), '; license', res['license'])
