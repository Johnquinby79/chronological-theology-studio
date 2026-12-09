# Build and verification tools (reference copies)

These scripts build the preview page and produce the verification log. They are kept here for transparency and for future eras. Nothing in this folder is loaded by the site.

- `content_era1.py`: Go Deeper content for Era 1 (single source of truth).
- `verify_refs.py`: parses and validates every reference against the BSB and pulls BSB/WEB verse text.
- `translation_scan.py`: aligns verses with the OpenScriptures Hebrew Bible (Strong's) and flags watch-list words and archaic KJV words.
- `nlt_fetch.py`: fetches individual NLT verses for comparison into a local cache. The NLT text is **not** stored in this repository.
- `select_candidates.py`, `make_log.py`, `make_tlog.py`: build the candidate list and the verification log.
- `build_preview.py`, `gd_ui.js`, `prompt_ui.js`, `gd.css`, `sections.html`: assemble `preview/index.html` from the live page (read only). Run `python3 tools/build_preview.py` from the repo. It merges Era 1 (`content_era1.py`) with Eras 2–8 and the Bridge (`content/era-*.py`), keeping only the page keys (`tradition`, `src`, `tag`, `compare`, `lex`) and mapping or dropping Red Thread ids that do not exist on the page (see `THREAD_FIX`).
- `ui_test.py`: headless browser test of the preview (Era 1).
- `gd_all_test.py`: headless click test of Go Deeper for every era and reading block, desktop and mobile (level buttons, “Go Deeper →” chain, every “+ Go deeper” toggle, reference links, Red Thread links, canon badges).
- `content_think.py`: "Think it through" guides and the Era 1 Comprehension Check pool (single source of truth). `verify_think.py`, `quote_check.py`, `select_candidates_think.py`, `make_think_log.py`: verification and log generation for them. `think_quiz_ui.js`: their interface. `think_quiz_test.py`: headless click test (desktop and mobile) covering the toggles and the two-at-a-time quiz flow.

Open texts used: BSB (bereanbible.com), WEB/KJV/ASV/YLT (ebible.org), OpenScriptures morphhb and Strong's Hebrew. Paths inside the scripts point to the working folder where they were run.
