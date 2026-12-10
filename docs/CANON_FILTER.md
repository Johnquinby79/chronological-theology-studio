# Canon filter ("Your canon"), STAGING ONLY

Status: on the staging page [`/preview/`](https://johnquinby79.github.io/chronological-theology-studio/preview/) only, for John to try. The live `index.html` is unchanged. The live build (`python3 tools/build_preview.py --live`) does not include the filter.

## What it does
- A **Your canon** picker in **Start Here** and beside the **Canon Key** in **1. Timeline & Reading Plan → Reading Blocks**. Both pickers show the same setting.
- Choices, in this order: **Protestant (66 books)**, **Catholic (66 + the deuterocanonical books)**, **Eastern Orthodox** (the Catholic books + 1 Esdras, 3 Maccabees, Prayer of Manasseh, Psalm 151; 4 Maccabees as an appendix), **Ethiopian Orthodox** (adds 1 Enoch, Jubilees and other books), **Show everything**. The default is **Show everything**. The choice is saved in its own `localStorage` key, `cts-canon-v1`, so saved progress and progress backups are not changed.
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
| Reading blocks (timeline, Go Deeper block list, prompt builder) | 7 | 1 Enoch: e1-2 (1 Enoch 1–108), eb-3 (Second Temple Literature: 1 Enoch, Dead Sea Scrolls); 2 Enoch: e1-3; 3 Enoch: e7-5; 1 Maccabees: eb-5; 2 Maccabees: eb-6; Wisdom: eb-7 |
| Go Deeper items | 39 | 1 Enoch 5, 1 Maccabees 10, 2 Maccabees 10, Wisdom 11, 3 Enoch 3 |
| Comprehension Check | 6 | 1 Maccabees 2 (ebq01, ebq02), 2 Maccabees 1 (ebq03), Wisdom 1 (ebq04), 1 Enoch 1 (ebq05), 3 Enoch 1 (e7q20) |
| Key Word Studies | 1 line | 1 Maccabees 4:59 line in Bridge word w02 (Enkainia); the word itself stays |
| Think It Through | 1 guide + 2 items | era-bridge-t0 (its question rests on 1 Maccabees) and its two 1 Maccabees items |
| Red Threads nodes | 3 | "Maccabees & 1 Enoch" (1 Enoch), "1 Enoch (300 BCE–1st c. CE)" (1 Enoch), "3 Enoch (5th–6th c. CE)" (3 Enoch) |

Left visible on purpose (passing mentions; no quotation from the book):
- era-5-t0, Traditions: the USCCB introduction's statement that the Greek additions to Esther name God (tagged "deuterocanonical" because it describes them). The Church of England Article VI item beside it also stays.
- Red Threads node "Maccabees & Herod" (history) and "2 Peter 2:4; Jude 14–15" (Protestant Scripture).
- Comprehension Check qz07 (Era 1) and e7q19 (Era 7): both ask about Jude 14–15, and their explanations say in passing that Jude's words match 1 Enoch 1:9 (qz07 also links the R. H. Charles 1 Enoch translation as its source). They stay in every setting.
- Untagged tradition statements about a book's canon status (Catechism, OCA, Thirty-Nine Articles, Westminster, Augsburg Apology, United Methodist Articles) sit inside the Maccabees and Wisdom blocks and hide with them; the Josephus and Talmud history in the 400-Year Context blocks always stays.

## Counts per setting (tools/canon_test.py, desktop and mobile identical)
See the CHANGELOG entry for the run. In Show everything mode every existing test count is unchanged.

| Setting | Tracked readings | Go Deeper items shown (all levels open) | Tagged Go Deeper items | Think It Through guides | Comprehension Check questions (Bridge / Era 7) | Red Threads nodes | Tag badges in Protestant-only places |
|---|---|---|---|---|---|---|---|
| Protestant | 49 | 1374 | 0 | 15 | 144 (1 / 19) | 33 | 0 |
| Catholic | 49 | 1423 | 31 | 16 | 148 (5 / 19) | 33 | n/a |
| Eastern Orthodox | 49 | 1423 | 31 | 16 | 148 (5 / 19) | 33 | n/a |
| Ethiopian Orthodox | 51 | 1415 | 16 | 15 | 146 (3 / 19) | 35 | n/a |
| Show everything | 53 | 1467 | 39 | 16 | 150 (6 / 20) | 36 | n/a |

## Items for John's decision (content not changed)
1. **eb-3 "Second Temple Literature (1 Enoch, Dead Sea Scrolls)"** is one block, so its Dead Sea Scrolls history hides with 1 Enoch in the Protestant and Catholic/Orthodox settings. Proposal: split it into a 400-Year Context block on the Dead Sea Scrolls (always shown) and a 1 Enoch reading block.
2. **ebq05** is tagged "Extra-canonical (1 Enoch)" but asks about Jude 14–15, which is in every canon. It is hidden where 1 Enoch is not in the canon. Proposal: either relabel it as a Jude question (then show it everywhere) or keep it with 1 Enoch.
3. **e1-2 (1 Enoch 1–108)** also holds Genesis, Jude and Hebrews items; they hide with the block. Similar Jude material is in Era 7 (e7-4b), where only the 1 Enoch item hides.
4. **era-bridge-t0** (Think It Through for the Bridge) rests on 1 Maccabees, so the Bridge shows a note instead of a guide in the Protestant and Ethiopian settings. Proposal: add a second Bridge guide built on Protestant Scripture and history.
5. **Red Threads "Maccabees & 1 Enoch"** mixes history (the Maccabean period) with 1 Enoch; it hides where 1 Enoch is not in the canon. Proposal: reword it as history only, or split it.
6. **Names that mention Enoch stay in every setting**: the thread "Enoch, Apocalyptic & Cosmic Conflict" (name, tagline, core question, spotlight "Why 1 Enoch Matters for Your Plan"), the Era 1 seminar title "Genesis, 1–2 Enoch & Job", and era overview and seminar tradition text. In the Protestant setting the thread keeps its Genesis, Daniel, 2 Peter/Jude and Revelation nodes. Decide whether these names should change by setting.
7. **Ethiopian setting hides 1–2 Maccabees**, because the Ethiopian Meqabyan are different books (Cowley 1974). Confirm this is the behavior you want.
8. **qz07 and e7q19** mention 1 Enoch in their explanations and stay visible in the Protestant setting. Decide whether that note should be dropped in settings without 1 Enoch.
9. **Canon Key legend** still lists all four tags in every setting (it explains the badges). Decide whether to trim it by setting.

## Files
- `tools/canon_ui.js`: picker, canon lists, runtime filter.
- `tools/canon_build.py`: build-time tagging, checks and staging-only patches; called from `tools/build_preview.py` only when `--live` is not given.
- `tools/canon_test.py`: every setting on desktop and mobile.
