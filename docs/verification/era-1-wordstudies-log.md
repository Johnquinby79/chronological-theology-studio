# Era 1 Key Word Studies verification log

Audit trail for the Era 1 Key Word Studies pool in `preview/index.html` (source: `tools/content_words_era1.py`). Process: [docs/ACCURACY_STANDARD.md](../ACCURACY_STANDARD.md). Same standard as the translation notes in [era-1-log.md](era-1-log.md).

Witnesses: Berean Standard Bible and World English Bible (public domain) for “what the text says”; KJV, ASV, YLT and BSB as literal witnesses for translation notes; Strong’s Hebrew lexicon (verbatim quotations); Open Scriptures Hebrew Bible (WLC text) for the Hebrew form, aligned with the Berean interlinear.

## Summary

- Words in the pool: **26** (e1-1, Genesis 1–11: **19**; e1-4, Job: **2**; e1-5, Genesis 12–50: **5**). The Key Word Studies section is one pool per era; each word carries its reading block.
- Claim lines checked: **82** (51 text says, 5 text is silent, 26 translation notes).
- Mechanical checks: **550 / 550** pass, plus the overlap check below.
- Blind check (claim plus verse text only): **66** kept as drafted, **16** rewritten more narrowly and re-checked, **0** added during verification and checked, **0** whole lines cut.
- Mechanical stage: **8** lines were reworded because the mechanical quotation check did not find a quoted phrase in the cited verse.
- Cut from the words that were already on the page: **2** unsourced or interpretive claims (below). The words themselves were kept and re-verified.
- Overlap with Era 1 translation-note words (every Strong’s number used in a translation note in this era’s Go Deeper blocks or guides): **none**.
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
| tselem (original card) | A claim that ancient Near Eastern kings set up statues of themselves, so the word points to a king’s image. | CUT: no source in the verification set; it also implied an interpretation of Genesis 1:27. Not carried over. |
| berit (original card) | A claim that a covenant “creates kinship bonds” and is “far deeper than a modern contract.” | CUT: an unsourced comparison and an interpretation; only the Strong’s definition and the verb “cut” are kept. |
| bara (“create”) | (considered) | The NLT’s “create” matches the literal reading and nothing is lost; not included. |
| ish / ishah (“man” / “woman”) | (considered) | The NLT’s “man” / “woman” match the literal reading; not included. |

## Words

### w01 · Tselem (e1-1)

- Hebrew (WLC) in Genesis 1:27: בְּצַלְמוֹ · dictionary form צֶלֶם · Strong’s H6754
- Lexicon (verbatim): Strong’s H6754 (tselem): “a phantom, i.e. (figuratively) illusion, resemblance; hence, a representative figure, especially an idol”
- NLT phrase at Genesis 1:27: “image”
- Mechanical checks: 22 / 22 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w01-1 | Text says | Genesis uses tselem for the image in which God makes humankind, and again for the image of God in the reason given for the penalty on whoever sheds human blood. | Genesis 1:26-27; Genesis 9:6 | SUPPORTED | Matched in a separate pass. |
| w01-2 | Text says | Other books use the same Hebrew word for carved or cast figures, such as the carved images of the people who lived in the land and the images in the temple of Baal. | Numbers 33:52; 2 Kings 11:18 | REWRITTEN → SUPPORTED | “of Canaan” is not in the cited verses; narrowed to what they say. |
| w01-3 | Translation note | KJV, ASV, YLT, and BSB all render the word “image” in Genesis 1:27, as does the NLT. | Genesis 1:27 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w02 · Berit (e1-5)

