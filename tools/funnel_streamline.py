# Study-funnel streamlining (2026-12-12/13, John [t235u]-[t237u], "Yes" to recommendations #1-#4). STAGING ONLY until FUNNEL_STREAMLINE_LIVE = True in tools/build_preview.py.
# Applied by tools/build_preview.py after every other step: apply(s) takes the finished page and returns the streamlined page. Every existing id, data hook,
# event handler and localStorage key is kept; the CSS is tools/funnel_streamline.css and the behaviour is tools/funnel_streamline.js (appended to the page script).
#   1. Tab 1 top: compact Progress Bar card (Sync progress pill + one "Backup / Reset" menu) and a one-line Scripture search bar.
#   2. Tab 1: "Up Next" card (Read here / Jump to block) driven by the reader's saved progress and canon.
#   3. Start Here: a hero launchpad (title, audio, canon picker, one dynamic CTA, quiet Sync link) with the rest tucked into closed <details> drawers.
#   4. Tab 5 (References & Tools): the five jump pills become an ARIA tablist; one tool panel is shown at a time; Study Guide AI moves to a drawer at the bottom.
# Tab 4 (How to Use) stays Tab 4; the header is not touched.
import os
TOOLS = os.path.dirname(os.path.abspath(__file__))
def _src(name): return open(os.path.join(TOOLS, name), encoding='utf-8').read()

def _between(text, start, end, label):
    a = text.index(start); b = text.index(end, a + len(start))
    assert text.count(start) == 1, (label, 'start', text.count(start))
    return text[a:b]

def _tab1(s):
    a = s.index('      <!-- Progress Summary Banner -->')
    b = s.index('      <!-- Horizontal Era Timeline Rail -->')
    old = s[a:b]
    head = _between(old, '          <p class="text-xs font-semibold uppercase tracking-wider text-amber-700">Pace-Free Chronological Study</p>', '        </div>\n        <div class="md:col-span-5">', 'tab1 head')
    boxes = _between(old, '            <div id="resetConfirm"', '            <div id="storageNotice"', 'tab1 boxes')  # resetConfirm, exportCodeBox, importBox (unchanged)
    hint = _between(old, '        <p class="scr-bar-hint">', '      </div>\n\n      <!-- Horizontal', 'tab1 hint') if False else None
    h0 = old.index('        <p class="scr-bar-hint">'); h1 = old.index('</p>', h0) + 4
    hint = old[h0:h1].replace('<p class="scr-bar-hint">', '<p class="scr-bar-hint sr-only">', 1)
    assert 'id="scrBarCanon"' in hint
    sync = _between(old, '              <button id="ctsSyncBtn2"', '              <button id="resetProgressBtn"', 'tab1 sync')
    item = 'class="fn-menu-item"'
    new = ('      <!-- Progress Summary Banner: compact Progress Bar card (tools/funnel_streamline.py) -->\n'
           '      <div class="fn-top" id="fnTop">\n'
           '        <div class="fn-top-head">\n' + head.replace('\n          ', '\n          ').rstrip() + '\n        </div>\n'
           '        <div class="fn-progress" id="fnProgress">\n'
           '          <div class="fn-prog-row">\n'
           '            <span id="progressLabel">Tracked Reading Blocks Done</span>\n'
           '            <span id="progressStatsText" class="fn-prog-stats">0 / 0 (0%)</span>\n'
           '          </div>\n'
           '          <div id="progressBarTrack" class="fn-prog-track" role="progressbar" aria-labelledby="progressLabel" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">\n'
           '            <div id="progressBarFill" class="a11y-prog fn-prog-fill" style="width: 0%"></div>\n'
           '          </div>\n'
           '          <p class="fn-tip">Use the status buttons on each reading block: Not started · Reading now · Done.</p>\n'
           '          <div class="fn-actions">\n'
           + sync.replace('\n              ', '\n            ').replace('              <button id="ctsSyncBtn2"', '            <button id="ctsSyncBtn2"') +
           '            <details class="fn-menu" id="fnBackupMenu">\n'
           '              <summary class="fn-menu-btn" id="fnBackupSummary">Backup / Reset <span aria-hidden="true">▾</span></summary>\n'
           '              <div class="fn-menu-panel" role="group" aria-label="Backup and reset">\n'
           '                <button id="exportDownloadBtn" type="button" ' + item + '>Export progress (file)</button>\n'
           '                <button id="exportCopyBtn" type="button" ' + item + '>Copy progress code</button>\n'
           '                <button id="importToggleBtn" type="button" ' + item + ' aria-controls="importBox">Import progress</button>\n'
           '                <button id="resetProgressBtn" type="button" class="fn-menu-item fn-menu-reset">Reset</button>\n'
           '              </div>\n'
           '            </details>\n'
           '          </div>\n'
           '          <div id="storageNotice" class="mt-3" role="status"></div>\n'
           + boxes.replace('            <div id="resetConfirm" class="mt-3', '            <div id="resetConfirm" class="mt-3') +
           '        </div>\n'
           '      </div>\n\n'
           '      <!-- Scripture Search trigger: one-line search bar (tools/scripture_search.js opens the same modal) -->\n'
           '      <div class="scr-bar fn-scr" id="scrBar">\n'
           '        <button type="button" id="scrOpenBtn" class="scr-open fn-scr-btn" data-scr-open aria-haspopup="dialog" aria-keyshortcuts="Control+K Meta+K"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><span class="fn-scr-text"><span class="fn-scr-main">Search Scripture</span><span class="fn-scr-sub"> — verse, chapter, or word (66 books + Maccabees, Wisdom, Enoch)</span></span><span class="fn-scr-kbd" aria-hidden="true"><kbd class="scr-kbd">Ctrl</kbd> <kbd class="scr-kbd">K</kbd></span></button>\n'
           + hint + '\n'
           '      </div>\n\n'
           '      <!-- Up Next: one-tap continue-reading card (tools/funnel_streamline.js renders it from the saved progress and canon) -->\n'
           '      <div id="fnUpNext" class="fn-upnext" role="region" aria-label="Up next in your reading"></div>\n\n')
    return s[:a] + new + s[b:]

