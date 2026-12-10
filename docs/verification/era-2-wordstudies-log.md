# Era 2 Key Word Studies verification log

Audit trail for the Era 2 Key Word Studies pool in `preview/index.html` (source: `tools/content_words_era2.py`). Process: [docs/ACCURACY_STANDARD.md](../ACCURACY_STANDARD.md). Same standard as the translation notes in [era-2-log.md](era-2-log.md).

Witnesses: Berean Standard Bible and World English Bible (public domain) for “what the text says”; KJV, ASV, YLT and BSB as literal witnesses for translation notes; Strong’s Hebrew lexicon (verbatim quotations); Open Scriptures Hebrew Bible (WLC text) for the Hebrew form, aligned with the Berean interlinear.

## Summary

- Words in the pool: **15** (e2-1, Exodus: **4**; e2-2, Leviticus: **2**; e2-3, Numbers 1–14: **1**; e2-4, Numbers 15–36: **1**; e2-5, Deuteronomy: **2**; e2-6, Joshua: **1**; e2-7, Judges: **2**; e2-8, Ruth: **2**). The Key Word Studies section is one pool per era; each word carries its reading block.
- Claim lines checked: **47** (30 text says, 0 text is silent, 17 translation notes).
- Mechanical checks: **319 / 319** pass, plus the overlap check below.
- Blind check (claim plus verse text only): **35** kept as drafted, **10** rewritten more narrowly and re-checked, **2** added during verification and checked, **0** whole lines cut.
- Mechanical stage: **2** lines were reworded because the mechanical quotation check did not find a quoted phrase in the cited verse.
- Cut from the words that were already on the page: **2** unsourced or interpretive claims (below). The words themselves were kept and re-verified.
- Overlap with Era 2 translation-note words (every Strong’s number used in a translation note in this era’s Go Deeper blocks or guides): **none**.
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
| Torah (original card) | Torah is “relational guidance rather than merely courtroom statutes.” | CUT: an interpretive contrast with no source. The Strong’s derivation from yârâh (“to point out… to teach”) is kept, quoted verbatim. |
| Goel (original card) | A goel was “obligated to rescue kin from debt, slavery, or loss of land.” | NARROWED: “debt” and “obligated” are not in the cited texts; the card now cites Leviticus 25 (land; a relative sold to a foreigner) and Ruth 3:12. “Later applied directly to God” is kept, with Isaiah 41:14. |
| qadosh (“holy”) | (considered) | The NLT’s “holy” matches the literal reading, and the Era 1 pool already studies the related verb. |
| cherem (“devoted to destruction”) | (considered) | H2764 is already a translation-note word in the Joshua block, so it is left to that note. |
| kapporet (“atonement cover”) | (considered) | H3727 is already a translation-note word in the Exodus block. |
| chesed in Ruth | (considered) | Already studied in the Era 1 pool; not repeated. |

## Words

### w01 · Torah (e2-5)

- Hebrew (WLC) in Deuteronomy 4:44: הַתּוֹרָה · dictionary form תּוֹרָה · Strong’s H8451
- Lexicon (verbatim): Strong’s H8451 (tôwrâh): “a precept or statute, especially the Decalogue or Pentateuch”; from H3384 (yârâh): “figuratively, to point out (as if by aiming the finger), to teach”
- NLT phrase at Deuteronomy 4:44: “body of instruction”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w01-1 | Text says | Deuteronomy 4:44 calls what Moses set before Israel “the law,” and Deuteronomy 33:10 pairs the same word with a verb that means to teach. | Deuteronomy 4:44; Deuteronomy 33:10 | SUPPORTED | Matched in a separate pass. |
| w01-2 | Text says | Strong’s derives tôwrâh from the verb yârâh, which it defines figuratively as “to point out” and “to teach.” | Deuteronomy 33:10 | SUPPORTED | Matched in a separate pass. |
| w01-3 | Translation note | KJV, ASV, YLT, and BSB all read “law” in Deuteronomy 4:44. The NLT reads “body of instruction.” | Deuteronomy 4:44 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w02 · Goel (e2-8)