- Hebrew (WLC) in Genesis 15:18: בְּרִית · כָּרַת · dictionary form בְּרִית / כָּרַת · Strong’s H1285, H3772
- Lexicon (verbatim): Strong’s H1285 (berit): “a compact (because made by passing between pieces of flesh)”; H3772 (karat): “to cut (off, down or asunder)” and “specifically, to covenant (i.e. make an alliance or bargain, originally by cutting flesh and passing between the pieces)”
- NLT phrase at Genesis 15:18: “covenant”
- Mechanical checks: 23 / 23 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w02-1 | Text says | In Genesis 15:18 the verb that goes with “covenant” is karat, the verb Strong’s defines first as “to cut.” | Genesis 15:18 | SUPPORTED | Matched in a separate pass. |
| w02-2 | Text says | Genesis 15 describes a heifer, a goat, and a ram split down the middle, and then a smoking fire pot and a flaming torch passing between the pieces, before it says the LORD made a covenant with Abram. | Genesis 15:9-10; Genesis 15:17-18 | REWRITTEN → SUPPORTED | the birds were not divided; narrowed to the animals the text says were split. |
| w02-3 | Text says | Genesis uses the word berit for God’s covenants with Noah and with Abraham. | Genesis 9:9; Genesis 15:18; Genesis 17:2 | SUPPORTED | Matched in a separate pass. |
| w02-4 | Translation note | KJV, ASV, YLT, and BSB all render berit “covenant” in Genesis 15:18, as does the NLT. | Genesis 15:18 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w03 · Tohu and bohu (e1-1)

- Hebrew (WLC) in Genesis 1:2: תֹהוּ · וָבֹהוּ · dictionary form תֹּהוּ / בֹּהוּ · Strong’s H8414, H922
- Lexicon (verbatim): Strong’s H8414 (tohu): “a desolation (of surface), i.e. desert; figuratively, a worthless thing; adverbially, in vain”; H922 (bohu): “a vacuity, i.e. (superficially) an undistinguishable ruin”
- NLT phrase at Genesis 1:2: “formless and empty”
- Mechanical checks: 24 / 24 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w03-1 | Text says | Genesis 1:2 describes the earth with two Hebrew words, tohu and bohu, before God speaks light into being. | Genesis 1:2-3 | SUPPORTED | Matched in a separate pass. |
| w03-2 | Text says | The two words appear together in only two other places in the Hebrew Bible, Isaiah 34:11 and Jeremiah 4:23. | Isaiah 34:11; Jeremiah 4:23 | SUPPORTED | Matched in a separate pass. |
| w03-3 | Translation note | The versions render the pair differently: KJV “without form, and void,” ASV and YLT “waste and void,” BSB “formless and void.” The NLT reads “formless and empty.” | Genesis 1:2 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w04 · Ruach (e1-1)

- Hebrew (WLC) in Genesis 8:1: רוּחַ · dictionary form רוּחַ · Strong’s H7307
- Lexicon (verbatim): Strong’s H7307 (ruach): “wind; by resemblance breath, i.e. a sensible (or even violent) exhalation” and “by resemblance spirit, but only of a rational being (including its expression and functions)”
- NLT phrase at Genesis 8:1: “a wind”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w04-1 | Text says | The same Hebrew word, ruach, appears in “the Spirit of God” hovering over the waters in Genesis 1:2 and in the wind God sends over the earth in Genesis 8:1. | Genesis 1:2; Genesis 8:1 | SUPPORTED | Matched in a separate pass. |
| w04-2 | Text says | Genesis 6:17 and 7:15 use ruach in the phrase “breath of life” for living creatures. | Genesis 6:17; Genesis 7:15 | SUPPORTED | Matched in a separate pass. |
| w04-3 | Translation note | In Genesis 8:1 KJV, ASV, YLT, and BSB all read “wind,” and the NLT reads “a wind.” In Genesis 1:2 each version reads “Spirit.” | Genesis 8:1; Genesis 1:2 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w05 · Raqia (e1-1)

- Hebrew (WLC) in Genesis 1:6: רָקִיעַ · dictionary form רָקִיעַ · Strong’s H7549
- Lexicon (verbatim): Strong’s H7549 (raqia): “properly, an expanse, i.e. the firmament or (apparently) visible arch of the sky”
- NLT phrase at Genesis 1:6: “a space”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w05-1 | Text says | In Genesis 1 God calls the expanse “sky,” sets the lights in the expanse of the sky, and has birds fly above the earth in the open expanse of the sky. | Genesis 1:8; Genesis 1:14-15; Genesis 1:17; Genesis 1:20 | REWRITTEN → SUPPORTED | BSB and WEB read “sky,” not “heaven,” and “in the open expanse of the sky,” not “across its face.” |
| w05-2 | Translation note | KJV and ASV read “firmament,” while YLT and BSB read “expanse.” The NLT reads “a space between the waters” in Genesis 1:6. | Genesis 1:6 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w06 · Shabat (e1-1)

