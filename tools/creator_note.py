# "About the creator" card (2026-12-14, John chose the website "About the creator" note, staging first [t339u]). Staging only until CREATOR_NOTE_LIVE = True in tools/build_preview.py.
# Placement: tab 5. References & Tools, directly before the Credits & Licenses / Privacy block (#cpWrap) at the bottom of the tab. The page header is untouched.
# Photo: preview/john-quinby-creator.webp (320x320 square crop of /workspace/fb-art/john_headshot_real_v8.jpg, WebP). A live release also copies it to the site root,
# because the path is relative to the page (preview/ on staging, / when live).
import html
E = html.escape
CSS = r'''
    /* About the creator card (tools/creator_note.py) */
    #creatorNote { scroll-margin-top: 150px; margin-top: 1.5rem; padding: 1.25rem; border: 1px solid #e7e5e4; border-radius: 1rem; background: #fff; color: #1c1917; box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05); }
    #creatorNote .cn-kicker { margin: 0; font-size: 0.75rem; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: #075985; }
    #creatorNote h2 { margin: 0.25rem 0 0.9rem; font-family: Newsreader, Georgia, serif; font-size: 1.5rem; font-weight: 600; color: #1c1917; }
    #creatorNote .cn-body { display: flex; gap: 1.25rem; align-items: flex-start; }
    #creatorNote .cn-photo { flex: 0 0 auto; width: 128px; height: 128px; border-radius: 1rem; object-fit: cover; border: 1px solid #e7e5e4; background: #a8a8a8; }
    #creatorNote .cn-text { min-width: 0; }
    #creatorNote .cn-text p { margin: 0; font-size: 0.9375rem; line-height: 1.6; color: #292524; }
    #creatorNote .cn-link { margin-top: 0.6rem !important; font-size: 0.875rem !important; }
    #creatorNote a { color: #0c4a6e; text-decoration: underline; }
    #creatorNote a:focus-visible { outline: 3px solid #1d4ed8; outline-offset: 2px; }
    @media (max-width: 480px) {
      #creatorNote { padding: 1rem; }
      #creatorNote .cn-body { flex-direction: column; align-items: center; gap: 0.85rem; }
      #creatorNote .cn-photo { width: 112px; height: 112px; }
      #creatorNote .cn-text p { text-align: left; }
    }
'''
TEXT = ('Hi, I’m John, the creator of Theology Timeline Studio. I started my faith journey about two years ago, and a couple of months ago I began reading the Bible in chronological order, which I found the easier path. '
        'I’m a data, history, and numbers nerd, so I built this free, non-denominational tool to walk through Scripture in order across nine eras, with reading, audio, maps, a glossary, and questions. '
        'It’s completely free, with no ads and no catch: my way of giving back some time, talent, and treasure.')
def card_html():
    return ('        <section id="creatorNote" aria-labelledby="creatorNoteH">\n'
            '          <p class="cn-kicker">Meet the creator</p>\n'
            '          <h2 id="creatorNoteH">About the creator</h2>\n'
            '          <div class="cn-body">\n'
            '            <img class="cn-photo" src="john-quinby-creator.webp" width="320" height="320" loading="lazy" decoding="async" alt="John Quinby, creator of Theology Timeline Studio" />\n'
            '            <div class="cn-text">\n'
            '              <p>' + E(TEXT) + '</p>\n'
            '              <p class="cn-link"><a href="https://www.facebook.com/theologytimelinestudio" target="_blank" rel="noopener">Theology Timeline Studio on Facebook<span class="sr-only"> (opens in a new tab)</span></a></p>\n'
            '            </div>\n'
            '          </div>\n'
            '        </section>\n')
def apply(s):
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1, ('creator_note css anchor', s.count(anchor))
    s = s.replace(anchor, CSS + anchor)
    cp = '        <div id="cpWrap"'
    if s.count(cp) == 1:
        i = s.index(cp)
    else:  # no Credits block: the very bottom of the 5. References & Tools tab
        v = s.index('<section id="view-glossary"'); i = s.index('</section>', v)
    return s[:i] + card_html() + s[i:]
