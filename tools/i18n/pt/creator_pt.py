#!/usr/bin/env python3
# Brazilian Portuguese staging (Week 1 language rollout, 2026-12-21): the Portuguese digital contact card (/preview/pt/creator/),
# generated from the finished English creator page (tools/creator_share.py + tools/dark_theme.py + the Spanish switcher) with the strings below.
# Modeled on tools/i18n/es/creator_es.py. Own QR code and story image encode the Portuguese card URL (made by --assets with segno + Pillow).
# Never carries John's book line (that line is only on the main-site Meet the Creator card).
import inspect, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(os.path.dirname(HERE)); REPO = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
SITE = 'https://theologytimeline.com'
PT_SITE = SITE + '/pt/'
STORY = 'cartao-de-john-qr-1080x1920.png'
OG = 'creator-card.png'  # shared English link-preview image (no Portuguese artwork yet)
def page_url(live): return SITE + ('/pt/creator/' if live else '/preview/pt/creator/')
def en_url(live): return SITE + ('/creator/' if live else '/preview/creator/')
def _note():
    import creator_note
    d = json.load(open(os.path.join(HERE, 'dict.json'), encoding='utf-8'))
    return creator_note.TEXT, d[creator_note.TEXT]
PAIRS = [
    ('<html lang="en">', '<html lang="pt-BR">'),
    ('STAGING · John Quinby, creator of Theology Timeline Studio | Theology Timeline Studio', 'STAGING · John Quinby, criador do Theology Timeline Studio | Theology Timeline Studio'),
    ('John Quinby, creator of Theology Timeline Studio | Theology Timeline Studio', 'John Quinby, criador do Theology Timeline Studio | Theology Timeline Studio'),
    ('Meet John Quinby, creator of Theology Timeline Studio, a free-to-use, non-denominational, chronological Bible study. Hear his note, then start reading from Creation to Revelation.',
     'Conheça John Quinby, criador do Theology Timeline Studio, um estudo bíblico cronológico, gratuito e não denominacional. Ouça a mensagem dele e comece a ler da Criação ao Apocalipse.'),
    ('content="John Quinby, creator of Theology Timeline Studio"', 'content="John Quinby, criador do Theology Timeline Studio"'),
    ('John Quinby, creator of Theology Timeline Studio: his photo beside his name, the site name and the line A free-to-use, chronological Bible study',
     'John Quinby, criador do Theology Timeline Studio: sua foto ao lado do nome, o nome do site e a frase Um estudo bíblico cronológico gratuito'),
    ('<meta property="og:locale" content="en_US" />', '<meta property="og:locale" content="pt_BR" />'),
    ('content="John&#x27;s Card"', 'content="Cartão de John"'),
    ('"jobTitle": "Creator of Theology Timeline Studio"', '"jobTitle": "Criador do Theology Timeline Studio"'),
    ('"description": "Creator of Theology Timeline Studio, a free-to-use, non-denominational, chronological Bible study."',
     '"description": "Criador do Theology Timeline Studio, um estudo bíblico cronológico, gratuito e não denominacional."'),
    ('aria-label="Close the QR code and show John&#x27;s card"', 'aria-label="Fechar o código QR e mostrar o cartão de John"'),
    ('alt="John Quinby, creator of Theology Timeline Studio"', 'alt="John Quinby, criador do Theology Timeline Studio"'),
    ('<p class="qf-kicker">Meet the creator</p>', '<p class="qf-kicker">Conheça o criador</p>'),
    ('<p class="qf-role">Creator of Theology Timeline Studio</p>', '<p class="qf-role">Criador do Theology Timeline Studio</p>'),
    ('QR code that opens the Theology Timeline Studio creator page', 'Código QR que abre a página do criador do Theology Timeline Studio'),
    ('Scan to open John&#x27;s card', 'Escaneie para abrir o cartão de John'),
    ('<div class="banner" role="note">Staging copy: not indexed. The live site is <a href="https://theologytimeline.com/">theologytimeline.com</a>.</div>',
     '<div class="banner" role="note">Cópia de teste: não é indexada. O site ao vivo é <a href="https://theologytimeline.com/">theologytimeline.com</a>.</div>'),
    ('<a class="brand" href="../" aria-label="Theology Timeline Studio home">', '<a class="brand" href="' + PT_SITE + '" aria-label="Página inicial do Theology Timeline Studio">'),
    ('<span>Free-to-use chronological Bible study</span>', '<span>Estudo bíblico cronológico gratuito</span>'),
    ('<p class="kicker">Meet the creator</p>', '<p class="kicker">Conheça o criador</p>'),
    ('<p class="role">Creator of Theology Timeline Studio</p>', '<p class="role">Criador do Theology Timeline Studio</p>'),
    ('<p class="enjoy">Enjoy.</p>', '<p class="enjoy">Aproveite.</p>'),
    ('<span class="lbl">Listen to John</span>', '<span class="lbl">Ouvir John (em inglês)</span>'),
    ("'Listen to John'", "'Ouvir John (em inglês)'"),
    ("'Could not play: tap to retry'", "'Não foi possível reproduzir: toque para tentar de novo'"),
    ("'Pause'", "'Pausar'"), ("'Resume'", "'Continuar'"),
    ('<a class="btn btn-start" href="../?ref=creator-page">Start reading</a>', '<a class="btn btn-start" href="' + PT_SITE + '?ref=creator-page">Começar a ler</a>'),
    ('</svg>Share</button>', '</svg>Compartilhar</button>'),
    ('</svg>QR code</button>', '</svg>Código QR</button>'),
    ('<h3 id="ccQrH">QR code</h3>', '<h3 id="ccQrH">Código QR</h3>'),
    ('<p>Scan with a phone camera to open the creator page.</p>', '<p>Escaneie com a câmera do celular para abrir a página do criador.</p>'),
    ('</svg>Download QR (PNG)</a>', '</svg>Baixar QR (PNG)</a>'),
    ('download="theology-timeline-studio-creator-qr.png"', 'download="theology-timeline-studio-criador-qr.png"'),
    ('</svg>Save card image</a>', '</svg>Salvar imagem do cartão</a>'),
    ('johns-card-qr-1080x1920.png', STORY),
    ('<button type="button" class="cn-btn" data-cc-qr-close>Close</button>', '<button type="button" class="cn-btn" data-cc-qr-close>Fechar</button>'),
    ('"John Quinby: creator of Theology Timeline Studio"', '"John Quinby: criador do Theology Timeline Studio"'),
    ('"Meet John, the creator of Theology Timeline Studio, a free-to-use, chronological Bible study. Tap to hear his note."',
     '"Conheça John, o criador do Theology Timeline Studio, um estudo bíblico cronológico gratuito. Toque para ouvir a mensagem dele (em inglês)."'),
    ("'Link copied'", "'Link copiado'"), ("'Copy this link:'", "'Copie este link:'"),
    ('<span class="sr-only"> (opens in a new tab)</span>', '<span class="sr-only"> (abre em uma nova aba)</span>'),
    # shared files one folder further up
    ('src="../john-quinby-creator.webp"', 'src="../../john-quinby-creator.webp"'),
    ('src="../audio/creator-john.mp3"', 'src="../../audio/creator-john.mp3"'),
    ('href="apple-touch-icon.png"', 'href="../../creator/apple-touch-icon.png"'),
    ('href="icon-192.png"', 'href="../../creator/icon-192.png"'),
    ('href="icon-512.png"', 'href="../../creator/icon-512.png"'),
]
FOOT_EN = 'Theology Timeline Studio is free to use. <a href="https://www.facebook.com/theologytimelinestudio"'
FOOT_PT = 'O Theology Timeline Studio é gratuito. <a href="https://www.facebook.com/theologytimelinestudio"'
SW_CSS = '\n    .foot .lang-sw { white-space: nowrap; } .foot .lang-sw a { color: inherit; }\n'
SW_PT = (' · <span class="lang-sw"><a href="../../creator/" hreflang="en" lang="en">English</a> · '
         '<a href="../../es/creator/" hreflang="es" lang="es">Español</a> · <span aria-current="true">Português</span></span>')
