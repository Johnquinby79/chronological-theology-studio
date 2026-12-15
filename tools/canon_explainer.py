# Start Here hero: short "What's a canon?" explainer before the canon picker (2026-12-15, John [pt411u]
# "Under the, Read the Bible in the order it happened title, I see a gap. There needs to be a quick explain on what the canon is and why its important
# before the vistor selects it."). Staging only until CANON_EXPLAINER_LIVE = True in tools/build_preview.py (TTS_NO_CANON_EXPLAINER=1 builds staging without it).
# The gap is the canon picker's own top margin (mt-4: 16 px on desktop, cut to 9.6 px on phones by the funnel styles); no hidden element sits there.
# The text follows the picker's options (Protestant, Catholic, Eastern Orthodox, Ethiopian Orthodox, Show everything) and the "About canon settings"
# mini-drawer (progress kept when switching; a display choice), without repeating that text word for word.
TEXT = ("What\u2019s a canon? It\u2019s the list of books a church tradition accepts as Scripture. Protestant Bibles have 66 books, while Catholic, "
        "Eastern Orthodox and Ethiopian Orthodox Bibles include additional books. Your choice sets which of these readings appear in your plan, "
        "and you can change it anytime without losing your progress.")

CSS = '''    /* Start Here canon explainer (tools/canon_explainer.py) */
    #fnHero .ce-canon { margin: 0.75rem 0 0; max-width: 40rem; font-size: 0.85rem; line-height: 1.5; color: #44403c; }
    #fnHero .ce-canon strong { font-weight: 600; color: #1c1917; }
    #fnHero #canonPickStartWrap.ce-after { margin-top: 0.75rem; }
    @media (max-width: 639px) { #fnHero .ce-canon { margin-top: 0.6rem; font-size: 0.85rem; } #fnHero #canonPickStartWrap.ce-after { margin-top: 0.6rem; } }
'''

# 2026-12-15, John approved [pt413u] ("yes, lets make that verbiage change"): in the "About canon settings" text, the sentence
# "2 Enoch and 3 Enoch are not in any church’s canon, so they appear only under Show everything." is kept and followed by a new sentence.
# The same text appears in the picker's note (tools/canon_ui.js, moved into the drawer at runtime), in the no-JS summary, in the inlined script and in
# llms-full.txt, so every copy on the page is changed here, and apply_llms() changes the staging llms-full.txt.
ABOUT_OLD = "2 Enoch and 3 Enoch are not in any church’s canon, so they appear only under Show everything."
ABOUT_NEW = ABOUT_OLD + " 3 Enoch has an overview card there, but its text isn’t built in."

# 2026-12-15, John [pt414u] ("Drop this sentence, ..."): the sentence "The setting is a display choice and makes no judgment about any tradition."
# is removed from the same About canon settings copies (drawer, no-JS summary, llms-full.txt). It is the last sentence of that paragraph,
# so the preceding space goes with it and the paragraph ends cleanly after "...its text isn’t built in."
DROP = " The setting is a display choice and makes no judgment about any tradition."

def apply(s):
    assert 'ce-canon' not in s
    n = s.count(ABOUT_OLD)
    assert n >= 1 and ABOUT_NEW not in s, n
    s = s.replace(ABOUT_OLD, ABOUT_NEW)
    assert s.count(DROP) >= 1
    s = s.replace(DROP, '')
    pk = '<div id="canonPickStartWrap" class="canon-pick mt-4"></div>'
    assert s.count(pk) == 1
    html = ('<p class="ce-canon" id="canonExplainer"><strong>What\u2019s a canon?</strong>' + TEXT[len("What\u2019s a canon?"):] + '</p>\n        ')
    s = s.replace(pk, html + '<div id="canonPickStartWrap" class="canon-pick mt-4 ce-after"></div>', 1)
    a = '  </style>\n  <script>function ttsMotion()'
    assert s.count(a) == 1
    s = s.replace(a, CSS + a, 1)
    return s

def apply_llms(outdir):
    import os
    p = os.path.join(outdir, 'llms-full.txt')
    if not os.path.exists(p):
        return
    t = open(p, encoding='utf-8').read()
    t2 = t
    if ABOUT_OLD in t2 and ABOUT_NEW not in t2:
        t2 = t2.replace(ABOUT_OLD, ABOUT_NEW)
    t2 = t2.replace(DROP, '')
    if t2 != t:
        open(p, 'w', encoding='utf-8').write(t2)
