# Naming cleanup (2026-12-15, John [t403u], [pt404u] and the Tab 2 name he chose). STAGING ONLY until NAMING_CLEANUP_LIVE = True in tools/build_preview.py.
# Applied by tools/build_preview.py after the site-wide search. apply(s) takes the finished page; apply_llms(outdir) updates the generated llms files next to it.
#   1. Tab 3 is "Seminar Tutor" everywhere: the Tab 3 heading "Full-Canon Interactive Seminar Lab" becomes "Seminar Tutor" (eyebrow "Full-Canon · All Nine Phases"),
#      and Tab 4's "On-Demand Seminar Tutor" becomes "Seminar Tutor". The "Ask the Study Guide AI" button stays; it sits inside Tab 3.
#   2. Tab 5 sub-tab "Weights & Measures" becomes "Weights, Measures & Money" (matches its section heading).
#   3. Tab 5 gets a "Word Studies" sub-tab right after Glossary: an index of all 109 Key Word Studies (tools/naming_cleanup.js + .css), and Tab 4's
#      References & Tools list gets a "Word Studies →" link next to Glossary. The site search gets a "Word Studies" result for the index.
#   4. Tab 2 "2. Red Threads" becomes "2. Themes Across Scripture" (tab button, page heading, Tab 4 card and button, era-card buttons, quick-ask pill,
#      Study Guide AI / site search labels, llms.txt). Prose may still call the five threads "red threads". Ids and anchors are unchanged.
import os
TOOLS = os.path.dirname(os.path.abspath(__file__))

def _rep(s, old, new, count=1):
    n = s.count(old)
    assert n == count, ('naming cleanup: expected %d of %r, found %d' % (count, old[:90], n))
    return s.replace(old, new)

PANEL = '''<div id="wordStudiesCard" hidden class="ref-sec rounded-2xl border border-stone-200 bg-white p-5 shadow-sm" tabindex="-1" role="tabpanel" aria-labelledby="fnTab-wordStudiesCard">
<p class="text-xs font-semibold uppercase tracking-wider text-teal-800">Reference · Key Word Studies</p>
<h3 id="wordStudiesH" class="font-serif-display mt-1 text-xl font-semibold text-stone-900">Word Studies <span class="nc-ws-count" id="ncWsCount"></span></h3>
<p class="mt-1 max-w-3xl text-sm text-stone-600">All the Key Word Studies from 3. Seminar Tutor, grouped by era, including the Bridge between the testaments. Each shows its Hebrew, Aramaic or Greek form and how the NLT renders it. Tap a word to open its full word study card in its era.</p>
<div id="ncWsIndex"></div>
<p class="mt-4 flex flex-wrap items-center gap-2 text-xs text-stone-600">See also: <button type="button" class="ref-xref" data-ref-jump="glossaryCard">Glossary →</button><button type="button" class="ref-xref" data-goto-tab="seminar">3. Seminar Tutor →</button></p>
</div>
'''

def apply(s):
    assert 'NAMING CLEANUP' not in s, 'naming cleanup already present'
    # ---- 1. Seminar Tutor
    s = _rep(s, '<p class="text-xs font-semibold uppercase tracking-wider text-amber-700">On-Demand Seminar Tutor</p>\n            <h2 class="font-serif-display mt-1 text-2xl font-semibold text-stone-900">Full-Canon Interactive Seminar Lab</h2>',
                '<p class="text-xs font-semibold uppercase tracking-wider text-amber-700">Full-Canon · All Nine Phases</p>\n            <h2 class="font-serif-display mt-1 text-2xl font-semibold text-stone-900">Seminar Tutor</h2>')
    s = _rep(s, '<h3 class="font-serif-display mt-2 text-xl font-semibold text-stone-900">On-Demand Seminar Tutor</h3>',
                '<h3 class="font-serif-display mt-2 text-xl font-semibold text-stone-900">Seminar Tutor</h3>')
    # ---- 2. Weights, Measures & Money
    s = _rep(s, 'data-ref-jump="refMeasures">Weights &amp; Measures</button>', 'data-ref-jump="refMeasures">Weights, Measures &amp; Money</button>')
    s = _rep(s, "' : 'Reference: Weights & Measures'", "' : 'Reference: Weights, Measures & Money'")
    # ---- 4. Tab 2: Themes Across Scripture
    s = _rep(s, 'class="main-tab whitespace-nowrap border-b-2 px-3 py-2.5 text-sm font-medium transition sm:px-4">\n          2. Red Threads\n        </button>',
                'class="main-tab whitespace-nowrap border-b-2 px-3 py-2.5 text-sm font-medium transition sm:px-4">\n          2. Themes Across Scripture\n        </button>')
    s = _rep(s, '>Trace the Unifying "Red Threads" From Genesis to Revelation</h2>', '>Trace the Themes Across Scripture, From Genesis to Revelation</h2>')
    s = _rep(s, '<h3 class="font-serif-display mt-2 text-xl font-semibold text-stone-900">Red Threads Explorer</h3>',
                '<h3 class="font-serif-display mt-2 text-xl font-semibold text-stone-900">Themes Across Scripture</h3>')
    s = _rep(s, '\n            Explore Red Threads →\n', '\n            Explore the Themes →\n')
    s = _rep(s, '\n                  Trace Red Threads\n', '\n                  Trace the Themes\n')
    s = _rep(s, 'data-q="Red Thread">Red Threads</button>', 'data-q="Red Thread">Themes Across Scripture</button>')
    s = _rep(s, 'Use <strong>2. Red Threads</strong>', 'Use <strong>2. Themes Across Scripture</strong>')
    s = _rep(s, "kind: 'Red Thread', w: 1.1", "kind: 'Themes Across Scripture', w: 1.1")
    s = _rep(s, "where: 'Red Thread · 2. Red Threads'", "where: 'Themes Across Scripture · 2. Themes Across Scripture'")
    s = _rep(s, 'Seminar Tutor, Go Deeper, Red Threads, and References &amp; Tools', 'Seminar Tutor, Go Deeper, Themes Across Scripture, and References &amp; Tools')
    # ---- 3. Word Studies sub-tab and index
    s = _rep(s, 'id="fnTab-glossaryCard" aria-controls="glossaryCard" aria-selected="false" tabindex="-1" data-ref-jump="glossaryCard">Glossary</button>',
                'id="fnTab-glossaryCard" aria-controls="glossaryCard" aria-selected="false" tabindex="-1" data-ref-jump="glossaryCard">Glossary</button><button type="button" role="tab" class="ref-pill fn-subtab" id="fnTab-wordStudiesCard" aria-controls="wordStudiesCard" aria-selected="false" tabindex="-1" data-ref-jump="wordStudiesCard">Word Studies</button>')
    s = _rep(s, '<div id="refKings" hidden', PANEL + '<div id="refKings" hidden')
    s = _rep(s, "const FN_T5 = ['scriptureSearchCard', 'glossaryCard', 'mapsCard', 'refKings', 'refMeasures'];",
                "const FN_T5 = ['scriptureSearchCard', 'glossaryCard', 'wordStudiesCard', 'mapsCard', 'refKings', 'refMeasures'];")
    s = _rep(s, "glossary: 'glossaryCard', maps: 'mapsCard',", "glossary: 'glossaryCard', 'word-studies': 'wordStudiesCard', maps: 'mapsCard',")
    # Tab 4 References & Tools list: Word Studies link next to Glossary
    s = _rep(s, 'data-ref-jump="glossaryCard">Glossary →</button></div>',
                'data-ref-jump="glossaryCard">Glossary →</button><button type="button" class="ref-xref" data-ref-jump="wordStudiesCard">Word Studies →</button></div>')
    # site search: expose the word-card jump, index the Word Studies section, mention it in the intro
    s = _rep(s, 'window.ttsSiteSearch = { search:', 'window.ttsSiteSearch = { goWord: (eid, wid) => ssGo({ nav: { kind: \'word\', eid, wid } }), search:')
    s = _rep(s, "        if (typeof GLOSSARY !== 'undefined') GLOSSARY.forEach(",
                "        if (document.getElementById('wordStudiesCard')) ssDoc(L, { type: 'refsec', where: 'Word Studies · 5. References & Tools', title: 'Word Studies', alias: 'Key Word Studies word study index Hebrew Greek Aramaic words',\n          text: 'All 109 Key Word Studies from 3. Seminar Tutor, grouped by era, including the Bridge, with each word’s Hebrew, Aramaic or Greek form and its NLT rendering.', nav: { kind: 'ref', sec: 'wordStudiesCard' } });\n        if (typeof GLOSSARY !== 'undefined') GLOSSARY.forEach(")
    s = _rep(s, 'References &amp; Tools (Glossary, Maps &amp; Places,', 'References &amp; Tools (Glossary, Word Studies, Maps &amp; Places,')
    # CSS and JS
    css = open(os.path.join(TOOLS, 'naming_cleanup.css'), encoding='utf-8').read()
    js = open(os.path.join(TOOLS, 'naming_cleanup.js'), encoding='utf-8').read()
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1
    s = s.replace(anchor, css + anchor)
    end = '  </' + 'script>\n</body>'
    assert s.count(end) == 1
    s = s.replace(end, js + end)
    for bad in ('Seminar Lab', 'On-Demand Seminar', 'Weights &amp; Measures<', '2. Red Threads'):
        assert bad not in s, ('naming cleanup: leftover ' + bad)
    return s

LLMS = [('five “Red Threads” that trace themes through every era', 'five “Red Threads” (the Themes Across Scripture tab) that trace themes through every era')]

def apply_llms(outdir):
    for name in ('llms.txt', 'llms-full.txt'):
        p = os.path.join(outdir, name)
        if not os.path.exists(p): continue
        t = open(p, encoding='utf-8').read(); t0 = t
        for old, new in LLMS:
            t = t.replace(old, new)
        if t != t0:
            open(p, 'w', encoding='utf-8', newline='\n').write(t); print('naming cleanup: updated', p)
