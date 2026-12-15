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

def apply(s):
    assert 'ce-canon' not in s
    pk = '<div id="canonPickStartWrap" class="canon-pick mt-4"></div>'
    assert s.count(pk) == 1
    html = ('<p class="ce-canon" id="canonExplainer"><strong>What\u2019s a canon?</strong>' + TEXT[len("What\u2019s a canon?"):] + '</p>\n        ')
    s = s.replace(pk, html + '<div id="canonPickStartWrap" class="canon-pick mt-4 ce-after"></div>', 1)
    a = '  </style>\n  <script>function ttsMotion()'
    assert s.count(a) == 1
    s = s.replace(a, CSS + a, 1)
    return s
