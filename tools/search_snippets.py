# Proposed search titles and descriptions (2026-12-31), based on Google Search Console data for Dec 3-30, 2026.
# SEARCH_SNIPPETS_LIVE = False: staging only. Set True only after John approves, then rebuild with --live.
import html
import json
import os
import re

SEARCH_SNIPPETS_LIVE = False
TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)

SNIPPETS = {
    "/words/doulos-servant-slave/": ("Doulos in Greek: What Servant and Slave Mean in the Bible", "What does doulos mean in Greek? See how this word for servant or slave is used in Philippians 2:7 and in Paul's letters, with Bible passage links."),
    "/words/abad-and-shamar/": ("Abad and Shamar Meaning: Work and Keep in Genesis 2:15", "Abad and shamar are the Hebrew verbs for working and keeping the garden in Genesis 2:15. See how Numbers uses the same pair for the Levites' duties."),
    "/eras/the-end/": ("How the Bible Ends: A Guide to the Book of Revelation", "Read a guide to Revelation, the last book of the Bible: its historical setting, main themes, symbols, and its ending with a renewed creation."),
    "/words/barak-bless/": ("Barak in Hebrew: Biblical Meaning of Bless and Blessed", "Barak is a Hebrew word for bless. See how it is used when God blesses living creatures, promises to bless Abram, and promises blessings to all nations."),
    "/words/metanoeo-repent/": ("Metanoeo: The Greek Word for Repent in the New Testament", "Metanoeo is the Greek verb for repent, meaning to change one's mind or rethink. See its use in Mark 1:15 and Luke 15:7 and compare Bible translations."),
    "/eras/life-of-jesus/": ("Timeline of the Life of Jesus Across the Four Gospels", "Follow the life of Jesus in chronological order through Matthew, Mark, Luke, and John, from his birth and ministry to the cross and resurrection."),
    "/words/qodesh-holy-holiness/": ("Qodesh Meaning: The Hebrew Word for Holy and Holiness", "Qodesh (also spelled kodesh) is the Hebrew word behind holy ground in Exodus 3:5. See how the Bible uses it for holy places, the sanctuary, and holiness."),
    "/es/words/daat-knowledge/": ("Daat en hebreo: significado de conocimiento en la Biblia", "Daat es la palabra hebrea para conocimiento. Lee cómo se usa en Proverbios 1:7, sobre el temor del Señor, y en Proverbios 2:6, sobre la sabiduría."),
    "/es/words/ebenezer/": ("Ebenezer en la Biblia: significado y origen del nombre", "Ebenezer significa piedra de ayuda. Lee por qué Samuel dio ese nombre a una piedra en 1 Samuel 7:12 y dónde más aparece en el libro de 1 Samuel."),
    "/es/words/shaddai-almighty/": ("Shaddai en hebreo: significado de Dios Todopoderoso", "Shaddai es la palabra hebrea que se traduce como Todopoderoso. Lee cómo aparece en Ezequiel 10:5 y Rut 1:20 y compara distintas traducciones de la Biblia."),
    "/es/words/navi-prophet/": ("Navi en hebreo: significado bíblico de la palabra profeta", "Navi es la palabra hebrea para profeta. Lee cómo Amós habla de su propio oficio en Amós 7 y cómo 1 Samuel relaciona a los profetas con los videntes."),
    "/es/words/hephzibah-and-beulah/": ("Hefzibá y Beula: significado de estos nombres en Isaías", "Hefzibá (Hephzibah) y Beula son los nombres que Isaías 62 da a Sion y a su tierra. Lee qué significan en hebreo y cómo los traducen distintas Biblias."),
    "/es/": ("Estudio bíblico cronológico | Theology Timeline Studio", "Lee la Biblia en orden cronológico, desde la Creación hasta el Apocalipsis, en un estudio gratuito y no denominacional donde puedes elegir tu canon."),
    "/pt/words/tevah/": ("Tevah: o significado dessa palavra hebraica na Bíblia", "Tevah é a palavra hebraica usada para a arca de Noé em Gênesis 6 e para o cesto de Moisés em Êxodo 2. Leia essas passagens e compare as traduções."),
    "/pt/words/ratson-favor/": ("Ratson em hebraico: significado de favor na Bíblia", "Ratson é uma palavra hebraica que expressa favor ou prazer. Veja como ela aparece em Isaías 49:8 e 61:2 e compare diferentes traduções dessas passagens."),
    "/pt/words/qodesh-holy-holiness/": ("Qodesh em hebraico: significado de santo e santidade", "Qodesh é a palavra hebraica traduzida como santa em Êxodo 3:5. Veja como a Bíblia usa essa palavra para a terra santa, o santuário e a santidade."),
    "/pt/words/eikhah-how/": ("Eikhah em hebraico: significado em Lamentações 1:1", "Eikhah é a palavra hebraica traduzida como “como” no início de Lamentações 1:1. Veja onde ela aparece no livro e compare diferentes traduções do versículo."),
    "/pt/words/golah-exile-exiles/": ("Golah em hebraico: significado de exílio e exilados", "Golah é a palavra hebraica para exílio e exilados. Veja como ela é usada em Ezequiel 1:1, sobre os exilados na Babilônia, e na carta de Jeremias 29."),
    "/pt/": ("Estudo bíblico cronológico grátis | Theology Timeline Studio", "Leia a Bíblia em ordem cronológica, da Criação ao Apocalipse, em um estudo gratuito e não denominacional em que você pode escolher o seu cânon."),
    "/fr/": ("Étude biblique chronologique gratuite | Theology Timeline", "Lisez la Bible dans l’ordre chronologique, de la Création à l’Apocalypse. Cette étude gratuite et non confessionnelle vous permet de choisir votre canon."),
    "/fr/start/": ("Lire la Bible dans l’ordre chronologique : commencer ici", "Commencez gratuitement à lire la Bible dans l’ordre chronologique dès la Genèse, avec une narration audio et des notes d’étude pour vous accompagner."),
    "/fr/creator/": ("Qui est John Quinby, créateur de Theology Timeline Studio", "Découvrez John Quinby, créateur de Theology Timeline Studio, une étude biblique chronologique, gratuite et non confessionnelle. Écoutez son message."),
}

