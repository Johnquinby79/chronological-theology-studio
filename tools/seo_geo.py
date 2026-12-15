"""SEO + GEO package (search-engine structured data, a no-JavaScript text summary, and llms.txt files).

Called by tools/build_preview.py at the very end of a build. Everything is generated from the data already in the built page
(the ERAS array, the canon lists and labels) and from docs/CANON_FILTER.md, so no text is retyped or paraphrased here:
  * Schema.org JSON-LD (@graph: WebSite + LearningResource + the 9 stops + the 5 canon options), replacing the basic block;
  * a <noscript> block after </main>: visitors with JavaScript never see it, crawlers that do not run JavaScript do;
  * aria-hidden="true" on the decorative header book <svg>;
  * robots.txt, llms.txt and llms-full.txt (written next to the page: preview/ for staging, the repo root for a live release).
Gated by SEO_GEO_LIVE in build_preview.py. The reading content, scripture and visible layout are not touched.
"""
import html, json, os, re, subprocess

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
SITE_URL = 'https://theologytimeline.com/'
SITE_NAME = 'Theology Timeline Studio'
AUTHOR_NAME = 'John N. Quinby'
DATE_MODIFIED = '2026-12-11'
OG_IMAGE = SITE_URL + 'og-image.png?v=2'
DOCS_URL = 'https://github.com/Johnquinby79/chronological-theology-studio/blob/main/docs/ACCURACY_STANDARD.md'
LOGS_URL = 'https://github.com/Johnquinby79/chronological-theology-studio/tree/main/docs/verification'
# Chapter totals per canon setting (same numbers tools/canon_test.py checks). The build fails if the data ever stops adding up to them.
EXPECTED_CHAPTERS = {'protestant': 1189, 'catholic': 1239, 'orthodox': 1239, 'ethiopian': 1316, 'all': 1468}
SHORT_CANON_NAME = {'protestant': 'Protestant', 'catholic': 'Catholic', 'orthodox': 'Eastern Orthodox', 'ethiopian': 'Ethiopian Orthodox', 'all': 'Show everything'}
# Key facts (all stated on the live page and in the README / accuracy docs).
KEY_FACTS = [
    'Free to use, with no login or account. Reading progress is saved in the visitor\u2019s own browser.',
    'Non-denominational: it describes how different Christian traditions read each era and ranks none of them.',
    'Scripture links open the NLT on Bible Gateway; deuterocanonical readings open the NRSVUE on Bible Gateway (the NLT does not include those books).',
    'Deuterocanonical and extra-canonical readings (for example 1 Maccabees, Wisdom of Solomon, 1\u20133 Enoch) are always tagged.',
    'Readers choose a canon (Protestant is the default); the setting only changes which readings are shown.',
]

end = lambda n: '' if n.rstrip().endswith(('.', '!', '?')) else '.'
fmt = lambda n: f'{n:,}'
esc = lambda t: html.escape(t, quote=True)
def strip_tags(t): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t))).strip()

def extract(s):
    r = subprocess.run(['node', os.path.join(TOOLS, 'seo_geo_extract.js')], input=s, capture_output=True, text=True, encoding='utf-8')
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)

def compress_nums(nums):  # same as compressNums() in the page
    s = sorted(nums); out = []; i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[j] + 1: j += 1
        out.append(f'{s[i]}\u2013{s[j]}' if j > i else f'{s[i]}')
        i = j + 1
    return out

def read_block(b):
    """The reading block as the page shows it (psalms appended to the reference, links built as in the page)."""
    ref, ch = b['ref'], b.get('ch', 0)
    links = []
    ver = b.get('v')
    if b.get('q'):
        links.append(('Read on Bible Gateway (%s)' % (ver or 'NLT'), 'https://www.biblegateway.com/passage/?search=%s&version=%s' % (urlq(b['q']), ver or 'NLT')))
    if b.get('psalms'):
        groups = compress_nums(b['psalms'])
        ps = 'Psalm%s %s' % ('s' if len(b['psalms']) > 1 else '', ', '.join(groups))
        ref = ps if b['ref'] == 'Davidic Psalms' else f"{b['ref']} + {ps}"
        links.append((f'Read {ps} (NLT)', 'https://www.biblegateway.com/passage/?search=%s&version=NLT' % urlq('; '.join('Psalm ' + g.replace('\u2013', '-') for g in groups))))
        ch += len(b['psalms'])
    if b.get('extUrl'): links.append((b.get('extLabel') or 'Read online', b['extUrl']))
    return {'id': b['id'], 'ref': ref, 'ch': ch, 'canon': b.get('canon'), 'optional': bool(b.get('optional')), 'note': b.get('note', ''), 'links': links}

