#!/usr/bin/env python3
"""Static SEO study pages for Theology Timeline Studio (Pillar 1 of the organic growth plan).

Reads the Key Word Studies (WORDS_BY_ERA, 179) and Era guides (ERAS, 9) straight out of the
built English, Spanish and Brazilian Portuguese pages and writes one static HTML page per
study, plus index pages, and a sitemap preview.

Usage (run from the repo root):
  python3 tools/build_seo_pages.py            # staging: writes preview/words, preview/eras,
                                             # preview/{es,pt}/words, preview/{es,pt}/eras and
                                             # preview/sitemap-seo-preview.xml (noindex, staging banner)
  python3 tools/build_seo_pages.py --live     # live layout at the repo root: words/, eras/, es/words/ ...
                                             # (does NOT touch index.html or sitemap.xml; not used yet)
  python3 tools/build_seo_pages.py --source=live   # read the live pages instead of preview/ (default: preview)

Pure static HTML, no JavaScript, no analytics, no external calls except Google Fonts (same as the
rest of the site). Canonical and hreflang URLs always point at the future live URLs.
"""
import html
import json
import os
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from urllib.parse import quote

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://theologytimeline.com"
ERA_ORDER = ['era-1', 'era-2', 'era-3', 'era-4', 'era-5', 'era-bridge', 'era-6', 'era-7', 'era-8']
LANGS = ['en', 'es', 'pt']

EXTRACT_JS = r'''
const fs=require('fs');
const s=fs.readFileSync(process.argv[1],'utf8');
function grab(name){const key='const '+name+' = ';const k=s.indexOf(key); if(k<0) throw new Error('missing '+name);
 const i=k+key.length; const open=s[i]; const close=open==='['?']':'}'; let d=0,q=null,esc=false;
 for(let j=i;j<s.length;j++){const c=s[j];
  if(q){ if(esc){esc=false;} else if(c==='\\'){esc=true;} else if(c===q){q=null;} continue;}
  if(c==='"'||c==="'"||c==='`'){q=c;continue;}
  if(c===open)d++; else if(c===close){d--; if(d===0) return s.slice(i,j+1);}}
 throw new Error('unterminated '+name);}
const out={ERAS:eval('('+grab('ERAS')+')'),WORDS_BY_ERA:eval('('+grab('WORDS_BY_ERA')+')')};
for (const n of ['ES_BG_BOOKS','PT_BG_BOOKS']) { try { out[n]=eval('('+grab(n)+')'); } catch(e) {} }
console.log(JSON.stringify(out));
'''


def extract(path):
    r = subprocess.run(['node', '-e', EXTRACT_JS, path], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


# ---------------------------------------------------------------- text helpers
def dashes(t):
    """House style: no em dashes or en dashes. Ranges become hyphens; sentence dashes become commas
    (or a colon before a capitalised clause). Paired dashes become a comma pair."""
    if t is None:
        return t
    t = str(t)
    t = re.sub('\s*\u2013\s*', '-', t)
    t = re.sub('(\S)\s*\u2014\s*([^\u2014.?!]+?)\s*\u2014\s*(\S)',
               lambda m: m.group(1) + ', ' + m.group(2) + (', ' if m.group(3) not in ',.;:)' else '') + m.group(3), t)

    def one(m):
        nxt = m.group(1)
        return (': ' if nxt.isupper() else ', ') + nxt
    t = re.sub('\s*\u2014\s*(\S)', one, t)
    return t.replace('\u2014', ', ')


def plain(t):
    return dashes(t) if t is not None else ''


def esc(t):
    return html.escape(plain(t), quote=True)


def slugify(t):
    t = t.replace('\u2019', '').replace("'", '')
    t = unicodedata.normalize('NFKD', t)
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'[^A-Za-z0-9]+', '-', t).strip('-').lower()


def clip(t, n=158):
    t = re.sub(r'\s+', ' ', plain(t)).strip()
    if len(t) <= n:
        return t
    cut = t[:n - 1]
    if ' ' in cut:
        cut = cut[:cut.rfind(' ')]
    return cut.rstrip(' ,;:.') + '\u2026'


def first_sentence(t):
    t = re.sub(r'\s+', ' ', plain(t)).strip()
    m = re.search(r'(.+?[.!?])(\s|$)', t)
    return m.group(1) if m else t


def strip_num(title):
    return re.sub(r'^\d+\.\s*', '', plain(title))