- Hebrew (WLC) in Ruth 3:12: גֹאֵל · dictionary form גָּאַל · Strong’s H1350
- Lexicon (verbatim): Strong’s H1350 (gâʼal): “to redeem (according to the Oriental law of kinship)” and “to be the next of kin (and as such to buy back a relative’s property, marry his widow, etc.)”
- NLT phrase at Ruth 3:12: “family redeemers”
- Mechanical checks: 24 / 24 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w02-1 | Text says | In Ruth 3:12 Boaz tells Ruth he is a kinsman-redeemer, but that there is a redeemer nearer than he. | Ruth 3:7; Ruth 3:12 | REWRITTEN → SUPPORTED | Boaz is not named in 3:12 (Ruth 3:7 added), and “near” is only in some versions; reworded. |
| w02-2 | Text says | Leviticus 25 uses the same verb for a nearest of kin who may redeem land a poor relative has sold, and for a relative who may redeem a countryman who has sold himself to a foreigner. | Leviticus 25:25; Leviticus 25:47-49 | REWRITTEN → SUPPORTED | “sold into service” is an inference; reworded to what 25:47 says and the reference widened. |
| w02-3 | Text says | Isaiah 41:14 uses the same word when the LORD calls himself the Redeemer of Israel. | Isaiah 41:14 | SUPPORTED | Matched in a separate pass. |
| w02-4 | Translation note | In Ruth 3:12 KJV and ASV read “near kinsman,” YLT “redeemer,” and BSB “kinsman-redeemer.” The NLT reads “family redeemers.” | Ruth 3:12 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w03 · Kavod (e2-1)

