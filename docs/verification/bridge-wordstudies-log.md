# Intertestamental Bridge Key Word Studies verification log

Audit trail for the Intertestamental Bridge Key Word Studies pool in `preview/index.html` (source: `tools/content_words_bridge.py`). Process: [docs/ACCURACY_STANDARD.md](../ACCURACY_STANDARD.md). Same standard as the translation notes in [bridge-log.md](bridge-log.md).

Witnesses: Berean Standard Bible and World English Bible (public domain) for “what the text says”; KJV, ASV, YLT and BSB as literal witnesses for translation notes; Strong’s Greek lexicon (verbatim quotations); the Greek New Testament text of the Berean interlinear (Nestle base text, aligned with Strong’s numbers) for the Greek form.

## Summary

- Words in the pool: **2** (no block, New Testament usage: **1**; eb-2, Maccabean Revolt & Hasmoneans: **1**). The Key Word Studies section is one pool per era; each word carries its reading block.
- Claim lines checked: **11** (9 text says, 1 text is silent, 1 translation notes).
- Mechanical checks: **47 / 47** pass, plus the overlap check below.
- Blind check (claim plus verse text only): **10** kept as drafted, **1** rewritten more narrowly and re-checked, **0** added during verification and checked, **0** whole lines cut.
- Mechanical stage: **0** lines were reworded because the mechanical quotation check did not find a quoted phrase in the cited verse.
- Cut from the words that were already on the page: **2** unsourced or interpretive claims (below). The words themselves were kept and re-verified.
- Overlap with Intertestamental Bridge translation-note words (every Strong’s number used in a translation note in this era’s Go Deeper blocks or guides): **none**.
- Remaining in the preview with a non-SUPPORTED verdict: **0**.

Verdict key: SUPPORTED = matches the cited verse text in both BSB and WEB (translation notes: the quoted word is in each cited literal witness, and each NLT phrase is in the NLT verse). REWRITTEN = first-pass PARTIAL or UNSUPPORTED; narrowed to what the verses say, then re-checked. CUT = removed.

## Method notes

- **Selection.** A word is included only where the Greek carries range, wordplay, repetition or a link that an English rendering can hide, and where every statement could be checked. Candidates where the NLT already matches the literal reading and nothing is lost were not drafted.
- **Lexicon.** Every quotation from Strong’s is checked verbatim against the Strong’s Greek entry (definition, KJV usage or derivation fields).
- **Greek form.** The Greek shown for each word is the form in the cited verse in the Greek text of the Berean interlinear, found by its Strong’s number.
- **Occurrence facts.** Statements such as “appears only in…” are counted from the interlinear Strong’s tagging and the Greek text (see each word’s fact checks below).
- **Archaic KJV guard.** Where a translation note cites a KJV word whose meaning has changed (subtil, savour, dress, perfect, hell), the line must say what the old word meant (“older spelling,” “means smell,” “tend or cultivate,” “means complete,” “world of the dead”), so the KJV is not read as a mistranslation.
- **Neutral wording.** Lines are scanned for judgmental words (wrong, mistranslation, hidden meaning, real meaning, scholars say, and similar). “Text is silent” lines state only that the cited passage does not say something, and the passage was searched for the relevant words.
- **NLT.** The NLT is quoted in short phrases only (a few words), fetched one verse at a time to confirm each phrase appears, and is not stored in this repository. Links open the NLT on Bible Gateway.
- **Blind check.** Each claim was re-read with only its text and the cited verse text (BSB and WEB; KJV, ASV, YLT, BSB and the NLT verse for translation notes). Anything doubtful was narrowed or cut.

## Cut or not carried over

| Source | Claim | Outcome |
|---|---|---|
| Synagoge (original card) | “Greek for ‘gathering together.’ Absent in the Old Testament, synagogues grew during exile and the 400-year gap as local hubs for Torah reading and prayer.” | NARROWED: the word and its sense are kept from Strong’s G4864 and G4863 and from Luke 4:16, Acts 15:21 and James 2:2. “Absent in the Old Testament” is not carried over: the KJV and ASV of Psalm 74:8 read “synagogues of God” (BSB “every place where God met us”), so the statement is at least translation-dependent. “Grew during exile and the 400-year gap” is a historical reconstruction that no cited text states, and it is not carried over. |
| Septuagint (LXX) (original card) | “Named for the traditional ‘70’ translators in Alexandria. Roughly two-thirds of Old Testament quotations in the New Testament follow the Septuagint wording.” | CUT: “Septuagint” is the name of a translation, not a word in the biblical text, so it cannot be checked as a word study against a verse and a Strong’s entry. The “70 translators” tradition and the “two-thirds” figure have no source in the verification set. Not carried over. |
| Words from 1–2 Maccabees and Wisdom | (considered) | Strong’s numbers and the open Greek text used here cover only the 66-book canon, so words in the deuterocanonical books cannot be checked against a lexicon entry and a Greek form. Their verses are used only as tagged supporting lines. |
| Words from 1 Enoch and the Dead Sea Scrolls | (considered) | No open, verifiable text with a lexicon is available in the verification set. |
| Hosanna, Pharisee, Sadducee | (considered) | These belong to the Gospel readings (Era 6), where the words occur. |

