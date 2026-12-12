# WCAG 2.1 AA accessibility fixes (2026-12-12, John [pt194u]), from the audit of 2026-12-12 (26 findings: 10 Serious, 11 Moderate, 5 Minor).
# apply(s) patches the fully built page string. Called from tools/build_preview.py, gated by A11Y_FIXES_LIVE (staging only while False).
# Every replacement asserts its exact count, so a change in the page source fails the build instead of silently skipping a fix.
# Scripture text, Bible Gateway (NLT / NRSVUE) links and wording are not changed.
import re

def apply(s):
    def rep(old, new, count=1):
        nonlocal s
        n = s.count(old)
        assert n == count, ('a11y_fixes', old[:90], n)
        s = s.replace(old, new)

    # ================= SERIOUS =================
    # S1 / S3: status buttons "Reading now" (white on amber-500, 2.15:1) and "Done" (white on emerald-600, 3.77:1)
    rep("const onStyle = st === 'completed' ? 'border-emerald-600 bg-emerald-600 text-white'\n            : st === 'reading' ? 'border-amber-500 bg-amber-500 text-white'",
        "const onStyle = st === 'completed' ? 'border-emerald-600 bg-emerald-600 text-white a11y-st-done'\n            : st === 'reading' ? 'border-amber-500 bg-amber-500 text-white a11y-st-reading'")
    # S2: ACTIVE era badge (white on amber-600, 3.19:1)
    rep('<span class="rounded-full bg-amber-600 px-1.5 py-0.5 text-xs font-semibold text-white">ACTIVE</span>',
        '<span class="a11y-active rounded-full bg-amber-600 px-1.5 py-0.5 text-xs font-semibold text-white">ACTIVE</span>')
    # S6: label in name (visible text first / contiguous)
    rep('aria-haspopup="dialog" aria-label="Read ${readerEsc(b.ref)} here">', 'aria-haspopup="dialog" aria-label="Read here: ${readerEsc(b.ref)}">')
    rep('''aria-label="Next passage: ${readerEsc(nx.label)}"><span class="rdr-next-t">Next: ${readerEsc(nx.label)} →</span>''',
        '''><span class="rdr-next-t">Next: ${readerEsc(nx.label)} <span aria-hidden="true">→</span></span>''')
    rep('aria-label="Smaller text">A−</button>', 'aria-label="A− smaller text">A−</button>')
    rep('aria-label="Larger text">A+</button>', 'aria-label="A+ larger text">A+</button>')
    rep('<span class="era-nav-kicker">Previous era</span><span', '<span class="era-nav-kicker">Previous era</span> <span')
    rep('<span class="era-nav-kicker">Next era</span><span', '<span class="era-nav-kicker">Next era</span> <span')
    rep('''class="tts-au-speed" aria-label="Playback speed">' + auSpeedLabel(auPrefs().speed) + '</button>''',
        '''class="tts-au-speed" aria-label="' + auSpeedLabel(auPrefs().speed) + ' playback speed">' + auSpeedLabel(auPrefs().speed) + '</button>''')
    rep('''class="tts-au-speed" data-bsb-act="speed" aria-label="Playback speed">' + auSpeedLabel(auPrefs().speed) + '</button>''',
        '''class="tts-au-speed" data-bsb-act="speed" aria-label="' + auSpeedLabel(auPrefs().speed) + ' playback speed">' + auSpeedLabel(auPrefs().speed) + '</button>''')
    rep('''class="tts-au-speed" aria-label="Playback speed"></button>''', '''class="tts-au-speed" aria-label="1× playback speed"></button>''')
    rep("const sp = root.querySelector('.tts-au-speed'); if (sp) sp.textContent = auSpeedLabel(p.speed);",
        "const sp = root.querySelector('.tts-au-speed'); if (sp) { sp.textContent = auSpeedLabel(p.speed); sp.setAttribute('aria-label', auSpeedLabel(p.speed) + ' playback speed'); }")
    rep("box.querySelector('.tts-au-speed').textContent = auSpeedLabel(auPrefs().speed);",
        "{ const sp2 = box.querySelector('.tts-au-speed'); sp2.textContent = auSpeedLabel(auPrefs().speed); sp2.setAttribute('aria-label', auSpeedLabel(auPrefs().speed) + ' playback speed'); }")
    # S7: selected state exposed on era cards, Red Thread pills, seminar pills, tradition tabs
    rep('<button type="button" data-era-id="${era.id}" class="era-card', '<button type="button" data-era-id="${era.id}" aria-pressed="${isSelected ? \'true\' : \'false\'}" class="era-card')
    rep('<button type="button" data-thread-id="${t.id}" class="thread-pill', '<button type="button" data-thread-id="${t.id}" aria-pressed="${active ? \'true\' : \'false\'}" class="thread-pill')
    rep('<button type="button" data-sem-id="${m.id}" class="sem-pill', '<button type="button" data-sem-id="${m.id}" aria-pressed="${active ? \'true\' : \'false\'}" class="sem-pill')
    rep('<button type="button" data-trad-idx="${idx}" class="trad-tab', '<button type="button" data-trad-idx="${idx}" aria-pressed="${idx === tradIdx ? \'true\' : \'false\'}" class="trad-tab')
    # S8: reader passage text reachable by keyboard
    rep('<div class="rdr-body" tabindex="-1">', '<div class="rdr-body" tabindex="0" role="region" aria-label="Passage text">')
    # S9: horizontally scrolling tables reachable by keyboard
    rep('<h3 class="font-serif-display text-xl font-semibold text-stone-900">Pacing Guide</h3>\n        <p id="pacingSummary" class="mt-1 text-sm text-stone-600"></p>\n        <div class="mt-3 overflow-x-auto">',
        '<h3 id="pacingGuideH" class="font-serif-display text-xl font-semibold text-stone-900">Pacing Guide</h3>\n        <p id="pacingSummary" class="mt-1 text-sm text-stone-600"></p>\n        <div class="mt-3 overflow-x-auto a11y-scroll" tabindex="0" role="region" aria-labelledby="pacingGuideH">')
    rep('''            <div class="mt-3 overflow-x-auto">
              <table class="w-full min-w-[560px] text-left text-xs text-stone-700">
                <caption class="sr-only">Gospel harmony''', '''            <div class="mt-3 overflow-x-auto a11y-scroll" tabindex="0" role="region" aria-label="Gospel harmony table">
              <table class="w-full min-w-[560px] text-left text-xs text-stone-700">
                <caption class="sr-only">Gospel harmony''')
    # S10: word-study card list held <div> groups; the outer wrapper becomes a div (the inner lists stay <ul><li>)
    rep('<ul class="gd-list">${items}</ul>', '<div class="gd-list">${items}</div>')

    # ================= MODERATE =================
    # M1: muted text on tinted era cards; M2: no-data dash; M5: aria-label on generic spans/divs
    rep('<p class="mt-0.5 text-xs text-stone-500">${era.dates}</p>', '<p class="mt-0.5 text-xs text-stone-600">${era.dates}</p>')
    rep('pt-2 text-xs text-stone-500">\n              <span>${completedCount}', 'pt-2 text-xs text-stone-600">\n              <span>${completedCount}')
    rep('''<span class="text-stone-400" aria-label="not recorded">—</span>''', '''<span class="text-stone-500" aria-hidden="true">—</span><span class="sr-only">not recorded</span>''')
    rep('<div class="gd-legend" aria-label="Statement types">', '<div class="gd-legend" role="group" aria-label="Statement types">')
    rep('<div class="sai-chips" aria-label="Example questions">', '<div class="sai-chips" role="group" aria-label="Example questions">')
    # M6 / M8: toast announced; tab bar inside a navigation landmark
    rep('<div id="toast" class=', '<div id="toast" role="status" aria-live="polite" aria-atomic="true" class=')
    rep('<nav class="flex flex-wrap gap-x-1 pb-0" role="tablist" aria-label="Primary Views">', '<nav aria-label="Primary"><div class="flex flex-wrap gap-x-1 pb-0" role="tablist" aria-label="Primary Views">')
    rep('      </nav>\n\n    </div>\n  </div>\n\n  <!-- Main Workspace -->', '      </div></nav>\n\n    </div>\n  </div>\n\n  <!-- Main Workspace -->')
    # M7: reflow at 320 px with the Import panel open
    rep('<textarea id="importText" rows="3" class="mt-1 w-full', '<textarea id="importText" rows="3" class="a11y-fit mt-1 w-full')
    rep('<input id="importFile" type="file" accept=".json,application/json,text/plain" class="text-xs" />', '<input id="importFile" type="file" accept=".json,application/json,text/plain" class="a11y-fit text-xs" />')
    # M9: no second banner/contentinfo inside the reader dialog
    rep('<header class="rdr-head">', '<div class="rdr-head">')
    rep('            <div class="rdr-audio" hidden></div>\n          </header>', '            <div class="rdr-audio" hidden></div>\n          </div>')
    rep('<footer class="rdr-foot">', '<div class="rdr-foot">')
    rep('            <p class="rdr-live sr-only" role="status" aria-live="polite"></p>\n          </footer>', '            <p class="rdr-live sr-only" role="status" aria-live="polite"></p>\n          </div>')
    # M10: "Think it through" parts are plain groups, not repeated region landmarks
    rep('<section class="ti-part" aria-labelledby="ti-h-${idx}-${p.key}">', '<div class="ti-part" role="group" aria-labelledby="ti-h-${idx}-${p.key}">')
    rep('<ul class="gd-list">${items.map((it) => gdItemHtml(it, lbl)).join(\'\')}</ul>\n          </section>', '<ul class="gd-list">${items.map((it) => gdItemHtml(it, lbl)).join(\'\')}</ul>\n          </div>')
    # M11: audio seek sliders speak time, not raw numbers
    rep("const s = root.querySelector('.tts-au-seek'); if (s && document.activeElement !== s) s.value = dur ? Math.round(pos / dur * 1000) : 0;",
        "const s = root.querySelector('.tts-au-seek'); if (s && document.activeElement !== s) s.value = dur ? Math.round(pos / dur * 1000) : 0;\n      if (s) s.setAttribute('aria-valuetext', auFmt(pos) + ' of ' + (dur ? auFmt(dur) : 'unknown length'));")
    rep("const s = box.querySelector('.tts-au-seek'); if (document.activeElement !== s) s.value = d ? Math.round(a.currentTime / d * 1000) : 0;",
        "const s = box.querySelector('.tts-au-seek'); if (document.activeElement !== s) s.value = d ? Math.round(a.currentTime / d * 1000) : 0; s.setAttribute('aria-valuetext', auFmt(a.currentTime) + ' of ' + (d ? auFmt(d) : 'unknown length'));")

    # ================= MINOR =================
    # Staging banner (staging build only): a labelled complementary landmark instead of loose content
    if '<div class="gd-preview-banner" role="note">' in s:
        a = s.index('<div class="gd-preview-banner" role="note">'); b = s.index('</div>', a)
        s = s[:a] + '<aside class="gd-preview-banner" aria-label="Staging notice">' + s[a + len('<div class="gd-preview-banner" role="note">'):b] + '</aside>' + s[b + len('</div>'):]
    # m1: skip link to <main id="mainContent">
    rep('  <main class="mx-auto max-w-6xl px-4 py-6 sm:px-6">', '  <main id="mainContent" tabindex="-1" class="mx-auto max-w-6xl px-4 py-6 sm:px-6">')
    s = re.sub(r'(<body[^>]*>)', r'\1\n  <a href="#mainContent" class="a11y-skip">Skip to main content</a>', s, count=1)
    # m2: progress bar fill
    rep('<div id="progressBarFill" class="h-full rounded-full bg-amber-600', '<div id="progressBarFill" class="a11y-prog h-full rounded-full bg-amber-600')
    # m4: smooth scrolls honour prefers-reduced-motion
    n = s.count("behavior: 'smooth'")
    assert n == 6, ('smooth scroll count', n)
    s = s.replace("behavior: 'smooth'", "behavior: ttsMotion()")
    # m5: new-tab links say so (visually hidden text) where the link has no aria-label and does not already say it
    def _nt(m):
        tag, body = m.group(1), m.group(2)
        if 'aria-label' in tag or 'new tab' in body or '<a ' in body or len(body) > 300 or '\n' in body:
            return m.group(0)
        return tag + body + '<span class="sr-only"> (opens in a new tab)</span></a>'
    s = re.sub(r'(<a\b[^>]*?target="_blank"[^>]*>)(.*?)</a>', _nt, s)

    css = '''    /* ===== Accessibility fixes (tools/a11y_fixes.py) ===== */
    .a11y-st-reading { color: #1c1917 !important; }
    .a11y-st-done { background-color: #047857 !important; border-color: #047857 !important; }
    .a11y-active { background-color: #b45309 !important; }
    /* S5: dark focus ring on light surfaces; orange on the dark header, tab bar and dark panels */
    button:focus-visible, a:focus-visible, select:focus-visible, textarea:focus-visible, input:focus-visible, [tabindex]:focus-visible { outline: 3px solid #1c1917 !important; outline-offset: 2px; }
    .tts-brand :focus-visible, .tts-tabbar :focus-visible, .bg-stone-900 :focus-visible, .bg-stone-800 :focus-visible, .tts-au-mini :focus-visible, .tts-au-bar :focus-visible, .rdr-au-bar :focus-visible, .sai-key-row :focus-visible, .lp-textarea:focus-visible, .gd-preview-banner :focus-visible { outline-color: #F7931A !important; }
    .rdr-body:focus-visible, .a11y-scroll:focus-visible { outline: 3px solid #1c1917; outline-offset: -3px; }
    #mainContent:focus { outline: none; }
    /* S4: placeholders */
    #importText::placeholder, .sai-q::placeholder { color: #57534e; opacity: 1; }
    /* M3: header report link hover */
    .tts-brand .gd-header-report:hover { color: #FFB454 !important; }
    /* M4: form control borders */
    #importText, .gd-controls select, .sai-q { border-color: #78716c !important; }
    #promptEraSelect, #promptBlockSelect, #promptModeSelect, .lp-textarea, .sai-key-row input, .rdr-au-nar { border-color: #a8a29e !important; }
    /* M7: reflow */
    .a11y-fit { max-width: 100%; min-width: 0; box-sizing: border-box; }
    #importBox, #importBox * { min-width: 0; }
    #importFile { width: 100%; }
    .tts-tabbar [role="tablist"] { justify-content: center; }
    /* M11 / m3: bigger hit areas without changing the look */
    .tts-au-seek { box-sizing: content-box; padding: 9px 0; background-clip: content-box; margin-top: 0; margin-bottom: 0; }
    .rdr-title-btn, a.rdr-ext, a.gd-report, a.gd-header-report { display: inline-block; min-height: 24px; line-height: 24px; }
    /* m1: skip link */
    .a11y-skip { position: absolute; left: 0.75rem; top: -4rem; z-index: 100; padding: 0.6rem 1rem; border-radius: 0.5rem; background: #1c1917; color: #fff; font-weight: 600; font-size: 0.9rem; text-decoration: none; }
    .a11y-skip:focus { top: 0.75rem; }
    /* M1 follow-up: muted 'Or read on ...' links stay >= 4.5:1 on tinted (Reading now / Done) cards */
    a.rdr-ext { color: #57534e; }
    /* m2: progress fill */
    .a11y-prog { background-color: #b45309 !important; }
    /* m4: reduced motion */
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
    }
'''
    i = s.rindex('  </style>\n</head>')
    s = s[:i] + css + s[i:]
    rep('</head>', '  <script>function ttsMotion() { return window.matchMedia && window.matchMedia(\'(prefers-reduced-motion: reduce)\').matches ? \'auto\' : \'smooth\'; }</script>\n</head>')
    return s