# ---------------------------------------------------------------- language strings
T = {
    'en': {
        'html_lang': 'en', 'hreflang': 'en', 'locale': 'en_US', 'prefix': '',
        'tagline': 'Free-to-use chronological Bible study',
        'home': 'Home', 'words': 'Key Word Studies', 'eras': 'Era Guides',
        'lang_names': {'he': 'Hebrew', 'arc': 'Aramaic', 'el': 'Greek'},
        'lang_labels': {'he': 'Hebrew (WLC)', 'arc': 'Aramaic (WLC)', 'el': 'Greek (Berean GNT)'},
        'adj': {'he': 'Hebrew', 'arc': 'Aramaic', 'el': 'Greek'},
        'word_study': 'Word Study', 'era_guide': 'Era Guide',
        'nlt': 'NLT', 'compare_ref': 'Key passage', 'strongs': "Strong's",
        'lexicon': 'Lexicon', 'reading': 'Reading', 'original': 'Form in the text',
        'says': 'The text says', 'tn': 'Translation notes', 'silent': 'The text is silent',
        'scripture': 'Scripture', 'compare': 'Compare side by side',
        'deut_tag': 'Deuterocanonical \u00b7 Catholic &amp; Orthodox Canons \u00b7 Not in Protestant Canon',
        'extra_tag': 'Extra-Canonical \u00b7 Not in Protestant Canon',
        'hist_tag': 'Historical Background \u00b7 Not Scripture',
        'in_era': 'In this era', 'related': 'More word studies from',
        'all_words': 'See all 179 Key Word Studies', 'all_eras': 'See all 9 Era Guides',
        'era_words': 'Key Word Studies in this era',
        'overview': 'Overview', 'history': 'Historical context', 'anchors': 'Theological anchors',
        'readings': 'Readings in this era', 'note': 'A note on order and background',
        'books_protestant': 'Books in the 66-book Protestant canon', 'books_extra': 'Other readings',
        'dates': 'Dates', 'setting': 'Setting', 'optional': 'Optional',
        'read_bg': 'Read on Bible Gateway', 'read_online': 'Read online',
        'prev': 'Previous', 'next': 'Next', 'psalm': 'Psalm', 'psalms': 'Psalms',
        'cta_h': 'Study the whole Bible in order',
        'cta_p': 'Theology Timeline Studio walks through Scripture chronologically from Creation to Revelation, with era lessons, audio, quizzes, and all 179 Key Word Studies in one interactive study.',
        'cta_btn': 'Open the interactive study',
        'language': 'Language',
        'words_index_title': 'Key Word Studies: 179 Hebrew, Aramaic, and Greek Bible Words | Theology Timeline Studio',
        'words_index_h1': 'Key Word Studies',
        'words_index_desc': 'All 179 Key Word Studies from Theology Timeline Studio: Hebrew, Aramaic, and Greek Bible words with the original script, Strong\u2019s entry, what the text says, and translation notes.',
        'words_index_intro': 'Some Bible words carry more in Hebrew, Aramaic, or Greek than an English translation can show. Each Key Word Study gives the original word, its Strong\u2019s entry, what the text says, and how translations render it. The studies follow the chronological reading plan, from Creation to Revelation.',
        'eras_index_title': 'Era Guides: The Bible in 9 Chronological Eras | Theology Timeline Studio',
        'eras_index_h1': 'Era Guides',
        'eras_index_desc': 'Nine era guides that walk through the Bible in chronological order, from Beginnings and the Patriarchs through the 400-year bridge to Revelation, with dates, historical context, and readings.',
        'eras_index_intro': 'Theology Timeline Studio reads the Bible in the order events happened. These nine guides cover each era: its dates, setting, overview, historical context, theological anchors, and readings.',
        'word_count': 'word studies', 'staging': 'STAGING PREVIEW: static SEO study pages, not yet published',
        'footer': 'Theology Timeline Studio is free to use.',
        'skip': 'Skip to content', 'crumb_label': 'Breadcrumb',
    },
    'es': {
        'html_lang': 'es', 'hreflang': 'es', 'locale': 'es_LA', 'prefix': 'es/',
        'tagline': 'Estudio b\u00edblico cronol\u00f3gico',
        'home': 'Inicio', 'words': 'Estudios de palabras clave', 'eras': 'Gu\u00edas de las eras',
        'lang_names': {'he': 'hebreo', 'arc': 'arameo', 'el': 'griego'},
        'lang_labels': {'he': 'Hebreo (WLC)', 'arc': 'Arameo (WLC)', 'el': 'Griego (Berean GNT)'},
        'adj': {'he': 'hebrea', 'arc': 'aramea', 'el': 'griega'},
        'word_study': 'Estudio de palabra', 'era_guide': 'Gu\u00eda de la era',
        'nlt': 'NTV', 'compare_ref': 'Pasaje clave', 'strongs': 'Strong',
        'lexicon': 'L\u00e9xico', 'reading': 'Lectura', 'original': 'Forma en el texto',
        'says': 'El texto dice', 'tn': 'Notas de traducci\u00f3n', 'silent': 'El texto guarda silencio',
        'scripture': 'Escritura', 'compare': 'Compara lado a lado',
        'deut_tag': 'Deuterocan\u00f3nico \u00b7 C\u00e1nones cat\u00f3lico y ortodoxo \u00b7 No est\u00e1 en el canon protestante',
        'extra_tag': 'Extracan\u00f3nico \u00b7 No est\u00e1 en el canon protestante',
        'hist_tag': 'Contexto hist\u00f3rico \u00b7 No es Escritura',
        'in_era': 'En esta era', 'related': 'M\u00e1s estudios de palabras de',
        'all_words': 'Ver los 179 estudios de palabras clave', 'all_eras': 'Ver las 9 gu\u00edas de las eras',
        'era_words': 'Estudios de palabras clave de esta era',
        'overview': 'Descripci\u00f3n general', 'history': 'Contexto hist\u00f3rico', 'anchors': 'Puntos teol\u00f3gicos clave',
        'readings': 'Lecturas de esta era', 'note': 'Una nota sobre el orden y el trasfondo',
        'books_protestant': 'Libros del canon protestante de 66 libros', 'books_extra': 'Otras lecturas',
        'dates': 'Fechas', 'setting': 'Marco hist\u00f3rico', 'optional': 'Opcional',
        'read_bg': 'Leer en Bible Gateway', 'read_online': 'Leer en l\u00ednea',
        'prev': 'Anterior', 'next': 'Siguiente', 'psalm': 'Salmo', 'psalms': 'Salmos',
        'cta_h': 'Estudia toda la Biblia en orden',
        'cta_p': 'Theology Timeline Studio recorre la Escritura en orden cronol\u00f3gico, de la Creaci\u00f3n al Apocalipsis, con lecciones de cada era, audio, evaluaciones y los 179 estudios de palabras clave en un solo estudio interactivo.',
        'cta_btn': 'Abrir el estudio interactivo',
        'language': 'Idioma',
        'words_index_title': 'Estudios de palabras clave: 179 palabras b\u00edblicas en hebreo, arameo y griego | Theology Timeline Studio',
        'words_index_h1': 'Estudios de palabras clave',
        'words_index_desc': 'Los 179 estudios de palabras clave de Theology Timeline Studio: palabras b\u00edblicas en hebreo, arameo y griego con el texto original, la entrada de Strong, lo que dice el texto y notas de traducci\u00f3n.',
        'words_index_intro': 'Algunas palabras de la Biblia dicen en hebreo, arameo o griego m\u00e1s de lo que una traducci\u00f3n puede mostrar. Cada estudio de palabra clave presenta la palabra original, su entrada de Strong, lo que dice el texto y c\u00f3mo la traducen las versiones. Los estudios siguen el plan de lectura cronol\u00f3gico, de la Creaci\u00f3n al Apocalipsis.',
        'eras_index_title': 'Gu\u00edas de las eras: la Biblia en 9 eras cronol\u00f3gicas | Theology Timeline Studio',
        'eras_index_h1': 'Gu\u00edas de las eras',
        'eras_index_desc': 'Nueve gu\u00edas que recorren la Biblia en orden cronol\u00f3gico, desde los or\u00edgenes y los patriarcas hasta el Apocalipsis, pasando por el puente de 400 a\u00f1os, con fechas, contexto hist\u00f3rico y lecturas.',
        'eras_index_intro': 'Theology Timeline Studio lee la Biblia en el orden en que ocurrieron los acontecimientos. Estas nueve gu\u00edas presentan cada era: sus fechas, su marco hist\u00f3rico, una descripci\u00f3n general, el contexto hist\u00f3rico, los puntos teol\u00f3gicos clave y las lecturas.',
        'word_count': 'estudios de palabras', 'staging': 'VISTA PREVIA DE PRUEBA: p\u00e1ginas SEO est\u00e1ticas, a\u00fan no publicadas',
        'footer': 'Theology Timeline Studio es de uso gratuito.',
        'skip': 'Saltar al contenido', 'crumb_label': 'Ruta de navegaci\u00f3n',
    },
    'pt': {
        'html_lang': 'pt-BR', 'hreflang': 'pt-BR', 'locale': 'pt_BR', 'prefix': 'pt/',
        'tagline': 'Estudo b\u00edblico cronol\u00f3gico',
        'home': 'In\u00edcio', 'words': 'Estudos de Palavras-Chave', 'eras': 'Guias das Eras',
        'lang_names': {'he': 'hebraico', 'arc': 'aramaico', 'el': 'grego'},
        'lang_labels': {'he': 'Hebraico (WLC)', 'arc': 'Aramaico (WLC)', 'el': 'Grego (Berean GNT)'},
        'adj': {'he': 'hebraica', 'arc': 'aramaica', 'el': 'grega'},
        'word_study': 'Estudo de palavra', 'era_guide': 'Guia da era',
        'nlt': 'NVT', 'compare_ref': 'Passagem-chave', 'strongs': 'Strong',
        'lexicon': 'L\u00e9xico', 'reading': 'Leitura', 'original': 'Forma no texto',
        'says': 'O texto diz', 'tn': 'Notas de tradu\u00e7\u00e3o', 'silent': 'O texto permanece em sil\u00eancio',
        'scripture': 'Escritura', 'compare': 'Compare lado a lado',
        'deut_tag': 'Deuterocan\u00f4nico \u00b7 C\u00e2nones cat\u00f3lico e ortodoxo \u00b7 N\u00e3o est\u00e1 no c\u00e2non protestante',
        'extra_tag': 'Extracan\u00f4nico \u00b7 N\u00e3o est\u00e1 no c\u00e2non protestante',
        'hist_tag': 'Contexto hist\u00f3rico \u00b7 N\u00e3o \u00e9 Escritura',
        'in_era': 'Nesta era', 'related': 'Mais estudos de palavras de',
        'all_words': 'Ver todos os 179 estudos de palavras-chave', 'all_eras': 'Ver todos os 9 guias das eras',
        'era_words': 'Estudos de palavras-chave desta era',
        'overview': 'Vis\u00e3o geral', 'history': 'Contexto hist\u00f3rico', 'anchors': 'Pontos teol\u00f3gicos principais',
        'readings': 'Leituras desta era', 'note': 'Uma nota sobre a ordem e o pano de fundo',
        'books_protestant': 'Livros do c\u00e2non protestante de 66 livros', 'books_extra': 'Outras leituras',
        'dates': 'Datas', 'setting': 'Contexto hist\u00f3rico e geogr\u00e1fico', 'optional': 'Opcional',
        'read_bg': 'Ler no Bible Gateway', 'read_online': 'Ler online',
        'prev': 'Anterior', 'next': 'Pr\u00f3ximo', 'psalm': 'Salmo', 'psalms': 'Salmos',
        'cta_h': 'Estude a B\u00edblia inteira em ordem',
        'cta_p': 'O Theology Timeline Studio percorre a Escritura em ordem cronol\u00f3gica, da Cria\u00e7\u00e3o ao Apocalipse, com li\u00e7\u00f5es de cada era, \u00e1udio, testes e todos os 179 estudos de palavras-chave em um s\u00f3 estudo interativo.',
        'cta_btn': 'Abrir o estudo interativo',
        'language': 'Idioma',
        'words_index_title': 'Estudos de Palavras-Chave: 179 palavras b\u00edblicas em hebraico, aramaico e grego | Theology Timeline Studio',
        'words_index_h1': 'Estudos de Palavras-Chave',
        'words_index_desc': 'Todos os 179 estudos de palavras-chave do Theology Timeline Studio: palavras b\u00edblicas em hebraico, aramaico e grego com o texto original, o verbete de Strong, o que o texto diz e notas de tradu\u00e7\u00e3o.',
        'words_index_intro': 'Algumas palavras da B\u00edblia dizem em hebraico, aramaico ou grego mais do que uma tradu\u00e7\u00e3o consegue mostrar. Cada estudo de palavra-chave apresenta a palavra original, seu verbete de Strong, o que o texto diz e como as tradu\u00e7\u00f5es a vertem. Os estudos seguem o plano de leitura cronol\u00f3gico, da Cria\u00e7\u00e3o ao Apocalipse.',
        'eras_index_title': 'Guias das Eras: a B\u00edblia em 9 eras cronol\u00f3gicas | Theology Timeline Studio',
        'eras_index_h1': 'Guias das Eras',
        'eras_index_desc': 'Nove guias que percorrem a B\u00edblia em ordem cronol\u00f3gica, dos In\u00edcios e Patriarcas at\u00e9 o Apocalipse, passando pela ponte de 400 anos, com datas, contexto hist\u00f3rico e leituras.',
        'eras_index_intro': 'O Theology Timeline Studio l\u00ea a B\u00edblia na ordem em que os acontecimentos ocorreram. Estes nove guias apresentam cada era: suas datas, seu contexto, uma vis\u00e3o geral, o contexto hist\u00f3rico, os pontos teol\u00f3gicos principais e as leituras.',
        'word_count': 'estudos de palavras', 'staging': 'PR\u00c9VIA DE TESTE: p\u00e1ginas SEO est\u00e1ticas, ainda n\u00e3o publicadas',
        'footer': 'O Theology Timeline Studio \u00e9 de uso gratuito.',
        'skip': 'Pular para o conte\u00fado', 'crumb_label': 'Trilha de navega\u00e7\u00e3o',
    },
}
for _lg in LANGS:
    T[_lg]['words_path'] = 'words'
    T[_lg]['eras_path'] = 'eras'
