# Era 5 Key Word Studies verification log

Audit trail for the Era 5 Key Word Studies pool in `preview/index.html` (source: `tools/content_words_era5.py`). Process: [docs/ACCURACY_STANDARD.md](../ACCURACY_STANDARD.md). Same standard as the translation notes in [era-5-log.md](era-5-log.md).

Witnesses: Berean Standard Bible and World English Bible (public domain) for “what the text says”; KJV, ASV, YLT and BSB as literal witnesses for translation notes; Strong’s Hebrew lexicon (verbatim quotations); Open Scriptures Hebrew Bible (WLC text) for the Hebrew form, aligned with the Berean interlinear.

## Summary

- Words in the pool: **10** (e5-1, Lamentations; Jeremiah 41–52: **1**; e5-2, Ezekiel: **1**; e5-3, Daniel: **3**; e5-4, Ezra 1–6; Zechariah; Esther: **3**; e5-5, Nehemiah; Malachi; Psalms 146–150: **2**). The Key Word Studies section is one pool per era; each word carries its reading block.
- Claim lines checked: **32** (23 text says, 1 text is silent, 8 translation notes).
- Mechanical checks: **202 / 202** pass, plus the overlap check below.
- Blind check (claim plus verse text only): **28** kept as drafted, **4** rewritten more narrowly and re-checked, **0** added during verification and checked, **0** whole lines cut.
- Mechanical stage: **0** lines were reworded because the mechanical quotation check did not find a quoted phrase in the cited verse.
- Cut from the words that were already on the page: **2** unsourced or interpretive claims (below). The words themselves were kept and re-verified.
- Overlap with Era 5 translation-note words (every Strong’s number used in a translation note in this era’s Go Deeper blocks or guides): **none**.
- Remaining in the preview with a non-SUPPORTED verdict: **0**.

Verdict key: SUPPORTED = matches the cited verse text in both BSB and WEB (translation notes: the quoted word is in each cited literal witness, and each NLT phrase is in the NLT verse). REWRITTEN = first-pass PARTIAL or UNSUPPORTED; narrowed to what the verses say, then re-checked. CUT = removed.

## Method notes

- **Selection.** A word is included only where the Hebrew carries range, wordplay, repetition or a link that an English rendering can hide, and where every statement could be checked. Candidates where the NLT already matches the literal reading and nothing is lost were not drafted.
- **Lexicon.** Every quotation from Strong’s is checked verbatim against the Strong’s Hebrew entry (definition, KJV usage or derivation fields).
- **Hebrew form.** The Hebrew shown for each word is the form in the cited verse in the Westminster Leningrad Codex (Open Scriptures Hebrew Bible), found by Strong’s number and aligned with the Berean interlinear.
- **Occurrence facts.** Statements such as “appears only in…” are counted from the interlinear Strong’s tagging and the WLC text (see each word’s fact checks below).
- **Archaic KJV guard.** Where a translation note cites a KJV word whose meaning has changed (subtil, savour, dress, perfect, hell), the line must say what the old word meant (“older spelling,” “means smell,” “tend or cultivate,” “means complete,” “world of the dead”), so the KJV is not read as a mistranslation.
- **Neutral wording.** Lines are scanned for judgmental words (wrong, mistranslation, hidden meaning, real meaning, scholars say, and similar). “Text is silent” lines state only that the cited passage does not say something, and the passage was searched for the relevant words.
- **NLT.** The NLT is quoted in short phrases only (a few words), fetched one verse at a time to confirm each phrase appears, and is not stored in this repository. Links open the NLT on Bible Gateway.
- **Blind check.** Each claim was re-read with only its text and the cited verse text (BSB and WEB; KJV, ASV, YLT, BSB and the NLT verse for translation notes). Anything doubtful was narrowed or cut.

## Cut or not carried over

| Source | Claim | Outcome |
|---|---|---|
| Bar Enash (original card) | The figure rides the clouds, “a divine prerogative,” and the phrase is “Jesus’ favorite self-designation in the Gospels.” | NARROWED: “a divine prerogative” is an interpretation, and “favorite self-designation” is an unsourced comparison. Kept: what Daniel 7:13–14 says, Ezekiel’s “Son of man,” and Jesus’ words in Mark 14:62, which quote the clouds of heaven. |
| Apokalypsis (original card) | “Literally an ‘unveiling’—pulling back the curtain on heaven’s perspective of earthly empires.” | MOVED: apokalypsis is a Greek word that does not occur in Era 5’s books (the Hebrew and Aramaic Old Testament). It is studied in the Era 8 pool at Revelation 1:1, where it occurs. This era studies the Aramaic words Daniel uses for “mystery” and “reveal” (Daniel 2:28). “Heaven’s perspective of earthly empires” is an interpretation and is not carried over. |
| ruach (“spirit / breath”) in Ezekiel 37 | (considered) | H7307 is already a translation-note word in this era. |
| mashiach in Daniel 9 | (considered) | H4899 is already a translation-note word in this era. |
| emunah (“faithfulness”) in Habakkuk 2:4 | (considered) | H530 is already a translation-note word in this era. |
| chesed | (considered) | Held back in this era’s translation notes for lack of a fuller lexicon, and studied in the Era 1 and Era 4 pools. |

