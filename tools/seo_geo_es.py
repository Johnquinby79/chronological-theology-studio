# Spanish SEO + GEO (2026-12-16, John approved [t474u]: "You can fix the SEO and GEO issues and push it without my review").
# Called by tools/build_preview.py at the very end of a build, after the Spanish page, the creator pages and the llms files are written,
# so a rebuild keeps these changes on both the live pages (/, /es/, /creator/, /es/creator/) and the staging copies (preview/...).
#   1. /es/ JSON-LD: Spanish era names, descriptions and dates, stops list name, canon names and descriptions; url and @id under
#      https://theologytimeline.com/es/; dateModified 2026-12-16; image og-image-es.png.
#   2. /es/ Credits: the study narration credit names the Spanish voices Jorge (es-MX) and Paloma (es-US); the chapter audio credit says
#      names the BLL audio from AudioBiblia.org (Internet Archive backup) on pages with Phase 4 (live /es/ since the 2026-12-16 release, John t477u).
#   3. Creator pages: bidirectional hreflang (en, es, x-default). sitemap.xml is edited by hand (it is not generated).
#   4. llms.txt and llms-full.txt: a "Spanish edition" section.
#   5. /es/ <noscript> summary expanded to the structure of the English one (key facts, study tools, canon options, the nine stops), and the
#      English header accessibility labels written in Spanish.
#   6. og-image-es.png for /es/ (og:image, twitter:image, alt text); og:locale:alternate on the English and Spanish pages.
# Visible content, scripture and audio are not touched.
import html, json, os, re
from urllib.parse import quote

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
SITE = 'https://theologytimeline.com/'
ES = SITE + 'es/'
OG_ES = SITE + 'og-image-es.png'
OG_ES_ALT = ('Theology Timeline Studio: un ícono de libro abierto color naranja sobre el nombre del sitio, en un fondo gris oscuro, '
             'con el texto Estudio bíblico cronológico gratuito, De la Creación al Apocalipsis')
DATE_MODIFIED = '2026-12-16'
esc = lambda t: html.escape(t, quote=True)
end = lambda n: '' if n.rstrip().endswith(('.', '!', '?')) else '.'
fmt = lambda n: f'{n:,}'

def _rep(s, old, new, count=1):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('seo_geo_es', n, count, old[:120])
    return s.replace(old, new)

# ---------------------------------------------------------------- 6. social tags
def english_social(s):
    if 'og:locale:alternate' in s: return s
    return _rep(s, '  <meta property="og:locale" content="en_US" />\n',
                '  <meta property="og:locale" content="en_US" />\n  <meta property="og:locale:alternate" content="es_LA" />\n')

OLD_OG_ALT = 'Theology Timeline Studio: an orange open-book icon above the site name on a dark grey background'
def spanish_social(s):
    if 'og:locale:alternate' not in s:
        s = _rep(s, '  <meta property="og:locale" content="es_LA" />\n',
                 '  <meta property="og:locale" content="es_LA" />\n  <meta property="og:locale:alternate" content="en_US" />\n')
    s = _rep(s, '<meta property="og:image" content="' + SITE + 'og-image.png?v=2" />', '<meta property="og:image" content="' + OG_ES + '" />')
    s = _rep(s, '<meta name="twitter:image" content="' + SITE + 'og-image.png?v=2" />', '<meta name="twitter:image" content="' + OG_ES + '" />')
    s = _rep(s, '<meta property="og:image:alt" content="' + OLD_OG_ALT + '" />', '<meta property="og:image:alt" content="' + esc(OG_ES_ALT) + '" />')
    s = _rep(s, '<meta name="twitter:image:alt" content="' + OLD_OG_ALT + '" />', '<meta name="twitter:image:alt" content="' + esc(OG_ES_ALT) + '" />')
    return s

