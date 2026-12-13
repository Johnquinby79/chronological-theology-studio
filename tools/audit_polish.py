# Audit polish (2026-12-12, John [pt234u]-[pt235u] "Reconcile all high and medium level issues"): the 14 High and Medium items of the full-site
# audit, applied by tools/build_preview.py behind AUDIT_POLISH_LIVE = False (staging only; a --live build is unchanged, index.html has zero diff).
#   apply_pre(rep)  - page copy that must be in place before tools/seo_geo.py reads the page (Start Here, How to Use, 2 Enoch notices, Study Guide AI button, Tab 5 links)
#   apply_post(rep) - copy that is added by later build steps (Search banner and intro, Search fallback message, Sync button label, Era 6 mobile overflow)
# The no-JavaScript summary and llms files are handled by tools/seo_geo.py (polish=True). WELCOME_PARAS_V2 / REFERENCE_PARAS_V2 are the revised
# narration scripts (tools/audio_build_extra.py speaks them into preview/audio/welcome-*.mp3 and reference-*.mp3; the live audio/ copies are not touched).

WELCOME_PARAS_V2 = (
    'Welcome to Theology Timeline Studio, an interactive companion for reading and understanding the Word in chronological order. '
    'Because printed Bibles group books by type rather than by date, it is easy to lose track of how history, prophecy, poetry, and letters fit together. '
    'This studio arranges Scripture in story order across nine historical eras, so you can follow the unfolding narrative from Genesis to Revelation without losing the thread.',
    'Inside, you will find a chronological Timeline and Reading Plan with historical backdrop, in-site Scripture reading, Scripture Search, and audio narration; '
    'Red Threads that trace five major biblical themes; a Seminar Tutor featuring Key Word Studies in Hebrew, Aramaic, and Greek, '
    'balanced tradition perspectives, practice checks, and a Scripture-grounded Study Guide AI; plus References and Tools and optional Sync. '
    'Choose your canon and pace below to get started.')

REFERENCE_PARAS_V2 = (
    'Welcome to References and Tools, your study desk for looking things up while you read. Use the five buttons at the top to jump to each section. '
    'Scripture Search finds any verse, chapter, or word across the 66 books, plus First and Second Maccabees, Wisdom of Solomon, and First and Second Enoch. '
    'The Glossary explains key terms in plain language, and Maps and Places links to free atlases and place guides. '
    'The Kings and Prophets chart lines up the kings of Israel and Judah, with approximate dates, how Scripture evaluates each reign, and the prophets who spoke in their day. '
    'Weights, Measures, and Money turns cubits, ephahs, shekels, and denarii into modern equivalents, and the quick converter does the math for you. '
    'Every figure is a scholarly approximation. When a question comes up, ask the Study Guide AI.',)

COVER_OLD = 'the 66 books, the deuterocanonical books and the extra-canonical texts'
COVER_NEW = 'the 66 books, plus 1–2 Maccabees, Wisdom of Solomon, and 1–2 Enoch'

def apply_pre(rep):
    # [1] Start Here, How to use this studio, step 3
    rep('<li>Click the Bible Gateway link on a reading block to read it in the NLT, then mark it <strong>Reading now</strong> or <strong>Done</strong>.</li>',
        '<li>Tap <strong>Read here</strong> on a reading block to read it on this page (or use the Bible Gateway NLT link underneath), then mark it <strong>Reading now</strong> or <strong>Done</strong>.</li>')
    # [2] step 5
    rep('<li>Export a backup of your progress regularly (see the progress box in Tab 1).</li>',
        '<li>Your progress saves in this browser. Use <strong>Sync progress</strong> in the Tab 1 progress box to keep it across devices, or export an offline backup.</li>')
    # [3] Tab 4, Tab 1 card
    rep('<li>• Each block links to the NLT text on Bible Gateway.</li>',
        '<li>• Tap <strong>Read here</strong> on a block to read it on this page; the Bible Gateway (NLT) link sits underneath it.</li>')
    # [4] Tab 4, How Tracking & the Top Badge Work
    rep('inside an embedded frame such as Google Sites it is usually cleared on reload, so use <strong>Export progress</strong> and <strong>Import progress</strong> in Tab 1 to keep a backup.',
        'inside an embedded frame such as Google Sites it is usually cleared on reload. To keep your progress across devices, use <strong>Sync progress</strong> in Tab 1 (a one-click email sign-in link, no password), and use <strong>Export progress</strong> and <strong>Import progress</strong> for an offline backup.')
    # [10] Tab 4, Tab 3 card and Workflow step 2
    rep('<li>• Use the <strong>Live Prompt Builder</strong> at the bottom to launch a deep-dive chat on any reading block.</li>',
        '<li>• Ask the <strong>Study Guide AI</strong> a question, open <strong>Go Deeper</strong> on a reading for a guided seminar, and take each era’s <strong>Comprehension Check</strong>.</li>\n'
        '              <li>• Use the <strong>Live Prompt Builder</strong> at the bottom to launch a deep-dive chat on any reading block.</li>')
    rep('<h4 class="mt-3 text-sm font-semibold text-stone-900">Read Your NLT Block</h4>\n            <p class="mt-1 text-xs leading-relaxed text-stone-600">Read the passage for narrative momentum.',
        '<h4 class="mt-3 text-sm font-semibold text-stone-900">Read Your Block</h4>\n            <p class="mt-1 text-xs leading-relaxed text-stone-600">Tap <strong>Read here</strong> to read the passage on this page (the Bible Gateway NLT link is an option underneath). Read for narrative momentum.')
    # [11] Study Guide AI button
    rep('id="saiSearchBtn" class="sai-btn sai-btn-ghost">Search this site</button>', 'id="saiSearchBtn" class="sai-btn sai-btn-ghost">Find on this site</button>')
    # [12] 2 Enoch: Tab 1 card note and Go Deeper notice (2 Enoch, Morfill & Charles 1896, is now in Read here)
    rep('not in Protestant NLT · not on Bible Gateway—use a published translation)"',
        'not in Protestant NLT · not on Bible Gateway—tap Read here for the public-domain Morfill & Charles, 1896 translation)"')
    rep('This sample does not summarize its contents, because we could not check them against an openly licensed text. Read a published translation, and use the canonical anchors below.',
        'Go Deeper does not summarize its contents. To read the text itself, tap Read here on its Timeline card (the public-domain Morfill & Charles, 1896 translation), and use the canonical anchors below.')
    # [13] Tab 5 passage links: say plainly that they open Bible Gateway in a new tab
    rep('Open any reading on Bible Gateway (NLT).</p>', 'Passage links open Bible Gateway (NLT) in a new tab.</p>')
    rep('Money is shown in days of a laborer’s wage, which is how the Gospels’ numbers make sense.</p>',
        'Money is shown in days of a laborer’s wage, which is how the Gospels’ numbers make sense. Passage links open Bible Gateway (NLT) in a new tab.</p>')

def apply_post(rep):
    # [5] Search banner (Tab 1) and Scripture Search card intro (Tab 5): accurate coverage
    rep('<strong>Find any verse, chapter or word</strong> in ' + COVER_OLD + '.', '<strong>Find any verse, chapter or word</strong> in ' + COVER_NEW + '.')
    rep('search words and phrases across ' + COVER_OLD + ' in this studio.', 'search words and phrases across ' + COVER_NEW + ' in this studio.')
    # [7] Search fallback for books that are not in the built-in text (only 3 Enoch has a Timeline card, in Era 7; none of them has a Bible Gateway link there)
    rep("The texts here are the 66 books, 1–2 Maccabees, Wisdom of Solomon, and 1–2 Enoch. You can still follow its reading cards and Bible Gateway links on the Timeline.', scrEsc(ref.missing) + ' is not available in the built-in text.');",
        "The texts here are the 66 books, 1–2 Maccabees, Wisdom of Solomon, and 1–2 Enoch.' + (ref.missing === '3 Enoch' ? ' Its reading card is in Era 7 on the Timeline (shown in the Show everything canon setting), but the text itself is not built in.' : ''), scrEsc(ref.missing) + ' is not available in the built-in text.');")
    rep('is not in the Studio’s built-in Scripture text yet. The texts here', 'isn’t in the built-in text yet. The texts here')
    # Sync: the Tab 1 progress-box button is called "Sync progress" in the copy above, so it is labelled that way
    rep('data-cts-sync aria-haspopup="dialog">Sync across devices<span class="cts-sync-dot" aria-hidden="true"></span></button>',
        'data-cts-sync aria-haspopup="dialog">Sync progress<span class="cts-sync-dot" aria-hidden="true"></span></button>')
    # [14] Era 6 Gospel harmony table: the visually hidden caption is absolutely positioned, so its scroll container needs position: relative
    rep('<div class="mt-3 overflow-x-auto a11y-scroll" tabindex="0" role="region" aria-label="Gospel harmony table">',
        '<div class="relative mt-3 overflow-x-auto a11y-scroll" tabindex="0" role="region" aria-label="Gospel harmony table">')