- Hebrew (WLC) in Exodus 40:34: וּכְבוֹד · dictionary form כָּבוֹד · Strong’s H3519, H3513
- Lexicon (verbatim): Strong’s H3519 (kâbôwd): “properly, weight, but only figuratively in a good sense, splendor or copiousness”; from H3513 (kâbad): “to be heavy… or in a good sense (numerous, rich, honorable”
- NLT phrase at Exodus 40:34: “the glory of the Lord”
- Mechanical checks: 27 / 27 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w03-1 | Text says | In Exodus 40:34 the glory of the LORD fills the tabernacle when the cloud covers the Tent of Meeting. | Exodus 40:34 | SUPPORTED | Matched in a separate pass. |
| w03-2 | Text says | The same Hebrew root appears when Pharaoh hardens his heart, for example in Exodus 8:15 and 8:32. | Exodus 8:15; Exodus 8:32 | SUPPORTED | Matched in a separate pass. |
| w03-3 | Translation note | KJV, ASV, and BSB read “glory” in Exodus 40:34, and YLT reads “honour.” The NLT reads “the glory of the Lord.” | Exodus 40:34 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |
| w03-4 | Translation note | In Exodus 8:15 KJV, ASV, YLT, and BSB read “hardened,” where Strong’s defines the verb as “to be heavy.” The NLT reads “became stubborn.” | Exodus 8:15 | ADDED → SUPPORTED | added during verification so the card shows where the English hides the “heavy” root; checked like every other line. |

### w04 · Mishkan (e2-1)

- Hebrew (WLC) in Exodus 25:9: הַמִּשְׁכָּן · dictionary form מִשְׁכָּן · Strong’s H4908, H7931
- Lexicon (verbatim): Strong’s H4908 (mishkân): “a residence… specifically, the Tabernacle”; from H7931 (shâkan): “to reside or permanently stay”
- NLT phrase at Exodus 25:9: “this Tabernacle”
- Mechanical checks: 22 / 22 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w04-1 | Text says | In Exodus 25:8 God says the people are to make a sanctuary so that he may dwell among them, and Exodus 25:9 names the pattern of the tabernacle. | Exodus 25:8-9 | SUPPORTED | Matched in a separate pass. |
| w04-2 | Text says | Exodus 29:45–46 uses the same verb when God says he will dwell among the Israelites and that he brought them out of Egypt so that he might dwell among them. | Exodus 29:45-46 | SUPPORTED | Matched in a separate pass. |
| w04-3 | Translation note | KJV, ASV, YLT, and BSB all read “tabernacle” in Exodus 25:9. The NLT reads “this Tabernacle.” | Exodus 25:9 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w05 · Pesach (e2-1)

- Hebrew (WLC) in Exodus 12:11: פֶּסַח · dictionary form פֶּסַח · Strong’s H6453, H6452
- Lexicon (verbatim): Strong’s H6453 (peçach): “a pretermission, i.e. exemption; used only techically of the Jewish Passover”; from H6452 (pâçach): “to hop, i.e. (figuratively) skip over (or spare)”
- NLT phrase at Exodus 12:11: “Passover”
- Mechanical checks: 22 / 22 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w05-1 | Text says | Exodus 12:11 calls the meal “the LORD’s Passover,” and Exodus 12:13 uses the related verb when God says he will pass over the houses marked with blood. | Exodus 12:11; Exodus 12:13 | SUPPORTED | Matched in a separate pass. |
| w05-2 | Text says | Exodus 12:27 uses both the noun and the verb when the people are told to reply that it is the Passover sacrifice to the LORD, who passed over the houses of the Israelites. | Exodus 12:27 | SUPPORTED | Matched in a separate pass. |
| w05-3 | Translation note | KJV, ASV, YLT, and BSB all read “passover” (or “Passover”) in Exodus 12:11. The NLT also reads “Passover.” | Exodus 12:11 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |

### w06 · Man (manna) (e2-1)

- Hebrew (WLC) in Exodus 16:15: מָן · dictionary form מָן · Strong’s H4478
- Lexicon (verbatim): Strong’s H4478 (mân): “literally a whatness (so to speak), i.e. manna (so called from the question about it)”
- NLT phrase at Exodus 16:15: “What is it”
- Mechanical checks: 19 / 19 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w06-1 | Text says | When the Israelites first see it, they ask one another “What is it?” because they do not know what it is (Exodus 16:15). | Exodus 16:15 | REWRITTEN → SUPPORTED | “bread from heaven” is from Exodus 16:4, which is not cited; dropped. |
| w06-2 | Text says | Exodus 16:31 then says the house of Israel called the bread manna, using the same Hebrew word. | Exodus 16:31 | SUPPORTED | Matched in a separate pass. |
| w06-3 | Translation note | In Exodus 16:15 BSB, ASV, and YLT read “What is it?” and KJV reads “manna.” The NLT reads “What is it?” | Exodus 16:15 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |

### w07 · Yovel (e2-2)

- Hebrew (WLC) in Leviticus 25:10: יוֹבֵל · dictionary form יוֹבֵל · Strong’s H3104
- Lexicon (verbatim): Strong’s H3104 (yôwbêl): “the blast of a horn (from its continuous sound); specifically, the signal of the silver trumpets; hence, the instrument itself and the festival thus introduced”
- NLT phrase at Leviticus 25:10: “a jubilee year”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w07-1 | Text says | Leviticus 25:10 says the fiftieth year is to be consecrated and liberty proclaimed, and that it shall be a Jubilee when each person returns to his property and clan. | Leviticus 25:10 | SUPPORTED | Matched in a separate pass. |
| w07-2 | Text says | The same Hebrew word appears for the ram’s horn that sounds a long blast in Exodus 19:13 and for the rams’ horns the priests carry in Joshua 6:4. | Exodus 19:13; Joshua 6:4 | SUPPORTED | Matched in a separate pass. |
| w07-3 | Translation note | KJV reads “jubile,” and ASV, YLT, and BSB read “jubilee,” in Leviticus 25:10. The NLT reads “a jubilee year.” | Leviticus 25:10 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w08 · Ger (e2-2)

- Hebrew (WLC) in Leviticus 19:34: הַגֵּר · dictionary form גֵּר · Strong’s H1616
- Lexicon (verbatim): Strong’s H1616 (gêr): “properly, a guest; by implication, a foreigner”
- NLT phrase at Leviticus 19:34: “foreigners”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w08-1 | Text says | Leviticus 19:34 says the foreigner living among them is to be treated as native-born and loved as oneself, because they were foreigners in Egypt. | Leviticus 19:34 | SUPPORTED | Matched in a separate pass. |
| w08-2 | Text says | Exodus 22:21 and 23:9 use the same word when they forbid oppressing a foreign resident, and give the same reason: “you yourselves were foreigners in the land of Egypt.” | Exodus 22:21; Exodus 23:9 | SUPPORTED | Matched in a separate pass. |
| w08-3 | Translation note | In Leviticus 19:34 KJV reads “stranger,” ASV “stranger” and “sojourners,” YLT “sojourner,” and BSB “foreigner.” The NLT reads “foreigners.” | Leviticus 19:34 | REWRITTEN → SUPPORTED | ASV renders the first occurrence “stranger,” not “sojourner”; corrected. |

### w09 · Nazir (e2-3)

- Hebrew (WLC) in Numbers 6:2: נָזִיר · dictionary form נָזִיר · Strong’s H5139
- Lexicon (verbatim): Strong’s H5139 (nâzîyr): “separate, i.e. consecrated (as prince, a Nazirite)”; from H5144 (nâzar): “to hold aloof… specifically, to set apart (to sacred purposes)”
- NLT phrase at Numbers 6:2: “a Nazirite”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w09-1 | Text says | Numbers 6:2 sets out the vow of a Nazirite, by which a man or woman separates himself to the LORD. | Numbers 6:2 | SUPPORTED | Matched in a separate pass. |
| w09-2 | Text says | Judges 13:5 uses the same word when the angel of the LORD tells the wife of Manoah that her son will be a Nazirite to God from the womb. | Judges 13:2-5 | REWRITTEN → SUPPORTED | Manoah and the angel are named in 13:2-3, not 13:5; reference widened. |
| w09-3 | Translation note | KJV and YLT read “Nazarite,” and ASV and BSB read “Nazirite,” in Numbers 6:2. The NLT reads “a Nazirite.” | Numbers 6:2 | REWRITTEN → SUPPORTED | YLT reads “Nazarite,” not “Nazirite”; corrected. The Strong’s remark on the KJV spelling (“false alliteration”) was cut as it reads as a judgment on a version. |

### w10 · Nachash (e2-4)

- Hebrew (WLC) in Numbers 21:9: נְחַשׁ · נְחֹשֶׁת · dictionary form נָחָשׁ / נְחֹשֶׁת · Strong’s H5175, H5178
- Lexicon (verbatim): Strong’s H5175 (nâchâsh): “a snake (from its hiss)”; H5178 (nᵉchôsheth): “copper, hence, something made of that metal”
- NLT phrase at Numbers 21:9: “a snake out of bronze”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w10-1 | Text says | In Numbers 21:9 Moses makes a bronze snake and puts it on a pole; anyone bitten who looks at the bronze snake lives. | Numbers 21:9 | SUPPORTED | Matched in a separate pass. |
| w10-2 | Text says | In the Hebrew letters, the word for bronze begins with the same three consonants as the word for snake. | Numbers 21:9 | SUPPORTED | Matched in a separate pass. |
| w10-3 | Translation note | KJV, ASV, and YLT read “serpent of brass,” and BSB “bronze snake,” in Numbers 21:9. The NLT reads “a snake out of bronze.” | Numbers 21:9 | SUPPORTED | wording simplified (no change of fact). |

### w11 · Shema (e2-5)

- Hebrew (WLC) in Deuteronomy 6:4: שְׁמַע · dictionary form שָׁמַע · Strong’s H8085
- Lexicon (verbatim): Strong’s H8085 (shâmaʻ): “to hear intelligently (often with implication of attention, obedience, etc.; causatively, to tell, etc.)”
- NLT phrase at Deuteronomy 6:4: “Listen”
- Mechanical checks: 19 / 19 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w11-1 | Text says | Deuteronomy 6:4 opens with the verb “Hear,” addressing Israel. | Deuteronomy 6:4 | SUPPORTED | Matched in a separate pass. |
| w11-2 | Text says | Exodus 19:5 uses the same verb when God says, “if you will indeed obey My voice and keep My covenant.” | Exodus 19:5 | SUPPORTED | Matched in a separate pass. |
| w11-3 | Translation note | KJV, ASV, YLT, and BSB all read “Hear” in Deuteronomy 6:4. The NLT reads “Listen.” | Deuteronomy 6:4 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w12 · Tiqvah (e2-6)

- Hebrew (WLC) in Joshua 2:18: תִּקְוַת · dictionary form תִּקְוָה · Strong’s H8615
- Lexicon (verbatim): Strong’s H8615 (tiqvâh): “literally a cord (as an attachment); figuratively, expectancy”; from H6960 (qâvâh): “to bind together… (figuratively) to expect”
- NLT phrase at Joshua 2:18: “scarlet rope”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w12-1 | Text says | In Joshua 2:18 the spies tell Rahab to tie a scarlet cord in the window, using the Hebrew word tiqvah. | Joshua 2:1; Joshua 2:17-18 | REWRITTEN → SUPPORTED | the spies and Rahab are named in 2:1, not 2:18; reference widened; “bind” changed to “tie” (BSB) . |
| w12-2 | Text says | Ruth 1:12 uses the same Hebrew word when Naomi says she is too old to have another husband, even if she thought there was hope for her. | Ruth 1:11-12 | REWRITTEN → SUPPORTED | Naomi is named in 1:11; reference widened. |
| w12-3 | Translation note | In Joshua 2:18 KJV, ASV, and YLT read “line,” and BSB reads “cord.” The NLT reads “scarlet rope.” | Joshua 2:18 | SUPPORTED | wording simplified (no change of fact). |

### w13 · Shaphat (e2-7)

- Hebrew (WLC) in Judges 2:16: שֹׁפְטִים · dictionary form שָׁפַט · Strong’s H8199
- Lexicon (verbatim): Strong’s H8199 (shâphaṭ): “to judge, i.e. pronounce sentence… by implication, to vindicate or punish; by extenssion, to govern”
- NLT phrase at Judges 2:16: “judges”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w13-1 | Text says | Judges 2:16 says the LORD raised up judges who saved Israel from those who plundered them. | Judges 2:16 | SUPPORTED | Matched in a separate pass. |
| w13-2 | Text says | Judges 3:10 says the Spirit of the LORD came upon Othniel and he became Israel’s judge and went out to war, and Judges 4:4 says Deborah was judging Israel at that time. | Judges 3:10; Judges 4:4 | SUPPORTED | Matched in a separate pass. |
| w13-3 | Translation note | KJV, ASV, YLT, and BSB all read “judges” in Judges 2:16. The NLT also reads “judges.” | Judges 2:16 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w14 · Yashar (e2-7)

- Hebrew (WLC) in Judges 21:25: הַיָּשָׁר · dictionary form יָשָׁר · Strong’s H3477
- Lexicon (verbatim): Strong’s H3477 (yâshâr): “straight (literally or figuratively)”
- NLT phrase at Judges 21:25: “whatever seemed right”
- Mechanical checks: 26 / 26 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w14-1 | Text says | Judges ends by saying that in those days there was no king in Israel; everyone did what was right in his own eyes (Judges 21:25), and the same line appears at Judges 17:6. | Judges 21:25; Judges 17:6 | SUPPORTED | Matched in a separate pass. |
| w14-2 | Text says | Deuteronomy 12:8 uses the same phrase when it says the people are not to do as they are doing that day, where everyone does what seems right in his own eyes. | Deuteronomy 12:8 | SUPPORTED | Matched in a separate pass. |
| w14-3 | Translation note | KJV, ASV, YLT, and BSB all read “right” in Judges 21:25. The NLT reads “whatever seemed right.” | Judges 21:25 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |
| w14-4 | Translation note | In Deuteronomy 12:8 KJV, ASV, YLT, and BSB all read “right in his own eyes,” the same phrase as Judges 21:25. The NLT reads “doing as you please.” | Deuteronomy 12:8 | ADDED → SUPPORTED | added during verification: the NLT renders the same phrase differently here; checked like every other line. |

### w15 · Nokri (e2-8)

- Hebrew (WLC) in Ruth 2:10: נָכְרִיָּה · לְהַכִּירֵנִי · dictionary form נׇכְרִי / נָכַר · Strong’s H5237, H5234
- Lexicon (verbatim): Strong’s H5237 (nokrîy): “strange, in a variety of degrees and applications (foreign, non-relative…)”; from H5234 (nâkar): “to scrutinize… to acknowledge… or… to disregard… behave (make) self strange”
- NLT phrase at Ruth 2:10: “a foreigner”
- Mechanical checks: 19 / 19 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w15-1 | Text says | In Ruth 2:10 Ruth asks why Boaz has taken notice of her, seeing that she is a foreigner. Strong’s derives the word for foreigner, through neker, from the verb used for taking notice. | Ruth 2:8-10 | REWRITTEN → SUPPORTED | Boaz is named in 2:8, not 2:10 (reference widened); “same root” replaced by the Strong’s derivation chain, which is checked. |
| w15-2 | Translation note | In Ruth 2:10 KJV and YLT read “stranger,” and ASV and BSB read “foreigner.” The verb is rendered “take knowledge” (KJV and ASV), “discern” (YLT), and “take notice” (BSB). The NLT reads “a foreigner” and does not render the verb. | Ruth 2:10 | REWRITTEN → SUPPORTED | YLT reads “stranger,” not “foreigner”; corrected. Added that the NLT verse has no word for taking notice (checked in the NLT verse). |