LANG_SWITCH = [('en', 'English'), ('es', 'Espa\u00f1ol'), ('pt', 'Portugu\u00eas')]

DEUTERO_RX = re.compile(r'^\s*(?:[1-4]\s*Maccabees|Wisdom(?: of Solomon)?|Sirach|Ecclesiasticus|Tobit|Judith|Baruch|Letter of Jeremiah|Additions to Esther|Greek Esther|Esther \(Greek\)|Prayer of Azariah|Song of (?:the )?Three|Susanna|Bel and the Dragon|Daniel 1[34]\b|Prayer of Manasseh|[12]\s*Esdras)', re.I)


def translate_books(q, books):
    if not books:
        return q
    keys = sorted(books, key=len, reverse=True)
    out = []
    for part in re.split(r'(;\s*)', str(q)):
        k = next((x for x in keys if part == x or part.startswith(x + ' ')), None)
        out.append(books[k] + part[len(k):] if k else part)
    return ''.join(out)


def bg_url(lang, query, books, version=None):
    deut = bool(DEUTERO_RX.search(query))
    v0 = version or ('NRSVUE' if deut else 'NLT')
    q = query
    if lang == 'es':
        v = 'DHH' if v0 == 'NRSVUE' else ('NTV' if v0 == 'NLT' else v0)
        q = translate_books(query, books)
    elif lang == 'pt':
        v = 'NVT' if v0 == 'NLT' else v0
        q = query if v == 'NRSVUE' else translate_books(query, books)
    else:
        v = v0
    return 'https://www.biblegateway.com/passage/?search=' + quote(q, safe='') + '&version=' + v


def ref_label(lang, ref, books):
    """Display label for a Scripture reference: localized book name, hyphens kept (no en dashes)."""
    ref = plain(ref)
    return translate_books(ref, books) if lang in ('es', 'pt') else ref

