# Accuracy Standard: Scripture as the source of truth

This standard governs every piece of content in the Chronological Theology Studio: the Go Deeper guided seminars, the Live Seminar Prompt, and any future live AI chat. Its purpose is simple: **what the Bible says comes first, and nothing from outside the text is presented as if the text said it.**

## 0. Who checks, and how confident we can be

John Quinby owns this project but is not a theologian, and he does not serve as a content reviewer. Accuracy comes from a **repeatable, documented process** instead:

- Every Scripture reference is validated by script against an open Bible text.
- Every factual statement is broken into a single, typed claim and checked against the actual verse text.
- Every statement about a tradition is checked against that tradition's own official or primary source, with the link recorded.
- Anything that can't be fully supported is **rewritten narrowly or cut**. *When in doubt, cut it.* A claim is never "fixed" by adding outside detail.
- The full results are published in a log, and anyone can report a possible error.

**Honest level of confidence:** this process gives very high confidence, not certainty. See section 13 for its limits.

## 1. Source hierarchy

From highest to lowest authority for this site's content:

1. **The biblical text itself**, read in context. Checked in open, verifiable texts:
   - **Berean Standard Bible (BSB)**: primary checking text (public domain).
   - **World English Bible (WEB)**: second, independent witness (public domain).
   - **KJV, ASV, Young's Literal Translation (YLT)**: literal witnesses for translation questions.
   - **OpenScriptures Hebrew Bible** (Westminster Leningrad Codex with morphology and Strong's numbers) for the Hebrew Bible; an open Greek New Testament with Strong's numbers for New Testament eras.
   - **NLT**: the reading translation linked on the site. Individual verses are compared; the NLT is never bulk-copied.
2. **Official or primary statements of each tradition**, used only to describe what that tradition teaches: e.g. the *Catechism of the Catholic Church* (vatican.va); Orthodox Church in America teaching pages; the *Augsburg Confession* (Book of Concord); the *Westminster Confession of Faith*; the United Methodist *Articles of Religion*; the Talmud and classic Jewish sources (Sefaria).
3. **Well-established historical background** (dates, places, customs), used sparingly, labeled "Historical background," and given as ranges when disputed.
4. **Never used as a source:** sermons, devotional books, popular articles, social media, AI output, or anyone's private reconstruction.

## 2. Statement types

Every line of content carries exactly one label. Each label has its own rule.

| Label | Meaning | Rule |
|---|---|---|
| **The text says** | A plain summary of what the cited verses state | Every element must be visible in the cited verses in both BSB and WEB |
| **The text implies** | A careful inference | The inference must follow directly from the cited verses, with no outside premise |
| **The text is silent** | Something the passage does not tell us | Confirmed by script where possible (e.g. checking that a name or number never appears in the passage) |
| **Translation note** | NLT wording compared with literal versions | Must meet all four criteria in section 6 |
| **Tradition · [name]** | What a named tradition teaches | Must match that tradition's official or primary source, with the link shown |
| **Historical background** | Information from outside the Bible | Well attested, labeled, sourced; ranges for disputed dates |
| **Question** | For reflection or discussion | Any fact embedded in the question must meet the rules above |

The labels make the boundary visible: a reader can always tell whether a statement comes from the text, from a tradition, or from history.

## 3. Citation requirement

- Every factual statement cites chapter and verse. No citation, no statement.
- References are typed once in the data; the page builds every Bible Gateway link from them (NLT; deuterocanonical texts in NRSVUE, labeled).
- A script parses every reference (single verses, ranges, whole chapters, and cross-chapter ranges such as Genesis 1:31–2:3), confirms each verse exists, and pulls the BSB and WEB text for checking. A reference that fails to parse or doesn't exist stops publication.

## 4. Claim checking

1. **Atomize.** Content is split into single claims, each with its label and references.
2. **Pull the text.** The script attaches the BSB and WEB text of every cited verse.
3. **Independent check.** Each "says" and "implies" claim is checked in a separate pass that sees **only** the claim and the pulled verse text, without the drafting notes. Each claim is marked:
   - **SUPPORTED**: every element is in the cited verses.
   - **PARTIAL**: some element goes beyond the verses.
   - **UNSUPPORTED**: the verses don't establish it.
4. **Fix by narrowing, never by adding.** PARTIAL and UNSUPPORTED claims are rewritten to say only what the verses support, or cut. A claim is never repaired by bringing in more outside detail.
5. **Recheck.** Rewritten claims go through the check again.
6. **Programmatic absence checks.** "Silent" claims are checked by searching the passage (for example, that Genesis 3 never names the kind of fruit, or that Satan is not mentioned in Job after chapter 2).

## 5. Translation notes and original-language claims

- Claims about a Hebrew or Greek word must name the word and its lexicon entry (Strong's number at minimum).
- No "the real meaning is…" or "hidden meaning" claims. A word's range of meaning is described, not narrowed to suit an argument.
- If a claim needs a fuller lexicon than the open data available (for example, a nuanced word like *chesed*), it is held back until it can be checked properly.

## 6. Translation-sensitivity layer

The NLT is readable and accurate in sense, but as a thought-for-thought translation it sometimes smooths idioms, narrows wide words, or adds words for clarity. The site surfaces those places neutrally.

**Witnesses:** KJV, ASV, YLT, BSB, WEB, and the Hebrew text with Strong's numbers. The NLT is fetched only for specific verses being compared, never in bulk, and the fetched text is not stored in the repository.

**Detection (by script):**
- Every verse is aligned with its Hebrew words, including Hebrew/English verse-numbering differences (e.g. Genesis 32, Job 40–41).
- A watch list of meaning-rich words is scanned; where literal versions keep the literal word, the verse is flagged for comparison with the NLT.
- Added interpretive words in the NLT (for example "faith" in Genesis 15:6) are flagged when none of the five open witnesses has them.
- **Archaic-word guard:** older KJV words whose meaning has shifted ("replenish," "meat," "prevent," "tempt," "conversation") are flagged so the older wording isn't misread either.

**A flag becomes a published note only if all four are true:**
1. **(a)** The original word is identified with its Strong's/lexicon entry.
2. **(b)** At least two literal witnesses support the alternative rendering.
3. **(c)** The note uses neutral wording. Never "the NLT is wrong" and never "hidden meaning."
4. **(d)** Cultural background is included only if well attested, and it is labeled.

Notes appear in the **Understand** layer with side-by-side links to the NLT, KJV, and YLT. Every candidate, kept or dropped, is logged with the reason.

## 7. Disputed dates and numbers

- Disputed dates are given as ranges or as "traditional / critical" pairs, never as a single confident number.
- Where Scripture itself gives figures that readers compare (e.g. 400 vs. 430 years), the figures are listed side by side with references, without harmonizing them.

## 8. Fair representation of traditions

- Covered families: **Catholic, Orthodox, and Protestant** (for example Lutheran, Reformed, and Methodist, as relevant to the passage), plus **Jewish readings** for the Hebrew Bible.
- Each tradition is described **as it describes itself**, from its own official or primary source, with the link shown.
- **Steelman, don't strawman:** state each view at its strongest, in its own vocabulary.
- **No ranking.** No tradition is called correct, biblical, or mistaken. Listing order is not a ranking.
- Keep statements **general** (what the tradition teaches) rather than attributing views to individual writers.
- If an official source can't be found and confirmed, the tradition statement is **dropped**, not paraphrased from memory.
- Gaps are acceptable and acknowledged; it is better to leave a tradition out of a block than to misstate it.

## 9. Banned practices

- Inventing or paraphrasing quotations and attributing them to church fathers, rabbis, reformers, or scholars.
- Stating an interpretation as "the text says."
- Filling silences in the text with legend, speculation, or later tradition without a label.
- Presenting deuterocanonical or extra-canonical books (e.g. Tobit, 1 Enoch) without their badge and notice.
- Using AI output, sermons, or popular websites as a source.
- Ranking traditions or using loaded language ("so-called," "merely," "clearly wrong").
- "Fixing" a weak claim by adding outside detail.
- Original-language claims without a lexicon entry.

## 10. Per-block checklist

Before a block is published:

- [ ] Every line has exactly one label.
- [ ] Every factual line has chapter-and-verse references, and the reference script passes with 0 errors.
- [ ] Every "says"/"implies" claim is SUPPORTED in the independent pass (after narrowing or cutting).
- [ ] Every "silent" claim has passed an absence check.
- [ ] Every tradition line links to an official or primary source that was opened and matched.
- [ ] Translation notes meet criteria (a)–(d); candidates are logged.
- [ ] Deuterocanonical and extra-canonical texts carry badges and notices.
- [ ] No invented quotations; no ranking language.
- [ ] Dates are ranges where disputed.
- [ ] The verification log is updated.

## 11. Workflow

1. Draft the block as structured data.
2. Run the reference validator and pull BSB/WEB text.
3. Run the independent claim check; narrow or cut; recheck.
4. Confirm tradition sources; record URLs and excerpts; drop anything unconfirmed.
5. Run the translation scan; compare flagged verses with the NLT; apply criteria (a)–(d).
6. Publish to the **preview** page with the log, then promote to the live site after a public preview period.

## 12. Error reporting and correction

- Every layer of every Go Deeper seminar has a **Report a possible error** link. It opens the site's Google Form, pre-filled with the era (“Which era?”), the section (“Which section?”) and the item (“Which item?”); a small link in the page header opens the plain form. No sign-in is needed to submit, and the supporting Scripture or source text is a required field. How submissions are reviewed and applied is described in [FEEDBACK_PROCESS.md](FEEDBACK_PROCESS.md).
- Each report is checked against this standard. If the content fails, it is corrected or removed, and the correction is noted in the era's verification log.
- When in doubt, the disputed line is removed until it can be confirmed.

## 13. What this standard binds

- **Go Deeper:** fully, before publishing.
- **Live Seminar Prompt:** its ground rules are a summary of this standard (Scripture first; cite chapter and verse; label interpretation; fair traditions plus Jewish readings; mark deuterocanonical and extra-canonical sources; say "the text doesn't say"; one question at a time; off-topic redirect naming no site). The answers come from the visitor's own AI assistant, which this site cannot control; the page says so.
- **Future live AI:** the relay must enforce this standard (see [FUTURE_STATE_LIVE_AI.md](FUTURE_STATE_LIVE_AI.md)), including reference validation of every answer.

## 14. Honest limits

- **Very high confidence, not certainty.** A careful process reduces errors; it can't rule them out.
- The independent check is done by a separate, blind pass over only the claim and verse text, but by the same automated assistant that drafted the content, not by a human scholar or a different system.
- Open lexical data (Strong's, 1890s) is dated and brief. Notes depending on finer lexical points are held back rather than guessed.
- Tradition coverage is uneven: some blocks have fewer traditions where official sources don't address the passage.
- Some official websites refuse automated fetching; when an alternative official copy was used, the log says so.
- "Supported by the cited verses" means the claim is in the text; it does not settle every interpretive question about the text.
- Era 1 numbers (see [verification/era-1-log.md](verification/era-1-log.md)): 103 factual claims; 83 supported on the first pass; 19 rewritten narrowly and rechecked; 1 added; 0 whole claims cut (unsupported parts of claims were cut); translation layer: 313 word flags plus 63 archaic hits, 111 candidates reviewed, 12 notes published.
