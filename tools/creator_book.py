# Book line on the "Meet the creator" card in the main page (2026-12-14, John [pt382u]). Staging only until CREATOR_BOOK_LIVE = True in tools/build_preview.py
# (TTS_NO_CREATOR_BOOK=1 builds staging without it). John (via the parent, 3:53 PM): only the card inside the main page, NOT the shareable creator page
# (preview/creator/ or /creator/), so this module never touches creator/.
# Moved 2026-12-14 (John [pt385u] "lets move the context and the book link below the Share QR Code buttons with a decorative line separating it from the TTS content"):
# the line is now the last thing in the card, below the Share / QR code buttons and the "Open the shareable card" link, under a small decorative divider
# (two short thin rules with a small orange #F7931A diamond between them). Same font as the card body, slightly smaller and muted; curly apostrophe in "you'd".
# Runs after tools/creator_share.py.
CSS = r'''
    /* Book line on the Meet the creator card, below the Share / QR code buttons, under a decorative divider (tools/creator_book.py) */
    #creatorNote .cn-book-sep { display: flex; align-items: center; justify-content: center; gap: 0.6rem; margin: 1.15rem 0 0.75rem; }
    #creatorNote .cn-book-sep::before, #creatorNote .cn-book-sep::after { content: ""; width: 3.25rem; height: 1px; background: #d6d3d1; }
    #creatorNote .cn-book-sep span { width: 0.42rem; height: 0.42rem; background: #F7931A; transform: rotate(45deg); border-radius: 1px; }
    #creatorNote .cn-book { margin: 0 !important; font-size: 0.875rem !important; line-height: 1.55 !important; color: #57534e !important; text-align: center; }
    #creatorNote .cn-book a { color: #0c4a6e; text-decoration: underline; }
'''
LINE = ('              <div class="cn-book-sep" aria-hidden="true"><span></span></div>\n'
        '              <p class="cn-book">If you\u2019d like to hear how I came to faith, I wrote a short book about it, '
        '<a href="https://a.co/d/0cT299ma" target="_blank" rel="noopener">Sound Money, Living Water<span class="sr-only"> (opens in a new tab)</span></a>, available on Amazon.</p>\n')
def apply(s):
    assert s.count('id="creatorNote"') == 1, 'creator card missing'
    i = s.index('id="creatorNote"'); j = s.index('</section>', i)
    card = s[i:j]
    assert 'cn-book' not in card, 'book line already present'
    a = card.index('<div class="cn-actions">')
    e = card.index('</div>\n', a) + len('</div>\n')  # end of the actions row (buttons contain no nested div)
    assert 'cn-open' in card[a:e], 'actions row'
    card = card[:e] + LINE + card[e:]
    s = s[:i] + card + s[j:]
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1, ('creator book css anchor', s.count(anchor))
    return s.replace(anchor, CSS + anchor)