# ---------------------------------------------------------------- CSS
CSS = '''*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;color-scheme:light dark}
body{margin:0;font-family:Inter,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#FBF9F5;color:#1C1917;line-height:1.6;overflow-x:hidden}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.skip{position:absolute;left:-9999px;top:0;background:#fff;padding:.5rem 1rem;z-index:99}.skip:focus{left:0}
.staging{background:#fef3c7;color:#78350f;font-size:.8125rem;font-weight:600;padding:.45rem 1rem;text-align:center}
header.site{background:#4A4A4A}
.brand{display:flex;align-items:center;gap:.75rem;max-width:60rem;margin:0 auto;padding:.85rem 1rem;color:#fff;text-decoration:none}
.brand svg{width:2.5rem;height:2.5rem;flex:0 0 auto}
.brand strong{display:block;font:600 1.25rem/1.15 Newsreader,Georgia,serif}
.brand span{display:block;margin-top:.1rem;font-size:.8125rem;color:#D4D4D4}
nav.top{max-width:60rem;margin:0 auto;padding:0 1rem .75rem;display:flex;flex-wrap:wrap;gap:.35rem 1.1rem;font-size:.875rem}
nav.top a{color:#F3F4F6;text-decoration:none;border-bottom:1px solid transparent}nav.top a:hover{border-bottom-color:#F7931A}
main{max-width:60rem;margin:0 auto;padding:1rem 1rem 2.5rem}
.crumbs{font-size:.8125rem;color:#57534E;margin:.25rem 0 1rem;display:flex;flex-wrap:wrap;gap:.25rem .4rem}
.crumbs a{color:#0c4a6e}
.crumbs span.sep{color:#a8a29e}
article.card,.panel{background:#fff;border:1px solid #E7E2D8;border-radius:1.1rem;padding:1.4rem 1.25rem;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.kicker{margin:0;font-size:.75rem;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#B45309}
h1{margin:.2rem 0 .3rem;font:600 clamp(1.8rem,5vw,2.6rem)/1.15 Newsreader,Georgia,serif;overflow-wrap:anywhere}
h2{margin:1.8rem 0 .6rem;font:600 1.4rem/1.25 Newsreader,Georgia,serif}
.gloss{margin:.1rem 0 0;font-size:1.05rem;color:#44403C}
.orig-box{margin:1rem 0 0;padding:.9rem 1rem;border:1px solid #E7E2D8;border-radius:.8rem;background:#FBF9F5;display:flex;flex-wrap:wrap;align-items:baseline;gap:.4rem 1rem}
.orig{font-size:2rem;line-height:1.5}
.orig.heb,.o.heb{font-family:'SBL Hebrew','Ezra SIL','Noto Serif Hebrew','Times New Roman',serif}
.orig.grk,.o.grk{font-family:'SBL Greek','Gentium Plus','Noto Serif','Times New Roman',serif}
.meta{font-size:.875rem;color:#57534E;font-weight:400}
.lex{margin:.8rem 0 0;font-size:.9375rem;color:#44403C}
.lead{margin:.9rem 0 0;font-size:1.0625rem}
ul.lines{list-style:none;padding:0;margin:.6rem 0 0}
li.line{padding:.85rem 0;border-top:1px solid #E7E2D8}
.badges{display:flex;flex-wrap:wrap;gap:.35rem;margin:0 0 .35rem}
.badge{display:inline-block;font-size:.72rem;font-weight:600;padding:.12rem .55rem;border-radius:9999px;border:1px solid #d6d3d1;background:#f5f5f4;color:#44403C}
.b-says{background:#ecfdf5;color:#065f46;border-color:#a7f3d0}
.b-tn{background:#eff6ff;color:#1e40af;border-color:#bfdbfe}
.b-silent{background:#fff7ed;color:#9a3412;border-color:#fed7aa}
.b-deut{background:#faf5ff;color:#6b21a8;border-color:#e9d5ff}
.b-extra{background:#fdf2f8;color:#9d174d;border-color:#fbcfe8}
.b-hist{background:#f5f5f4;color:#44403C;border-color:#d6d3d1}
.line p{margin:0;font-size:1rem}
.refs{margin:.35rem 0 0;font-size:.875rem;color:#57534E}
.refs a{color:#0c4a6e;margin-right:.55rem;white-space:nowrap}
a{color:#0c4a6e}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(13rem,100%),1fr));gap:.6rem;margin:1rem 0 0}
.fact{padding:.7rem .85rem;border:1px solid #E7E2D8;border-radius:.7rem;background:#FBF9F5}
.fact dt{font-size:.72rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#57534E}
.fact dd{margin:.15rem 0 0}
.anchors{padding-left:1.2rem}.anchors li{margin:.35rem 0}
.readings{list-style:none;padding:0;margin:.4rem 0 0}
.readings li{padding:.7rem 0;border-top:1px solid #E7E2D8}
.readings .r-ref{font-weight:600}
.readings .r-note{display:block;font-size:.9375rem;color:#44403C;margin-top:.15rem}
.readings .r-links{display:flex;flex-wrap:wrap;gap:.2rem .9rem;font-size:.875rem;margin-top:.2rem}
.chips{list-style:none;padding:0;margin:.6rem 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(14rem,100%),1fr));gap:.55rem}
.chips a{display:block;height:100%;padding:.65rem .8rem;border:1px solid #E7E2D8;border-radius:.7rem;background:#fff;text-decoration:none;color:#1C1917}
.chips a:hover{border-color:#F7931A;background:#fff7ed}
.chips .t{display:block;font-weight:600}
.chips .o{font-size:1.15rem;margin-left:.35rem}
.chips .g{display:block;font-size:.8125rem;color:#57534E}
.era-sec{margin-top:1.6rem}
.era-sec h2{margin-bottom:.2rem}
.era-sec h2 a{color:inherit;text-decoration:none}
.pager{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.6rem;margin:1.4rem 0 0;font-size:.9375rem}
.pager a{text-decoration:none;padding:.45rem .8rem;border:1px solid #E7E2D8;border-radius:.6rem;background:#fff}
.cta{margin:2rem 0 0;padding:1.4rem 1.25rem;border-radius:1.1rem;background:#4A4A4A;color:#fff;text-align:center}
.cta h2{margin:0 0 .4rem;color:#fff}
.cta p{margin:0 auto 1rem;max-width:38rem;color:#E5E5E5}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:3rem;padding:.7rem 1.5rem;border-radius:9999px;background:#F7931A;color:#1c1917;font-weight:600;text-decoration:none;font-size:1.05rem}
.btn:hover{background:#fbab45}
.btn:focus-visible,a:focus-visible{outline:3px solid #1d4ed8;outline-offset:2px}
.langs{margin:1.25rem 0 0;font-size:.875rem;color:#57534E;text-align:center}
footer.site{margin:1rem 0 0;font-size:.8125rem;color:#57534E;text-align:center}
.era-cards{list-style:none;padding:0;margin:1rem 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(16rem,100%),1fr));gap:.8rem}
.era-cards a{display:block;height:100%;padding:1rem;border:1px solid #E7E2D8;border-radius:.9rem;background:#fff;text-decoration:none;color:#1C1917}
.era-cards a:hover{border-color:#F7931A}
.era-cards .b{font-size:.72rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#B45309}
.era-cards .t{display:block;font:600 1.2rem/1.25 Newsreader,Georgia,serif;margin:.15rem 0}
.era-cards .d{display:block;font-size:.85rem;color:#57534E}
.era-cards .o{display:block;font-size:.9rem;margin-top:.4rem;color:#44403C}
img,svg{max-width:100%}
@media (max-width:420px){article.card,.panel{padding:1.1rem .95rem}.orig{font-size:1.7rem}}
@media (prefers-color-scheme:dark){
body{background:#24211f;color:#dbd8d4}
.staging{background:#463d1b;color:#e9a782}
article.card,.panel,.chips a,.pager a,.era-cards a{background:#201d1b;border-color:#514c48;color:#dbd8d4}
.orig-box,.fact{background:#2a2624;border-color:#514c48}
h1,h2,h3{color:#f5f5f4}
.gloss,.lex,.line p,.readings .r-note,.era-cards .o{color:#d6d0c9}
.meta,.refs,.crumbs,.chips .g,.era-cards .d,.langs,footer.site,.fact dt{color:#bfb9b1}
.kicker,.era-cards .b{color:#f0a871}
li.line,.readings li{border-top-color:#514c48}
a,.crumbs a,.refs a{color:#8ecdf0}
.chips a:hover{background:#332c19;border-color:#F7931A}
.badge{background:#2a2624;color:#d6d3d1;border-color:#57534e}
.b-says{background:#13301f;color:#86efac;border-color:#2f6b45}
.b-tn{background:#172554;color:#bfdbfe;border-color:#1e40af}
.b-silent{background:#3c2b17;color:#e9977c;border-color:#8a5f2e}
.b-deut{background:#2e1a3d;color:#e9d5ff;border-color:#6b21a8}
.b-extra{background:#3b1226;color:#fbcfe8;border-color:#9d174d}
.b-hist{background:#2a2624;color:#d6d3d1;border-color:#57534e}
.cta{background:#1b1917;border:1px solid #514c48}
.skip{background:#201d1b;color:#dbd8d4}
}
'''

LOGO = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="#F7931A" stroke-width="1.5">'
        '<path stroke-linecap="round" stroke-linejoin="round" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"/></svg>')


# ---------------------------------------------------------------- URL helpers
class Ctx:
    def __init__(self, staging):
        self.staging = staging
        self.out_root = os.path.join(REPO, 'preview') if staging else REPO


def live_url(lang, kind, slug=None):
    p = T[lang]['prefix']
    if kind == 'home':
        return SITE + '/' + p
    base = SITE + '/' + p + T[lang][kind + '_path'] + '/'
    return base + (slug + '/' if slug else '')


def rel(from_parts, to_parts):
    a, b = from_parts[:-1], to_parts[:-1]
    i = 0
    while i < len(a) and i < len(b) and a[i] == b[i]:
        i += 1
    parts = ['..'] * (len(a) - i) + b[i:]
    return ('/'.join(parts) + '/') if parts else './'