def _rep(s, a, b):
    assert a in s, ('creator_pt: not found', a[:100]); return s.replace(a, b)
def build(en_html, live):
    s = en_html
    note_en, note_pt = _note()
    import html as H
    s = _rep(s, H.escape(note_en), H.escape(note_pt, quote=False))
    for a, b in PAIRS:
        if a.startswith('STAGING') and live: continue
        if a.startswith('John Quinby, creator of Theology Timeline Studio | ') and not live: continue
        if a.startswith('<div class="banner"') and live: continue
        if a not in s and (a.startswith('href="icon-') ): continue
        s = _rep(s, a, b)
    # drop the English switcher added by creator_es.english_switcher, then add the Portuguese one
    s = re.sub(r' · <span class="lang-sw">.*?</span>(?=</p>)', '', s, count=1, flags=re.S)
    s = s.replace(en_url(live), page_url(live))
    s = s.replace(en_url(live).replace('https://', ''), page_url(live).replace('https://', ''))
    s = s.replace('"url": "https://theologytimeline.com/"', '"url": "' + PT_SITE + '"')
    s = _rep(s, FOOT_EN, FOOT_PT)
    i = s.index(FOOT_PT); j = s.index('</p>', i); s = s[:j] + SW_PT + s[j:]
    s = re.sub(r'  <link rel="alternate" hreflang="[^"]+" href="[^"]+" />\n', '', s)
    s = s.replace('</head>', '  <link rel="alternate" hreflang="en" href="' + en_url(live) + '" />\n  <link rel="alternate" hreflang="es" href="' + en_url(live).replace('/creator/', '/es/creator/') + '" />\n  <link rel="alternate" hreflang="pt-BR" href="' + page_url(live) + '" />\n</head>', 1)
    for bad in ('sem anúncios', 'grátis para sempre', 'gratuito para sempre', 'no ads', 'free forever', 'Sound Money', 'Alternate Dawn', 'a.co/'):
        assert bad.lower() not in s.lower(), ('creator_pt: banned text', bad)
    return s
def manifest(en_manifest):
    m = json.loads(en_manifest)
    m.update({'name': 'Cartão de John – Theology Timeline Studio', 'short_name': 'Cartão de John', 'lang': 'pt-BR',
              'description': 'Abra o cartão de John Quinby do Theology Timeline Studio com o código QR pronto para escanear.'})
    for ic in m['icons']:
        if not ic['src'].startswith('../'): ic['src'] = '../../creator/' + ic['src']
    return json.dumps(m, ensure_ascii=False, indent=2) + '\n'
def write(en_html, en_manifest, live=False):
    d = os.path.join(REPO, 'pt' if live else os.path.join('preview', 'pt'), 'creator'); os.makedirs(d, exist_ok=True)
    s = build(en_html, live)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    open(os.path.join(d, 'manifest.webmanifest'), 'w', encoding='utf-8').write(manifest(en_manifest))
    return os.path.join(d, 'index.html')
def _pt_func(fn, subs):
    import creator_share
    src = inspect.getsource(getattr(creator_share, fn))
    for a, b in subs: assert a in src, (fn, a); src = src.replace(a, b)
    ns = dict(vars(creator_share)); exec(src, ns); return ns[fn]
def assets():
    import creator_share
    story = _pt_func('make_story', [("'MEET THE CREATOR'", "'CONHEÇA O CRIADOR'"), ("'Creator of Theology Timeline Studio'", "'Criador do Theology Timeline Studio'"),
                                     ('"Scan to open John’s card"', '"Escaneie para abrir o cartão de John"')])
    st = os.path.join(REPO, 'preview', 'pt', 'creator'); os.makedirs(st, exist_ok=True)
    print('staging QR', creator_share.make_qr(page_url(False) + '?ref=qr', st))
    story(page_url(False) + '?ref=qr', os.path.join(st, STORY))
if __name__ == '__main__':
    if '--assets' in sys.argv: assets()
    else: print('usage: PYTHONPATH=/workspace/site-icon/pylib python3 tools/i18n/pt/creator_pt.py --assets')
