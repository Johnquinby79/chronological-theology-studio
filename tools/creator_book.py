# Book line on the "Meet the creator" card in the main page (2026-12-14, John [pt382u]). Staging only until CREATOR_BOOK_LIVE = True in tools/build_preview.py
# (TTS_NO_CREATOR_BOOK=1 builds staging without it). John (via the parent, 3:53 PM): only the card inside the main page, NOT the shareable creator page
# (preview/creator/ or /creator/), so this module never touches creator/.
# One small, warm line after the "Enjoy." sign-off and before the Facebook link and the Share / QR code buttons: same font as the card body,
# slightly smaller and muted; the book title links to the Amazon page in a new tab. Runs after tools/creator_share.py.
CSS = r'''
    /* Book line on the Meet the creator card (tools/creator_book.py) */
    #creatorNote .cn-book { margin-top: 0.6rem !important; font-size: 0.875rem !important; line-height: 1.55 !important; color: #57534e !important; }
    #creatorNote .cn-book a { color: #0c4a6e; text-decoration: underline; }
'''
ANCHOR = '              <p class="cn-enjoy">Enjoy.</p>\n'
LINE = ('              <p class="cn-book">If you\'d like to hear how I came to faith, I wrote a short book about it, '
        '<a href="https://a.co/d/0cT299ma" target="_blank" rel="noopener">Sound Money, Living Water<span class="sr-only"> (opens in a new tab)</span></a>, available on Amazon.</p>\n')
def apply(s):
    assert s.count('id="creatorNote"') == 1, 'creator card missing'
    i = s.index('id="creatorNote"'); j = s.index('</section>', i)
    card = s[i:j]
    assert card.count(ANCHOR) == 1, ('creator book anchor', card.count(ANCHOR))
    assert 'cn-book' not in card, 'book line already present'
    card = card.replace(ANCHOR, ANCHOR + LINE)
    s = s[:i] + card + s[j:]
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1, ('creator book css anchor', s.count(anchor))
    return s.replace(anchor, CSS + anchor)
