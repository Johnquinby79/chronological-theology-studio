# Start Here welcome (2026-12-14, John [pt305u] "move that section to the top, revise it so it makes sense, revise the title to something more
# expectational like, Welcome to Theology Timeline Studio (the 1st line in the text). This section should not default to collapsed and should not be callapseable").
# Staging only until START_WELCOME_LIVE = True in tools/build_preview.py (TTS_NO_START_WELCOME=1 builds staging without it).
# The study-funnel layout put the Start Here welcome (#startIntro) inside a closed <details> drawer "What's inside the studio" (id fnDrawerInside), below the hero that
# holds the canon picker; its last line said "Choose your canon and pace below". This step, run after the funnel step:
#   1. takes #startIntro out of that drawer and removes the drawer (no <summary>, so nothing to collapse);
#   2. puts it, always open, as the first block of the Start Here tab, above the hero and its canon picker (#canonPickStartWrap);
#   3. gives it the heading "Welcome to Theology Timeline Studio" (the first line) and the revised text below, which points to the canon picker below it.
# The Listen button in the hero plays preview/audio/welcome-*.mp3, re-recorded from WELCOME_SPOKEN (heading + both paragraphs, in reading order).
import html

TITLE = 'Welcome to Theology Timeline Studio'
PARAS = (
    'This free, non-denominational companion helps you read and understand the Bible in chronological order. '
    'Printed Bibles group books by type rather than by date, so it can be hard to see how history, prophecy, poetry, and letters fit together. '
    'Here, Scripture is arranged in story order across nine historical eras, from Genesis to Revelation.',
    'Along the way, you will find a Timeline and Reading Plan with historical background, Scripture reading on this page, Scripture Search, and audio narration; '
    'Red Threads that trace five major biblical themes; a Seminar Tutor with Key Word Studies in Hebrew, Aramaic, and Greek, balanced perspectives from different Christian traditions, '
    'practice checks, and a Scripture-grounded Study Guide AI; plus References and Tools and optional Sync. '
    'To get started, choose your canon below, then select Begin with Era 1.',
)
WELCOME_SPOKEN = ' '.join((TITLE + '.',) + PARAS)

CSS = '''    /* Start Here welcome (tools/start_welcome.py) */
    .sw-welcome { padding: 1.1rem 1.1rem 1.2rem; border: 1px solid #a7f3d0; border-radius: 1rem; background: #ecfdf5; color: #022c22; box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05); }
    @media (min-width: 640px) { .sw-welcome { padding: 1.5rem; } }
    .sw-welcome-h { margin: 0 0 0.5rem; font-family: Newsreader, Georgia, serif; font-size: 1.5rem; line-height: 1.2; font-weight: 600; color: #022c22; }
    @media (max-width: 639px) { .sw-welcome-h { font-size: 1.35rem; } }
    .sw-welcome .sw-listen { margin: 0 0 0.75rem; }
    .sw-welcome #startIntro { margin: 0; padding: 0; border: 0; border-radius: 0; background: none; box-shadow: none; }
'''

def _block_end(s, start, tag):
    # end index (after the closing tag) of the element that starts at s[start] == '<tag'
    depth = 0; i = start
    import re
    for m in re.finditer(r'<(/?)' + tag + r'\b[^>]*>', s[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return start + m.end()
    raise AssertionError('unclosed ' + tag)

def apply(s):
    import re
    global _block_end
    def block_end(s, start, tag):
        depth = 0
        for m in re.finditer(r'<(/?)' + tag + r'\b[^>]*>', s[start:]):
            depth += -1 if m.group(1) else 1
            if depth == 0:
                return start + m.end()
        raise AssertionError('unclosed ' + tag)
    # 1. remove the drawer, keeping #startIntro
    d0 = s.index('        <details class="fn-drawer" id="fnDrawerInside">')
    d1 = block_end(s, d0, 'details')
    drawer = s[d0:d1]
    assert 'What’s inside the studio' in drawer and drawer.count('<details') == 1
    assert s.count('id="fnDrawerInside"') == 1
    # drop the drawer plus the newline that follows it
    tail = d1 + 1 if s[d1] == '\n' else d1
    s = s[:d0] + s[tail:]
    # 2. new text inside #startIntro (keep the id; drop the old green box classes, the wrapper is the card now)
    intro = ('<div id="startIntro" class="space-y-2.5 text-sm leading-relaxed">\n'
             + ''.join('          <p>' + html.escape(p, quote=False) + '</p>\n' for p in PARAS)
             + '        </div>')
    card = ('      <!-- Start Here welcome (tools/start_welcome.py): always open, first on the tab, above the canon picker -->\n'
            '      <section class="sw-welcome" id="startWelcome" aria-labelledby="startWelcomeH">\n'
            '        <h2 class="sw-welcome-h" id="startWelcomeH">' + html.escape(TITLE) + '</h2>\n'
            '        <div class="tts-au-listen-row sw-listen" id="ttsAuWelcome"></div>\n'
            '        ' + intro + '\n'
            '      </section>\n\n')
    # 2b. the Start Here Listen button (#ttsAuWelcome, filled by tools/audio.js) moves from the hero to right under the welcome heading (John [pt306u])
    hero_listen = '        <div class="tts-au-listen-row" id="ttsAuWelcome"></div>\n'
    assert s.count(hero_listen) == 1
    s = s.replace(hero_listen, '')
    # 3. first block of #view-start
    sec = s.index('    <section id="view-start"')
    ins = s.index('\n', sec) + 1
    assert s.index('id="fnHero"') > ins and s.index('id="canonPickStartWrap"') > ins
    s = s[:ins] + card + s[ins:]
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1
    s = s.replace(anchor, CSS + anchor)
    assert 'fnDrawerInside' not in s and s.count('id="startIntro"') == 1 and s.count('id="ttsAuWelcome"') == 1 and 'below to get started' not in s[s.index('id="view-start"'):s.index('<!-- VIEW 1')]
    return s