## Words

### w01 · Bar Enash (Aramaic) (e5-3)

- Hebrew (WLC) in Daniel 7:13: כְּבַר · אֱנָשׁ · dictionary form בַּר / אֱנָשׁ · Strong’s H1247, H606
- Lexicon (verbatim): Strong’s H1247 (bar, Aramaic): “a son, grandson, etc.”; H606 (ʼĕnâsh, Aramaic): “a man”
- NLT phrase at Daniel 7:13: “someone like a son of man”
- Mechanical checks: 23 / 23 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w01-1 | Text says | In Daniel 7:13–14 one like a son of man comes with the clouds of heaven to the Ancient of Days and is given dominion, glory and kingship, an everlasting dominion. | Daniel 7:13-14 | REWRITTEN → SUPPORTED | “a kingdom” changed to “kingship” to match the verse. |
| w01-2 | Text says | In Hebrew, Ezekiel is addressed as “Son of man” (ben adam), as in Ezekiel 2:1; Strong’s lists the Aramaic bar as corresponding to the Hebrew ben. | Ezekiel 2:1 | REWRITTEN → SUPPORTED | “the Hebrew equivalent” was loose; now states what Ezekiel 2:1 has and what Strong’s says (bar “corresponding to” ben). |
| w01-3 | Text says | In Mark 14:62 Jesus tells the high priest, “you will see the Son of Man sitting at the right hand of Power and coming with the clouds of heaven.” | Mark 14:61-62 | SUPPORTED | Matched in a separate pass. |
| w01-4 | Translation note | In Daniel 7:13 KJV and BSB read “like the Son of Man” (capitalized), ASV “like unto a son of man,” and YLT “as a son of man.” The NLT reads “someone like a son of man.” | Daniel 7:13 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w02 · Raz and Gelah (“mystery,” “reveal”) (e5-3)

- Hebrew (WLC) in Daniel 2:28: רָזִין · גָּלֵא · dictionary form רָז / גְּלָה · Strong’s H7328, H1541
- Lexicon (verbatim): Strong’s H7328 (râz, Aramaic): “a mystery”; H1541 (gᵉlâh, Aramaic): “to denude… by implication, to exile (captives being usually stripped); figuratively, to reveal”
- NLT phrase at Daniel 2:28: “who reveals secrets”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w02-1 | Text says | Daniel tells Nebuchadnezzar, “there is a God in heaven who reveals mysteries.” | Daniel 2:27-28 | SUPPORTED | Matched in a separate pass. |
| w02-2 | Text says | The same Aramaic verb also means to carry into exile: Ezra 4:10 uses it of the peoples Ashurbanipal deported. | Ezra 4:10 | SUPPORTED | Matched in a separate pass. |
| w02-3 | Translation note | In Daniel 2:28 KJV reads “revealeth secrets,” YLT “a revealer of secrets,” and BSB “reveals mysteries.” The NLT reads “who reveals secrets.” | Daniel 2:28 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w03 · Mene, Tekel, Peres (e5-3)

