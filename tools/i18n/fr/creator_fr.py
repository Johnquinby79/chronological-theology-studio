#!/usr/bin/env python3
# French staging (Week 2 language rollout, 2026-12-28): the French digital contact card (/preview/fr/creator/),
# generated from the finished English creator page (tools/creator_share.py + tools/dark_theme.py) with the strings below.
# Modeled on tools/i18n/pt/creator_pt.py. Own QR code and story image encode the French card URL (made by --assets with segno + Pillow).
# Never carries John's book line (that line is only on the main-site Meet the Creator card).
import inspect, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(os.path.dirname(HERE)); REPO = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
SITE = 'https://theologytimeline.com'
FR_SITE = SITE + '/fr/'
STORY = 'carte-de-john-qr-1080x1920.png'
OG = 'creator-card.png'
def page_url(live): return SITE + ('/fr/creator/' if live else '/preview/fr/creator/')
def en_url(live): return SITE + ('/creator/' if live else '/preview/creator/')
def _note():
    import creator_note
    d = json.load(open(os.path.join(HERE, 'dict.json'), encoding='utf-8'))
    return creator_note.TEXT, d[creator_note.TEXT]
PAIRS = [
    ('<html lang="en">', '<html lang="fr">'),
    ('STAGING · John Quinby, creator of Theology Timeline Studio | Theology Timeline Studio', 'STAGING · John Quinby, créateur de Theology Timeline Studio | Theology Timeline Studio'),
    ('John Quinby, creator of Theology Timeline Studio | Theology Timeline Studio', 'John Quinby, créateur de Theology Timeline Studio | Theology Timeline Studio'),
    ('Meet John Quinby, creator of Theology Timeline Studio, a free-to-use, non-denominational, chronological Bible study. Hear his note, then start reading from Creation to Revelation.',
     'Découvrez John Quinby, créateur de Theology Timeline Studio, une étude biblique chronologique, gratuite et non confessionnelle. Écoutez son message puis commencez la lecture de la Création à l’Apocalypse.'),
    ('content="John Quinby, creator of Theology Timeline Studio"', 'content="John Quinby, créateur de Theology Timeline Studio"'),
    ('John Quinby, creator of Theology Timeline Studio: his photo beside his name, the site name and the line A free-to-use, chronological Bible study',
     'John Quinby, créateur de Theology Timeline Studio : sa photo à côté de son nom, le nom du site et la mention Une étude biblique chronologique gratuite'),
    ('<meta property="og:locale" content="en_US" />', '<meta property="og:locale" content="fr_FR" />'),
    ('content="John&#x27;s Card"', 'content="Carte de John"'),
    ('"jobTitle": "Creator of Theology Timeline Studio"', '"jobTitle": "Créateur de Theology Timeline Studio"'),
    ('"description": "Creator of Theology Timeline Studio, a free-to-use, non-denominational, chronological Bible study."',
     '"description": "Créateur de Theology Timeline Studio, une étude biblique chronologique, gratuite et non confessionnelle."'),
    ('aria-label="Close the QR code and show John&#x27;s card"', 'aria-label="Fermer le code QR et afficher la carte de John"'),
    ('alt="John Quinby, creator of Theology Timeline Studio"', 'alt="John Quinby, créateur de Theology Timeline Studio"'),
    ('<p class="qf-kicker">Meet the creator</p>', '<p class="qf-kicker">Rencontrer le créateur</p>'),
    ('<p class="qf-role">Creator of Theology Timeline Studio</p>', '<p class="qf-role">Créateur de Theology Timeline Studio</p>'),
    ('QR code that opens the Theology Timeline Studio creator page', 'Code QR qui ouvre la page du créateur de Theology Timeline Studio'),
    ('Scan to open John&#x27;s card', 'Scannez pour ouvrir la carte de John'),
    ('<div class="banner" role="note">Staging copy: not indexed. The live site is <a href="https://theologytimeline.com/">theologytimeline.com</a>.</div>',
     '<div class="banner" role="note">Copie de prévisualisation : non indexée. Le site en ligne est <a href="https://theologytimeline.com/">theologytimeline.com</a>.</div>'),
    ('<a class="brand" href="../" aria-label="Theology Timeline Studio home">', '<a class="brand" href="' + FR_SITE + '" aria-label="Accueil de Theology Timeline Studio">'),
    ('<span>Free-to-use chronological Bible study</span>', '<span>Étude biblique chronologique gratuite</span>'),
    ('<p class="kicker">Meet the creator</p>', '<p class="kicker">Rencontrer le créateur</p>'),
    ('<p class="role">Creator of Theology Timeline Studio</p>', '<p class="role">Créateur de Theology Timeline Studio</p>'),
    ('<p class="enjoy">Enjoy.</p>', '<p class="enjoy">Bonne lecture.</p>'),
    ('<span class="lbl">Listen to John</span>', '<span class="lbl">Écouter John (en anglais)</span>'),
    ("'Listen to John'", "'Écouter John (en anglais)'"),
    ("'Could not play: tap to retry'", "'Lecture impossible : touchez pour réessayer'"),
    ("'Pause'", "'Pause'"), ("'Resume'", "'Reprendre'"),
    ('<a class="btn btn-start" href="../?ref=creator-page">Start reading</a>', '<a class="btn btn-start" href="' + FR_SITE + '?ref=creator-page">Commencer la lecture</a>'),
    ('</svg>Share</button>', '</svg>Partager</button>'),
    ('</svg>QR code</button>', '</svg>Code QR</button>'),
    ('<h3 id="ccQrH">QR code</h3>', '<h3 id="ccQrH">Code QR</h3>'),
    ('<p>Scan with a phone camera to open the creator page.</p>', '<p>Scannez avec l’appareil photo de votre téléphone pour ouvrir la page du créateur.</p>'),
    ('</svg>Download QR (PNG)</a>', '</svg>Télécharger le QR (PNG)</a>'),
    ('download="theology-timeline-studio-creator-qr.png"', 'download="theology-timeline-studio-createur-qr.png"'),
    ('</svg>Save card image</a>', '</svg>Enregistrer l’image de la carte</a>'),
    ('johns-card-qr-1080x1920.png', STORY),
    ('<button type="button" class="cn-btn" data-cc-qr-close>Close</button>', '<button type="button" class="cn-btn" data-cc-qr-close>Fermer</button>'),
    ('"John Quinby: creator of Theology Timeline Studio"', '"John Quinby : créateur de Theology Timeline Studio"'),
    ('"Meet John, the creator of Theology Timeline Studio, a free-to-use, chronological Bible study. Tap to hear his note."',
     '"Découvrez John, le créateur de Theology Timeline Studio, une étude biblique chronologique gratuite. Touchez pour écouter son message (en anglais)."'),
    ("'Link copied'", "'Lien copié'"), ("'Copy this link:'", "'Copiez ce lien :'"),
    ('<span class="sr-only"> (opens in a new tab)</span>', '<span class="sr-only"> (ouvre dans un nouvel onglet)</span>'),
    ('src="../john-quinby-creator.webp"', 'src="../../john-quinby-creator.webp"'),
    ('src="../audio/creator-john.mp3"', 'src="../../audio/creator-john.mp3"'),
    ('href="apple-touch-icon.png"', 'href="../../creator/apple-touch-icon.png"'),
    ('href="icon-192.png"', 'href="../../creator/icon-192.png"'),
    ('href="icon-512.png"', 'href="../../creator/icon-512.png"'),
    ('href="favicon.ico"', 'href="../../creator/favicon.ico"'),
    ('href="favicon-32x32.png"', 'href="../../creator/favicon-32x32.png"'),
    ('href="favicon-16x16.png"', 'href="../../creator/favicon-16x16.png"'),
]
FOOT_EN = 'Theology Timeline Studio is free to use. <a href="https://www.facebook.com/theologytimelinestudio"'
FOOT_FR = 'Theology Timeline Studio est gratuit. <a href="https://www.facebook.com/theologytimelinestudio"'
SW_FR = (' · <span class="lang-sw"><a href="../../creator/" hreflang="en" lang="en">English</a> · '
         '<a href="../../es/creator/" hreflang="es" lang="es">Español</a> · '
         '<a href="../../pt/creator/" hreflang="pt-BR" lang="pt-BR">Português</a> · '
         '<span aria-current="true">Français</span></span>')