## Words

### w01 · Synagōgē (“synagogue,” “gathering”) (no single reading block)

- Greek (Berean GNT) in Luke 4:16: συναγωγήν · dictionary form συναγωγή · Strong’s G4864
- Lexicon (verbatim): Strong’s G4864 (synagōgḗ): “an assemblage of persons; specially, a Jewish ‘synagogue’ (the meeting or the place); by analogy, a Christian church”; “from (the reduplicated form of) G4863 (συνάγω)”; G4863 (synágō): “to lead together, i.e. collect or convene”
- NLT phrase at Luke 4:16: “to the synagogue on the Sabbath”
- Mechanical checks: 19 / 19 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w01-1 | Text says | In Nazareth, “As was His custom, He entered the synagogue on the Sabbath.” There He stood up to read. | Luke 4:16 | SUPPORTED | Matched in a separate pass. |
| w01-2 | Text says | At the meeting in Jerusalem in Acts 15, James says that Moses “is read in the synagogues on every Sabbath.” | Acts 15:13; Acts 15:21 | SUPPORTED | Matched in a separate pass. |
| w01-3 | Text says | James 2:2 uses the same word for the gathering of the “brothers” he addresses in 2:1: the WEB reads “comes into your synagogue,” the BSB “your meeting,” and the KJV “your assembly.” | James 2:1; James 2:2 | REWRITTEN → SUPPORTED | “the gathering of those who hold faith in our glorious Lord Jesus Christ” leaned on the BSB wording of 2:1 (the WEB reads “don’t hold the faith… with partiality”); now says only that James addresses “brothers” (2:1) and uses the word for their gathering, which Strong’s supports (“by analogy, a Christian church”). |
| w01-4 | Text says | Strong’s defines the word as “an assemblage of persons” and, specially, a Jewish synagogue, “the meeting or the place.” | Luke 4:16 | SUPPORTED | Matched in a separate pass. |

### w02 · Enkainia (“Dedication”) (eb-2)

- Greek (Berean GNT) in John 10:22: ἐνκαίνια · dictionary form ἐγκαίνια · Strong’s G1456
- Lexicon (verbatim): Strong’s G1456 (enkaínia): “innovatives, i.e. (specially) renewal (of religious services after the Antiochian interruption)”; KJV usage “dedication”; “neuter plural of a presumed compound from G1722 (ἐν) and G2537 (καινός)”
- NLT phrase at John 10:22: “the Festival of Dedication”
- Mechanical checks: 28 / 28 pass

| ID | Type | Claim as published | Scripture | Verdict | Notes |
|---|---|---|---|---|---|
| w02-1 | Text says | John 10:22 names a feast in Jerusalem: “At that time the Feast of Dedication took place in Jerusalem. It was winter.” | John 10:22 | SUPPORTED | Matched in a separate pass. |
| w02-2 | Text says | Jesus was then “walking in the temple courts in Solomon’s Colonnade.” | John 10:23 | SUPPORTED | Matched in a separate pass. |
| w02-3 | Text says | This is the only verse in the New Testament where the word occurs. | John 10:22 | SUPPORTED | Occurrence fact: G1456 is tagged only in John 10:22 in the Berean interlinear. |
| w02-4 | Text says | Strong’s describes the word as “renewal (of religious services after the Antiochian interruption).” | John 10:22 | SUPPORTED | Matched in a separate pass. |
| w02-5 | Text is silent | John 10:22–23 does not explain how the feast began. | John 10:22-23 | SUPPORTED | Absence: John 10:22–23 (BSB, WEB) say nothing about the feast’s origin, Judas, the Maccabees or Antiochus. |
| w02-6 | Text says · tagged deuterocanonical | 1 Maccabees 4:59 records that Judas and the congregation of Israel ordained “that the days of the dedication of the altar should be kept in their seasons from year to year for eight days.” | 1 Maccabees 4:59 | SUPPORTED | Deuterocanonical line, tagged on the page; quotation matched in the WEB of 1 Maccabees 4:59 (KJV with Apocrypha agrees in sense). The line does not claim that John 10:22 refers to this festival; only Strong’s gloss in w02-4 makes that link, and it is quoted as Strong’s. |
| w02-7 | Translation note | In John 10:22 KJV and ASV read “the feast of the dedication,” YLT “the dedication,” and BSB “the Feast of Dedication.” The NLT reads “at the time of Hanukkah, the Festival of Dedication.” | John 10:22 | SUPPORTED | Matched in a separate pass. Each literal witness word and each NLT phrase found in its verse. |