- Hebrew (WLC) in Daniel 5:25: מְנֵא · תְּקֵל · dictionary form מְנֵא / תְּקַל · Strong’s H4484, H8625, H6537, H6540
- Lexicon (verbatim): Strong’s H4484 (mᵉnêʼ): “numbered”; H8625 (tᵉqal): “to balance”; H6537 (pᵉraç): “to split up”; H6540 (Pâraç): “Paras (i.e. Persia)”
- NLT phrase at Daniel 5:25: “Mene, mene, tekel”
- Mechanical checks: 22 / 22 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w03-1 | Text says | The inscription reads MENE, MENE, TEKEL, PARSIN, and the interpretation follows: God has numbered the days of the kingdom, the king has been weighed and found deficient, and the kingdom is divided. | Daniel 5:25-28 | REWRITTEN → SUPPORTED | Daniel is not named in 5:25–28; reworded to the inscription and its interpretation. |
| w03-2 | Text says | PERES means the kingdom is divided and given to the Medes and Persians; in the Aramaic text peres (“divided”) and Paras (“Persians”) are written with the same three consonants. | Daniel 5:28 | REWRITTEN → SUPPORTED | “sounds out the verdict” is interpretive; replaced with a checked spelling fact: פְּרֵס and פָרָס share the consonants פרס in the WLC. |
| w03-3 | Translation note | KJV, ASV, and BSB keep the words (KJV “MENE, MENE, TEKEL, UPHARSIN”); YLT translates them, “Numbered, Numbered, Weighed, and Divided.” The NLT keeps “Mene, mene, tekel” and “Parsin.” | Daniel 5:25 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w04 · Eikhah (“how”) (e5-1)

- Hebrew (WLC) in Lamentations 1:1: אֵיכָה · dictionary form אֵיךְ · Strong’s H349
- Lexicon (verbatim): Strong’s H349 (ʼêyk): “how? or how!; also where”
- NLT phrase at Lamentations 1:1: “once so full of people”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w04-1 | Text says | Lamentations 1:1 opens, “How lonely lies the city, once so full of people!” | Lamentations 1:1 | SUPPORTED | Matched in a separate pass. |
| w04-2 | Text says | Chapters 2 and 4 open with the same word. | Lamentations 2:1; Lamentations 4:1 | SUPPORTED | Matched in a separate pass. |
| w04-3 | Translation note | KJV, ASV, YLT, and BSB begin Lamentations 1:1 with “How.” The NLT begins “Jerusalem, once so full of people.” | Lamentations 1:1 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w05 · Hadassah and Esther (e5-4)

- Hebrew (WLC) in Esther 2:7: הֲדַסָּה · אֶסְתֵּר · dictionary form הֲדַסָּה / אֶסְתֵּר · Strong’s H1919, H635, H1918
- Lexicon (verbatim): Strong’s H1919 (Hădaççâh): “Hadassah (or Esther)”; “feminine of H1918”; H1918 (hădaç): “the myrtle”; H635 (ʼEçtêr): “of Persian derivation”
- NLT phrase at Esther 2:7: “who was also called Esther”
- Mechanical checks: 15 / 15 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w05-1 | Text says | Esther 2:7 introduces her with two names: Mordecai had brought up Hadassah, that is, Esther, his uncle’s daughter. | Esther 2:7 | SUPPORTED | Matched in a separate pass. |
| w05-2 | Text says | Strong’s connects Hadassah with the word for myrtle, the tree among which the rider stands in Zechariah 1:8, and calls Esther a name of Persian origin. | Zechariah 1:8 | SUPPORTED | Matched in a separate pass. |

### w06 · Pur (“lot”) (e5-4)

- Hebrew (WLC) in Esther 3:7: פּוּר · dictionary form פּוּר · Strong’s H6332
- Lexicon (verbatim): Strong’s H6332 (Pûwr): “a lot (as by means of a broken piece)”
- NLT phrase at Esther 3:7: “the month of April”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w06-1 | Text says | Esther 3:7 explains the word itself: the Pur, that is, the lot, was cast before Haman to choose a day and month. | Esther 3:7 | SUPPORTED | Matched in a separate pass. |
| w06-2 | Text says | Esther 9:26 says the festival is called Purim after the word Pur. | Esther 9:26 | SUPPORTED | Matched in a separate pass. |
| w06-3 | Text is silent | The book of Esther does not use the word God or the name LORD. | Esther 1:1-22; Esther 10:1-3 | SUPPORTED | script check: no verse of Esther in BSB, WEB, KJV, ASV or YLT contains “God,” “LORD,” “Lord” or “Jehovah,” and no Hebrew word in Esther is tagged H430, H433, H410 or H3068. |
| w06-4 | Translation note | In Esther 3:7 KJV, YLT, and BSB keep the Hebrew month names, “Nisan” and “Adar.” The NLT gives modern months, “the month of April” and “March 7.” | Esther 3:7 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w07 · Tsemach (“Branch”) (e5-4)