- Hebrew (WLC) in Genesis 2:2: וַיִּשְׁבֹּת · dictionary form שָׁבַת · Strong’s H7673, H7676
- Lexicon (verbatim): Strong’s H7673 (shabat): “to repose, i.e. desist from exertion”; H7676 (shabbat): “intermission, i.e (specifically) the Sabbath”
- NLT phrase at Genesis 2:2: “rested”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w06-1 | Text says | Genesis 2:2-3 says that on the seventh day God rested from all his work, using the verb shabat. | Genesis 2:2-3 | SUPPORTED | Matched in a separate pass. |
| w06-2 | Text says | When Exodus gives the command about the Sabbath day, it grounds it in the seventh day of creation, and Exodus 31:17 uses the verb shabat of the LORD’s resting on the seventh day. | Exodus 20:8-11; Exodus 31:17 | SUPPORTED | Matched in a separate pass. |
| w06-3 | Translation note | KJV, ASV, and BSB read “rested” in Genesis 2:2, and YLT reads “ceaseth.” The NLT reads “rested.” | Genesis 2:2 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w07 · Qadash (e1-1)

- Hebrew (WLC) in Genesis 2:3: וַיְקַדֵּשׁ · dictionary form קָדַשׁ · Strong’s H6942
- Lexicon (verbatim): Strong’s H6942 (qadash): “to be (causatively, make, pronounce or observe as) clean (ceremonially or morally)”; its KJV renderings include “hallow” and “sanctify”
- NLT phrase at Genesis 2:3: “declared it holy”
- Mechanical checks: 18 / 18 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w07-1 | Text says | Genesis 2:3 says God blessed the seventh day and made it holy, using the verb qadash. | Genesis 2:3 | SUPPORTED | Matched in a separate pass. |
| w07-2 | Text says | This is the first appearance of qadash in the Hebrew Bible. | Genesis 2:3 | SUPPORTED | Matched in a separate pass. |
| w07-3 | Translation note | KJV, YLT, and BSB read “sanctified” or “sanctifieth,” and ASV reads “hallowed.” The NLT reads “declared it holy.” | Genesis 2:3 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w08 · Toledot (e1-1)

- Hebrew (WLC) in Genesis 2:4: תוֹלְדוֹת · dictionary form תּוֹלְדָה · Strong’s H8435
- Lexicon (verbatim): Strong’s H8435 (toledot): “(plural only) descent, i.e. family; (figuratively) history”; its KJV renderings include “birth” and “generations”
- NLT phrase at Genesis 2:4: “the account”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w08-1 | Text says | Genesis opens sections with this word followed by what the section is about, for example at the heavens and earth (2:4), Adam (5:1), Noah (6:9), Terah (11:27), Isaac (25:19), and Jacob (37:2). | Genesis 2:4; Genesis 5:1; Genesis 6:9; Genesis 11:27; Genesis 25:19; Genesis 37:2 | REWRITTEN → SUPPORTED | “the heavens and the earth” is not a name; reworded. |
| w08-2 | Translation note | KJV and ASV read “generations,” and YLT reads “births.” The NLT reads “account” in Genesis 2:4 and 6:9 and “written account” in 5:1. | Genesis 2:4; Genesis 5:1; Genesis 6:9 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w09 · Adam and adamah (e1-1)

- Hebrew (WLC) in Genesis 2:7: הָאָדָם · הָאֲדָמָה · dictionary form אָדָם / אֲדָמָה · Strong’s H120, H127
- Lexicon (verbatim): Strong’s H120 (adam): “ruddy i.e. a human being (an individual or the species, mankind, etc.)”; H127 (adamah): “soil (from its general redness)”; both are derived from H119, “flush or turn rosy”
- NLT phrase at Genesis 2:7: “the man … the ground”
- Mechanical checks: 25 / 25 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w09-1 | Text says | Genesis 2:7 says the LORD God formed the man (ha-adam) from the dust of the ground (ha-adamah). | Genesis 2:7 | SUPPORTED | Matched in a separate pass. |
| w09-2 | Text says | The two Hebrew words share the same three consonants; the word for ground ends with an added letter. | Genesis 2:7 | SUPPORTED | Matched in a separate pass. |
| w09-3 | Text says | Genesis 3:19 returns to the link: the man will return to the ground from which he was taken. | Genesis 3:19 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |
| w09-4 | Translation note | KJV, ASV, YLT, and BSB all render the second word “ground,” and the NLT reads “the ground,” so in English the two words do not sound alike. | Genesis 2:7 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w10 · Abad and shamar (e1-1)

