# Book line on the "Meet the creator" card in the main page (2026-12-14, John [pt382u]). Staging only until CREATOR_BOOK_LIVE = True in tools/build_preview.py
# (TTS_NO_CREATOR_BOOK=1 builds staging without it). John (via the parent, 3:53 PM): only the card inside the main page, NOT the shareable creator page
# (preview/creator/ or /creator/), so this module never touches creator/.
# Moved 2026-12-14 (John [pt385u]): the line is the last thing in the card, below the Share / QR code buttons and the "Open the shareable card" link,
# under a small decorative divider (two short thin rules with a small orange #F7931A diamond between them).
# 2026-12-14 (John [pt386u] "The decorative line is not centered to the card and neither is the book link content..."): the divider and line now sit after
# .cn-body (not inside the text column beside the photo), so they span and are centred on the card's full content width at every size; the line's centring
# uses !important to beat the phone rule "#creatorNote .cn-text p { text-align: left }"; spacing roughly doubled (1.9rem above the divider, 1.35rem below).
# Runs after tools/creator_share.py.
CSS = r'''
    /* Book line on the Meet the creator card, below the Share / QR code buttons, under a decorative divider (tools/creator_book.py) */
    #creatorNote .cn-book-sep { display: flex; align-items: center; justify-content: center; gap: 0.6rem; width: 100%; margin: 1.9rem 0 1.35rem; }
    #creatorNote .cn-book-sep::before, #creatorNote .cn-book-sep::after { content: ""; width: 3.25rem; height: 1px; background: #d6d3d1; }
    #creatorNote .cn-book-sep span { width: 0.42rem; height: 0.42rem; background: #F7931A; transform: rotate(45deg); border-radius: 1px; }
    #creatorNote .cn-book { display: block; width: 100%; margin: 0 !important; font-size: 0.875rem !important; line-height: 1.55 !important; color: #57534e !important; text-align: center !important; }
    #creatorNote .cn-book a { color: #0c4a6e; text-decoration: underline; }
'''
LINE = ('        <div class="cn-book-sep" aria-hidden="true"><span></span></div>\n'
        '        <p class="cn-book">If you\u2019d like to hear how I came to faith, I wrote a short book about it, '
        '<a href="https://a.co/d/0cT299ma" target="_blank" rel="noopener">Sound Money, Living Water<span class="sr-only"> (opens in a new tab)</span></a>, available on Amazon.</p>\n')
def apply(s):
    assert s.count('id="creatorNote"') == 1, 'creator card missing'
    i = s.index('id="creatorNote"'); j = s.index('</section>', i)
    card = s[i:j]
    assert 'cn-book' not in card, 'book line already present'
    assert 'cn-actions' in card, 'actions row'
    card = card.rstrip('\n ') + '\n' + LINE  # after .cn-text and .cn-body close, last thing in the card
    s = s[:i] + card + '        ' + s[j:]
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1, ('creator book css anchor', s.count(anchor))
    return s.replace(anchor, CSS + anchor)