# ---------------------------------------------------------------- 5. header labels
HEADER = [
    ('<a href="#mainContent" class="a11y-skip">Skip to main content</a>', '<a href="#mainContent" class="a11y-skip">Saltar al contenido principal</a>'),
    ('<span id="currentPositionBadge">Start: Era 1 · Genesis 1–11</span>', '<span id="currentPositionBadge">Inicio: Era 1 · Génesis 1–11</span>'),
    ('<span id="currentPositionHint" class="sr-only">Goes to this reading block in the Timeline</span>', '<span id="currentPositionHint" class="sr-only">Va a este bloque de lectura en la línea de tiempo</span>'),
    ('aria-label="Sync progress across devices"', 'aria-label="Sincronizar el progreso entre dispositivos"'),
]
def spanish_header(s):
    for a, b in HEADER:
        if a in s: s = _rep(s, a, b)
        else: assert b in s, ('seo_geo_es header', a)
    m = re.search(r'(<a id="headerReportLink"[^>]*>)Report a possible error(<span class="sr-only"> \(opens in a new tab\)</span>)', s)
    if m:
        s = s.replace(m.group(0), m.group(1) + 'Reportar un posible error' + '<span class="sr-only"> (se abre en una pestaña nueva)</span>')
    else:
        assert re.search(r'<a id="headerReportLink"[^>]*>Reportar un posible error<span class="sr-only"> \(se abre en una pestaña nueva\)</span>', s), 'seo_geo_es header report link'
    return s

# ---------------------------------------------------------------- 2. Credits
CH_EN_ONLY = ('<li><strong>Audio de los capítulos bíblicos</strong> (solo en la versión en inglés): la Berean Standard Bible leída por Jordan Gilbert, '
              'Barry Hays y Bob Souer, transmitida desde <a href="https://openbible.com/audio/" target="_blank" rel="noopener">openbible.com'
              '<span class="sr-only"> (se abre en una pestaña nueva)</span></a>. Dominio público.</li>')
CH_LIVE = ('<li><strong>Audio de los capítulos bíblicos</strong> (solo en la versión en inglés por ahora; el audio en español estará disponible próximamente): '
           'la Berean Standard Bible leída por Jordan Gilbert, Barry Hays y Bob Souer, transmitida desde <a href="https://openbible.com/audio/" target="_blank" rel="noopener">openbible.com'
           '<span class="sr-only"> (se abre en una pestaña nueva)</span></a>. Dominio público.</li>')
CH_P4 = ('<li><strong>Audio de los capítulos bíblicos</strong>: en el lector de esta página en español, los 66 libros canónicos en la Santa Biblia libre Latinoamericano (BLL), '
         'transmitidos desde <a href="https://audiobiblia.org/" target="_blank" rel="noopener">AudioBiblia.org<span class="sr-only"> (se abre en una pestaña nueva)</span></a> '
         '(copia de respaldo en Internet Archive). Dominio público. Los libros deuterocanónicos y 1–2 Enoc todavía no tienen audio de capítulos en español.</li>')
NARR_OLD = ('<li><strong>Narración de estudio</strong> (solo en la versión en inglés por ahora: lecciones de cada era, palabras clave, Hilos rojos y perspectivas de las tradiciones): '
            'voces neuronales de Microsoft generadas por computadora (Brian y Emma), hechas con la herramienta de código abierto edge-tts. No son grabaciones humanas. '
            'Microsoft no ha publicado términos de licencia aparte para el audio hecho así, por lo que solo se usa en este estudio gratuito y sin fines comerciales.</li>')
NARR_NEW = ('<li><strong>Narración de estudio</strong> (la bienvenida de Comienza aquí, las lecciones de cada era, las guías de los bloques de lectura, los Estudios de palabras clave, '
            'los Hilos rojos, las perspectivas de las tradiciones, Referencias y herramientas y Acerca del creador): en español, voces neuronales de Microsoft generadas por computadora, '
            'Jorge (es-MX) y Paloma (es-US), hechas con la herramienta de código abierto edge-tts. No son grabaciones humanas. '
            'Microsoft no ha publicado términos de licencia aparte para el audio hecho así, por lo que solo se usa en este estudio gratuito y sin fines comerciales.</li>')
def spanish_credits(s):
    p4 = 'ES4_MAP' in s  # Phase 4 BLL chapter audio is on this page
    if CH_EN_ONLY in s: s = _rep(s, CH_EN_ONLY, CH_P4 if p4 else CH_LIVE)
    else: assert (CH_P4 if p4 else CH_LIVE) in s, 'seo_geo_es credits: chapter audio line'
    if NARR_OLD in s: s = _rep(s, NARR_OLD, NARR_NEW)
    else: assert NARR_NEW in s, 'seo_geo_es credits: narration line'
    return s

