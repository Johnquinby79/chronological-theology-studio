# Phone header + header subtitle wording (2026-12-14, John [t376u] "reduce the icon size and put the title on one line ... for phones only";
# subtitle: parent steering 3:12 PM, drop "free" from the header subtitle on all screen sizes).
# Staging only until PHONE_HEADER_LIVE = True in tools/build_preview.py.
# 1. Phones (max-width: 639px, the site's existing phone breakpoint): the open-book icon goes from 3.5rem (56 px) to 2.35rem (37.6 px, about 67%),
#    the title "Theology Timeline Studio" stays on one line (white-space: nowrap) at a width-based font size capped at the current 2rem (32 px),
#    the icon sits next to the title (justify-self: end), the gap between them is 0.6rem, and the header's vertical padding is 0.85rem (was 1.25rem).
# 2. All screen sizes: the header subtitle drops the leading "Free ".
CSS = '''    /* Phone header: smaller icon, title on one line, less vertical padding (phones only, max-width 639px; staging only until PHONE_HEADER_LIVE = True) */
    @media (max-width: 639px) {
      .tts-brand > div:first-child { column-gap: 0.6rem; padding-top: 0.85rem; padding-bottom: 0.85rem; }
      .tts-brand-book { width: 2.35rem; height: 2.35rem; justify-self: end; }
      .tts-brand h1 { white-space: nowrap; font-size: clamp(1.05rem, calc((100vw - 5.6rem) / 10.75), 2rem); }
    }
'''
SUB_OLD = '<p class="text-xs text-stone-500">Free Chronological Bible Study · Creation to Revelation · Choose Your Canon</p>'
SUB_NEW = '<p class="text-xs text-stone-500">Chronological Bible Study · Creation to Revelation · Choose Your Canon</p>'
def apply(s):
    assert s.count('  </style>\n  <script>function ttsMotion()') == 1, 'style anchor'
    s = s.replace('  </style>\n  <script>function ttsMotion()', CSS + '  </style>\n  <script>function ttsMotion()')
    assert s.count(SUB_OLD) == 1, ('header subtitle', s.count(SUB_OLD))
    s = s.replace(SUB_OLD, SUB_NEW)
    return s
