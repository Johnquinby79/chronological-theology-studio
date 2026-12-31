#!/usr/bin/env python3
"""Short /start landing pages for Theology Timeline Studio (easy-to-type address for YouTube Shorts and Reels viewers).

Usage (run from the repo root):
  python3 tools/build_start_pages.py          # staging: writes preview/start/index.html, preview/es/start/index.html,
                                             # preview/pt/start/index.html (noindex, staging banner, links stay inside /preview/)
  python3 tools/build_start_pages.py --live   # live layout: start/index.html, es/start/index.html, pt/start/index.html
                                             # (links point at the live paths; not used until John approves going live)
  --out=<dir>  write under another root instead (for checks).

Static HTML in the same parchment / gold / grey design as the static word study and era pages (tools/build_seo_pages.py),
mobile first. The only script is the site's GA4 tag, copied unchanged from the built study page of the same language, so it
carries the same staging guard: on /preview*, localhost or 127.0.0.1 nothing is loaded or sent to Google or Meta unless the
URL has ?ga_debug=1, and devices marked internal (tts_internal) are never tracked.
"""
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
import build_seo_pages as seo  # CSS, logo and URL helpers shared with the static study pages

SITE = seo.SITE
LANGS = ['en', 'es', 'pt', 'fr']  # French live 2026-12-28, John approved [t730u]
UTM = 'utm_source=shortlink&utm_medium=start_page&utm_campaign=start_'