- Hebrew (WLC) in Genesis 2:15: לְעָבְדָהּ · וּלְשָׁמְרָהּ · dictionary form עָבַד / שָׁמַר · Strong’s H5647, H8104
- Lexicon (verbatim): Strong’s H5647 (abad): “to work (in any sense); by implication, to serve, till”; H8104 (shamar): “properly, to hedge about (as with thorns), i.e. guard; generally, to protect, attend to”
- NLT phrase at Genesis 2:15: “tend and watch over”
- Mechanical checks: 25 / 25 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w10-1 | Text says | Genesis 2:15 says the LORD God put the man in the garden to work it and keep it, using the verbs abad and shamar. | Genesis 2:15 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |
| w10-2 | Text says | Numbers uses the same pair of verbs for the Levites’ duties at the tent of meeting. | Numbers 3:7-8 | REWRITTEN → SUPPORTED | Numbers 8:26 says the Levites are not to do the work after a certain age, so it does not show the two verbs used for their duties; cited verses narrowed to 3:7-8. |
| w10-3 | Text is silent | Genesis 2 does not itself call the garden a sanctuary or the man a priest. | Genesis 2:4-25 | SUPPORTED | reference widened to the whole chapter and the words sanctuary, temple, priest, and tabernacle were searched for in Genesis 2:4-25 (none found). |
| w10-4 | Translation note | KJV and ASV read “to dress it and to keep it,” YLT reads “to serve it, and to keep it,” and BSB reads “to cultivate and keep it.” The KJV’s “dress” means to tend or cultivate. The NLT reads “to tend and watch over it.” | Genesis 2:15 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w11 · Arum (e1-1)

- Hebrew (WLC) in Genesis 3:1: עָרוּם · dictionary form עָרוּם · Strong’s H6175, H6174
- Lexicon (verbatim): Strong’s H6175 (arum): “cunning (usually in a bad sense)”; H6174 (arom): “nude, either partially or totally”; Strong’s derives both from H6191, “properly, to be (or make) bare”
- NLT phrase at Genesis 3:1: “shrewdest”
- Mechanical checks: 23 / 23 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w11-1 | Text says | Genesis 2:25 says the man and his wife were naked, and the next chapter opens by saying the serpent was more crafty than any beast of the field. | Genesis 2:25; Genesis 3:1 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |
| w11-2 | Text says | The word for crafty in Genesis 3:1 is used in Proverbs of the prudent. | Proverbs 12:16; Proverbs 14:15 | SUPPORTED | Matched in a separate pass. |
| w11-3 | Translation note | KJV reads “subtil” (an older spelling of “subtle”), ASV reads “subtle,” YLT reads “subtile,” and BSB reads “crafty.” The NLT reads “the shrewdest of all the wild animals.” | Genesis 3:1 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w12 · Teshuqah (e1-1)

- Hebrew (WLC) in Genesis 3:16: תְּשׁוּקָתֵךְ · dictionary form תְּשׁוּקָה · Strong’s H8669
- Lexicon (verbatim): Strong’s H8669 (teshuqah): “a longing”
- NLT phrase at Genesis 3:16: “desire to control your husband”
- Mechanical checks: 18 / 18 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w12-1 | Text says | This Hebrew word appears in only three places in the Hebrew Bible: Genesis 3:16, Genesis 4:7, and Song of Songs 7:10. | Genesis 3:16; Genesis 4:7; Song of Songs 7:10 | SUPPORTED | Matched in a separate pass. |
| w12-2 | Text is silent | Genesis 3:16 does not say what the woman’s desire is for beyond saying it will be toward her husband, and it says next that he will rule over her. | Genesis 3:16 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |
| w12-3 | Translation note | KJV, ASV, YLT, and BSB all say only “desire” in Genesis 3:16, without adding “to control.” The NLT reads “you will desire to control your husband,” and in Genesis 4:7 says sin is “eager to control you.” | Genesis 3:16; Genesis 4:7 | REWRITTEN → SUPPORTED | “give no further object” was vague; reworded to what the verses show. |

### w13 · Qanah (e1-1)