def urlq(q):  # encodeURIComponent
    from urllib.parse import quote
    return quote(q, safe="-_.!~*'()")

def build_data(s):
    d = extract(s)
    assert len(d['ERAS']) == 9 and len(d['CANON_OPTIONS']) == 5
    # tags, as the page words them (CANON_BADGES in the page)
    badges = {}
    for key in ('extra-canonical', 'historical-context', 'deuterocanonical', 'protestant'):
        m = re.search(r"'%s': '(<span[^']*</span>)'" % key, s); assert m, key
        badges[key] = strip_tags(m.group(1))
    # canon option descriptions: the table in docs/CANON_FILTER.md (verified there with sources)
    doc = open(os.path.join(REPO, 'docs', 'CANON_FILTER.md'), encoding='utf-8').read()
    rows = [[c.strip() for c in ln.strip().strip('|').split('|')] for ln in doc.splitlines() if ln.startswith('| ') and not ln.startswith('| Canon') and not ln.startswith('|---')]
    rows = [r for r in rows if len(r) == 3 and r[0] in ('Protestant', 'Catholic', 'Eastern Orthodox', 'Ethiopian Orthodox', 'Show everything')]
    assert [r[0] for r in rows] == [SHORT_CANON_NAME[o['id']] for o in d['CANON_OPTIONS']], rows
    para = re.search(r'Christian traditions differ on which books belong in the Old Testament\..*?(?:makes no judgment about any tradition\.|isn’t built in\.)', s, re.S)  # staging drops the closing sentence (2026-12-15)
    assert para and '${' not in para.group(0)
    canons = []
    for o, r in zip(d['CANON_OPTIONS'], rows):
        cid = o['id']; sets = d['CANON_SETS'][cid]
        def shown(bid):
            bk = d['CANON_BLOCK_BOOK'].get(bid)
            return (not bk) or sets is None or bk in sets
        total = sum(read_block(b)['ch'] for e in d['ERAS'] for b in e['blocks'] if shown(b['id']))
        assert total == EXPECTED_CHAPTERS[cid], (cid, total)
        canons.append({'id': cid, 'label': o['label'], 'short': r[0], 'adds': r[1], 'shown': r[2], 'chapters': total})
    eras = []
    for e in d['ERAS']:
        blocks = []
        for b in e['blocks']:
            rb = read_block(b)
            bk = d['CANON_BLOCK_BOOK'].get(b['id'])
            rb['in_canons'] = [c['short'] for c in canons if (not bk) or d['CANON_SETS'][c['id']] is None or bk in d['CANON_SETS'][c['id']]]
            rb['tag'] = badges.get(b.get('canon') or 'protestant')
            rb['all_canons'] = len(rb['in_canons']) == len(canons)
            blocks.append(rb)
        eras.append(dict(e, blocks=blocks))
    # Start Here primer (already in the page's static HTML)
    primer = []
    for title in ('What the Bible is', 'How it is organized', 'Reading a reference'):
        m = re.search(r'<h3 class="text-sm font-semibold text-stone-900">%s</h3>\s*<p[^>]*>(.*?)</p>' % re.escape(title), s, re.S); assert m, title
        primer.append((title, strip_tags(m.group(1))))
    return {'eras': eras, 'canons': canons, 'canon_intro': para.group(0), 'badges': badges, 'primer': primer}

# ---------------------------------------------------------------- JSON-LD
def jsonld(data):
    person = {'@type': 'Person', 'name': AUTHOR_NAME}
    stops = []
    for i, e in enumerate(data['eras'], 1):
        stops.append({'@type': 'LearningResource', '@id': f'{SITE_URL}#stop-{e["id"]}', 'name': e['title'], 'alternateName': e['badge'],
                      'description': e['overview'], 'temporalCoverage': e['dates'], 'position': i, 'inLanguage': 'en',
                      'isAccessibleForFree': True, 'isPartOf': {'@id': SITE_URL + '#study'}})
    graph = [
        {'@type': 'WebSite', '@id': SITE_URL + '#website', 'name': SITE_NAME, 'alternateName': 'Theology Timeline Studio \u2013 Chronological Bible Study',
         'url': SITE_URL, 'description': '__DESC__', 'inLanguage': 'en', 'publisher': person, 'creator': person, 'image': OG_IMAGE},
        {'@type': 'LearningResource', '@id': SITE_URL + '#study', 'name': SITE_NAME, 'description': '__DESC__', 'url': SITE_URL, 'inLanguage': 'en',
         'isAccessibleForFree': True, 'learningResourceType': 'Chronological Bible Study', 'educationalUse': 'Self-study',
         'audience': {'@type': 'EducationalAudience', 'educationalRole': 'student', 'audienceType': 'Self-directed Bible readers, including first-time readers'},
         'about': [{'@type': 'Thing', 'name': 'The Bible'}, {'@type': 'Thing', 'name': 'Chronological Bible reading plan'}],
         'creator': person, 'publisher': person, 'isPartOf': {'@id': SITE_URL + '#website'}, 'dateModified': DATE_MODIFIED,
         'hasPart': [{'@id': x['@id']} for x in stops]},
    ] + stops + [
        {'@type': 'ItemList', '@id': SITE_URL + '#stops', 'name': 'The nine chronological stops (Era 1 to Era 8 and the 400-Year Bridge)', 'numberOfItems': len(stops),
         'itemListOrder': 'https://schema.org/ItemListOrderAscending',
         'itemListElement': [{'@type': 'ListItem', 'position': x['position'], 'item': {'@id': x['@id']}} for x in stops]},
        {'@type': 'ItemList', '@id': SITE_URL + '#canons', 'name': 'Canon options (Your canon)', 'numberOfItems': len(data['canons']),
         'itemListElement': [{'@type': 'ListItem', 'position': i, 'item': {'@type': 'DefinedTerm', 'name': c['label'], 'termCode': c['id'],
                              'description': f"{c['short']}. Adds to the 66 books: {c['adds']}. Reading plan in this setting: {fmt(c['chapters'])} chapters."}} for i, c in enumerate(data['canons'], 1)]},
    ]
    return {'@context': 'https://schema.org', '@graph': graph}

def jsonld_block(data, desc):
    txt = json.dumps(jsonld(data), ensure_ascii=False, indent=2).replace('"__DESC__"', json.dumps(desc, ensure_ascii=False))
    json.loads(txt)
    return '<script type="application/ld+json">\n  ' + txt.replace('\n', '\n  ') + '\n  </script>'

# Study tools added since the first SEO + GEO package (audit polish, 2026-12-12; tools/build_preview.py AUDIT_POLISH_LIVE). Only used with polish=True.
POLISH_TOOLS = [
    'Read here: every reading block opens its text on the page itself (Berean Standard Bible for the 66 books, World English Bible for 1\u20132 Maccabees and Wisdom of Solomon, public-domain translations for 1\u20132 Enoch), with a Bible Gateway (NLT) link as an option.',
    'Scripture Search: look up a reference or search words and phrases across the 66 books, 1\u20132 Maccabees, Wisdom of Solomon, and 1\u20132 Enoch.',
    'Sync (optional): sign in with an email link, no password, to keep reading progress across devices. Progress otherwise saves in the browser and can be exported as a backup.',
    '5. References & Tools: Scripture Search, a glossary, maps and places, a Kings & Prophets chart (Eras 3\u20135), and biblical weights, measures and money with a quick converter.',
]

