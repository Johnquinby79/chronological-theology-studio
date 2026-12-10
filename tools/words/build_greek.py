"""Builds the Greek New Testament word table used by gnt.py from the Berean Bible tables (bsb_tables.xlsx, berean.bible, public domain):
for each verse, the Greek base text (Nestle base text as printed in the Berean interlinear, aligned with SBL/NA readings), Strong's number, parsing,
transliteration and the BSB English gloss. Output: $CTS_DATA/greek.json and hebrew_en.json (WLC Hebrew keyed by English verse numbers), kept outside the repository.
Usage: python3 tools/words/build_greek.py [path/to/bsb_tables.xlsx]"""
import sys, os, json, openpyxl
src = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('CTS_TEXTS', '/workspace/theology-v3/texts/') + 'bsb_tables.xlsx'
dst = os.environ.get('CTS_DATA', '/workspace/cts-eras/data/') + 'greek.json'
ws = openpyxl.load_workbook(src, read_only=True).active; out = {}; heb = {}; cur = None
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0: continue
    if r[12]: cur = r[12].strip()
    if cur is None or r[5] is None: continue
    if r[4] == 'Greek': out.setdefault(cur, []).append([str(r[5]).strip(), r[11], r[8], r[7], str(r[18] or '').strip()])
    elif r[4] == 'Hebrew': heb.setdefault(cur, []).append([str(r[5]).strip(), r[10], r[8], r[7], str(r[18] or '').strip()])
json.dump(out, open(dst, 'w'), ensure_ascii=False); print(len(out), 'verses ->', dst)
# Hebrew (WLC) words keyed by English verse numbers: used by wlc.py where Hebrew and English verse numbers differ
json.dump(heb, open(dst.replace('greek.json', 'hebrew_en.json'), 'w'), ensure_ascii=False); print(len(heb), 'verses -> hebrew_en.json')