T = {
    'en': {
        'html_lang': 'en', 'hreflang': 'en', 'locale': 'en_US', 'prefix': '',
        'title': 'Start Here: Read the Bible in Chronological Order | Theology Timeline Studio',
        'desc': 'Start Theology Timeline Studio: read the Bible in chronological order, free, with audio narration and study notes.',
        'tagline': 'Free-to-use chronological Bible study',
        'kicker': 'Welcome',
        'h1': 'Start here',
        'lead': 'Read the Bible in chronological order, free, with audio narration and study notes.',
        'primary': 'Open the study',
        'primary_note': 'Opens the main study, where you can choose your canon and begin.',
        'more': 'Other ways to begin',
        'day1': 'Start at Day 1 (Genesis)',
        'day1_note': 'Opens the study. First-time readers begin with Genesis in Era 1.',
        'timeline': 'Explore the Timeline',
        'timeline_note': 'The nine eras of the Bible story, from Creation to Revelation.',
        'words': 'Browse Word Studies',
        'words_note': 'Look up Hebrew, Aramaic, and Greek Bible words.',
        'language': 'Language',
        'footer': 'Theology Timeline Studio is free to use.',
        'staging': 'STAGING PREVIEW: /start landing page, not yet published',
        'skip': 'Skip to content',
    },
    'es': {
        'html_lang': 'es', 'hreflang': 'es', 'locale': 'es_LA', 'prefix': 'es/',
        'title': 'Comienza aquí: lee la Biblia en orden cronológico | Theology Timeline Studio',
        'desc': 'Comienza en Theology Timeline Studio: lee la Biblia en orden cronológico, gratis, con narración en audio y notas de estudio.',
        'tagline': 'Estudio bíblico cronológico gratuito',
        'kicker': 'Bienvenido',
        'h1': 'Comienza aquí',
        'lead': 'Lee la Biblia en orden cronológico, gratis, con narración en audio y notas de estudio.',
        'primary': 'Abrir el estudio',
        'primary_note': 'Abre el estudio principal, donde puedes elegir tu canon y comenzar.',
        'more': 'Otras formas de comenzar',
        'day1': 'Empezar en el día 1 (Génesis)',
        'day1_note': 'Abre el estudio. Quienes leen por primera vez comienzan con Génesis en la Era 1.',
        'timeline': 'Explorar la línea de tiempo',
        'timeline_note': 'Las nueve eras de la historia bíblica, desde la Creación hasta el Apocalipsis.',
        'words': 'Ver los estudios de palabras',
        'words_note': 'Busca palabras bíblicas en hebreo, arameo y griego.',
        'language': 'Idioma',
        'footer': 'Theology Timeline Studio es de uso gratuito.',
        'staging': 'VISTA PREVIA DE PRUEBA: página de inicio /start, aún no publicada',
        'skip': 'Saltar al contenido',
    },
    'pt': {
        'html_lang': 'pt-BR', 'hreflang': 'pt-BR', 'locale': 'pt_BR', 'prefix': 'pt/',
        'title': 'Comece aqui: leia a Bíblia em ordem cronológica | Theology Timeline Studio',
        'desc': 'Comece no Theology Timeline Studio: leia a Bíblia em ordem cronológica, gratuitamente, com narração em áudio e notas de estudo.',
        'tagline': 'Estudo bíblico cronológico gratuito',
        'kicker': 'Boas-vindas',
        'h1': 'Comece aqui',
        'lead': 'Leia a Bíblia em ordem cronológica, gratuitamente, com narração em áudio e notas de estudo.',
        'primary': 'Abrir o estudo',
        'primary_note': 'Abre o estudo principal, onde você pode escolher seu cânon e começar.',
        'more': 'Outras formas de começar',
        'day1': 'Começar no dia 1 (Gênesis)',
        'day1_note': 'Abre o estudo. Quem lê pela primeira vez começa com Gênesis na Era 1.',
        'timeline': 'Explorar a linha do tempo',
        'timeline_note': 'As nove eras da história bíblica, da Criação ao Apocalipse.',
        'words': 'Ver os estudos de palavras',
        'words_note': 'Busque palavras bíblicas em hebraico, aramaico e grego.',
        'language': 'Idioma',
        'footer': 'O Theology Timeline Studio é gratuito.',
        'staging': 'PRÉVIA DE TESTE: página inicial /start, ainda não publicada',
        'skip': 'Pular para o conteúdo',
    },
    'fr': {
        'html_lang': 'fr', 'hreflang': 'fr', 'locale': 'fr_FR', 'prefix': 'fr/',
        'title': 'Commencer ici : Lire la Bible dans l’ordre chronologique | Theology Timeline Studio',
        'desc': 'Commencez Theology Timeline Studio : lisez la Bible dans l’ordre chronologique, gratuitement, avec narration audio et notes d’étude.',
        'tagline': 'Étude biblique chronologique gratuite',
        'kicker': 'Bienvenue',
        'h1': 'Commencer ici',
        'lead': 'Lisez la Bible dans l’ordre chronologique, gratuitement, avec narration audio et notes d’étude.',
        'primary': 'Ouvrir l’étude',
        'primary_note': 'Ouvre l’étude principale, où vous pouvez choisir votre canon et commencer à lire.',
        'more': 'Autres façons de commencer',
        'day1': 'Commencer au jour 1 (Genèse)',
        'day1_note': 'Ouvre l’étude. Les nouveaux lecteurs commencent avec la Genèse dans la période 1.',
        'timeline': 'Explorer la chronologie',
        'timeline_note': 'Les neuf périodes de l’histoire biblique, de la Création à l’Apocalypse.',
        'words': 'Voir les études de mots',
        'words_note': 'Explorez les mots bibliques en hébreu, araméen et grec.',
        'language': 'Langue',
        'footer': 'Theology Timeline Studio est gratuit.',
        'staging': 'APERÇU DE TEST : page d’accueil /start, pas encore publiée',
        'skip': 'Aller au contenu',
    },
}
LANG_SWITCH = [('en', 'English'), ('es', 'Español'), ('pt', 'Português'), ('fr', 'Français')]
LANG_SWITCH_STAGING = LANG_SWITCH  # French is in LANG_SWITCH since the 2026-12-28 live release

