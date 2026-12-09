# Go Deeper pipeline for Eras 2–8 and the Intertestamental Bridge

Content lives in `tools/content/era-*.py` (one file per era, same item format as `tools/content_era1.py`).
These scripts check that content and write the audit logs in `docs/verification/`. Nothing here edits
`preview/index.html` or the live `index.html`.

| Script | What it does |
|---|---|
| `textlib.py` | Loads the public-domain witnesses (BSB, WEB, KJV, ASV, YLT; KJV-with-Apocrypha, Douay-Rheims and Brenton for deuterocanonical books), validates references, Strong's lexicon, Berean interlinear alignment. Text paths: `CTS_TEXTS`, `CTS_DATA`. |
| `verify_era.py` | Pulls verse text for every claim, flags claim words missing from the text, and writes a blind-review packet (claim + verses only). `recheck()` re-prints rewritten claims. |
| `sources.py` | Fetches/caches tradition sources (CCC, WCF, Thirty-Nine Articles, Book of Concord, OCA, Sefaria) and checks each quoted excerpt verbatim (`…` = in-order pieces). |
| `tscan.py` | Translation-sensitivity scan (Hebrew/Greek watch list + archaic-KJV words) and `tn_check`: lexicon entry and word present in verse, quoted glosses verbatim in Strong's, ≥2 literal witnesses, neutral wording, NLT fetched one verse per request for comparison (cache kept outside the repo; NLT text is never committed). |
| `make_era_log.py` | Builds `docs/verification/<era>-log.md`; refuses to write if any reference error, excerpt mismatch, failing note, or failing absence check remains. |

Verification-only keys in content items (`ex`, `v`, `alt_rx`, `witnesses`, `kind`, `qnote`, `snote`) and the
era-level `CUT`, `ABSENCE`, `TN_REVIEW`, `COVERAGE_NOTE` lists are for the logs and must be stripped when the
content is merged into the page (keep only `tradition`, `src`, `tag`, `compare`, `lex`).

`data/interlinear.json` (verse → Strong's words) is rebuilt from the public-domain Berean interlinear tables and is not committed.
