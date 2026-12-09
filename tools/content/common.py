# Shared source URLs and helpers for Go Deeper era content files (eras 2-8 and the Bridge).
# Item format (same as tools/content_era1.py): (type, text, [refs], extra)
#   type: says | implies | silent | trad | bg | tn | q
#   extra keys used by the page: tradition, src{label,url}, tag, compare, lex
#   extra keys used only by verification: ex (verbatim source excerpt, matched by script), v (first-pass verdict + fix),
#   alt_rx / witnesses / kind (translation-note checks), qnote (question premise check)
def CCC(page): return f'https://www.vatican.va/archive/ENG0015/__P{page}.HTM'
WCF = 'https://www.opc.org/wcf.html'
ART39 = 'https://www.churchofengland.org/liturgy/book-of-common-prayer/articles-religion'
OCA = 'https://www.oca.org/orthodoxy/the-orthodox-faith/doctrine-scripture/'
BOC = 'https://bookofconcord.org/'
def SEF(ref): return 'https://www.sefaria.org/' + ref
def trad(name, label, url, ex, **kw):
    d = {'tradition': name, 'src': {'label': label, 'url': url}, 'ex': ex}; d.update(kw); return d
def bg(label, url, ex, **kw):
    d = {'src': {'label': label, 'url': url}, 'ex': ex}; d.update(kw); return d
def tn(compare, lex, alt_rx, kind='translation', **kw):
    d = {'compare': compare, 'lex': lex, 'alt_rx': alt_rx, 'kind': kind}; d.update(kw); return d
OT_WITNESSES = ('Berean Standard Bible (public domain, bereanbible.com) and World English Bible (public domain, ebible.org). '
  'Formal witnesses for translation notes: KJV, ASV, YLT (public domain, ebible.org) and BSB. Hebrew: Westminster Leningrad Codex words with Strong’s numbers, '
  'aligned to English verse numbers via the Berean interlinear tables (bereanbible.com, public domain). Lexicon: Strong’s Hebrew dictionary (1894; JSON by Open Scriptures, CC-BY-SA). '
  'NLT: only the specific verses named in translation notes were fetched, one verse per request, from Bible Gateway for comparison; NLT text is not stored in this repository.')
NT_WITNESSES = OT_WITNESSES.replace('Hebrew: Westminster Leningrad Codex words', 'Greek: Nestle-base Greek New Testament words').replace('Strong’s Hebrew dictionary', 'Strong’s Greek and Hebrew dictionaries')
