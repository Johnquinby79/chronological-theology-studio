# Credits & Licenses and Privacy (2026-12-13, John [pt248u] copyright audit). Staging only until CREDITS_PRIVACY_LIVE = True in tools/build_preview.py.
# John's placement (2026-12-13): the full Credits & Licenses AND Privacy text sit together at the very bottom of the 5. References & Tools tab (one block, no separate page).
# Small "Credits & Privacy" links jump there from the footer (new, after the </main> and its noscript summary) and from beside the Sync sign-in blurb; #credits / #privacy in the address also jump there. The page header is untouched. No cookies, ads or analytics are claimed beyond what
# tools/credits_privacy_test.py verifies in the page source.
import html, json, re
SEFARIA = json.loads(r'''[{"title":"William Davidson Edition - English","license":"CC-BY-NC","source":"https://korenpub.com/collections/the-noe-edition-koren-talmud-bavli-1","refs":["Babylonian Talmud, Bava Batra 14b","Babylonian Talmud, Bava Batra 15a","Babylonian Talmud, Bava Batra 4a","Babylonian Talmud, Berakhot 10a","Babylonian Talmud, Berakhot 31a","Babylonian Talmud, Chagigah 15a","Babylonian Talmud, Chullin 91b","Babylonian Talmud, Makkot 24a","Babylonian Talmud, Megillah 31a","Babylonian Talmud, Megillah 7a","Babylonian Talmud, Megillah 9a","Babylonian Talmud, Nedarim 32b","Babylonian Talmud, Sanhedrin 21b","Babylonian Talmud, Sanhedrin 92b","Babylonian Talmud, Shabbat 13b","Babylonian Talmud, Shabbat 21b","Babylonian Talmud, Shabbat 30b","Babylonian Talmud, Shabbat 56a","Babylonian Talmud, Taanit 5a","Babylonian Talmud, Yoma 9b","Mishnah Berakhot 1:1","Mishnah Berakhot 2:2","Mishnah Chagigah 2:1","Mishnah Makkot 3:10","Mishnah Nazir 6:8","Mishnah Sanhedrin 10:1","Mishnah Sanhedrin 2:3","Mishnah Sanhedrin 2:4","Mishnah Sotah 1:8","Mishnah Sotah 9:15","Mishnah Sukkah 5:4","Mishnah Taanit 2:1","Mishnah Taanit 2:4","Mishnah Taanit 4:6","Mishnah Tamid 7:4"]},{"title":"Mishnah Yomit by Dr. Joshua Kulp","license":"CC-BY","source":"http://learn.conservativeyeshiva.org/mishnah/","refs":["Mishnah Avot 5:16","Mishnah Berakhot 2:2","Mishnah Bikkurim 3:4","Mishnah Eduyot 2:10","Mishnah Eduyot 8:7","Mishnah Kelim 1:9","Mishnah Tamid 7:4","Mishnah Yadayim 3:5","Mishnah, Pirkei Avot 1:17","Mishnah, Pirkei Avot 5:19"]},{"title":"The Mishna with Obadiah Bartenura by Rabbi Shraga Silverstein","license":"CC-BY","source":"http://www.sefaria.org/shraga-silverstein","refs":["Mishnah Berakhot 1:1","Mishnah Berakhot 2:2"]},{"title":"Sefaria Community Translation","license":"CC0","source":"https://www.sefaria.org","refs":["Mishnah Eduyot 2:10","Mishnah Eduyot 8:7"]},{"title":"Daf Shevui","license":"CC0","source":"http://learn.conservativeyeshiva.org/daf-shevui/","refs":["Babylonian Talmud, Megillah 31a"]},{"title":"The Judaica Press complete Tanach with Rashi, translated by A. J. Rosenberg","license":"CC-BY","source":"https://www.nli.org.il/en/items/NNL_ALEPH990019164710205171/NLI","refs":["Rashi on Isaiah 53:3"]},{"title":"Open Mishnah","license":"CC-BY-SA","source":"http://en.wikisource.org/wiki/Mishnah","refs":["Mishnah Berakhot 2:2"]},{"title":"The Targum of Jonathan ben Uzziel, trans. J. W. Etheridge, London, 1862","license":"Public Domain","source":"http://targum.info/targumic-texts/pentateuchal-targumim/","refs":["Targum Jonathan on Genesis 5:24"]}]''')
SEF_QUOTING = 56
SEF_PARAPHRASE = 25
E = html.escape
NLT = 'Scripture quotations marked (NLT) are taken from the Holy Bible, New Living Translation, copyright © 1996, 2004, 2015 by Tyndale House Ministries. Used by permission. All rights reserved.'
CCC = ('Excerpts from the English translation of the Catechism of the Catholic Church for use in the United States of America Copyright © 1994, United States Catholic Conference, Inc. -- Libreria Editrice Vaticana. '
       'Used with Permission. English translation of the Catechism of the Catholic Church: Modifications from the Editio Typica copyright © 1997, United States Conference of Catholic Bishops—Libreria Editrice Vaticana.')
BSB = ('The Holy Bible, Berean Standard Bible, BSB is produced in cooperation with Bible Hub, Discovery Bible, unfoldingWord, Bible Aquifer, OpenBible.com, and the Berean Bible Translation Committee. '
       'This text of God’s Word has been dedicated to the public domain.')
MIT = ('Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: '
       'The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. '
       'THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. '
       'IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.')
LIC = {'CC-BY-NC': 'CC BY-NC', 'CC-BY': 'CC BY', 'CC0': 'CC0', 'CC-BY-SA': 'CC BY-SA', 'Public Domain': 'public domain'}
def a(url, label): return '<a href="%s" target="_blank" rel="noopener">%s<span class="sr-only"> (opens in a new tab)</span></a>' % (E(url, quote=True), label)
def sefaria_html():
    out = ''
    for g in SEFARIA:
        out += '<li><strong>%s</strong> (%s; %s): %s.</li>' % (E(g['title']), LIC.get(g['license'], E(g['license'])), a(g['source'], 'source'), E('; '.join(g['refs'])))
    return out
CSS = r'''
    /* Credits & Licenses and Privacy (tools/credits_privacy.py) */
    .cp-foot { max-width: 80rem; margin: 2.5rem auto 0; padding: 1rem 1rem 2rem; border-top: 1px solid #d6d3d1; font-size: 0.8125rem; line-height: 1.5; color: #44403c; text-align: center; }
    .cp-foot p { margin: 0; }
    .cp-link { display: inline; min-height: 24px; padding: 0.2rem 0.25rem; border: 0; background: none; color: #0c4a6e; font: inherit; text-decoration: underline; cursor: pointer; }
    .cp-link:hover { color: #082f49; }
    .cp-link:focus-visible { outline: 3px solid #1d4ed8; outline-offset: 2px; }
    #cpWrap { scroll-margin-top: 150px; margin-top: 1.5rem; padding: 1.25rem; border: 1px solid #e7e5e4; border-radius: 1rem; background: #fff; color: #1c1917; font-size: 0.875rem; line-height: 1.55; box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05); }
    #cpWrap:focus { outline: none; }
    #cpWrap section { scroll-margin-top: 150px; }
    #cpWrap h2 { margin: 0 0 0.25rem; font-family: Newsreader, Georgia, serif; font-size: 1.5rem; font-weight: 600; }
    #cpWrap h3 { margin: 1.25rem 0 0.35rem; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #78350f; }
    #cpWrap ul { margin: 0; padding-left: 1.1rem; list-style: disc; }
    #cpWrap li { margin: 0.35rem 0; }
    #cpWrap a { color: #0c4a6e; text-decoration: underline; }
    #cpWrap details { margin: 0.4rem 0; padding: 0.4rem 0.6rem; border: 1px solid #e7e5e4; border-radius: 0.5rem; background: #fafaf9; }
    #cpWrap summary { cursor: pointer; font-weight: 600; }
    #cpWrap .cp-privacy { margin-top: 1.75rem; padding-top: 1.25rem; border-top: 2px solid #e7e5e4; }
    .cp-notice { margin: 0.4rem 0; padding: 0.55rem 0.7rem; border-left: 3px solid #b45309; background: #fffbeb; font-size: 0.8125rem; }
    .cp-small { font-size: 0.78rem; color: #44403c; }
    .cts-sync-privacy.cp-sync { margin-top: 0.3rem; }
'''
def credits_html():
    return ('<section id="cpCredits" aria-labelledby="cpCreditsH">\n'
      '<h2 id="cpCreditsH">Credits &amp; Licenses</h2>\n'
      '<p>Theology Timeline Studio is a free, non-commercial Bible study. This is where each outside text, sound and tool comes from. Everything else is original work.</p>\n'
      '<p class="cp-notice"><strong>© 2026 John N. Quinby. Original text all rights reserved.</strong> Third-party material below keeps its own license.</p>\n'
      '<h3>Scripture</h3><ul>\n'
      '<li><strong>Berean Standard Bible (BSB)</strong>, the 66 books in the in-site reader and in quotations. Public domain. ' + E(BSB) + ' Source: ' + a('https://berean.bible/terms.htm', 'berean.bible/terms.htm') + '.</li>\n'
      '<li><strong>World English Bible (WEB)</strong>, 1–2 Maccabees and Wisdom of Solomon (deuterocanonical). Public domain, unmodified text from ' + a('https://ebible.org/eng-web/copyright.htm', 'eBible.org') + '. “World English Bible” is a trademark of eBible.org.</li>\n'
      '<li><strong>1 Enoch</strong> (extra-canonical): R. H. Charles, <em>The Book of Enoch</em> (SPCK, 1917). <strong>2 Enoch</strong> (extra-canonical): W. R. Morfill, edited by R. H. Charles, <em>The Book of the Secrets of Enoch</em> (1896), as reprinted in R. H. Platt, <em>The Forgotten Books of Eden</em> (1926). Public domain; text from ' + a('https://sacred-texts.com/', 'sacred-texts.com') + '.</li>\n'
      '<li><strong>New Living Translation (NLT).</strong> Short NLT phrases appear in translation notes and in the Study Guide, always marked NLT. Full NLT readings open on Bible Gateway.</li>\n'
      '</ul><p class="cp-notice">' + E(NLT) + '</p>\n'
      '<ul><li><strong>New Revised Standard Version Updated Edition (NRSVUE).</strong> No NRSVUE text is reproduced here; deuterocanonical links open it on Bible Gateway. Bible Gateway is run by HarperCollins Christian Publishing, and this studio is not affiliated with it, Tyndale or the National Council of Churches.</li></ul>\n'
      '<h3>Church, Jewish and historical sources</h3><ul>\n'
      '<li><strong>Catechism of the Catholic Church</strong>: brief excerpts, each cited by paragraph.</li></ul>\n'
      '<p class="cp-notice">' + E(CCC) + '</p>\n'
      '<ul>\n'
      '<li><strong>The Orthodox Faith</strong> by Fr. Thomas Hopko (Orthodox Church in America, ' + a('https://www.oca.org/orthodoxy/the-orthodox-faith', 'oca.org') + '): short quotations of ten words or fewer and paraphrases, each cited to its page. © Orthodox Church in America, all rights reserved.</li>\n'
      '<li><strong>Jewish sources via ' + a('https://www.sefaria.org/', 'Sefaria') + '.</strong> Each English version below was identified by matching the quoted words against the versions Sefaria lists for that passage. Other Jewish-source notes (' + str(SEF_PARAPHRASE) + ') are our own paraphrases that cite the passage. Texts under CC BY-NC are used here non-commercially, with credit.\n'
      '<details><summary>English versions used (' + str(SEF_QUOTING) + ' quoted passages)</summary><ul>' + sefaria_html() + '</ul></details></li>\n'
      '<li><strong>Public-domain documents</strong>: Strong’s Hebrew and Greek lexicons (James Strong, 1890); the Westminster Confession of Faith (1646; text from opc.org); the Thirty-Nine Articles (1571) and the Methodist Articles of Religion (1784); the Augsburg Confession as published at bookofconcord.org; Matthew Henry’s Concise Commentary; Jamieson, Fausset and Brown’s Commentary (1871); Josephus’s <em>Antiquities</em> in William Whiston’s 1737 translation (linked at sacred-texts.com). </li>\n'
      '</ul>\n'
      '<h3>Audio</h3><ul>\n'
      '<li><strong>Bible chapter audio</strong>: the Berean Standard Bible read by Jordan Gilbert, Barry Hays and Bob Souer, streamed from ' + a('https://openbible.com/audio/', 'openbible.com') + '. Public domain.</li>\n'
      '<li><strong>Study narration</strong> (era lessons, key words, Red Threads, tradition views): computer-generated Microsoft neural voices (Brian and Emma), made with the open-source edge-tts tool. These are not human recordings. Microsoft has not published separate license terms for audio made this way, so it is used only in this free, non-commercial study.</li>\n'
      '</ul>\n'
      '<h3>Fonts, code and icons</h3><ul>\n'
      '<li><strong>Inter</strong> (Copyright © 2016 The Inter Project Authors) and <strong>Newsreader</strong> (Copyright © 2020 The Newsreader Project Authors), SIL Open Font License 1.1, loaded from Google Fonts. ' + a('https://scripts.sil.org/OFL', 'OFL text') + '.</li>\n'
      '<li><strong>Tailwind CSS</strong> v3.4.17, MIT License, Copyright © Tailwind Labs, Inc.</li>\n'
      '<li><strong>supabase-js</strong> v2.49.4, MIT License, Copyright © 2020 Supabase (loaded from jsDelivr, used for optional sync).</li>\n'
      '<li><strong>Heroicons</strong> v1 (the open-book icon), MIT License, Copyright © 2020 Refactoring UI Inc.</li>\n'
      '</ul>\n'
      '<details><summary>MIT License text (Tailwind CSS, supabase-js, Heroicons)</summary><p class="cp-small">' + E(MIT) + '</p></details>\n'
      '<p class="cp-small">Think something here is used wrongly? Use the <strong>Report a possible error</strong> link at the top of the page and say what and where.</p>\n'
      '</section>\n')