EXTRA_CSS = '''
.start-wrap{max-width:40rem;margin:0 auto}
.start-card{text-align:center;padding:1.8rem 1.25rem 1.6rem}
.start-card h1{margin:.25rem 0 .5rem}
.start-card .lead{margin:.4rem auto 1.3rem;max-width:30rem;font-size:1.125rem}
.btn-primary{width:100%;max-width:22rem;min-height:3.4rem;font-size:1.15rem}
.primary-note{margin:.7rem auto 0;max-width:26rem;font-size:.875rem;color:#57534E}
.more{margin:1.6rem 0 .6rem;font:600 1.25rem/1.25 Newsreader,Georgia,serif;text-align:center}
.entries{list-style:none;padding:0;margin:0;display:grid;gap:.6rem}
.entries a{display:block;padding:.85rem 1rem;border:1px solid #E7E2D8;border-radius:.9rem;background:#fff;text-decoration:none;color:#1C1917}
.entries a:hover{border-color:#F7931A;background:#fff7ed}
.entries .t{display:block;font-weight:600;color:#0c4a6e}
.entries .d{display:block;font-size:.875rem;color:#57534E;margin-top:.1rem}
.langs a,.langs span[aria-current]{display:inline-block;padding:.35rem .5rem}
@media (prefers-color-scheme:dark){
.start-card{background:#201d1b}
.primary-note,.entries .d{color:#bfb9b1}
.entries a{background:#201d1b;border-color:#514c48;color:#dbd8d4}
.entries a:hover{background:#332c19;border-color:#F7931A}
.entries .t{color:#8ecdf0}
}
'''

esc = seo.esc


def ga4_tag(lang, staging):
    """The site's GA4 script, copied unchanged from the built study page of this language."""
    src = os.path.join(REPO, 'preview' if staging else '', lang if lang != 'en' else '', 'index.html')
    with open(src, encoding='utf-8') as f:
        s = f.read()
    m = re.search(r'<script id="ttsGa4">.*?</script>', s, re.S)
    assert m, ('GA4 tag not found in', src)
    tag = m.group(0)
    assert "loc.pathname.indexOf('/preview') === 0" in tag and seo_mid() in tag, 'unexpected GA4 tag'
    return tag


def seo_mid():
    import ga4_analytics
    return ga4_analytics.MEASUREMENT_ID


def start_parts(lang):
    return ([lang] if lang != 'en' else []) + ['start', 'index.html']