def page_parts(lang, kind, slug=None):
    parts = ([lang] if lang != 'en' else []) + [T[lang][kind + '_path']]
    if slug:
        parts.append(slug)
    return parts + ['index.html']


def home_parts(lang):
    return ([lang] if lang != 'en' else []) + ['index.html']


# ---------------------------------------------------------------- page shell
def hreflangs(kind, slug=None):
    out = ['<link rel="alternate" hreflang="' + T[lg]['hreflang'] + '" href="' + live_url(lg, kind, slug) + '" />' for lg in LANGS]
    out.append('<link rel="alternate" hreflang="x-default" href="' + live_url('en', kind, slug) + '" />')
    return '\n  '.join(out)


def shell(ctx, lang, kind, slug, title, desc, crumbs, body, collection=False):
    page = _shell(ctx, lang, kind, slug, title, desc, crumbs, body, collection)
    import search_snippets
    path = '/' + '/'.join(page_parts(lang, kind, slug)[:-1]) + '/'
    return search_snippets.apply(page, path, not ctx.staging)


def _shell(ctx, lang, kind, slug, title, desc, crumbs, body, collection=False):
    t = T[lang]
    canon = live_url(lang, kind, slug)
    here = page_parts(lang, kind, slug)
    ld = {
        '@context': 'https://schema.org', '@type': 'CollectionPage' if collection else 'Article',
        'headline' if not collection else 'name': plain(title).split(' | ')[0],
        'description': plain(desc), 'inLanguage': t['html_lang'], 'url': canon,
        'mainEntityOfPage': {'@type': 'WebPage', '@id': canon},
        'isPartOf': {'@type': 'WebSite', '@id': SITE + '/#website', 'name': 'Theology Timeline Studio', 'url': SITE + '/'},
        'publisher': {'@type': 'Organization', 'name': 'Theology Timeline Studio', 'url': SITE + '/',
                      'logo': {'@type': 'ImageObject', 'url': SITE + '/icon-512.png'}},
        'image': SITE + ('/og-image-es.png' if lang == 'es' else '/og-image.png'),
    }
    crumb_ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        dict({'@type': 'ListItem', 'position': i + 1, 'name': plain(c[0])}, **({'item': c[2]} if c[2] else {}))
        for i, c in enumerate(crumbs)]}
    nav = ' '.join([
        '<a href="' + rel(here, home_parts(lang)) + '">' + esc(t['home']) + '</a>',
        '<a href="' + rel(here, page_parts(lang, 'words')) + '">' + esc(t['words']) + '</a>',
        '<a href="' + rel(here, page_parts(lang, 'eras')) + '">' + esc(t['eras']) + '</a>',
    ])
    crumb_html = ' <span class="sep" aria-hidden="true">/</span> '.join(
        ('<a href="' + c[1] + '">' + esc(c[0]) + '</a>' if c[1] else '<span aria-current="page">' + esc(c[0]) + '</span>') for c in crumbs)
    sw = []
    for lg, name in LANG_SWITCH:
        if lg == lang:
            sw.append('<span aria-current="true" lang="' + T[lg]['html_lang'] + '">' + name + '</span>')
        else:
            sw.append('<a href="' + rel(here, page_parts(lg, kind, slug)) + '" hreflang="' + T[lg]['hreflang'] + '" lang="' + T[lg]['html_lang'] + '">' + name + '</a>')
    staging = '<div class="staging">' + esc(t['staging']) + '</div>\n' if ctx.staging else ''
    robots = '<meta name="robots" content="noindex" />\n  ' if ctx.staging else ''
    og_img = SITE + ('/og-image-es.png' if lang == 'es' else '/og-image.png')
    return '''<!DOCTYPE html>
<html lang="''' + t['html_lang'] + '''">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="color-scheme" content="light dark" />
  <meta name="theme-color" content="#4A4A4A" media="(prefers-color-scheme: light)" />
  <meta name="theme-color" content="#161311" media="(prefers-color-scheme: dark)" />
  ''' + robots + '''<title>''' + esc(title) + '''</title>
  <meta name="description" content="''' + esc(desc) + '''" />
  <link rel="canonical" href="''' + canon + '''" />
  ''' + hreflangs(kind, slug) + '''
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;1,6..72,400&display=swap" />
  <meta property="og:type" content="''' + ('website' if collection else 'article') + '''" />
  <meta property="og:site_name" content="Theology Timeline Studio" />
  <meta property="og:title" content="''' + esc(title) + '''" />
  <meta property="og:description" content="''' + esc(desc) + '''" />
  <meta property="og:url" content="''' + canon + '''" />
  <meta property="og:locale" content="''' + t['locale'] + '''" />
  <meta property="og:image" content="''' + og_img + '''" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="''' + esc(title) + '''" />
  <meta name="twitter:description" content="''' + esc(desc) + '''" />
  <meta name="twitter:image" content="''' + og_img + '''" />
  <script type="application/ld+json">
''' + json.dumps(ld, ensure_ascii=False, indent=2) + '''
  </script>
  <script type="application/ld+json">
''' + json.dumps(crumb_ld, ensure_ascii=False, indent=2) + '''
  </script>
  <style>
''' + CSS + '''  </style>
</head>
<body>
<a class="skip" href="#main">''' + esc(t['skip']) + '''</a>
''' + staging + '''<header class="site"><a class="brand" href="''' + rel(here, home_parts(lang)) + '''">''' + LOGO + '''<div><strong>Theology Timeline Studio</strong><span>''' + esc(t['tagline']) + '''</span></div></a>
<nav class="top" aria-label="''' + esc(t['home']) + '''">''' + nav + '''</nav></header>
<main id="main">
<nav class="crumbs" aria-label="''' + esc(t['crumb_label']) + '''">''' + crumb_html + '''</nav>
''' + body + '''
<p class="langs"><span>''' + esc(t['language']) + ''':</span> ''' + ' \u00b7 '.join(sw) + '''</p>
<footer class="site"><p>''' + esc(t['footer']) + ''' <a href="https://www.facebook.com/theologytimelinestudio" target="_blank" rel="noopener">Facebook</a></p></footer>
</main>
</body>
</html>
'''


def cta(lang):
    t = T[lang]
    return ('<section class="cta"><h2>' + esc(t['cta_h']) + '</h2><p>' + esc(t['cta_p']) + '</p>'
            '<a class="btn" href="' + live_url(lang, 'home') + '">' + esc(t['cta_btn']) + '</a></section>')


# ---------------------------------------------------------------- model
class Model:
    def __init__(self, source_root):
        self.data = {}
        for lg in LANGS:
            p = os.path.join(source_root, lg if lg != 'en' else '', 'index.html')
            self.data[lg] = extract(p)
        self.books = {'es': self.data['es'].get('ES_BG_BOOKS', {}), 'pt': self.data['pt'].get('PT_BG_BOOKS', {})}
        en = self.data['en']
        self.words = [(eid, w['id']) for eid in ERA_ORDER for w in en['WORDS_BY_ERA'].get(eid, [])]
        for lg in LANGS:
            ids = [(eid, w['id']) for eid in ERA_ORDER for w in self.data[lg]['WORDS_BY_ERA'].get(eid, [])]
            if ids != self.words:
                raise SystemExit('Word ids differ in ' + lg)
        if len(self.words) != 179 or len(en['ERAS']) != 9:
            raise SystemExit('Unexpected counts: %d words, %d eras' % (len(self.words), len(en['ERAS'])))
        base = {k: slugify(self.word('en', *k)['term']) for k in self.words}
        cnt = Counter(base.values())
        self.wslug = {k: (v if cnt[v] == 1 else v + '-' + k[0]) for k, v in base.items()}
        self.eslug = {}
        for e in en['ERAS']:
            self.eslug[e['id']] = 'intertestamental-bridge' if e['id'] == 'era-bridge' else slugify(e['shortTitle'])
        if len(set(self.wslug.values())) != len(self.wslug) or len(set(self.eslug.values())) != len(self.eslug):
            raise SystemExit('Slug collision')

    def word(self, lg, eid, wid):
        return next(w for w in self.data[lg]['WORDS_BY_ERA'][eid] if w['id'] == wid)

    def era(self, lg, eid):
        return next(e for e in self.data[lg]['ERAS'] if e['id'] == eid)

    def era_words(self, eid):
        return [(e, w) for e, w in self.words if e == eid]

    def block_ref(self, lg, eid, bid):
        b = next((b for b in self.era(lg, eid)['blocks'] if b['id'] == bid), None)
        return b['ref'] if b else ''

    def is_dup(self, eid, wid):
        term = self.word('en', eid, wid)['term']
        return sum(1 for e2, w2 in self.words if self.word('en', e2, w2)['term'] == term) > 1


def era_name(m, lg, eid):
    return plain(m.era(lg, eid)['shortTitle'])


def era_badge(m, lg, eid):
    return plain(m.era(lg, eid).get('badge', ''))


# ---------------------------------------------------------------- word pages
def orig_html(w, cls='orig'):
    lang = w.get('lang', 'he')
    attrs = 'lang="grc" dir="ltr"' if lang == 'el' else 'lang="' + lang + '" dir="rtl"'
    k = 'grk' if lang == 'el' else 'heb'
    return '<span class="' + cls + ' ' + k + '" ' + attrs + '>' + esc(w.get('lemma') or w.get('forms') or '') + '</span>'


def dup_suffix(m, lg, eid, wid):
    w = m.word(lg, eid, wid)
    if m.is_dup(eid, wid) and w.get('compare'):
        return ' (' + ref_label(lg, w['compare'], m.books.get(lg)) + ')'
    return ''


def word_title(m, lg, eid, wid):
    t = T[lg]
    w = m.word(lg, eid, wid)
    name = plain(w['term']) + dup_suffix(m, lg, eid, wid)
    if lg == 'en':
        return name + ': ' + t['adj'][w['lang']] + ' Word Study | Theology Timeline Studio'
    if lg == 'es':
        return name + ': estudio de palabra ' + t['adj'][w['lang']] + ' | Theology Timeline Studio'
    return name + ': estudo de palavra ' + t['adj'][w['lang']] + ' | Theology Timeline Studio'


def word_desc(m, lg, eid, wid):
    w = m.word(lg, eid, wid)
    name = plain(w['term'])
    langname = T[lg]['lang_names'][w['lang']]
    says = next((l['text'] for l in w['lines'] if l['t'] == 'says'), w['lines'][0]['text'] if w['lines'] else '')
    if lg == 'en':
        head = name + ', the ' + langname + ' word behind "' + plain(w['nlt']) + '" (NLT) in ' + plain(w.get('compare', '')) + '. '
    elif lg == 'es':
        head = name + ', la palabra en ' + langname + ' detr\u00e1s de \u00ab' + plain(w['nlt']) + '\u00bb (NTV) en ' + ref_label(lg, w.get('compare', ''), m.books['es']) + '. '
    else:
        head = name + ', a palavra em ' + langname + ' por tr\u00e1s de \u201c' + plain(w['nlt']) + '\u201d (NVT) em ' + ref_label(lg, w.get('compare', ''), m.books['pt']) + '. '
    return clip(head + first_sentence(says))


def line_html(m, lg, w, l):
    t = T[lg]
    books = m.books.get(lg)
    kind = l['t'] if l['t'] in ('says', 'tn', 'silent') else 'says'
    badges = '<span class="badge b-' + kind + '">' + esc(t[kind]) + '</span>'
    if l.get('tag') == 'deuterocanonical':
        badges += '<span class="badge b-deut">' + t['deut_tag'] + '</span>'
    refs = ''
    if l.get('refs'):
        links = ' '.join('<a href="' + html.escape(bg_url(lg, r, books)) + '" target="_blank" rel="noopener">' + esc(ref_label(lg, r, books)) + '</a>'
                         for r in l['refs'])
        refs = '<p class="refs">' + esc(t['scripture']) + ': ' + links + '</p>'
    extra = ''
    if kind == 'tn' and w.get('compare'):
        c = w['compare']
        cmp_links = ' \u00b7 '.join('<a href="' + html.escape(bg_url(lg, c, books, v)) + '" target="_blank" rel="noopener">' + esc(ref_label(lg, c, books)) + ' (' + v + ')</a>'
                                    for v in ('NLT', 'KJV', 'YLT'))
        extra = '<p class="refs">' + esc(t['compare']) + ': ' + cmp_links + '</p>'
    return '<li class="line"><div class="badges">' + badges + '</div><p>' + esc(l['text']) + '</p>' + refs + extra + '</li>'


def word_chip(m, lg, eid, wid, here):
    w = m.word(lg, eid, wid)
    href = rel(here, page_parts(lg, 'words', m.wslug[(eid, wid)]))
    return ('<li><a href="' + href + '"><span class="t">' + esc(w['term']) + dup_suffix(m, lg, eid, wid) + orig_html(w, 'o') + '</span>'
            '<span class="g">' + esc(T[lg]['lang_labels'][w['lang']]) + ' \u00b7 ' + esc(T[lg]['nlt']) + ': ' + esc(w['nlt']) + '</span></a></li>')


def build_word(ctx, m, lg, eid, wid):
    t = T[lg]
    w = m.word(lg, eid, wid)
    slug = m.wslug[(eid, wid)]
    here = page_parts(lg, 'words', slug)
    books = m.books.get(lg)
    title = word_title(m, lg, eid, wid)
    desc = word_desc(m, lg, eid, wid)
    era_href = rel(here, page_parts(lg, 'eras', m.eslug[eid]))
    crumbs = [(t['home'], rel(here, home_parts(lg)), live_url(lg, 'home')),
              (t['words'], rel(here, page_parts(lg, 'words')), live_url(lg, 'words')),
              (plain(w['term']) + dup_suffix(m, lg, eid, wid), None, canon_of(lg, 'words', slug))]
    kicker = t['word_study'] + ' \u00b7 ' + t['lang_labels'][w['lang']]
    facts = []
    if w.get('forms') and w.get('forms') != w.get('lemma'):
        facts.append((t['original'] if 'original' in t else '', orig_html({'lemma': w['forms'], 'lang': w['lang']})))
    facts.append((t['nlt'], esc(w['nlt'])))
    if w.get('compare'):
        c = w['compare']
        facts.append((t['compare_ref'], '<a href="' + html.escape(bg_url(lg, c, books)) + '" target="_blank" rel="noopener">' + esc(ref_label(lg, c, books)) + '</a>'))
    facts.append((t['in_era'], '<a href="' + era_href + '">' + esc(era_badge(m, lg, eid)) + ' \u00b7 ' + esc(era_name(m, lg, eid)) + '</a>'))
    blk = m.block_ref(lg, eid, w.get('block'))
    if blk:
        facts.append((t['reading'], esc(blk)))
    facts_html = ''.join('<div class="fact"><dt>' + esc(k) + '</dt><dd>' + v + '</dd></div>' for k, v in facts)
    sn = ', '.join(w.get('sn', []))
    lines = '\n'.join(line_html(m, lg, w, l) for l in w['lines'])
    related = [(e, x) for e, x in m.era_words(eid) if x != wid]
    rel_html = ''.join(word_chip(m, lg, e, x, here) for e, x in related)
    idx = m.words.index((eid, wid))
    pager = []
    if idx > 0:
        pe, pw = m.words[idx - 1]
        pager.append('<a href="' + rel(here, page_parts(lg, 'words', m.wslug[(pe, pw)])) + '" rel="prev">\u2190 ' + esc(t['prev']) + ': ' + esc(m.word(lg, pe, pw)['term']) + dup_suffix(m, lg, pe, pw) + '</a>')
    else:
        pager.append('<span></span>')
    if idx < len(m.words) - 1:
        ne, nw = m.words[idx + 1]
        pager.append('<a href="' + rel(here, page_parts(lg, 'words', m.wslug[(ne, nw)])) + '" rel="next">' + esc(t['next']) + ': ' + esc(m.word(lg, ne, nw)['term']) + dup_suffix(m, lg, ne, nw) + ' \u2192</a>')
    lex = ('<p class="lex"><strong>' + esc(t['lexicon']) + ':</strong> ' + esc(w['lex']) + '</p>') if w.get('lex') else ''
    body = '''<article class="card">
<p class="kicker">''' + esc(kicker) + '''</p>
<h1>''' + esc(w['term']) + '''</h1>
<p class="gloss">''' + esc(t['nlt']) + ''': ''' + esc(w['nlt']) + '''</p>
<div class="orig-box">''' + orig_html(w) + '''<span class="meta">''' + esc(t['lang_labels'][w['lang']]) + ((' \u00b7 ' + esc(t['strongs']) + ' ' + esc(sn)) if sn else '') + '''</span></div>
''' + lex + '''
<dl class="facts">''' + facts_html + '''</dl>
<ul class="lines">
''' + lines + '''
</ul>
</article>
''' + cta(lg) + '''
<nav class="pager" aria-label="''' + esc(t['words']) + '''">''' + ''.join(pager) + '''</nav>
<section>
<h2>''' + esc(t['related']) + ''' <a href="''' + era_href + '''">''' + esc(era_name(m, lg, eid)) + '''</a></h2>
<ul class="chips">''' + rel_html + '''</ul>
<p><a href="''' + rel(here, page_parts(lg, 'words')) + '''">''' + esc(t['all_words']) + '''</a></p>
</section>'''
    return shell(ctx, lg, 'words', slug, title, desc, crumbs, body)


def canon_of(lg, kind, slug=None):
    return live_url(lg, kind, slug)


# ---------------------------------------------------------------- era pages
def compress_nums(nums):
    nums = sorted(set(nums))
    groups, start, prev = [], None, None
    for n in nums:
        if start is None:
            start = prev = n
        elif n == prev + 1:
            prev = n
        else:
            groups.append(str(start) if start == prev else str(start) + '-' + str(prev))
            start = prev = n
    if start is not None:
        groups.append(str(start) if start == prev else str(start) + '-' + str(prev))
    return groups


def block_display(lg, b):
    t = T[lg]
    ref = b['ref']
    if b.get('psalms'):
        groups = compress_nums(b['psalms'])
        word = t['psalm'] if len(b['psalms']) == 1 else t['psalms']
        ps = word + ' ' + ', '.join(groups)
        ref = ps if ref == 'Davidic Psalms' else ref + ' + ' + ps
    return ref


def canon_badge(lg, b):
    t = T[lg]
    c = b.get('canon')
    out = ''
    if c == 'deuterocanonical':
        out = '<span class="badge b-deut">' + t['deut_tag'] + '</span>'
    elif c == 'extra-canonical':
        out = '<span class="badge b-extra">' + t['extra_tag'] + '</span>'
    elif c in ('historical-context', 'historical-background'):
        out = '<span class="badge b-hist">' + t['hist_tag'] + '</span>'
    if b.get('optional') and (b.get('note') or '').strip().lower().split(':')[0] not in ('optional', 'opcional'):
        out += '<span class="badge">' + esc(t['optional']) + '</span>'
    return out


def era_title(m, lg, eid):
    name = strip_num(m.era(lg, eid)['title'])
    if lg == 'en':
        return name + (': Era Guide' if eid == 'era-bridge' else ': Bible Era Guide') + ' | Theology Timeline Studio'
    if lg == 'es':
        return name + ': gu\u00eda de la era | Theology Timeline Studio'
    return name + ': guia da era | Theology Timeline Studio'


def build_era(ctx, m, lg, eid):
    t = T[lg]
    e = m.era(lg, eid)
    books = m.books.get(lg)
    slug = m.eslug[eid]
    here = page_parts(lg, 'eras', slug)
    title = era_title(m, lg, eid)
    desc = clip(plain(e['dates']) + '. ' + first_sentence(e['overview']))
    crumbs = [(t['home'], rel(here, home_parts(lg)), live_url(lg, 'home')),
              (t['eras'], rel(here, page_parts(lg, 'eras')), live_url(lg, 'eras')),
              (strip_num(e['title']), None, live_url(lg, 'eras', slug))]
    facts = [('dates', e.get('dates')), ('setting', e.get('empires'))]
    cs = e.get('canonSummary') or {}
    if cs.get('protestant'):
        facts.append(('books_protestant', cs['protestant']))
    if cs.get('extra'):
        facts.append(('books_extra', cs['extra']))
    facts_html = ''.join('<div class="fact"><dt>' + esc(t[k]) + '</dt><dd>' + esc(v) + '</dd></div>' for k, v in facts if v)
    anchors = ''.join('<li>' + esc(a) + '</li>' for a in e.get('theologicalAnchors', []))
    reads = []
    for b in e['blocks']:
        links = []
        if b.get('q'):
            v = b.get('v')
            label = t['read_bg'] + (' (' + v + ')' if v and lg == 'en' else '')
            links.append('<a href="' + html.escape(bg_url(lg, b['q'], books, v)) + '" target="_blank" rel="noopener">' + esc(label) + '</a>')
        if b.get('psalms'):
            groups = compress_nums(b['psalms'])
            q = '; '.join('Psalm ' + g for g in groups)
            word = t['psalm'] if len(b['psalms']) == 1 else t['psalms']
            links.append('<a href="' + html.escape(bg_url(lg, q, books)) + '" target="_blank" rel="noopener">' + esc(t['read_bg']) + ': ' + esc(word) + ' ' + esc(', '.join(groups)) + '</a>')
        if b.get('extUrl'):
            links.append('<a href="' + html.escape(b['extUrl']) + '" target="_blank" rel="noopener">' + esc(b.get('extLabel') or t['read_online']) + '</a>')
        badge = canon_badge(lg, b)
        reads.append('<li><span class="r-ref">' + esc(block_display(lg, b)) + '</span>'
                     + (' <span class="badges" style="display:inline-flex">' + badge + '</span>' if badge else '')
                     + ('<span class="r-note">' + esc(b['note']) + '</span>' if b.get('note') else '')
                     + ('<span class="r-links">' + ' '.join(links) + '</span>' if links else '') + '</li>')
    words = ''.join(word_chip(m, lg, we, ww, here) for we, ww in m.era_words(eid))
    i = ERA_ORDER.index(eid)
    pager = []
    if i > 0:
        p = ERA_ORDER[i - 1]
        pager.append('<a href="' + rel(here, page_parts(lg, 'eras', m.eslug[p])) + '" rel="prev">\u2190 ' + esc(t['prev']) + ': ' + esc(era_name(m, lg, p)) + '</a>')
    else:
        pager.append('<span></span>')
    if i < len(ERA_ORDER) - 1:
        n = ERA_ORDER[i + 1]
        pager.append('<a href="' + rel(here, page_parts(lg, 'eras', m.eslug[n])) + '" rel="next">' + esc(t['next']) + ': ' + esc(era_name(m, lg, n)) + ' \u2192</a>')
    note = ('<h2>' + esc(t['note']) + '</h2><p>' + esc(e['blindSpotNote']) + '</p>') if e.get('blindSpotNote') else ''
    body = '''<article class="card">
<p class="kicker">''' + esc(t['era_guide']) + ''' \u00b7 ''' + esc(e.get('badge', '')) + '''</p>
<h1>''' + esc(strip_num(e['title'])) + '''</h1>
<dl class="facts">''' + facts_html + '''</dl>
<h2>''' + esc(t['overview']) + '''</h2>
<p class="lead">''' + esc(e['overview']) + '''</p>
<h2>''' + esc(t['history']) + '''</h2>
<p>''' + esc(e['historicalContext']) + '''</p>
''' + (('<h2>' + esc(t['anchors']) + '</h2><ul class="anchors">' + anchors + '</ul>') if anchors else '') + '''
<h2>''' + esc(t['readings']) + '''</h2>
<ul class="readings">''' + ''.join(reads) + '''</ul>
''' + note + '''
</article>
''' + cta(lg) + '''
<nav class="pager" aria-label="''' + esc(t['eras']) + '''">''' + ''.join(pager) + '''</nav>
<section>
<h2>''' + esc(t['era_words']) + ''' (''' + str(len(m.era_words(eid))) + ''')</h2>
<ul class="chips">''' + words + '''</ul>
<p><a href="''' + rel(here, page_parts(lg, 'eras')) + '''">''' + esc(t['all_eras']) + '''</a></p>
</section>'''
    return shell(ctx, lg, 'eras', slug, title, desc, crumbs, body)