def privacy_html():
    return ('<section id="cpPrivacy" class="cp-privacy" aria-labelledby="cpPrivacyH">\n'
      '<h2 id="cpPrivacyH">Privacy</h2>\n'
      '<p class="cp-small">Last updated December 13, 2026. This is a free study with no ads. The site sets no cookies of its own and runs no analytics or advertising scripts. Your reading progress and settings stay in your browser unless you turn on sync.</p>\n'
      '<ul>\n'
      '<li><strong>Sync (optional).</strong> If you sign in, your email address, your saved progress (completed readings, quiz answers, reader position, canon and audio choices) and your yes/no choice about occasional updates are stored with Supabase, our hosted database. We use them to email you a sign-in link, sync your progress and, only if you ticked the box, send occasional updates. We never sell or share them. Your personal Groq key, if you add one, is never synced. To have your sync record deleted, ask through the Report a possible error form.</li>\n'
      '<li><strong>Feedback form.</strong> <em>Report a possible error</em> opens a Google Form. It collects what you type and, if you choose, an email address, which is used only to reply to you. Google’s privacy policy applies to the form.</li>\n'
      '<li><strong>Study Guide AI.</strong> When you ask the live AI a question, the question you type, your canon setting, the era or reading you have open and a few short excerpts from this site are sent through this site’s relay on Vercel to Groq, an AI provider, which writes the answer. Please do not type personal details. If you use your own Groq key, it is sent only with that question and is not stored or logged. The relay limits daily questions using a salted, hashed form of your IP address, kept in memory only. Questions and answers may be saved in a private log, without your IP address or email, so we can review answer quality. Logging may be switched on or off over time. Answers are AI-generated and can be wrong, so check them against Scripture.</li>\n'
      '<li><strong>Google Fonts and other services.</strong> Your browser requests fonts from Google, the sync library from jsDelivr, and chapter audio from openbible.com, so those services see your IP address and browser details. The site is hosted on GitHub Pages and the AI relay on Vercel, which may keep standard server logs. If you open the studio inside our Google Site, Google’s own cookies and policies apply to that page.</li>\n'
      '</ul>\n'
      '</section>\n')