STATS = {
    "/words/doulos-servant-slave/": (40, 0),
    "/words/abad-and-shamar/": (36, 0),
    "/eras/the-end/": (36, 0),
    "/words/barak-bless/": (35, 0),
    "/words/metanoeo-repent/": (34, 0),
    "/eras/life-of-jesus/": (31, 0),
    "/words/qodesh-holy-holiness/": (25, 0),
    "/es/words/daat-knowledge/": (24, 0),
    "/es/words/ebenezer/": (24, 0),
    "/es/words/shaddai-almighty/": (24, 0),
    "/es/words/navi-prophet/": (17, 0),
    "/es/words/hephzibah-and-beulah/": (15, 0),
    "/es/": (10, 0),
    "/pt/words/tevah/": (19, 0),
    "/pt/words/ratson-favor/": (16, 0),
    "/pt/words/qodesh-holy-holiness/": (12, 0),
    "/pt/words/eikhah-how/": (11, 0),
    "/pt/words/golah-exile-exiles/": (8, 0),
    "/pt/": (4, 0),
    "/fr/": (0, 0),
    "/fr/start/": (0, 0),
    "/fr/creator/": (0, 0),
}


def enabled(live):
    return SEARCH_SNIPPETS_LIVE or not live


def metadata(page):
    end = page.find('</head>')
    head = page[:end] if end >= 0 else page
    t = re.search(r'<title>(.*?)</title>', head, re.S)
    d = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', head)
    if not t or not d:
        raise ValueError('Missing title or description')
    title = html.unescape(t.group(1))
    if title.startswith('STAGING · '):
        title = title[len('STAGING · '):]
    return title, html.unescape(d.group(1))


def apply(page, path, live):
    if path not in SNIPPETS or not enabled(live):
        return page
    title, desc = SNIPPETS[path]
    end = page.index('</head>')
    head, rest = page[:end], page[end:]
    e = lambda x: html.escape(x, quote=True)
    m = re.search(r'<title>(.*?)</title>', head, re.S)
    assert m, ('missing title', path)
    prefix = 'STAGING · ' if m.group(1).startswith('STAGING · ') else ''
    head = head[:m.start()] + '<title>' + prefix + e(title) + '</title>' + head[m.end():]
    for attr, name, value in [
        ('name', 'description', desc),
        ('property', 'og:title', title),
        ('property', 'og:description', desc),
        ('name', 'twitter:title', title),
        ('name', 'twitter:description', desc),
    ]:
        pattern = r'(<meta\s+' + attr + '="' + re.escape(name) + r'"\s+content=")[^"]*(")'
        head, n = re.subn(pattern, lambda mm: mm.group(1) + e(value) + mm.group(2), head)
        if name == 'description':
            assert n == 1, ('missing description', path)
    return head + rest


