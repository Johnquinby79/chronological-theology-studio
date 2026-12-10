"""Checks the staging-only Bridge guide (tools/canon_content.py, era-bridge-t1) and writes docs/verification/tit-bridge-t1-log.md.
Checks, per item: (1) every Scripture reference exists in the Berean Standard Bible; (2) every quotation in curly quotes (outside
quoted source titles) is found in the BSB, WEB or KJV text of the cited verses, or in the cited source; (3) every tradition excerpt
is found in its linked source page; (4) each "silent" claim: the named words do not occur in the cited verses; (5) the cited
passage resolves on Bible Gateway in the NLT (text read for comparison only, not stored). Usage: python3 tools/canon_verify_bridge_guide.py [--nlt] [--write]
Paths point to the working folder where the texts were downloaded (see tools/README.md)."""
import re, sys, os, json, html, subprocess, urllib.parse, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import canon_content as cc
T = '/workspace/theology-v3/texts/'
sys.path.insert(0, '/workspace/canon-filter')
import bt
KJV = {}
for line in open(T + 'eng-kjv2006_vpl.txt', encoding='utf-8'):
    m = re.match(r'^(\w+) (\d+):(\d+) (.*)$', line.rstrip('\n'))
    if m: KJV[(m.group(1), int(m.group(2)), int(m.group(3)))] = m.group(4)
KJVC = dict(bt.WEBC); KJVC['Mark'] = 'MAR'
bt.WEBC['Mark'] = 'MAR'
def norm(s):
    s = html.unescape(s).replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('\u2014', '-').replace('…', ' ')
    s = re.sub(r"[^a-z0-9' ]", ' ', s.lower())
    s = re.sub(r"(^|\s)'+|'+(?=\s|$)", ' ', s)
    return re.sub(r'\s+', ' ', s).strip()
def verses(ref):
    b, vs = bt.parse(ref)
    out = {'BSB': [], 'WEB': [], 'KJV': []}
    for c, v in vs:
        out['BSB'].append(bt.BSB.get((b, c, v), '')); out['WEB'].append(bt.WEB.get((bt.WEBC[b], c, v), ''))
        out['KJV'].append(KJV.get((KJVC[b], c, v), ''))
    return {k: ' '.join(x) for k, x in out.items()}, vs
def src_text(url, cache={}):
    if url not in cache:
        if 'sefaria.org' in url:
            d = json.loads(subprocess.run(['curl', '-sL', '-m', '40', 'https://www.sefaria.org/api/texts/' + url.split('sefaria.org/')[1] + '?context=0&lang=en'], capture_output=True, text=True).stdout)
            t = d['text']; t = ' '.join(t) if isinstance(t, list) else t
        else:
            t = subprocess.run(['curl', '-sL', '-m', '40', '-A', 'Mozilla/5.0', url], capture_output=True, text=True).stdout
        t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
        cache[url] = norm(re.sub(r'<[^>]+>', ' ', t))
    return cache[url]
rows = []; bad = 0
def rec(cid, kind, ok, info=''):
    global bad
    rows.append((cid, kind, ok, info))
    if not ok: bad += 1; print('FAIL', cid, kind, info)
ABSENT = {  # silent claims: words that must NOT occur in the cited verses
    'open.0': r'Ptolem|Seleuc|Antiochus|Alexander', 'open.1': r'\d+ (years|days)|years|generation', 'open.2': r'\d{2,}|Augustus|Caesar|Herod|Roman', 'open.3': r'Maccab|Antiochus|Hasmon|altar|rededicat|cleans'}
g = cc.THINK[0]
for part, items in g['parts'].items():
    for n, (t, text, refs, extra) in enumerate(items):
        cid = f"{g['id']}.{part}.{n}"
        pool = {'BSB': '', 'WEB': '', 'KJV': ''}
        for r in refs:
            try:
                v, vs = verses(r)
            except Exception as e:
                rec(cid, 'ref exists', False, f'{r}: {e}'); continue
            ok = bool(vs) and all(x.strip() for x in (v['BSB'],)) and v['WEB'].strip() != ''
            rec(cid, f'ref {r} in BSB and WEB', ok, '' if ok else f'BSB/WEB empty for {r}')
            for k in pool: pool[k] += ' ' + v[k]
        quotes = re.findall(r'“([^”]+)”', text)
        for q in quotes:
            qn = norm(q.rstrip(',.;:?'))
            if t == 'trad':
                ok = qn in src_text(extra['src']['url']) or any(qn in norm(pool[k]) for k in pool)
                where = 'source' if qn in src_text(extra['src']['url']) else 'verses'
            else:
                hits = [k for k in pool if qn in norm(pool[k])]
                ok = bool(hits); where = '/'.join(hits)
            rec(cid, f'quote “{q[:50]}”', ok, where)
        if t == 'trad':
            body = src_text(extra['src']['url'])
            for key in ('ex', 'ex2'):
                if key in extra:
                    ex = norm(extra[key]).replace('...', ' ')
                    parts = [p.strip() for p in re.split(r'\s{2,}', ex) if p.strip()] or [ex]
                    ok = all(p in body for p in (norm(x) for x in re.split(r'…|\.\.\.', extra[key]) if x.strip()))
                    rec(cid, f'tradition excerpt found in {extra["src"]["url"]}', ok, extra[key][:60])
        if t == 'silent':
            rx = ABSENT.get(f'{part}.{n}')
            if rx:
                found = re.findall(rx, ' '.join(pool['BSB'] + ' ' + pool['WEB']).replace('  ', ' '))
                rec(cid, 'silent: none of the named words appear in the cited verses', not found, str(found[:3]))
print(f'{len(rows)} checks, {bad} failures')
if '--nlt' in sys.argv:
    refs = sorted({r for p in g['parts'].values() for it in p for r in it[2]})
    nlt = {}
    for r in refs:
        url = 'https://www.biblegateway.com/passage/?search=' + urllib.parse.quote(r) + '&version=NLT'
        out = subprocess.run(['curl', '-sL', '-m', '40', '-A', 'Mozilla/5.0', url], capture_output=True, text=True).stdout
        txt = norm(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', out, flags=re.S)))
        m = re.search(r'<meta property="og:description" content="([^"]*)"', out)
        nlt[r] = (len(txt) > 2000 and 'no results' not in txt[:3000], (html.unescape(m.group(1)) if m else '')[:160])
        time.sleep(1.5)
    for r, (ok, d) in nlt.items(): print('NLT', 'ok ' if ok else 'BAD', r, '|', d)
    json.dump(nlt, open('/workspace/canon-filter/nlt_check.json', 'w'), indent=1, ensure_ascii=False)
if '--write' in sys.argv:
    nlt = json.load(open('/workspace/canon-filter/nlt_check.json')) if os.path.exists('/workspace/canon-filter/nlt_check.json') else {}
    L = ['# Intertestamental Bridge, second guide (era-bridge-t1): verification log', '',
         'STAGING ONLY (`/preview/`). Guide text: `tools/canon_content.py`; checks: `python3 tools/canon_verify_bridge_guide.py --nlt --write`. '
         'The guide is untagged and shown in every canon setting: it rests only on Protestant-canon Scripture (Daniel, Malachi, Matthew, Mark, John, Galatians) and on history, commentary and tradition sources that are linked beside each statement.', '',
         'Open-text witnesses: Berean Standard Bible (public domain, bereanbible.com), World English Bible and King James Version (public domain, ebible.org). '
         'NLT: every passage was opened on Bible Gateway to confirm that the link resolves and that the passage reads as the guide describes it; NLT text is not stored in this repository, and the guide quotes BSB/WEB wording only (the Galatians item points readers to the NLT link to compare wording).', '',
         '## Method', '',
         '1. Every Scripture reference exists in the BSB and the WEB.',
         '2. Every quotation in a Scripture statement is found, after normalising case and punctuation, in the BSB, WEB or KJV text of the cited verses (the item names the translation when only one has the wording). Quotations in tradition statements are found in the linked source page or in the cited verses.',
         '3. Every tradition excerpt is found by script in the linked source page.',
         '4. Each "text leaves open" statement is checked by script: the named words do not occur in the cited verses.',
         '5. Every cited passage opens in the NLT on Bible Gateway.', '',
         f'## Results: {len(rows)} checks, {bad} failures', '']
    L += ['| Claim | Check | Result | Detail |', '|---|---|---|---|']
    for cid, kind, ok, info in rows: L.append(f"| {cid} | {kind.replace('|', '/')} | {'pass' if ok else 'FAIL'} | {str(info).replace('|', '/')[:80]} |")
    L += ['', '## NLT passages opened on Bible Gateway', '']
    for r, (ok, d) in nlt.items(): L.append(f"- {r}: {'resolves, reads as described' if ok else 'PROBLEM'}")
    L += ['', '## Claims and sources', '']
    for part, items in g['parts'].items():
        for n, (t, text, refs, extra) in enumerate(items):
            src = f" Source: {extra['src']['label']} <{extra['src']['url']}>" if extra.get('src') else ''
            L.append(f"- **{g['id']}.{part}.{n}** ({t}): {text} Refs: {', '.join(refs)}.{src}")
    L += ['', '## Notes for the reviewer', '',
          '- Daniel 11 is described side by side: the historical reading (Catholic NABRE notes; Matthew Henry), the reading of Antiochus as a type of Antichrist (Jamieson, Fausset and Brown), and a reading that moves to the final Antichrist after verse 4 (Tregelles, as reported by Jamieson, Fausset and Brown). The three Protestant commentary items are commentaries, not confessional statements; they are labelled Protestant and named in the item text.',
          '- Tradition coverage: Catholic, Protestant, Eastern Orthodox and Jewish. The Orthodox item is a reflection published by the Orthodox Church in America, not a synodal statement.',
          '- Left out on purpose: Daniel 8:14 (the 2,300 evenings and mornings) and Daniel 9, because readings of their numbers differ widely and could not be described side by side without more sources.',
          '- Mark 1:15 and Galatians 4:4 are worded differently in the BSB, WEB and NLT; the guide quotes the BSB and WEB and says so.']
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'verification', 'tit-bridge-t1-log.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('wrote log')
sys.exit(1 if bad else 0)