def build(lang, staging):
    t = T[lang]
    here = start_parts(lang)
    home = seo.rel(here, seo.home_parts(lang))            # ../  (preview/ or live language home, same relative depth)
    q = '?' + UTM + lang
    app = home + q
    day1 = home + q + '&utm_content=day1'
    words_app = home + q + '&utm_content=word_studies#word-studies'
    if staging:  # the static era and word pages are not on /preview/, so stay inside the preview study app
        timeline = home + q + '&utm_content=timeline'
        words = words_app
    elif lang == 'fr':  # French has no static era or word pages yet, so link into the French study app
        timeline = home + q + '&utm_content=timeline'
        words = words_app
    else:
        timeline = seo.rel(here, seo.page_parts(lang, 'eras')) + q + '&utm_content=timeline'
        words = seo.rel(here, seo.page_parts(lang, 'words')) + q + '&utm_content=word_studies'
    canon = SITE + '/' + t['prefix'] + 'start/'
    alts = ['<link rel="alternate" hreflang="' + T[lg]['hreflang'] + '" href="' + SITE + '/' + T[lg]['prefix'] + 'start/" />' for lg in LANGS]
    alts.append('<link rel="alternate" hreflang="x-default" href="' + SITE + '/start/" />')
    sw = []
    for lg, name in (LANG_SWITCH_STAGING if staging else LANG_SWITCH):
        if lg == lang:
            sw.append('<span aria-current="true" lang="' + T[lg]['html_lang'] + '">' + name + '</span>')
        else:
            sw.append('<a href="' + seo.rel(here, start_parts(lg)) + '" hreflang="' + T[lg]['hreflang'] + '" lang="' + T[lg]['html_lang'] + '">' + name + '</a>')
    staging_bar = '<div class="staging">' + esc(t['staging']) + '</div>\n' if staging else ''
    robots = '<meta name="robots" content="noindex" />\n  ' if staging else ''
    og_img = SITE + ('/og-image-es.png' if lang == 'es' else '/og-image.png')

    def entry(href, key, target):
        return ('<li><a href="' + esc(href) + '" data-start-link="' + target + '"><span class="t">' + esc(t[key]) + '</span>'
                '<span class="d">' + esc(t[key + '_note']) + '</span></a></li>')

    page = '''<!DOCTYPE html>
<html lang="''' + t['html_lang'] + '''">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="color-scheme" content="light dark" />
  <meta name="theme-color" content="#4A4A4A" media="(prefers-color-scheme: light)" />
  <meta name="theme-color" content="#161311" media="(prefers-color-scheme: dark)" />
  ''' + robots + '''<title>''' + esc(('STAGING · ' if staging else '') + t['title']) + '''</title>
  <meta name="description" content="''' + esc(t['desc']) + '''" />
  <link rel="canonical" href="''' + canon + '''" />
  ''' + '\n  '.join(alts) + '''
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;1,6..72,400&display=swap" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Theology Timeline Studio" />
  <meta property="og:title" content="''' + esc(t['title']) + '''" />
  <meta property="og:description" content="''' + esc(t['desc']) + '''" />
  <meta property="og:url" content="''' + canon + '''" />
  <meta property="og:locale" content="''' + t['locale'] + '''" />
  <meta property="og:image" content="''' + og_img + '''" />
  <style>
''' + seo.CSS + EXTRA_CSS + '''  </style>
</head>
<body>
<a class="skip" href="#main">''' + esc(t['skip']) + '''</a>
''' + staging_bar + '''<header class="site"><a class="brand" href="''' + home + '''">''' + seo.LOGO + '''<div><strong>Theology Timeline Studio</strong><span>''' + esc(t['tagline']) + '''</span></div></a></header>
<main id="main">
<div class="start-wrap">
<section class="panel start-card" aria-labelledby="startH">
<p class="kicker">''' + esc(t['kicker']) + '''</p>
<h1 id="startH">''' + esc(t['h1']) + '''</h1>
<p class="lead">''' + esc(t['lead']) + '''</p>
<a class="btn btn-primary" href="''' + esc(app) + '''" data-start-link="open_study">''' + esc(t['primary']) + '''</a>
<p class="primary-note">''' + esc(t['primary_note']) + '''</p>
</section>
<h2 class="more">''' + esc(t['more']) + '''</h2>
<ul class="entries">
''' + entry(day1, 'day1', 'day1') + '''
''' + entry(timeline, 'timeline', 'timeline') + '''
''' + entry(words, 'words', 'word_studies') + '''
</ul>
<p class="langs"><span>''' + esc(t['language']) + ''':</span> ''' + ' · '.join(sw) + '''</p>
<footer class="site"><p>''' + esc(t['footer']) + ''' <a href="https://www.facebook.com/theologytimelinestudio" target="_blank" rel="noopener">Facebook</a></p></footer>
</div>
</main>
''' + ga4_tag(lang, staging) + '''
<script id="ttsStartLinks">
(function () {
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[data-start-link]') : null;
    if (a && typeof window.ttsTrack === 'function') window.ttsTrack('tts_start_click', { tts_target: a.getAttribute('data-start-link'), tts_lang: (document.documentElement.lang || 'en').toLowerCase().split('-')[0] });
  }, true);
})();
</script>
</body>
</html>
'''
    import search_snippets
    return search_snippets.apply(page, '/' + '/'.join(here[:-1]) + '/', not staging)


def main():
    args = sys.argv[1:]
    staging = '--live' not in args
    root = os.path.join(REPO, 'preview') if staging else REPO
    for a in args:
        if a.startswith('--out='):
            root = os.path.abspath(a[6:])
    for lg in LANGS:
        p = os.path.join(root, *start_parts(lg))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        text = build(lg, staging)
        assert '\u2014' not in text and '\u2013' not in text, ('dash in ' + lg)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(text)
        print('Wrote', os.path.relpath(p, REPO))


if __name__ == '__main__':
    main()
