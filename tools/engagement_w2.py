# Engagement & Achievements, Wave 2 (2026-12-17, John [t504u]-[t506u] "Add this fix to phase 2" / "Yes, start building"): staging only until
# ENGAGEMENT_W2_LIVE in build_preview.py. Applied after tools/engagement.py (Wave 1) to the finished English and Spanish pages.
#  - tools/engagement/engagement_w2.js goes inside the Wave 1 closure (just before window.ttsEng), so it shares E, T, save() and refresh().
#    Tab 4 gains the Weekly Rhythm ring (3 / 5 / 7 days a week), the 9 Era Passport stamps and the Completion Certificate, and the bottom
#    button of Tab 4 gets its own click handler that opens the lesson the reader is on (its label names that lesson).
#  - tools/engagement/engagement_w2.css joins the page after the Wave 1 styles.
#  - The new fields (weeklyGoal, eraStamps, certName, certDate) live in tts-engagement-v1, which already syncs in public.user_progress (no schema change).
import os
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'engagement')
ANCHOR = '  window.ttsEng = { data: function () {'

def _one(s, old, new, what):
    n = s.count(old)
    assert n == 1, f'engagement_w2: expected 1 {what}, found {n}'
    return s.replace(old, new, 1)

def apply(s, lang):
    assert lang in ('en', 'es', 'pt', 'fr')
    assert 'id="ttsEngagementJs"' in s and 'id="engProgress"' in s, 'engagement_w2: Wave 1 (tools/engagement.py) must be applied first'
    css = open(os.path.join(HERE, 'engagement_w2.css'), encoding='utf-8').read()
    js = open(os.path.join(HERE, 'engagement_w2.js'), encoding='utf-8').read()
    s = _one(s, ANCHOR, js + ANCHOR, 'window.ttsEng anchor in the Wave 1 script')
    s = _one(s, '</head>', '<style id="ttsEngagementW2Css">\n' + css + '</style>\n</head>', '</head>')
    if lang == 'pt':
        import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n', 'pt'))
        import pt_engagement; s = pt_engagement.patch_w2(s)
    elif lang == 'fr':
        import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n', 'fr'))
        import fr_engagement; s = fr_engagement.patch_w2(s)
    return s
