# Canon filter ("Your canon")

**Live since 2026-12-10 (John approved [pt63u]).** Both builds (`tools/build_preview.py` for staging and `--live` for the live root) include the canon filter. The notes below that say "staging only" describe the rounds before the live release.

Status: on the staging page [`/preview/`](https://theologytimeline.com/preview/) only, for John to try. The live `index.html` is unchanged. The live build (`python3 tools/build_preview.py --live`) does not include the filter.

## What it does
- A **Your canon** picker in **Start Here** and beside the **Canon Key** in **1. Timeline & Reading Plan → Reading Blocks**. Both pickers show the same setting.
- Choices, in this order: **Protestant (66 books)**, **Catholic (66 + the deuterocanonical books)**, **Eastern Orthodox** (the Catholic books + 1 Esdras, 3 Maccabees, Prayer of Manasseh, Psalm 151; 4 Maccabees as an appendix), **Ethiopian Orthodox** (adds 1 Enoch, Jubilees and other books), **Show everything**. **Protestant is the primary setting and the default for new visitors** (changed 2026-12-10; it was Show everything). A saved choice always wins: anyone who already picked a setting keeps it, and an unrecognised saved value falls back to Protestant. The choice is saved in its own `localStorage` key, `cts-canon-v1`, so saved progress and progress backups are not changed.
- The **Canon Key** legend beside the Reading Blocks shows only the badges that apply to the chosen setting: Protestant Canon (66) and 400-Yr Context always; Extra-Canonical only where a 1, 2 or 3 Enoch reading is shown; Deuterocanonical only where a deuterocanonical reading is shown.
- The setting hides readings and quoted passages from books outside the chosen canon. It never hides history: the 400-Year Context blocks (Persian, Greek and Roman periods, Herod and the Second Temple) and every era's history text stay visible in every setting. 2 Enoch and 3 Enoch are in no church's canon, so they appear only under **Show everything**. The wording ranks no tradition.
- Saved progress is kept. Statuses for hidden readings stay saved and return when the reading is shown again. The progress bar, era counts, Comprehension Check totals and Red Threads milestone counts follow the chosen canon.

## Canon lists and sources
Ids are the ones used in `tools/canon_ui.js`. Every canon includes the 66 books of the Protestant Bible; the lists below are what each adds to the Old Testament. The page acts only on the books it links or quotes: 1 Enoch (`1en`), 2 Enoch (`2en`), 3 Enoch (`3en`), 1 Maccabees (`1mac`), 2 Maccabees (`2mac`) and Wisdom of Solomon (`wis`).

| Canon | Adds to the 66 | Books on this site shown |
|---|---|---|
| Protestant | none | none of the six |
| Catholic | Tobit, Judith, the Greek additions to Esther, 1 and 2 Maccabees, Wisdom, Sirach, Baruch (with the Letter of Jeremiah as Baruch 6), the Greek additions to Daniel | 1 Maccabees, 2 Maccabees, Wisdom |
| Eastern Orthodox | the Catholic books + 1 Esdras, 3 Maccabees, Prayer of Manasseh, Psalm 151; 4 Maccabees as an appendix | 1 Maccabees, 2 Maccabees, Wisdom |
| Ethiopian Orthodox | 1 Enoch, Jubilees, Tobit, Judith, Greek Esther, Wisdom, Sirach, Baruch and the rest of Jeremiah, the rest of Daniel, 1 Esdras, 4 Ezra (Ezra Apocalypse), Prayer of Manasseh, Psalm 151, and the three books of Meqabyan | 1 Enoch, Wisdom |
| Show everything | everything on the site | all six, including 2 Enoch and 3 Enoch |

Sources:
- **Protestant**: Westminster Confession of Faith 1.2–1.3 (lists the 39 + 27 books; "The books commonly called Apocrypha … are no part of the canon"). https://www.opc.org/wcf.html
- **Catholic**: Catechism of the Catholic Church 120 (46 Old Testament books including Tobit, Judith, 1 and 2 Maccabees, Wisdom, Sirach, Baruch; 27 New Testament). https://www.vatican.va/archive/ENG0015/__PR.HTM. The Greek parts of Esther and Daniel are included in Catholic Bibles as parts of those books (see the USCCB NABRE introductions).
- **Eastern Orthodox**: Orthodox Church in America, Q&A "Canon of Scripture" (Tobit, Judith, the longer Esther and Daniel, the books of Maccabees, Wisdom, Sirach, Baruch and the Prayer of Manasseh "are considered by the Orthodox to be fully part of the Old Testament"), https://www.oca.org/questions/scripture/canon-of-scripture; OCA, *The Orthodox Faith* vol. I, Old Testament: Wisdom (Prayer of Manasseh "for the Orthodox is part of the Bible"), https://www.oca.org/orthodoxy/the-orthodox-faith/doctrine-scripture/old-testament/wisdom; American Bible Society, "The Old Testament in Christian Bibles" chart (1 Esdras, 3 Maccabees, Prayer of Manasseh, Psalm 151 in Orthodox Bibles; 4 Maccabees as an appendix), https://www.americanbible.org/engage/bible-resources/articles/the-old-testament-in-christian-bibles-chart/; OrthodoxWiki, "Old Testament Canon". Orthodox churches do not all print the same list; 4 Maccabees is usually an appendix.
- **Ethiopian Orthodox**: Ethiopian Orthodox Tewahedo Church, "The Canonical Books", https://www.ethiopianorthodox.org/english/canonical/books.html (lists Enoch and "Jublee"); R. W. Cowley, "The Biblical Canon of the Ethiopian Orthodox Church Today", *Ostkirchliche Studien* 23 (1974) 318–323 (the narrower canon includes Enoch, Jubilees, Wisdom, 1 Esdras, Ezra Apocalypse, Judith, Tobit, Ecclesiasticus, Baruch, the rest of Jeremiah and Daniel, and two books of "Maccabees"; note 5: the Ethiopian Meqabyan "are not the same as any of the 4 LXX books of Maccabees"; Psalm 151 is in the Ethiopian Psalter and the Prayer of Manasseh follows 2 Chronicles 33); Wikipedia, "Biblical canon", comparison table (Ethiopian column: 1–2 Maccabees no, Meqabyan yes, 1 Enoch yes, Jubilees yes). Because the Meqabyan are different works, the 1–2 Maccabees readings are hidden in the Ethiopian setting, and the page says why.
- **2 Enoch and 3 Enoch**: not in the canon of any church (Wikipedia, "Biblical canon", comparison table), so shown only under Show everything.

## What is tagged (staging build)
Tagging is done in `tools/canon_build.py` at build time. Each tagged item gets a book id (`bk`). The book is worked out from the item's text, Scripture references and source, and the build stops if a tagged item names no single book, if a tagged reading block or an Enoch Red Threads node has no book, or if a listed exception no longer matches.

| Where | Tagged items | By book |
|---|---|---|
| Reading blocks (timeline, Go Deeper block list, prompt builder) | 7 | 1 Enoch: e1-2 (1 Enoch 1–108), eb-3 (now "1 Enoch (Second Temple Literature)"; the Dead Sea Scrolls history moved to eb-3a, which is untagged); 2 Enoch: e1-3; 3 Enoch: e7-5; 1 Maccabees: eb-5; 2 Maccabees: eb-6; Wisdom: eb-7 |
| Go Deeper items | 39 | 1 Enoch 5, 1 Maccabees 10, 2 Maccabees 10, Wisdom 11, 3 Enoch 3 |
| Comprehension Check | 5 | 1 Maccabees 2 (ebq01, ebq02), 2 Maccabees 1 (ebq03), Wisdom 1 (ebq04), 3 Enoch 1 (e7q20). ebq05 is now an untagged Jude 14–15 question |
| Key Word Studies | 1 line | 1 Maccabees 4:59 line in Bridge word w02 (Enkainia); the word itself stays |
| Think It Through | 1 guide + 2 items | era-bridge-t0 (its question rests on 1 Maccabees) and its two 1 Maccabees items |
| Red Threads nodes | 3 | "1 Enoch" (the 1 Enoch half of the old "Maccabees & 1 Enoch" node), "1 Enoch (300 BCE–1st c. CE)" (1 Enoch), "3 Enoch (5th–6th c. CE)" (3 Enoch) |

Left visible on purpose (passing mentions; no quotation from the book):
- era-5-t0, Traditions: the USCCB introduction's statement that the Greek additions to Esther name God (tagged "deuterocanonical" because it describes them). The Church of England Article VI item beside it also stays.
- Red Threads node "Maccabees & Herod" (history) and "2 Peter 2:4; Jude 14–15" (Protestant Scripture).
- Comprehension Check qz07 (Era 1) and e7q19 (Era 7): both ask about Jude 14–15, and their explanations say in passing that Jude's words match 1 Enoch 1:9 (qz07 also links the R. H. Charles 1 Enoch translation as its source). They stay in every setting.
- Untagged tradition statements about a book's canon status (Catechism, OCA, Thirty-Nine Articles, Westminster, Augsburg Apology, United Methodist Articles) sit inside the Maccabees and Wisdom blocks and hide with them; the Josephus and Talmud history in the 400-Year Context blocks always stays.

## Changes of 2026-12-10 (second staging round; John approved [pt57u])
1. **Protestant is the default** for new visitors (see above). The picker note now says the studio starts with the Protestant canon, that the other settings add the books those traditions read, and that the setting is a display choice that makes no judgment about any tradition.
2. **eb-3 split.** The old block "Second Temple Literature (1 Enoch, Dead Sea Scrolls)" is now two blocks in the 400-Year Bridge:
   - **eb-3a "Dead Sea Scrolls (Second Temple Literature)"**: tagged 400-Yr Context, tracked in progress, shown in every setting. It holds the four Go Deeper items that were about the scrolls (the 1947 discovery; the Israel Antiquities Authority dating and languages; copies of every Hebrew Bible book except Esther; the group behind the sectarian scrolls, "believed by many to be the Essenes") in Observe (3) and Understand (1). Its block note reuses the existing Red Threads wording for "Dead Sea Scrolls & 2nd Temple". It has two Go Deeper levels because only those items existed; none were written.
   - **eb-3 "1 Enoch (Second Temple Literature)"**: unchanged id (saved progress for eb-3 stays on the 1 Enoch reading), still tagged Extra-Canonical, still filtered. It keeps its note, its link to the R. H. Charles translation and all other items.
   - Items were moved, not reworded. The build checks that no moved item mentions Enoch. A new eb-3a status starts as "Not started" for people who saved progress earlier.
3. **Red Threads node split.** "Maccabees & 1 Enoch" (Kingdom & Messianic Kingship thread) became "Maccabees" (always shown: "…Jews debate whether the Messiah will be a warrior king or priest.") and "1 Enoch" (filtered: "…Jews debate whether the Messiah will be a heavenly Son of Man."). The original sentence was divided at its commas; no claim was added.
4. **ebq05 relabelled.** "Extra-canonical (1 Enoch): " was removed from the question and its tag was dropped, so it reads "Jude 14–15 quotes a prophecy of Enoch. In it, who is the Lord coming with?" and shows in every setting. The question text does not quote 1 Enoch, and its explanation already says "Jude does not name the book the prophecy comes from; this site checks the words only as they appear in Jude", so no further note was added.
5. **Ethiopian setting** still hides 1–2 Maccabees, with the same explanation (the Ethiopian Meqabyan are different books; Cowley 1974).
6. **Second Bridge guide** (`era-bridge-t1`), untagged, shown in every setting, built only on Protestant-canon Scripture and history: five "what the text says", four "tension", seven tradition, four "what the text leaves open" and two "next step" items. Verification: [docs/verification/tit-bridge-t1-log.md](verification/tit-bridge-t1-log.md) (80 scripted checks, 0 failures; every passage opened in the NLT on Bible Gateway). Daniel 11 is described side by side: the historical reading (Catholic NABRE notes; Matthew Henry), Antiochus as a type of Antichrist (Jamieson, Fausset and Brown), and the final Antichrist from verse 5 (Tregelles, as reported by Jamieson, Fausset and Brown).
7. **Left as they are**, as asked: the passing Enoch mentions (qz07, e7q19, era-5-t0 Greek Esther), the Enoch headings and names, and the Jude questions.
8. **Canon Key legend** now follows the setting (see above).
9. **Test setup.** The existing click tests count the Show everything setting, so on the staging URL each now selects Show everything before the page loads (a `cts-canon-v1` init script, staging URLs only). `tools/canon_test.py` also checks that a new visitor starts on Protestant and that a saved choice wins.

## Counts per setting (tools/canon_test.py, desktop and mobile identical)
Before = first staging round (default Show everything, before these changes). After = now.

| Setting | Tracked readings | Go Deeper items shown (all levels open) | Tagged Go Deeper items | Think It Through guides | Comprehension Check questions (Bridge / Era 7) | Red Threads nodes |
|---|---|---|---|---|---|---|
| Protestant | 49 → 50 | 1374 → 1378 | 0 → 0 | 15 → 16 | 144 → 145 (1 → 2 / 19) | 33 → 34 |
| Catholic | 49 → 50 | 1423 → 1427 | 31 → 31 | 16 → 17 | 148 → 149 (5 → 6 / 19) | 33 → 34 |
| Eastern Orthodox | 49 → 50 | 1423 → 1427 | 31 → 31 | 16 → 17 | 148 → 149 (5 → 6 / 19) | 33 → 34 |
| Ethiopian Orthodox | 51 → 52 | 1415 → 1415 | 16 → 16 | 15 → 16 | 146 → 146 (3 / 19) | 35 → 36 |
| Show everything | 53 → 54 | 1467 → 1467 | 39 → 39 | 16 → 17 | 150 → 150 (6 / 20) | 36 → 37 |

Reasons for each change:
- **Tracked readings +1 in every setting**: the new Dead Sea Scrolls block, eb-3a, is a tracked 400-Yr Context block like eb-1, eb-2 and eb-4.
- **Go Deeper items +4 in Protestant, Catholic and Orthodox**: the four Dead Sea Scrolls items used to hide with the 1 Enoch block and now show. No change where 1 Enoch is shown (Ethiopian, Show everything): the items moved, none were added.
- **Think It Through guides +1 everywhere**: the new second Bridge guide (22 items; Protestant guide-item total 249 → 271, Show everything 268 → 290).
- **Comprehension Check +1 in Protestant, Catholic and Orthodox**: ebq05 (Jude 14–15) is no longer tagged and now shows. No change in Ethiopian and Show everything, where it already showed. In Show everything the number of tagged questions shown falls from 6 to 5.
- **Red Threads nodes +1 everywhere**: the old combined node became two. In Protestant, Catholic and Orthodox the history node now shows and only the 1 Enoch node is hidden.

Existing test totals (Show everything on staging; the live root is unchanged):

| Test | Before | After | Reason |
|---|---|---|---|
| gd_all_test | 1142 | 1162 | +20: ten checks for eb-3a on each of desktop and mobile. eb-3a has two Go Deeper levels (Observe, Understand), so the "levels" check now expects 2 for eb-3a and 5 for every other block |
| tit_test | 518 | 542 | +24: twelve checks for the new Bridge guide on each of desktop and mobile |
| think_quiz_test | 1384 | 1384 | no new or removed questions; ebq05 was relabelled in place |
| words_test | 620 | 620 | none |
| toggle_test | 173 desktop / 173 mobile | 173 / 173 | none (Era 1 only) |
| ui_test | no errors | no errors | none |
| live_test (staging) | 46 | 46 | none |
| live_test (live root) | 44 | 44 | none; `index.html` is byte-identical |

## Items for John's decision (content not changed)
Resolved in this round: the eb-3 split, the "Maccabees & 1 Enoch" node, ebq05, the Bridge guide for Protestant and Ethiopian settings, and the default setting. Still open:
1. **Names that mention Enoch stay in every setting**: the thread "Enoch, Apocalyptic & Cosmic Conflict" (name, tagline, core question, spotlight "Why 1 Enoch Matters for Your Plan"), the Era 1 seminar title "Genesis, 1–2 Enoch & Job", and era overview and seminar tradition text. In the Protestant setting the thread keeps its Genesis, Daniel, 2 Peter/Jude and Revelation nodes.
2. **e1-2 (1 Enoch 1–108)** also holds Genesis, Jude and Hebrews items; they hide with the block. Similar Jude material in Era 7 (e7-4b) hides only its 1 Enoch item.
3. **qz07 and e7q19** mention 1 Enoch in their explanations and stay visible in every setting.
4. **Ethiopian setting hides 1–2 Maccabees** because the Meqabyan are different books (Cowley 1974). Confirm this is wanted. In that setting the 1 Enoch reading keeps the "Extra-Canonical" badge, because the badges describe the site's tag, not a church's canon.
5. **The first Bridge guide** (era-bridge-t0) rests on 1 Maccabees, so it shows only where 1 Maccabees is in the canon (Catholic, Orthodox, Show everything). The second guide covers every setting. Do you want t0 reworded or kept as is?
6. **Protestant commentary sources** in the new guide (Matthew Henry; Jamieson, Fausset and Brown) are commentaries, not confessional statements; the Orthodox item is an OCA reflection, not a synodal statement. Replace them if you prefer official sources only.

## Files
- `tools/canon_ui.js`: picker, canon lists, runtime filter.
- `tools/canon_build.py`: build-time tagging, checks and staging-only patches; called from `tools/build_preview.py` only when `--live` is not given.
- `tools/canon_test.py`: every setting on desktop and mobile.
- `tools/canon_content.py`: the second Bridge guide (staging only). `tools/canon_verify_bridge_guide.py`: its checks and log, `docs/verification/tit-bridge-t1-log.md`.

## Changes of 2026-12-10 (third staging round, 1:00 PM CST)
- **Picker panels:** both "Your canon" pickers are indigo panels (background `#eef2ff`, outline `#c7d2fe`, left border 4px `#4f46e5`, label `#312e81`, select border `#4f46e5`). Indigo is not a canon badge colour. Contrast 10.22 / 9.19 / 15.99 / 5.62:1.
- **Pacing guide:** unchanged. The canon-filtered blocks e1-2, e1-3, eb-3, eb-5, eb-6, eb-7 and e7-5 all have `ch: 0`, and there is no per-block reading-time data, so every pacing figure is the same in all five settings (1189 chapters). canon_test compares each setting with Show everything and with a recomputation from the block data.
- **Key Word Studies:** "The text says" and "Translation notes" are collapsed by default (+/− buttons, `aria-expanded`, keyboard). "The text is silent" lines stay visible. The groups use `ws-group` classes, not `gd-branch-btn`.
- **Start Here:** order is "How to use this studio" list → Your canon picker → "Choose your canon, then begin." → "Begin with Era 1 →" (same button and handler).

## Pacing guide follows the canon (2026-12-10, fourth staging round)
| Block | Reading | Chapters counted | Source |
|---|---|---|---|
| e1-2 | 1 Enoch 1–108 | 108 | R. H. Charles, *The Book of Enoch* (1912): the 108-chapter division of Dillmann, followed by later scholars |
| eb-3 | 1 Enoch (Second Temple Literature) | 0 (no range given; would double-count e1-2) | — |
| e1-3 | 2 Enoch | 73 | F. I. Andersen in J. H. Charlesworth (ed.), *Old Testament Pseudepigrapha* 1 (1983): numbering continued to 73 for the Melchizedek chapters 69–73 (longer recension); shorter recension ends at 67 |
| e7-5 | 3 Enoch | 48 | H. Odeberg, *3 Enoch* (1928); P. Alexander in Charlesworth, *OTP* 1 (1983) ("3 Enoch contains 48 chapters") |
| eb-5 | 1 Maccabees 1–16 | 16 | NRSVUE on Bible Gateway (ch. 16 exists, ch. 17 is empty) |
| eb-6 | 2 Maccabees 1–15 | 15 | NRSVUE on Bible Gateway; Wikipedia "2 Maccabees" |
| eb-7 | Wisdom of Solomon 1–19 | 19 | NRSVUE on Bible Gateway |

Pacing totals (total chapters; 1-year / 6-month chapters a day): Protestant 1189 (3.3 / 6.5); Catholic 1239 (3.4 / 6.8); Eastern Orthodox 1239 (3.4 / 6.8); Ethiopian Orthodox 1316 (3.6 / 7.2); Show everything 1468 (4.0 / 8.1). Optional Bridge readings count in the pacing guide but not in progress.

## Live release (2026-12-10)
- The full canon-filter build went live: picker, Protestant default, the five fixes of the second round, indigo picker panels, collapsed word-study groups, Begin button below the picker, and canon-aware pacing.
- Search description (meta, og:description, twitter:description, JSON-LD) now ends "Readers can choose their canon: Protestant, Catholic, Orthodox, Ethiopian." (155 characters; title unchanged).
- The click tests (gd_all, think_quiz, words, tit, toggle, ui, live_test) now choose Show everything on the live root as well as on staging, because the live root defaults to Protestant; their counts stay comparable.

## Dead Sea Scrolls block (eb-3a) shown only under Show everything (2026-12-22, staging; John approved [t670u] "Do them all")
- No canon lists the Dead Sea Scrolls as Scripture, so eb-3a is now mapped in `CANON_BLOCK_BOOK` to the book id `dss`, which is in no canon list. `canonHas('dss')` is true only for Show everything.
- eb-3a is tagged Extra-Canonical (was 400-Yr Context). It is hidden, and left out of tracked readings, the progress bar, era counts, badges, site search, Scripture Search and Study Guide AI, in Protestant, Catholic, Eastern Orthodox and Ethiopian Orthodox. It shows and counts only under Show everything.
- Tracked readings: Protestant 50 to 49, Catholic 50 to 49, Eastern Orthodox 50 to 49, Ethiopian Orthodox 52 to 51, Show everything 54 (unchanged).
- The "Your canon" status line now lists "Dead Sea Scrolls" among the hidden readings in the four canon settings. Spanish and Portuguese translations of the three new status sentences are in `tools/i18n/es/dict_p2.json` and `tools/i18n/pt/dict_p2.json`.
- Saved progress for eb-3a is kept while the block is hidden, as for the other filtered blocks.