- Hebrew (WLC) in Genesis 4:1: קָנִיתִי · dictionary form קָנָה · Strong’s H7069
- Lexicon (verbatim): Strong’s H7069 (qanah): “to erect, i.e. create; by extension, to procure, especially by purchase (causatively, sell); by implication to own”; Strong’s notes that the name Cain (H7014) is “with a play upon the affinity to” this word
- NLT phrase at Genesis 4:1: “produced”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w13-1 | Text says | In Genesis 4:1 Eve says, after Cain’s birth, that she has gotten a man with the LORD’s help, using the verb qanah. | Genesis 4:1 | REWRITTEN → SUPPORTED | the verse does not say she names the birth; reworded. |
| w13-2 | Text says | In Genesis 14:19 and 14:22 the same verb is used of God Most High as “Creator” or “possessor” of heaven and earth. | Genesis 14:19; Genesis 14:22 | SUPPORTED | Matched in a separate pass. |
| w13-3 | Translation note | In Genesis 4:1 KJV, ASV, and YLT read “gotten,” BSB reads “brought forth,” and the NLT reads “produced.” In Genesis 14:19 KJV and ASV read “possessor,” YLT reads “possessing,” and BSB and the NLT read “Creator.” | Genesis 4:1; Genesis 14:19 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w14 · Nephilim (e1-1)

- Hebrew (WLC) in Genesis 6:4: הַנְּפִלִים · dictionary form נְפִיל · Strong’s H5303
- Lexicon (verbatim): Strong’s H5303 (nephil): “properly, a feller, i.e. a bully or tyrant”; its KJV rendering is “giant”
- NLT phrase at Genesis 6:4: “giant Nephilites”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w14-1 | Text says | The word appears only twice in the Hebrew Bible: Genesis 6:4 and Numbers 13:33. | Genesis 6:4; Numbers 13:33 | SUPPORTED | Matched in a separate pass. |
| w14-2 | Text says | Genesis 6:4 says the Nephilim were on the earth in those days “and also after that.” | Genesis 6:4 | SUPPORTED | Matched in a separate pass. |
| w14-3 | Text is silent | Genesis 6:4 does not say who the Nephilim’s parents were, and it gives no measurement of their size. | Genesis 6:4 | SUPPORTED | Matched in a separate pass. |
| w14-4 | Translation note | KJV reads “giants” in Genesis 6:4, ASV and BSB keep “Nephilim,” and YLT reads “fallen ones.” The NLT reads “giant Nephilites.” | Genesis 6:4 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w15 · Chen (e1-1)

- Hebrew (WLC) in Genesis 6:8: חֵן · dictionary form חֵן · Strong’s H2580
- Lexicon (verbatim): Strong’s H2580 (chen): “graciousness, i.e. subjective (kindness, favor) or objective (beauty)”; its KJV renderings include “favour” and “grace”
- NLT phrase at Genesis 6:8: “favor”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w15-1 | Text says | Genesis 6:8 is the first place the word chen appears in the Hebrew Bible. | Genesis 6:8 | SUPPORTED | Matched in a separate pass. |
| w15-2 | Text says | Genesis uses chen again where Lot (19:19), Jacob (33:10), and Joseph (39:4) find favor in someone’s sight. | Genesis 19:19; Genesis 33:10; Genesis 39:4 | REWRITTEN → SUPPORTED | the cited verses do not name the angels or Esau; reworded to what they say. |
| w15-3 | Translation note | KJV and YLT read “found grace” in Genesis 6:8, and ASV and BSB read “found favor.” The NLT reads “found favor.” | Genesis 6:8 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w16 · Tamim (e1-1)

- Hebrew (WLC) in Genesis 6:9: תָּמִים · dictionary form תָּמִים · Strong’s H8549, H8535
- Lexicon (verbatim): Strong’s H8549 (tamim): “entire (literally, figuratively or morally); also (as noun) integrity, truth”; its KJV renderings include “without blemish,” “complete,” and “perfect”; Strong’s derives it, and the related H8535 (tam), from H8552, “to complete”
- NLT phrase at Genesis 6:9: “blameless”
- Mechanical checks: 25 / 25 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w16-1 | Text says | Genesis 6:9 calls Noah tamim in his generation, and in Genesis 17:1 God tells Abram to walk before him and be tamim. | Genesis 6:9; Genesis 17:1 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |
| w16-2 | Text says | Exodus uses tamim of the lamb for the Passover. | Exodus 12:5 | SUPPORTED | Matched in a separate pass. |
| w16-3 | Text says | Job 1:1 calls Job tam, a related word. | Job 1:1 | SUPPORTED | Matched in a separate pass. |
| w16-4 | Translation note | KJV, ASV, and YLT read “perfect” in Genesis 6:9, and BSB reads “blameless.” The NLT reads “blameless.” The KJV’s “perfect” here means complete, in line with Strong’s “entire.” | Genesis 6:9 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |

### w17 · Tevah (e1-1)

- Hebrew (WLC) in Genesis 6:14: תֵּבַת · dictionary form תֵּבָה · Strong’s H8392
- Lexicon (verbatim): Strong’s H8392 (tevah): “a box”; its KJV rendering is “ark”
- NLT phrase at Genesis 6:14: “boat”
- Mechanical checks: 18 / 18 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w17-1 | Text says | Outside the flood story, this word appears only in Exodus 2, for the basket in which the baby Moses is placed. | Exodus 2:3; Exodus 2:5 | SUPPORTED | Matched in a separate pass. |
| w17-2 | Translation note | KJV, ASV, YLT, and BSB all read “ark” in Genesis 6:14, and the NLT reads “boat.” In Exodus 2:3 KJV, ASV, and YLT read “ark,” while BSB and the NLT read “basket.” | Genesis 6:14; Exodus 2:3 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w18 · Kapar (e1-1)

- Hebrew (WLC) in Genesis 6:14: וְכָפַרְתָּ · dictionary form כָּפַר · Strong’s H3722
- Lexicon (verbatim): Strong’s H3722 (kapar): “to cover (specifically with bitumen); figuratively, to expiate or condone, to placate or cancel”
- NLT phrase at Genesis 6:14: “waterproof it with tar”
- Mechanical checks: 22 / 22 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w18-1 | Text says | In Genesis 6:14 God tells Noah to cover the ark with pitch inside and out, using the verb kapar, and the noun kofer for the pitch. | Genesis 6:14 | SUPPORTED | Matched in a separate pass. |
| w18-2 | Text says | The Hebrew Bible uses the verb kapar for making atonement, for example in Leviticus 16, where atonement is made on the tenth day of the seventh month. | Leviticus 16:29-30 | REWRITTEN → SUPPORTED | the cited verse names the tenth day of the seventh month, not the day by name; reworded to match. |
| w18-3 | Text is silent | Genesis 6:14 does not comment on any connection between the pitch and atonement. | Genesis 6:14 | SUPPORTED | Matched in a separate pass. |
| w18-4 | Translation note | KJV and ASV read “pitch it within and without with pitch,” and BSB reads “coat it with pitch.” The NLT reads “waterproof it with tar.” | Genesis 6:14 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |

### w19 · Nichoach (e1-1)

- Hebrew (WLC) in Genesis 8:21: הַנִּיחֹחַ · רֵיחַ · dictionary form נִיחוֹחַ / רֵיחַ · Strong’s H5207, H7381
- Lexicon (verbatim): Strong’s H7381 (reyach): “odor (as if blown)”; H5207 (nichoach): “properly, restful, i.e. pleasant; abstractly, delight”, derived from H5117, “to rest”
- NLT phrase at Genesis 8:21: “pleased with the aroma”
- Mechanical checks: 24 / 24 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w19-1 | Text says | Genesis 8:20-21 says Noah offered burnt offerings on the altar and the LORD smelled the pleasing aroma. | Genesis 8:20-21 | SUPPORTED | Matched in a separate pass. |
| w19-2 | Text says | The same pair of Hebrew words, reyach and nichoach, appears in the offering instructions of Exodus and Leviticus. | Exodus 29:18; Leviticus 1:9 | SUPPORTED | Matched in a separate pass. |
| w19-3 | Translation note | KJV reads “sweet savour,” ASV reads “sweet savor,” YLT reads “sweet fragrance,” and BSB reads “pleasing aroma.” The KJV’s “savour” means smell. The NLT reads “pleased with the aroma of the sacrifice.” | Genesis 8:21 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w20 · Qeshet (e1-1)

