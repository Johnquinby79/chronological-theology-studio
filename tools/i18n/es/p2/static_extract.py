#!/usr/bin/env python3
# Spanish Phase 2: finds the static page text (outside scripts) that is still English on the Spanish page and drafts its translation
# into tools/i18n/es/p2/static_auto.json ([{en, es}], applied by tools/spanish_p2.py like static_p2.json). The page state it reads is
# dumped by the build at the exact point the static catalogs apply:  TTS_P2_DRAFT=1 TTS_P2_DUMP=/tmp/es_p2_dump.html python3 tools/build_preview.py
#   python3 tools/i18n/es/p2/static_extract.py /tmp/es_p2_dump.html [--dry]
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import translate_p2
OUT = os.path.join(HERE, 'static_auto.json')
EN = set('the and of to is are with for your you this that from what how which it was by as be not or at its their they his her who when where why into about than these those has have will would there each only also can do does open read here see'.split())
ES = set('el la los las de del y que en un una por para con es se su sus lo al no tu le les más como pero o sobre entre este esta cada'.split())
UI = set('all close open next previous back show hide more less read here done start search share copy listen try prophets prophet king kings day days kingdom kingdoms judah israel united divided evaluation reign reigned approximate unit units value notes note source sources words word length weight volume money mixed did right evil good bad'.split())
BLOCK = re.compile(r'<(p|li|td|th|h[1-6]|dt|dd|caption|figcaption|summary|button|label|option|span|a|strong|em)\b([^>]*)>((?:(?!<(?:p|li|td|th|h[1-6]|dt|dd|div|ul|ol|table|tr|section|button)\b)[\s\S])*?)</\1>')
def text(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
def english(t):
    w = re.findall(r"[A-Za-zÀ-ÿ’']+", t.lower())
    if not w or re.search(r'[áéíóúñ¿¡]', t): return False
    en = sum(x in EN for x in w); es = sum(x in ES for x in w)
    return (en >= 1 and en > es) or (len(w) <= 4 and es == 0 and all(x in UI for x in w))
DICT = set(json.load(open(os.path.join(os.path.dirname(HERE), 'dict.json'), encoding='utf-8')))
DICT |= set(json.load(open(os.path.join(os.path.dirname(HERE), 'dict_p2.json'), encoding='utf-8')))
LEGAL = re.compile(r'Copyright|Permission is hereby granted|CC BY|public domain;|Public-domain documents|Libreria Editrice|THE SOFTWARE')
def candidates(page):
    body = re.sub(r'<(script|style|noscript)\b[\s\S]*?</\1>', lambda m: '\0' * len(m.group(0)), page)
    out = []
    for m in BLOCK.finditer(body):
        attrs, inner = m.group(2), m.group(3)
        if '\0' in inner or 'lang="en"' in attrs or re.search(r'Sound Money|Alternate Dawn|John N\. Quinby', inner): continue
        if '{' in inner and '}' in inner: continue
        t = text(inner)
        if t in DICT or t.replace('&amp;', '&') in DICT or LEGAL.search(inner): continue
        if len(t) < 2 or not re.search(r'[A-Za-z]{2}', t) or not english(t): continue
        if re.fullmatch(r'(Theology Timeline Studio|Go Deeper|BLL|NTV|DHH|BSB|WEB|NLT|NRSVUE|English|Facebook|GitHub|Supabase|Google Fonts|Vercel)', t): continue
        out.append(inner)
    for m in re.finditer(r'\s(aria-label|title|placeholder|alt)="([^"]*[A-Za-z]{3}[^"]*)"', body):
        if m.group(2).replace('&amp;', '&') in DICT: continue
        if english(m.group(2)) and '$\x7b' not in m.group(2): out.append(m.group(1) + '="' + m.group(2) + '"')
    seen = []
    for x in out:
        if x not in seen: seen.append(x)
    return seen
def main(path):
    page = open(path, encoding='utf-8').read()
    have = {e['en']: e['es'] for e in (json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else [])}
    want = [c for c in candidates(page) if c not in have]
    print('static candidates', len(want), 'already', len(have))
    for w in want[:400]: print('  ', w[:160].replace('\n', ' '))
    if '--dry' in sys.argv: return
    i = 0
    while i < len(want):
        batch, size = {}, 0
        while i < len(want) and (size + len(want[i]) < 7000 or not batch):
            batch[str(len(batch) + 1)] = want[i]; size += len(want[i]); i += 1
        out, usage, rem = translate_p2.call(batch)
        if out is None: break
        for k, en in batch.items():
            v = out.get(k)
            if isinstance(v, str) and v.strip():
                if en.startswith(('aria-label="', 'title="', 'placeholder="', 'alt="')) and not re.fullmatch(r'[a-z-]+="[^"]*"', v): continue
                if v.count('<') != en.count('<') or re.findall(r'href="[^"]*"', v) != re.findall(r'href="[^"]*"', en): print('tags/links differ, skipped:', en[:80]); continue
                have[en] = v
        json.dump([{'en': k, 'es': v} for k, v in have.items()], open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(i, '/', len(want), 'rem_req', rem, flush=True)
        import time; time.sleep(max(0, (usage.get('total_tokens') or 6000) / 8000 * 60))
if __name__ == '__main__': main(sys.argv[1])
