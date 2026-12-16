# Dark-mode reader chip contrast (2026-12-16, John: the first chip in the reader's chapter row, the current passage chip such as
# "2 Samuel 19-24", showed dark text on a dark background). Gated by DARK_CHIP_CONTRAST_LIVE in build_preview.py; staging only.
# Cause: the generated dark rule `.rdr-book { background: #201d1b !important }` replaces the orange fill that light mode gives the current
# passage chip (`.rdr-book[aria-current="true"] { background: #F7931A }`, not !important), while the later override that keeps dark text on
# orange fills still sets its text to #1c1917. Result: #1c1917 on #201d1b, about 1.04:1.
# Fix (dark mode only): restore the orange fill with dark text on the current passage chip, as in light mode (about 7.6:1).

CSS = '''<style id="ttsDarkChipContrast">
    @media (prefers-color-scheme: dark) {
      .rdr-book[aria-current="true"], .rdr-book[aria-current="true"]:hover, .rdr-book[aria-current="true"]:focus { background: #F7931A !important; border-color: #F7931A !important; color: #1c1917 !important; }
      .rdr-book.is-done[aria-current="true"]::before { color: #1c1917 !important; }
    }
    </style>
'''

def apply(s):
    assert 'ttsDarkChipContrast' not in s, 'dark chip contrast already applied'
    assert s.count('</head>') == 1
    return s.replace('</head>', CSS + '</head>', 1)