- Hebrew (WLC) in Zechariah 6:12: צֶמַח · dictionary form צֶמַח · Strong’s H6780
- Lexicon (verbatim): Strong’s H6780 (tsemach): “a sprout (usually concrete), literal or figurative”
- NLT phrase at Zechariah 6:12: “the man called the Branch”
- Mechanical checks: 24 / 24 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w07-1 | Text says | Zechariah 3:8 says to Joshua the high priest, “I am going to bring My servant, the Branch.” | Zechariah 3:8 | SUPPORTED | Matched in a separate pass. |
| w07-2 | Text says | Zechariah 6:12 speaks of “a man whose name is the Branch,” who will branch out from his place and build the temple of the LORD; the noun and the verb are from the same root. | Zechariah 6:12 | SUPPORTED | the verb “branch out” is H6779, and Strong’s derives H6780 from H6779 (fact check added). |
| w07-3 | Text says | Jeremiah 23:5 uses the word for a righteous Branch raised up for David. | Jeremiah 23:5 | SUPPORTED | Matched in a separate pass. |
| w07-4 | Translation note | In Zechariah 6:12 KJV reads “The BRANCH,” BSB “the Branch,” and YLT “A Shoot.” The NLT reads “the man called the Branch.” | Zechariah 6:12 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w08 · Malachi (“my messenger”) (e5-5)

- Hebrew (WLC) in Malachi 1:1: מַלְאָכִי · dictionary form מַלְאָכִי · Strong’s H4401, H4397
- Lexicon (verbatim): Strong’s H4401 (Malʼâkîy): “Malaki, a prophet”; “from the same as H4397”; “ministrative”; H4397 (mălʼâk): “a messenger; specifically, of God, i.e. an angel (also a prophet, priest or teacher)”
- NLT phrase at Malachi 3:1: “I am sending my messenger”
- Mechanical checks: 17 / 17 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w08-1 | Text says | The book opens with the word of the LORD to Israel through Malachi. | Malachi 1:1 | SUPPORTED | Matched in a separate pass. |
| w08-2 | Text says | In Malachi 3:1 the LORD says, “I will send My messenger, who will prepare the way before Me”; in the Hebrew text “My messenger” is spelled exactly like the name Malachi. | Malachi 3:1 | SUPPORTED | checked in the WLC: Malachi 1:1 and 3:1 both have the form מַלְאָכִי. |
| w08-3 | Text says | The same word for messenger also means angel, as in “the angel of the LORD” in Zechariah 1:11. | Zechariah 1:11 | SUPPORTED | Matched in a separate pass. |

### w09 · Hallelu-Yah (e5-5)

- Hebrew (WLC) in Psalm 150:1: הַלְלוּ · יָהּ · dictionary form הָלַל / יָהּ · Strong’s H1984, H3050
- Lexicon (verbatim): Strong’s H1984 (hâlal): “to shine… causatively, to celebrate”; H3050 (Yâhh): “Jah, the sacred name”; “contraction for H3068”
- NLT phrase at Psalm 150:1: “Praise the Lord”
- Mechanical checks: 22 / 22 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w09-1 | Text says | Psalm 150 begins and ends with the two-word call “Praise the LORD,” which BSB keeps as “Hallelujah!” | Psalm 150:1; Psalm 150:6 | SUPPORTED | Matched in a separate pass. |
| w09-2 | Text says | The New Testament keeps the word untranslated in Revelation 19:1: “Hallelujah! Salvation and glory and power belong to our God!” | Revelation 19:1 | SUPPORTED | Matched in a separate pass. |
| w09-3 | Translation note | In Psalm 150:1 KJV reads “Praise ye the LORD,” YLT “Praise ye Jah!” and BSB “Hallelujah!” The NLT reads “Praise the Lord.” | Psalm 150:1 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w10 · Chashmal (“amber”) (e5-2)

- Hebrew (WLC) in Ezekiel 1:4: הַחַשְׁמַל · dictionary form חַשְׁמַל · Strong’s H2830
- Lexicon (verbatim): Strong’s H2830 (chashmal): “probably bronze or polished spectrum metal”; “of uncertain derivation”
- NLT phrase at Ezekiel 1:4: “gleaming amber”
- Mechanical checks: 18 / 18 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w10-1 | Text says | In Ezekiel’s opening vision, at the center of the fire is a gleam like amber. | Ezekiel 1:4 | SUPPORTED | Matched in a separate pass. |
| w10-2 | Text says | The word is used only in Ezekiel’s visions (Ezekiel 1:4, 1:27 and 8:2). | Ezekiel 1:4; Ezekiel 1:27; Ezekiel 8:2 | SUPPORTED | Matched in a separate pass. |
| w10-3 | Translation note | KJV, ASV, and BSB read “amber” in Ezekiel 1:4, and YLT “copper.” The NLT reads “gleaming amber.” Strong’s calls the meaning uncertain (“probably bronze”). | Ezekiel 1:4 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |
