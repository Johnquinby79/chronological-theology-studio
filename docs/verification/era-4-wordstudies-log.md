# Era 4 Key Word Studies verification log

Audit trail for the Era 4 Key Word Studies pool in `preview/index.html` (source: `tools/content_words_era4.py`). Process: [docs/ACCURACY_STANDARD.md](../ACCURACY_STANDARD.md). Same standard as the translation notes in [era-4-log.md](era-4-log.md).

Witnesses: Berean Standard Bible and World English Bible (public domain) for “what the text says”; KJV, ASV, YLT and BSB as literal witnesses for translation notes; Strong’s Hebrew lexicon (verbatim quotations); Open Scriptures Hebrew Bible (WLC text) for the Hebrew form, aligned with the Berean interlinear.

## Summary

- Words in the pool: **13** (e4-2, 2 Kings 1–14; Jonah: **1**; e4-3, Isaiah 1–27; Amos; Hosea; Micah: **7**; e4-4, 2 Kings 18–21; Isaiah 28–66: **3**; e4-5, 2 Kings 22–25; Jeremiah 1–40: **2**). The Key Word Studies section is one pool per era; each word carries its reading block.
- Claim lines checked: **38** (28 text says, 0 text is silent, 10 translation notes).
- Mechanical checks: **243 / 243** pass, plus the overlap check below.
- Blind check (claim plus verse text only): **36** kept as drafted, **2** rewritten more narrowly and re-checked, **0** added during verification and checked, **0** whole lines cut.
- Mechanical stage: **0** lines were reworded because the mechanical quotation check did not find a quoted phrase in the cited verse.
- Cut from the words that were already on the page: **2** unsourced or interpretive claims (below). The words themselves were kept and re-verified.
- Overlap with Era 4 translation-note words (every Strong’s number used in a translation note in this era’s Go Deeper blocks or guides): **none**.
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
| Mishpat & Tsedeqah (original card) | The words mean “not just courtroom fairness, but restorative social equity (mishpat) and right-relatedness across community (tsedeqah).” | CUT: an interpretive contrast with no source. Kept: the Strong’s definitions, quoted verbatim, and Amos 5:24; Isaiah 5:7 added, where the Hebrew spelling of each pair is checked. |
| Chesed (original card) | “Covenant loyalty that sticks through betrayal—dramatized in Hosea’s marriage to Gomer.” | CUT: a reading of Hosea, not something the lexicon or Hosea 6:6 states. Kept: Hosea 6:6, its renderings in four literal versions, and Jesus’ quotation in Matthew 9:13. The card cites the verse reference given on the original card (Hosea 6:6). |
| shalom | (considered) | H7965 is already a translation-note word in this era. |
| darash (“seek”) | (considered) | H1875 is already a translation-note word in this era. |
| ra‘ah (“disaster / evil”) in Jonah | (considered) | H7451 is already a translation-note word in this era. |
| almah (Isaiah 7:14) | (considered) | All four literal versions and the NLT read “virgin,” so there is no rendering difference to show, and a fair treatment of the debate over this word needs more than the open lexicon; left out rather than treated briefly. |

## Words

### w01 · Mishpat & Tsedaqah (e4-3)

- Hebrew (WLC) in Isaiah 5:7: לְמִשְׁפָּט · לִצְדָקָה · dictionary form מִשְׁפָּט / צְדָקָה · Strong’s H4941, H6666, H4939, H6818
- Lexicon (verbatim): Strong’s H4941 (mishpâṭ): “properly, a verdict (favorable or unfavorable) pronounced judicially… abstractly, justice”; H6666 (tsᵉdâqâh): “rightness (abstractly), subjectively (rectitude), objectively (justice), morally (virtue)”; H4939 (mispâch): “slaughter”; H6818 (tsaʻăqâh): “a shriek”
- NLT phrase at Isaiah 5:7: “cries of violence”
- Mechanical checks: 25 / 25 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w01-1 | Text says | Amos 5:24 pairs the two words: “let justice roll on like a river, and righteousness like an ever-flowing stream.” | Amos 5:24 | SUPPORTED | Matched in a separate pass. |
| w01-2 | Text says | In Isaiah 5:7 the LORD looked for justice but saw bloodshed, for righteousness but heard a cry of distress. | Isaiah 5:7 | SUPPORTED | Matched in a separate pass. |
| w01-3 | Text says | In Hebrew the four nouns of Isaiah 5:7 are mishpâṭ and mispâch (“slaughter”), tsᵉdâqâh and tsaʻăqâh (“a shriek”), each pair differing by a single letter in spelling. | Isaiah 5:7 | SUPPORTED | spelling checked against the WLC consonants: משפט / משפח and צדקה / צעקה each differ by one letter; glosses quoted from Strong’s. |
| w01-4 | Translation note | In Isaiah 5:7 KJV pairs “judgment” with “oppression” and “righteousness” with “a cry”; BSB has “bloodshed” and “a cry of distress.” The NLT reads “oppression” and “cries of violence.” No English version keeps the Hebrew sound pattern. | Isaiah 5:7 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w02 · Chesed (e4-3)