# ---------------------------------------------------------------- index pages
def build_words_index(ctx, m, lg):
    t = T[lg]
    here = page_parts(lg, 'words')
    crumbs = [(t['home'], rel(here, home_parts(lg)), live_url(lg, 'home')), (t['words'], None, live_url(lg, 'words'))]
    secs = []
    for eid in ERA_ORDER:
        pool = m.era_words(eid)
        chips = ''.join(word_chip(m, lg, e, w, here) for e, w in pool)
        secs.append('<section class="era-sec"><h2><a href="' + rel(here, page_parts(lg, 'eras', m.eslug[eid])) + '">' + esc(era_badge(m, lg, eid)) + ' \u00b7 ' + esc(era_name(m, lg, eid)) + '</a> '
                    '<span class="meta">(' + str(len(pool)) + ' ' + esc(t['word_count']) + ')</span></h2><ul class="chips">' + chips + '</ul></section>')
    body = '''<div class="panel">
<p class="kicker">Theology Timeline Studio</p>
<h1>''' + esc(t['words_index_h1']) + '''</h1>
<p class="lead">''' + esc(t['words_index_intro']) + '''</p>
</div>
''' + ''.join(secs) + '''
''' + cta(lg)
    return shell(ctx, lg, 'words', None, t['words_index_title'], t['words_index_desc'], crumbs, body, collection=True)


def build_eras_index(ctx, m, lg):
    t = T[lg]
    here = page_parts(lg, 'eras')
    crumbs = [(t['home'], rel(here, home_parts(lg)), live_url(lg, 'home')), (t['eras'], None, live_url(lg, 'eras'))]
    cards = []
    for eid in ERA_ORDER:
        e = m.era(lg, eid)
        cards.append('<li><a href="' + rel(here, page_parts(lg, 'eras', m.eslug[eid])) + '"><span class="b">' + esc(e.get('badge', '')) + '</span>'
                     '<span class="t">' + esc(era_name(m, lg, eid)) + '</span><span class="d">' + esc(e['dates']) + '</span>'
                     '<span class="o">' + esc(clip(first_sentence(e['overview']), 150)) + '</span></a></li>')
    body = '''<div class="panel">
<p class="kicker">Theology Timeline Studio</p>
<h1>''' + esc(t['eras_index_h1']) + '''</h1>
<p class="lead">''' + esc(t['eras_index_intro']) + '''</p>
<ul class="era-cards">''' + ''.join(cards) + '''</ul>
</div>
''' + cta(lg)
    return shell(ctx, lg, 'eras', None, t['eras_index_title'], t['eras_index_desc'], crumbs, body, collection=True)


# ---------------------------------------------------------------- sitemap preview
def sitemap(m):
    src = open(os.path.join(REPO, 'sitemap.xml'), encoding='utf-8').read()
    existing = re.findall(r'[ \t]*<url>.*?</url>', src, re.S)
    entries = []

    def alts(kind, slug=None):
        s = ['    <xhtml:link rel="alternate" hreflang="' + T[lg]['hreflang'] + '" href="' + live_url(lg, kind, slug) + '" />' for lg in LANGS]
        s.append('    <xhtml:link rel="alternate" hreflang="x-default" href="' + live_url('en', kind, slug) + '" />')
        return '\n'.join(s)

    groups = [('words', None), ('eras', None)]
    groups += [('words', m.wslug[k]) for k in m.words]
    groups += [('eras', m.eslug[e]) for e in ERA_ORDER]
    for kind, slug in groups:
        for lg in LANGS:
            entries.append('  <url>\n    <loc>' + live_url(lg, kind, slug) + '</loc>\n' + alts(kind, slug) + '\n  </url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<!-- STAGING PREVIEW of the future sitemap: the 6 live URLs plus 570 static study pages. Not published. -->\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + '\n'.join([e if e.startswith('  ') else '  ' + e.strip() for e in existing] + entries) + '\n</urlset>\n')
    return xml, len(existing), len(entries)


# ---------------------------------------------------------------- main
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def main():
    args = sys.argv[1:]
    if '--snippets-review' in args:
        if '--live' in args:
            raise SystemExit('--snippets-review is a staging-only build')
        import search_snippets
        search_snippets.write_review()
        return
    staging = '--live' not in args
    source_root = REPO if '--source=live' in args else os.path.join(REPO, 'preview')
    ctx = Ctx(staging)
    m = Model(source_root)
    manifest = []

    def out(parts, text):
        p = os.path.join(ctx.out_root, *parts)
        write(p, text)
        manifest.append(os.path.relpath(p, REPO))

    for lg in LANGS:
        out(page_parts(lg, 'words'), build_words_index(ctx, m, lg))
        out(page_parts(lg, 'eras'), build_eras_index(ctx, m, lg))
        for eid, wid in m.words:
            out(page_parts(lg, 'words', m.wslug[(eid, wid)]), build_word(ctx, m, lg, eid, wid))
        for eid in ERA_ORDER:
            out(page_parts(lg, 'eras', m.eslug[eid]), build_era(ctx, m, lg, eid))
    xml, n_exist, n_new = sitemap(m)
    sm = os.path.join(REPO, 'preview', 'sitemap-seo-preview.xml')
    write(sm, xml)
    write(os.path.join(REPO, 'preview', 'seo-pages-manifest.json'),
          json.dumps({'words': {e + '/' + w: m.wslug[(e, w)] for e, w in m.words}, 'eras': m.eslug, 'pages': manifest}, ensure_ascii=False, indent=1))
    print('Wrote %d pages to %s (%d word studies x %d languages, %d eras x %d languages, plus index pages)' % (
        len(manifest), os.path.relpath(ctx.out_root, REPO) or '.', len(m.words), len(LANGS), len(ERA_ORDER), len(LANGS)))
    print('Sitemap preview: %s with %d existing + %d new = %d URLs' % (os.path.relpath(sm, REPO), n_exist, n_new, n_exist + n_new))
    if staging and all(os.path.exists(os.path.join(REPO, 'preview', *p)) for p in
                       [['es', 'index.html'], ['pt', 'index.html'], ['fr', 'index.html'],
                        ['fr', 'start', 'index.html'], ['fr', 'creator', 'index.html']]):
        import search_snippets
        # The review page always reads the staging study pages, independent of --source.
        search_snippets.write_review()


if __name__ == '__main__':
    main()