def apply_main(out_dir, live, written):
    for path in written:
        p = os.path.join(out_dir, path.lstrip('/'), 'index.html')
        if path in SNIPPETS and enabled(live) and os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                old = f.read()
            new = apply(old, path, live)
            if new != old:
                with open(p, 'w', encoding='utf-8') as f:
                    f.write(new)


def write_review(model=None):
    """Staging review of all proposed snippets. Existing untracked preview SEO folders are not used."""
    import build_seo_pages as seo

    model = model or seo.Model(os.path.join(REPO, 'preview'))
    static = {}
    ctx = seo.Ctx(True)
    for key in model.words:
        for lg in seo.LANGS:
            parts = seo.page_parts(lg, 'words', model.wslug[key])
            path = '/' + '/'.join(parts[:-1]) + '/'
            if path in SNIPPETS:
                static[path] = metadata(seo.build_word(ctx, model, lg, *key))
    for eid in seo.ERA_ORDER:
        for lg in seo.LANGS:
            parts = seo.page_parts(lg, 'eras', model.eslug[eid])
            path = '/' + '/'.join(parts[:-1]) + '/'
            if path in SNIPPETS:
                static[path] = metadata(seo.build_era(ctx, model, lg, eid))

    e = lambda x: html.escape(str(x), quote=True)
    cards = []
    names = {'en': 'English', 'es': 'Spanish', 'pt': 'Brazilian Portuguese', 'fr': 'French'}
    current_lang = None
    for path, proposed in SNIPPETS.items():
        seg = path.strip('/').split('/')[0]
        lg = seg if seg in ('es', 'pt', 'fr') else 'en'
        if lg != current_lang:
            cards.append('<h2>' + names[lg] + '</h2>')
            current_lang = lg
        with open(os.path.join(REPO, path.lstrip('/'), 'index.html'), encoding='utf-8') as f:
            old = metadata(f.read())
        if path in static:
            new = static[path]
            link = '../' + (lg + '/' if lg != 'en' else '')
            link_text = 'Open the preview study'
        else:
            with open(os.path.join(REPO, 'preview', path.lstrip('/'), 'index.html'), encoding='utf-8') as f:
                new = metadata(f.read())
            link = '../' + path.lstrip('/')
            link_text = 'Open the preview page'
        assert tuple(new) == tuple(proposed), ('preview metadata differs', path, new, proposed)
        imp, clicks = STATS[path]
        ctr = ('%.2f%%' % (100 * clicks / imp)) if imp else 'no impressions'
        lang_attr = 'pt-BR' if lg == 'pt' else lg
        cards.append(
            '<section><p class="path">' + e(path) + ' · ' + str(imp) + ' impressions · ' + e(ctr) +
            ' CTR (Dec 3-30, 2026)</p><div class="pair">' +
            '<div lang="' + lang_attr + '"><p class="label" lang="en">Current live</p><h3>' + e(old[0]) + '</h3><p>' + e(old[1]) + '</p></div>' +
            '<div lang="' + lang_attr + '"><p class="label" lang="en">Proposed</p><h3>' + e(new[0]) + '</h3><p>' + e(new[1]) + '</p></div>' +
            '</div><p><a href="' + e(link) + '">' + link_text + '</a> · <a href="https://theologytimeline.com' + e(path) +
            '">Open the current live page</a></p></section>'
        )
    doc = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>STAGING · Proposed Google search titles and descriptions</title>
<style>
body{margin:0;background:#faf6ee;color:#1c1917;font:16px/1.5 system-ui,sans-serif}
main{max-width:1000px;margin:auto;padding:24px 16px}
.staging{background:#fde68a;padding:12px 16px;text-align:center}
section{background:#fff;border:1px solid #e7e2d8;border-radius:8px;padding:16px;margin:16px 0}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:24px}
h3{color:#1a0dab;font-size:20px;font-weight:400;margin:4px 0 8px}
.label,.path{font-size:13px;color:#57534e;margin:0 0 8px}
a{color:#0c4a6e}
@media(max-width:700px){.pair{grid-template-columns:1fr}}
@media(prefers-color-scheme:dark){body{background:#161311;color:#f5f5f4}section{background:#201b18;border-color:#443d36}h3,a{color:#a5c8ff}.label,.path{color:#c7bfb5}}
</style></head><body>
<div class="staging">Staging copy: proposed changes for review. Not indexed and not live.</div>
<main><h1>Proposed Google search titles and descriptions</h1>
<p>Each card compares the current live page with the proposed search result. Google may show different wording in its results.</p>
""" + '\n'.join(cards) + "\n</main></body></html>\n"
    out = os.path.join(REPO, 'preview', 'search-titles', 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', out)