- Hebrew (WLC) in Hosea 6:6: חֶסֶד · dictionary form חֵסֵד · Strong’s H2617
- Lexicon (verbatim): Strong’s H2617 (chêçêd): “kindness; by implication (towards God) piety”; KJV renderings include “favour… (loving-) kindness, merciful (kindness), mercy, pity”
- NLT phrase at Hosea 6:6: “I want you to show love”
- Mechanical checks: 18 / 18 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w02-1 | Text says | In Hosea 6:6 God says, “I desire mercy, not sacrifice, and the knowledge of God rather than burnt offerings.” | Hosea 6:6 | SUPPORTED | Matched in a separate pass. |
| w02-2 | Text says | In Matthew 9:13 Jesus tells his hearers to go and learn what this means: “I desire mercy, not sacrifice.” | Matthew 9:13 | SUPPORTED | Matched in a separate pass. |
| w02-3 | Translation note | In Hosea 6:6 KJV and BSB read “mercy,” ASV “goodness,” and YLT “kindness.” The NLT reads “I want you to show love.” | Hosea 6:6 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w03 · Navi (“prophet”) (e4-3)

- Hebrew (WLC) in Amos 7:14: נָבִיא · dictionary form נָבִיא · Strong’s H5030, H7203
- Lexicon (verbatim): Strong’s H5030 (nâbîyʼ): “a prophet or (generally) inspired man”; H7203 (rôʼeh): “a seer (as often rendered)”
- NLT phrase at Amos 7:14: “never trained to be one”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w03-1 | Text says | Amos tells Amaziah that he was not a prophet nor the son of a prophet, but a herdsman and a tender of sycamore-fig trees. | Amos 7:12-14 | REWRITTEN → SUPPORTED | Amaziah is named in 7:12 (and in KJV 7:14), not in BSB 7:14; reference widened to 7:12–14. |
| w03-2 | Text says | 1 Samuel 9:9 notes that “the prophet of today was formerly called the seer.” | 1 Samuel 9:9 | SUPPORTED | Matched in a separate pass. |
| w03-3 | Translation note | In Amos 7:14 KJV reads “neither was I a prophet’s son,” and BSB “nor was I the son of a prophet.” The NLT reads “I was never trained to be one.” | Amos 7:14 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w04 · Immanuel (e4-3)

- Hebrew (WLC) in Isaiah 7:14: עִמָּנוּ · dictionary form עִמָּנוּאֵל · Strong’s H6005
- Lexicon (verbatim): Strong’s H6005 (ʻImmânûwʼêl): “Immanuel, a type name of Isaiah’s son”; “with us (is) God”
- NLT phrase at Isaiah 8:10: “God is with us”
- Mechanical checks: 14 / 14 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w04-1 | Text says | Isaiah 7:14 gives the sign of a son who will be called Immanuel. | Isaiah 7:14 | SUPPORTED | Matched in a separate pass. |
| w04-2 | Text says | Isaiah 8:10 ends with the same Hebrew words as a sentence: “God is with us.” | Isaiah 8:10 | SUPPORTED | checked in the WLC: Isaiah 8:10 ends with עִמָּנוּ (H5973 with suffix) and אֵל (H410), the parts Strong’s gives for H6005. |
| w04-3 | Text says | Matthew 1:23 quotes Isaiah 7:14 and translates the name: “God with us.” | Matthew 1:23 | SUPPORTED | Matched in a separate pass. |

### w05 · Shear-jashub (e4-3)

- Hebrew (WLC) in Isaiah 7:3: וּשְׁאָר · dictionary form שְׁאָר יָשׁוּב · Strong’s H7610, H7605, H7725
- Lexicon (verbatim): Strong’s H7610 (Shᵉʼâr Yâshûwb): “the symbolic name of one of Isaiah’s sons”; “a remnant will return”
- NLT phrase at Isaiah 10:21: “A remnant will return”
- Mechanical checks: 16 / 16 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w05-1 | Text says | The LORD tells Isaiah to go out with his son Shear-jashub to meet King Ahaz. | Isaiah 7:3 | SUPPORTED | Matched in a separate pass. |
| w05-2 | Text says | Isaiah 10:21 uses the same two words as a sentence: “A remnant will return—a remnant of Jacob—to the Mighty God.” | Isaiah 10:21 | SUPPORTED | Matched in a separate pass. |