- Hebrew (WLC) in Genesis 9:13: קַשְׁתִּי · dictionary form קֶשֶׁת · Strong’s H7198
- Lexicon (verbatim): Strong’s H7198 (qeshet): “a bow”
- NLT phrase at Genesis 9:13: “rainbow”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w20-1 | Text says | In Genesis 9:13 God says he sets his qeshet in the cloud as the sign of the covenant. | Genesis 9:12-13 | SUPPORTED | Matched in a separate pass. |
| w20-2 | Text says | Genesis 27:3 uses the same word for the bow Esau is told to take to hunt game. | Genesis 27:1-3 | REWRITTEN → SUPPORTED | reference widened so the cited text names Esau. |
| w20-3 | Text is silent | Genesis 9:12-17 calls the bow a sign of the covenant but does not explain why this image was chosen. | Genesis 9:12-17 | REWRITTEN → SUPPORTED | claim covered the whole chapter but only 9:12-17 was cited; narrowed to the cited verses. |
| w20-4 | Translation note | KJV, ASV, and YLT read “bow” in Genesis 9:13, while BSB and the NLT read “rainbow.” In Genesis 27:3 each of KJV, ASV, YLT, and BSB reads “bow.” | Genesis 9:13; Genesis 27:3 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w21 · Satan (e1-4)

- Hebrew (WLC) in Job 1:6: הַשָּׂטָן · dictionary form שָׂטָן · Strong’s H7854
- Lexicon (verbatim): Strong’s H7854 (satan): “an opponent; especially (with the article prefixed) Satan, the arch-enemy of good”; its KJV renderings include “adversary” and “Satan”
- NLT phrase at Job 1:6: “the Accuser, Satan”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w21-1 | Text says | In Job 1:6 the Hebrew word has the definite article attached to it (ha-satan). | Job 1:6 | REWORDED (mechanical stage) → SUPPORTED | A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check. |
| w21-2 | Text says | The same Hebrew word is used of human opponents, as when the Philistine commanders say David might become their adversary in battle, and when the LORD raises up an adversary against Solomon. | 1 Samuel 29:4; 1 Kings 11:14 | REWRITTEN → SUPPORTED | “fear” is an inference; reworded to what they say. |
| w21-3 | Translation note | KJV, ASV, and BSB read “Satan” in Job 1:6, and YLT reads “the Adversary.” The NLT reads “the Accuser, Satan.” | Job 1:6 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w22 · Goel (e1-4)

- Hebrew (WLC) in Job 19:25: גֹּאֲלִי · dictionary form גָּאַל · Strong’s H1350
- Lexicon (verbatim): Strong’s H1350 (gaal): “to redeem (according to the Oriental law of kinship), i.e. to be the next of kin (and as such to buy back a relative’s property, marry his widow, etc.)”
- NLT phrase at Job 19:25: “Redeemer”
- Mechanical checks: 23 / 23 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w22-1 | Text says | Leviticus 25:25 uses this Hebrew root for a nearest relative who may come and redeem property a poor brother has sold. | Leviticus 25:25 | SUPPORTED | Matched in a separate pass. |
| w22-2 | Text says | Ruth 3:9 uses the same word when Ruth tells Boaz he is a near kinsman. | Ruth 3:2-9 | REWRITTEN → SUPPORTED | Boaz is not named in 3:9; Ruth 3:2-9 cited, and the unverified “participle form” was dropped. |
| w22-3 | Text says | Exodus 6:6 uses the verb of God redeeming Israel from Egypt. | Exodus 6:6 | SUPPORTED | Matched in a separate pass. |
| w22-4 | Translation note | KJV, ASV, YLT, and BSB all read “Redeemer” in Job 19:25, as does the NLT. In Ruth 3:9 KJV and ASV read “near kinsman,” YLT reads “redeemer,” BSB reads “kinsman-redeemer,” and the NLT reads “family redeemer.” | Job 19:25; Ruth 3:9 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w23 · Chesed (e1-5)