# ---------------------------------------------------------------- Spanish data from the built Spanish page
LABELS = {'protestant': 'Protestante (66 libros)', 'catholic': 'Católico (66 + los libros deuterocanónicos)',
          'orthodox': 'Ortodoxo oriental (los libros católicos + 1 Esdras, 3 Macabeos, Oración de Manasés, Salmo 151; 4 Macabeos como apéndice)',
          'ethiopian': 'Ortodoxo etíope (añade 1 Enoc, Jubileos y otros libros)', 'all': 'Mostrar todo'}
SHORT = {'protestant': 'Protestante', 'catholic': 'Católico', 'orthodox': 'Ortodoxo oriental', 'ethiopian': 'Ortodoxo etíope', 'all': 'Mostrar todo'}
ADDS = {'protestant': 'ninguno',
        'catholic': 'Tobit, Judit, las adiciones griegas a Ester, 1 y 2 Macabeos, Sabiduría, Eclesiástico, Baruc (con la Carta de Jeremías como Baruc 6), las adiciones griegas a Daniel',
        'orthodox': 'los libros católicos + 1 Esdras, 3 Macabeos, Oración de Manasés, Salmo 151; 4 Macabeos como apéndice',
        'ethiopian': '1 Enoc, Jubileos, Tobit, Judit, Ester griego, Sabiduría, Eclesiástico, Baruc y el resto de Jeremías, el resto de Daniel, 1 Esdras, 4 Esdras (Apocalipsis de Esdras), Oración de Manasés, Salmo 151 y los tres libros de Meqabyan',
        'all': 'todo lo que hay en el sitio'}
SHOWN = {'protestant': 'ninguna de las seis', 'catholic': '1 Macabeos, 2 Macabeos, Sabiduría', 'orthodox': '1 Macabeos, 2 Macabeos, Sabiduría',
         'ethiopian': '1 Enoc, Sabiduría', 'all': 'las seis, incluidos 2 Enoc y 3 Enoc'}
CHAPTERS = {'protestant': 1189, 'catholic': 1239, 'orthodox': 1239, 'ethiopian': 1316, 'all': 1468}
BADGES = {'extra-canonical': 'Extracanónico · No está en el canon protestante',
          'historical-context': 'Contexto histórico · Fuera del canon de 66 libros',
          'deuterocanonical': 'Deuterocanónico · Cánones católico y ortodoxo · No está en el canon protestante',
          'protestant': 'Canon protestante'}
CANON_INTRO = ('Las tradiciones cristianas difieren sobre qué libros forman parte del Antiguo Testamento. Elige un ajuste para mostrar las lecturas y los pasajes citados de ese canon. '
               'El estudio empieza con el canon protestante (66 libros); los demás ajustes añaden los libros que leen esas tradiciones. La historia del contexto de 400 años sigue visible en todos los ajustes, '
               'y tu progreso guardado se conserva al cambiar. 2 Enoc y 3 Enoc no están en el canon de ninguna iglesia, así que solo aparecen con Mostrar todo. '
               '3 Enoc tiene allí una tarjeta de resumen, pero su texto no está incluido.')
KEY_FACTS = [
    'De uso gratuito, sin necesidad de cuenta. El progreso de lectura se guarda en el navegador del visitante.',
    'No denominacional: describe cómo leen cada era las distintas tradiciones cristianas, sin clasificar a ninguna.',
    'Lectura en la página: los 66 libros canónicos y los libros deuterocanónicos en la Santa Biblia libre Latinoamericano (BLL, dominio público). Los enlaces abren la NTV en Bible Gateway; los libros deuterocanónicos abren la DHH.',
    'Las lecturas deuterocanónicas y extracanónicas (por ejemplo, 1 Macabeos, Sabiduría, 1–3 Enoc) siempre van señaladas.',
    'Cada lector elige un canon (el protestante es el predeterminado); el ajuste solo cambia qué lecturas se muestran.',
    'Narración en español (Jorge y Paloma) de la bienvenida, las lecciones de cada era, las guías de los bloques de lectura, los Estudios de palabras clave, los Hilos rojos, las perspectivas de las tradiciones y Referencias y herramientas.',
]
TOOLS_ES = [
    'Leer aquí: cada bloque de lectura abre su texto en la misma página, en la Santa Biblia libre Latinoamericano (BLL, dominio público), con un enlace a Bible Gateway (NTV; DHH para los libros deuterocanónicos) como opción.',
    'Búsqueda de la Escritura: busca una referencia o palabras y frases en los 66 libros, 1–2 Macabeos, Sabiduría y 1–2 Enoc, y en el contenido del estudio.',
    'Sincronización (opcional): inicia sesión con un enlace enviado a tu correo o con Google, sin contraseña, para conservar tu progreso de lectura en todos tus dispositivos. Si no, el progreso se guarda en el navegador y se puede exportar como copia de seguridad.',
    '5. Referencias y herramientas: búsqueda de la Escritura, un glosario, mapas y lugares, un cuadro de reyes y profetas (Eras 3–5) y pesas, medidas y dinero bíblicos con un conversor rápido.',
]

def _urlq(q): return quote(q, safe="-_.!~*'()")

def spanish_data(s):
    import seo_geo
    d = seo_geo.extract(s)
    assert len(d['ERAS']) == 9 and len(d['CANON_OPTIONS']) == 5
    bg = json.load(open(os.path.join(TOOLS, 'i18n', 'es', 'books.json'), encoding='utf-8'))['bg']
    keys = sorted(bg, key=len, reverse=True)
    def esq(q):
        return ''.join(next((bg[k] + p[len(k):] for k in keys if p == k or p.startswith(k + ' ')), p) for p in re.split(r'(;\s*)', q))
    eras = []
    for e in d['ERAS']:
        blocks = []
        for b in e['blocks']:
            ref, links = b['ref'], []
            if ref == 'Davidic Psalms': ref = 'Salmos de David'
            ver = b.get('v')
            if b.get('q'):
                v = ver or 'NLT'; v = {'NLT': 'NTV', 'NRSVUE': 'DHH'}.get(v, v)
                links.append(('Leer en Bible Gateway (%s)' % v, 'https://www.biblegateway.com/passage/?search=%s&version=%s' % (_urlq(esq(b['q'])), v)))
            if b.get('psalms'):
                groups = seo_geo.compress_nums(b['psalms'])
                ps = 'Salmo%s %s' % ('s' if len(b['psalms']) > 1 else '', ', '.join(groups))
                ref = ps if b['ref'] == 'Davidic Psalms' else f"{ref} + {ps}"
                links.append((f'Leer {ps} (NTV)', 'https://www.biblegateway.com/passage/?search=%s&version=NTV' % _urlq(esq('; '.join('Psalm ' + g.replace('\u2013', '-') for g in groups)))))
            if b.get('extUrl'): links.append((b.get('extLabel') or 'Leer en línea', b['extUrl']))
            bk = d['CANON_BLOCK_BOOK'].get(b['id'])
            inc = [SHORT[c] for c in ('protestant', 'catholic', 'orthodox', 'ethiopian', 'all') if (not bk) or d['CANON_SETS'][c] is None or bk in d['CANON_SETS'][c]]
            blocks.append({'ref': ref, 'note': b.get('note', ''), 'links': links, 'canon': b.get('canon'), 'optional': bool(b.get('optional')),
                           'tag': BADGES.get(b.get('canon') or 'protestant'), 'in_canons': inc, 'all_canons': len(inc) == 5})
        eras.append(dict(e, blocks=blocks))
    return {'eras': eras}

# ---------------------------------------------------------------- 1. JSON-LD
def spanish_jsonld(s):
    data = spanish_data(s)
    m = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    assert len(m) == 1
    j = json.loads(m[0])
    person = {'@type': 'Person', 'name': 'John N. Quinby'}
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    stops = []
    for i, e in enumerate(data['eras'], 1):
        stops.append({'@type': 'LearningResource', '@id': f'{ES}#stop-{e["id"]}', 'name': e['title'], 'alternateName': e['badge'],
                      'description': e['overview'], 'temporalCoverage': e['dates'], 'position': i, 'inLanguage': 'es',
                      'isAccessibleForFree': True, 'isPartOf': {'@id': ES + '#study'}})
    graph = [
        {'@type': 'WebSite', '@id': ES + '#website', 'name': 'Theology Timeline Studio', 'alternateName': 'Theology Timeline Studio – Estudio bíblico cronológico',
         'url': ES, 'description': desc, 'inLanguage': 'es', 'publisher': person, 'creator': person, 'image': OG_ES},
        {'@type': 'LearningResource', '@id': ES + '#study', 'name': 'Theology Timeline Studio', 'description': desc, 'url': ES, 'inLanguage': 'es',
         'isAccessibleForFree': True, 'learningResourceType': 'Estudio bíblico cronológico', 'educationalUse': 'Autoaprendizaje',
         'audience': {'@type': 'EducationalAudience', 'educationalRole': 'student', 'audienceType': 'Lectores de la Biblia autodidactas, incluidos quienes la leen por primera vez'},
         'about': [{'@type': 'Thing', 'name': 'La Biblia'}, {'@type': 'Thing', 'name': 'Plan de lectura bíblica cronológico'}],
         'creator': person, 'publisher': person, 'isPartOf': {'@id': ES + '#website'}, 'dateModified': DATE_MODIFIED,
         'hasPart': [{'@id': x['@id']} for x in stops]},
    ] + stops + [
        {'@type': 'ItemList', '@id': ES + '#stops', 'name': 'Las nueve paradas cronológicas (de la Era 1 a la Era 8 y el puente de 400 años)', 'numberOfItems': len(stops),
         'itemListOrder': 'https://schema.org/ItemListOrderAscending',
         'itemListElement': [{'@type': 'ListItem', 'position': x['position'], 'item': {'@id': x['@id']}} for x in stops]},
        {'@type': 'ItemList', '@id': ES + '#canons', 'name': 'Opciones de canon (Tu canon)', 'numberOfItems': 5,
         'itemListElement': [{'@type': 'ListItem', 'position': i, 'item': {'@type': 'DefinedTerm', 'name': LABELS[c], 'termCode': c,
                              'description': f"{SHORT[c]}. Añade a los 66 libros: {ADDS[c]}. Plan de lectura con este ajuste: {fmt(CHAPTERS[c])} capítulos."}} for i, c in enumerate(LABELS, 1)]},
    ]
    assert len(j['@graph']) == len(graph), (len(j['@graph']), len(graph))
    txt = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2)
    return s.replace('<script type="application/ld+json">' + m[0] + '</script>', '<script type="application/ld+json">\n  ' + txt.replace('\n', '\n  ') + '\n  </script>', 1)

# ---------------------------------------------------------------- 5. <noscript>
FORM_ES = 'https://docs.google.com/forms/d/e/1FAIpQLScIgpkiAnv_VbbMlbqFqttAGu4uDdJOhCLL38mPSu8-d8zepg/viewform'
LOGS = 'https://github.com/Johnquinby79/chronological-theology-studio/tree/main/docs/verification'
def spanish_noscript(s):
    data = spanish_data(s)
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    o = ['<noscript>', '  <article id="static-summary" lang="es">',
         '    <h1>Theology Timeline Studio</h1>', '    <p>Estudio bíblico cronológico · De la Creación al Apocalipsis · Elige tu canon</p>', f'    <p>{esc(desc)}</p>',
         '    <p>Esta página es un estudio interactivo que necesita JavaScript. A continuación hay un resumen en texto.</p>',
         '    <h2>Datos clave</h2>', '    <ul>'] + [f'      <li>{esc(k)}</li>' for k in KEY_FACTS] + ['    </ul>',
         '    <h2>Herramientas de estudio</h2>', '    <ul>'] + [f'      <li>{esc(k)}</li>' for k in TOOLS_ES] + ['    </ul>',
         '    <h2>Elige tu canon</h2>', f'    <p>{esc(CANON_INTRO)}</p>', '    <ul>']
    for c in LABELS:
        o.append(f'      <li><strong>{esc(LABELS[c])}</strong>. Añade a los 66 libros: {esc(ADDS[c])}. Lecturas de este sitio que se muestran: {esc(SHOWN[c])}. Plan de lectura con este ajuste: {fmt(CHAPTERS[c])} capítulos (cada salmo cuenta como uno).</li>')
    o += ['    </ul>', '    <h2>Las nueve paradas cronológicas</h2>']
    for e in data['eras']:
        o += ['    <section>', f'      <h3>{esc(e["title"])}</h3>', f'      <p><strong>{esc(e["badge"])}</strong> · {esc(e["dates"])}</p>',
              f'      <p>Potencias dominantes y contexto: {esc(e["empires"])}</p>', f'      <p>{esc(e["overview"])}</p>',
              '      <h4>Trasfondo histórico y cultural</h4>', f'      <p>{esc(e["historicalContext"])}</p>',
              '      <h4>Lo que podrías pasar por alto (nota sobre cronología y método)</h4>', f'      <p>{esc(e["blindSpotNote"])}</p>',
              '      <h4>Principales puntos de inflexión teológicos</h4>', '      <ul>'] + [f'        <li>{esc(a)}</li>' for a in e['theologicalAnchors']] + [
              '      </ul>', '      <h4>Bloques de lectura</h4>', '      <ul>']
        for b in e['blocks']:
            tag = '' if b['canon'] is None else f' [{esc(b["tag"])}]'
            opt = ' (opcional)' if b['optional'] and not b['note'].startswith('Opcional') else ''
            where = '' if b['all_canons'] else ' Se muestra en: ' + esc('; '.join(b['in_canons'])) + '.'
            links = ' '.join(f'<a href="{esc(u)}">{esc(l)}</a>' for l, u in b['links'])
            o.append(f'        <li>{esc(b["ref"])}{tag}{opt}: {esc(b["note"])}{end(b["note"])}{where} {links}'.rstrip() + '</li>')
        o += ['      </ul>', '    </section>']
    o += ['    <p>Reportar un posible error: <a href="' + FORM_ES + '">formulario de comentarios</a> · <a href="' + LOGS + '">registros de verificación</a></p>',
          '    <p>Versión en inglés: <a href="' + SITE + '">theologytimeline.com</a></p>',
          '  </article>', '</noscript>']
    new = '\n'.join(o)
    assert s.count('<noscript>') == 1
    a = s.index('<noscript>\n  <article id="static-summary"'); b = s.index('</noscript>', a) + len('</noscript>')
    return s[:a] + new + s[b:]

def spanish_page(s):
    s = spanish_social(s)
    s = spanish_header(s)
    s = spanish_credits(s)
    s = spanish_jsonld(s)
    s = spanish_noscript(s)
    for bad in ('sin ' + 'anuncios', 'gratis ' + 'para ' + 'siempre'):
        assert bad not in s.lower(), bad
    return s

# ---------------------------------------------------------------- 3. creator hreflang
def creator_hreflang(s, live):
    en = SITE + ('creator/' if live else 'preview/creator/')
    es = SITE + ('es/creator/' if live else 'preview/es/creator/')
    pt = SITE + ('pt/creator/' if live else 'preview/pt/creator/')  # pt-BR added 2026-12-21 after the Brazilian Portuguese live release
    links = ('  <link rel="alternate" hreflang="en" href="' + en + '" />\n  <link rel="alternate" hreflang="es" href="' + es + '" />\n'
             '  <link rel="alternate" hreflang="pt-BR" href="' + pt + '" />\n'
             '  <link rel="alternate" hreflang="x-default" href="' + en + '" />\n')
    s = re.sub(r'  <link rel="alternate" hreflang="[^"]+" href="[^"]+" />\n', '', s)
    return _rep(s, '</head>', links + '</head>')

# ---------------------------------------------------------------- 4. llms files
LLMS_MARK = '## Spanish edition (edición en español)'
LLMS = '\n'.join([
    LLMS_MARK, '',
    '- [Theology Timeline Studio en español](' + ES + '): the full study in Spanish, with the same nine chronological stops from Creation to Revelation (de la Creación al Apocalipsis), the timeline and reading plan, Red Threads (Hilos rojos), the Seminar Tutor (Tutor de seminario), Key Word Studies (Estudios de palabras clave), Tradition Perspectives and References & Tools (Referencias y herramientas). Free to use and non-denominational, like the English edition.',
    '- Scripture reader: the in-site reader on the Spanish page uses the public-domain Santa Biblia libre Latinoamericano (BLL) for the 66 canonical books and the 14 deuterocanonical books. Bible Gateway links on the Spanish page open the NTV for the canonical books and the DHH for deuterocanonical books.',
    '- Spanish Bible chapter audio: all 66 canonical books have Spanish BLL chapter audio in the in-site reader on the Spanish page, streamed from AudioBiblia.org (public domain), with the Internet Archive copy (01-genesis-audio-completo) as an automatic fallback. The deuterocanonical books and 1–2 Enoch show a Spanish note saying chapter audio is not yet available for that book.',
    '- Spanish narration: Listen buttons read the Start Here welcome, the era lessons, the reading-block guides, the Key Word Studies, the Red Threads, the Tradition Perspectives, References & Tools and About the creator in Spanish, with a choice of two computer-generated voices, Jorge (es-MX) and Paloma (es-US).',
    '- Canon settings: the same five options, in Spanish: Protestante (66 libros), Católico, Ortodoxo oriental, Ortodoxo etíope and Mostrar todo. Deuterocanonical and extra-canonical readings are tagged in Spanish too.',
    '- [Página del creador en español](' + ES + 'creator/): the creator card of John N. Quinby in Spanish.',
    '- Language versions: the English and Spanish pages link to each other (hreflang en / es), and a footer switcher changes language.',
    ''])
LLMS_FULL = LLMS + '\n'.join([
    '## Edición en español: datos clave', '',
    '- De uso gratuito, sin necesidad de cuenta. El progreso de lectura se guarda en el navegador del visitante.',
    '- No denominacional: describe cómo leen cada era las distintas tradiciones cristianas, sin clasificar a ninguna.',
    '- Nueve eras en orden de la historia, de Génesis al Apocalipsis, incluido el puente intertestamentario de 400 años.',
    '- Lectura en la página en la Santa Biblia libre Latinoamericano (BLL, dominio público); enlaces a la NTV y, para los libros deuterocanónicos, a la DHH en Bible Gateway.',
    '- Las lecturas deuterocanónicas y extracanónicas (por ejemplo, 1 Macabeos, Sabiduría, 1–3 Enoc) siempre van señaladas.',
    ''])

def llms(folder):
    for name, add in (('llms.txt', LLMS), ('llms-full.txt', LLMS_FULL)):
        p = os.path.join(folder, name)
        if not os.path.exists(p): continue
        t = open(p, encoding='utf-8').read()
        if LLMS_MARK in t:  # Spanish Phase 4 live (John t477u): refresh the section text if it changed
            end = '\n## Optional\n' if name == 'llms.txt' else '\n## Edición en español: datos clave\n'
            a = t.index(LLMS_MARK); b = t.index(end, a)
            nt = t[:a] + add.rstrip('\n') + '\n' + t[b:]
            if nt != t: open(p, 'w', encoding='utf-8', newline='\n').write(nt); print('refreshed', p)
            continue
        anchor = '\n## Optional\n' if name == 'llms.txt' else '\n## Sources and checks\n'
        assert t.count(anchor) == 1, (name, anchor)
        t = t.replace(anchor, '\n' + add + anchor, 1)
        open(p, 'w', encoding='utf-8', newline='\n').write(t)
        print('updated', p)

def apply_build(out_dir, live, write_es=True):
    """out_dir: the folder holding the built English page (repo root for live, preview/ for staging)."""
    p = os.path.join(out_dir, 'index.html')
    s = open(p, encoding='utf-8').read()
    t = english_social(s)
    if t != s: open(p, 'w', encoding='utf-8').write(t); print('updated', p)
    if write_es:
        pe = os.path.join(out_dir, 'es', 'index.html')
        if os.path.exists(pe):
            s = open(pe, encoding='utf-8').read(); t = spanish_page(s)
            if t != s: open(pe, 'w', encoding='utf-8').write(t); print('updated', pe)
        for c in (os.path.join(out_dir, 'creator', 'index.html'), os.path.join(out_dir, 'es', 'creator', 'index.html')):
            if os.path.exists(c):
                s = open(c, encoding='utf-8').read(); t = creator_hreflang(s, live)
                if t != s: open(c, 'w', encoding='utf-8').write(t); print('updated', c)
    llms(out_dir)