# ---------------------------------------------------------------- <noscript>
def noscript(data, title, subtitle, desc, polish=False):
    o = ['<noscript>', '  <article id="static-summary">',
         f'    <h1>{esc(SITE_NAME)}</h1>', f'    <p>{esc(subtitle)}</p>', f'    <p>{esc(desc)}</p>',
         '    <p>This page is an interactive study that needs JavaScript. A plain-text summary follows.</p>',
         '    <h2>Key facts</h2>', '    <ul>'] + [f'      <li>{esc(k)}</li>' for k in KEY_FACTS] + ['    </ul>',
         '    <h2>Choose your canon</h2>', f'    <p>{esc(data["canon_intro"])}</p>', '    <ul>']
    if polish:
        _i = o.index('    <h2>Choose your canon</h2>')
        o[_i:_i] = ['    <h2>Study tools</h2>', '    <ul>'] + [f'      <li>{esc(k)}</li>' for k in POLISH_TOOLS] + ['    </ul>']
    for c in data['canons']:
        o.append(f'      <li><strong>{esc(c["label"])}</strong>. Adds to the 66 books: {esc(c["adds"])}. Readings on this site shown: {esc(c["shown"])}. Reading plan in this setting: {fmt(c["chapters"])} chapters (each psalm counts as one).</li>')
    o += ['    </ul>', '    <h2>The nine chronological stops</h2>']
    for e in data['eras']:
        o += ['    <section>', f'      <h3>{esc(e["title"])}</h3>', f'      <p><strong>{esc(e["badge"])}</strong> \u00b7 {esc(e["dates"])}</p>',
              f'      <p>Ruling powers &amp; setting: {esc(e["empires"])}</p>', f'      <p>{esc(e["overview"])}</p>',
              '      <h4>Historical &amp; cultural backdrop</h4>', f'      <p>{esc(e["historicalContext"])}</p>',
              '      <h4>What you might miss (chronology &amp; method note)</h4>', f'      <p>{esc(e["blindSpotNote"])}</p>',
              '      <h4>Core theological turning points</h4>', '      <ul>'] + [f'        <li>{esc(a)}</li>' for a in e['theologicalAnchors']] + [
              '      </ul>', '      <h4>Reading blocks</h4>', '      <ul>']
        for b in e['blocks']:
            tag = '' if b['canon'] is None else f' [{esc(b["tag"])}]'
            opt = ' (optional)' if b['optional'] and not b['note'].startswith('Optional') else ''
            where = '' if b['all_canons'] else ' Shown in: ' + esc('; '.join(b['in_canons'])) + '.'
            links = ' '.join(f'<a href="{esc(u)}">{esc(l)}</a>' for l, u in b['links'])
            o.append(f'        <li>{esc(b["ref"])}{tag}{opt}: {esc(b["note"])}{end(b["note"])}{where} {links}'.rstrip() + '</li>')
        o += ['      </ul>', '    </section>']
    o += ['    <p>Report a possible error: <a href="https://docs.google.com/forms/d/e/1FAIpQLSdhiGi_LgRE845c-CO46hCugIkzW2-B2Y6Km1ARLroY1qgUfA/viewform">feedback form</a> \u00b7 <a href="' + LOGS_URL + '">verification logs</a></p>',
          '  </article>', '</noscript>']
    return '\n'.join(o) + '\n'

# ---------------------------------------------------------------- text files
def robots_txt(): return 'User-agent: *\nAllow: /\nSitemap: ' + SITE_URL + 'sitemap.xml\n'

def _stop_line(e): return f'{e["title"]} ({e["dates"]})'

def llms_txt(data, desc, polish=False):
    o = [f'# {SITE_NAME}', '', f'> {desc}', '', f'Site: {SITE_URL}',
         'A single-page interactive study: a beginner\u2019s primer, a chronological reading plan with progress tracking, five \u201cRed Threads\u201d that trace themes through every era, and a seminar tutor that compares how Christian traditions read each era.', '',
         '## Key facts', ''] + [f'- {k}' for k in KEY_FACTS] + ([''] + ['## Study tools', ''] + [f'- {k}' for k in POLISH_TOOLS] if polish else []) + ['', '## Canon options', '']
    for c in data['canons']:
        o.append(f'- [{c["label"]}]({SITE_URL}): adds to the 66 books: {c["adds"]}. Reading plan in this setting: {fmt(c["chapters"])} chapters.')
    o += ['', '## Chronological stops', '']
    for e in data['eras']:
        o.append(f'- [{_stop_line(e)}]({SITE_URL}): {e["overview"]}')
    o += ['', '## Optional', '', f'- [Full plain-text reference]({SITE_URL}llms-full.txt): every stop with its backdrop, theological turning points and reading list',
          f'- [Accuracy standard]({DOCS_URL}): how every statement is checked against Scripture', f'- [Verification logs]({LOGS_URL}): the check behind each era', '']
    return '\n'.join(o)