def _start(s):
    a = s.index('    <section id="view-start"')
    b = s.index('    <!-- VIEW 1: TIMELINE & READING PLAN -->')
    old = s[a:b]
    sec_open = old[:old.index('\n') + 1]
    eyebrow = _between(old, '        <p class="text-xs font-semibold uppercase tracking-wider text-amber-700">Start Here', '\n', 'start eyebrow')
    intro = _between(old, '        <div id="startIntro"', '        <div class="tts-cta-top" id="startCanonCta">', 'start intro')
    cards = _between(old, '        <div class="mt-4 grid gap-4 md:grid-cols-3">', '        <div id="canonPickStartWrap"', 'start cards')
    begin = _between(old, '        <div class="canon-begin mt-4">', '        <div class="mt-4 rounded-xl border border-amber-200 bg-amber-50/60 p-4">', 'start begin')
    amber = _between(old, '        <div class="mt-4 rounded-xl border border-amber-200 bg-amber-50/60 p-4">', '      </div>\n\n      <div class="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm">\n        <h3 id="pacingGuideH"', 'start amber')
    pacing = _between(old, '        <h3 id="pacingGuideH"', '      </div>\n\n      <div class="tts-cta-bottom', 'start pacing')
    bottom = old[old.index('      <div class="tts-cta-bottom'):old.rindex('    </section>')]
    assert 'class="guide-jump-btn tts-cta-btn">Begin with Era 1' in begin and 'id="pacingTable"' in pacing and 'How to use this studio</h3>' in amber
    # amber box: its h3 becomes the drawer summary heading
    am_h = '          <h3 class="text-sm font-semibold text-amber-950">How to use this studio</h3>\n'
    assert am_h in amber
    amber_body = amber.replace(am_h, '').replace('<div class="mt-4 rounded-xl border border-amber-200 bg-amber-50/60 p-4">', '<div class="fn-drawer-body rounded-xl border border-amber-200 bg-amber-50/60 p-4">', 1)
    pacing_h = '        <h3 id="pacingGuideH" class="font-serif-display text-xl font-semibold text-stone-900">Pacing Guide</h3>\n'
    assert pacing_h in pacing
    new = (sec_open +
        '      <div class="fn-hero rounded-2xl border border-stone-200 bg-white p-6 shadow-sm" id="fnHero">\n'
        + eyebrow + '\n'
        '        <h2 class="font-serif-display mt-1 text-2xl font-semibold text-stone-900">Read the Bible in the order it happened</h2>\n'
        '        <p class="fn-lede">Follow the whole story of Scripture, Creation to Revelation, with history, tools and study helps beside every reading.</p>\n'
        '        <div class="tts-au-listen-row" id="ttsAuWelcome"></div>\n'
        '        <div id="canonPickStartWrap" class="canon-pick mt-4"></div>\n'
        + begin.replace('<div class="canon-begin mt-4">', '<div class="canon-begin mt-3">', 1) +
        '      </div>\n\n'
        '      <div class="fn-drawers" id="fnDrawers">\n'
        '        <details class="fn-drawer" id="fnDrawerInside"><summary class="fn-drawer-sum"><span class="fn-drawer-t">What’s inside the studio</span></summary>\n          <div class="fn-drawer-body">\n'
        + intro.replace('class="mt-4 space-y-2.5', 'class="space-y-2.5', 1) +
        '          </div>\n        </details>\n'
        '        <details class="fn-drawer" id="fnDrawerPrimer"><summary class="fn-drawer-sum"><span class="fn-drawer-t">A Beginner’s Primer to the Bible in Chronological Order</span></summary>\n          <div class="fn-drawer-body">\n'
        + cards.replace('<div class="mt-4 grid gap-4 md:grid-cols-3">', '<div class="grid gap-4 md:grid-cols-3">', 1) +
        '          </div>\n        </details>\n'
        '        <details class="fn-drawer" id="fnDrawerHow"><summary class="fn-drawer-sum"><h3 class="fn-drawer-t">How to use this studio</h3></summary>\n'
        + amber_body +
        '        </details>\n'
        '        <details class="fn-drawer" id="fnDrawerPacing"><summary class="fn-drawer-sum"><h3 id="pacingGuideH" class="fn-drawer-t">Pacing Guide</h3></summary>\n          <div class="fn-drawer-body">\n'
        + pacing.replace(pacing_h, '', 1) +
        '          </div>\n        </details>\n'
        '      </div>\n\n'
        + bottom + '    </section>\n\n')
    return s[:a] + new + s[b:]