### w06 · Lo-ruhamah and Lo-ammi (e4-3)

- Hebrew (WLC) in Hosea 1:6: לֹא · dictionary form לֹא רֻחָמָה · Strong’s H3819, H3818
- Lexicon (verbatim): Strong’s H3819 (Lôʼ Ruchâmâh): “not pitied”; H3818 (Lôʼ ʻAmmîy): “not my people”
- NLT phrase at Hosea 2:23: “Not my people”
- Mechanical checks: 21 / 21 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w06-1 | Text says | Hosea is told to name his daughter Lo-ruhamah, because the LORD will no longer have compassion on the house of Israel. | Hosea 1:6 | SUPPORTED | Matched in a separate pass. |
| w06-2 | Text says | He is told to name a son Lo-ammi, “for you are not My people, and I am not your God.” | Hosea 1:9 | SUPPORTED | Matched in a separate pass. |
| w06-3 | Text says | Hosea 2:23 reverses both names: the LORD will have compassion on “No Compassion” and will say to “Not My People,” “You are My people.” | Hosea 2:23 | SUPPORTED | Matched in a separate pass. |
| w06-4 | Translation note | In Hosea 2:23 YLT keeps the names “Lo-Ruhamah” and “Lo-Ammi”; BSB translates them “No Compassion” and “Not My People.” The NLT reads “Not loved” and “Not my people.” | Hosea 2:23 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w07 · Nacham (“relent”) (e4-2)

- Hebrew (WLC) in Jonah 3:10: וַיִּנָּחֶם · dictionary form נָחַם · Strong’s H5162
- Lexicon (verbatim): Strong’s H5162 (nâcham): “properly, to sigh, i.e. breathe strongly; by implication, to be sorry, i.e. (in a favorable sense) to pity, console or (reflexively) rue”
- NLT phrase at Jonah 3:10: “he changed his mind”
- Mechanical checks: 19 / 19 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w07-1 | Text says | When God sees that Nineveh has turned from its evil ways, he relents from the disaster he had threatened. | Jonah 3:10 | SUPPORTED | Matched in a separate pass. |
| w07-2 | Text says | Jonah then says he knew God is one who relents from sending disaster. | Jonah 4:2 | SUPPORTED | Matched in a separate pass. |
| w07-3 | Translation note | In Jonah 3:10 KJV and ASV read “God repented,” YLT “repenteth,” and BSB “He relented.” The NLT reads “he changed his mind.” | Jonah 3:10 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w08 · Nehushtan (e4-4)

- Hebrew (WLC) in 2 Kings 18:4: נְחֻשְׁתָּן · dictionary form נְחֻשְׁתָּן · Strong’s H5180
- Lexicon (verbatim): Strong’s H5180 (Nᵉchushtân): “something made of copper, i.e. the copper serpent of the Desert”; “from H5178 (נְחֹשֶׁת)”
- NLT phrase at 2 Kings 18:4: “The bronze serpent was called Nehushtan”
- Mechanical checks: 19 / 19 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w08-1 | Text says | Hezekiah breaks in pieces the bronze snake that Moses had made, because the Israelites had been burning incense to it. | 2 Kings 18:4 | SUPPORTED | Matched in a separate pass. |
| w08-2 | Text says | Numbers 21:9 tells how Moses made the bronze snake and set it on a pole. | Numbers 21:9 | SUPPORTED | Matched in a separate pass. |
| w08-3 | Translation note | In 2 Kings 18:4 KJV and ASV say “he called it Nehushtan,” and YLT translates the name, “a piece of brass.” BSB reads “the bronze snake called Nehushtan.” | 2 Kings 18:4 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w09 · Hephzibah and Beulah (e4-4)

- Hebrew (WLC) in Isaiah 62:4: חֶפְצִי · בְּעוּלָה · dictionary form חֶפְצִי בָּהּ / בָּעַל · Strong’s H2657, H1166
- Lexicon (verbatim): Strong’s H2657 (Chephtsîy bâhh): “my delight (is) in her”; H1166 (bâʻal): “to be master; hence, to marry”
- NLT phrase at Isaiah 62:4: “The City of God’s Delight”
- Mechanical checks: 17 / 17 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w09-1 | Text says | Isaiah 62 says Zion will no longer be called Forsaken and its land Desolate, but Hephzibah and Beulah. | Isaiah 62:1-4 | REWRITTEN → SUPPORTED | Zion is named in 62:1, not 62:4; reference widened to 62:1–4. |
| w09-2 | Translation note | KJV, ASV, and BSB keep the names “Hephzibah” and “Beulah”; YLT translates them “My delight [is] in her” and “Married.” The NLT reads “The City of God’s Delight” and “The Bride of God.” | Isaiah 62:4 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w10 · Ebed (“servant”) (e4-4)

- Hebrew (WLC) in Isaiah 42:1: עַבְדִּי · dictionary form עֶבֶד · Strong’s H5650
- Lexicon (verbatim): Strong’s H5650 (ʻebed): “a servant”; KJV renderings include “bondman, (bond-) servant”
- NLT phrase at Isaiah 42:1: “Look at my servant”
- Mechanical checks: 15 / 15 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w10-1 | Text says | Isaiah 41:8 calls Israel “My servant, Jacob, whom I have chosen.” | Isaiah 41:8 | SUPPORTED | Matched in a separate pass. |
| w10-2 | Text says | Isaiah 42:1 introduces “My Servant, whom I uphold,” on whom God puts his Spirit and who will bring justice to the nations. | Isaiah 42:1 | SUPPORTED | Matched in a separate pass. |
| w10-3 | Text says | Matthew 12:17–18 quotes Isaiah 42:1 about Jesus. | Matthew 12:15-18 | SUPPORTED | Matched in a separate pass. |

### w11 · Shuv (“return”) (e4-5)

- Hebrew (WLC) in Jeremiah 3:22: שׁוּבוּ · dictionary form שׁוּב · Strong’s H7725, H7726, H4878
- Lexicon (verbatim): Strong’s H7725 (shûwb): “to turn back (hence, away)… literally or figuratively”; H7726 (shôwbâb): “apostate”; H4878 (mᵉshûwbâh): “apostasy”; both from H7725
- NLT phrase at Jeremiah 3:22: “come back to me”
- Mechanical checks: 22 / 22 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w11-1 | Text says | Jeremiah 3:22 reads, “Return, O faithless children, and I will heal your faithlessness.” | Jeremiah 3:22 | SUPPORTED | Matched in a separate pass. |
| w11-2 | Text says | Strong’s derives both words for faithlessness in the verse from the verb “return,” so the verse uses one root three times. | Jeremiah 3:22 | SUPPORTED | Matched in a separate pass. |
| w11-3 | Translation note | KJV reads “Return, ye backsliding children” and “I will heal your backslidings,” and BSB “Return, O faithless children.” The NLT reads “My wayward children” and “come back to me.” | Jeremiah 3:22 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w12 · Shaqed (“almond”) (e4-5)

- Hebrew (WLC) in Jeremiah 1:11: שָׁקֵד · dictionary form שָׁקֵד · Strong’s H8247, H8245
- Lexicon (verbatim): Strong’s H8247 (shâqêd): “the almond (tree or nut; as being the earliest in bloom)”; from H8245 (shâqad): “to be alert, i.e. sleepless; hence to be on the lookout”
- NLT phrase at Jeremiah 1:12: “I am watching”
- Mechanical checks: 20 / 20 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w12-1 | Text says | Jeremiah sees “a branch of an almond tree,” and the LORD answers, “I am watching over My word to accomplish it.” | Jeremiah 1:11-12 | SUPPORTED | Matched in a separate pass. |
| w12-2 | Text says | Strong’s derives the word for almond from the verb for watching used in the next verse. | Jeremiah 1:11-12 | SUPPORTED | Matched in a separate pass. |
| w12-3 | Translation note | In Jeremiah 1:12 ASV reads “I watch over my word,” YLT and BSB “I am watching over My word,” and KJV “I will hasten my word.” The NLT reads “I am watching.” | Jeremiah 1:12 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |

### w13 · Qayits and Qets (e4-3)

- Hebrew (WLC) in Amos 8:2: קָיִץ · הַקֵּץ · dictionary form קַיִץ / קֵץ · Strong’s H7019, H7093
- Lexicon (verbatim): Strong’s H7019 (qayits): “harvest (as the crop), whether the product (grain or fruit) or the (dry) season”; H7093 (qêts): “an extremity”; KJV renderings include “end”
- NLT phrase at Amos 8:2: “A basket full of ripe fruit”
- Mechanical checks: 17 / 17 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w13-1 | Text says | Amos sees “a basket of summer fruit,” and the LORD says, “The end has come for My people Israel.” | Amos 8:2 | SUPPORTED | Matched in a separate pass. |
| w13-2 | Translation note | KJV, ASV, YLT, and BSB read “summer fruit” and “The end.” The NLT reads “ripe fruit” and “Israel is ripe for punishment.” | Amos 8:2 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |
