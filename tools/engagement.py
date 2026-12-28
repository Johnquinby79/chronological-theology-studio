# Engagement & Achievements, Wave 1 (2026-12-17, John [t487u]-[t493u] "This is awesome, lets do it"): staging only until ENGAGEMENT_LIVE in build_preview.py.
# Applied to the finished English and Spanish pages (after the Spanish build), so both share tools/engagement/engagement.js and .css.
#  - Tab bar: "4. How to Use" becomes "4. Progress & Badges" (data-tab="progress"); How to Use moves into Tab 5 as its first sub-tab
#    (#howToUseCard, keeping the inner id="view-guide" so the site search still indexes it). Old links (#how-to-use, #guide, #como-usarlo)
#    and saved state (activeTab 'guide') open Tab 5 > How to Use.
#  - Tab 1: Resume & Highlights bar at the top (#engResume) and the community celebration strip after the progress card (#engStrip).
#  - Sync: tts-engagement-v1 joins the synced payload (eng), merged by window.ttsEngMerge; the signed-in Supabase client is shared as window.ttsSyncCtx.
#  - Supabase: tools/engagement/community_milestones.sql (table + RLS + guard trigger + zero-PII RPCs).
import os, re
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'engagement')
L = {
    'en': {'tab': '4. Progress &amp; Badges', 'howto': 'How to Use', 'region': 'Resume and highlights', 'strip': 'Community celebrations',
           'ss': '5. References &amp; Tools · How to Use', 'h2': 'Progress &amp; Badges'},
    'es': {'tab': '4. Progreso y logros', 'howto': 'Cómo usarlo', 'region': 'Retomar y destacados', 'strip': 'Celebraciones de la comunidad',
           'ss': '5. Referencias y herramientas · Cómo usarlo', 'h2': 'Progreso y logros'},
    'pt': {'tab': '4. Progresso e conquistas', 'howto': 'Como usar', 'region': 'Retomar e destaques', 'strip': 'Celebrações da comunidade',
           'ss': '5. Referências e ferramentas · Como usar', 'h2': 'Progresso e conquistas'},
    'fr': {'tab': '4. Progrès et badges', 'howto': 'Mode d’emploi', 'region': 'Reprendre et faits marquants', 'strip': 'Célébrations de la communauté',
           'ss': '5. Références et outils · Mode d’emploi', 'h2': 'Progrès et badges'},
}

def _one(s, old, new, what):
    n = s.count(old)
    assert n == 1, f'engagement: expected 1 {what}, found {n}'
    return s.replace(old, new, 1)

def _re1(s, pat, repl, what, flags=0):
    out, n = re.subn(pat, repl, s, count=1, flags=flags)
    assert n == 1, f'engagement: {what} not found'
    return out

def apply(s, lang):
    T = L[lang]
    css = open(os.path.join(HERE, 'engagement.css'), encoding='utf-8').read()
    js = open(os.path.join(HERE, 'engagement.js'), encoding='utf-8').read()
    # 1) Tab bar: Tab 4 becomes Progress & Badges
    s = _re1(s, r'<button type="button" role="tab" id="tab-guide" aria-controls="view-guide" data-tab="guide" (class="[^"]*")>(\s*)[^<]*?(\s*)</button>',
             lambda m: '<button type="button" role="tab" id="tab-progress" aria-controls="view-progress" data-tab="progress" ' + m.group(1) + '>' + m.group(2) + T['tab'] + m.group(3) + '</button>',
             'Tab 4 button')
    # 2) How to Use: out of its own view, into Tab 5 as the first sub-tab
    m = re.search(r'    <section id="view-guide"[^>]*>\n(.*?)\n    </section>\n', s, re.S)
    assert m, 'engagement: view-guide section not found'
    inner = m.group(1)
    s = s[:m.start()] + s[m.end():]
    s = _one(s, '<button type="button" role="tab" class="ref-pill fn-subtab" id="fnTab-scriptureSearchCard" aria-controls="scriptureSearchCard" aria-selected="true" tabindex="0" data-ref-jump="scriptureSearchCard">',
             '<button type="button" role="tab" class="ref-pill fn-subtab" id="fnTab-howToUseCard" aria-controls="howToUseCard" aria-selected="true" tabindex="0" data-ref-jump="howToUseCard">' + T['howto'] + '</button>'
             '<button type="button" role="tab" class="ref-pill fn-subtab" id="fnTab-scriptureSearchCard" aria-controls="scriptureSearchCard" aria-selected="false" tabindex="-1" data-ref-jump="scriptureSearchCard">',
             'Scripture Search sub-tab')
    s = _re1(s, r'(      (?:<!-- Scripture Search \(tools/scripture_search\.js\) -->\n      )?)<div role="tabpanel" aria-labelledby="fnTab-scriptureSearchCard" id="scriptureSearchCard" ',
             lambda mm: '      <!-- How to Use (moved from the old Tab 4 by tools/engagement.py) -->\n'
                        '      <div role="tabpanel" aria-labelledby="fnTab-howToUseCard" id="howToUseCard" tabindex="-1" class="ref-sec">\n'
                        '      <div id="view-guide" class="space-y-6">\n' + inner + '\n      </div>\n      </div>\n\n'
                        + mm.group(1) + '<div role="tabpanel" aria-labelledby="fnTab-scriptureSearchCard" hidden id="scriptureSearchCard" ',
             'Scripture Search panel')
    s = _one(s, "const FN_T5 = ['scriptureSearchCard', ", "const FN_T5 = ['howToUseCard', 'scriptureSearchCard', ", 'FN_T5')
    s = _one(s, "const FN_HASH = { search: 'scriptureSearchCard', ", "const FN_HASH = { 'how-to-use': 'howToUseCard', guide: 'howToUseCard', 'como-usarlo': 'howToUseCard', search: 'scriptureSearchCard', ", 'FN_HASH')
    s = _one(s, "      const tabs = ['start', 'timeline', 'threads', 'seminar', 'guide', 'glossary'];\n      if (tabs.includes(obj.activeTab)) clean.activeTab = obj.activeTab;\n",
             "      const tabs = ['start', 'timeline', 'threads', 'seminar', 'progress', 'glossary'];\n"
             "      if (obj.activeTab === 'guide') { clean.activeTab = 'glossary'; window.__ttsLegacyGuide = true; }  // old Tab 4 How to Use: now in Tab 5 (tools/engagement.py)\n"
             "      else if (tabs.includes(obj.activeTab)) clean.activeTab = obj.activeTab;\n", 'sanitizeState tabs')
    s = _one(s, "ssPageSections('view-guide', '4. How to Use', 'guide')",
             "(function () { const p = document.getElementById('howToUseCard'), h = p ? p.hidden : false; if (p) p.hidden = false; try { return ssPageSections('view-guide', '" + T['ss'].replace('&amp;', '&') + "', 'guide'); } finally { if (p) p.hidden = h; } })()",
             'site search How to Use section')
    # 3) Tab 4 view
    s = _re1(s, r'(\n    (?:<!--[^\n]*-->\n    )?)<section id="view-glossary"',
             lambda mm: '\n    <!-- VIEW 4: PROGRESS & BADGES (tools/engagement.py + tools/engagement/engagement.js) -->\n'
                        '    <section id="view-progress" role="tabpanel" aria-labelledby="tab-progress" tabindex="-1" class="view-section hidden space-y-6 fade-in">\n'
                        '      <div id="engProgress"><div class="eng-card"><h2 class="font-serif-display eng-h2">' + T['h2'] + '</h2></div></div>\n'
                        '    </section>\n' + mm.group(1) + '<section id="view-glossary"',
             'view-glossary section')
    # 4) Tab 1: Resume & Highlights bar first, celebration strip after the progress card
    s = _re1(s, r'(<section id="view-timeline"[^>]*>\n)',
             lambda mm: mm.group(1) + '      <!-- Resume & Highlights (tools/engagement/engagement.js) -->\n'
                        '      <div id="engResume" class="eng-resume" role="region" aria-label="' + T['region'] + '"></div>\n',
             'view-timeline section')
    s = _re1(s, r'(\n      (?:<!--[^\n]*-->\n      )?<div class="scr-bar fn-scr" id="scrBar">)',
             lambda mm: '\n      <!-- Community celebration strip (opt-in milestones; tools/engagement/engagement.js) -->\n'
                        '      <div id="engStrip" class="eng-strip" role="region" aria-label="' + T['strip'] + '" hidden></div>\n' + mm.group(1),
             'Tab 1 search bar')
    # 5) Sync: the engagement key joins the synced payload
    s = _one(s, "audio: 'tts-audio-v1', canon: 'cts-canon-v1' };", "audio: 'tts-audio-v1', canon: 'cts-canon-v1', eng: 'tts-engagement-v1' };", 'sync K map')
    s = _one(s, "canon: rawGet(K.canon), t: meta().t };", "canon: rawGet(K.canon), eng: readJSON(K.eng), t: meta().t };", 'sync localPayload')
    s = _one(s, "        [local.t || {}, remote.t || {}].forEach(function (o) {",
             "        out.eng = typeof window.ttsEngMerge === 'function' ? window.ttsEngMerge(local.eng, remote.eng) : (local.eng || remote.eng || null);\n"
             "        [local.t || {}, remote.t || {}].forEach(function (o) {", 'sync merge')
    s = _one(s, "          if (m.audio && JSON.stringify(m.audio) !== JSON.stringify(before.audio)) { rawSet(K.audio, JSON.stringify(m.audio)); changed = true; }\n",
             "          if (m.audio && JSON.stringify(m.audio) !== JSON.stringify(before.audio)) { rawSet(K.audio, JSON.stringify(m.audio)); changed = true; }\n"
             "          if (m.eng && JSON.stringify(m.eng) !== JSON.stringify(before.eng)) { rawSet(K.eng, JSON.stringify(m.eng)); changed = true; try { if (window.ttsEngRefresh) window.ttsEngRefresh(); } catch (e) { /* optional */ } }\n",
             'sync applyPayload')
    s = _one(s, "        var u = session && session.user ? session.user : null;\n        user = u;\n",
             "        var u = session && session.user ? session.user : null;\n        user = u;\n"
             "        try { window.ttsSyncCtx = u ? { sb: sb, user: u } : null; if (window.ttsEngOnAuth) setTimeout(window.ttsEngOnAuth, 0); } catch (e) { /* optional */ }\n",
             'sync onAuth')
    # 6) styles and script
    s = _one(s, '</head>', '<style id="ttsEngagementCss">\n' + css + '</style>\n</head>', '</head>')
    s = _one(s, '</body>', '<script id="ttsEngagementJs">\n' + js + '</script>\n</body>', '</body>')
    if lang == 'pt':
        import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n', 'pt'))
        import pt_engagement; s = pt_engagement.patch_eng(s)
    elif lang == 'fr':
        import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n', 'fr'))
        import fr_engagement; s = fr_engagement.patch_eng(s)
    return s