def block_html():
    return ('        <div id="cpWrap" tabindex="-1" role="region" aria-label="Credits, licenses and privacy">\n' + credits_html() + privacy_html() + '        </div>\n')
def footer_html():
    return ('  <footer class="cp-foot" id="cpFoot"><p>© 2026 John N. Quinby. Original text all rights reserved. · <button type="button" class="cp-link" data-cp-go="cpCredits">Credits &amp; Privacy</button></p></footer>\n')
JS = r'''
    // ---- Credits & Licenses and Privacy: links jump to the bottom of 5. References & Tools (tools/credits_privacy.py)
    (function () {
      function jump(id) {
        try { const ov = document.querySelector('.cts-sync-overlay'); if (ov && !ov.hidden) ov.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); if (ov && !ov.hidden) { ov.hidden = true; document.documentElement.classList.remove('cts-sync-lock'); } } catch (e) { /* the jump still works */ }
        if (typeof goToTab === 'function' && !(state && state.activeTab === 'glossary')) goToTab('glossary');
        setTimeout(() => {
          const t = document.getElementById(id) || document.getElementById('cpWrap'); if (!t) return;
          t.scrollIntoView({ behavior: ttsMotion(), block: 'start' });
          const w = document.getElementById('cpWrap'); if (w) w.focus({ preventScroll: true });
        }, 60);
      }
      document.addEventListener('click', (e) => { const g = e.target.closest('[data-cp-go]'); if (g) { e.preventDefault(); jump(g.dataset.cpGo); } });
      function route() { const h = String(location.hash || '').toLowerCase(); if (h === '#credits') jump('cpCredits'); else if (h === '#privacy') jump('cpPrivacy'); }
      window.addEventListener('hashchange', route); setTimeout(route, 250);
      // a small link under the Sync sign-in blurb (the sign-in box is built by tools/sync.js; its blurb text is rewritten, so the link is a sibling, not a child)
      function addSyncLink() {
        const p = document.getElementById('ctsSyncPrivacy'); if (!p || document.getElementById('ctsSyncCp')) return !!p;
        const q = document.createElement('p'); q.id = 'ctsSyncCp'; q.className = 'cts-sync-privacy cp-sync';
        q.innerHTML = '<button type="button" class="cp-link" data-cp-go="cpPrivacy">Credits &amp; Privacy</button>';
        p.parentNode.insertBefore(q, p.nextSibling); return true;
      }
      if (!addSyncLink()) { const mo = new MutationObserver(() => { if (addSyncLink()) mo.disconnect(); }); mo.observe(document.body, { childList: true, subtree: true }); }
    })();
'''
def apply(s):
    def rep(old, new, count=1):
        nonlocal s
        assert s.count(old) == count, ('credits_privacy', old[:90], s.count(old))
        s = s.replace(old, new)
    # after the <noscript> summary that follows </main> (the SEO test expects the summary right after </main>)
    m = s.index('  </main>\n'); n = s.index('</noscript>\n', m) + len('</noscript>\n')
    s = s[:n] + '\n' + footer_html() + s[n:]
    rep('  </style>\n  <script>function ttsMotion()', CSS + '  </style>\n  <script>function ttsMotion()')
    end = '  </' + 'script>\n</body>'
    rep(end, JS + end)
    # the very bottom of the 5. References & Tools tab: after its last card, inside <section id="view-glossary">
    v = s.index('<section id="view-glossary"')
    e = s.index('</section>', v)
    s = s[:e].rstrip(' ') + block_html() + '    ' + s[e:]
    return s