def llms_full_txt(data, desc, polish=False):
    o = [f'# {SITE_NAME} \u2013 full reference', '', f'> {desc}', '', f'Site: {SITE_URL}', '', '## Key facts', ''] + [f'- {k}' for k in KEY_FACTS] + ['']
    if polish: o += ['## Study tools', ''] + [f'- {k}' for k in POLISH_TOOLS] + ['']
    o += ['## Start here: a beginner\u2019s primer', '']
    for t, p in data['primer']: o += [f'### {t}', '', p, '']
    o += ['## Choose your canon', '', data['canon_intro'], '']
    for c in data['canons']:
        o += [f'### {c["label"]}', '', f'- Adds to the 66 books: {c["adds"]}', f'- Readings on this site shown: {c["shown"]}', f'- Reading plan in this setting: {fmt(c["chapters"])} chapters (each psalm counts as one)', '']
    o += ['## Tags used on the site', ''] + [f'- {data["badges"][k]}' for k in ('protestant', 'deuterocanonical', 'extra-canonical', 'historical-context')] + ['']
    o += ['## The nine chronological stops', '']
    for e in data['eras']:
        o += [f'### {e["title"]}', '', f'- Label: {e["badge"]}', f'- Dates: {e["dates"]}', f'- Ruling powers & setting: {e["empires"]}', '', e['overview'], '',
              '#### Historical & cultural backdrop', '', e['historicalContext'], '', '#### What you might miss (chronology & method note)', '', e['blindSpotNote'], '',
              '#### Core theological turning points', ''] + [f'- {a}' for a in e['theologicalAnchors']] + ['', '#### Reading blocks', '']
        for b in e['blocks']:
            tag = '' if b['canon'] is None else f' [{b["tag"]}]'
            opt = ' (optional)' if b['optional'] and not b['note'].startswith('Optional') else ''
            where = '' if b['all_canons'] else ' Shown in: ' + '; '.join(b['in_canons']) + '.'
            links = ' '.join(f'[{l}]({u})' for l, u in b['links'])
            o.append(f'- {b["ref"]}{tag}{opt}: {b["note"]}{end(b["note"])}{where} {links}'.rstrip())
        o.append('')
    o += ['## Sources and checks', '', f'- Accuracy standard: {DOCS_URL}', f'- Verification logs (one per era): {LOGS_URL}', '']
    return '\n'.join(o)

# ---------------------------------------------------------------- apply to the built page
def apply(s, staging_title, subtitle, desc, polish=False):
    """Returns (new page text, {file name: text}). The caller decides where the files go."""
    data = build_data(s)
    m = re.findall(r'<script type="application/ld\+json">.*?</script>', s, re.S)
    assert len(m) == 1, len(m)
    s = s.replace(m[0], jsonld_block(data, desc))
    old = '<svg fill="none" viewBox="0 0 24 24" stroke="#F7931A" stroke-width="1.5">'
    assert s.count(old) == 1
    s = s.replace(old, '<svg aria-hidden="true" focusable="false" fill="none" viewBox="0 0 24 24" stroke="#F7931A" stroke-width="1.5">')
    assert s.count('  </main>\n') == 1
    s = s.replace('  </main>\n', '  </main>\n\n  <!-- Plain-text summary for crawlers that do not run JavaScript (generated by tools/seo_geo.py; never shown to visitors with JavaScript) -->\n' + noscript(data, staging_title, subtitle, desc, polish), 1)
    files = {'robots.txt': robots_txt(), 'llms.txt': llms_txt(data, desc, polish), 'llms-full.txt': llms_full_txt(data, desc, polish)}
    return s, files, data
