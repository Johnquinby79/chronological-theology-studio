#!/usr/bin/env python3
# Spanish Phase 2 (staging): the Spanish digital contact card (/preview/es/creator/ on staging, /es/creator/ on a live release),
# generated from the finished English creator page (tools/creator_share.py + tools/dark_theme.py) with the strings below.
# Same layout and polish as /creator/; a subtle "English · Español" switcher; Start reading points to https://theologytimeline.com/es/.
# Never carries John's book line (that line is only on the main-site Meet the Creator card). Money wording: "gratis" / "de uso gratuito".
# Assets: own QR code + story image (they encode the Spanish card URL) and manifest; photo, audio and home-screen icons are shared
# from the English page (../../john-quinby-creator.webp, ../../audio/, ../../creator/icon-*.png).
#   PYTHONPATH=<segno + Pillow> python3 tools/i18n/es/creator_es.py --assets   (staging QR/story -> preview/es/creator/,
#   live-flip QR/story -> tools/i18n/es/creator_live/; the link-preview image creator-card-es.png in both)
import inspect, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(os.path.dirname(HERE)); REPO = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
SITE = 'https://theologytimeline.com'
ES_SITE = SITE + '/es/'
STORY = 'tarjeta-de-john-qr-1080x1920.png'
OG = 'creator-card-es.png'
LIVE_DIR = os.path.join(HERE, 'creator_live')
def page_url(live): return SITE + ('/es/creator/' if live else '/preview/es/creator/')
def en_url(live): return SITE + ('/creator/' if live else '/preview/creator/')
NOTE_EN = None
def _note():
    import creator_note
    d = json.load(open(os.path.join(HERE, 'dict.json'), encoding='utf-8'))
    return creator_note.TEXT, d[creator_note.TEXT]
# (English, Spanish): every English string must be found in the English page, so an English edit stops the build.
PAIRS = [
    ('<html lang="en">', '<html lang="es">'),
    ('STAGING · John Quinby, creator of Theology Timeline Studio | Theology Timeline Studio', 'STAGING · John Quinby, creador de Theology Timeline Studio | Theology Timeline Studio'),
    ('John Quinby, creator of Theology Timeline Studio | Theology Timeline Studio', 'John Quinby, creador de Theology Timeline Studio | Theology Timeline Studio'),
    ('Meet John Quinby, creator of Theology Timeline Studio, a free-to-use, non-denominational, chronological Bible study. Hear his note, then start reading from Creation to Revelation.',
     'Conoce a John Quinby, creador de Theology Timeline Studio, un estudio bíblico cronológico, no denominacional y de uso gratuito. Escucha su nota y empieza a leer de la Creación al Apocalipsis.'),
    ('content="John Quinby, creator of Theology Timeline Studio"', 'content="John Quinby, creador de Theology Timeline Studio"'),
    ('John Quinby, creator of Theology Timeline Studio: his photo beside his name, the site name and the line A free-to-use, chronological Bible study',
     'John Quinby, creador de Theology Timeline Studio: su foto junto a su nombre, el nombre del sitio y la frase Un estudio bíblico cronológico de uso gratuito'),
    ('<meta property="og:locale" content="en_US" />', '<meta property="og:locale" content="es_LA" />'),
    ('creator-card.png?v=1', OG + '?v=1'),
    ('content="John&#x27;s Card"', 'content="Tarjeta de John"'),
    ('"jobTitle": "Creator of Theology Timeline Studio"', '"jobTitle": "Creador de Theology Timeline Studio"'),
    ('"description": "Creator of Theology Timeline Studio, a free-to-use, non-denominational, chronological Bible study."',
     '"description": "Creador de Theology Timeline Studio, un estudio bíblico cronológico, no denominacional y de uso gratuito."'),
    ('aria-label="Close the QR code and show John&#x27;s card"', 'aria-label="Cerrar el código QR y mostrar la tarjeta de John"'),
    ('alt="John Quinby, creator of Theology Timeline Studio"', 'alt="John Quinby, creador de Theology Timeline Studio"'),
    ('<p class="qf-kicker">Meet the creator</p>', '<p class="qf-kicker">Conoce al creador</p>'),
    ('<p class="qf-role">Creator of Theology Timeline Studio</p>', '<p class="qf-role">Creador de Theology Timeline Studio</p>'),
    ('QR code that opens the Theology Timeline Studio creator page', 'Código QR que abre la página del creador de Theology Timeline Studio'),
    ('Scan to open John&#x27;s card', 'Escanea para abrir la tarjeta de John'),
    ('<div class="banner" role="note">Staging copy: not indexed. The live site is <a href="https://theologytimeline.com/">theologytimeline.com</a>.</div>',
     '<div class="banner" role="note">Copia de prueba (staging): no se indexa. El sitio en vivo es <a href="https://theologytimeline.com/es/">theologytimeline.com/es/</a>.</div>'),
    ('<a class="brand" href="../" aria-label="Theology Timeline Studio home">', '<a class="brand" href="' + ES_SITE + '" aria-label="Inicio de Theology Timeline Studio">'),
    ('<span>Free-to-use chronological Bible study</span>', '<span>Estudio bíblico cronológico de uso gratuito</span>'),
    ('<p class="kicker">Meet the creator</p>', '<p class="kicker">Conoce al creador</p>'),
    ('<p class="role">Creator of Theology Timeline Studio</p>', '<p class="role">Creador de Theology Timeline Studio</p>'),
    ('<p class="enjoy">Enjoy.</p>', '<p class="enjoy">Disfrútalo.</p>'),
    ('<span class="lbl">Listen to John</span>', '<span class="lbl">Escuchar a John (en inglés)</span>'),
    ("'Listen to John'", "'Escuchar a John (en inglés)'"),
    ("'Could not play: tap to retry'", "'No se pudo reproducir: toca para reintentar'"),
    ("'Pause'", "'Pausa'"), ("'Resume'", "'Continuar'"),
    ('<a class="btn btn-start" href="../?ref=creator-page">Start reading</a>', '<a class="btn btn-start" href="' + ES_SITE + '?ref=creator-page">Empezar a leer</a>'),
    ('</svg>Share</button>', '</svg>Compartir</button>'),
    ('</svg>QR code</button>', '</svg>Código QR</button>'),
    ('<h3 id="ccQrH">QR code</h3>', '<h3 id="ccQrH">Código QR</h3>'),
    ('<p>Scan with a phone camera to open the creator page.</p>', '<p>Escanéalo con la cámara del teléfono para abrir la página del creador.</p>'),
    ('</svg>Download QR (PNG)</a>', '</svg>Descargar QR (PNG)</a>'),
    ('download="theology-timeline-studio-creator-qr.png"', 'download="theology-timeline-studio-creador-qr.png"'),
    ('</svg>Save card image</a>', '</svg>Guardar imagen de la tarjeta</a>'),
    ('johns-card-qr-1080x1920.png', STORY),
    ('<button type="button" class="cn-btn" data-cc-qr-close>Close</button>', '<button type="button" class="cn-btn" data-cc-qr-close>Cerrar</button>'),
    ('"John Quinby: creator of Theology Timeline Studio"', '"John Quinby: creador de Theology Timeline Studio"'),
    ('"Meet John, the creator of Theology Timeline Studio, a free-to-use, chronological Bible study. Tap to hear his note."',
     '"Conoce a John, el creador de Theology Timeline Studio, un estudio bíblico cronológico de uso gratuito. Toca para escuchar su nota (en inglés)."'),
    ("'Link copied'", "'Enlace copiado'"), ("'Copy this link:'", "'Copia este enlace:'"),
    ('<span class="sr-only"> (opens in a new tab)</span>', '<span class="sr-only"> (se abre en una pestaña nueva)</span>'),
    # shared files one folder further up
    ('src="../john-quinby-creator.webp"', 'src="../../john-quinby-creator.webp"'),
    ('src="../audio/creator-john.mp3"', 'src="../../audio/creator-john.mp3"'),
    ('href="apple-touch-icon.png"', 'href="../../creator/apple-touch-icon.png"'),
]
FOOT_EN = 'Theology Timeline Studio is free to use. <a href="https://www.facebook.com/theologytimelinestudio"'
FOOT_ES = 'Theology Timeline Studio es de uso gratuito. <a href="https://www.facebook.com/theologytimelinestudio"'
SW_CSS = '\n    .foot .lang-sw { white-space: nowrap; } .foot .lang-sw a { color: inherit; }\n'
def _rep(s, a, b):
    assert a in s, ('creator_es: not found', a[:100]); return s.replace(a, b)
def switcher(lang):
    # Português added 2026-12-21 after the Brazilian Portuguese live release (live /pt/creator/).
    if lang == 'es': return ' · <span class="lang-sw"><a href="../../creator/" hreflang="en" lang="en">English</a> · <span aria-current="true">Español</span> · <a href="../../pt/creator/" hreflang="pt-BR" lang="pt-BR">Português</a></span>'
    return ' · <span class="lang-sw"><span aria-current="true">English</span> · <a href="../es/creator/" hreflang="es" lang="es">Español</a> · <a href="../pt/creator/" hreflang="pt-BR" lang="pt-BR">Português</a></span>'
def english_switcher(en_html):
    """Adds the subtle English · Español switcher to the English creator page (staging only until SPANISH_P2_LIVE)."""
    if 'class="lang-sw"' in en_html: return en_html
    i = en_html.index(FOOT_EN); j = en_html.index('</p>', i)
    en_html = en_html[:j] + switcher('en') + en_html[j:]
    return en_html.replace('</style>\n</head>', SW_CSS + '</style>\n</head>', 1) if '</style>\n</head>' in en_html else en_html.replace('</head>', '<style>' + SW_CSS + '</style>\n</head>', 1)
def build(en_html, live):
    s = en_html
    note_en, note_es = _note()
    import html as H
    s = _rep(s, H.escape(note_en), H.escape(note_es, quote=False))
    for a, b in PAIRS:
        if a.startswith('STAGING') and live: continue
        if a.startswith('John Quinby, creator of Theology Timeline Studio | ') and not live: continue
        if a.startswith('<div class="banner"') and live: continue
        s = _rep(s, a, b)
    s = s.replace(en_url(live), page_url(live))  # canonical, og:url, JSON-LD, share URL, QR text
    s = s.replace(en_url(live).replace('https://', ''), page_url(live).replace('https://', ''))
    s = s.replace('"url": "https://theologytimeline.com/"', '"url": "' + ES_SITE + '"')
    s = _rep(s, FOOT_EN, FOOT_ES)
    i = s.index(FOOT_ES); j = s.index('</p>', i); s = s[:j] + switcher('es') + s[j:]
    s = s.replace('</head>', '  <link rel="alternate" hreflang="en" href="' + en_url(live) + '" />\n  <link rel="alternate" hreflang="es" href="' + page_url(live) + '" />\n</head>', 1)
    s = s.replace('</style>\n</head>', SW_CSS + '</style>\n</head>', 1) if '</style>\n</head>' in s else s
    for bad in ('sin anuncios', 'gratis para siempre', 'no ads', 'free forever', 'Sound Money', 'Alternate Dawn', 'a.co/'):
        assert bad.lower() not in s.lower(), ('creator_es: banned text', bad)
    left = [t for t in re.findall(r'>([^<>{}]*[A-Za-z]{4,}[^<>{}]*)<', re.sub(r'<(script|style)\b.*?</\1>', '', s, flags=re.S)) if re.search(r'\b(the|and|to|of|your|tap|open|card|creator|read)\b', t, re.I) and 'Theology Timeline Studio' != t.strip() and 'theologytimeline.com' not in t]
    assert not left, ('creator_es: English left', left[:5])
    return s
def manifest(en_manifest):
    m = json.loads(en_manifest)
    m.update({'name': 'Tarjeta de John – Theology Timeline Studio', 'short_name': 'Tarjeta de John', 'lang': 'es',
              'description': 'Abre la tarjeta de John Quinby para Theology Timeline Studio con su código QR listo para escanear.'})
    for ic in m['icons']: ic['src'] = '../../creator/' + ic['src']
    return json.dumps(m, ensure_ascii=False, indent=2) + '\n'
def write(en_html, en_manifest, live):
    d = os.path.join(REPO, 'es' if live else os.path.join('preview', 'es'), 'creator'); os.makedirs(d, exist_ok=True)
    s = build(en_html, live)
    s = s.replace('href="manifest.webmanifest"', 'href="manifest.webmanifest"')
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    open(os.path.join(d, 'manifest.webmanifest'), 'w', encoding='utf-8').write(manifest(en_manifest))
    if live:
        import shutil
        for f in ('qr.svg', 'qr.png', STORY, OG): shutil.copyfile(os.path.join(LIVE_DIR, f), os.path.join(d, f))
    for f in ('qr.svg', 'qr.png', STORY, OG): assert os.path.exists(os.path.join(d, f)), ('creator_es: run --assets first', f)
    return os.path.join(d, 'index.html')
# ---- static assets (segno + Pillow): same drawing code as tools/creator_share.py with the Spanish words
def _es_func(fn, subs):
    import creator_share
    src = inspect.getsource(getattr(creator_share, fn))
    for a, b in subs: assert a in src, (fn, a); src = src.replace(a, b)
    ns = dict(vars(creator_share)); exec(src, ns); return ns[fn]
def assets():
    import creator_share
    story = _es_func('make_story', [("'MEET THE CREATOR'", "'CONOCE AL CREADOR'"), ("'Creator of Theology Timeline Studio'", "'Creador de Theology Timeline Studio'"),
                                     ('"Scan to open John’s card"', '"Escanea para abrir la tarjeta de John"')])
    og = _es_func('make_og', [("'MEET THE CREATOR'", "'CONOCE AL CREADOR'"), ("'Creator of'", "'Creador de'"),
                              ("'A free-to-use, chronological Bible study'", "'Un estudio bíblico cronológico de uso gratuito'"),
                              ("'Creation to Revelation  ·  theologytimeline.com'", "'De la Creación al Apocalipsis  ·  theologytimeline.com/es'")])
    st = os.path.join(REPO, 'preview', 'es', 'creator'); os.makedirs(st, exist_ok=True); os.makedirs(LIVE_DIR, exist_ok=True)
    print('staging QR', creator_share.make_qr(page_url(False) + '?ref=qr', st))
    print('live-flip QR', creator_share.make_qr(page_url(True) + '?ref=qr', LIVE_DIR))
    story(page_url(False) + '?ref=qr', os.path.join(st, STORY)); story(page_url(True) + '?ref=qr', os.path.join(LIVE_DIR, STORY))
    og(os.path.join(st, OG)); og(os.path.join(LIVE_DIR, OG))
if __name__ == '__main__':
    if '--assets' in sys.argv: assets()
    else: print('usage: PYTHONPATH=<segno + Pillow> python3 tools/i18n/es/creator_es.py --assets')