T5 = [('scriptureSearchCard', 'Scripture Search'), ('glossaryCard', 'Glossary'), ('mapsCard', 'Maps &amp; Places'), ('refKings', 'Kings &amp; Prophets'), ('refMeasures', 'Weights &amp; Measures')]

def _tab5(s):
    a = s.index('    <section id="view-glossary"')
    b = s.index('</section>', a) + len('</section>')
    sec = s[a:b]
    def rep(old, new):
        nonlocal sec
        assert sec.count(old) == 1, (old[:90], sec.count(old))
        sec = sec.replace(old, new)
    # 1. the jump pills become a tablist (the data-ref-jump hook stays, so every existing cross-link and test keeps working)
    n0 = sec.index('        <nav class="ref-pills mt-3"'); n1 = sec.index('</nav>', n0) + len('</nav>')
    tabs = ''.join('<button type="button" role="tab" class="ref-pill fn-subtab" id="fnTab-%s" aria-controls="%s" aria-selected="%s" tabindex="%s" data-ref-jump="%s">%s</button>' % (i, i, 'true' if k == 0 else 'false', '0' if k == 0 else '-1', i, l) for k, (i, l) in enumerate(T5))
    sec = sec[:n0] + '        <div class="ref-pills fn-subtabs mt-3" id="fnT5Tabs" role="tablist" aria-label="References &amp; Tools" aria-orientation="horizontal">' + tabs + '</div>' + sec[n1:]
    # 2. Study Guide AI box moves out of the header into a drawer under the panels
    i0 = sec.index('        <div class="mt-4 rounded-xl border border-indigo-200 bg-indigo-50 p-3">')
    i1 = sec.index('        <button type="button" data-goto-tab="timeline" class="guide-jump-btn mt-3', i0)
    ask = sec[i0:i1]
    assert 'data-ref-ask' in ask and ask.count('<div') == ask.count('</div>')
    sec = sec[:i0] + sec[i1:]
    # 3. each tool becomes a tabpanel (the second and later ones start hidden)
    def panel(old, tid, hidden):
        rep(old, old.replace('<div id=', '<div role="tabpanel" aria-labelledby="fnTab-%s"%s id=' % (tid, ' hidden' if hidden else ''), 1) if 'role="region"' not in old else old)
    rep('<div id="scriptureSearchCard" tabindex="-1" class="ref-sec', '<div role="tabpanel" aria-labelledby="fnTab-scriptureSearchCard" id="scriptureSearchCard" tabindex="-1" class="ref-sec')
    rep('<div id="glossaryCard" tabindex="-1" class="ref-sec', '<div role="tabpanel" aria-labelledby="fnTab-glossaryCard" hidden id="glossaryCard" tabindex="-1" class="ref-sec')
    rep('<div id="mapsCard" tabindex="-1" class="ref-sec', '<div role="tabpanel" aria-labelledby="fnTab-mapsCard" hidden id="mapsCard" tabindex="-1" class="ref-sec')
    rep('<div id="refKings" class="ref-sec rounded-2xl border border-stone-200 bg-white p-5 shadow-sm" tabindex="-1" role="region" aria-labelledby="refKingsH">',
        '<div id="refKings" hidden class="ref-sec rounded-2xl border border-stone-200 bg-white p-5 shadow-sm" tabindex="-1" role="tabpanel" aria-labelledby="fnTab-refKings">')
    rep('<div id="refMeasures" class="ref-sec rounded-2xl border border-stone-200 bg-white p-5 shadow-sm" tabindex="-1" role="region" aria-labelledby="refMeasuresH">',
        '<div id="refMeasures" hidden class="ref-sec rounded-2xl border border-stone-200 bg-white p-5 shadow-sm" tabindex="-1" role="tabpanel" aria-labelledby="fnTab-refMeasures">')
    rep('<div class="grid gap-6 lg:grid-cols-12">', '<div class="grid gap-6 lg:grid-cols-12 fn-t5-grid" id="fnT5Grid" hidden>')
    drawer = ('      <details class="fn-drawer fn-t5-ask" id="fnT5Ask"><summary class="fn-drawer-sum"><span class="fn-drawer-t">Ask the Study Guide AI</span></summary>\n        <div class="fn-drawer-body">\n'
              + ask.replace('<div class="mt-4 rounded-xl', '<div class="rounded-xl', 1) + '        </div>\n      </details>\n')
    end = sec.rindex('    </section>')
    sec = sec[:end] + drawer + sec[end:]
    return s[:a] + sec + s[b:]

def apply(s):
    s = _tab1(s)
    s = _start(s)
    s = _tab5(s)
    # CSS after every other style block; JS at the end of the page script (same scope as the page's own functions)
    css_anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(css_anchor) == 1
    s = s.replace(css_anchor, _src('funnel_streamline.css') + css_anchor)
    end2 = '  </' + 'script>\n</body>'
    assert s.count(end2) == 1
    s = s.replace(end2, _src('funnel_streamline.js') + end2)
    return s
