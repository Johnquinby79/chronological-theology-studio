# Go Deeper: how the guided seminars work

This is the design for the built-in guided seminars in the Seminar Tutor tab. Era 1 (Beginnings & Patriarchs) is written as a sample in the [preview](https://johnquinby79.github.io/chronological-theology-studio/preview/). The live site is unchanged.

## The idea in one paragraph

Every reading block gets a short, pre-written seminar arranged in five layers. You start at the surface (what the passage says) and tap **Go Deeper** to open the next layer. Inside a layer, smaller **"Go deeper"** branches open extra detail, such as translation notes or what the text leaves unsaid. Nothing is generated on the fly. Every statement was checked before publishing and points back to the verse it comes from.

## The five layers

| # | Layer | Purpose | Typical content | How Scripture anchors it |
|---|---|---|---|---|
| 1 | **Observe** | What the text says | Plain summary of events and statements, in order | Every line cites the verse(s) it summarizes; checked against two open translations |
| 2 | **Understand** | Context inside the Bible | Cross-references, repeated words, **Translation notes**, and "the text is silent" notes | Each cross-reference is itself a cited verse; translation notes cite the Hebrew/Greek word's lexicon entry and at least two literal translations |
| 3 | **Interpret** | How traditions read it | One labeled statement per tradition (Catholic, Orthodox, Lutheran, Reformed, Methodist/Wesleyan, Jewish for the Hebrew Bible) | Each statement names the verses it is about **and** links to that tradition's own official source |
| 4 | **Connect** | Red Threads across the canon | Where the theme returns later (or earlier) in Scripture; buttons to the matching Red Thread | Every link forward or back is a cited verse |
| 5 | **Reflect** | Personal and group application | 2–3 questions, one marked "for a group" | Questions point to the verses to reread; any fact inside a question is checked |

### Statement labels

Every line carries one label so you always know what kind of statement you're reading:

- **The text says**: a direct summary of the verse.
- **The text implies**: a careful inference visible in the verses cited.
- **The text is silent**: what the passage does not tell us (to prevent filling gaps with speculation).
- **Translation note**: where the NLT's wording differs meaningfully from more literal translations.
- **Tradition · [name]**: one tradition's reading, with its source. Listing is not ranking.
- **Historical background**: outside information, used sparingly and always sourced.
- **Question**: for reflection or discussion.

### How the taps work

```
[Observe ▾] ── items ── [+ Go deeper: Patterns to notice]
     │
 [Go Deeper → Understand]
[Understand ▾] ── items ── [+ Go deeper: Translation notes] [+ Go deeper: Where the text is silent]
     │
 [Go Deeper → Interpret] → [Connect] → [Reflect]   "End of this guided seminar."
```

- Layer headers can be opened and closed in any order; **Open all layers** shows everything and **Start over** returns to Observe.
- Everything is a real button with `aria-expanded`, works with keyboard (Tab, Enter, Space) and screen readers, and fits a phone screen.
- Each layer ends with a **Report a possible error** link (opens the site's Google Form, pre-filled with era, section and reading block).

## Translation-sensitivity layer

The NLT is a thought-for-thought translation. It is very readable, but sometimes it smooths an idiom, narrows a word with a wide meaning, or adds words to make the sense explicit. Translation notes surface those spots without calling the NLT "wrong."

**How notes are found (all automated, then validated):**

1. Every verse in the era is matched to its Hebrew words (OpenScriptures Hebrew Bible, with Strong's numbers).
2. A watch list of meaning-rich words (for example *zera* "seed," *yada* "know," *lev* "heart," *nephesh* "soul/life," *ruach* "spirit/wind," *chesed*, "sons of God") is checked: if the literal versions (KJV, ASV, YLT) keep the literal word, the verse is flagged.
3. Only the specific flagged or cited verses are compared with the NLT (fetched individually; never bulk-copied).
4. Added interpretive words in the NLT (for example "faith" in Genesis 15:6 and 22:1) are flagged by comparing against all five open witnesses.
5. A second scan flags **older KJV words whose meaning changed** (for example "replenish" = fill, "meat" = food, "prevent" = go before, "tempt" = test), so older wording isn't misread either.

**A flag becomes a note only if all four hold:** (a) the original word is identified with its Strong's entry; (b) at least two literal witnesses support the alternative; (c) the note states the range of meaning neutrally; (d) any cultural background is well attested and labeled. Otherwise it is dropped. Notes live in the **Understand** layer with side-by-side links to the NLT, KJV, and YLT on Bible Gateway.

Era 1 numbers: 2,603 verses scanned, 313 word flags and 63 archaic-word hits, 111 candidates reviewed, **12 notes published**. Details: [verification/era-1-log.md](verification/era-1-log.md).

## Worked example: Genesis 12–50 (Abraham to Joseph)

**1. Observe**

- *The text says*: God calls Abram to leave his land and promises that all the families of the earth will be blessed through him. ([Genesis 12:1–3](https://www.biblegateway.com/passage/?search=Genesis%2012%3A1-3&version=NLT))
- *The text says*: Abram believes the LORD, and the LORD credits it to him as righteousness. ([Genesis 15:6](https://www.biblegateway.com/passage/?search=Genesis%2015%3A6&version=NLT))
- … six more lines through Joseph's "you intended harm, but God intended it for good" ([Genesis 50:20](https://www.biblegateway.com/passage/?search=Genesis%2050%3A20&version=NLT)).
- *Go deeper branch: "The promise under pressure"*: Sarai is barren; both Abraham and Sarah laugh; Abraham twice presents Sarah as his sister; the promise is repeated to Isaac and Jacob.

**2. Understand**

- *The text says*: Melchizedek brings bread and wine and blesses Abram; Abram gives him a tenth ([Genesis 14:18–20](https://www.biblegateway.com/passage/?search=Genesis%2014%3A18-20&version=NLT)). Psalm 110:4 and Hebrews 7 return to him.
- *The text says*: Paul quotes Genesis 15:6 in Romans 4:3 and Galatians 3:6.
- *Go deeper branch: "Translation notes"*: The NLT reads "counted him as righteous because of his faith." The Hebrew is shorter: "he counted it to him as righteousness" (KJV, ASV, YLT), Strong's H539 / H2803 / H6666. The NLT makes the link to believing explicit; Paul quotes the shorter form.
- *Go deeper branch: "Where the text is silent"*: Genesis 22 does not state Isaac's age.

**3. Interpret**

- *Tradition · Catholic*: The Catechism sees Melchizedek's bread and wine as a prefiguring of the Church's offering (CCC §1333, vatican.va).
- *Tradition · Reformed*: The Westminster Confession says that before Christ the covenant of grace was administered through promises, sacrifices, circumcision, and other signs pointing ahead to Christ (WCF 7.5).
- *Tradition · Jewish*: The Talmud records that Genesis 22 is read on the second day of Rosh Hashanah to recall the merit of the binding of Isaac (Megillah 31a).

**4. Connect** (with buttons to the *Covenants* and *Kingdom* Red Threads)

- Matthew opens Jesus' genealogy with Abraham, Isaac, and Jacob ([Matthew 1:1–2](https://www.biblegateway.com/passage/?search=Matthew%201%3A1-2&version=NLT)).
- Paul reads the promise to Abraham's "seed" as pointing to Christ ([Galatians 3:16](https://www.biblegateway.com/passage/?search=Galatians%203%3A16&version=NLT)).
- Exodus opens with a new king who did not know Joseph, leading into Era 2 ([Exodus 1:8](https://www.biblegateway.com/passage/?search=Exodus%201%3A8&version=NLT)).

**5. Reflect**

- Abraham believed the promise long before he saw it. What promise of God is hardest for you to trust right now? (Genesis 15:5–6; Romans 4:18–21)
- *For a group*: Abraham deceives, Jacob deceives his father, and Jacob's sons sell their brother. What does it say about God that the promise continues through this family?

## Data structure

Content is stored as structured data, one entry per reading block, so new eras drop in without touching the page code:

```js
const GO_DEEPER = {
  "e1-5": {
    "ref": "Genesis 12–50",
    "notice": null,                      // e.g. the extra-canonical warning for 1 Enoch
    "levels": {
      "observe": {
        "items": [
          { "t": "says", "text": "God calls Abram…", "refs": ["Genesis 12:1-3"] }
        ],
        "deeper": [ { "label": "The promise under pressure", "items": [ … ] } ],
        "threads": []
      },
      "understand": { "items": [ … ], "deeper": [
        { "label": "Translation notes: NLT compared with literal versions", "items": [
          { "t": "tn", "text": "…", "refs": ["Genesis 15:6", "Romans 4:3"],
            "compare": "Genesis 15:6", "lex": "Strong’s H539 …" } ] } ] },
      "interpret": { "items": [
          { "t": "trad", "tradition": "Catholic", "text": "…", "refs": ["Genesis 14:18"],
            "src": { "label": "Catechism of the Catholic Church §1333", "url": "https://www.vatican.va/…" } } ] },
      "connect": { "items": [ … ], "threads": ["covenants", "kingdom"] },
      "reflect": { "items": [ { "t": "q", "text": "…", "refs": [ … ] } ] }
    }
  }
};
```

Item types: `says`, `implies`, `silent`, `tn` (translation note), `trad`, `bg` (historical background), `q` (question). The page builds every Bible Gateway link from `refs`, so a reference is typed once and can be validated by script.

## "Think it through" guides and the Comprehension Check (Era 1)

Both features sit in the Seminar tab and follow the same accuracy rules as Go Deeper ([ACCURACY_STANDARD.md](ACCURACY_STANDARD.md)). Their audit trail is in [verification/era-1-log.md](verification/era-1-log.md).

**Think it through.** Under each reflection question there is a collapsed toggle. Opened, it shows five parts: (1) what the text says, with NLT links; (2) the tension; (3) how traditions have approached it, each labeled and sourced like Go Deeper; (4) what the text leaves open, including any translation note; (5) a next step of one or two smaller questions. The card opens with one line of framing: the questions are for reflection, many have no single agreed answer, and the guides show what Scripture says, where it is silent, and how traditions have read it. Existing questions are audited for embedded claims (for example, that a passage calls a family "flawed" or that a text answers a question it does not) and reworded minimally; the before and after are logged. Eras other than Era 1 show a small "guides coming later" note.

**Comprehension Check.** A pool of questions per era, shown two at a time. After both are answered the reader is offered "Want two more?" with a progress note ("4 of 20 answered"); at the end, a short wrap-up with a restart button. The whole pool is never shown at once. Progress uses the existing saved state (`quizAnswers` plus a small `quizBatch` index), so it survives reload, export and import. Only Era 1 uses the pool today; other eras keep their current questions.

*Sizing rule.* Pool size is about one question per 5 canonical chapters in the era, plus one for each pivotal extra-canonical or cross-referenced item, with a minimum of 6 and a maximum of about 20. Era 1 has 92 canonical chapters, giving 18, plus 2 Enoch questions = 20. How the pool is split across reading blocks is a judgment recorded in the log.

*Question rules.* Every question has one answer checkable against the cited text or well-established history. Correct answers and explanations cite Scripture with NLT links. Contested interpretation is never the "correct" answer. A question about a tradition's view is allowed only when sourced from that tradition's official materials. Wrong options are clearly contradicted by the text, but not silly. Each question is checked claim by claim (the correct answer and every wrong option) against BSB and WEB, and every quoted phrase in an explanation is checked against that text.

*Accessibility.* Every control is a real button that works with click, Enter and Space. Toggles set `aria-expanded`. Answered options stay focusable (`aria-disabled`) so keyboard focus is not lost, and results are announced through a polite live region. Hidden panels use the `hidden` attribute with a scoped `[hidden]{display:none!important}` rule, so display rules cannot override it.

## Review and rollout across eras

Because John is not reviewing content theologically, quality comes from the process in [ACCURACY_STANDARD.md](ACCURACY_STANDARD.md), not from a human sign-off:

1. Draft one era's blocks as structured data.
2. Run the reference checker (every reference must exist in the open Bible text).
3. Run the independent claim check against the pulled verse text; rewrite narrowly or cut anything not fully supported.
4. Confirm every tradition statement against that tradition's official source; drop it if none is found.
5. Run the translation-sensitivity scan and validate notes.
6. Publish the era on the preview page with its verification log; move it to the live page after a short public preview period with the error-report link open.

Suggested order after Era 1: Era 2 (Exodus & Promised Land), then the Gospels (Era 6), then the remaining eras. Greek eras use open Greek data (SBLGNT or Berean Greek with Strong's numbers) in place of the Hebrew data.

## How Go Deeper and the Live Seminar Prompt fit together

| | Go Deeper (built in) | Live Seminar Prompt (take it with you) |
|---|---|---|
| What it is | Pre-written guided seminar | Ready-made prompt for any AI chat assistant |
| Answers | Fixed, verified in advance | Generated live by the visitor's own assistant |
| Control | Fully controlled by this site | Not controlled by this site; the prompt carries the same rules |
| Works offline | Yes, once the page loads | No |
| Best for | A trustworthy guided path through each reading | Open-ended follow-up questions |

Use Go Deeper first to learn what the passage says and how traditions read it; then copy the prompt to keep discussing, with the same Scripture-first rules attached.