def _rep(s, a, b):
    assert a in s, ('creator_fr: not found', a[:100]); return s.replace(a, b)
def build(en_html, live):
    s = en_html
    note_en, note_fr = _note()
    import html as H
    s = _rep(s, H.escape(note_en), H.escape(note_fr, quote=False))
    for a, b in PAIRS:
        if a.startswith('STAGING') and live: continue
        if a.startswith('John Quinby, creator of Theology Timeline Studio | ') and not live: continue
        if a.startswith('<div class="banner"') and live: continue
        if a not in s and (a.startswith('href="icon-') or a.startswith('href="favicon') or a.startswith('href="apple-touch')): continue
        s = _rep(s, a, b)
    s = re.sub(r' · <span class="lang-sw">.*?</span>(?=</p>)', '', s, count=1, flags=re.S)
    s = s.replace(en_url(live), page_url(live))
    s = s.replace(en_url(live).replace('https://', ''), page_url(live).replace('https://', ''))
    s = s.replace('"url": "https://theologytimeline.com/"', '"url": "' + FR_SITE + '"')
    s = _rep(s, FOOT_EN, FOOT_FR)
    i = s.index(FOOT_FR); j = s.index('</p>', i); s = s[:j] + SW_FR + s[j:]
    s = re.sub(r'  <link rel="alternate" hreflang="[^"]+" href="[^"]+" />\n', '', s)
    s = s.replace('</head>',
        '  <link rel="alternate" hreflang="en" href="' + en_url(live) + '" />\n'
        '  <link rel="alternate" hreflang="es" href="' + en_url(live).replace('/creator/', '/es/creator/') + '" />\n'
        '  <link rel="alternate" hreflang="pt-BR" href="' + en_url(live).replace('/creator/', '/pt/creator/') + '" />\n'
        '  <link rel="alternate" hreflang="fr" href="' + page_url(live) + '" />\n</head>', 1)
    for bad in ('sans publicité', 'gratuit pour toujours', 'gratuit à jamais', 'no ads', 'free forever', 'Sound Money', 'Alternate Dawn', 'a.co/'):
        assert bad.lower() not in s.lower(), ('creator_fr: banned text', bad)
    return s
def manifest(en_manifest):
    m = json.loads(en_manifest)
    m.update({'name': 'Carte de John : Theology Timeline Studio', 'short_name': 'Carte de John', 'lang': 'fr',
              'description': 'Ouvrez la carte de John Quinby pour Theology Timeline Studio avec le code QR prêt à scanner.'})
    for ic in m['icons']:
        if not ic['src'].startswith('../'): ic['src'] = '../../creator/' + ic['src']
    return json.dumps(m, ensure_ascii=False, indent=2) + '\n'
def write(en_html, en_manifest, live=False):
    d = os.path.join(REPO, 'fr' if live else os.path.join('preview', 'fr'), 'creator'); os.makedirs(d, exist_ok=True)
    s = build(en_html, live)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    open(os.path.join(d, 'manifest.webmanifest'), 'w', encoding='utf-8').write(manifest(en_manifest))
    return os.path.join(d, 'index.html')
def _fr_func(fn, subs):
    import creator_share
    src = inspect.getsource(getattr(creator_share, fn))
    for a, b in subs: assert a in src, (fn, a); src = src.replace(a, b)
    ns = dict(vars(creator_share)); exec(src, ns); return ns[fn]
def assets():
    import creator_share
    story = _fr_func('make_story', [("'MEET THE CREATOR'", "'RENCONTRER LE CRÉATEUR'"), ("'Creator of Theology Timeline Studio'", "'Créateur de Theology Timeline Studio'"),
                                     ('"Scan to open John’s card"', '"Scannez pour ouvrir la carte de John"')])
    st = os.path.join(REPO, 'preview', 'fr', 'creator'); os.makedirs(st, exist_ok=True)
    print('staging QR', creator_share.make_qr(page_url(False) + '?ref=qr', st))
    story(page_url(False) + '?ref=qr', os.path.join(st, STORY))
if __name__ == '__main__':
    if '--assets' in sys.argv: assets()
    else: print('usage: PYTHONPATH=/workspace/site-icon/pylib python3 tools/i18n/fr/creator_fr.py --assets')