- Hebrew (WLC) in Genesis 24:12: חֶסֶד · dictionary form חֵסֵד · Strong’s H2617
- Lexicon (verbatim): Strong’s H2617 (chesed): “kindness; by implication (towards God) piety; rarely (by opposition) reproof, or (subject.) beauty”; its KJV renderings include “kindness,” “loving-kindness,” “mercy,” and “favour”
- NLT phrase at Genesis 24:12: “unfailing love”
- Mechanical checks: 19 / 19 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w23-1 | Text says | In Genesis 24:12 Abraham’s servant asks the LORD to show chesed to his master Abraham. | Genesis 24:12 | SUPPORTED | Matched in a separate pass. |
| w23-2 | Text says | Genesis 39:21 says the LORD was with Joseph in prison and extended chesed to him. | Genesis 39:21 | SUPPORTED | Matched in a separate pass. |
| w23-3 | Translation note | In Genesis 24:12 KJV, ASV, YLT, and BSB all read “kindness,” and the NLT reads “unfailing love.” In Genesis 39:21 KJV reads “mercy,” ASV, YLT, and BSB read “kindness,” and the NLT reads “faithful love.” | Genesis 24:12; Genesis 39:21 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w24 · Sullam (e1-5)

- Hebrew (WLC) in Genesis 28:12: סֻלָּם · dictionary form סֻלָּם · Strong’s H5551
- Lexicon (verbatim): Strong’s H5551 (sullam): “a stair-case”; its KJV rendering is “ladder”
- NLT phrase at Genesis 28:12: “stairway”
- Mechanical checks: 18 / 18 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w24-1 | Text says | Genesis 28:12 is the only place the word sullam appears in the Hebrew Bible. | Genesis 28:12 | SUPPORTED | Matched in a separate pass. |
| w24-2 | Text says | Jacob’s dream shows the sullam set on the earth with its top reaching heaven and the angels of God going up and down on it. | Genesis 28:12 | SUPPORTED | Matched in a separate pass. |
| w24-3 | Translation note | KJV, ASV, YLT, and BSB all read “ladder,” and the NLT reads “stairway.” | Genesis 28:12 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w25 · Yisrael (e1-5)

- Hebrew (WLC) in Genesis 32:28: יִשְׂרָאֵל · שָׂרִיתָ · dictionary form יִשְׂרָאֵל / שָׂרָה · Strong’s H3478, H8280
- Lexicon (verbatim): Strong’s H3478 (Yisrael): “he will rule as God”; H8280 (sarah): “to prevail”; its KJV rendering is “have power (as a prince)”
- NLT phrase at Genesis 32:28: “fought with God”
- Mechanical checks: 17 / 17 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w25-1 | Text says | Genesis 32:28 gives a reason for the new name Israel: Jacob has struggled with God and with men and has prevailed. | Genesis 32:28 | REWRITTEN → SUPPORTED | “contended” is not in the cited versions; BSB reads “struggled.” |
| w25-2 | Translation note | The versions render the verse’s verb in different ways: KJV “as a prince hast thou power,” ASV “striven,” YLT “been a prince,” and BSB “struggled.” The NLT reads “fought with God and with men and have won.” | Genesis 32:28 | REWRITTEN → SUPPORTED | KJV and YLT both say “prince,” so “differently in each version” overstated it. |

### w26 · Sheol (e1-5)

- Hebrew (WLC) in Genesis 37:35: שְׁאֹלָה · dictionary form שְׁאוֹל · Strong’s H7585
- Lexicon (verbatim): Strong’s H7585 (sheol): “Hades or the world of the dead (as if a subterranean retreat), including its accessories and inmates”; its KJV renderings are “grave,” “hell,” and “pit”
- NLT phrase at Genesis 37:35: “my grave”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w26-1 | Text says | In Genesis 37:35 Jacob says he will go down to Sheol to his son, mourning, after concluding that a wild animal has devoured Joseph. | Genesis 37:33; Genesis 37:35 | REWRITTEN → SUPPORTED | Jacob himself says so after seeing the robe; he is not “told.” |
| w26-2 | Text says | Job uses the same Hebrew word, for example when he asks to be hidden in Sheol until God’s anger has passed. | Job 14:13 | SUPPORTED | Matched in a separate pass. |
| w26-3 | Translation note | In Genesis 37:35 ASV, YLT, and BSB read “Sheol,” and KJV reads “the grave.” The KJV also renders this word “hell,” as in Deuteronomy 32:22. The NLT reads “my grave” in Genesis 37:35 and “the grave” in Job 14:13. | Genesis 37:35; Deuteronomy 32:22; Job 14:13 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |
