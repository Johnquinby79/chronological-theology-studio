# Changelog

All changes to the Theology Timeline Studio repository (formerly Chronological Theology Studio; the repository keeps its name, `chronological-theology-studio`), newest first. Times are America/Chicago (CST, UTC−6). Commit links point to this repository.
The live page is `index.html` at https://theologytimeline.com/ (before 2026-12-10 it was https://johnquinby79.github.io/chronological-theology-studio/); the entries below dated before the 10:05 PM CST go-live on 2026-12-09 describe work that was staged at [`/preview/`](https://johnquinby79.github.io/chronological-theology-studio/preview/) first. The pre-go-live page is kept as `archive/v2-index.html`.

## 2027-01-01

### 11:51 PM CST: LIVE RELEASE Streak fixes and one rest day every 7 days (2/3): Spanish, Portuguese and French live pages
- Applied the staged streak fixes, the one-rest-day-every-7-days rule, and the updated streak explanation to live es/index.html, pt/index.html and fr/index.html.

### 11:51 PM CST: LIVE RELEASE Streak fixes and one rest day every 7 days (3/3): build sources
- Updated tools/engagement/engagement.js, tools/sync.js, tools/sync_nudges.py, tools/i18n/pt/pt_engagement.py, tools/i18n/fr/fr_engagement.py and tools/start_sync_badges.py so later builds keep the streak fixes and the one-rest-day-every-7-days wording.
- A rebuild of the live and preview pages matches the released pages.

### 11:50 PM CST: LIVE RELEASE Streak fixes and one rest day every 7 days (1/3): flag and English live page (John approved 2027-01-01 11:33 PM CST "Stage and push live after checks." and 11:34 PM CST "Allow a rest day only once every 7 days and ensure this is communicated.")
- tools/build_preview.py: STREAK_FIX_LIVE = True.
- Applied the staged streak fixes to live index.html: Sync no longer records copied quiz answers as a new study day, a stale tab keeps another tab's study days, audio heard before midnight stays on that day, and a streak milestone reached by Sync is announced.
- A missed day keeps the streak only if no other rest day was used in the previous 7 days. Longest streak and earned badges are not reduced.
- Updated the English streak label and rest-day explanation, and shows whether a rest day is available now or the date of the next one.

### 11:46 PM CST: STAGING Streak fixes and one rest day every 7 days (2/2): Spanish, Portuguese and French previews
- Applied the same streak fixes and the one-rest-day-every-7-days rule to preview/es/index.html, preview/pt/index.html and preview/fr/index.html.
- Updated the streak explanation and label in Spanish, Portuguese and French, and the French help note about rest days.
- Live pages are unchanged.

### 11:45 PM CST: STAGING Streak fixes and one rest day every 7 days (1/2): streak module and English preview
- Added tools/streak_fix.py and STREAK_FIX_LIVE = False (staging only).
- Sync no longer records quiz answers copied from another device as a study day on the day they arrive.
- A tab that was already open keeps study days saved by another tab.
- Chapter audio heard before midnight is saved on that day, even if it is written after midnight.
- A streak milestone reached by Sync is announced in Community celebrations.
- A missed day keeps the streak only if no other rest day was used in the previous 7 days. A second missed day inside that window, or two missed days in a row, starts a fresh streak. Longest streak and earned badges are not reduced.
- The Progress & Badges explanation and streak label say that one rest day every 7 days does not lose the streak. The rest-day card shows whether a rest day is available now or the date of the next one.
- Rebuilt preview/index.html. Live pages are unchanged.


### 11:34:06 PM CST: LIVE RELEASE Three-day wait and combined limit for community sharing asks (2/2): Spanish, Portuguese and French live pages (John approved 2027-01-01 11:33 PM CST "Yes, push them live.")
- Applied the staged community sharing rules to live es/index.html, pt/index.html and fr/index.html, exactly as staged.


### 11:34:05 PM CST: LIVE RELEASE Three-day wait and combined limit for community sharing asks (1/2): flag and English live page (John approved 2027-01-01 11:33 PM CST "Yes, push them live.")
- tools/build_preview.py: COMMUNITY_ASK_LIMITS_LIVE = True.
- Applied the staged community sharing rules to live index.html: the older community badge card waits 3 days after the badge invitation, and community sharing asks stop after 3 declines in total.


### 11:21:26 PM CST: STAGING Three-day wait and combined limit for community sharing asks (2/2): Spanish, Portuguese and French previews
- Rebuilt preview/es/index.html, preview/pt/index.html and preview/fr/index.html with the three-day wait for the older community badge card and the combined limit of three community declines.
- Live pages are unchanged.


### 11:21:26 PM CST: STAGING Three-day wait and combined limit for community sharing asks (1/2): limits module and English preview
- Added tools/community_ask_limits.py and COMMUNITY_ASK_LIMITS_LIVE = False (staging only).
- The older community badge card is not shown within 3 days of the badge invitation being shown.
- After 3 declines in total across the badge invitation and the older community badge card, community sharing asks stop permanently. The badge invitation keeps its own limit of 2 declines, and the older card keeps its own dismissal rules.
- The Sync rhythm and welcome-back card's 7-day skip and the badge toast are unchanged. Rebuilt preview/index.html; live pages are unchanged.


### 10:48:13 PM CST: LIVE RELEASE Badge share invitation (2/2): Spanish, Portuguese and French live pages (John approved 2027-01-01 10:38 PM CST "Skip older card for 7 days, then push live.")
- Added the badge share invitation, the two-decline rule and the seven-day skip of the older Tab 1 Sync rhythm card to live es/index.html, pt/index.html and fr/index.html, exactly as staged.


### 10:48:13 PM CST: LIVE RELEASE Badge share invitation (1/2): flag and English live page (John approved 2027-01-01 10:38 PM CST "Skip older card for 7 days, then push live.")
- tools/build_preview.py: COMMUNITY_INVITE_LIVE = True.
- Added the badge share invitation to live index.html, exactly as staged, including the second chance after one decline of either kind and stopping after two declines.
- The older Tab 1 Sync rhythm card is skipped for 7 days after the invitation is shown.


### 10:42:33 PM CST: STAGING Skip older Sync rhythm card for 7 days after badge invitation (2/2): Spanish, Portuguese and French previews
- Rebuilt preview/es/index.html, preview/pt/index.html and preview/fr/index.html to skip the older Tab 1 Sync rhythm card for 7 days after the badge invitation was shown.


### 10:42:33 PM CST: STAGING Skip older Sync rhythm card for 7 days after badge invitation (1/2): invitation module and English preview
- John approved 2027-01-01 10:38 PM CST: "Skip older card for 7 days, then push live."
- Store the time the badge invitation is shown in localStorage (tts-community-invite-shown-at).
- The older Tab 1 Sync rhythm card is skipped if the badge invitation was shown in the last 7 days. Nothing else about that card changes, and the badge toast and its Sync link are unchanged.
- Rebuilt preview/index.html. COMMUNITY_INVITE_LIVE remains False.


### 10:22:21 PM CST: STAGING Badge share invitation second chance after any first decline (2/2): Spanish, Portuguese and French previews
- Rebuilt preview/es/index.html, preview/pt/index.html and preview/fr/index.html with the same two-decline rule for the badge share invitation.
- Live pages are unchanged.


### 10:22:21 PM CST: STAGING Badge share invitation second chance after any first decline (1/2): invitation module and English preview
- "No thanks" and the close button (or Escape) now each count as one decline. After one decline, the invitation comes back with the reader's next new badge.
- The invitation stops for good after two declines of either kind, in any combination. It still never appears for readers who have opted in.
- A "No thanks" saved under the earlier rule counts as one decline. Rebuilt preview/index.html. COMMUNITY_INVITE_LIVE remains False and live pages are unchanged.


### 10:02:01 PM CST: STAGING Badge share invitation after earning a badge (2/2): Spanish, Portuguese and French previews
- Rebuilt preview/es/index.html, preview/pt/index.html and preview/fr/index.html with the badge share invitation, with localized copy.
- Live pages and scripture and audio files are unchanged.


### 10:02:01 PM CST: STAGING Badge share invitation after earning a badge (1/2): invitation module and English preview
- Added tools/community_invite.py and COMMUNITY_INVITE_LIVE = False in tools/build_preview.py (staging only).
- Rebuilt preview/index.html: after a reader earns a badge, and only if they have not opted in to Community celebrations, a small non-blocking card slides in with the badge toast. It offers "Share my milestones", which opens the Community celebrations sharing setting with the display name field focused, plus "No thanks" and a close button. It never turns sharing on by itself.
- The card shows at most once per badge, stops after two dismissals or "No thanks", and keeps that state in localStorage (tts-community-invite-v1). On mobile it sits above the reader bottom bar and the badge toast. Escape closes it without closing the reader.
- Because milestones only appear in the feed once the reader is signed in with Sync, readers who are not signed in also see one plain line saying sharing needs Sync progress.
- Tracking: tts_community_invite_shown, tts_community_invite_click and tts_community_invite_dismiss, with tts_badge and tts_lang only. Live pages are unchanged.


### 8:57:40 AM CST: LIVE RELEASE Collapsible translation note and 15-second rewind (2/2): Spanish, Portuguese and French live pages (John approved 2027-01-01 8:56 AM CST "Looks good, push it.")
- Built live es/index.html, pt/index.html and fr/index.html with the collapsible translation note and the Back 15 seconds button, exactly as staged.


### 8:57:40 AM CST: LIVE RELEASE Collapsible translation note and 15-second rewind (1/2): flag and English live page (John approved 2027-01-01 8:56 AM CST "Looks good, push it.")
- tools/build_preview.py: READER_CONTROLS_LIVE = True.
- Built live index.html with the collapsible translation note and the Back 15 seconds button, exactly as staged.


### 8:46:57 AM CST: STAGING Collapsible translation note and 15-second rewind (2/2): Spanish, Portuguese and French previews
- Rebuilt preview/es/index.html, preview/pt/index.html and preview/fr/index.html with the collapsible translation note and the Back 15 seconds button, with localized labels.
- Live pages and scripture and audio files are unchanged.


### 8:46:57 AM CST: STAGING Collapsible translation note and 15-second rewind (1/2): Reader controls and English preview
- Added tools/reader_controls.py and READER_CONTROLS_LIVE = False in tools/build_preview.py (staging only).
- Rebuilt preview/index.html: the translation chip is an accessible button that expands and collapses the translation note. The note starts collapsed, and the reader choice is saved in localStorage.
- Added a localized Back 15 seconds button immediately before the speed control in chapter audio and narration players. Live pages are unchanged.

## 2026-12-31

### 11:31:44 AM CST: LIVE RELEASE Approved search titles and descriptions (8/8) (John approved 2026-12-31 11:30 AM CST "Push titles live and fix the sitemap.")
- Approved search titles, descriptions and matching social tags applied only to: words/doulos-servant-slave/index.html, words/metanoeo-repent/index.html, words/qodesh-holy-holiness/index.html.

### 11:31:44 AM CST: LIVE RELEASE Approved search titles and descriptions (7/8) (John approved 2026-12-31 11:30 AM CST "Push titles live and fix the sitemap.")
- Approved search titles, descriptions and matching social tags applied only to: pt/words/tevah/index.html, words/abad-and-shamar/index.html, words/barak-bless/index.html.

### 11:31:44 AM CST: LIVE RELEASE Approved search titles and descriptions (6/8) (John approved 2026-12-31 11:30 AM CST "Push titles live and fix the sitemap.")
- Approved search titles, descriptions and matching social tags applied only to: pt/words/golah-exile-exiles/index.html, pt/words/qodesh-holy-holiness/index.html, pt/words/ratson-favor/index.html.

### 11:31:44 AM CST: LIVE RELEASE Approved search titles and descriptions (5/8) (John approved 2026-12-31 11:30 AM CST "Push titles live and fix the sitemap.")
- Approved search titles, descriptions and matching social tags applied only to: fr/start/index.html, pt/index.html, pt/words/eikhah-how/index.html.

### 11:31:44 AM CST: LIVE RELEASE Approved search titles and descriptions (4/8) (John approved 2026-12-31 11:30 AM CST "Push titles live and fix the sitemap.")
- Approved search titles, descriptions and matching social tags applied only to: es/words/shaddai-almighty/index.html, fr/creator/index.html, fr/index.html.

### 11:31:44 AM CST: LIVE RELEASE Approved search titles and descriptions (3/8) (John approved 2026-12-31 11:30 AM CST "Push titles live and fix the sitemap.")
- Approved search titles, descriptions and matching social tags applied only to: es/words/ebenezer/index.html, es/words/hephzibah-and-beulah/index.html, es/words/navi-prophet/index.html.

### 11:31:44 AM CST: LIVE RELEASE Approved search titles and descriptions (2/8) (John approved 2026-12-31 11:30 AM CST "Push titles live and fix the sitemap.")
- Approved search titles, descriptions and matching social tags applied only to: eras/the-end/index.html, es/index.html, es/words/daat-knowledge/index.html.

### 11:31:44 AM CST: LIVE RELEASE Approved search titles and descriptions and Start Here sitemap entries (1/8) (John approved 2026-12-31 11:30 AM CST "Push titles live and fix the sitemap.")
- tools/search_snippets.py: SEARCH_SNIPPETS_LIVE = True.
- sitemap.xml: added /start/, /es/start/, /pt/start/ and /fr/start/ with language alternates (582 URLs).
- Approved search titles, descriptions and matching social tags applied only to: eras/life-of-jesus/index.html.

### 11:23:24 AM CST: STAGING Search titles and descriptions (4/4), for John's review (not live): Review page comparing current and proposed search results
- preview/search-titles/index.html compares current and proposed titles and descriptions for all 22 pages. Noindex. No live pages, sitemap.xml, scripture JSON or audio changed.

### 11:23:24 AM CST: STAGING Search titles and descriptions (3/4), for John's review (not live): French Start Here page and static study page builder
- tools/build_start_pages.py and preview/fr/start/index.html updated for French Start Here. tools/build_seo_pages.py applies the proposed metadata to 17 static word and era pages on staging builds.

### 11:23:24 AM CST: STAGING Search titles and descriptions (2/4), for John's review (not live): Spanish and Portuguese home pages and French creator page
- preview/es/index.html, preview/pt/index.html and preview/fr/creator/index.html rebuilt with the proposed titles, descriptions and matching social tags.

### 11:23:24 AM CST: STAGING Search titles and descriptions (1/4), for John's review (not live): French home page and shared search metadata
- New search titles and descriptions for 22 pages in English, Spanish, Brazilian Portuguese and French. Staged only; tools/search_snippets.py SEARCH_SNIPPETS_LIVE = False, so live builds keep the current metadata. preview/fr/index.html rebuilt.

## 2026-12-28

### 6:52 PM CST: LIVE RELEASE French edition live on /fr/, /fr/creator/ and /fr/start/ (John approved [t730u] "Ok, push live")
- Week 2 of the language rollout goes live. tools/build_preview.py FRENCH_LIVE = True, and tools/build_start_pages.py lists French in the live LANGS and language switcher. The live French /start page links its Timeline and Word Studies entries into the French study app, because French has no static era or word pages yet.
- Two small English leftovers on the French pages are now French: the search sub-label reads "verset, chapitre ou mot (66 livres + Maccabées, Sagesse, Hénoch)", and the Credits & Privacy paragraphs name the feedback link "Signaler une erreur possible" instead of "Report a possible error".
- fr/index.html, fr/creator/ (card, QR and link-preview image) and fr/start/index.html: the live French pages, matching the approved preview pages apart from the staging title, noindex tag and staging banner. fr/audio/ has the 40 Henri and Denise narration tracks plus manifest.json, and fr/scripture/ has the 10 French scripture bundles. study-ai/qa-bank-fr.json was already in place.
- index.html, es/index.html and pt/index.html, plus start/index.html, es/start/index.html and pt/start/index.html: Français added to the language switcher, with hreflang="fr" links. sitemap.xml lists /fr/ and /fr/creator/ (578 URLs).
- tools/i18n/fr/smoke_fr.py now checks the live /fr/ page instead of expecting French to stay on staging.
- Verification: tools/i18n/fr/smoke_fr.py 0 failures, tools/ga4_analytics_test.py 184/184 passed, Portuguese smoke test 0 failures, tools/seo_geo_test.py 77/77 passed. Existing English, Spanish and Portuguese scripture JSON and audio are unchanged.

### 11:40 AM CST: STAGING French edition on /preview/fr/, /preview/fr/creator/ and /preview/fr/start/, for John's review (not live)
- Week 2 of the language rollout (staged only; FRENCH_LIVE = False, no live /fr/ files written and no live pages changed).
- tools/french.py, tools/french_p2.py, tools/french_p3.py, tools/audio_build_fr.py and tools/i18n/fr/: full French localization of the UI, all 9 eras, reading plan, Go Deeper, 179 Key Word Studies, Glossary, References & Tools, Progress & Badges, Start Here, Credits & Privacy (localized Google Analytics, Google Signals and Meta Pixel notice), creator card, /start landing page and Study Guide AI QA bank (preview/study-ai/qa-bank-fr.json, study-ai/qa-bank-fr.json).
- preview/fr/scripture/: 10 public-domain French scripture bundles totaling 80 books, 1,387 chapters and 37,203 verses: 66 canonical books from Bible Louis Segond 1910 (LSG) plus 14 deuterocanonical books from La Sainte Bible Libre pour le monde (SBL / frasbl), with Bible Gateway LSG fallback links.
- preview/fr/audio/: 40 dual-voice MP3 tracks plus manifest.json in Henri (fr-FR-HenriNeural) and Denise (fr-FR-DeniseNeural) covering all 9 eras, welcome, reference overview, 179 Key Word Studies, Red Threads, Tradition Lenses and About the creator. English BSB chapter audio stays hidden on /fr/ (no Phase 4 French Bible chapter audio yet).
- Staging language switchers and hreflang="fr" links added on preview/index.html, preview/es/index.html, preview/pt/index.html, preview/start/index.html, preview/es/start/index.html and preview/pt/start/index.html.
- Verification: tools/i18n/fr/smoke_fr.py 29/29 passed (0 failures) and tools/ga4_analytics_test.py 184/184 passed (0 failures), confirming html lang="fr", dynamic tts_lang="fr" with ?ga_debug=1 and staging GA4/Meta Pixel guard active by default.

### 9:19 AM CST: LIVE RELEASE Short /start landing pages live on /start/, /es/start/ and /pt/start/ (John approved [t728u] "I like it, push it")
- start/index.html, es/start/index.html and pt/start/index.html: the live versions of the short landing pages staged on /preview/start/, /preview/es/start/ and /preview/pt/start/ at 8:58 AM CST today, built with python3 tools/build_start_pages.py --live. They give YouTube Shorts and Reels viewers a short address that is easy to show on screen and say out loud: theologytimeline.com/start, theologytimeline.com/es/start and theologytimeline.com/pt/start.
- The live pages match the approved preview pages, apart from the staging title, noindex tag and staging banner, and the links now point to the live paths: the study home of each language, /eras/ and /words/ (and the Spanish and Portuguese editions). The links keep utm_source=shortlink, utm_medium=start_page and the start_en, start_es or start_pt campaign, and the tts_start_click event stays in place. The GA4 tag (G-57PV7EMGG4) is unchanged, with its guard that skips tracking only on /preview*, localhost or 127.0.0.1.
- No staging banner, noindex or /preview/ links on the live pages. The study pages, scripture JSON, audio and preview copies are unchanged.

### 8:58 AM CST: STAGING Short /start landing pages on /preview/start/, /preview/es/start/ and /preview/pt/start/, for John's review (not live)
- Purpose: YouTube Shorts and Reels viewers cannot always tap comment links, so the site gets a short address that is easy to show on screen and say out loud: theologytimeline.com/start, theologytimeline.com/es/start and theologytimeline.com/pt/start. Only the preview copies are published now; /start/, /es/start/ and /pt/start/ are not live.
- tools/build_start_pages.py (new): builds the three pages. Without flags it writes the staging copies under preview/ (noindex, staging banner, every link stays inside /preview/). With --live it writes start/, es/start/ and pt/start/ with links to the live paths, no banner and no noindex, ready for a later live release once John approves. --out=<dir> writes somewhere else for checks. The pages reuse the design, logo and URL helpers of the static word study and era pages (tools/build_seo_pages.py) and are mobile first.
- Each page has a one-line welcome ("Read the Bible in chronological order, free, with audio narration and study notes."), a large "Open the study" button to the study app, and three other ways to begin: Start at Day 1 (Genesis), Explore the Timeline, and Browse Word Studies, plus English, Español and Português links between the three /start pages. On preview, the Timeline and Word Studies links open the preview study app (Word Studies at #word-studies), because the static era and word pages are not published under /preview/. In a --live build they point to /eras/ and /words/ (and the Spanish and Portuguese editions).
- Tracking: links to the study carry utm_source=shortlink, utm_medium=start_page, utm_campaign=start_en, start_es or start_pt, and utm_content names the link (day1, timeline, word_studies), so GA4 can separate /start visits and click-throughs. Each page carries the site's GA4 tag (G-57PV7EMGG4), copied unchanged from the built study page of the same language, so the same staging guard applies: on /preview*, localhost or 127.0.0.1 nothing is loaded or sent unless the URL has ?ga_debug=1, and internal devices are never tracked. A small script records a tts_start_click event with the link name.
- preview/start/index.html, preview/es/start/index.html and preview/pt/start/index.html: the new staging pages. No change to the study pages, scripture JSON or audio.

## 2026-12-25

### 9:28 PM CST: LIVE RELEASE Tab 4 scroll jump on phones fixed, live on /, /es/ and /pt/ (John approved [t719u] "Push it live")
- index.html, es/index.html and pt/index.html: rebuilt live from the staging build approved on /preview/. On Tab 4 (Progress & Badges), the Community celebrations card now stays directly below Badges instead of being moved to the top every second by the older adaptive Tab 4 script and back below Badges by the mobile first-screen update. On phones, where the tab bar stays pinned, the content under it no longer swaps between the certificate card and the Community card while scrolling.
- The live changes match the staged preview changes line for line in all three languages, apart from the staging title, noindex tag and staging banner. The Meta Pixel (ID 1707567577408535) and the device-only internal filter (tts_internal) stay in place. No staging banner, noindex or /preview/ links on the live pages.

### 9:19 PM CST: STAGING Tab 4 scroll jump on phones fixed on /preview/, /preview/es/ and /preview/pt/, for John's review (not live)
- Cause: on Tab 4 (Progress & Badges), two scripts kept moving the Community celebrations card. The older adaptive Tab 4 script moved it to the top of Tab 4 every second for readers who have not joined community celebrations, and the mobile first-screen update (live since 2026-12-24) moved it back to directly below Badges every 1.5 seconds. On a phone, where the tab bar stays pinned at the top, the content under it kept swapping between the certificate card and the Community card, and the page height changed by about 100 px each time, so the scroll looked like it was expanding and collapsing by itself.
- tools/sync_nudges.py: when the mobile first-screen update is on the page, the adaptive Tab 4 script now keeps the Community card directly below Badges for everyone, so the two scripts agree and the card no longer moves. Pages without the mobile first-screen update keep the older adaptive behavior.
- preview/index.html, preview/es/index.html and preview/pt/index.html: rebuilt.
- Local checks: Playwright on a Galaxy S22 viewport (360x780, Samsung Internet user agent) for English, Spanish and Portuguese, and an iPhone viewport (390x844) for English, in light and dark mode, scrolling Tab 4 down and up and pausing mid-page and at the bottom: 36/36 passed, with the Community card staying below Badges, zero order flips, stable page height and no scroll jumps. Start Here stayed stable too. tools/sync_nudges_test.py 68/68 passed; tools/ga4_analytics_test.py 175/175 passed.
- Live index.html, es/index.html and pt/index.html are unchanged.

## 2026-12-24

### 10:31 AM CST: LIVE RELEASE Mobile first-screen update, live on /, /es/ and /pt/ (John approved [t702u] "this looks great, go live")
- tools/build_preview.py: MOBILE_FIRST_LIVE = True, so the --live build now includes the mobile first-screen update staged on /preview/ at 10:13 AM CST.
- index.html, es/index.html and pt/index.html: rebuilt live. On phones and small tablets (767px and narrower), the Start Here welcome heading is followed by one row with a primary "Start Era 1" button (returning readers see "Continue: Era N, reference") beside the existing Listen pill, plus a line that progress saves on this device with no account needed. The Start Here progress and badges card now comes before the Sync card and shows a live summary. The Sync card is retitled as an optional cross-device backup. On Tab 4, progress, streaks and Badges come before the Community celebrations card for readers who have not joined. The Sync dialog notes that progress is already saved on this device and Sync is optional, with larger tap areas on phones. Applied in English, Spanish and Portuguese; the desktop first screen is unchanged.
- The live changes match the staged preview changes line for line in all three languages. The Meta Pixel (ID 1707567577408535) and the device-only internal filter (tts_internal) stay in place. No staging banner, noindex or /preview/ links on the live pages.
- Local checks: tools/sync_nudges_test.py 68/68 passed; tools/ga4_analytics_test.py 175/175 passed.

### 10:13 AM CST: STAGING Mobile first-screen update on /preview/, /preview/es/ and /preview/pt/, for John's review (not live)
- tools/mobile_first.py (new) and tools/build_preview.py (MOBILE_FIRST_LIVE = False, so a --live build is unchanged): on phones and small tablets (767px and narrower), the Start Here welcome heading is followed by one row with a primary "Start Era 1" button (returning readers see "Continue: Era N, reference") beside the existing Listen pill, plus a line that progress saves on this device with no account needed. The Start Here progress and badges card now comes before the Sync card and shows a live summary of reading blocks done, streak and badges saved on this device. The Sync card is retitled as an optional cross-device backup. On Tab 4, streaks, weekly rhythm, heatmap, Era Passport and Badges come before the Community celebrations card for readers who have not joined. The Sync dialog gets a note that progress is already saved on this device and Sync is optional, and on phones a 44 px close button and larger footer tap areas. The "How to use this studio" Sync step now points to "the section above on this tab" to match the new card order. Applied in English, Spanish and Portuguese.
- The phone action row and Sync dialog tap targets are mobile only. The card order, summary, Sync card wording and Sync dialog note also apply on desktop. The desktop first screen itself is unchanged.
- preview/index.html, preview/es/index.html and preview/pt/index.html: rebuilt. tools/sync_nudges_test.py updated for the new optional-Sync wording and card order: 68/68 passed locally (English and Spanish).
- Live index.html, es/index.html and pt/index.html are unchanged.

### 9:13 AM CST: LIVE RELEASE Meta Pixel and device-only internal filter, live on /, /es/ and /pt/ (John authorized [t701u] "U can push the meta pixel and device filter separately without my review")
- index.html, es/index.html and pt/index.html: rebuilt live from the staging build. The Meta Pixel (ID 1707567577408535) loads and sends PageView wherever GA4 is active, and tts_chapter_open, tts_audio_play and tts_sync_complete are mirrored to the Meta custom events TTSChapterOpen, TTSAudioPlay and TTSSyncComplete.
- Device-only internal filter: localStorage tts_internal=1 marks one device as internal. ?internal=1 sets it and ?internal=0 clears it. It is set automatically when the browser holds a sync sign-in for johnquinby79@gmail.com, rebeccaquinby83@gmail.com or ourteam@jrkrholdingsllc.com. On an internal device neither GA4 nor the Meta Pixel loads or sends. No city, region or IP is used, so San Antonio visitors stay counted.
- Privacy note updated in English, Spanish and Portuguese to mention the Meta Pixel for measurement (December 24, 2026).
- tools/ga4_analytics_test.py: expected Privacy note wording updated for English and Spanish (175/175 passed locally).
- The /words/ and /eras/ SEO pages carry no analytics and are unchanged.
- The mobile first-screen update is not part of this release.

### 9:12 AM CST: STAGING Meta Pixel and device-only internal filter on /preview/, /preview/es/ and /preview/pt/
- tools/ga4_analytics.py: Meta Pixel and device-only internal filter as described in the live entry above, with Pixel ID 1707567577408535.
- preview/index.html, preview/es/index.html and preview/pt/index.html: rebuilt. Local Playwright check on desktop (1280x800) and mobile (390x844): 78/78 passed.

## 2026-12-22

### 12:38 PM CST: LIVE RELEASE Word Seeker badge now needs 10 distinct Key Word Studies across 3 or more eras, in English, Spanish and Portuguese (John approved [t681u] "No, I am good with this approach. Push it live")
- index.html, es/index.html and pt/index.html: rebuilt live with the Word Seeker change staged at 12:23 PM CST. Word Seeker no longer unlocks when the Glossary or Word Studies list is opened in 5. References & Tools. It counts distinct Key Word Studies the reader explores (expanding "The text says" or "Translation notes", pressing Listen, or tapping the card in 3. Seminar Tutor, or opening a word from the Tab 5 Word Studies index or site-wide search) and unlocks at 10 or more distinct words across 3 or more eras, with the Bridge counted as its own era. A badge already earned stays earned, and sync keeps the union of explored words across devices.
- Locked Word Seeker shows a live counter, for example "Locked · 4/10 words · 2/3 eras" (ES and PT: "Bloqueada · 4/10 palabras · 2/3 eras" and "Bloqueada · 4/10 palavras · 2/3 eras").
- Descriptions: EN "Explored 10 Key Word Studies across 3 or more eras."; ES "Exploraste 10 Estudios de palabras clave en 3 o más eras."; PT "Explorou 10 Estudos de Palavras-Chave em 3 ou mais eras."
- No staging banner, no noindex and no /preview/ links on the live pages.

### 12:23 PM CST: STAGING (2/2) Word Seeker badge now needs 10 distinct Key Word Studies across 3 or more eras: rebuilt /preview/, /preview/es/ and /preview/pt/ (John approved [t679u])
- preview/index.html, preview/es/index.html and preview/pt/index.html: rebuilt with the new Word Seeker rule and copy from part 1.
- Checks: headless Chromium on all three staging pages, 0 console errors and 0 page errors. Opening only the Glossary or the Word Studies list in Tab 5 does not unlock it; 9 distinct words across 3 eras and 10 distinct words in only 2 eras stay locked with the live counter; the 10th distinct word in a 3rd era (a Bridge word opened from Tab 5 Word Studies) unlocks it, shows the badge toast and shows it as earned on 4. Progress & Badges; opening the same word again does not count twice; a badge earned under the old rule stays earned; the old single-open flag alone does not unlock it; sync merge keeps the union of explored words.
- Live index.html, es/index.html and pt/index.html unchanged.

### 12:23 PM CST: STAGING (1/2) Word Seeker badge now needs 10 distinct Key Word Studies across 3 or more eras: engagement sources (John approved [t679u])
- tools/engagement/engagement.js: Word Seeker no longer unlocks when the Glossary or Word Studies list is opened in 5. References & Tools. It now counts distinct Key Word Studies the reader explores: expanding "The text says" or "Translation notes", pressing Listen, or tapping the card in 3. Seminar Tutor, or opening a word from the Tab 5 Word Studies index or site-wide search. Each word is stored once as "<eraId>::<wordId>" in the new E.wordStudies map (saved in localStorage tts-engagement-v1), and the Bridge counts as its own era. The badge unlocks at 10 or more distinct words across 3 or more eras. A badge already earned stays earned. Sync merge keeps the union of both devices' words.
- Locked Word Seeker shows a live counter under the badge, for example "Locked · 4/10 words · 2/3 eras".
- New descriptions: EN "Explored 10 Key Word Studies across 3 or more eras."; ES "Exploraste 10 Estudios de palabras clave en 3 o más eras."
- tools/i18n/pt/pt_engagement.py: PT "Explorou 10 Estudos de Palavras-Chave em 3 ou mais eras." and the Portuguese counter "4/10 palavras · 2/3 eras".
- The rebuilt staging pages follow in part 2.

### 10:45 AM CST: LIVE RELEASE (2/2) Dead Sea Scrolls block (eb-3a) shown only under Show everything: canon test updated and llms-full.txt (John approved [t675u] "Push it")
- tools/canon_test.py: `dss` is allowed only under Show everything, and the old check that eb-3a shows in every setting is removed (the CANON_BLOCK_BOOK loop now checks eb-3a).
- llms-full.txt: the no-JS summary lists the Dead Sea Scrolls block as Extra-Canonical.
- Checks: canon_test ALL PASS on the live root and on /preview/, desktop and mobile (49, 49, 49, 51, 54); headless Chromium on live EN, ES and PT across all five canons, 0 console errors.

### 10:45 AM CST: LIVE RELEASE (1/2) Dead Sea Scrolls block (eb-3a) shown only under Show everything, in English, Spanish and Portuguese (John approved [t675u] "Push it")
- index.html, es/index.html and pt/index.html: rebuilt live with the eb-3a rule staged earlier today. eb-3a is tagged Extra-Canonical and mapped to the book id `dss`, so it is hidden and left out of tracked readings, progress, era counts and badges in Protestant, Catholic, Eastern Orthodox and Ethiopian Orthodox. It shows and counts only under Show everything.
- Tracked readings: Protestant 49, Catholic 49, Eastern Orthodox 49, Ethiopian Orthodox 51, Show everything 54.
- No staging banner and no /preview/ links on the live pages.
- tools/canon_test.py update and llms-full.txt follow in part 2.

### 10:22 AM CST: STAGING (3/3) Dead Sea Scrolls block (eb-3a) shown only under Show everything: rebuilt /preview/es/ and /preview/pt/ (John approved [t670u] "Do them all")
- preview/es/index.html and preview/pt/index.html: rebuilt with the eb-3a rule and the translated status sentences. Same tracked readings as English: 49, 49, 49, 51, 54.
- preview/llms-full.txt: the staging no-JS summary lists the Dead Sea Scrolls block as Extra-Canonical, shown in Show everything.
- Checks: headless Chromium on all three staging pages and all five canons, 0 console errors; canon_test passes on desktop and mobile once its old "eb-3a shown in every setting" expectation is updated (tools/canon_test.py itself not changed).
- Live index.html, es/index.html and pt/index.html unchanged.

### 10:22 AM CST: STAGING (2/3) Dead Sea Scrolls block (eb-3a) shown only under Show everything: rebuilt /preview/ and Spanish and Portuguese status translations (John approved [t670u] "Do them all")
- preview/index.html: rebuilt with the eb-3a rule. Tracked readings: Protestant 49, Catholic 49, Eastern Orthodox 49, Ethiopian Orthodox 51, Show everything 54.
- tools/i18n/es/dict_p2.json and tools/i18n/pt/dict_p2.json: translations of the three new "Your canon" status sentences that list the Dead Sea Scrolls.
- Live pages unchanged.

### 10:21 AM CST: STAGING (1/3) Dead Sea Scrolls block (eb-3a) shown only under Show everything: canon filter sources and docs (John approved [t670u] "Do them all")
- tools/canon_build.py: eb-3a is mapped in CANON_BLOCK_BOOK to the book id `dss`, which is in no canon list, and its tag changes from 400-Yr Context to Extra-Canonical. It is hidden and left out of tracked readings, progress, era counts and badges in Protestant, Catholic, Eastern Orthodox and Ethiopian Orthodox, and shows only under Show everything.
- tools/canon_ui.js: "Dead Sea Scrolls" added to CANON_BOOK_NAMES, so the "Your canon" status line names it among the hidden readings.
- docs/CANON_FILTER.md: new section describing the eb-3a rule.
- The rebuilt staging pages follow in parts 2 and 3. Live index.html, es/index.html and pt/index.html are unchanged.

### 9:56 AM CST: LIVE RELEASE Static SEO study pages in English, Spanish and Brazilian Portuguese, and sitemap.xml with 576 URLs (John approved [t670u] "Do them all")
- words/, eras/, es/words/, es/eras/, pt/words/ and pt/eras/: 570 new static pages (179 Key Word Studies and 9 Era guides per language, plus the index pages), generated by tools/build_seo_pages.py --live --source=live from the live /, /es/ and /pt/ pages. The pages carry no noindex tag and no staging banner, and every canonical and hreflang URL points at https://theologytimeline.com/.
- sitemap.xml: added the 570 new URLs to the 6 existing ones (576 total).
- tools/build_seo_pages.py: the generator, now committed. The staging copies under preview/ stay untracked.
- Local checks: 570 pages, 576 unique sitemap URLs, valid XML, no /preview/ links, no em or en dashes, no banned phrases, and no broken internal links.

## 2026-12-21

### 5:48 PM CST: STAGING Spanish Phase 2 smoke test kept, with creator-card switcher checks that allow more languages (John approved [t657u] "Lets keep it and expand to what you are recommending")
- tools/i18n/es/p2/smoke_es_p2.py: the two creator-card switcher checks no longer require the switcher to list exactly one link. They now check that the Spanish staging card links to the English card ('../../creator/' in sw) and that the English staging card links to the Spanish card ('../es/creator/' in sw), so they keep passing as Português and later languages (French, Chinese, Indonesian, German, Korean) are added. Local run with --no-form: 124/124, 0 failures. No site HTML or JS changed.

### 5:37 PM CST: LIVE RELEASE Português link on the English and Spanish creator cards, and older smoke tests updated for the live release (John approved [t653u] "Yes, knock those out")
- creator/index.html and es/creator/index.html: the footer language switcher now reads English · Español · Português, with Português linking to /pt/creator/, and the head now carries <link rel="alternate" hreflang="pt-BR" href="https://theologytimeline.com/pt/creator/"> beside the existing en, es and x-default links. The staging copies preview/creator/index.html and preview/es/creator/index.html got the same change, pointing at /preview/pt/creator/.
- tools/i18n/es/creator_es.py (switcher) and tools/seo_geo_es.py (creator hreflang): updated so future builds keep the Português link and the pt-BR hreflang. A rebuild of the live and staging pages changed only these four creator cards.
- tools/i18n/pt/smoke_pt.py, tools/i18n/pt/p4/smoke_pt_p4.py, tools/audio_test.py and tools/i18n/es/p3/smoke_es_p3.py: assertions now match the live release (PORTUGUESE_LIVE, PORTUGUESE_P4_LIVE and VOCAB_EXPAND_LIVE are True, live /pt/ exists and returns HTTP 200, and 179 Key Word Studies on live /, /es/ and /pt/). Local runs: smoke_pt 33/33, smoke_pt_p4 --no-head 119/119, audio_test 227/227 with the live URL (225/225 on staging), smoke_es_p3 --live 188/188 (188/188 on staging).

### 4:08 PM CST: LIVE RELEASE Vocabulary expansion, exact personal badge unlock timestamps and the Brazilian Portuguese edition with Bible chapter audio, live on /, /es/ and the new /pt/ (John approved [t646u] "Once everything is in staging, push all of it")
- tools/build_preview.py: set VOCAB_EXPAND_LIVE = True, PORTUGUESE_LIVE = True and PORTUGUESE_P4_LIVE = True. The retired lock-screen audio module stays removed; the screen wake lock and the GA4 tts_book_click event stay live.
- Vocabulary expansion (staged 2:29 PM CST): live /, /es/ and /pt/ now have 179 Key Word Studies (70 new, including Tarassō, Strong G5015, found by a search for "Tarasso") and 80 Glossary terms (60 new). The new word narration was copied from staging: audio/words-5 and words-6 (Brian, Emma) with audio/manifest.json, and es/audio/words-5 to words-7 (Jorge) and words-5 to words-6 (Paloma) with es/audio/manifest.json.
- Exact personal badge unlock timestamps (staged 2:55 PM CST): live /, /es/ and /pt/ record an exact ISO unlock time for newly earned badges, so the newest badge moves to the front of the Reading Plan resume card even when several badges unlock on the same day.
- Brazilian Portuguese edition (staged 12:14 PM CST) with Bible chapter audio (staged 3:30 PM CST): new live /pt/ with the Portuguese creator card at /pt/creator/, the pt/scripture text, and pt/audio narration in both voices (Antônio, Francisca). The Portuguese Scripture reader offers the public-domain Bíblia Portuguesa Mundial chapter audio for 80 books / 1,386 chapters, streamed from PublicDomainAudioBibles.com with the identical Internet Archive copy as backup; 1 and 2 Enoch show the Portuguese note without a player.
- The Portuguese creator card QR code, story image and link-preview image on live /pt/creator/ were made for the live address (the QR codes open https://theologytimeline.com/pt/creator/?ref=qr), and creator-card.png is the shared English link-preview image that the page references.
- Language switcher (English / Español / Português) and hreflang links for pt and pt-BR are live on /, /es/ and /pt/. GA4 reports tts_lang pt on the Portuguese pages.
- sitemap.xml: added https://theologytimeline.com/pt/ and https://theologytimeline.com/pt/creator/, and added the pt-BR alternate to the existing entries.
- index.html, es/index.html and pt/index.html: rebuilt live. Rebuilding /preview/, /preview/es/ and /preview/pt/ afterwards left staging unchanged.
- Local checks on the rebuilt live pages: release checks 114/114 (desktop and mobile, Google Analytics requests blocked, no Supabase writes); Portuguese chapter audio smoke test with --no-head 119/119; live_test on / 44/44, with /es/ and /pt/ failing only the English-wording checks of that English test.

### 3:30 PM CST: STAGING Portuguese Bible chapter audio (Bíblia Portuguesa Mundial) in the Scripture reader on /preview/pt/ (John [t636u] "Yes, add scripture audio if licensing permits for free in Portuguese")
- tools/portuguese_p4.py and tools/i18n/pt/p4/ (bpm_audio_map.json, build_map.py, smoke_pt_p4.py): the Portuguese Scripture reader now offers the public-domain Bíblia Portuguesa Mundial chapter audio for 80 books / 1,386 chapters (66 canonical + 14 deuterocanonical), streamed from PublicDomainAudioBibles.com with the identical Internet Archive copy as backup. If the primary fails, the chapter switches once to the backup and keeps its position; the backup is loaded whole and played from memory because Internet Archive serves the ZIP members without byte ranges, so seeking works there too. If both fail, a short Portuguese message is shown. Player labels are in Portuguese, with no narrator menu (one voice). 1-2 Enoch show a Portuguese note without a Listen pill or player.
- tools/build_preview.py: PORTUGUESE_P4_LIVE = False, so this is staging only. PORTUGUESE_LIVE stays False.
- preview/pt/index.html: rebuilt on top of the personal badge unlock timestamps. The Portuguese Credits and Privacy lines now name the BPM audio and its hosts. Live index.html and es/index.html, and /preview/ and /preview/es/, are unchanged.

### 2:55 PM CST: STAGING Exact unlock times for personal badges, so the Reading Plan resume card shows the newest badge right away, on /preview/, /preview/es/ and /preview/pt/ (John approved option 2 [pt638u])
- tools/engagement/engagement.js: newly unlocked badges now record an exact ISO timestamp (UTC, for example 2026-12-21T20:12:19.529Z) instead of only the local date. If several badges unlock in the same check, each gets a timestamp 1 ms later than the one before, in badge list order. Badges already saved as YYYY-MM-DD in this browser or in Supabase user_progress stay as they are and keep working.
- latestBadge(): the badge chip in the Tab 1 Resume and Highlights card (#engResume) now compares unlock moments. A later local day wins; on the same local day a timestamp beats a legacy date-only value; two timestamps compare by time. Before, badges earned on the same day tied and the chip kept showing the alphabetically last one, even after a reload.
- fmtDate(): formats both legacy YYYY-MM-DD values (parsed as a local date, as before) and ISO timestamps (shown in the reader's local time zone, so an evening unlock is not shown as the next UTC day). Tab 4 badge dates, screen reader labels and share cards use it.
- Sync merge (window.ttsEngMerge): when both devices have the same badge, the earlier unlock is kept. If one side has a legacy date and the other a timestamp on the same local day, the timestamp is kept so no precision is lost. Comparisons use the local calendar day of each timestamp.
- preview/index.html, preview/es/index.html and preview/pt/index.html: rebuilt staging. Live index.html and es/index.html are unchanged.
- Checks: a new badge timestamp check passed 78 of 78 on /preview/, /preview/es/ and /preview/pt/, desktop and mobile. It unlocks Word Seeker and then First Chapter on the same day and confirms the card shows First Chapter right away and after a reload; legacy date-only badges still show valid dates on Tab 4 and lose to a newer day or a same-day timestamp; 10 merge cases pass in both directions; an evening timestamp shows the local date; and no Supabase writes were attempted. The same check on the previous staging build failed 28 checks. smoke_engagement_w1 (182 passed, 15 failed) and smoke_engagement_w2 (360 passed, 9 failed) give the same results as the previous staging build, with the same failures.

### 2:44 PM CST: STAGING Removed the retired lock-screen audio module from /preview/, /preview/es/ and /preview/pt/ (John [pt641u] "Yes, remove that from staging. We wont pursue that any longer.")
- tools/build_preview.py: removed the lock-screen audio hook and the LOCKSCREEN_AUDIO_LIVE flag. The screen wake lock (tools/screen_wake_lock.py, SCREEN_WAKE_LOCK_LIVE = True) is unchanged.
- Deleted tools/lockscreen_audio.py and its dedicated test tools/lockscreen_audio_test.py.
- tools/ga4_analytics_test.py, tools/i18n/pt/smoke_pt.py and tools/seo_geo_test.py: checks that expected the lock-screen flag or module on staging now check that the retired hook is gone. tools/seo_geo_test.py uses PORTUGUESE_LIVE = False in place of the removed flag so its staging comparison path is unchanged. tools/screen_wake_lock_test.py uses the page pause and play buttons on staging instead of the retired lock-screen media controls.
- preview/index.html, preview/es/index.html and preview/pt/index.html: rebuilt staging without the lock-screen audio script (ttsLockAudioJs). The screen wake lock script is byte-identical to before. Live index.html and es/index.html are unchanged.
- Local: screen_wake_lock_test 62/62; ga4_analytics_test 175/175; Portuguese smoke test 0 failures; the three staging pages and live / and /es/ load with no page errors at desktop and phone sizes.

### 2:29 PM CST: STAGING Vocabulary expansion, 70 new Key Word Studies and 60 new Glossary terms on /preview/, /preview/es/ and /preview/pt/ (TB-105)
- tools/vocab_expand.py, tools/vocab_expand_words.py, tools/vocab_expand_glossary.py and tools/vocab_expand/forms_extra_*.json: added 70 Key Word Studies (109 to 179) across every era and the 400-year bridge, including Tarassō (Strong G5015, “trouble,” “stir up”; John 14:1, John 11:33, Matthew 2:3), which a search for “Tarasso” could not find before, plus Barak, Ahav, Qodesh, Emunah, Tefillah, Sōzō, Splanchnizomai, Huiothesia, Katallagē, Nikaō and others. Added 60 Glossary terms (20 to 80), such as Allegory, Baptism, Eucharist, Justification, Trinity and Typology. Content stays descriptive and notes where traditions differ.
- tools/build_preview.py: added VOCAB_EXPAND_LIVE = False, so the expansion applies only to staging. It runs on the English page before the Spanish and Brazilian Portuguese pages are built from it, so /preview/, /preview/es/ and /preview/pt/ all get the new entries. Live / and /es/ are unchanged. LOCKSCREEN_AUDIO_LIVE stays False.
- tools/i18n/es/p2/strings.json: Spanish translations of the new entries, reviewed for natural wording. tools/i18n/pt/p2/strings.json: Brazilian Portuguese translations of the new entries, reviewed and corrected after machine translation.
- Narration: the new Word Studies have Listen audio in both voices for each staging edition, added as new files without changing the existing word audio: preview/audio/words-5 and words-6 (Brian, Emma), preview/es/audio/words-5 to words-7 (Jorge) and words-5 to words-6 (Paloma), preview/pt/audio/words-5 to words-7 (Antônio) and words-5 to words-6 (Francisca). Each voice now covers all 179 Word Studies.
- tools/audio_test.py and tools/i18n/es/p3/smoke_es_p3.py: expect 179 Word Studies on staging pages and 109 on live.
- Checks: search for Tarasso, tarasso, tarassō and ταράσσω finds the Tarassō Word Study on the English, Spanish and Portuguese staging pages. Quoted English verses were checked against the BSB.

### 2:28 PM CST: LIVE RELEASE GA4 click tracking for the Sound Money, Living Water Amazon link, live on / and /es/ (John approved [pt642u] "Go live on tracking for sound money living water")
- index.html and es/index.html: rebuilt live with the tts_book_click event staged at 1:39 PM CST. Clicking, middle-clicking or pressing Enter on the "Sound Money, Living Water" Amazon link on the Meet the creator card now records tts_book_click with tts_lang (en or es) in Google Analytics. The diff against the previous live pages is only that 16-line block in each file.
- tools/ga4_analytics.py and the staging pages are unchanged. LOCKSCREEN_AUDIO_LIVE, PORTUGUESE_LIVE and the other staging-only work stay off live, and no live /pt/ exists.
- Local: book link checks on the rebuilt / and /es/ 19/19 passed (Google Analytics requests blocked during the test); ga4_analytics_test 175/175 passed.

### 1:50 PM CST: LIVE RELEASE Community ticker Hide and Show restore control, live on / and /es/ (John approved on voice call)
- tools/build_preview.py: set STRIP_RESTORE_LIVE = True. LOCKSCREEN_AUDIO_LIVE stays False, PORTUGUESE_LIVE stays False, and the GA4 tts_book_click event stays staging only.
- index.html and es/index.html: rebuilt live with the fix staged at 11:40 AM CST. Clicking Hide on the Tab 1 community ticker now collapses it into a slim bar ("Community highlights hidden" / "Celebraciones de la comunidad ocultas") with a Show / Mostrar button instead of removing it with no way back without closing the tab.
- The live rebuild would also have carried the staged tts_book_click code from tools/ga4_analytics.py, so that block was removed from the rebuilt live pages; tools/ga4_analytics.py and the staging pages are unchanged.
- Local: Hide, reload and Show checks passed on / and /es/ at desktop and mobile widths with no page errors; live_test on / 44/44 passed; /es/ 32/44, the same as before this change.

### 1:39 PM CST: STAGING GA4 click tracking for the Sound Money, Living Water Amazon link on /preview/, /preview/es/ and /preview/pt/ (TB-106)
- tools/ga4_analytics.py: added a delegated click listener (capture phase, plus auxclick for middle clicks) that records the custom event tts_book_click with tts_lang when a reader activates the "Sound Money, Living Water" Amazon link (.cn-book a, tools/creator_book.py) on the Meet the creator card. It works on every language edition, counts keyboard activation (Enter), and does not block the link, which opens Amazon in a new tab. No tts_book parameter is sent, because there is only one book link and tts_lang already shows the edition.
- tools/ga4_analytics_test.py: added checks on /preview/, /preview/es/ and /preview/pt/ that loading the page or clicking the book sentence beside the link does not record tts_book_click, that clicking the link or pressing Enter on it records tts_book_click once per activation with the right tts_lang (en, es, pt), that the link still opens in a new tab while the study page stays open, and that staging sends nothing to Google. All 175 checks passed.
- preview/index.html, preview/es/index.html and preview/pt/index.html: rebuilt staging with the new event. Live index.html and es/index.html are unchanged, and LOCKSCREEN_AUDIO_LIVE stays False.

### 12:14 PM CST: STAGING Brazilian Portuguese edition (Week 1 language rollout) on /preview/pt/
- Added the Brazilian Portuguese staging edition at preview/pt/ (index, creator card, scripture, narration audio) with PORTUGUESE_LIVE = False, so live / and /es/ are unchanged and no live /pt/ exists. Portuguese translation sources are in tools/portuguese.py, tools/portuguese_p2.py, tools/portuguese_p3.py, tools/audio_build_pt.py and tools/i18n/pt/. Shared modules tools/build_preview.py, tools/engagement.py, tools/engagement_w2.py, tools/ga4_analytics.py, tools/start_sync_badges.py and tools/sync_nudges.py gained Portuguese branches that only run for the Portuguese page.
- Site UI and study content translated to Brazilian Portuguese, including Start Here, the timeline and reading plan, Themes, Seminar Tutor, Progress & Badges, References & Tools, Credits & Privacy with the Google Analytics and Google Signals privacy notice, and the creator contact card. The Study Guide AI question bank is study-ai/qa-bank-pt.json (served from preview/study-ai/).
- In-site reader: the 66 books use the Biblia Livre (BLIVRE, CC BY 3.0 Brasil) and the 14 deuterocanonical books use the Biblia Portuguesa Mundial (BPM, public domain), tagged as deuterocanonical. Bible Gateway links open NVT for the 66 books and NRSVUE for deuterocanonical books. 1 and 2 Enoch stay in their English public-domain translations with Portuguese notes.
- Narration audio in two voices, Antonio (pt-BR-AntonioNeural) and Francisca (pt-BR-FranciscaNeural), with the same 18 tracks per voice as Spanish. The English BSB chapter audio stays hidden on the Portuguese page.
- GA4: the Portuguese pages use html lang pt-BR, so tts_lang reports pt. The staging guard still blocks GA4 on /preview/ unless ?ga_debug=1.
- tools/strip_restore.py: the staged Community ticker Hide and Show control has Portuguese labels. STRIP_RESTORE_LIVE and LOCKSCREEN_AUDIO_LIVE stay False.
- preview/index.html and preview/es/index.html: added hreflang links for pt-BR and a Portugues link in the footer language switcher.
- Local: Portuguese smoke test 27/27 passed.

### 11:40 AM CST: STAGING Community ticker Hide and Show restore control on /preview/ and /preview/es/
- tools/strip_restore.py and tools/build_preview.py: added STRIP_RESTORE_LIVE = False (staging only; live index.html and es/index.html untouched). LOCKSCREEN_AUDIO_LIVE stays False.
- Clicking Hide on the Tab 1 community ticker (#engStrip) now collapses it into a slim bar ("Community highlights hidden" / "Celebraciones de la comunidad ocultas") with a Show / Mostrar button instead of removing it with no way back without closing the tab. Stays collapsed across reloads in the same tab and restores the full rotating ticker immediately when Show is clicked.
- preview/index.html and preview/es/index.html: rebuilt staging pages and verified 8/8 Playwright checks (EN and ES, desktop and mobile, light and dark mode).

## 2026-12-20

### 3:42 PM CST: LIVE RELEASE Removed the "Optional · No account needed to start" line above the Save Your Progress card, live on / and /es/ (John [pt616u])
- index.html and es/index.html: rebuilt with the change staged earlier today. The line "Optional · No account needed to start" / "Opcional · No necesitas una cuenta para empezar" no longer appears above "Save your progress and track your journey" / "Guarda tu progreso y sigue tu recorrido". LOCKSCREEN_AUDIO_LIVE stays False.
- Local: live_test on / 44/44 passed; /es/ 32/44, the same as before this change (the failures check Spanish Report form links and the local noindex tag).

### 3:42 PM CST: STAGING Removed the "Optional · No account needed to start" line above the Save Your Progress card on /preview/ and /preview/es/ (John [pt616u])
- tools/start_sync_badges.py: removed the small uppercase line "Optional · No account needed to start" / "Opcional · No necesitas una cuenta para empezar" above the heading "Save your progress and track your journey" / "Guarda tu progreso y sigue tu recorrido" in the Start Here card, and dropped the heading's mt-1 top margin so no gap is left. tools/build_preview.py is unchanged, and LOCKSCREEN_AUDIO_LIVE stays False.
- preview/index.html and preview/es/index.html: rebuilt. Local: start_sync_badges_test 134/134 passed, sync_nudges_test 70/70 passed.

## 2026-12-19

### 1:37 AM CST: LIVE RELEASE Compact Tab 4 header, live on / and /es/ (John [pt589u] "Push it")
- tools/build_preview.py: TAB4_COMPACT_LIVE = True. TAB4_ADAPTIVE_LIVE and SYNC_NUDGES_LIVE stay True and LOCKSCREEN_AUDIO_LIVE stays False.
- index.html and es/index.html: rebuilt with the compact Tab 4 header staged on 2026-12-19 at 1:33 AM CST (title plus one short subtitle line, streak stats in their own card, tighter Community celebrations card while it sits at the top of Tab 4).
- tools/sync_nudges_test.py: no change needed. Local: 70/70 passed.

### 1:33 AM CST: STAGING Compact Tab 4 header on /preview/ and /preview/es/ (John [pt588u] "Yes")
- tools/build_preview.py: added TAB4_COMPACT_LIVE = False (staging only; live index.html and es/index.html untouched). TAB4_ADAPTIVE_LIVE and SYNC_NUDGES_LIVE stay True and LOCKSCREEN_AUDIO_LIVE stays False.
- tools/sync_nudges.py: on Tab 4 the intro card becomes a compact header with the title and one short subtitle line ("Streaks, badges, and your study rhythm" / "Rachas, insignias y tu ritmo de estudio") and tighter padding. The streak stats, nudge and study-day note move into their own card (#snStatsCard) right after the header, below the Community celebrations card while that card is at the top. While #engCommunity is in the top position, its padding and inner spacing are tighter on phones, and the gap above Tab 4 content is removed on phones.
- At 390x844, scroll Y = 0, on staging: #engCommunity starts at 417px in English and 501px in Spanish (it was about 1069px in English before). The staging-only banner adds 84px at the top, and the Spanish tab bar wraps onto five rows. The Save button ends at 731px in English and 815px in Spanish, so it is on the first screen in both languages.
- tools/sync_nudges_test.py: added checks at 390x844, scroll Y = 0, in English and Spanish: slim header present, stats moved to their own card, #engCommunity in the top position, top below 420px in English and below 520px in Spanish, and the Save button within 844px. 70/70 passed.

### 01:06 AM CST: LIVE RELEASE Adaptive Tab 4 Community card, live on / and /es/ (John [pt585u] "Push it")
- tools/build_preview.py: TAB4_ADAPTIVE_LIVE = True. SYNC_NUDGES_LIVE stays True and LOCKSCREEN_AUDIO_LIVE stays False.
- index.html and es/index.html: rebuilt with the adaptive Tab 4 Community card staged on 2026-12-19 at 12:58 AM CST (top of Tab 4 until signed in and opted in with a display name, then directly below Badges).
- tools/sync_nudges_test.py: no change needed; it does not require the adaptive code to be absent from live. Local: 64/64 passed.

### 12:58 AM CST: STAGING Adaptive Tab 4 Community card on /preview/ and /preview/es/ (John [pt584u] "Lets do it")
- tools/build_preview.py: added TAB4_ADAPTIVE_LIVE = False (staging only; live index.html and es/index.html untouched). SYNC_NUDGES_LIVE stays True and LOCKSCREEN_AUDIO_LIVE stays False.
- tools/sync_nudges.py: when the visitor is not signed into Sync, or is signed in without community opt-in and a valid display name, the Community celebrations card moves to the top of Tab 4, right after the Tab 4 intro card, with slightly tighter spacing on phones. Once signed in and opted in with a valid display name, it returns to directly below Badges, above the Completion Certificate. The placement is rechecked on load, on opening Tab 4, on sign-in and sign-out, and after saving Community settings or joining from the post-Sync step.
- Directional copy: checked Tab 4 and Start Here in English and Spanish; no copy refers to the Community card by position, so nothing needed changing. The "above" hint inside the Community card refers to its own display-name field and moves with the card.
- tools/sync_nudges_test.py: 64/64 passed on local /preview/ and /preview/es/ at 390px, covering both placements.

### 12:37 AM CST: LIVE RELEASE Sync & Community accolades nudges, live on / and /es/ (John [pt582u] "Ok, push it")
- tools/build_preview.py: SYNC_NUDGES_LIVE = True. LOCKSCREEN_AUDIO_LIVE stays False.
- index.html and es/index.html: rebuilt with the Sync and Community accolades nudges staged on 2026-12-19 at 12:24 AM CST (automatic Sync prompt visibility fix, Start Here layout and copy, Community entry points, accented display names, post-Sync display-name step, gentle in-moment nudges).
- Tests updated: start_sync_badges_test expects the Start Here section above the three drawers; ga4_analytics_test closes the automatic Sync prompt if it opens; sync_nudges_test expects the nudges on live.
- Supabase: cm_display_name_chars on public.community_milestones now allows accented Latin letters.
- Local tests: sync_nudges_test 58/58; start_sync_badges_test 134/134; ga4_analytics_test 151/151.

### 12:24 AM CST: STAGING Sync & Community accolades nudges on /preview/ and /preview/es/ (John [pt579u])
- tools/build_preview.py: added SYNC_NUDGES_LIVE = False (staging only; live index.html and es/index.html untouched; LOCKSCREEN_AUDIO_LIVE stays False).
- tools/sync_nudges.py:
  - Priority 1: fixed otherDialogOpen() visibility check (B1) so the hidden #ccQrDialog no longer blocks the automatic Sync prompt; Start Here welcoming hero Sync link ("Save your progress across devices" / "Guarda tu progreso en todos tus dispositivos"), moved #ssbSection above #fnDrawers, retitled Sync card, added Community celebrations link to #engCommunity, returning-visitor quiet dismissible line, and updated Step 5 of How to use ("above on this tab" / "arriba en esta pestaña") for directional consistency (A1-A6); strip invite CTA "Add your name" / "Agrega tu nombre" (B2), moved #engCommunity directly below Badges above Completion Certificate on Tab 4 (B3), and allowed accented Latin letters in display names with diacritic-normalized profanity check (B4).
  - Priority 2: added optional post-Sync display-name step inside #ctsSyncIn (Join/Skip) wired to community_opt_in + GA4 tts_community_opt_in.
  - Priority 3: added gentle in-moment nudges (badge toast Sync link, Tab 1 inline rhythm/return card with 44px buttons, 2nd badge/Audio Listener celebration prompt, signed-in Community prompt with "above" directional copy) with 7-day cooldown after 1 dismissal and permanent stop after 2 dismissals.
- tools/sync_nudges_test.py: 58/58 passed on local /preview/ and /preview/es/ at 390px mobile.

## 2026-12-18

### 9:06 PM CST: LIVE RELEASE GA4 Sync and achievement events, live on / and /es/ (John [t563u], [t565u])
- tools/build_preview.py: GA4_ENGAGEMENT_EVENTS_LIVE = True. LOCKSCREEN_AUDIO_LIVE stays False.
- index.html and es/index.html: rebuilt with tts_sync_complete, tts_community_opt_in, tts_badge_earned and tts_badge_share, and with tts_lang read from the page language so future languages report their own code. Neither live page carries the lock-screen audio module.
- GA4 property 570920675: tts_badge registered as an event-scoped custom dimension (TTS badge).
- Local tests: ga4_analytics_test 151/151; seo_geo 77/77 on local /preview/ and 79/79 on local /.

### 8:56 PM CST: STAGING (2/2) GA4 Sync and achievement events: rebuilt /preview/ and /preview/es/, plus test
- preview/index.html and preview/es/index.html: rebuilt with the four new events and the dynamic tts_lang.
- tools/ga4_analytics_test.py: checks the four new events on /preview/ and /preview/es/ (right action, once only, no re-fire on reload, no email, display name or sign-in token in the event log, staging-safe guard and ?ga_debug=1), checks that live / and /es/ do not carry them yet, and checks that LOCKSCREEN_AUDIO_LIVE stays False.
- Local tests: ga4_analytics_test 123/123. seo_geo 76/77 on local /preview/ and 78/79 on local /: the one failing check on each is "live and staging pages differ only by the title prefix, noindex tag and staging banner", which is expected while these events are staging only; it passes again once they are live.

### 8:56 PM CST: STAGING (1/2) GA4 Sync and achievement events on staging (John [t562u] "Yes")
- tools/ga4_analytics.py: four new privacy-safe GA4 events, recorded in window.__ttsGaEvents and sent to GA4 only when GA4 is active. tts_sync_complete fires once when a Sync sign-in finishes: the visitor returns from the email link or Google sign-in with the sign-in token in the URL, or submits the emailed 6-digit code, and the page then shows signed in. A visitor who was already signed in on an earlier visit is not counted. tts_community_opt_in fires when Save on the Community celebrations card turns sharing on. tts_badge_earned fires once per badge id that this browser has not counted before; badges already earned when the page loads are not counted. tts_badge_share fires on Download PNG or Open image in the badge share card, with the badge id and the method. The events carry tts_lang and, for badges, the badge id only: no email, display name, user id, token or code. tts_lang now comes from the page language, so future languages (pt, fr, zh, id, de, ko) report their own code.
- tools/build_preview.py: new GA4_ENGAGEMENT_EVENTS_LIVE = False, so the new events and the dynamic tts_lang are on /preview/ and /preview/es/ only; a --live build stays byte-identical to index.html. LOCKSCREEN_AUDIO_LIVE stays False.

### 10:21 AM CST: LIVE RELEASE (2/2) Google Signals privacy notice: rebuilt /preview/ and /preview/es/, plus test
- preview/index.html and preview/es/index.html: rebuilt with the same updated Privacy notice.
- tools/ga4_analytics_test.py: expects the Google Signals wording in the Privacy notice on staging and live, in English and Spanish.
- Local tests: ga4_analytics_test 70/70; seo_geo 77/77 on local /preview/ and 79/79 on local /.

### 10:20 AM CST: LIVE RELEASE (1/2) Google Signals privacy notice, live on / and /es/ (John [t554u] "Yes to all")
- tools/ga4_analytics.py: the Credits & Privacy notice now says the site uses Google Analytics (including Google Signals) to understand overall readership and aggregated demographics, in English and Spanish. It still says the site sets no cookies of its own and runs no advertising scripts.
- index.html and es/index.html: rebuilt with the updated Privacy notice. Neither live page carries the lock-screen audio module (ttsLockAudioJs); LOCKSCREEN_AUDIO_LIVE stays False.

### 10:05 AM CST: LIVE RELEASE (2/2) Audio chapter auto-complete: test for staging and live
- CHANGELOG.md: the time of the LIVE RELEASE (1/2) entry is corrected to 10:04 AM CST.
- tools/audio_autocomplete_test.py: now runs the behavior checks on live / and /es/ as well as /preview/ and /preview/es/, expects the module on all four pages, and checks that live index.html and es/index.html still do not carry the lock-screen audio module. The old check that the live pages were unchanged is replaced by a check that scripture JSON and audio files are unchanged.
- Local tests: audio_autocomplete_test 83/83; lockscreen_audio_test 44/44; ga4_analytics_test 70/70; start_sync_badges_test 134/134; seo_geo 77/77 on local /preview/ and 79/79 on local /; smoke_engagement_w2 369/369.

### 10:04 AM CST: LIVE RELEASE (1/2) Audio chapter auto-complete, live on / and /es/ (John [pt547u] "Go ahead and push it, looks good")
- tools/build_preview.py: AUDIO_AUTOCOMPLETE_LIVE = True, so when chapter audio finishes, the finished chapter is checked off on the live pages too. LOCKSCREEN_AUDIO_LIVE stays False, so lock-screen audio stays on staging only.
- index.html and es/index.html: rebuilt with the audio auto-complete fix. When chapter audio finishes, the finished chapter is checked off the same way swipe left or "Complete & Next" checks it, and the audio moves on to the next chapter as before. Neither live page carries the lock-screen audio module (ttsLockAudioJs). Scripture JSON and audio files are unchanged.
- preview/index.html and preview/es/index.html: rebuilt with the same settings; no change.

### 9:34 AM CST: STAGING (2/2) Audio chapter auto-complete: rebuilt /preview/ and /preview/es/, plus test
- preview/index.html and preview/es/index.html: rebuilt so that when chapter audio finishes, the finished chapter is checked off and the audio moves on to the next chapter as before. Live index.html and es/index.html, scripture JSON and audio files are unchanged.
- tools/audio_autocomplete_test.py (new): English and Spanish staging at phone size, reading block 2 Samuel 19-24; 1 Chronicles 21-29 + Psalms, with real playback seeked to the last second so each chapter ends by itself. The finished chapter's chip is checked, the count goes up by one, the reader moves on; pausing, seeking and clicking another chapter chip check nothing off; an already checked chapter stays checked and is not counted twice; the last chapter of a passage (2 Samuel 24) and the last chapter of the reading (Psalm 145) are checked off; in Ruth 1-4, finishing the last chapter's audio checks it off and the reading becomes Done; no console or page errors; live pages do not carry the fix. --deployed tests the deployed staging pages.
- Local tests: audio_autocomplete_test 45/45; lockscreen_audio_test 44/44; ga4_analytics_test 70/70; start_sync_badges_test 134/134; seo_geo 77/77 on local /preview/ and 79/79 on local /; smoke_engagement_w2 369/369; a --live build equals the live index.html and es/index.html.

### 9:32 AM CST: STAGING (1/2) Audio chapter auto-complete: build step (John [t545u] "When listening to the audio and a chapter is complete, it automatically progresses to the next chapter but the one that was just completed does not get checked off")
- Cause: when the reader chapter audio ends, its handler loads the next chapter and calls readerJump(next chapter). Since chapter swipe, readerJump only shows a chapter and never checks or unchecks anything; only swipe left, the "Complete & Next" button or the Right arrow (cswFwd) check a chapter off. On the last chapter of a passage the audio handler only refreshes the player, so that chapter was not checked off either. The Spanish page uses the same handler with the BLL audio, and the staging lock-screen audio module only watches the same ended event; it does not move chapters itself.
- tools/audio_autocomplete.py (new): adds a helper inside the chapter swipe code that checks off the chapter that finished, using the same steps as cswFwd (chip check mark, "n of m checked" count and bar, block Done when every chapter is checked, streaks and badges, saved progress and Sync) without moving the reader, so the audio keeps moving on as before. A listener that runs just before the audio handler sees the chapter that finished. Only a natural end of the chapter audio counts; pausing, seeking, errors and switching chapters by hand check nothing off. A chapter that is already checked stays checked and is not counted twice.
- tools/build_preview.py: AUDIO_AUTOCOMPLETE_LIVE = False, so the fix is on /preview/ and /preview/es/ only; a --live build is unchanged. LOCKSCREEN_AUDIO_LIVE stays False; START_SYNC_BADGES_LIVE and GA4_ANALYTICS_LIVE stay True.
- tools/seo_geo_test.py: accounts for AUDIO_AUTOCOMPLETE_LIVE = False when it compares staging against live (TTS_NO_AUDIO_AUTOCOMPLETE=1).

### 9:03 AM CST: LIVE RELEASE (4/4) Start Here sync and badges section and Google Analytics 4: tests for staging and live
- tools/ga4_analytics_test.py (new): checks /preview/, /preview/es/, / and /es/. The Measurement ID is in staging and live HTML; lock-screen audio stays off the live pages; staging (and local pages on 127.0.0.1) send no requests to googletagmanager.com or google-analytics.com by default, while ?ga_debug=1 loads gtag with debug_mode; deployed live / and /es/ load gtag.js and forward the custom events; tab, canon, Sync, reader chapter, chapter audio and Study Guide AI events are recorded with the right language; the Privacy notice wording is updated in English and Spanish, with no em or en dashes or banned phrases; no console or page errors. --deployed tests the deployed pages; Google requests are blocked by the test so it sends no hits.
- tools/start_sync_badges_test.py: expects the Start Here section on live / and /es/ once START_SYNC_BADGES_LIVE = True, and checks the live pages carry GA4 and not lock-screen audio; it now tests / and /es/ as well as /preview/ and /preview/es/.
- Local tests: ga4_analytics_test 70/70; start_sync_badges_test 134/134; seo_geo 77/77 on local /preview/ and 79/79 on local /; smoke_engagement_w2 369/369; lockscreen_audio_test 44/44.

### 9:01 AM CST: LIVE RELEASE (3/4) Google Analytics 4 on staging: rebuilt /preview/ and /preview/es/
- preview/index.html and preview/es/index.html: rebuilt with the GA4 tag and custom events and the updated Privacy notice. The staging guard keeps GA4 from loading on /preview/ and /preview/es/ unless ?ga_debug=1 is in the URL. The Start Here sync and badges section and lock-screen audio were already on staging.

### 9:01 AM CST: LIVE RELEASE (2/4) Start Here sync and badges section and Google Analytics 4: rebuilt live / and /es/
- index.html and es/index.html: rebuilt with the Start Here "Save your progress and track your journey" section above "Ready to start?" / "¿Listo para empezar?", the GA4 tag (G-57PV7EMGG4) with its custom events, and the updated Privacy notice. The lock-screen audio module (ttsLockAudioJs) is not on either live page. Scripture JSON and audio files are unchanged.

### 9:00 AM CST: LIVE RELEASE (1/4) Start Here sync and badges section and Google Analytics 4, live on / and /es/: build steps (John [t543u] "lets go with the Google recommendation and start that build"; John [t544u] "Looks great, push when the Analytics is set up.")
- Google Analytics 4: new property "Theology Timeline Studio" (properties/570920675) in the Analytics account AI-Bitcoin Video Project (accounts/382211111), time zone America/Chicago, currency USD; web stream "Theology Timeline Studio Web" (dataStreams/16579214164) with Measurement ID G-57PV7EMGG4; event-scoped custom dimensions tts_tab, tts_canon, tts_lang and tts_chapter.
- tools/ga4_analytics.py (new): adds the GA4 tag and lightweight custom events: tts_tab_view {tts_tab, tts_lang}, tts_canon_select {tts_canon, tts_lang}, tts_chapter_open {tts_chapter, tts_lang}, tts_audio_play {tts_chapter, tts_lang}, tts_sync_open {tts_lang} and tts_ai_ask {tts_lang} (count only; the question text is never read out or sent). window.ttsTrack(eventName, params) always records events in window.__ttsGaEvents (last 200). Guard: on /preview*, localhost or 127.0.0.1, gtag.js is not loaded and nothing is sent to Google unless the URL has ?ga_debug=1 (then debug_mode: true). Also updates the Privacy notice in Credits & Privacy, English and Spanish, to say the site uses Google Analytics, which sets analytics cookies, to understand overall readership.
- tools/build_preview.py: GA4_ANALYTICS_LIVE = True and START_SYNC_BADGES_LIVE = True, so both are in the live build as well as staging. LOCKSCREEN_AUDIO_LIVE stays False, so lock-screen audio stays on staging only.
- tools/seo_geo_test.py: accounts for GA4_ANALYTICS_LIVE when it compares staging against live (TTS_NO_GA4_ANALYTICS=1).

### 8:32 AM CST: STAGING (2/2) Start Here sync and badges section: rebuilt /preview/ and /preview/es/, plus test
- preview/index.html and preview/es/index.html: rebuilt with the new Start Here section above "Ready to start?" / "¿Listo para empezar?". Live index.html and es/index.html, scripture JSON and audio files are unchanged.
- tools/start_sync_badges_test.py (new): English and Spanish staging, desktop 1280 and phone 390, light and dark. The section is visible and sits above Ready to start; no horizontal overflow; the sync button opens the Sync dialog; the progress button opens Tab 4; no console or page errors; no em or en dashes or banned phrases in the section; live pages do not carry it. --live tests the deployed staging pages; --shots=DIR saves screenshots.
- Local tests: start_sync_badges_test 66/66; seo_geo 77/77 on local /preview/; smoke_engagement_w2 369/369; a --live build equals the live index.html.

### 8:31 AM CST: STAGING (1/2) Start Here sync and badges section: build step (John [pt540u] "Yes, draft this up")
- tools/start_sync_badges.py (new): adds a short section to the Start Here tab, right above "Ready to start?", in English and Spanish. "Why sync your progress?" says progress already saves automatically in the browser with no account, explains that adding an email is an optional backup that lets readers pick up on a phone, tablet, or computer with a one-tap email link and no password, and notes that the email is used only to sign in and sync unless the reader chooses occasional updates. A "Set up Sync progress" button opens the existing Sync dialog. "Track your journey: progress, streaks & badges" previews reading streaks, the 9 Era Passport stamps, the 14 study badges with shareable cards, the 12-week study heatmap, and the Completion Certificate, with an "Open Progress & Badges" button that opens Tab 4.
- tools/build_preview.py: START_SYNC_BADGES_LIVE = False, so the section is on /preview/ and /preview/es/ only; a --live build is unchanged (TTS_NO_START_SYNC_BADGES=1: staging without it).
- tools/seo_geo_test.py: compares staging with a staging build without the Start Here sync and badges section while START_SYNC_BADGES_LIVE = False.
- **Live (https://theologytimeline.com/):** untouched.

### 2:01 AM CST: LIVE RELEASE (2/2) Keep the screen awake while audio plays: test for the live pages
- tools/screen_wake_lock_test.py: new --prod option tests / and /es/ instead of /preview/ and /preview/es/ (with --live, the deployed production pages). On the live pages, which have no lock-screen module, the page pause and play buttons stand in for the lock-screen pause and play. The static checks now expect the screen wake lock module on the live pages once SCREEN_WAKE_LOCK_LIVE = True, and check that the live pages do not carry the lock-screen audio module (ttsLockAudioJs) and that scripture JSON and audio files are unchanged.
- Local tests: screen_wake_lock_test on local /preview/ and /preview/es/ 62/62; --prod on local / and /es/ 62/62; lockscreen_audio_test 44/44; audio_test 223/223; seo_geo 77/77 on local /preview/ and 79/79 on local /.

### 1:54 AM CST: LIVE RELEASE (1/2) Keep the screen awake while audio plays, live on / and /es/ (John "Looks good for both, push the code change" [pt537u])
- tools/build_preview.py: SCREEN_WAKE_LOCK_LIVE = True, so the live build includes the screen wake lock module on / and /es/.
- index.html and es/index.html: rebuilt with the screen wake lock module (the same script as on staging). While the reader chapter audio or the Brian / Emma / John narration is playing, the page asks the phone to keep the screen on; the request is released on pause, end or close. preview/index.html and preview/es/index.html are unchanged.
- The lock-screen and background audio module stays staging only (LOCKSCREEN_AUDIO_LIVE = False): live index.html and es/index.html do not contain ttsLockAudioJs. The screen wake lock does not depend on it; it listens to the site's own audio elements.
- Scripture JSON and audio files are unchanged.

### 1:17 AM CST: STAGING (2/2) Keep the screen awake while audio plays: rebuilt /preview/ and /preview/es/, plus test
- preview/index.html and preview/es/index.html: rebuilt with the screen wake lock module. Live index.html and es/index.html, scripture JSON and audio files are unchanged.
- tools/screen_wake_lock_test.py (new): phone size, English and Spanish staging, with a stub of navigator.wakeLock: no request before audio plays; screen lock requested and held while the reader chapter audio plays, with no repeated requests; released on the page pause button and on lock-screen pause, requested again on play; released by the browser while the page is hidden and requested again when the page is visible if audio is still playing, not if paused; kept across an automatic move to the next chapter, released when the last chapter ends and when the reader closes; era lesson narration and block guide mini player request and release the lock, including when the mini player closes; a browser without the API and a rejected request leave playback working with no errors. Static: staging pages carry the module, live pages do not, a fresh live build equals the live page.
- Local tests: screen_wake_lock_test 60/60; lockscreen_audio_test 44/44; audio_test 221/221; seo_geo 77/77 on local /preview/.
- **Live (https://theologytimeline.com/):** untouched.

### 1:14 AM CST: STAGING (1/2) Keep the screen awake while audio plays: build step (John [pt530u])
- John said on 2026-12-18 that after the Android screen goes to sleep the scripture audio keeps advancing with no sound, and suggested stopping the screen from sleeping ([pt530u]).
- tools/screen_wake_lock.py (new): adds a script to the end of the finished English and Spanish pages.
  - While the reader chapter audio or the Brian / Emma / John narration is actually playing, the page requests navigator.wakeLock.request('screen'), so the phone's automatic screen timeout does not turn the screen off. Works where the Screen Wake Lock API is supported (Android Chrome, iOS Safari 16.4 and later).
  - The lock is released when playback pauses, ends, or the player is closed, and requested again when the page becomes visible if audio is still playing, because browsers release screen wake locks when the page is hidden.
  - If the API is missing or the request is rejected, nothing happens and playback is unaffected.
  - A website wake lock cannot stop the listener from locking the screen with the power button.
- tools/build_preview.py: SCREEN_WAKE_LOCK_LIVE = False, so the module is on /preview/ and /preview/es/ only; a --live build is unchanged (TTS_NO_SCREEN_WAKE_LOCK=1: staging without it).
- tools/seo_geo_test.py: compares staging with a staging build without the screen wake lock module while SCREEN_WAKE_LOCK_LIVE = False.
- **Live (https://theologytimeline.com/):** untouched.

## 2026-12-17

### 12:18 AM CST: STAGING (2/2) Lock-screen and background audio: rebuilt /preview/ and /preview/es/, plus test
- preview/index.html and preview/es/index.html: rebuilt with the lock-screen and background audio module. Live index.html and es/index.html, scripture JSON and audio files are unchanged.
- tools/lockscreen_audio_test.py (new): phone size, English and Spanish staging: Media Session handlers and metadata, lock-screen pause / play / seek / next / previous chapter, resume after a browser pause while the page is hidden, next chapter after a chapter ends while hidden, preload, page pause / speed / narrator still working, reader close, Brian / Emma narration and the mini player, no console errors, live pages unchanged.
- Local tests: lockscreen_audio_test 44/44; audio_test 221/221; smoke_engagement_w2 369/369; smoke_engagement_w1 458/458; seo_geo 77/77.
- **Live (https://theologytimeline.com/):** untouched.

### 12:18 AM CST: STAGING (1/2) Lock-screen and background audio: build step (John approved 2026-12-17)
- John asked on 2026-12-17 whether scripture audio can keep playing after the phone screen goes to sleep ([t515u]), and approved adding it for Android and Apple phones ([t516u] "Yes and can you do the same for Apple phones?").
- tools/lockscreen_audio.py (new): adds a script to the end of the finished English and Spanish pages.
  - Media Session: while the reader chapter audio (English BSB from openbible.com, Spanish BLL from AudioBiblia.org or the Internet Archive fallback) or the Brian / Emma / John narration plays, the lock screen or media notification shows the book and chapter or the lesson title, with the site icon as artwork. Its play, pause, stop, seek back / forward (15 s), seek-to and, for chapter audio, next / previous chapter controls drive the site's own players.
  - Safari audio session: sets navigator.audioSession.type = 'playback' where supported (Safari 16.4 and later).
  - If the browser pauses the audio by itself while the page is hidden (screen off), and the listener did not pause it, playback resumes; a watchdog retries every 4 s while audio should be playing. Pauses from the page buttons, lock-screen controls, the end of a clip, loading another chapter, switching voice or closing the player are respected.
  - Next chapter: the following chapter is preloaded while the current one plays; if the browser refuses to start the next chapter while the screen is off, it starts when the page can run again.
- tools/build_preview.py: LOCKSCREEN_AUDIO_LIVE = False, so the module is on /preview/ and /preview/es/ only; a --live build is unchanged (TTS_NO_LOCKSCREEN_AUDIO=1: staging without it).
- tools/seo_geo_test.py: compares staging with a staging build without the lock-screen audio module while LOCKSCREEN_AUDIO_LIVE = False.
- **Live (https://theologytimeline.com/):** untouched.

### 1:13 PM CST: LIVE RELEASE (2/2) Engagement & Achievements Wave 2: smoke test for the live pages (John t507u)
- tools/smoke_engagement_w2.py: new --prod option tests / and /es/ instead of /preview/ and /preview/es/ (with --live, the deployed production pages). The static checks now expect Wave 2 on the live pages once ENGAGEMENT_W2_LIVE = True, and check that a fresh live build equals the committed live page.
- Local tests: smoke_engagement_w2 --prod on local / and /es/ 367/367; staging /preview/ and /preview/es/ 369/369; smoke_engagement_w1 --prod 458/458; seo_geo on local live / 79/79.

### 1:13 PM CST: LIVE RELEASE (1/2) Engagement & Achievements Wave 2 live on / and /es/ (John t507u)
- tools/build_preview.py: ENGAGEMENT_W2_LIVE = True, so the live build includes Wave 2 on / and /es/.
- index.html and es/index.html: rebuilt with Wave 2. Tab 4 gains the Weekly Rhythm ring (3 / 5 / 7 days a week), the 9 Era Passport stamps and the Completion Certificate (Sample Preview before 100%, Print Certificate and Download PNG at 100%), and the bottom button of Tab 4 now works and opens the lesson the reader is on, with that lesson in its label and the same muted dark style. preview/index.html and preview/es/index.html are unchanged (byte-identical after the rebuild). Scripture JSON and audio files are unchanged.

### 12:41 PM CST: STAGING (3/3) Engagement Wave 2: rebuilt /preview/ and /preview/es/
- preview/index.html and preview/es/index.html: rebuilt with Wave 2. Live index.html and es/index.html, scripture JSON and audio files are unchanged (ENGAGEMENT_W2_LIVE = False).

### 12:41 PM CST: STAGING (2/3) Engagement Wave 2: build step and smoke test
- tools/build_preview.py: ENGAGEMENT_W2_LIVE = False, so Wave 2 is on /preview/ and /preview/es/ only; a --live build is unchanged (TTS_NO_ENGAGEMENT_W2=1: staging without it).
- tools/smoke_engagement_w2.py (new): EN and ES, desktop 1280x800 and phone 390x844, light and dark: Tab 4 order, the bottom button (labels for a new visitor, a lesson in progress and all done; muted style; the click opens the era with the lesson in view), Weekly Rhythm (3 / 5 / 7, ring count Monday to today, status line, saved and kept after a reload, sync merge), Era Passport (9 stamps in order, states, click to era), Completion Certificate (progress, locked Sample Preview, saved name, Print and Download PNG at 100%, print view), contrast, no overflow, no dashes, no console errors, live pages untouched and a fresh live build identical.
- tools/seo_geo_test.py: compares staging with a staging build without Wave 2 while ENGAGEMENT_W2_LIVE = False.
- Local tests: smoke_engagement_w2 370/370; smoke_engagement_w1 458/458; seo_geo 77/77 on local /preview/.

### 12:41 PM CST: STAGING (1/3) Engagement Wave 2: Weekly Rhythm ring, Era Passport, Completion Certificate and the Tab 4 bottom button fix (John t504u-t506u)
- tools/engagement/engagement_w2.js (new): placed inside the Wave 1 closure by tools/engagement_w2.py, so it shares the engagement data and save/refresh. Adds to 4. Progress & Badges (EN and ES):
  - Weekly Rhythm: a 3 / 5 / 7 days a week selector (5 by default) and an SVG ring with "X / goal days this week", counted Monday to Sunday from the same study days as the 12-week heatmap, a status line and the week's day dots. The goal is saved in tts-engagement-v1 (weeklyGoal, weeklyGoal_t), which already syncs in public.user_progress (no schema change); sync keeps the newer choice.
  - Era Passport: 9 stamps (Eras 1-5, the 400-Year Bridge, Eras 6-8, labels from the page data) with their own inline SVG emblems, Not started / In progress (n/N) / Stamped (gold seal and the date it was finished; "Completed" for eras finished before Wave 2). A stamp click opens that era on 1. Timeline & Reading Plan.
  - Completion Certificate: "n of 50 reading blocks complete" with a bar and a name field (defaults to the community display name, saved and synced). Before 100% only Preview Sample Certificate (dialog marked Sample Preview, watermarked); at 100% Print Certificate (prints only the certificate, landscape) and Download PNG (1650x1275 canvas, no watermark).
  - Bottom button of Tab 4: it never worked because the page binds .guide-jump-btn clicks once at load (document.querySelectorAll in the main script) and the Wave 1 button is created later, so it had no click handler. It now has its own delegated handler and names the lesson the reader is on ("Back to Era 3: 2 Samuel 19-24 →" / "Volver a la Era 3: ..."; "Continue ..." if the label would be too long; "Start Era 1 →" / "Comenzar la Era 1 →" for a new visitor; the old label once everything is done). A click opens Tab 1 at that era and scrolls smoothly to the lesson. Same muted dark style.
- tools/engagement/engagement_w2.css (new): styles for the ring, selector, stamps, certificate card, dialog and print view (light and dark).
- tools/engagement_w2.py (new): adds the Wave 2 script and styles to the finished English and Spanish pages after Wave 1.

### 11:54 AM CST: LIVE RELEASE (2/2) Engagement & Achievements Wave 1: smoke test for the live pages (John t503u)
- tools/smoke_engagement_w1.py: new --prod option tests / and /es/ instead of /preview/ and /preview/es/ (with --live, the deployed production pages). The static checks now expect the engagement module on the live pages once ENGAGEMENT_LIVE = True, and check that scripture JSON and audio files are untouched.
- Local tests: smoke_engagement_w1 --prod on local / and /es/ 458/458; staging /preview/ and /preview/es/ 458/458; seo_geo on local live / 79/79.

### 11:54 AM CST: LIVE RELEASE (1/2) Engagement & Achievements Wave 1 live on / and /es/ (John t503u)
- tools/build_preview.py: ENGAGEMENT_LIVE = True, so the live build includes Wave 1 on / and /es/.
- index.html and es/index.html: rebuilt with Wave 1. New 6-tab bar with 4. Progress & Badges (4. Progreso y logros) and How to Use (Cómo usarlo) as the first sub-tab of Tab 5; the Resume & Highlights bar at the top of Tab 1 with a 24px gap; the community celebration strip with real milestones from the first one and the sharing nudge; streaks, the 12-week heatmap, 14 badges with share cards, and opt-in community sharing synced through public.user_progress. preview/index.html and preview/es/index.html are unchanged. Scripture JSON and audio files are unchanged.

### 11:34 AM CST: STAGING (2/2) Engagement Wave 1: rebuilt /preview/ and /preview/es/ with the Resume card spacing fix
- preview/index.html and preview/es/index.html: rebuilt with the 24px gap below the Resume & Highlights card. Live index.html and es/index.html are unchanged (ENGAGEMENT_LIVE = False).
- Local tests: smoke_engagement_w1 458/458, with the measured gap 24px in all 8 runs; seo_geo 77/77 on local /preview/.

### 11:34 AM CST: STAGING (1/2) Engagement Wave 1: gap below the Resume & Highlights card on Tab 1
- tools/engagement/engagement.css: the Resume & Highlights bar gets margin-bottom 1.5rem (24px), the same gap as between the Timeline card and the celebration strip below it (Tab 1 space-y-6). Before, the Timeline card set margin-top 0 on itself, so the Resume card touched it with no gap. John noticed this on his phone [t502u].
- tools/smoke_engagement_w1.py: checks that the gap between the bottom of the Resume card and the top of the Timeline card is at least 10px (EN and ES, desktop and phone, light and dark).

### 11:18 AM CST: STAGING (2/2) Engagement Wave 1: rebuilt /preview/ and /preview/es/ with the celebration strip refinement
- preview/index.html and preview/es/index.html: rebuilt with the celebration strip refinement and the updated community sharing copy. Live index.html and es/index.html, scripture JSON and audio files are unchanged (ENGAGEMENT_LIVE = False).
- Local tests: smoke_engagement_w1 450/450; seo_geo 77/77 on local /preview/.

### 11:18 AM CST: STAGING (1/2) Engagement Wave 1: celebration strip shows real milestones from the first one and keeps the sharing nudge
- tools/engagement/engagement.js: the celebration strip now shows real shared milestones as soon as there is 1 (was 3). With 0 to 2 real milestones the encouragement line stays in the rotation with any real milestones and the weekly pulse; with 3 or more, only the real milestones and the weekly pulse. The sharing nudge stays in the rotation at every size until the viewer turns on community sharing, and the strip rebuilds when the viewer opts in or out in Tab 4 or when sync updates the choice. New nudge copy, EN: "Share your progress to help show our community growing in the Word." with "Turn on sharing"; ES: "Comparte tu progreso para mostrar cómo crece nuestra comunidad en la Palabra." with "Activar compartir". The Tab 4 community sharing description now says sharing encourages others and helps show the growth of spreading the Word (EN and ES).
- tools/smoke_engagement_w1.py: new strip checks with mocked milestone answers for 0, 1, 2 and 3 real milestones (EN and ES, desktop and phone): real milestones shown, encouragement kept or dropped, pulse shown, nudge present when not opted in, nudge button opens the Tab 4 sharing card, nudge removed after opting in (also after reload) and back after opting out.

### 10:36 AM CST: STAGING (3/3) Engagement Wave 1: rebuilt /preview/ and /preview/es/
- preview/index.html and preview/es/index.html: rebuilt with Engagement & Achievements Wave 1. Live index.html and es/index.html, scripture JSON and audio files are unchanged.
- tools/seo_geo_test.py: knows ENGAGEMENT_LIVE and the new Tab 4 (progress) when it walks the tabs.
- Local tests: smoke_engagement_w1 350/350 (static 10, and 8 runs: EN and ES, desktop and phone, light and dark); seo_geo 77/77 on local /preview/; a --live rebuild equals index.html.

### 10:36 AM CST: STAGING (2/3) Engagement Wave 1: build step and smoke test
- tools/engagement.py: applied to the finished English and Spanish staging pages. Tab 4 becomes 4. Progress & Badges (4. Progreso y logros); How to Use (Cómo usarlo) moves into Tab 5 as its first sub-tab; #how-to-use, #guide, #como-usarlo and a saved old Tab 4 open Tab 5 > How to Use; site search still finds the How to Use sections. tts-engagement-v1 joins the synced payload (eng), merged across devices (union of study days, max longest streak, earliest badge dates, newest community choice).
- tools/build_preview.py: ENGAGEMENT_LIVE = False (staging only; a --live build is byte-identical to index.html). TTS_NO_ENGAGEMENT=1 builds staging without it.
- tools/smoke_engagement_w1.py: Playwright smoke test of /preview/ and /preview/es/, desktop 1280x800 and phone 390x844, light and dark; --live runs it against https://theologytimeline.com.

### 10:36 AM CST: STAGING (1/3) Engagement Wave 1: Supabase community milestones SQL and the engagement module
- tools/engagement/community_milestones.sql: applied to Supabase project ymfiguujvopxzylttafd as migration community_milestones_wave1. public.community_milestones (RLS on; authenticated users insert, read and delete only their own rows; no anon access to the table, so user_id is never exposed), display-name checks (2 to 24 safe characters), a guard trigger (profanity check, at most 1 share per milestone per UTC day and 5 per user per UTC day), and two zero-PII SECURITY DEFINER RPCs granted to anon and authenticated: get_public_community_milestones(p_limit, max 30) and get_weekly_community_pulse().
- tools/engagement/engagement.js and engagement.css: streaks with a 1-day grace window, 12-week heatmap, 14 SVG badges with toasts and canvas share cards (1200x630 and 1080x1080, Download PNG), the Tab 1 Resume & Highlights bar, the opt-in community celebration strip (10-minute sessionStorage cache, 8-second rotation, pause, next, n/N, Hide, centered controls on phones, hidden while the reader or a dialog is open) with the Quiet Community Pulse fallback, and the opt-in community sharing card. English and Spanish copy, automatic dark theme.

## 2026-12-16

### 10:01 PM CST: LIVE RELEASE (4/4) Spanish Phase 4 live: smoke tests (John t477u)
- tools/i18n/es/p4/smoke_es_p4.py: expects SPANISH_P4_LIVE = True and Phase 4 BLL chapter audio on live /es/ (new --live option runs every browser check on <base>/es/); still checks for zero requests to openbible.com and English /audio/.
- tools/i18n/es/p3/smoke_es_p3.py: with --live, the reader check now expects the BLL chapter audio to be offered on live /es/ instead of hidden, and still forbids openbible.com and English narration requests.
- Local tests: Spanish Phase 4 smoke --live on local /es/ 114/114 and default (staging) 114/114; Spanish Phase 3 smoke --live 183/183; seo_geo 79/79 on local live / and 77/77 on local /preview/. English pages, English scripture and all audio files unchanged.

### 10:01 PM CST: LIVE RELEASE (3/4) Spanish Phase 4 live: staging llms files (John t477u)
- preview/llms.txt and preview/llms-full.txt: the same Spanish edition section as the live files, describing the live Spanish BLL chapter audio for all 66 canonical books.

### 10:01 PM CST: LIVE RELEASE (2/4) Spanish Phase 4 live: es/index.html and live llms files (John t477u)
- es/index.html: rebuilt with Phase 4. The in-site Spanish reader now plays BLL chapter audio for all 66 canonical books from AudioBiblia.org, with the Internet Archive copy as automatic fallback; deuterocanonical books and 1-2 Enoch show the Spanish unavailability note. The Credits chapter audio line now names the BLL audio from AudioBiblia.org (copia de respaldo en Internet Archive). Spanish JSON-LD (inLanguage es, /es/ ids), canonical and hreflang unchanged.
- llms.txt and llms-full.txt: Spanish edition section now describes the live Spanish BLL chapter audio.
- Local tests: Spanish Phase 4 smoke --live on local /es/ 114/114; Spanish Phase 3 smoke --live 183/183; seo_geo 79/79 on local live /. English index.html, creator pages and English scripture and audio unchanged.

### 10:01 PM CST: LIVE RELEASE (1/4) Spanish Phase 4: BLL Bible chapter audio on live /es/ (John t477u)
- tools/build_preview.py: SPANISH_P4_LIVE = True, so the live build of /es/ includes the BLL Bible chapter audio (AudioBiblia.org, Internet Archive backup) that was on staging /preview/es/.
- tools/seo_geo_es.py: comments updated; the Spanish edition section for llms.txt and llms-full.txt now says all 66 canonical books have live Spanish BLL chapter audio in the in-site reader, and that the deuterocanonical books and 1-2 Enoch show a Spanish note saying chapter audio is not yet available. The section is refreshed on every build.
- Local tests so far: Spanish Phase 4 smoke on local live /es/ 114/114 and on local staging 114/114; Spanish Phase 3 smoke --live on local /es/ 183/183; seo_geo 79/79 on local live / and 77/77 on local /preview/. English pages, English scripture and all audio files unchanged.

### 9:38 PM CST: LIVE RELEASE (6/6) Spanish SEO + GEO: staging llms files (John t474u)
- preview/llms.txt and preview/llms-full.txt: the same Spanish edition section as the live files.
- Local tests: seo_geo 79/79 on local live / and 77/77 on local /preview/; Spanish SEO checks passed on local live and staging (one check-script false alarm: it counted "Report a possible error" inside JavaScript templates, which the page translates at runtime; the header link itself reads "Reportar un posible error"); Spanish Phase 3 smoke on live /es/ 183/183 and staging 183/183; Spanish Phase 4 smoke 112/112; creator_share 67/67 on live and staging. English scripture and all audio files unchanged.

### 9:37 PM CST: LIVE RELEASE (5/6) Spanish SEO + GEO: staging creator pages (John t474u)
- preview/creator/index.html and preview/es/creator/index.html: bidirectional hreflang links for the staging creator pages (en, es, x-default, pointing at /preview/creator/ and /preview/es/creator/).
- Local tests: seo_geo 79/79 on local live / and 77/77 on local /preview/; Spanish SEO checks 27/28 on local live and 23/24 on local staging (the one reported failure in each is a check-script mistake: it counted "Report a possible error" inside JavaScript templates, which the page translates at runtime; the header link itself reads "Reportar un posible error"); Spanish Phase 3 smoke on live /es/ 183/183 and staging 183/183; Spanish Phase 4 smoke 112/112; creator_share 67/67 on live and staging. English scripture and all audio files unchanged.

### 9:37 PM CST: LIVE RELEASE (4/6) Spanish SEO + GEO: staging /preview/es/ and creator pages (John t474u)
- preview/es/index.html: the same Spanish SEO + GEO changes as live /es/; its Credits name the BLL chapter audio from AudioBiblia.org (with the Internet Archive backup), which is on staging only.
- creator/index.html and es/creator/index.html: bidirectional hreflang links (en https://theologytimeline.com/creator/, es https://theologytimeline.com/es/creator/, x-default https://theologytimeline.com/creator/).

### 9:37 PM CST: LIVE RELEASE (3/6) Spanish SEO + GEO: English pages and live /es/ (John t474u)
- index.html and preview/index.html: added <meta property="og:locale:alternate" content="es_LA" />. Nothing else on the English pages changed.
- es/index.html: Spanish JSON-LD (Spanish stops and canons, /es/ url and @id, dateModified 2026-12-16), Credits now credit the Spanish narration by Jorge (es-MX) and Paloma (es-US), and say the chapter audio is English-only for now with Spanish chapter audio coming soon; the <noscript> summary now covers key facts, study tools, the five canon options and all nine stops in Spanish (about 43,800 characters, was about 1,460); header labels in Spanish (Saltar al contenido principal, Inicio: Era 1 · Génesis 1–11, Reportar un posible error); og:image and twitter:image point to og-image-es.png with Spanish alt text; og:locale:alternate en_US. The reader chapter audio stays hidden (SPANISH_P4_LIVE = False).

### 9:37 PM CST: LIVE RELEASE (2/6) Spanish SEO + GEO: sitemap and llms files (John t474u)
- sitemap.xml: /creator/ and /es/creator/ now list the hreflang alternates (en, es, x-default), and /creator/ lastmod is 2026-12-16.
- llms.txt and llms-full.txt: new "Spanish edition" section covering https://theologytimeline.com/es/, the public-domain Santa Biblia libre Latinoamericano (BLL) reader for the 66 canonical and 14 deuterocanonical books, NTV and DHH Bible Gateway links, Spanish narration by Jorge and Paloma, the Spanish canon settings, the free-to-use non-denominational scope, and https://theologytimeline.com/es/creator/.

### 9:37 PM CST: LIVE RELEASE (1/6) Spanish SEO + GEO: build source and Spanish preview image (John t474u)
- **LIVE RELEASE.** John approved in chat ([t474u]: "You can fix the SEO and GEO issues and push it without my review").
- tools/seo_geo_es.py (new): runs at the end of every build and adds the Spanish SEO + GEO fixes: Spanish JSON-LD on /es/ (Spanish era names, descriptions and dates, stops list and canon names and descriptions; url and @id under https://theologytimeline.com/es/; dateModified 2026-12-16), updated Spanish Credits (study narration by Jorge, es-MX, and Paloma, es-US; chapter audio English-only for now on live /es/, BLL audio from AudioBiblia.org on /preview/es/), an expanded Spanish <noscript> summary, Spanish header labels, og-image-es.png with Spanish alt text, og:locale:alternate on both languages, creator page hreflang (en, es, x-default), and a Spanish edition section in llms.txt and llms-full.txt.
- tools/build_preview.py: calls tools/seo_geo_es.py at the end of the build. SPANISH_P4_LIVE stays False, so the Phase 4 chapter audio stays on /preview/es/ only.
- og-image-es.png (new): 1200x630 Spanish link-preview image in the same style as og-image.png (grey background, orange book, site name) with "Estudio bíblico cronológico gratuito", "De la Creación al Apocalipsis" and theologytimeline.com/es.

### 8:56 PM CST: STAGING (4/4) Spanish Phase 4: smoke tests
- tools/i18n/es/p4/smoke_es_p4.py: checks /preview/es/ at 412 px and 1280 px, light and dark: the IA fallback map against the real IA metadata and all 1,189 AudioBiblia.org and IA files (200/206 audio); playback and seek of Genesis 1, Psalm 23 and John 1 from AudioBiblia.org at 1×; speed button, chapter pills and auto-advance; AudioBiblia.org blocked (Playwright route abort) falls back to the exact IA file; both sources failing shows the Spanish error once; Sabiduría, 1 Macabeos, 1 Enoc and 2 Enoc show the note without a player; no openbible.com or English /audio/ requests; live /es/ still hides the reader chapter audio.
- tools/i18n/es/p3/smoke_es_p3.py: on staging /preview/es/ the reader check now expects the Phase 4 BLL chapter audio (Listen pill visible, no openbible.com); live /es/ (--live) still expects it hidden. It still forbids openbible.com and English /audio/ requests.
- Local tests: Spanish Phase 4 smoke 112/112 ALL PASS; Spanish Phase 3 smoke on staging 183/183 and live /es/ 183/183; Spanish Phase 2 smoke ALL PASS; canon ALL PASS; funnel 353/353; seo_geo 77/77; site_search 38/38; ui 0 errors; creator_share 67/67.

### 8:56 PM CST: STAGING (3/4) Spanish Phase 4: rebuilt /preview/es/ with the BLL chapter audio
- preview/es/index.html rebuilt: the Scripture reader offers the BLL chapter audio for the 66 canonical books (Listen pill "Escuchar", player with play, seek and speed, next-chapter auto-advance, chapter-pill switching), with the AudioBiblia.org / Internet Archive fallback and the Spanish note for the deuterocanon and 1–2 Enoch.
- Live pages (index.html, es/index.html, creator/, es/creator/), preview/index.html, scripture and all audio files unchanged.

### 8:56 PM CST: STAGING (2/4) Spanish Phase 4: BLL chapter audio module and build flag
- tools/spanish_p4.py: adds BLL Bible chapter audio to the Spanish Scripture reader on staging. AudioBiblia.org (https://audiobiblia.org/spabll_ab/, public domain) is the primary source; if its file fails (error, or no data within 15 s) that chapter switches once to its Internet Archive copy and keeps playing from the same position. If both fail, a short Spanish message is shown and nothing retries in a loop.
- The Phase 3 early return in audioReaderShow() and the CSS hiding the reader's Listen pill and player are undone on the staging Spanish page only. Spanish labels (Escuchar capítulo, Ocultar el reproductor, Reproducir / Pausar el audio del capítulo), one voice (no narrator menu), default 1×, and the attribution line "Audio: Santa Biblia libre Latinoamericana (BLL) · AudioBiblia.org / eBible.org · Dominio público".
- The 14 deuterocanonical books and 1–2 Enoch: no Listen pill or player; the note "El audio de capítulos en español cubre los 66 libros canónicos y aún no está disponible para este libro." shows in the player's place.
- tools/build_preview.py: SPANISH_P4_LIVE = False, so the module runs only on the staging build (preview/es/index.html); a --live build leaves es/index.html unchanged.

### 8:56 PM CST: STAGING (1/4) Spanish Phase 4: Internet Archive fallback map for the BLL chapter audio
- tools/i18n/es/p4/build_map.py: reads the real Internet Archive item metadata (https://archive.org/metadata/01-genesis-audio-completo, public domain) and matches every chapter of the 66 canonical books by its Spanish book name and chapter number, so no file name is guessed (accents, the duplicate prefixes 05_ Éxodo / Deuteronomio and 34_ Nehemías / Nahúm, and the odd names 62_1Juan01.m4a and 64_3_Juan_01.m4a).
- tools/i18n/es/p4/bll_audio_map.json: the exact IA file name of each chapter; 66 books / 1,189 chapters mapped one-to-one to the 1,189 IA audio files.

### 7:57 PM CST: LIVE RELEASE (14/14) Spanish Phase 3: Spanish narration manifest and theologytimeline.com/es/
- es/audio/manifest.json: segment times for Jorge (es-MX-JorgeNeural) and Paloma (es-US-PalomaNeural), copied from preview/es/audio/.
- es/index.html: Spanish narration on the Listen buttons (Start Here, era lessons, reading-block guides, Key Word Studies, Red Threads, Tradition Perspectives, References & Tools, About the creator) with the Jorge / Paloma switcher and Spanish player labels; the English BSB chapter audio stays hidden in the reader. Six Era 1 Key Word Study cards now show their Spanish word, and "Tohu and bohu" reads "Tohu y bohu".
- Local tests: Spanish Phase 3 smoke on live /es/ 183/183 and staging 183/183; Spanish Phase 2 smoke 122/122; canon ALL PASS; funnel 353/353; seo_geo 77/77; site_search 38/38; ui 0 errors; creator_share 67/67. index.html, creator/, es/creator/, scripture and English audio unchanged.

### 7:57 PM CST: LIVE RELEASE (13/14) Spanish Phase 3: Spanish narration MP3s (12 of 12)
- es/audio/: words-2-paloma.mp3, words-3-paloma.mp3, words-4-paloma.mp3 (39.1 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (12/14) Spanish Phase 3: Spanish narration MP3s (11 of 12)
- es/audio/: threads-paloma.mp3, welcome-paloma.mp3, words-1-paloma.mp3 (21.9 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (11/14) Spanish Phase 3: Spanish narration MP3s (10 of 12)
- es/audio/: era-9-paloma.mp3, lenses-paloma.mp3, reference-paloma.mp3 (6.8 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (10/14) Spanish Phase 3: Spanish narration MP3s (9 of 12)
- es/audio/: era-6-paloma.mp3, era-7-paloma.mp3, era-8-paloma.mp3 (5.0 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (9/14) Spanish Phase 3: Spanish narration MP3s (8 of 12)
- es/audio/: era-3-paloma.mp3, era-4-paloma.mp3, era-5-paloma.mp3 (4.8 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (8/14) Spanish Phase 3: Spanish narration MP3s (7 of 12)
- es/audio/: creator-paloma.mp3, era-1-paloma.mp3, era-2-paloma.mp3 (2.9 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (7/14) Spanish Phase 3: Spanish narration MP3s (6 of 12)
- es/audio/: words-2-jorge.mp3, words-3-jorge.mp3, words-4-jorge.mp3 (42.3 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (6/14) Spanish Phase 3: Spanish narration MP3s (5 of 12)
- es/audio/: threads-jorge.mp3, welcome-jorge.mp3, words-1-jorge.mp3 (22.0 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (5/14) Spanish Phase 3: Spanish narration MP3s (4 of 12)
- es/audio/: era-9-jorge.mp3, lenses-jorge.mp3, reference-jorge.mp3 (7.2 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (4/14) Spanish Phase 3: Spanish narration MP3s (3 of 12)
- es/audio/: era-6-jorge.mp3, era-7-jorge.mp3, era-8-jorge.mp3 (5.3 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (3/14) Spanish Phase 3: Spanish narration MP3s (2 of 12)
- es/audio/: era-3-jorge.mp3, era-4-jorge.mp3, era-5-jorge.mp3 (5.1 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (2/14) Spanish Phase 3: Spanish narration MP3s (1 of 12)
- es/audio/: creator-jorge.mp3, era-1-jorge.mp3, era-2-jorge.mp3 (3.1 MB), copied from preview/es/audio/.

### 7:57 PM CST: LIVE RELEASE (1/14) Spanish Phase 3: build flag and smoke test for the live Spanish page
- **LIVE RELEASE.** John approved in chat ([t462u]: "Go ahead and push it").
- tools/build_preview.py: SPANISH_P3_LIVE = True, so the live build writes the Spanish Phase 3 narration (Listen buttons, Jorge / Paloma switcher, Spanish labels) and the 7 Era 1 Spanish text fixes to es/index.html.
- tools/i18n/es/p3/smoke_es_p3.py: --live runs the same checks on the live Spanish page (/es/ and es/audio/). Local: live /es/ 183/183, staging /preview/es/ 183/183.

### 6:59 PM CST: STAGING (15/15) Spanish Phase 3: rebuilt /preview/es/ with the slower narration
- preview/es/index.html rebuilt: the audio cache-buster (AU_VER) now matches the updated Spanish manifest, so returning visitors get the slower MP3s. Nothing else on the page changed.
- Local checks: all 36 MP3s decode with zero errors (largest 14.8 MB); Jorge 2.95 h (+8.9%), Paloma 2.80 h (+9.0%). Spanish Phase 3 smoke 183/183 ALL PASS. Live pages, English scripture and English audio unchanged.

### 6:59 PM CST: STAGING (14/15) Spanish Phase 3: updated Spanish narration manifest
- preview/es/audio/manifest.json: new segment times for the slower Jorge and Paloma narration.

### 6:59 PM CST: STAGING (13/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (12 of 12)
- words-2-paloma.mp3, words-3-paloma.mp3, words-4-paloma.mp3 (39.1 MB).

### 6:59 PM CST: STAGING (12/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (11 of 12)
- threads-paloma.mp3, welcome-paloma.mp3, words-1-paloma.mp3 (21.9 MB).

### 6:59 PM CST: STAGING (11/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (10 of 12)
- era-9-paloma.mp3, lenses-paloma.mp3, reference-paloma.mp3 (6.8 MB).

### 6:59 PM CST: STAGING (10/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (9 of 12)
- era-6-paloma.mp3, era-7-paloma.mp3, era-8-paloma.mp3 (5.0 MB).

### 6:59 PM CST: STAGING (9/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (8 of 12)
- era-3-paloma.mp3, era-4-paloma.mp3, era-5-paloma.mp3 (4.8 MB).

### 6:59 PM CST: STAGING (8/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (7 of 12)
- creator-paloma.mp3, era-1-paloma.mp3, era-2-paloma.mp3 (2.9 MB).

### 6:59 PM CST: STAGING (7/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (6 of 12)
- words-2-jorge.mp3, words-3-jorge.mp3, words-4-jorge.mp3 (42.3 MB).

### 6:59 PM CST: STAGING (6/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (5 of 12)
- threads-jorge.mp3, welcome-jorge.mp3, words-1-jorge.mp3 (22.0 MB).

### 6:59 PM CST: STAGING (5/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (4 of 12)
- era-9-jorge.mp3, lenses-jorge.mp3, reference-jorge.mp3 (7.2 MB).

### 6:59 PM CST: STAGING (4/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (3 of 12)
- era-6-jorge.mp3, era-7-jorge.mp3, era-8-jorge.mp3 (5.3 MB).

### 6:59 PM CST: STAGING (3/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (2 of 12)
- era-3-jorge.mp3, era-4-jorge.mp3, era-5-jorge.mp3 (5.1 MB).

### 6:59 PM CST: STAGING (2/15) Spanish Phase 3: regenerated Spanish narration MP3s, 8% slower (1 of 12)
- creator-jorge.mp3, era-1-jorge.mp3, era-2-jorge.mp3 (3.1 MB).

### 6:59 PM CST: STAGING (1/15) Spanish Phase 3: Spanish narration 8% slower (rate -13%)
- **STAGING.** John asked in chat ([t461u]): "slow the spanish audio down by 8% to start out equal to 1x speed on the player". Live /es/ is unchanged (SPANISH_P3_LIVE = False).
- tools/audio_build_es.py: Jorge (es-MX-JorgeNeural) and Paloma (es-US-PalomaNeural) now speak at rate -13% (0.95 x 0.92), baked into the MP3s so the player's 1x starts at that pace. Everything else is the clean first version: no pitch shift, no EQ, loudnorm only, 24 kHz mono, 64 kbps CBR MP3, 0.35 s gaps. The cached -5% segments were set aside so every segment was regenerated.

### 6:35 PM CST: STAGING (16/16) Spanish Phase 3: rebuilt /preview/es/ with Spanish narration
- preview/es/index.html rebuilt with Spanish Phase 3: Listen buttons with Jorge / Paloma narration, Era 1 word-card fixes. preview/index.html and the live pages (index.html, es/index.html, creator/index.html, es/creator/index.html) are unchanged.
- Local tests: Spanish Phase 3 smoke 183/183 ALL PASS; canon ALL PASS; funnel 353/353; seo_geo 77/77; site_search 38/38; ui 0 errors; creator_share 67/67. English scripture/*.json and English audio unchanged.

### 6:35 PM CST: STAGING (15/16) Spanish Phase 3: Spanish narration manifest
- preview/es/audio/manifest.json: segment times for Jorge (brian) and Paloma (emma).

### 6:35 PM CST: STAGING (14/16) Spanish Phase 3: Spanish narration MP3s (12 of 12)
- words-2-paloma.mp3, words-3-paloma.mp3, words-4-paloma.mp3 (35.0 MB).

### 6:35 PM CST: STAGING (13/16) Spanish Phase 3: Spanish narration MP3s (11 of 12)
- threads-paloma.mp3, welcome-paloma.mp3, words-1-paloma.mp3 (21.1 MB).

### 6:35 PM CST: STAGING (12/16) Spanish Phase 3: Spanish narration MP3s (10 of 12)
- era-9-paloma.mp3, lenses-paloma.mp3, reference-paloma.mp3 (6.2 MB).

### 6:35 PM CST: STAGING (11/16) Spanish Phase 3: Spanish narration MP3s (9 of 12)
- era-6-paloma.mp3, era-7-paloma.mp3, era-8-paloma.mp3 (4.6 MB).

### 6:35 PM CST: STAGING (10/16) Spanish Phase 3: Spanish narration MP3s (8 of 12)
- era-3-paloma.mp3, era-4-paloma.mp3, era-5-paloma.mp3 (4.4 MB).

### 6:35 PM CST: STAGING (9/16) Spanish Phase 3: Spanish narration MP3s (7 of 12)
- creator-paloma.mp3, era-1-paloma.mp3, era-2-paloma.mp3 (2.7 MB).

### 6:35 PM CST: STAGING (8/16) Spanish Phase 3: Spanish narration MP3s (6 of 12)
- words-2-jorge.mp3, words-3-jorge.mp3, words-4-jorge.mp3 (37.2 MB).

### 6:35 PM CST: STAGING (7/16) Spanish Phase 3: Spanish narration MP3s (5 of 12)
- threads-jorge.mp3, welcome-jorge.mp3, words-1-jorge.mp3 (21.8 MB).

### 6:35 PM CST: STAGING (6/16) Spanish Phase 3: Spanish narration MP3s (4 of 12)
- era-9-jorge.mp3, lenses-jorge.mp3, reference-jorge.mp3 (6.6 MB).

### 6:35 PM CST: STAGING (5/16) Spanish Phase 3: Spanish narration MP3s (3 of 12)
- era-6-jorge.mp3, era-7-jorge.mp3, era-8-jorge.mp3 (4.9 MB).

### 6:35 PM CST: STAGING (4/16) Spanish Phase 3: Spanish narration MP3s (2 of 12)
- era-3-jorge.mp3, era-4-jorge.mp3, era-5-jorge.mp3 (4.7 MB).

### 6:35 PM CST: STAGING (3/16) Spanish Phase 3: Spanish narration MP3s (1 of 12)
- creator-jorge.mp3, era-1-jorge.mp3, era-2-jorge.mp3 (2.8 MB).

### 6:35 PM CST: STAGING (2/16) Spanish Phase 3: Spanish Phase 3 smoke test
- tools/i18n/es/p3/smoke_es_p3.py: manifest and every Spanish MP3 (200, 206 range), each Listen pill (Start Here, era lesson, reading blocks, Tradition Perspectives, Key Word Studies, Red Threads, References & Tools, About the creator) plays its Jorge or Paloma MP3, voice switch mid-clip, Spanish labels, no English narration or BSB audio requested, 412 px and 1280 px, light and dark. Local run: 183/183 ALL PASS.

### 6:35 PM CST: STAGING (1/16) Spanish Phase 3: build flag, Spanish narration builder and page patch
- **STAGING.** John approved Phase 3 in chat ([pt457u] "Let's do it") and picked the Jorge and Paloma voices, clean first version ([pt459u], [pt460u]). Live /es/ is unchanged until SPANISH_P3_LIVE = True.
- tools/build_preview.py: SPANISH_P3_LIVE = False (staging only; a --live build leaves es/index.html unchanged). TTS_NO_SPANISH_P3=1 builds staging without it.
- tools/audio_build_es.py: speaks the Spanish page text (era lessons and the 57 reading-block guides, Start Here welcome, References & Tools intro, 109 Key Word Studies, 5 Red Threads, 9 Tradition Perspectives, About the creator) with two voices John picked: Jorge (edge-tts es-MX-JorgeNeural, "brian" slot) and Paloma (es-US-PalomaNeural, "emma" slot), clean first version (rate -5%, no EQ, no pitch shift), loudnorm only, 24 kHz mono 64 kbps CBR MP3, 0.35 s gaps. Hebrew/Greek script and Strong's numbers are not spoken; dates, references and numbered books are read naturally in Spanish.
- tools/spanish_p3.py: on the staging Spanish page the Listen pills, era lesson bar and mini player are shown with Spanish labels and aria labels, the voice switcher reads Jorge / Paloma, the page loads audio/manifest.json next to itself (AU_VER = hash of the Spanish manifest), the English BSB chapter audio stays hidden and is never loaded in the reader, and six Era 1 Key Word Study cards get their Spanish word (imagen, pacto, no tenía forma y estaba vacía, un viento, un espacio, descansó) and "Tohu and bohu" reads "Tohu y bohu".

### 5:36 PM CST: LIVE RELEASE (5/5) Spanish Phase 2: Spanish creator card images (2 of 2)
- The story-size card image and the link-preview image for /es/creator/, copied from tools/i18n/es/creator_live/.

### 5:36 PM CST: LIVE RELEASE (4/5) Spanish Phase 2: Spanish creator card images (1 of 2)
- QR codes for /es/creator/, copied from tools/i18n/es/creator_live/.

### 5:36 PM CST: LIVE RELEASE (3/5) Spanish Phase 2: Spanish creator card /es/creator/ and sitemap
- es/creator/: the Spanish digital contact card (same layout as /creator/, English · Español switcher, QR code that opens theologytimeline.com/es/creator/, no book line), indexable, with hreflang alternates to /creator/.
- sitemap.xml: adds https://theologytimeline.com/es/creator/.

### 5:36 PM CST: LIVE RELEASE (2/5) Spanish Phase 2 at theologytimeline.com/es/
- es/index.html: Go Deeper study guides, Key Word Studies, quizzes, Think It Through, Tradition Perspectives and References & Tools in Spanish (4,684 translated entries); the Catholic and Orthodox deuterocanonical books open in Spanish (BLL); the Spanish "Reportar un posible error" Google Form is linked.
- es/scripture/deuterocanon.json: BLL Tobit, Judit, Ester (griego), 1–4 Macabeos, Sabiduría, Eclesiástico, Baruc (with the Carta de Jeremías), Daniel (griego), 1 Esdras, Oración de Manasés, Salmo 151 (14 books, 197 chapters), copied from preview/es/scripture/.
- creator/index.html: adds the subtle English · Español switcher in the footer, linking to /es/creator/.
- Local tests: Spanish Phase 2 smoke on live /es/ and /es/creator/ 122/122 ALL PASS; staging smoke 122/122; canon ALL PASS; funnel 353/353; seo_geo 77/77; site_search 38/38; ui 0 errors; creator_share 67/67. English scripture/*.json unchanged.

### 5:36 PM CST: LIVE RELEASE (1/5) Spanish Phase 2: build flag and live Spanish build fixes
- **LIVE RELEASE.** John approved in chat ([pt455u]: "Food to go").
- tools/build_preview.py: SPANISH_P2_LIVE = True, so the live build writes the Spanish Phase 2 content to es/index.html, builds es/creator/, and adds the English · Español switcher to creator/index.html.
- tools/spanish_p2.py and tools/spanish.py: the extracted Phase 2 static catalog names the staging creator URL (theologytimeline.com/preview/creator/) in the Meet the Creator QR alt text; on a live build that entry now matches the live URL (theologytimeline.com/creator/), so the live build no longer stops. Staging output is unchanged.

### 5:08 PM CST: STAGING (12/12) Spanish Phase 2: rebuilt /preview/es/ and the English card switcher
- preview/es/index.html rebuilt with Phase 2; preview/creator/index.html gains the English · Español switcher. preview/index.html is unchanged.
- Tests (local staging): Spanish Phase 2 smoke 122/122 ALL PASS (412 px and 1280 px, light and dark; the prefilled Spanish form opens with era, section and item filled); canon ALL PASS; funnel 353/353; seo_geo 77/77; site_search 38/38; ui 0 errors; creator_share 67/67; reader 301/301; search 166/166; words 620/620; think_quiz 1384/1384; gd_all 1162/1162; audit_polish 49/50 (known welcome-brian duration); credits_privacy 25/26 (the Sync sign-in Credits link check fails on the unchanged English staging page; not related to this work).
- Files: `preview/es/creator/creator-card-es.png`, `preview/creator/index.html`, `preview/es/index.html`.

### 5:08 PM CST: STAGING (11/12) Spanish Phase 2: Spanish creator card images
- QR codes and the story-size card image for /preview/es/creator/.
- Files: `preview/es/creator/qr.png`, `preview/es/creator/qr.svg`, `preview/es/creator/tarjeta-de-john-qr-1080x1920.png`.

### 5:08 PM CST: STAGING (10/12) Spanish Phase 2: Spanish deuterocanon bundle and /preview/es/creator/ page
- preview/es/scripture/deuterocanon.json: BLL Tobit, Judit, Ester (griego), 1–4 Macabeos, Sabiduría, Eclesiástico, Baruc (with the Carta de Jeremías as chapter 6), Daniel (griego), 1 Esdras, Oración de Manasés, Salmo 151 (14 books, 197 chapters).
- preview/es/creator/: the Spanish creator card (staging, noindex).
- Files: `preview/es/scripture/deuterocanon.json`, `preview/es/creator/index.html`, `preview/es/creator/manifest.webmanifest`.

### 5:08 PM CST: STAGING (9/12) Spanish Phase 2: Spanish Phase 2 smoke test, static extractor, Study Guide AI Spanish rule
- smoke_es_p2.py: 412 px and 1280 px, light and dark, plus the prefilled Spanish Google Form.
- api/study-chat.js: Spanish replies never append (BSB)/(WEB)/(NLT)/(NRSVUE); BLL now covers the deuterocanon; NTV and DHH are cited by reference only. Not redeployed to Vercel.
- Files: `tools/i18n/es/p2/smoke_es_p2.py`, `tools/i18n/es/p2/static_extract.py`, `api/study-chat.js`.

### 5:08 PM CST: STAGING (8/12) Spanish Phase 2: Spanish creator card assets (2 of 2) and checks
- check_p2.py: catalog checks. audit_es.py: Playwright walk of every tab, seminar module, Go Deeper block and Tab 5 panel that lists English-looking text (16 left, all intentional: English book titles and copyright lines in Credits, one OCA source title, and a known 2-item count).
- Files: `tools/i18n/es/creator_live/tarjeta-de-john-qr-1080x1920.png`, `tools/i18n/es/p2/check_p2.py`, `tools/i18n/es/p2/audit_es.py`.

### 5:08 PM CST: STAGING (7/12) Spanish Phase 2: Spanish creator card assets for a later live release (1 of 2)
- Copies of the Spanish card image and QR codes (the QR opens theologytimeline.com/es/creator/) for the live release.
- Files: `tools/i18n/es/creator_live/creator-card-es.png`, `tools/i18n/es/creator_live/qr.png`, `tools/i18n/es/creator_live/qr.svg`.

### 5:08 PM CST: STAGING (6/12) Spanish Phase 2: Spanish Phase 2 form config, deuterocanon builder, creator card builder
- form_es.json: the Spanish Google Form (responder URL and entry ids for era, section, item, type, wrong, source, email) plus the Spanish era and section option labels. Change the form here.
- scripture_es_deutero.py: builds preview/es/scripture/deuterocanon.json from the eBible BLL USFM (cross-checked with HelloAO: 0 mismatches).
- creator_es.py: builds the Spanish creator card (English · Español switcher, CTA to theologytimeline.com/es/, no book line).
- Files: `tools/i18n/es/form_es.json`, `tools/i18n/es/scripture_es_deutero.py`, `tools/i18n/es/creator_es.py`.

### 5:08 PM CST: STAGING (5/12) Spanish Phase 2: Spanish Phase 2 runtime dictionary and rules
- Runtime wording for the staging Spanish page only (the live es.js output is unchanged): Listen labels, word counts, reader and search notes now that BLL covers the deuterocanon.
- Files: `tools/i18n/es/dict_p2.json`, `tools/i18n/es/es_p2_rules.js`, `tools/i18n/es/static_p2.json`.

### 5:08 PM CST: STAGING (4/12) Spanish Phase 2: Spanish Phase 2 catalogs (static text and tables)
- Spanish names for the Kings & Prophets and Weights & Measures tables, and the page's remaining static English blocks with hand corrections.
- Files: `tools/i18n/es/p2/ref_names.json`, `tools/i18n/es/p2/static_auto.json`, `tools/i18n/es/p2/static_fixes.json`.

### 5:08 PM CST: STAGING (3/12) Spanish Phase 2: Spanish Phase 2 catalogs (data)
- strings.json: 4,061 Spanish strings (warm Latin American Spanish, tú; Scripture quotes use ustedes, never vosotros). About 1,100 were translated by hand after the Groq daily limit; the rest were drafted and then checked (Hebrew/Greek kept, numbers, banned wording, English left over).
- fixes.json: hand-written UI labels. code_p2.json: exact replacements in render code (quiz feedback, word-study captions, legend, canon badges).
- Files: `tools/i18n/es/p2/strings.json`, `tools/i18n/es/p2/fixes.json`, `tools/i18n/es/p2/code_p2.json`.

### 5:08 PM CST: STAGING (2/12) Spanish Phase 2: Spanish Phase 2 translation tools
- tools/i18n/es/p2/: JS string-literal walker, the list of translatable data fields, and the draft translator (Groq; GROQ_API_KEY read from the environment only).
- Files: `tools/i18n/es/p2/jswalk.py`, `tools/i18n/es/p2/spec.py`, `tools/i18n/es/p2/translate_p2.py`.

### 5:08 PM CST: STAGING (1/12) Spanish Phase 2: Spanish Phase 2 build wiring (SPANISH_P2_LIVE = False)
- **STAGING only.** John approved Phase 2 in chat ([pt454u]: "yes, phase 2 with the form and card"). `SPANISH_P2_LIVE = False`: live `index.html`, `es/index.html` and `creator/index.html` are unchanged (a `--live` build in a scratch copy is byte-identical). `scripture/*.json` is untouched.
- tools/spanish_p2.py: translates Go Deeper, Key Word Studies (Hebrew/Greek script and transliterations kept), comprehension checks, Think It Through guides, Tradition Perspectives / seminar modules, glossary, maps, gospel harmony, letter order, and the Kings & Prophets and Weights, Measures & Money tables on /preview/es/; adds the 14 BLL deuterocanonical books to the Spanish reader (tagged Deuterocanónico, DHH links); the Spanish report form; the Spanish creator card. The build fails if any English string is not found.
- tools/spanish.py and tools/build_preview.py: call Phase 2 on the staging Spanish page only; write /preview/es/creator/.
- Files: `tools/spanish.py`, `tools/spanish_p2.py`, `tools/build_preview.py`.

### 2:47 PM CST: LIVE RELEASE (5/5) Spanish Phase 1: BLL bundles for /es/ (3 of 3)
- es/scripture/: Santa Biblia libre Latinoamericano (BLL, public domain) bundles for the live Spanish reader, copied unchanged from preview/es/scripture/. scripture/*.json is untouched.

### 2:47 PM CST: LIVE RELEASE (4/5) Spanish Phase 1: BLL bundles for /es/ (2 of 3)
- es/scripture/: Santa Biblia libre Latinoamericano (BLL, public domain) bundles for the live Spanish reader, copied unchanged from preview/es/scripture/. scripture/*.json is untouched.

### 2:47 PM CST: LIVE RELEASE (3/5) Spanish Phase 1: BLL bundles for /es/ (1 of 3)
- es/scripture/: Santa Biblia libre Latinoamericano (BLL, public domain) bundles for the live Spanish reader, copied unchanged from preview/es/scripture/. scripture/*.json is untouched.

### 2:47 PM CST: LIVE RELEASE (2/5) Spanish Phase 1: instant answers and sitemap
- study-ai/qa-bank-es.json: the 20 Spanish instant answers for the live /es/ page (same file as preview/study-ai/qa-bank-es.json).
- sitemap.xml: adds https://theologytimeline.com/es/ with hreflang alternates (en, es, x-default) on both language URLs.

### 2:47 PM CST: LIVE RELEASE (1/5) Spanish Phase 1 at theologytimeline.com/es/ (SPANISH_LIVE = True)
- **LIVE RELEASE.** John approved in chat ([pt452u]: "if the translation is as accurate as possible, then this looks good and you can push it"), after the proofreading pass above.
- index.html: hreflang en / es / x-default, English · Español switcher in the footer and in the Sync pop-up, and the dismissible first-visit Spanish banner for browsers set to Spanish (never redirects). The header is unchanged.
- es/index.html: html lang="es", indexable, canonical https://theologytimeline.com/es/, hreflang tags, Listen buttons hidden, BLL reader from es/scripture/ (deuterocanonical and extra-canonical books from ../scripture/), NTV links for the 66 books and DHH links for deuterocanonical books. scripture/*.json is untouched.
- Tests (local live build): canon ALL PASS, funnel 353/353, seo_geo 79/79, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration), Spanish smoke test 48/48 on /es/ and the English page (dark and light, 412 px and desktop, 0 JS errors, BLL chapter opens, NTV / DHH links, switcher, banner with es-MX, clean header).
- The Study Guide AI relay on Vercel has not been redeployed yet, so live Spanish AI answers do not get the Spanish rules in api/study-chat.js until it is.

### 2:47 PM CST: STAGING (3/3) Spanish: fix double-encoded Bible Gateway links, rebuilt /preview/es/
- tools/spanish.py: static Bible Gateway links on the Spanish page were double-encoded ("%3A" became "%253A"), so verse links such as Mateo 13:33 opened a Bible Gateway "No results" page. The query is now fully decoded before re-encoding; all 117 unique static NTV / DHH links were checked against Bible Gateway and return the passage. A live build skips staging_only blocks.
- preview/es/index.html rebuilt with the proofreading fixes. preview/index.html is unchanged.
- Tests on staging: canon ALL PASS, funnel 353/353, seo_geo 77/77, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration), Spanish smoke test 48/48 (dark and light, 412 px and desktop).

### 2:47 PM CST: STAGING (2/3) Spanish proofreading pass: instant answers, summary, runtime
- qa-bank-es.json: Lucas 22:20 and Marcos 1:15 no longer repeat the BLL narrative lead-in inside the quotation; "la administración regia de la creación"; "Hebreos 8:8-12 cita completo este pasaje de Jeremías"; theosis glossed as divinización; tag "retorno" added.
- summary.html: sync line mentions Google sign-in.
- es.js: a "Last backup: …" suffix on the storage notice is translated (Última copia de seguridad).

### 2:47 PM CST: STAGING (1/3) Spanish proofreading pass: catalogs
- **Spanish accuracy pass before the live release** (John [pt452u]: push it if the translation is as accurate as possible). Every Spanish string in the catalogs and the instant answers was read against the English.
- eras.json: "royal" now reads regio/regia (portadores regios de la imagen de Dios, dignidad regia, promesa regia, imagen regia) instead of the ambiguous "real"; "limita la riqueza del rey", "la mula del rey David"; Genesis 1–11 "subvierte" (not "contradice") the Enuma Elish; "tratados de alianza" for the covenant definition; Songs of Ascents line reworded; the 1 Enoch canon sentence restructured (the Ethiopian Orthodox Church does count it as Scripture).
- Quotations on the Spanish page now use the public-domain BLL wording instead of NTV-like wording (Jueces 21:25 "Cada uno hacía lo que bien le parecía"; Apocalipsis 21:3 "He aquí que la morada de Dios está con el pueblo").
- "Exile & Return" is now "Exilio y retorno" everywhere (era 5 title, Red Thread, Seminar labels). static.json: sign-in described as link, 6-digit code or Google; "Sociedades Bíblicas Unidas" (publisher of DHH) in the non-affiliation line; the IP hashing sentence no longer says "cifrada" (hashing is not encryption). The staging notice block is marked staging_only so a live build skips it.
- dict.json: 30 strings that were still English on the Spanish page: skip link, the Meet the creator card (John's note, Share, Facebook, book line marked "en inglés"), the Era 7 letter-order Reflection questions, the progress-storage notices (including the embedded-frame and blocked-storage warnings), and the Sefaria and public-domain-documents credits.

### 2:07 PM CST: STAGING (10/10) Spanish Phase 1: English staging gets the switcher and banner
- preview/index.html: footer English · Español switcher, Sync pop-up language row and the first-visit Spanish banner. The header has no language control.

### 2:07 PM CST: STAGING (9/10) Spanish Phase 1: staging page at /preview/es/
- tools/build_preview.py: SPANISH_LIVE = False. The staging build writes preview/es/index.html (html lang="es", noindex, hreflang en / es / x-default for live) and adds the switcher and banner to preview/index.html; a --live build is unchanged.
- preview/study-ai/qa-bank-es.json: the 20 instant answers in Spanish, quoting the BLL (quotes taken from the bundles).
- Tests on staging: canon all pass, funnel 353/353, seo_geo 77/77, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian length check). Spanish smoke test 40/40 (dark and light, 412 px and desktop).

### 2:07 PM CST: STAGING (8/10) Spanish Phase 1: BLL bundles (3 of 3)
- preview/es/scripture/: BLL bundles built by tools/i18n/es/scripture_es.py.

### 2:07 PM CST: STAGING (7/10) Spanish Phase 1: BLL bundles (2 of 3)
- preview/es/scripture/: BLL bundles built by tools/i18n/es/scripture_es.py.

### 2:07 PM CST: STAGING (6/10) Spanish Phase 1: BLL bundles (1 of 3)
- preview/es/scripture/: BLL bundles built by tools/i18n/es/scripture_es.py.

### 2:07 PM CST: STAGING (5/10) Spanish Phase 1: run-time dictionary, seo_geo flag, relay lang support
- dict.json: run-time interface strings for the Spanish page.
- tools/seo_geo_test.py knows SPANISH_LIVE (TTS_NO_SPANISH) so the staging-vs-live comparison still holds.
- api/study-chat.js: a request with lang: es gets the version 2 rules plus a Spanish instruction (answer in Spanish, Spanish book names, quote only the public-domain BLL, NTV / DHH by reference only, Spanish off-topic sentence). Requests without lang are unchanged. The relay on Vercel needs a deploy before live Spanish answers use this.

### 2:07 PM CST: STAGING (4/10) Spanish Phase 1: translation catalogs
- static.json: 177 page blocks (title, tabs, Start Here, Welcome, canon explainer, primer, pacing, Timeline header, Themes intro, Study Guide AI panel, How to Use, Credits & Privacy, footer).
- eras.json: 312 Timeline and Themes strings (era titles, overviews, backdrops, method notes, turning points, ruling powers, reading block titles and notes, Red Threads). Reader queries stay English so the reader still parses them.
- ui.json: script changes for the Spanish page: Study Guide AI requests send lang: es, launcher and seminar prompts ask for Spanish answers citing NTV / DHH, and the reader translation line names the BLL.

### 2:07 PM CST: STAGING (3/10) Spanish Phase 1: audio hidden, noscript summary, Phase 2 notes
- es.css hides Listen buttons and chapter audio on the Spanish page (English-only audio).
- summary.html: Spanish no-JavaScript summary. phase2.json: short Spanish notes where sections stay in English for now (Seminar Tutor era content, Go Deeper, References & Tools).

### 2:07 PM CST: STAGING (2/10) Spanish Phase 1: language switcher, first-visit banner, Spanish runtime
- lang.js: English · Español switcher in the footer (next to Credits & Privacy) and inside the Sync pop-up; the header is unchanged. The choice is saved on this device only (localStorage), with no Supabase change.
- First-visit banner on English staging when the browser language is Spanish: "¿Prefieres leer en español?" with Ver en español and No, gracias. It never redirects, and a dismissal is remembered.
- es.js (Spanish page only): translates interface text that the page builds at run time (Sync pop-up, reader, Scripture Search, timeline labels) from dict.json, with English book names in references switched to Spanish.

### 2:07 PM CST: STAGING (1/10) Spanish Phase 1: page generator and BLL bundle builder
- **Spanish Phase 1 (staging only, SPANISH_LIVE = False).** John approved the four scoping recommendations at 1:17 PM CST ([pt446u]). The live index.html is unchanged (a --live build is byte-identical), scripture/*.json is untouched.
- tools/spanish.py builds /preview/es/index.html from the finished English staging page using catalogs in tools/i18n/es/. Every English string in a catalog must still be found in the page, so an English edit without a Spanish update stops the build instead of leaving a stale translation.
- tools/i18n/es/scripture_es.py builds the Santa Biblia libre Latinoamericano (BLL, public domain, eBible.org spabll) into preview/es/scripture/ in the same bundle format as scripture/: 66 books, 1,189 chapters, 31,103 verses, cross-checked against the HelloAO copy (0 mismatches). It never writes scripture/ or preview/scripture/.
- books.json: Spanish book names and abbreviations for the reader and Scripture Search, and the Spanish Bible Gateway names (NTV for the 66 books, DHH for deuterocanonical books).

### 12:50 PM CST: LIVE RELEASE: "Continue with Google", the emailed 6-digit code, and the reviewed Sync pop-up wording (SYNC_GOOGLE_LIVE = True, SYNC_CODE_LIVE = True, SYNC_COPY_LIVE = True)
- **LIVE RELEASE.** John said "cool, push it" at 12:40 PM CST ([pt441u]). All three flags are now True in `tools/build_preview.py`, so the live `index.html` includes the sign-in additions and wording reviewed on staging (a6f681d, 40a7fa3).
- **Continue with Google:** a "Continue with Google" button above the email form, with the line "Google signs you in with your Google account’s email." It appears only when the project's public auth settings report the Google provider as enabled.
- **Emailed code:** after a sign-in link is sent, the dialog shows "Or enter the 6-digit code from the email" with a code field and a Sign in button, so a reader who opens the email on another device can sign in on this one.
- **Wording:** the check-your-email message names the email subjects, says the email has a sign-in link and a 6-digit code, says to open the link on this device or type the code here, and suggests checking spam. The intro, signed-in panel and change-email text explain that progress is tied to the email.
- Staging was rebuilt; `preview/index.html` was already identical in content for these features.
- **Tests (local live build):** canon ALL PASS, funnel 353/353, seo_geo 79/79, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration). Staging: canon ALL PASS, funnel 353/353, seo_geo 77/77, site_search 38/38, ui no errors, audit_polish 49/50.

### 12:36 PM CST: STAGING CHANGELOG: staging build with the reviewed Sync pop-up wording
- **STAGING** (`/preview/`): commit 40a7fa3 rebuilt `preview/index.html` with the staging-only wording from 40a7fa3. Live is unchanged.

### 12:35 PM CST: STAGING: Sync pop-up wording reviewed against the real sign-in process (SYNC_COPY_LIVE = False)
- **STAGING** (`/preview/` only), asked by John at 12:20 PM CST ([pt439u]: "review the verbiage within the pop up windows to ensure the instructions match the process"). New `tools/sync_copy.py`, applied at build time behind a new flag `SYNC_COPY_LIVE = False`, so a `--live` build leaves `index.html` byte-identical to the live file. Wording that mentions the emailed code is applied only when the code field is in the build (`SYNC_CODE`), and the Google line only when the Google button is built in (`SYNC_GOOGLE`).
- **Signed-out form:** the intro and the automatic prompt now say "Sign in with your email" instead of "1-click email link", and add "Your progress is tied to your email, so use the same email, or the same Google account, on every device." A short line under "Continue with Google" reads "Google signs you in with your Google account’s email."
- **Check your email:** names the two possible subjects ("Your sign-in link", or "Confirm your email address" if the address is new), says the email has a sign-in link and a 6-digit code, says to open the link on this device or type the code here if the email is opened somewhere else (like a phone), and suggests checking the spam folder. The code hint, and the wrong, expired, too-short and too-many-tries code messages, now point to the newest email. The expired-link message and the Google start error were updated to match. Send failures caused by rate limits now say a sign-in email was sent recently.
- **Signed-in panel:** adds the same-email sentence. **Change email:** says the email changes only after it is confirmed, and that progress moves to the new email; the sent state adds a spam-folder reminder and keeps the note about a second confirmation email at the current address.
- `tools/seo_geo_test.py` knows about the new staging-only flag.
- **Tests (local staging):** canon ALL PASS, funnel 353/353, seo_geo 77/77, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration).

### 12:13 PM CST: STAGING CHANGELOG: staging build with "Continue with Google" and the emailed code
- **STAGING** (`/preview/`): commit 529d5ed rebuilt `preview/index.html` with the staging-only sign-in additions from a6f681d. Live is unchanged.

### 12:13 PM CST: STAGING: "Continue with Google" and an emailed 6-digit code in the Sync sign-in dialog (SYNC_GOOGLE_LIVE = False, SYNC_CODE_LIVE = False)
- **STAGING** (`/preview/` only), approved by John at 12:03 PM CST ([pt438u]). New `tools/sync_signin2.py`, applied at build time behind two new flags, both False, so a `--live` build leaves `index.html` byte-identical to the live file.
- **Continue with Google:** a "Continue with Google" button above the email form in the signed-out Sync dialog. It calls `signInWithOAuth({ provider: 'google' })` with `redirectTo` set to the page it started from (`/` or `/preview/`). The button only appears when the project's public auth settings report the Google provider as enabled. Google is not enabled yet, so the button stays hidden on staging for now.
- **Emailed code:** after a sign-in link is sent, the dialog shows "Or enter the 6-digit code from the email" with a numeric code field and a Sign in button. It verifies with `verifyOtp({ email, token, type: 'email' })`, and on success the signed-in status panel opens. The magic link keeps working. The code only works once the Supabase email templates include `{{ .Token }}`.
- Dark mode: the Google button and code box use the warm dark surfaces, and the dialog keeps its amber outline.
- `tools/seo_geo_test.py` knows about the two new staging-only flags.
- **Tests (local staging):** canon ALL PASS, funnel 353/353, seo_geo 77/77, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration).

### 11:48 AM CST: LIVE RELEASE: Sync status panel for signed-in readers, dark-mode outline on the Sync dialog, and the dark-mode reader chip contrast fix (SYNC_STATUS_PANEL_LIVE = True, DARK_CHIP_CONTRAST_LIVE = True)
- **LIVE RELEASE.** John said "go ahead and publish and I will check it live" (11:42 AM CST) and noted it can be rolled back if there are issues. Both flags are now True in `tools/build_preview.py`, so the live `index.html` includes the two changes reviewed on staging (18ae7d9 / 81caca0).
- **Sync status panel:** signed-in readers get "Your progress is synced" with the masked email, last-synced time, Sync now, Change email, Sign out on this device and Credits & Privacy. Signed-out visitors keep the sign-up form. In dark mode the Sync dialog has a thin warm amber outline and a soft shadow.
- **Reader chip contrast:** in dark mode the current passage chip in the reader's chapter row (for example "2 Samuel 19–24") gets its orange fill back with dark text (about 7.6:1).
- No sign-in debugging changes are included.
- **Tests:** live build: canon ALL PASS, funnel 353/353, seo_geo 79/79, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration). Staging: funnel 353/353, seo_geo 77/77.

### 10:52 AM CST: STAGING CHANGELOG: staging build with the Sync status panel and the reader chip contrast fix published
- **STAGING** (`/preview/`): commit 81caca0 rebuilt `preview/index.html` with both staging-only changes from 18ae7d9 and updated `tools/seo_geo_test.py` for the two new flags. Live is unchanged.
- **Tests (local staging):** canon ALL PASS, funnel 353/353, seo_geo 77/77, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration).

### 10:51 AM CST: STAGING: Sync status panel for signed-in readers, dark-mode outline on the Sync dialog, and the dark-mode reader chip contrast fix (SYNC_STATUS_PANEL_LIVE = False, DARK_CHIP_CONTRAST_LIVE = False)
- **STAGING** (`/preview/` only). Both flags are False, so a `--live` build leaves `index.html` byte-identical to the live file.
- **Sync status panel** (John: clicking Sync while already synced showed the sign-up form), `tools/sync_status_panel.py`, applied at build time. Signed in, the Sync dialog is now a status panel: heading "Your progress is synced", the email partly masked (j•••@gmail.com), the last-synced time (saved in `cts-sync-meta-v1` after each successful sync, so it survives a reload), **Sync now**, **Change email**, the existing updates checkbox, a quiet **Sign out on this device** link, and the **Credits & Privacy** link. Signed-out visitors keep the existing sign-up form and wording.
- **Change email** uses Supabase Auth's email-change flow (`updateUser({ email })`). The change takes effect only after the confirmation link is clicked; until then the current email keeps working, and progress stays on the same account. Afterwards the panel shows "Check your new inbox".
- **Dark mode:** the Sync dialog gets a thin warm amber outline (about 35% opacity) and a soft shadow. Light mode is unchanged.
- **Reader chip contrast in dark mode**, `tools/dark_chip_contrast.py`: the current passage chip in the reader's chapter row (for example "2 Samuel 19–24") had dark text `#1c1917` on the dark chip background `#201d1b` (about 1.04:1). It gets its orange fill back with dark text, as in light mode (about 7.6:1). The other chips, "Hide player", Previous and Next already met AA.
- `tools/seo_geo_test.py` knows about both new staging-only flags.

### 8:20 AM CST: LIVE RELEASE: automatic dark theme when the device prefers dark (DARK_THEME_LIVE = True)
- **LIVE RELEASE**, approved by John at 8:14 AM CST ("This is good. Push it", [pt426u]). `DARK_THEME_LIVE = True` in `tools/build_preview.py`; the live build (`index.html` and `creator/index.html`) now includes the dark theme that was reviewed on staging.
- The dark theme follows the device setting (`prefers-color-scheme: dark`) with `<meta name="color-scheme" content="light dark">`. There is no toggle, and the header stays clean. It includes the 2026-12-16 fixes after John's Android review: the header reading pill outline restored, the warm dark header and tab bar, the warm canon picker, and the amber, copper and rose replacements for the indigo, purple and fuchsia accents.
- Light mode is unchanged. Staging `/preview/` matches live apart from the staging notice, title and staging links.
- **Tests (local live build):** canon ALL PASS, funnel 353/353, seo_geo 79/79, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration). Drive not touched by this commit.

### 7:19 AM CST: STAGING: dark theme fixes after John's Android review (header pill, header bar, canon picker, purple accents)
- **STAGING** (`/preview/` only), John [pt425u]. Changes are in `tools/dark_theme.py`; `DARK_THEME_LIVE` stays False, so a `--live` build leaves `index.html`, `creator/index.html` and `llms-full.txt` byte-identical to f36a575.
- **Borders restored:** the generated dark CSS turned Tailwind's preflight reset `border: 0 solid <colour>` into an `!important` shorthand, which set every border width to 0 in dark mode. That removed the outline of the header reading pill, the active-tab underline, tags and card borders. The reset now changes only the border colour.
- **Header reading pill:** "Reading: Era N ..." and "Start: Era 1 ..." are the same outlined pill as in light mode again (1 px orange border, rounded), with a faint amber fill so it reads as a button.
- **Header and sticky tab bar:** warm dark `#1c1917` instead of the flat mid-gray `#4A4A4A`, with a subtle bottom border. Tab labels stay light, and the active tab keeps its orange underline. The creator page header gets the same surface, and its "Meet the creator" kicker becomes amber. The gray translation badges in the reader and search (`.rdr-badge-tr`, `.scr-tr`) become warm dark gray.
- **Canon picker:** warm dark panel with an amber left accent; the "Your canon" label, the select text and the "About canon settings" link are amber, and the select arrow is amber.
- **Purple accents:** indigo (Lens Comparator eyebrow, "Primary Emphasis" box, tradition badges) becomes warm amber. The selected tradition chip is filled amber with dark text, so it is clearly selected. Purple (400-Yr Bridge card, "Intertestamental Context" tag, bridge pills) becomes warm copper. Fuchsia (extra-canonical / deuterocanonical tags and notes) becomes a softer warm rose, still distinct from the bridge.
- **Checks:** light mode pixel-identical to the previous staging build (the views John shot at 390 and 1280, plus full-page tabs, reader and creator). Dark-mode contrast scans found no text below WCAG AA. canon ALL PASS, funnel 353/353, seo_geo 77/77 on staging and 79/79 on live, site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration). Not released live; Drive not touched.

## 2026-12-15

### 12:22 AM CST: STAGING: staging build with the automatic dark theme (preview/index.html, preview/creator/index.html)
- **STAGING** (`/preview/` only): rebuilt with `tools/build_preview.py`. `preview/index.html` and `preview/creator/index.html` now carry the `color-scheme` and light/dark `theme-color` metas and the `<style id="ttsDarkTheme">` block. Light mode is unchanged.
- **Checks:** light mode pixel-identical to the build before the change (16 screenshots: six tabs, reader, creator at 390 and 1280). Contrast scan in dark mode found no text below WCAG AA. canon ALL PASS, funnel 353/353, seo_geo 77/77 on staging and 79/79 on live (staging runs two fewer checks), site_search 38/38, ui no errors, audit_polish 49/50 (known welcome-brian duration). A `--live` build leaves `index.html` and `creator/index.html` byte-identical to f36a575. Not released live; Drive not touched.

### 12:21 AM CST: STAGING: automatic dark theme when the device prefers dark (DARK_THEME_LIVE = False)
- **STAGING** (`/preview/` only), John approved [pt424u] ("Ok, go ahead but im going to bed so I'll review it tomorrow morning"). New flag `DARK_THEME_LIVE = False` in `tools/build_preview.py`; the logic is in the new `tools/dark_theme.py` (applied at build time, like `canon_explainer.py`). `TTS_NO_DARK_THEME=1` builds staging without it. A `--live` build leaves `index.html` and `creator/index.html` byte-identical.
- **Automatic, no toggle:** every rule is inside `@media (prefers-color-scheme: dark)`, so the theme follows the phone / OS / Chrome setting. `<meta name="color-scheme" content="light dark">` and CSS `color-scheme: light dark` tell Chrome (including Chrome on Android) that the site has its own dark theme, so Auto Dark Mode no longer recolours it. No header control; the header stays clean.
- **Theme colour:** `theme-color` metas for light (`#4A4A4A`) and dark (`#161311`) on the main page and on `/preview/creator/`.
- **Coverage:** all six tabs, the era lessons and audio player, the in-site reader, quizzes, Seminar Tutor and Study Guide AI, the canon picker and its drawer, the Listen pill, badges and canon tags, progress UI, search, glossary, references tables, maps links, dialogs, and the creator page. Light-background photos are softened with `brightness(0.88)` (not inverted); QR codes keep a white background so they stay scannable. Orange accent buttons keep dark labels.
- **Tests:** `tools/seo_geo_test.py` treats the staging-only dark theme like the other staging-only flags when it compares staging with live. `scripture/*.json` untouched.

### 3:00 PM CST: LIVE RELEASE: Start Here canon explainer, the 3 Enoch sentence, and the "display choice" sentence removed (CANON_EXPLAINER_LIVE = True)
- **Live**, John approved [pt415u] ("push it", 2:54 PM CST). `CANON_EXPLAINER_LIVE` is set to True in `tools/build_preview.py`; the live build now has the three changes that were on staging.
- **Canon explainer** (John [pt411u]): in the Start Here hero, before the canon picker: "**What's a canon?** It's the list of books a church tradition accepts as Scripture. Protestant Bibles have 66 books, while Catholic, Eastern Orthodox and Ethiopian Orthodox Bibles include additional books. Your choice sets which of these readings appear in your plan, and you can change it anytime without losing your progress."
- **"About canon settings"** (John [pt413u], [pt414u]): "3 Enoch has an overview card there, but its text isn’t built in." follows the 2 Enoch / 3 Enoch sentence, and "The setting is a display choice and makes no judgment about any tradition." is removed. Both copies in `index.html` (the drawer and the no-JS summary) and `llms-full.txt` have these changes.
- **Start Here order unchanged:** welcome heading, Listen pill, intro text, hero title and lede, explainer, canon picker, cue, Begin button, Sync link (checked at 360, 390 and 1280).
- **Staging** rebuilt: `preview/index.html` and `preview/llms-full.txt` unchanged.
- **Tests (local live build):** canon_test ALL PASS, funnel_test 353/353, seo_geo_test 79/79, ui_test no errors, site_search_test 38/38, audit_polish_test 49/50 (known welcome-brian duration).
- **Files:** `tools/build_preview.py`, rebuilt `index.html` and `llms-full.txt`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:48 PM CST: STAGING: "About canon settings": the "display choice" sentence removed (CANON_EXPLAINER_LIVE = False)
- **Staging only**; the live `index.html` and `llms-full.txt` are unchanged (a `--live` rebuild is byte-identical). John [pt414u]: "Drop this sentence, "The setting is a display choice and makes no judgment about any tradition.""
- **Change:** that sentence, which closed the "About canon settings" paragraph, is removed together with the space before it, so the paragraph now ends cleanly with "...3 Enoch has an overview card there, but its text isn’t built in." Done at build time in `tools/canon_explainer.py` behind `CANON_EXPLAINER_LIVE = False` (same way as the 3 Enoch sentence; `tools/canon_ui.js` not edited), in both copies in `preview/index.html` (the picker's note that becomes the drawer, and the no-JS summary) and in `preview/llms-full.txt`.
- **`tools/seo_geo.py`:** its pattern for the About paragraph was anchored on the removed sentence, which made `seo_geo_test.py` stop with an error on staging. It now also accepts the new closing sentence "…isn’t built in." The build output is unchanged.
- **Other places:** no other copy or close variant on the staging site. `docs/CANON_FILTER.md` (internal doc) still describes the old note.
- **Tests (local staging):** canon_test ALL PASS, funnel_test 353/353, seo_geo_test 77/77, ui_test no errors, site_search_test 38/38.
- **Files:** `tools/canon_explainer.py`, `tools/seo_geo.py`, rebuilt `preview/index.html` and `preview/llms-full.txt`, `CHANGELOG.md`. No Google Drive change.
- `scripture/*.json` untouched.

### 1:52 PM CST: STAGING: "About canon settings": new sentence on 3 Enoch's overview card (CANON_EXPLAINER_LIVE = False)
- **Staging only**; the live `index.html` and `llms-full.txt` are unchanged (a `--live` rebuild is byte-identical). John approved [pt413u] ("yes, lets make that verbiage change").
- **Change:** in the "About canon settings" text, the sentence "2 Enoch and 3 Enoch are not in any church’s canon, so they appear only under Show everything." stays, and this sentence follows it: "3 Enoch has an overview card there, but its text isn’t built in." Curly apostrophes match the surrounding text.
- **Where:** the text comes from `tools/canon_ui.js` (the picker's note, moved into the "About canon settings" drawer at runtime) and is copied into the no-JS summary and `llms-full.txt`. Because that source is shared with live, the change is made at build time in `tools/canon_explainer.py` behind `CANON_EXPLAINER_LIVE = False`, on every copy in `preview/index.html` and in `preview/llms-full.txt`.
- **Tests (local staging):** canon_test ALL PASS, funnel_test 353/353, seo_geo_test 77/77, ui_test no errors, site_search_test 38/38. No test checks this exact text, so no test changed.
- **Files:** `tools/canon_explainer.py`, `tools/build_preview.py`, rebuilt `preview/index.html` and `preview/llms-full.txt`, `CHANGELOG.md`. No Google Drive change.
- `scripture/*.json` untouched.

### 1:17 PM CST: STAGING: Start Here hero: short "What's a canon?" explainer before the canon picker (CANON_EXPLAINER_LIVE = False)
- **Staging only**; the live `index.html` is unchanged (a `--live` rebuild is byte-identical). John [pt411u]: "Under the, Read the Bible in the order it happened title, I see a gap. There needs to be a quick explain on what the canon is and why its important before the vistor selects it."
- **The gap:** between the hero lede and the canon picker there is only the picker's own top margin (`mt-4`: 16 px on desktop, 9.6 px on phones). No hidden element or empty block sits there.
- **New (tools/canon_explainer.py, hooked in `tools/build_preview.py` behind `CANON_EXPLAINER_LIVE = False`; `TTS_NO_CANON_EXPLAINER=1` builds staging without it):** a paragraph `#canonExplainer` before the picker: "**What's a canon?** It's the list of books a church tradition accepts as Scripture. Protestant Bibles have 66 books, while Catholic, Eastern Orthodox and Ethiopian Orthodox Bibles include additional books. Your choice sets which of these readings appear in your plan, and you can change it anytime without losing your progress." It follows the picker's options and the "About canon settings" text (progress kept when switching). Same type size and colour as the hero lede (0.85rem, #44403c), the lead question in bold. Order unchanged: welcome heading, Listen pill, intro text, hero title and lede, explainer, canon picker, cue, Begin button, Sync link.
- **`tools/seo_geo_test.py`:** its local live-vs-staging comparison builds staging without the explainer while `CANON_EXPLAINER_LIVE` is False.
- **Tests (local staging):** funnel_test 353/353, canon_test ALL PASS, ui_test no errors, seo_geo_test 77/77, site_search_test 38/38, audit_polish_test 49/50 (known welcome-brian duration).
- **Files / commits:** `tools/canon_explainer.py`, `tools/build_preview.py`, rebuilt `preview/index.html`, `CHANGELOG.md`; `tools/seo_geo_test.py`, `CHANGELOG.md`. No Google Drive change.
- `scripture/*.json` untouched.

### 1:17 PM CST: STAGING: Start Here hero: short "What's a canon?" explainer before the canon picker (CANON_EXPLAINER_LIVE = False)
- **Staging only**; the live `index.html` is unchanged (a `--live` rebuild is byte-identical). John [pt411u]: "Under the, Read the Bible in the order it happened title, I see a gap. There needs to be a quick explain on what the canon is and why its important before the vistor selects it."
- **The gap:** between the hero lede and the canon picker there is only the picker's own top margin (`mt-4`: 16 px on desktop, 9.6 px on phones). No hidden element or empty block sits there.
- **New (tools/canon_explainer.py, hooked in `tools/build_preview.py` behind `CANON_EXPLAINER_LIVE = False`; `TTS_NO_CANON_EXPLAINER=1` builds staging without it):** a paragraph `#canonExplainer` before the picker: "**What's a canon?** It's the list of books a church tradition accepts as Scripture. Protestant Bibles have 66 books, while Catholic, Eastern Orthodox and Ethiopian Orthodox Bibles include additional books. Your choice sets which of these readings appear in your plan, and you can change it anytime without losing your progress." It follows the picker's options and the "About canon settings" text (progress kept when switching). Same type size and colour as the hero lede (0.85rem, #44403c), the lead question in bold. Order unchanged: welcome heading, Listen pill, intro text, hero title and lede, explainer, canon picker, cue, Begin button, Sync link.
- **`tools/seo_geo_test.py`:** its local live-vs-staging comparison builds staging without the explainer while `CANON_EXPLAINER_LIVE` is False.
- **Tests (local staging):** funnel_test 353/353, canon_test ALL PASS, ui_test no errors, seo_geo_test 77/77, site_search_test 38/38, audit_polish_test 49/50 (known welcome-brian duration).
- **Files / commits:** `tools/canon_explainer.py`, `tools/build_preview.py`, rebuilt `preview/index.html`, `CHANGELOG.md`; `tools/seo_geo_test.py`, `CHANGELOG.md`. No Google Drive change.
- `scripture/*.json` untouched.

### 12:41 PM CST: STAGING: Start Here first-screen button change backed out; Start Here matches live again
- **Staging only**; the live `index.html` is unchanged (a `--live` rebuild is byte-identical). John asked to keep Start Here as it is on the live site now [pt410u] ("As it is now basically").
- **Backed out:** the Start Here first-screen button change (tools/start_cta.py, `START_FIRST_CTA_LIVE`) is removed from staging entirely: the hookup and the flag are gone from `tools/build_preview.py`, `tools/start_cta.py` is deleted, and the `START_FIRST_CTA_LIVE` handling added to `tools/seo_geo_test.py` is removed (its `/preview/creator/` vs `/creator/` fix stays). Rebuilt `preview/index.html` is identical to the staging page before that change.
- **Order on staging = live, at 360, 390 and 1280:** "Welcome to Theology Timeline Studio" heading, Listen pill, intro text, then the hero card ("Start Here · For First-Time Readers", "Read the Bible in the order it happened", one-sentence intro), the canon picker, the cue "Choose your canon, then begin.", the "Begin with Era 1 →" button and the Sync link.
- **`tools/funnel_test.py`:** the welcome-card selectors added for the backed-out change are reverted. The "primary CTA reachable on the first screen" check is replaced by a check of John's order: welcome heading, Listen pill, intro text, canon picker, then the Begin button (cue above it, Sync link below), in document order and by position, with nothing from the backed-out change left in the welcome card.
- **Tests:** local staging: funnel_test 353/353, canon_test ALL PASS, seo_geo_test 77/77, ui_test no errors, audit_polish_test 49/50 (known welcome-brian duration). Live: funnel_test 353/353, canon_test ALL PASS, seo_geo_test 73/73, ui_test no errors, audit_polish_test 49/50 (same known check).
- **Files / commits:** `tools/build_preview.py`, rebuilt `preview/index.html`, deleted `tools/start_cta.py`, `CHANGELOG.md`; `tools/funnel_test.py`, `tools/seo_geo_test.py`, `CHANGELOG.md`. No Google Drive change.
- `scripture/*.json` untouched.

### 11:52 AM CST: STAGING: Start Here first-screen button: canon picker moved up with it, so the picker still comes before the button (START_FIRST_CTA_LIVE = False)
- **Staging only**; the live `index.html` is unchanged (a `--live` rebuild is byte-identical).
- **Change:** the canon picker ("Your canon") now moves into the welcome card together with the `.canon-begin` block, placed right under the welcome heading and its Listen button and above the cue, the "Begin with Era 1 →" button and the Sync link. The order stays "Your canon", then "Choose your canon, then begin.", then the button, all in normal document flow. The hero keeps its look-alike Begin button copy.
- **Result (local staging):** button bottom about 603 px at 1280x900, 694 px at 390x844 and 736 px at 360x800; the Sync link is on the first screen too.
- **Tests:** `tools/canon_test.py` is back to its original "Start Here order" check (picker, then cue, then button), which passes again. `tools/funnel_test.py` checks the canon picker where it now is (in the welcome card) when the feature is on the page, and in the hero otherwise. funnel_test 353/353, canon_test ALL PASS, seo_geo_test 77/77.
- **Files / commits:** `tools/start_cta.py`, rebuilt `preview/index.html`, `CHANGELOG.md`; `tools/funnel_test.py`, `tools/canon_test.py`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 11:26 AM CST: reader_test and audio_test run to completion again (test fixes only)
- **Why they stopped:** both were written before chapter swipe and the reader space-savers went live (2026-12-13). They did not hang; they stopped with a Playwright timeout. `reader_test.py` waited for the first `.rdr-panel .rdr-ch` to be *visible*, but with chapter swipe a reopened block resumes on a later chapter, so the first chapter is hidden (`csw-hidden`). `audio_test.py` clicked the chapter-audio Play button, which is now collapsed behind the reader's "Listen" pill.
- **`tools/reader_test.py`:** waits for the chapter to be attached instead of visible. Stale expectations updated to the live behaviour: the muted "Or read on ..." links are `#57534e` since the 2026-12-12 a11y contrast fix; a chapter pill *shows* that chapter (one chapter per screen) instead of scrolling to it; the progress section now follows chapter swipe (the bar counts chapters checked with "Complete & Next", scrolling never checks or completes, the block is Done with "Complete final chapter").
- **`tools/audio_test.py`:** opens the reader's Listen pill before using the chapter-audio Play button or narrator menu. The welcome check expected the mini-player title "Welcome to the studio"; it is now "Welcome to Theology Timeline Studio" (the welcome heading since 2026-12-14).
- **Results:** reader_test 301/301, audio_test 223/223.
- **`tools/creator_share_test.py`:** `opencv-python-headless` installed on the box; 67/67 on staging and live, no changes needed.
- **Files / commits:** `tools/reader_test.py`, `tools/audio_test.py`, `CHANGELOG.md`.

### 11:26 AM CST: STAGING: tests follow the Start Here first-screen button and fix the SEO staging/live comparison
- **`tools/funnel_test.py`:** the Start Here CTA checks (label, Sync link, first-screen position, opening Tab 1, returning-reader label) looked for `#fnHero .canon-begin`. With the first-screen change on the page (`START_FIRST_CTA_LIVE`, staging), the real `.canon-begin` block now sits in the welcome card (`#startWelcome > .canon-begin.sc-top-cta`), so the checks use it there and keep the old selector when the feature is absent (live). The thresholds are unchanged.
- **`tools/canon_test.py`:** the "Start Here order" check expected the cue after the canon picker; with the first-screen change the cue and button are in the welcome card above the picker, so the check expects that order only when the feature is on the page.
- **`tools/seo_geo_test.py`:** the one failure (local run) was "live and staging pages differ only by the title prefix, noindex tag and staging banner". The only differences were the shareable creator card's links to its own page: `/preview/creator/` on staging and `/creator/` on live, by design since the creator card went live on 2026-12-14. The comparison now treats those two addresses as equal. The comparison also rebuilds staging without the new first-screen button while `START_FIRST_CTA_LIVE = False` (`TTS_NO_START_CTA=1`). No site metadata problem.
- **Files / commits:** `tools/funnel_test.py`, `tools/canon_test.py`, `tools/seo_geo_test.py`, `CHANGELOG.md`.

### 11:26 AM CST: STAGING: Start Here "Begin with Era 1" button on the first screen (START_FIRST_CTA_LIVE = False)
- **Staging only** (https://theologytimeline.com/preview/); the live `index.html` is unchanged (a `--live` rebuild is byte-identical). John asked to fix the known test problems at [pt408u] ("Fix all except the audio length issue in bullet 2").
- **Why:** since the welcome card moved to the top of Start Here (2026-12-14), the hero's "Begin with Era 1 →" button sat below the first screen (desktop 1280x900: bottom 974; phones 390 and 360: 1363 and 1450), and `tools/funnel_test.py` failed "Start Here: primary CTA reachable on the first screen" at all three sizes.
- **Change:** new `tools/start_cta.py`, behind **`START_FIRST_CTA_LIVE = False`**. The name `START_CTA_LIVE` was already used by the 2026-12-11 prominent Start Here CTAs (live), so the new flag is `START_FIRST_CTA_LIVE`. The hero's own `.canon-begin` block (cue, the real Begin button, and the returning-reader Sync link) moves in normal document flow into the welcome card, right under the welcome heading and its Listen button. The hero keeps a look-alike copy under the canon picker; a small script keeps the copy's label and cue in step with the real ones (they follow the reader's progress) and forwards clicks on the copy to the real button. The welcome card stays first, and the header is unchanged and clean.
- **Result:** the real button's bottom is now about 476 px (desktop 1280x900), 571 px (390x844) and 613 px (360x800).
- **Files / commits:** `tools/start_cta.py`, `tools/build_preview.py`, rebuilt `preview/index.html`, `CHANGELOG.md`. No Google Drive refresh (staging only).
- `scripture/*.json` untouched.

### 10:09 AM CST: LIVE RELEASE: naming cleanup and Word Studies index (NAMING_CLEANUP_LIVE = True)
- **Published to https://theologytimeline.com/:** `NAMING_CLEANUP_LIVE = True` in `tools/build_preview.py`; the live `index.html` and `llms.txt` were rebuilt with `python3 tools/build_preview.py --live`. John approved at [pt406u]: "after staging you can just push this update to the live site". The Tab 2 name "Themes Across Scripture" was John's choice at [pt405u].
- **What is live:** Tab 3 is "Seminar Tutor" everywhere (heading and Tab 4 card; the eyebrow reads "Full-Canon · All Nine Phases"). Tab 2 is "2. Themes Across Scripture", with the heading "Trace the Themes Across Scripture, From Genesis to Revelation", the Tab 4 card "Themes Across Scripture", the buttons "Explore the Themes →" and "Trace the Themes", and matching quick-ask, Study Guide AI, site search and llms.txt labels. The Tab 5 sub-tab "Weights & Measures" is "Weights, Measures & Money". New Tab 5 sub-tab **Word Studies**, right after Glossary: all 109 Key Word Studies grouped by era, including the Bridge; tapping one opens its word study card in its era. Tab 4 has a "Word Studies →" link next to Glossary, and the site search returns the index as a "Word Studies" result. Ids and anchors are unchanged. The header stays clean.
- **Test fix:** `tools/funnel_test.py` Tab 5 tablist check now expects the sub-tabs as shown: "Search" first (renamed by the site-wide search), and, when the Word Studies sub-tab is present, the six sub-tabs in order with "Weights, Measures & Money". The Word Studies panel is included in the one-panel-at-a-time checks.
- **Tests (local live build):** site_search_test 38/38, search_test 166/166, era_nav_test 400/400, ui_test no errors, audit_polish_test 49/50 (known welcome-brian duration), funnel_test 350/353 (only the 3 known Start Here CTA failures).
- **Staging:** `preview/index.html` rebuilt and unchanged.
- **Files / commits:** `tools/funnel_test.py`; `tools/build_preview.py`, rebuilt `index.html`, `llms.txt`, `CHANGELOG.md`. Staging commits: b104ba1, bd9670a.
- `scripture/*.json` untouched.

### 9:33 AM CST: STAGING: naming cleanup and Word Studies index (NAMING_CLEANUP_LIVE = False)
- **Staging only** (https://theologytimeline.com/preview/); the live `index.html` is unchanged (a `--live` rebuild is byte-identical). John asked for the naming fixes at [pt404u] ("yes, make the suggested updates...") and chose the new Tab 2 name, "Themes Across Scripture".
- **Tab 3 "Seminar Tutor" everywhere:** the Tab 3 heading "Full-Canon Interactive Seminar Lab" is now "Seminar Tutor", with the eyebrow "Full-Canon · All Nine Phases"; Tab 4's "On-Demand Seminar Tutor" card title is now "Seminar Tutor". The "Ask the Study Guide AI" button stays inside Tab 3.
- **Tab 2 "Themes Across Scripture":** the tab button "2. Red Threads" is now "2. Themes Across Scripture"; the page heading is "Trace the Themes Across Scripture, From Genesis to Revelation"; the Tab 4 card "Red Threads Explorer" is "Themes Across Scripture" and its button "Explore the Themes →"; era-card buttons "Trace Red Threads" are "Trace the Themes"; the quick-ask pill reads "Themes Across Scripture" (its query is unchanged); the Start Here "How to use" line names "2. Themes Across Scripture"; Study Guide AI and site search labels read "Themes Across Scripture"; `preview/llms.txt` notes the tab name. Prose can still call the five threads "red threads". Ids and anchors (`tab-threads`, `view-threads`) are unchanged.
- **Tab 5:** the sub-tab "Weights & Measures" is now "Weights, Measures & Money", matching its section heading (one line on phones; the sub-tab row scrolls sideways on phones as before). New sub-tab **Word Studies**, right after Glossary: an index of all 109 Key Word Studies grouped by era, including the Bridge, each with its term, Hebrew/Aramaic/Greek form and NLT rendering. Tapping an entry opens that word study card in its era through the site-wide search's own jump. Tab 4's References & Tools list has a "Word Studies →" link next to Glossary. The site search returns the index as a "Word Studies" result, and `#word-studies` opens it.
- **Tab bar on phones:** at 390 and 412 px it stays on three rows as before; at 360 px the longer Tab 2 name makes it four rows (no sideways scroll).
- **Header:** unchanged and clean (no Search or Sync pills).
- **Tests (local staging):** site_search_test 38/38, search_test 166/166, era_nav_test 390/390, ui_test no errors, audit_polish_test 49/50 (known welcome-brian duration). funnel_test 338/344: the 3 known Start Here CTA failures plus 3 new ones, because it expects the old five Tab 5 sub-tabs ("Tab 5: tablist with the 5 tools in order") and the new Word Studies sub-tab makes six.
- **Files / commits:** `tools/naming_cleanup.py`, `tools/naming_cleanup.js`, `tools/naming_cleanup.css`; `tools/build_preview.py`, rebuilt `preview/index.html`, `preview/llms.txt`, `CHANGELOG.md`. No Google Drive refresh (staging only).
- `scripture/*.json` untouched.

### 8:56 AM CST: LIVE RELEASE: site-wide search (SITE_SEARCH_LIVE = True)
- **Published to https://theologytimeline.com/:** `SITE_SEARCH_LIVE = True` in `tools/build_preview.py`; the live `index.html` was rebuilt with `python3 tools/build_preview.py --live`. John approved at [pt398u]: "push it".
- **What is live:** the search panel (Tab 5 card, Tab 1 dialog) now searches the studio's own content as well as Scripture: Key Word Studies, Glossary, Timeline era lessons and reading blocks, Gospel harmony, letter order, Seminar Tutor, Go Deeper, Think it through, Comprehension Check, Red Threads, Maps & Places, every Kings & Prophets row, every Weights, Measures & Money unit, Start Here and 4. How to Use. Site matches come first under "On this site", labeled with where they live; tapping one opens and highlights the item. Verses follow; a Key Word Study query also shows verses for its English gloss and its key verses. The panel is titled "Search the Study". The header is unchanged.
- **Staging:** `preview/index.html` rebuilt and unchanged.
- **Files / commits:** `tools/build_preview.py`, rebuilt `index.html`, `CHANGELOG.md`. Staging commits: eec63c3, 600868d.
- `scripture/*.json` untouched.

### 8:39 AM CST: STAGING: site-wide search (SITE_SEARCH_LIVE = False)
- **Staging only** (https://theologytimeline.com/preview/); the live `index.html` is unchanged. John approved building it at [pt394u] ("Yes"), after searching "Tselem" found nothing [t392u], [t393u].
- **What changed:** the search panel (Tab 5 card, Tab 1 "Search the Study" dialog) now searches the studio's own content as well as Scripture. Site matches come first under "On this site", each labeled with where it lives (for example "Key Word Study · Era 1", "Glossary · 5. References & Tools", "Kings · Judah", "Measures · Weight"). Tapping a match opens that tab or era and highlights the item or table row. Bible verse results follow. When the query names a Key Word Study, verses for its English gloss (Tselem → "image") and its key verses are added. Matching ignores case and accents.
- **Covered:** Key Word Studies (every era and the Bridge), Glossary, Timeline era lessons and reading blocks, Gospel harmony, letter order, Seminar Tutor (modules, insights, tradition perspectives), Go Deeper, Think it through, Comprehension Check, Red Threads, Maps & Places, every Kings & Prophets row, every Weights, Measures & Money unit, Start Here and 4. How to Use.
- **Labels:** the panel title and the Tab 1 button now read "Search the Study", and the Tab 5 sub-tab reads "Search". The header is unchanged and stays clean.
- **Test:** `tools/site_search_test.py`: 38/38 passed. `tools/search_test.py`: 166/166 passed.
- **Files / commits:** `tools/site_search.js`, `tools/site_search.css`, `tools/site_search.py`, `tools/site_search_test.py`; `tools/build_preview.py`, rebuilt `preview/index.html`, `CHANGELOG.md`. No Google Drive refresh (staging only).
- `scripture/*.json` untouched.

## 2026-12-14

### 4:20 PM CST: LIVE RELEASE: book line on the Meet the creator card
- **Published to https://theologytimeline.com/:** `CREATOR_BOOK_LIVE = True` in `tools/build_preview.py`; the live `index.html` was rebuilt with `python3 tools/build_preview.py --live`. John approved at 4:20 PM CST [pt389u]: "and I like this, go ahead and push it unless you can think of another way to add this?"
- **What is live:** on the "Meet the creator" card in the main page, below the Share / QR code buttons and the "Open the shareable card" link, a centred decorative divider (two short thin rules with a small orange #F7931A diamond) and the centred line "If you’d like to hear how I came to faith, I wrote a short book about it, Sound Money, Living Water, available on Amazon." The title links to https://a.co/d/0cT299ma (new tab, `rel="noopener"`). Only the card in the main page; the shareable `/creator/` page is unchanged.
- **Staging:** `preview/index.html` rebuilt and unchanged.
- **Files / commits:** `tools/build_preview.py`, rebuilt `index.html`, `CHANGELOG.md`. Staging commits: 1baaee4, f20af96, e6d7e5e. **Google Drive:** copies prepared in `/workspace/drive_upload/`, not uploaded here.
- `scripture/*.json` untouched.

### 4:14 PM CST: STAGING: creator card divider and book line centred on the card, with more spacing (staging only; live untouched)
- **Feedback (John [pt386u], 4:13 PM):** "The decorative line is not centered to the card and neither is the book link content. I'd also like some more spacing between the TTS content and decorative line and the decorative line and the book content line."
- **Cause:** the divider and book line were inside the text column (`.cn-text`), which on wider screens sits to the right of the photo, so they were centred on that column, not the card (off by 74 px at 768 and 1280). On phones up to 480 px the rule `#creatorNote .cn-text p { text-align: left }` overrode the line's `text-align: center`.
- **Fix:** the divider and book line now come after `.cn-body`, directly inside the card, so they span the card's full content width; the line uses `text-align: center !important`. Measured on the local build at 360, 390, 412, 480, 768 and 1280 px: the diamond centre and the text centre both equal the card content centre (offset 0 px).
- **Spacing:** about 1.9 rem (30 px) between the buttons / "Open the shareable card" link and the divider (was about 1.15 rem), and about 1.35 rem (22 px) between the divider and the book line (was 0.75 rem).
- **Scope:** only the card in the main page; the shareable creator page is unchanged. Same flag `CREATOR_BOOK_LIVE = False`; a `--live` build is byte-identical to the live `index.html`.
- **Files / commits:** `tools/creator_book.py`, `preview/index.html`, `CHANGELOG.md`. Earlier staging commits: 1baaee4, f20af96.
- `scripture/*.json` untouched.

### 4:06 PM CST: STAGING: book line on the Meet the creator card moved below the Share / QR code buttons, under a decorative divider (staging only; live untouched)
- **Change (John [pt385u], 4:05 PM: "lets move the context and the book link below the Share QR Code buttons with a decorative line separating it from the TTS content"):** on the "Meet the creator" card in the main page, the book line is now the last thing in the card, below the Share / QR code buttons and the "Open the shareable card" link. A small decorative divider separates it from the content above: two short thin rules (#d6d3d1) with a small orange #F7931A diamond in the middle, centred, with modest spacing.
- **Text:** unchanged except a curly apostrophe in "you’d" to match the card: "If you’d like to hear how I came to faith, I wrote a short book about it, Sound Money, Living Water, available on Amazon." Still small (0.875 rem) and muted (#57534e), centred under the divider.
- **Scope:** only the card in the main page; the shareable creator page (`preview/creator/`, `/creator/`) is unchanged. Same flag `CREATOR_BOOK_LIVE = False`, so a `--live` build is byte-identical to the live `index.html`.
- **Files / commits:** `tools/creator_book.py`, `preview/index.html`, `CHANGELOG.md`. Earlier staging commit: 1baaee4.
- `scripture/*.json` untouched.

### 3:54 PM CST: STAGING: book line on the Meet the creator card (staging only; live untouched)
- **Change (John [pt382u]):** the "Meet the creator" card (About the creator, bottom of 5. References & Tools) gets one small, warm line after the "Enjoy." sign-off and before the Facebook link and the Share / QR code buttons: "If you'd like to hear how I came to faith, I wrote a short book about it, Sound Money, Living Water, available on Amazon." The title "Sound Money, Living Water" links to https://a.co/d/0cT299ma (opens in a new tab, `rel="noopener"`). Same font as the card body (Inter), 0.875 rem (body is 0.9375 rem), muted colour #57534e. No banner, image or button.
- **Scope:** only the card in the main page. The shareable creator page (`preview/creator/`, `/creator/`) is not changed (John's follow-up at 3:53 PM).
- **Link check:** `curl -sIL` on the short link returns HTTP 404 (Amazon rejects HEAD), but a GET follows it (HTTP 200) to `https://www.amazon.com/dp/B0H6RF63F6`, whose product title is "Sound Money, Living Water: An Atheist’s Unexpected Path from Bitcoin to God" by John Quinby, so the title matches.
- **Flag:** new `CREATOR_BOOK_LIVE = False` in `tools/build_preview.py` (new `tools/creator_book.py`), so the line is on staging (`/preview/`) only; a `--live` build is byte-identical to the live `index.html`.
- **Files / commits:** `tools/creator_book.py`, `tools/build_preview.py`, `preview/index.html`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 3:43 PM CST: LIVE RELEASE: Privacy text no longer says "no ads"
- **Published to https://theologytimeline.com/:** the live `index.html` was rebuilt with `python3 tools/build_preview.py --live`, so the Privacy section now reads "Last updated December 14, 2026. This study is free to use. The site sets no cookies of its own and runs no analytics or advertising scripts. ...". John directed this at 3:42 PM CST [pt380u].
- **Files / commits:** rebuilt `index.html`, `CHANGELOG.md`. Staging commit: 5049846. **Google Drive:** copies prepared in `/workspace/drive_upload/`, not uploaded here.
- `scripture/*.json` untouched.

### 3:42 PM CST: STAGING: Privacy text no longer says "no ads"
- **Change (John [pt380u], 3:42 PM CST: "No ads is supposed to be gone from this site in all locations."):** in the Privacy section (5. References & Tools, bottom), "Last updated December 13, 2026. This is a free study with no ads. The site sets no cookies..." becomes "Last updated December 14, 2026. This study is free to use. The site sets no cookies...". The rest of the sentence is unchanged.
- **Generator:** `tools/credits_privacy.py` updated so rebuilds keep the new wording. No test asserted the old wording.
- **Scope:** this was the only "no ads" in the served pages (live and staging `index.html`; `/creator/`, `llms.txt`, `llms-full.txt` and `sitemap.xml` had none). CHANGELOG history entries are left as they are.
- **Files / commits:** `tools/credits_privacy.py`, `preview/index.html`, `CHANGELOG.md`. Live `index.html` untouched in this commit.
- `scripture/*.json` untouched.

### 3:31 PM CST: LIVE RELEASE: compact header on phones (smaller icon, title on one line) and "Free" dropped from the header subtitle
- **Published to https://theologytimeline.com/:** `PHONE_HEADER_LIVE = True` in `tools/build_preview.py`; the live `index.html` was rebuilt with `python3 tools/build_preview.py --live`. John approved at 3:30 PM CST [pt378u] "Awesome. Go ahead".
- **Change (phones only, max-width 639 px):** the open-book header icon goes from 3.5 rem (56 px) to 2.35 rem (about 38 px), the title "Theology Timeline Studio" stays on one line, and the header's vertical padding is 0.85 rem (was 1.25 rem). Screens 640 px and wider keep the current icon and title sizes.
- **Change (all screen sizes):** the header subtitle goes from "Free Chronological Bible Study · Creation to Revelation · Choose Your Canon" to "Chronological Bible Study · Creation to Revelation · Choose Your Canon".
- **Staging:** `preview/index.html` rebuilt and unchanged (staging already had the change). The CSS comment still reads "staging only until PHONE_HEADER_LIVE = True"; left as is.
- **Files / commits:** `tools/build_preview.py`, rebuilt `index.html`, `CHANGELOG.md`. Staging commit: b3a8226. **Google Drive:** copies prepared in `/workspace/drive_upload/`, not uploaded here.
- `scripture/*.json` untouched.

### 3:27 PM CST: STAGING: compact header on phones (smaller icon, title on one line) and "Free" dropped from the header subtitle
- **Change (phones only, max-width 639 px):** the open-book header icon goes from 3.5 rem (56 px) to 2.35 rem (about 38 px, about 67%), the title "Theology Timeline Studio" stays on one line (`white-space: nowrap`, font size `clamp(1.05rem, calc((100vw - 5.6rem) / 10.75), 2rem)`: about 25.2 px at 360 px, about 27.9 px at 390 px, the current 32 px from about 434 px up), the icon sits next to the title, the gap between them is 0.6 rem, and the header's vertical padding is 0.85 rem (was 1.25 rem). Header height on a 390 px phone: about 192 px before, about 146 px after. Screens 640 px and wider keep the current icon and title sizes.
- **Change (all screen sizes):** the header subtitle goes from "Free Chronological Bible Study · Creation to Revelation · Choose Your Canon" to "Chronological Bible Study · Creation to Revelation · Choose Your Canon". Only the visible header subtitle; the `<noscript>` crawler summary and other "free" wording are unchanged.
- **Flag:** `PHONE_HEADER_LIVE = False` in `tools/build_preview.py` (tools/phone_header.py), so the change is on staging (`/preview/`) only; a `--live` build is byte-identical to the live `index.html`. John asked for this at 3:10 PM [t376u]; the subtitle change was added at 3:12 PM.
- **Header:** still clean, no Sync or Search pills added.
- **Files / commits:** `tools/phone_header.py`, `tools/build_preview.py`, `preview/index.html`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: sitemap.xml lists https://theologytimeline.com/creator/
- **Change:** `sitemap.xml` gets a second entry, `https://theologytimeline.com/creator/` (lastmod 2026-12-14). `llms.txt` is generated by `tools/seo_geo.py` on every build and has no natural spot for the creator page, so it is unchanged.
- **Files / commits:** `sitemap.xml`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: creator page files, part 3 of 3: qr.svg, qr.png, johns-card-qr-1080x1920.png
- **Change:** new `creator/qr.svg`, `creator/qr.png`, `creator/johns-card-qr-1080x1920.png`, written by the `--live` build (the page with `https://theologytimeline.com/creator/` canonical/og URLs and no noindex; manifest and icons for the home-screen app; link-preview image; QR files and story card encoding `https://theologytimeline.com/creator/?ref=qr`).
- **Files / commits:** `creator/qr.svg`, `creator/qr.png`, `creator/johns-card-qr-1080x1920.png`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: creator page files, part 2 of 3: icon-192.png, icon-512.png, creator-card.png
- **Change:** new `creator/icon-192.png`, `creator/icon-512.png`, `creator/creator-card.png`, written by the `--live` build (the page with `https://theologytimeline.com/creator/` canonical/og URLs and no noindex; manifest and icons for the home-screen app; link-preview image; QR files and story card encoding `https://theologytimeline.com/creator/?ref=qr`).
- **Files / commits:** `creator/icon-192.png`, `creator/icon-512.png`, `creator/creator-card.png`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: creator page files, part 1 of 3: index.html, manifest.webmanifest, apple-touch-icon.png
- **Change:** new `creator/index.html`, `creator/manifest.webmanifest`, `creator/apple-touch-icon.png`, written by the `--live` build (the page with `https://theologytimeline.com/creator/` canonical/og URLs and no noindex; manifest and icons for the home-screen app; link-preview image; QR files and story card encoding `https://theologytimeline.com/creator/?ref=qr`).
- **Files / commits:** `creator/index.html`, `creator/manifest.webmanifest`, `creator/apple-touch-icon.png`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: rebuilt live index.html (Share/QR buttons, narrator speed, new AU_VER, creator clip byte count 338684)
- **Change:** `python3 tools/build_preview.py --live` rebuilt `index.html`: the Share and QR code buttons on the About the creator card, the narrator speed code, the audio cache-buster `AU_VER` from the new `audio/manifest.json`, and the creator clip byte count 338684. The staging rebuild left `preview/index.html` unchanged.
- **Files / commits:** `index.html`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: CREATOR_SHARE_LIVE = True and NARRATOR_SPEED_LIVE = True
- **Change (John [pt374u]):** `CREATOR_SHARE_LIVE = True` (shareable creator card: Share/QR buttons on the About the creator card and the creator page at `/creator/`) and `NARRATOR_SPEED_LIVE = True` (Brian and Emma narration 11% faster in the browser, ×1.11; John’s creator clip and the Bible chapter read-alouds are not sped up).
- **Files / commits:** `tools/build_preview.py`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: audio manifest and John’s warm-mix creator recording copied to audio/
- **Change:** `preview/audio/manifest.json` copied byte for byte to `audio/manifest.json` (welcome timing), and `preview/audio/creator-john.mp3` (warm mix, SHA-256 e5a718c5…, 338,684 bytes) copied byte for byte to `audio/creator-john.mp3`.
- **Files / commits:** `audio/manifest.json`, `audio/creator-john.mp3`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: Brian’s warmer, deeper mix, part 6 of 6: words-3, words-4
- **Change (John [pt374u] “go ahead and publish”):** `audio/words-3-brian.mp3`, `audio/words-4-brian.mp3` copied byte for byte from `preview/audio/` (the re-mixed Brian narration staged by the audio work).
- **Files / commits:** `audio/words-3-brian.mp3`, `audio/words-4-brian.mp3`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: Brian’s warmer, deeper mix, part 5 of 6: welcome, words-1, words-2
- **Change (John [pt374u] “go ahead and publish”):** `audio/welcome-brian.mp3`, `audio/words-1-brian.mp3`, `audio/words-2-brian.mp3` copied byte for byte from `preview/audio/` (the re-mixed Brian narration staged by the audio work).
- **Files / commits:** `audio/welcome-brian.mp3`, `audio/words-1-brian.mp3`, `audio/words-2-brian.mp3`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: Brian’s warmer, deeper mix, part 4 of 6: lenses, reference, threads
- **Change (John [pt374u] “go ahead and publish”):** `audio/lenses-brian.mp3`, `audio/reference-brian.mp3`, `audio/threads-brian.mp3` copied byte for byte from `preview/audio/` (the re-mixed Brian narration staged by the audio work).
- **Files / commits:** `audio/lenses-brian.mp3`, `audio/reference-brian.mp3`, `audio/threads-brian.mp3`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: Brian’s warmer, deeper mix, part 3 of 6: era-7, era-8, era-9
- **Change (John [pt374u] “go ahead and publish”):** `audio/era-7-brian.mp3`, `audio/era-8-brian.mp3`, `audio/era-9-brian.mp3` copied byte for byte from `preview/audio/` (the re-mixed Brian narration staged by the audio work).
- **Files / commits:** `audio/era-7-brian.mp3`, `audio/era-8-brian.mp3`, `audio/era-9-brian.mp3`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: Brian’s warmer, deeper mix, part 2 of 6: era-4, era-5, era-6
- **Change (John [pt374u] “go ahead and publish”):** `audio/era-4-brian.mp3`, `audio/era-5-brian.mp3`, `audio/era-6-brian.mp3` copied byte for byte from `preview/audio/` (the re-mixed Brian narration staged by the audio work).
- **Files / commits:** `audio/era-4-brian.mp3`, `audio/era-5-brian.mp3`, `audio/era-6-brian.mp3`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:39 PM CST: LIVE RELEASE: Brian’s warmer, deeper mix, part 1 of 6: era-1, era-2, era-3
- **Change (John [pt374u] “go ahead and publish”):** `audio/era-1-brian.mp3`, `audio/era-2-brian.mp3`, `audio/era-3-brian.mp3` copied byte for byte from `preview/audio/` (the re-mixed Brian narration staged by the audio work).
- **Files / commits:** `audio/era-1-brian.mp3`, `audio/era-2-brian.mp3`, `audio/era-3-brian.mp3`, `CHANGELOG.md`.
- `scripture/*.json` untouched.

### 2:30 PM CST: STAGING: creator page rebuilt with the branded QR card, story card PNG and Save card image link (staging only; live untouched)
- **Creator page:** rebuilt `preview/creator/index.html` with the branded QR card and the **Save card image** link in its QR panel. New `preview/creator/johns-card-qr-1080x1920.png` (1080×1920).
- **Test:** `tools/creator_share_test.py` checks the branded background and text, that the card fits one screen with no scrolling at 390×844, 360×740 and 430×932 with the QR at least 70% of the width, the story PNG (200, 1080×1920, decodes to `https://theologytimeline.com/preview/creator/?ref=qr`) and the Save card image link. The older “big QR” size check now measures the QR itself and uses the 70% width rule.
- **Files / commits:** `preview/creator/johns-card-qr-1080x1920.png`, `preview/creator/index.html`, `tools/creator_share_test.py`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 2:30 PM CST: STAGING: creator QR mode redesigned as a branded portrait card, plus the story card image generator (staging only; live untouched)
- **Change (John, 2:24 PM):** `tools/creator_share.py` now builds the `?qr=1` / `#qr` view as a branded, phone-screen portrait card in the style of the link-preview image `creator-card.png`: dark charcoal (#4A4A4A) background with the orange top bar, the headshot in the rounded orange frame near the top, “MEET THE CREATOR” in small orange caps, “John Quinby” in the serif heading font, “Creator of Theology Timeline Studio”, the short orange divider, the big QR in a white rounded panel with a generous quiet zone (dark on white, no logo), then “Scan to open John’s card” and theologytimeline.com. It fits one screen with no scrolling at 390×844, 360×740 and 430×932; the × close and the wake lock are kept.
- **Story card image:** new `make_story` draws the same design as a 1080×1920 PNG. `--assets` writes `preview/creator/johns-card-qr-1080x1920.png` (QR → `https://theologytimeline.com/preview/creator/?ref=qr`) and `tools/creator_share_live/johns-card-qr-1080x1920.png` (QR → `https://theologytimeline.com/creator/?ref=qr`). The QR panel on the creator page gets a **Save card image** link (download) next to “Download QR (PNG)”.
- **Live flip:** the `--live` build now also copies `tools/creator_share_live/johns-card-qr-1080x1920.png` to `creator/`.
- **Files / commits:** `tools/creator_share.py`, `tools/creator_share_live/johns-card-qr-1080x1920.png`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 2:23 PM CST: STAGING: creator home-screen icons regenerated as a full-bleed headshot (180, 192, 512) (staging only; live untouched)
- **Icons:** `preview/creator/apple-touch-icon.png` (180×180), `icon-192.png` (192×192) and `icon-512.png` (512×512) regenerated with the revised generator. Full-bleed, no padding box, no visible seams. A circular-mask preview shows the cap top and the beard inside the 80% safe-zone circle; only the shoulders reach the circle edge, which is fine.
- **Files / commits:** the three icon files, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 2:23 PM CST: STAGING: creator home-screen icon generator: full-bleed headshot crop with a seamless background extension (staging only; live untouched)
- **Change:** the 84% padded icon showed a visible rectangular edge where the photo met the fill. `make_icons` in `tools/creator_share.py` now makes a full-bleed square of John’s headshot from `/workspace/fb-art/john_headshot_real_v8.jpg` (his face is not altered). The photo is 864 px wide and the cap starts close to its top edge, so the canvas is extended 60 px upward with the photo’s own background: the top rows are mirrored upward and blurred, fading back into the original over 24 px, so there is no seam and no rectangle. In the 864×864 square the cap top sits at about 14% and the bottom of the beard at about 87% of the height, inside the maskable safe zone (central circle, 80% diameter).
- **Live flip:** unchanged path: the `--live` build copies the icons from `preview/creator/` to `creator/`.
- **Files / commits:** `tools/creator_share.py`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 2:16 PM CST: STAGING: creator page: rebuilt /preview/creator/ with QR mode and the home-screen manifest, test extended (staging only; live untouched)
- **Creator page:** rebuilt `preview/creator/index.html` with the QR mode view and the manifest / Apple home-screen tags. `preview/creator/manifest.webmanifest` is new.
- **Test:** `tools/creator_share_test.py` adds checks for `?qr=1`, `#qr` and `?qr=1&ref=homescreen` (big QR shows at once, white background, no sideways scroll, the displayed QR decodes to `https://theologytimeline.com/preview/creator/?ref=qr`, × reveals the card, no console errors), the manifest (200, valid JSON, fields, icons 200 at the right sizes), the apple-touch-icon (200, 180×180) and that the main site has no manifest.
- **Files / commits:** `preview/creator/manifest.webmanifest`, `preview/creator/index.html`, `tools/creator_share_test.py`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 2:16 PM CST: STAGING: creator page: home-screen icons from John’s headshot (180, 192, 512) (staging only; live untouched)
- **Icons:** `preview/creator/apple-touch-icon.png` (180×180), `icon-192.png` (192×192) and `icon-512.png` (512×512), made by `tools/creator_share.py --assets`. Square, John’s headshot on the grey studio background, scaled to 84% and bottom-aligned so the head stays inside the maskable safe zone (central circle, 80% diameter). The face is not altered.
- **Main site:** the root `apple-touch-icon.png`, favicons and `icon-512.png` are untouched; the main site has no web app manifest.
- **Files / commits:** the three icon files, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 2:16 PM CST: STAGING: creator page: one-tap QR mode and home-screen app support in tools/creator_share.py (staging only; live untouched)
- **Change (John [pt369u] approved two additions to the creator share page):** `tools/creator_share.py` now gives the creator page (1) a **one-tap QR mode**: `/preview/creator/?qr=1` (or `#qr`) opens with a full-screen white view showing the QR as large as fits on a phone (the SVG, which includes its white quiet zone), the line “Scan to open John’s card” and a small × close button that reveals the normal card and removes `qr` from the address. The QR still encodes `…/preview/creator/?ref=qr`. The Screen Wake Lock API is requested while the QR view shows, only when the browser supports it, and released on close (failures are ignored). (2) **Home-screen app**: links to a web app manifest (`manifest.webmanifest`: name “John’s Card – Theology Timeline Studio”, short_name “John’s Card”, start_url `./?qr=1&ref=homescreen`, scope `./` so only the creator folder is covered, display standalone, theme #4A4A4A and background #FBF9F5), a creator-folder `apple-touch-icon.png` (180×180), and the meta tags `apple-mobile-web-app-title` “John’s Card” and `apple-mobile-web-app-capable`. `--assets` also makes the icons (180, 192, 512) from John’s headshot source `/workspace/fb-art/john_headshot_real_v8.jpg`, using the same square crop as the card photo, with maskable-safe padding; his face is not altered.
- **Live flip:** the `--live` build (once `CREATOR_SHARE_LIVE = True`) writes `creator/index.html` and `creator/manifest.webmanifest` and copies the icons; all manifest and icon URLs are relative, so they resolve to `/creator/…`.
- **Service worker:** not added (decision: keep it low-risk; GitHub Pages already serves these small static files with normal browser caching).
- **Files / commits:** `tools/creator_share.py`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 2:15 PM CST: STAGING: Brian and Emma narration 11% faster instead of 9% (staging only; live untouched)
- **Change (John [pt370u] “Lets make it an 11% increase from the original speed for Brian amd Emma”):** the narrator speed-up goes from 9% to 11%. Effective `playbackRate` = speed pill value × 1.11 (1x plays at 1.11, 1.15x at 1.2765, 1.25x at 1.3875, 0.85x at 0.9435). `tools/narrator_speed.py` (`AU_NARR_RATE = 1.11`), comments in `tools/build_preview.py`; rebuilt `preview/index.html`. John's creator clip (“Read by John”) and the Bible chapter read-alouds (BSB) stay at the pill value × 1.0. Speed pill labels unchanged. `tools/audio_test.py` reads `AU_NARR_RATE`, so it follows the new value.
- **Flag:** `NARRATOR_SPEED_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.
- **Files / commits:** `tools/narrator_speed.py`, `tools/build_preview.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:59 PM CST: STAGING: tests follow the narrator speed and staged audio (staging only)
- **Tests:** `tools/seo_geo_test.py` knows `NARRATOR_SPEED_LIVE` (compares staging against live with it off) and accepts the staged audio differences by design (AU_VER hash of `manifest.json` and the creator clip byte count) until the live files are copied; `tools/audio_test.py` expects the speed pill's playbackRate × 1.09 on the narration player. seo_geo 77/77 locally.
- **Files / commits:** `tools/seo_geo_test.py`, `tools/audio_test.py`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:59 PM CST: STAGING: Brian and Emma narration 9% faster in the browser, behind NARRATOR_SPEED_LIVE = False (staging only; live untouched)
- **Change (John [pt360u]/[pt364u]):** Brian and Emma lesson / guide narration plays 9% faster in the browser: effective `playbackRate` = speed pill value × 1.09 (1x plays at 1.09, 1.15x at 1.2535, 1.25x at 1.3625, 0.85x at 0.9265). New `tools/narrator_speed.py` patches `tools/audio.js` (only when the flag is on): `auApplyRate()` sets `preservesPitch` and the rate, and re-applies it on `loadstart`, `loadedmetadata`, `play`, `playing` and `seeked`, after every seek / segment change (`auSeekTo`) and on a pill tap, so a browser that resets the rate on a src change still holds it. **Not applied** to John's creator clip (stays at the pill value × 1.0, “Read by John”) or to the Bible chapter read-alouds (separate BSB player). The pill labels are unchanged (relative to the new baseline).
- **Flag:** new `NARRATOR_SPEED_LIVE = False` in `tools/build_preview.py` (`TTS_NO_NARRATOR_SPEED=1` builds staging without it); a `--live` build is unchanged. A `--live` build now reads the size of the live `audio/creator-john.mp3` (not the staging one), so re-mixing the staging clip never changes the live page.
- **Files / commits:** `tools/narrator_speed.py` (new), `tools/build_preview.py`, rebuilt `preview/index.html`, `CHANGELOG.md`. `scripture/*.json` untouched.
- **Live (https://theologytimeline.com/):** untouched.

### 1:57 PM CST: STAGING: John's creator recording gets the warm mix (staging only; live untouched)
- **Change (John, via the agent, 1:51 PM):** John's creator recording gets the same warm mix. `preview/audio/creator-john.mp3` replaced with `/workspace/creator-audio/john-warm-mix-sample.mp3` (denoised version B plus the warm EQ; mono MP3 80 kbps, 48 kHz). Plays cleanly (full decode, no errors); duration 33.840 s vs 33.855 s before (15 ms shorter, inside the 50 ms limit; the page's embedded estimate stays 33.855). Playback speed stays 1.0. The rebuilt `preview/index.html` only changes the embedded byte count (338852 → 338684).
- **Files / commits:** `preview/audio/creator-john.mp3`, `preview/index.html`, `CHANGELOG.md`.
- **LIVE flip later:** copy this file to `audio/creator-john.mp3` (not done; live still serves the previous clip).
- **Live (https://theologytimeline.com/):** untouched.

### 1:56 PM CST: STAGING: Brian's warmer, deeper mix, part 6 of 6: words-4, welcome (staging only)
- **Change (John [pt364u]):** Brian's warmer, deeper mix, part 6 of 6: `words-4-brian.mp3`, `welcome-brian.mp3` re-mastered from the cached raw edge-tts output with the new recipe (`tools/brian_remix.py`). Same format (mono, 24 kHz, MP3 64 kbps); `manifest.json` updated for the welcome clip (56.520 s → 56.496 s, welcome segment end 56.472 → 56.448; its pause-trimming landed 24 ms differently with the new EQ). Emma's files untouched.
- **Files / commits:** `preview/audio/words-4-brian.mp3`, `preview/audio/welcome-brian.mp3`, `preview/audio/manifest.json`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:56 PM CST: STAGING: Brian's warmer, deeper mix, part 5 of 6: words-1, words-2, words-3 (staging only)
- **Change (John [pt364u]):** Brian's warmer, deeper mix, part 5 of 6: `words-1-brian.mp3`, `words-2-brian.mp3`, `words-3-brian.mp3` re-mastered from the cached raw edge-tts output with the new recipe (`tools/brian_remix.py`). Same format (mono, 24 kHz, MP3 64 kbps); duration identical to the old file to the millisecond, so `manifest.json` timings stay valid. Emma's files untouched.
- **Files / commits:** `preview/audio/words-1-brian.mp3`, `preview/audio/words-2-brian.mp3`, `preview/audio/words-3-brian.mp3`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:56 PM CST: STAGING: Brian's warmer, deeper mix, part 4 of 6: lenses, reference, threads (staging only)
- **Change (John [pt364u]):** Brian's warmer, deeper mix, part 4 of 6: `lenses-brian.mp3`, `reference-brian.mp3`, `threads-brian.mp3` re-mastered from the cached raw edge-tts output with the new recipe (`tools/brian_remix.py`). Same format (mono, 24 kHz, MP3 64 kbps); duration identical to the old file to the millisecond, so `manifest.json` timings stay valid. Emma's files untouched.
- **Files / commits:** `preview/audio/lenses-brian.mp3`, `preview/audio/reference-brian.mp3`, `preview/audio/threads-brian.mp3`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:56 PM CST: STAGING: Brian's warmer, deeper mix, part 3 of 6: era-7, era-8, era-9 (staging only)
- **Change (John [pt364u]):** Brian's warmer, deeper mix, part 3 of 6: `era-7-brian.mp3`, `era-8-brian.mp3`, `era-9-brian.mp3` re-mastered from the cached raw edge-tts output with the new recipe (`tools/brian_remix.py`). Same format (mono, 24 kHz, MP3 64 kbps); duration identical to the old file to the millisecond, so `manifest.json` timings stay valid. Emma's files untouched.
- **Files / commits:** `preview/audio/era-7-brian.mp3`, `preview/audio/era-8-brian.mp3`, `preview/audio/era-9-brian.mp3`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:55 PM CST: STAGING: Brian's warmer, deeper mix, part 2 of 6: era-4, era-5, era-6 (staging only)
- **Change (John [pt364u]):** Brian's warmer, deeper mix, part 2 of 6: `era-4-brian.mp3`, `era-5-brian.mp3`, `era-6-brian.mp3` re-mastered from the cached raw edge-tts output with the new recipe (`tools/brian_remix.py`). Same format (mono, 24 kHz, MP3 64 kbps); duration identical to the old file to the millisecond, so `manifest.json` timings stay valid. Emma's files untouched.
- **Files / commits:** `preview/audio/era-4-brian.mp3`, `preview/audio/era-5-brian.mp3`, `preview/audio/era-6-brian.mp3`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:55 PM CST: STAGING: Brian's warmer, deeper mix, part 1 of 6: era-1, era-2, era-3 (staging only)
- **Change (John [pt364u]):** Brian's warmer, deeper mix, part 1 of 6: `era-1-brian.mp3`, `era-2-brian.mp3`, `era-3-brian.mp3` re-mastered from the cached raw edge-tts output with the new recipe (`tools/brian_remix.py`). Same format (mono, 24 kHz, MP3 64 kbps); duration identical to the old file to the millisecond, so `manifest.json` timings stay valid. Emma's files untouched.
- **Files / commits:** `preview/audio/era-1-brian.mp3`, `preview/audio/era-2-brian.mp3`, `preview/audio/era-3-brian.mp3`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:55 PM CST: STAGING: Brian's warmer, deeper mix: recipe and tools (staging only; live untouched)
- **Change (John [pt364u], sample brian-3-deeper-warmth-faster):** Brian's mastering filter in `tools/audio_build.py` is now `equalizer=f=110:t=q:w=1.0:g=6.5, equalizer=f=250:t=q:w=1.2:g=2.0, equalizer=f=2600:t=q:w=1.2:g=0.5, treble=g=-3:f=6000, loudnorm=I=-16:TP=-1.5:LRA=12` (more body, less treble). New `tools/brian_remix.py` re-masters every Brian clip from the cached raw edge-tts output (so nothing is EQ'd twice) with the same concat lists and 0.35 s gaps; `tools/welcome_brian_build.py` gains `--raw=` to re-master a cached read. Emma's recipe is unchanged.
- **Files / commits:** `tools/audio_build.py`, `tools/brian_remix.py`, `tools/welcome_brian_build.py`, `CHANGELOG.md`. The re-mixed MP3s follow in the next commits.
- **Live (https://theologytimeline.com/):** untouched.

### 1:50 PM CST: STAGING: shareable creator card (4/4): Share and QR code buttons on the About the creator card, behind CREATOR_SHARE_LIVE = False (staging only; live untouched)
- **Card:** the About the creator card in `preview/index.html` gets **Share** and **QR code** buttons and an “Open the shareable card” link (to `creator/`). Share uses `navigator.share` with a copy-link fallback and “Link copied” toast (`?ref=creator-share`). The QR code button opens a small panel (a plain `role="dialog"` overlay, so the existing “no dialog” Credits & Privacy check still holds) with the QR and **Download QR (PNG)**. The Listen to John pill is unchanged.
- **Flag:** new `CREATOR_SHARE_LIVE = False` in `tools/build_preview.py` (`TTS_NO_CREATOR_SHARE=1` builds staging without it); `tools/seo_geo_test.py` reads the flag and uses that override when comparing staging with live. The staging build also writes `preview/creator/index.html`; a `--live` build with the flag False changes nothing and writes no `creator/` folder.
- **Files / commits:** `tools/build_preview.py`, `tools/seo_geo_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 1:50 PM CST: STAGING: shareable creator card (3/4): the creator page at /preview/creator/ and its test (staging only; live untouched)
- **Creator page:** `/preview/creator/` looks like the card: headshot, “John Quinby”, the same note including the closing “Enjoy.”, a big tap-to-play **Listen to John** button (`audio/creator-john.mp3`, no autoplay, pause/resume and progress), a primary **Start reading** button into the timeline, and **Share** and **QR code** buttons. Phone-first, no sideways scroll at 390 px, clean header (no Sync or Search pills), “free to use” wording only.
- **Sharing / SEO:** title, description, canonical, `og:` and `twitter:` tags (`summary_large_image`, 1200×630 `creator-card.png`), noindex while on staging, and Person JSON-LD. Share uses `navigator.share` (title, text, url) and falls back to copying the link with a “Link copied” toast; shared links carry `?ref=creator-share`. The QR panel shows the QR with **Download QR (PNG)**.
- **Test:** new `tools/creator_share_test.py` (390 px phone: audio plays on tap, Share and fallback, QR panel, QR decodes with OpenCV, og image 200 at 1200×630, meta tags, JSON-LD, no console errors, no sideways scroll).
- **Files / commits:** `preview/creator/index.html`, `tools/creator_share_test.py`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 1:50 PM CST: STAGING: shareable creator card (2/4): link-preview image and staging QR code (staging only; live untouched)
- **Link-preview image:** `preview/creator/creator-card.png`, 1200×630 PNG: John’s photo, “John Quinby”, “Creator of Theology Timeline Studio” and the line “A free-to-use, chronological Bible study”, on the site’s grey header colour with the orange accent.
- **Staging QR:** `preview/creator/qr.svg` and `qr.png` (1125 px, 4-module quiet zone, black on white, error correction Q) encode `https://theologytimeline.com/preview/creator/?ref=qr`.
- **Files / commits:** `preview/creator/creator-card.png`, `preview/creator/qr.svg`, `preview/creator/qr.png`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 1:50 PM CST: STAGING: shareable creator card (1/4): tools/creator_share.py and the live-flip QR files (staging only; live untouched)
- **Change (John [pt357u] approved a shareable “digital business card”):** new `tools/creator_share.py` builds the standalone creator page, the Share + QR code buttons and QR panel on the About the creator card, and (with `--assets`, run once with segno + Pillow) the 1200×630 link-preview image and the QR code files. Nothing is wired into the build yet.
- **Live-flip QR:** `tools/creator_share_live/qr.svg` and `qr.png` encode `https://theologytimeline.com/creator/?ref=qr` (1107 px PNG, 4-module quiet zone). They sit in `tools/` and are copied to `creator/` only by a `--live` build once `CREATOR_SHARE_LIVE = True`. QR codes are made locally with the Python segno library; no third-party QR service.
- **Files / commits:** `tools/creator_share.py`, `tools/creator_share_live/qr.svg`, `tools/creator_share_live/qr.png`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched. `CREATOR_SHARE_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.

### 1:28 PM CST: LIVE RELEASE: “Listen to John” pill and recording, “Read by John” player label, and “Enjoy.” on the About the creator card
- **Change (John approved publishing):** `CREATOR_AUDIO_LIVE = True` in `tools/build_preview.py`; `preview/audio/creator-john.mp3` (denoised version B, SHA-256 afcc1951…f6eb) copied byte for byte to `audio/creator-john.mp3`, so the relative path `audio/creator-john.mp3` works on live; `python3 tools/build_preview.py --live` rebuilt `index.html`. The staging rebuild left `preview/index.html` unchanged. Live `index.html` equals staging `preview/index.html` apart from the title prefix, the noindex tag and the staging banner. `scripture/*.json` untouched.
- **Live now:** the **Listen to John** pill on the About the creator card, playing John’s own recording (staging 2827a16, 2e953aa, denoised B and “Read by John” label c09d935). While his clip plays, the mini player shows “Read by John” instead of the Brian/Emma buttons; other audio still shows Brian/Emma. The card text ends with **Enjoy.** on its own closing line (staging 1c97426).
- **Files / commits:** `tools/build_preview.py`, `audio/creator-john.mp3` (new), rebuilt `index.html`, `CHANGELOG.md`. Staging commits: 2827a16, 2e953aa, c09d935, 1c97426. **Google Drive:** copies refreshed in `/workspace/drive_upload/`, not uploaded here.

### 1:24 PM CST: STAGING: “Enjoy.” closing line on the About the creator card (staging only; live untouched)
- **Change (John [pt354u]):** add “Enjoy.” to the script in the About the creator section. `tools/creator_audio.py` now adds `<p class="cn-enjoy">Enjoy.</p>` as its own short closing line right after the paragraph ending “…time, talent, and treasure.” and before the Facebook link. It is part of the creator audio step, so it follows `CREATOR_AUDIO_LIVE` (still False) and will go live together with John’s recording and the Listen to John pill. A `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.
- **Files / commits:** `tools/creator_audio.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:19 PM CST: STAGING: John’s creator recording replaced with denoised version B; mini player shows “Read by John” (staging only; live untouched)
- **Audio (John [pt352u] “use this”, picking denoised version B):** `preview/audio/creator-john.mp3` replaced byte for byte with `/workspace/creator-audio/creator-john-denoise-B.mp3` (DeepFilterNet 3 at full strength, made from the original `about_the_creator_2.m4a` with the same trim, loudness, fades and encoding). 33.9 s, 338,852 bytes, mono 80 kbps, −16.9 LUFS, true peak −1.6 dBFS; SHA-256 afcc1951…f6eb (was fcab1b9e…668b). “Enjoy!” at the end is kept. The noise floor in the silent gaps drops from about −41 to −42 dBFS to about −54 to −74 dBFS.
- **Player (John’s earlier note that the Brian/Emma buttons showed while his clip played):** `tools/creator_audio.py` now watches the shared player’s refresh. While John’s clip is the current audio, the mini player hides the Brian/Emma voice buttons and shows a simple “Read by John” label in their place. When any other audio plays (Start Here welcome, References & Tools overview, era lessons and so on), the Brian/Emma buttons come back as before. `tools/audio.js`, `preview/audio/manifest.json` and `AU_VER` are unchanged.
- **Flags:** `CREATOR_AUDIO_LIVE` stays False. A `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.
- **Tests (local staging):** seo_geo 77/77; credits_privacy 26/26; funnel 341/344 and audit_polish 49/50 (the same known failures as before). Headless check at 390×844: the pill plays the new file, the mini player shows “Read by John” with no Brian/Emma, the welcome and References overview still show Brian/Emma, no horizontal overflow, 0 console errors.
- **Files / commits:** `preview/audio/creator-john.mp3`, `tools/creator_audio.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 1:02 PM CST: STAGING: “Listen to John” pill on the About the creator card, with John’s own recording (staging only; live untouched)
- **Change:** John recorded himself reading the About the creator card text (`about_the_creator_2.m4a` from Drive, 36.4 s, mono AAC, −25.4 LUFS). New `preview/audio/creator-john.mp3`: converted with ffmpeg to mono MP3, 44.1 kHz, 80 kbps (33.9 s, 338,852 bytes, about 331 KB), loudness-normalized with two-pass linear `loudnorm` to −16.8 LUFS (true peak −1.5 dBFS), leading silence (about 1.7 s) and trailing silence (about 0.9 s) trimmed with a short fade at each end. No other change to his voice. Behind a new `CREATOR_AUDIO_LIVE = False` in `tools/build_preview.py` (`TTS_NO_CREATOR_AUDIO=1` builds staging without it; `tools/seo_geo_test.py` reads the flag and uses that override when comparing staging with live). A `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.
- **Pill:** new `tools/creator_audio.py` adds a **Listen to John** pill under the “About the creator” heading, using the welcome Listen pill’s markup and classes (`button.tts-au-listen.tts-au-listen-sec` in a `.tts-au-listen-row`, same speaker icon) and the same shared player (mini player titled “About the creator (read by John)”, seek, speed, pause on a second tap, one clip at a time). `preview/audio/manifest.json` is not changed, so the audio cache-buster `AU_VER` stays the same on staging and live; the browser adds a “creator” section to the loaded manifest, with both narrator slots pointing to John’s one recording. The header is unchanged.
- **Listen check (faster-whisper medium.en):** “Hi, I’m John, the creator of Theology Timeline Studio. I started my faith journey about two years ago … It’s free to use, and it’s my way of giving back some time, talent, and treasure.” matches the card text, with nothing cut off at the start or end. After the last sentence John adds “Enjoy!”, which is not in the card text and is kept.
- **Tests (local staging):** seo_geo 77/77; credits_privacy 26/26; funnel 341/344 and audit_polish 49/50 (the same known failures as before). Headless check at 390×844: pill present, plays `preview/audio/creator-john.mp3`, mini player shown, second tap pauses, no horizontal overflow, 0 console errors. Local live page has no pill.
- **Files / commits:** `tools/creator_audio.py` (new), `tools/build_preview.py`, `tools/seo_geo_test.py`, `preview/audio/creator-john.mp3` (new), rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 12:51 PM CST: LIVE RELEASE: “About the creator” card in 5. References & Tools
- **Change (John approved pushing the About the creator card live):** `CREATOR_NOTE_LIVE = True` in `tools/build_preview.py`; the photo copied byte for byte from `preview/john-quinby-creator.webp` to the site root as `john-quinby-creator.webp` (6.5 KB), so the card’s relative image path works on live; `python3 tools/build_preview.py --live` rebuilt `index.html`. The staging rebuild left `preview/index.html` unchanged. Live `index.html` equals staging `preview/index.html` apart from the title prefix, the noindex tag and the staging banner. The Privacy “no ads” sentence and the “non-commercial” wording in Credits are unchanged. `scripture/*.json` untouched.
- **Live now:** the **About the creator** card (staging b814361, 027eeca, and the copy fix 992c8d3) in tab 5. References & Tools, directly before Credits & Licenses, with John’s photo and the text ending “It’s free to use, and it’s my way of giving back some time, talent, and treasure.”
- **Files / commits:** `tools/build_preview.py`, `john-quinby-creator.webp` (new), rebuilt `index.html`, `CHANGELOG.md`. **Google Drive:** not refreshed here (the parent will handle it).

### 12:21 PM CST: STAGING: “About the creator” card no longer says “no ads” (staging only; live untouched)
- **Change (John [pt340u]):** “I don't want to say ‘no ads’ as that may change later on. My goal would be to eventually monetize the site for growth and to give away the earnings to needy causes and the church.” In `tools/creator_note.py`, the last sentence of the creator card, “It’s completely free, with no ads and no catch: my way of giving back some time, talent, and treasure.”, is now “It’s free to use, and it’s my way of giving back some time, talent, and treasure.” The card text is now 85 words. Still behind `CREATOR_NOTE_LIVE = False`. A `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched. Other “no ads” or “free” wording elsewhere in the repo was only listed for John, not changed.
- **Files / commits:** `tools/creator_note.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 12:14 PM CST: STAGING: “About the creator” card in 5. References & Tools (staging only; live untouched)
- **Change (John [t339u], chose the website “About the creator” note, staging first):** new `tools/creator_note.py`, behind a new `CREATOR_NOTE_LIVE = False` in `tools/build_preview.py` (`TTS_NO_CREATOR_NOTE=1` builds staging without it; `tools/seo_geo_test.py` now reads the flag and uses that override when comparing staging with live). A `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.
- **Card:** in tab 5. References & Tools, directly before the Credits & Licenses / Privacy block at the bottom of the tab, under the “Ask the Study Guide AI” drawer. Small label “Meet the creator”, heading “About the creator”, John’s photo (rounded square) and a short first-person note based on his approved Facebook “Meet the creator” caption (88 words, no Scripture quotes, no hashtags), plus a link to the Theology Timeline Studio Facebook Page (opens in a new tab). Styled like the Credits card (white, stone border, 1rem rounded corners, serif heading). On phones 480 px wide or less the photo sits centered above left-aligned text. The site has no dark theme, so there is no dark variant. The header is unchanged.
- **Text:** “Hi, I’m John, the creator of Theology Timeline Studio. I started my faith journey about two years ago, and a couple of months ago I began reading the Bible in chronological order, which I found the easier path. I’m a data, history, and numbers nerd, so I built this free, non-denominational tool to walk through Scripture in order across nine eras, with reading, audio, maps, a glossary, and questions. It’s completely free, with no ads and no catch: my way of giving back some time, talent, and treasure.”
- **Photo:** `preview/john-quinby-creator.webp`, a 320×320 square crop of John’s real headshot (real_v8, 864×1152), WebP quality 82, 6.5 KB; alt text “John Quinby, creator of Theology Timeline Studio”; lazy-loaded. Shown at 112 px on phones and 128 px on wider screens. The original photo is unchanged. The image path is relative to the page, so a live release also copies it to the site root.
- **Tests (local):** seo_geo 77/77 on staging and 79/79 on live; credits_privacy 26/26 on staging; funnel 341/344 on staging (the 3 known “primary CTA reachable on the first screen” fails from the welcome at the top); audit_polish 49/50 on staging (the 1 known welcome-brian duration check, same on the unchanged build). Headless check at 390×844: card visible in tab 5 before Credits, image loads, no horizontal overflow, header clean, 0 console errors.
- **Files / commits:** `tools/creator_note.py` (new), `tools/build_preview.py`, `tools/seo_geo_test.py`, `preview/john-quinby-creator.webp` (new), rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 9:48 AM CST: LIVE RELEASE: Start Here welcome at the top, Listen button under the heading, re-recorded welcome narration
- **Change (John [pt310u] "This is great, go ahead and publish it"):** `START_WELCOME_LIVE = True` in `tools/build_preview.py`; `python3 tools/build_preview.py --live` rebuilt `index.html`, and the staging rebuild left `preview/index.html` unchanged. Live `index.html` equals staging `preview/index.html` apart from the title prefix, the noindex tag and the staging banner. `audio/welcome-brian.mp3`, `audio/welcome-emma.mp3` and `audio/manifest.json` copied byte for byte from `preview/audio/` (the baked `AU_VER` is now 5a281540 on both). `scripture/*.json` untouched.
- **Live now:** the always-open **Welcome to Theology Timeline Studio** section is the first block of Start Here, above the canon picker, with the revised text (staging 5cef579). The Start Here Listen button sits directly under the heading, with none left in the hero (12d6075). Brian's welcome is the new continuous read (56.5 s, 03f1c3b); Emma's is the re-recorded staging welcome from 5cef579.
- **Files / commits:** `tools/build_preview.py`, `audio/welcome-brian.mp3`, `audio/welcome-emma.mp3`, `audio/manifest.json`, rebuilt `index.html`, `CHANGELOG.md`. Staging commits: 5cef579, 12d6075, 03f1c3b, 6db8f59. **Google Drive:** copies prepared in `/workspace/drive_upload/`, not uploaded here.

### 9:39 AM CST: STAGING: Start Here Listen button moved under the welcome heading; Brian's welcome narration re-recorded (staging only; live untouched)
- **Change (John [pt306u]):** "The listen button needs to be moved from where it is now to right under the Welcome to Theology Timeline Studio. And, you'll need to record the audio again for Brian, it sounds choppy and unnatural. Emma's sounds great." Still behind `START_WELCOME_LIVE = False`; a `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.
- **Listen button:** `tools/start_welcome.py` moves the Start Here Listen row (`#ttsAuWelcome`) out of the hero and places it directly under the "Welcome to Theology Timeline Studio" heading, above the welcome text. There is one welcome Listen button on Start Here and none left in the hero. It is the same button, so Brian/Emma voice choice, speed, seek and the mini player work as before.
- **Brian audio:** cause of the choppiness: not stitching (the welcome is one edge-tts call), but the shared recipe's Brian settings (rate -7%, pitch -10Hz; Emma uses -3Hz). The BrianMultilingual voice paused about 0.5 s at commas and up to 0.8 s at semicolons (Emma: about 0.37 s / 0.63 s), and the -10Hz pitch shift gave a processed tone. New `tools/welcome_brian_build.py`: one continuous edge-tts read with the same en-US-BrianMultilingualNeural voice at rate -5% and natural pitch (+0Hz), the same EQ/loudnorm mastering, then internal pauses of 0.15 s or more shortened to 78% (at most 0.62 s). `preview/audio/welcome-brian.mp3` 60.0 s to 56.5 s; manifest welcome/brian duration updated (`AU_VER` 5a281540). `welcome-emma.mp3` unchanged (byte-identical).
- **Pause gaps (silencedetect -40 dB, 0.15 s):** old Brian 21 gaps, mean 0.504 s, median 0.473 s, max 0.801 s, total 10.58 s; new Brian 21 gaps, mean 0.387 s, median 0.369 s, max 0.610 s, total 8.13 s; Emma 26 gaps, mean 0.372 s, median 0.371 s, max 0.630 s, total 9.66 s. Transcription (faster-whisper) matches the welcome text.
- **Tests (local):** funnel 341/344 on staging (the 3 known "primary CTA reachable on the first screen" fails from the welcome at the top; the Listen location check now expects it under the heading), 347/347 on live; seo_geo 77/77.
- **Files / commits:** `tools/start_welcome.py`, `tools/welcome_brian_build.py` (new), `tools/funnel_test.py`, `preview/audio/welcome-brian.mp3`, `preview/audio/manifest.json`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 9:14 AM CST: STAGING: Start Here welcome section at the top, always open (staging only; live untouched)
- **Change (John [pt305u]):** the Start Here "What’s inside the studio" drawer (closed by default, below the canon picker, ending "Choose your canon and pace below") becomes an always-open **Welcome to Theology Timeline Studio** section, the first block of the Start Here tab, above the hero and its canon picker. New `tools/start_welcome.py`, behind `START_WELCOME_LIVE = False` in `tools/build_preview.py` (`TTS_NO_START_WELCOME=1` builds staging without it, used by `tools/seo_geo_test.py`). A `--live` rebuild of `index.html` is byte-identical to the live page. `scripture/*.json` untouched.
- **Text:** heading "Welcome to Theology Timeline Studio" (first line), then: "This free, non-denominational companion helps you read and understand the Bible in chronological order. Printed Bibles group books by type rather than by date, so it can be hard to see how history, prophecy, poetry, and letters fit together. Here, Scripture is arranged in story order across nine historical eras, from Genesis to Revelation." / "Along the way, you will find a Timeline and Reading Plan with historical background, Scripture reading on this page, Scripture Search, and audio narration; Red Threads that trace five major biblical themes; a Seminar Tutor with Key Word Studies in Hebrew, Aramaic, and Greek, balanced perspectives from different Christian traditions, practice checks, and a Scripture-grounded Study Guide AI; plus References and Tools and optional Sync. To get started, choose your canon below, then select Begin with Era 1." The drawer and its summary are removed; the other three Start Here drawers are unchanged.
- **Listen:** `preview/audio/welcome-brian.mp3` and `welcome-emma.mp3` re-recorded (edge-tts, same Brian and Emma recipe, `python3 tools/audio_build_extra.py --only=welcome`) from the new section, heading first, then both paragraphs in reading order (Brian 59.9 s, Emma 60.5 s); the player title is now "Welcome to Theology Timeline Studio". Manifest "welcome" section changed, so the baked `AU_VER` changed. Live `audio/` untouched; a live release also copies these files and the manifest section to `audio/`.
- **Tests (local):** funnel 341/344 on staging (the 3 fails are "primary CTA reachable on the first screen", because the welcome now sits above the hero), 347/347 on live; seo_geo 77/77; audit_polish 50/50; canon all pass; search 166/166; ui 0 errors. Headless check at 390x844 and 1440x900: welcome is the first block of Start Here, visible, no details/summary/button, canon picker below it, header clean, no overflow, 0 console errors.
- **Files / commits:** `tools/start_welcome.py`, `tools/build_preview.py`, `tools/audio_build_extra.py`, `tools/funnel_test.py`, `tools/seo_geo_test.py`, `preview/audio/*`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

## 2026-12-13

### 6:45 PM CST: LIVE RELEASE: copyright audit fixes (Credits & Licenses, Privacy, shorter OCA quotes, Study Guide AI quotes BSB/WEB, LICENSE)
- **Change (John [pt250u] "Push it live", 6:42 PM CST):** `CREDITS_PRIVACY_LIVE`, `OCA_QUOTES_LIVE` and `AI_QUOTES_LIVE` are True in `tools/build_preview.py`; `python3 tools/build_preview.py --live` rebuilt `index.html`. The live `study-ai/qa-bank.json` is now the BSB version from staging. `preview/index.html` and the llms files are unchanged. `scripture/*.json` untouched.
- **Live now:** Credits & Licenses and Privacy together at the very bottom of 5. References & Tools; a footer with the © line and a "Credits & Privacy" link; the same small link beside the Sync sign-in blurb. OCA quotes shortened (quoted words 893 to 178, longest quotation 10 words). Study Guide AI and Live Seminar Prompt ask for BSB / WEB quotes, the live request sends `promptV: 2`, and an "AI-generated, check against Scripture" note is shown.
- **Relay:** `api/study-chat.js` uses the BSB/WEB prompt only for `promptV: 2` requests, which needs a manual Vercel redeploy.
- **Files / commits:** c148205 (`tools/build_preview.py`, `index.html`, `study-ai/qa-bank.json`) and this entry (`CHANGELOG.md`). Staging commit: c920dbb. **Google Drive:** copies prepared in `/workspace/drive_upload/`, not uploaded here.

### 6:35 PM CST: STAGING: copyright audit fixes: Credits & Licenses, Privacy, shorter OCA quotes, Study Guide AI quotes BSB/WEB (staging only; live untouched)
- **Change (John pt248u, approved all five fixes):** three new flags in `tools/build_preview.py`, all False, each with a `TTS_NO_*` override that `tools/seo_geo_test.py` uses to compare staging with live: `CREDITS_PRIVACY_LIVE` (`tools/credits_privacy.py`), `OCA_QUOTES_LIVE` (`tools/oca_quotes.py`), `AI_QUOTES_LIVE` (`tools/ai_quotes.py`). A `--live` rebuild of `index.html` is byte-identical to before (sha256 80f4a4bb...). `scripture/*.json` untouched.
- **1. Credits & Licenses + 4. Privacy:** one block at the very bottom of the 5. References & Tools tab (Credits first, Privacy under it; John's placement). Small "Credits & Privacy" links jump to it from a new footer (with "© 2026 John N. Quinby. Original text all rights reserved.") and from beside the Sync sign-in blurb; `#credits` / `#privacy` in the address also jump there. The header is unchanged. Covers NLT (Tyndale), Catechism (USCCB), Sefaria versions with licenses, Heroicons, BSB + audio narrators, WEB + trademark, Enoch sources, Strong's and the public-domain confessions and commentaries, fonts (OFL), libraries (MIT), edge-tts narration. A one-line NLT notice is in `docs/verification/README.md`.
- **2. OCA quotes:** 74 oca.org items checked; 40 rewritten; quoted words 893 to 178; longest quotation 35 to 10 words; citations and meaning kept.
- **3. Study Guide AI:** the page's prompt and the Live Seminar Prompt now ask for BSB (66 books) / WEB (deuterocanon) quotes, NLT / NRSVUE as links only; the request sends `promptV: 2`; a visible "AI-generated, check against Scripture" note was added. `preview/study-ai/qa-bank.json`: NLT quotes in 17 of the 20 answers switched to verbatim BSB (checked word for word against the BSB text); live `study-ai/qa-bank.json` unchanged. `api/study-chat.js` now has `SYSTEM_PROMPT_V2`, used only when a request carries `promptV: 2` (old pages get the old prompt). The relay is deployed to Vercel by hand (no git link), so this commit does not change production.
- **5. LICENSE** at the repo root: Copyright © 2026 John N. Quinby. All rights reserved; third-party material keeps its own license.
- **Tests (staging and live):** seo_geo 77/77 and 79/79, funnel 347/347 both, search 166/166 both, chapter_swipe 119/119 both, study_ai 91/91 both, reader_slim 100/100 and 99/99, ui 0 errors both, new `tools/credits_privacy_test.py` 26/26 on staging and 6/6 on live (feature absent). reader_test and audio_test were already failing and were not run.
- **Files / commits:** 64bbe3e, 12778f1, 9b1d6be and this entry (`preview/index.html`, `CHANGELOG.md`). **Google Drive:** not touched here.

### 4:02 PM CST: LIVE RELEASE: reader space-savers (Listen pill, one scrolling pill row, header that folds on scroll)
- **Change (John [t244u], picks at 2:40 PM CST; live go-ahead [t246u] "Yes, publish these changes"):** `READER_SLIM_LIVE = True` in `tools/build_preview.py`; `python3 tools/build_preview.py --live` rebuilt `index.html` (`llms.txt`, `llms-full.txt` and `robots.txt` regenerated with no change), and the staging build left `preview/index.html` byte-identical to the 3:37 PM CST staging. Live `index.html` equals staging `preview/index.html` apart from the title prefix, the noindex tag and the staging banner. This release contains only what was on staging at 7271e3d.
- **Behaviour (live, as on staging):** the black chapter-audio player is collapsed by default behind a **Listen** pill (choice remembered in `tts-reader-listen-v1`); passage tabs and chapter pills share one horizontally scrolling row; scrolling the reading area down folds the header to one slim bar, and scrolling up or reaching the top unfolds it. Scrolling never checks or completes anything.
- **Tests:** `tools/reader_slim_test.py` now expects the reader space-savers on the live root page (and, locally, in the committed `index.html`) now that `READER_SLIM_LIVE = True`.
- **Files:** `tools/build_preview.py`, `tools/reader_slim_test.py`, rebuilt `index.html`, `CHANGELOG.md`. Commit ae688b3 and this entry. **Google Drive:** not touched here.

### 3:37 PM CST: STAGING: reader space-savers (Listen pill, one scrolling pill row, header that folds on scroll) (staging only; live untouched)
- **Change (John [t244u], picks at 2:40 PM CST):** `tools/reader_slim.js` + `.css` are appended to `preview/index.html` only, behind `READER_SLIM_LIVE = False` in `tools/build_preview.py` (`TTS_NO_READER_SLIM=1` builds staging without it, used by `tools/seo_geo_test.py`). A `--live` build is unchanged: live `index.html` has zero diff (a `--live` rebuild is byte-identical to it). The chapter swipe, audio and scripture files are untouched.
- **1. Listen pill:** the black chapter-audio player is collapsed by default. A "Listen" pill (headphones icon) in the title row opens it; the pill or a "Hide player" link closes it. The choice is remembered in `localStorage` key `tts-reader-listen-v1` (1 open, 0 closed; no key = closed). The pill gets an orange ring while audio plays. Chapter audio still follows the chapter on screen whether the player is open or collapsed. For books without human BSB audio the pill opens the existing one-line note.
- **2. One pill row:** the passage tabs and the chapter pills are one horizontally scrolling row: `[2 Samuel 16–18] Ch 16 Ch 17 Ch 18 [Psalms 5, 25, 41, 69] Ps 5 Ps 25 Ps 41 Ps 69`. The passage buttons (`.rdr-book`) and the current passage's chapter pills (`.rdr-pill`) are the same elements as before (moved into the row); the other passages' chapters are new jump buttons (`.rs-far`) that switch passage and show that chapter. ✓ marks (also on the jump buttons) and the current-chapter highlight are kept, and the active pill is scrolled into view. Single-passage blocks (e.g. Genesis 1–11, Job) show just their chapter pills. Jumping checks nothing.
- **3. Header folds on scroll:** scrolling the reading area down folds the header to one slim bar (current chapter, Listen pill, close); scrolling up (16 px) or reaching the top unfolds it. The header floats over the reading area, so folding never changes the text's layout or scroll position (no jump, no oscillation); short chapters that barely scroll never fold; a new chapter starts with the full header. Scrolling never checks or completes anything.
- **Reading window at 390x844 (2 Samuel 16–18, before to after):** 346 px (live) to 526 px (full header, player closed), 692 px (folded), 356 px (player open). Header height 398 px to 218 px (full), 52 px (folded).
- **Tests:** new `tools/reader_slim_test.py` 100/100 locally, 98/98 on https://theologytimeline.com/preview/, 5/5 on live (feature absent). Existing suites on staging: `chapter_swipe_test.py` 118/118, `funnel_test.py` 347/347, `audit_polish_test.py` 50/50, `search_test.py` 166/166, `study_ai_test.py` 91/91, `seo_geo_test.py` 71/71, `ui_test.py` 0 errors; the same suites on the live root all pass (118, 347, 50, 166, 91, 73, 0 errors). `reader_test.py` and `audio_test.py` were not part of this run (their clicks are blocked by the Sync prompt overlay on a fresh profile).
- **Files:** `tools/reader_slim.js`, `tools/reader_slim.css`, `tools/reader_slim_test.py` (new), `tools/build_preview.py`, `tools/seo_geo_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`. Commits a8ed3be, d1620db and this entry.
- **Live (https://theologytimeline.com/):** untouched.

### 2:46 PM CST: LIVE RELEASE: chapter swipe (Option A), one chapter/psalm per screen in the reader
- **Change (John [t243u] "Yes, I like A as well. Lets do it"; live go-ahead [t245u] "Push the last staging live before you work on these new items"):** `CHAPTER_SWIPE_LIVE = True` in `tools/build_preview.py`; `python3 tools/build_preview.py --live` rebuilt `index.html` (`llms.txt`, `llms-full.txt` and `robots.txt` regenerated with no change), and the staging build left `preview/index.html` byte-identical to the 11:25 AM CST staging. Live `index.html` equals staging `preview/index.html` apart from the title prefix, the noindex tag and the staging banner. This release contains only what was on staging at 81d4f52; the reader header space-savers John approved next are not included.
- **Behaviour (live, as on staging):** every reading block with more than one chapter/psalm (52 blocks, all canons) shows one chapter/psalm per screen. Swipe left, **Complete & Next** or the Right arrow checks the chapter and advances; swipe right, **← Previous** or the Left arrow goes back and unchecks it. Scrolling never completes a chapter. Chapter checks are saved as `chDone` in `tts-reader-progress-v1` and travel with export/import; Sync keeps the union of checks.
- **Tests:** `tools/chapter_swipe_test.py` now expects the chapter swipe on the live root page (and, locally, in the committed `index.html`) now that `CHAPTER_SWIPE_LIVE = True`.
- **Files:** `tools/build_preview.py`, `tools/chapter_swipe_test.py`, rebuilt `index.html`, `CHANGELOG.md`. Commit e3da324 and this entry. **Google Drive:** not touched here.

### 11:25 AM CST: STAGING: chapter swipe (Option A) on every multi-chapter reading block (staging only; live untouched)
- **Change (John [t243u] "Yes, I like A as well. Lets do it"):** the swipe prototype is now a production staging module. `tools/chapter_swipe.js` + `.css` are appended to `preview/index.html` only, behind `CHAPTER_SWIPE_LIVE = False` in `tools/build_preview.py` (`TTS_NO_CHAPTER_SWIPE=1` builds staging without it, used by `tools/seo_geo_test.py`). A `--live` build is unchanged: live `index.html` has zero diff (0 bytes changed in all four commits; a `--live` rebuild is byte-identical to it).
- **Where:** every reading block with more than one chapter/psalm in total, in all canons: 52 blocks (e.g. Genesis 1–11, Job 1–42, 2 Samuel 16–18 + Psalms 5, 25, 41, 69, 1 Maccabees 1–16, Wisdom 1–19, 1 and 2 Enoch, Revelation). A one-chapter block would keep the plain reader (none ships today; tested with an injected Obadiah 1 block). Scripture Search "Read here" readers stay plain too.
- **Behaviour (as approved):** one chapter/psalm on screen at a time (scrolling never runs into the next). Swipe left (≥ 60 px and > 1.5 × the vertical drag), "Complete & Next" or the Right arrow checks the chapter (✓ on its pill, toast "✓ Ch 16 completed" / "✓ Ps 5 completed") and advances, crossing into the next passage; on the last chapter of the last passage the block becomes Done. Swipe right, "← Previous" or the Left arrow steps back (crossing back into the previous passage) and unchecks the chapter it returns to; a Done block goes back to Reading now. The top pills only jump. Live edge hint while dragging; one muted hint line under the pills ("Swipe left to complete & advance · Swipe right to go back" on touch, the keyboard/button version on desktop; read by screen readers through aria-describedby). Chapter audio follows the chapter on screen. Mouse drags never swipe.
- **Progress:** `chDone: { "<passage index>": [chapter numbers] }` in the block's record in `tts-reader-progress-v1`. A block that is already Done, or a passage already finished by scrolling, starts out checked; marking a block Done (card or reader footer) checks every chapter; Not started clears them; Done -> Reading now (card or footer undo) reopens the last chapter. The progress export now carries `chDone` for blocks in progress (Done blocks are implied by their status) and import restores it (an older backup without it restores nothing checked); Sync keeps the union of the chapters checked on each device. Like passages and block status today, an uncheck does not travel to another device that still has the chapter checked.
- **Removed:** `tools/chapter_check_proto.js`, `.css`, `tools/chapter_check_proto_test.py`, the "Compare chapter checks: Try Option A / B" banner row and the "Prototype A" reader badge; Option B is gone. `tools/funnel_test.py` is back to its pre-prototype fold checks (no banner-row correction).
- **Tests (local, then the staging URL after the push):** new `tools/chapter_swipe_test.py` 119/119 locally and 118/118 on https://theologytimeline.com/preview/ (real touch swipes at 390x844, 360x800 overflow, desktop 1440x900; Era 1 Genesis and Job, Era 3 2 Samuel 16–18 + Psalms, Era 8 Revelation, Catholic 1 and 2 Maccabees and Wisdom, All-canon 1 Enoch; 0 console errors, 0 overflow, 0 axe violations); `funnel_test.py` 347/347, `audit_polish_test.py` 50/50, `search_test.py` 166/166, `seo_geo_test.py` 77/77 (staging without the feature equals live), `ui_test.py` 0 errors. `tools/reader_test.py` was not part of this run (its clicks are blocked by the Sync prompt overlay on a fresh profile).
- **Files:** `tools/chapter_swipe.js/.css` and `tools/chapter_swipe_test.py` (new), `tools/build_preview.py`, `tools/seo_geo_test.py`, `tools/funnel_test.py`, the three removed prototype files, rebuilt `preview/index.html`, `CHANGELOG.md`. Commits 489e03f, 6dd5fd5, 647df98 and this entry.
- **Live (https://theologytimeline.com/):** untouched.

### 10:58 AM CST: STAGING: chapter-check prototypes A (swipe) and B (manual check) (staging only; live untouched)
- **Change (John [t239u]-[t241u]):** two ways to check off a single chapter/psalm inside the reader, built side by side on two neighbouring Era 3 blocks so John can compare them and choose. `tools/chapter_check_proto.js` + `.css` are appended to `preview/index.html` only, behind `CHAPTER_CHECK_PROTO_LIVE = False` in `tools/build_preview.py` (`TTS_NO_CHAPTER_PROTO=1` builds staging without it). A `--live` build is unchanged: live `index.html` has zero diff.
- **Option A (swipe), block e3-6 "2 Samuel 16–18" + Psalms 5, 25, 41, 69:** one chapter/psalm per screen (the others are hidden, so scrolling can never run into the next one). A deliberate swipe left (≥ 60 px and more than 1.5× the vertical drag, with a live drag and edge hint "✓ Complete Ch 16 →") checks the chapter, flashes "✓ Ch 16 completed" and slides to the next chapter or passage; a swipe right goes back and unchecks the chapter it returns to ("Ch 16 unchecked"). Buttons (← Previous (uncheck) / Complete & Next: Ch 17 → / Complete final chapter ✓) and the Left/Right arrow keys do the same; the top pills jump without changing any check. Nothing is checked by scrolling or audio.
- **Option B (manual check), block e3-5 "2 Samuel 13–15" + Psalms 3, 4, 12, 13, 28, 55:** the usual stacked reading, plus a "Mark Ch 13 done" bar at the end of every chapter/psalm that turns green "✓ Ch 13 done · Tap to undo"; the top pill gets ✓, the footer bar counts chapters checked, and scrolling past a chapter checks nothing.
- **Storage and Done rules:** per-chapter completion is `chDone: { "<passage index>": [chapter numbers] }` in the block's record in `tts-reader-progress-v1` (beside done / frac / last / pos; Sync keeps the union of chapters checked on each device). A passage is done when all its chapters are checked and the block is Done when all passages are; unchecking a chapter in a Done block puts it back to Reading now. Marking the block Done on its card checks every chapter, Not started clears them, and a block already Done (or a passage already finished by scrolling) counts as checked. `Next: <passage>` on these two blocks no longer marks the passage done. Every other block behaves exactly as before.
- **Staging banner:** "Compare chapter checks: Try Option A (Swipe) · Try Option B (Manual check)" opens each block's reader in one tap (also `/preview/#chapter-check-a` and `#chapter-check-b`).
- **Tests (local, then staging URL after the push):** new `tools/chapter_check_proto_test.py` 84/84 (mobile 390x844 with real touch events, desktop 1440x900, 0 console errors, 0 overflow, 0 axe violations, other blocks untouched, live root page without the prototypes); `funnel_test.py` 347/347 (its two fold checks now subtract the staging-only banner row), `audit_polish_test.py` 50/50, `search_test.py` 166/166, `seo_geo_test.py` 77/77 (compares against a staging build without the prototypes), `ui_test.py` 0 errors.
- **Files:** `tools/chapter_check_proto.js/.css` and `tools/chapter_check_proto_test.py` (new), `tools/build_preview.py`, `tools/seo_geo_test.py`, `tools/funnel_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 9:19 AM CST: LIVE RELEASE: High/Medium audit polish, study-funnel streamlining and Ctrl+K after Sync fix
- **Change (John [t238u] "Go ahead and push"):** `AUDIT_POLISH_LIVE = True` and `FUNNEL_STREAMLINE_LIVE = True` in `tools/build_preview.py`; `python3 tools/build_preview.py --live` rebuilt `index.html`, `llms.txt` and `llms-full.txt`, and the staging build rebuilt `preview/index.html`. Live and staging now carry the same features (staging only differs by banner, noindex and title).
- **14 High/Medium audit fixes (live):** Start Here steps 3 and 5, How to Use Tab 1 and Tab 3 cards and the tracking explainer now mention Read here (Bible Gateway NLT link underneath) and Sync progress; Search banner and Tab 5 Scripture Search intro list the 66 books plus 1-2 Maccabees, Wisdom of Solomon and 1-2 Enoch; the Search message for books not built in is accurate; the 2 Enoch card points to Read here; Kings & Prophets and Weights, Measures & Money intros note Bible Gateway (NLT) links; "Search this site" is now "Find on this site"; the no-JS summary, `llms.txt` and `llms-full.txt` gain a "Study tools" list; the Era 6 Gospel harmony table no longer widens the page on phones; the Tab 1 button reads **Sync progress**.
- **4 re-recorded narrations (live):** `audio/welcome-brian.mp3`, `audio/welcome-emma.mp3`, `audio/reference-brian.mp3`, `audio/reference-emma.mp3` and `audio/manifest.json` copied byte for byte from `preview/audio/` (the `AU_VER` cache-buster in the page changes with the manifest).
- **Study-funnel streamlining (live):** compact Tab 1 Progress card with one **Backup / Reset** menu and the **Sync progress** pill; one-line Scripture Search bar; **Up Next** card (Read here / Jump to block); Start Here hero launchpad with the explainers in closed drawers; Tab 5 pills as sub-tabs (deep links `#search`, `#glossary`, `#maps`, `#kings`, `#measures`) with Study Guide AI in a drawer.
- **Ctrl+K after Sync fix:** the hidden Sync dialog (`aria-modal="true"` inside `.cts-sync-overlay[hidden]`) still matched the open-dialog check in `tools/scripture_search.js`, so Ctrl/Cmd+K stopped working after Sync had been opened and closed. The check now ignores any modal inside a `[hidden]` ancestor. `tools/search_test.py` gains a regression check (fails on the previous page, passes now); 166 checks.
- **Tests (local before push):** `funnel_test.py` 347/347, `audit_polish_test.py` 50/50, `seo_geo_test.py` 79/79, `search_test.py` 166/166. Live verification follows the push.
- **Files:** `audio/*` (4 MP3s + manifest), `tools/build_preview.py`, `tools/scripture_search.js`, `tools/search_test.py`, rebuilt `index.html`, `preview/index.html`, `llms.txt`, `llms-full.txt`, `CHANGELOG.md`. **Google Drive:** not touched here.

### 12:29 AM CST: STAGING: study-funnel streamlining prototype (staging only; live untouched)
- **Change (John [t235u]-[t237u], "Yes" to recommendations #1-#4):** `tools/funnel_streamline.py` (+ `.css`, `.js`) restructures `preview/index.html` only, behind `FUNNEL_STREAMLINE_LIVE = False` in `tools/build_preview.py` (`TTS_NO_FUNNEL=1` builds staging without it). A `--live` build is unchanged: `index.html` has zero diff. Tab 4 (How to Use) stays Tab 4 and the header is untouched; every existing id, handler, localStorage key, Sync hook, Read here hook and Search hook is kept.
- **#1 Tab 1 top:** one compact Progress Bar card (tracked blocks done, X / N (Y%), bar, green-dot **Synced** / **Sync progress** pill, one **Backup / Reset** menu holding Export progress (file), Copy progress code, Import progress and Reset with their original ids, one helper line) and a one-line Scripture search bar (opens the same modal; Ctrl+K hint on desktop).
- **#2 Up Next card** between the search bar and the Era rail: Continue reading (Reading now) / Up next (first unread block) / Ready to begin (Era 1), with **Read here** and **Jump to block**; it updates live with block status, canon changes, import, reset and Sync.
- **#3 Start Here:** hero launchpad (title, one-sentence value prop, Brian and Emma welcome audio, canon picker, one **Begin with Era 1 →** / **Continue: Era N · ref →** button, quiet Sync link); What's inside, the Beginner's Primer, How to use this studio and the Pacing Guide are closed `<details>` drawers.
- **#4 Tab 5:** the five pills are an ARIA tablist (Scripture Search by default); one tool shows at a time; Study Guide AI moves to a drawer under the tools; cross-links and the hashes `#search`, `#glossary`, `#maps`, `#kings`, `#measures` open the right tool.
- **Tests (local, staging `/preview/`):** new `tools/funnel_test.py` 347/347 (desktop 1440x900, mobile 390x844 and 360x800, 0 console errors, 0 overflow, 0 axe violations in every state, mocked Sync sign-in); `ui_test.py` no errors; `search_test.py` 164/164; `study_ai_test.py` 91/91; `audit_polish_test.py` 50/50; `seo_geo_test.py` 77/77. `canon_test.py` now accepts the dynamic Continue button and cue. `era_nav_test.py` (and long `audio_test.py` / `reader_test.py` runs) are blocked by the Sync prompt overlay when Sync is enabled; `era_nav_test.py` also fails on the previous staging page.
- **Files:** `tools/funnel_streamline.py/.css/.js` (new), `tools/funnel_test.py` (new), `tools/build_preview.py`, `tools/canon_test.py`, `tools/seo_geo_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

## 2026-12-12

### 11:52 PM CST: STAGING: High and Medium audit items reconciled (staging only; live untouched)
- **Change (John [pt234u]-[pt235u] "Reconcile all high and medium level issues"):** the 7 High and 7 Medium items of the full-site audit, applied to `preview/index.html` only. New `tools/audit_polish.py` holds the copy changes; `tools/build_preview.py` applies them behind `AUDIT_POLISH_LIVE = False` (`TTS_NO_AUDIT_POLISH=1` builds staging without them), so a `--live` build is unchanged: `git diff index.html` is empty and a `--live` rebuild of `index.html`, `llms.txt` and `llms-full.txt` is byte-identical to the committed files.
- **High:** (1) Start Here step 3 now says to tap **Read here** (Bible Gateway NLT link underneath); (2) step 5 now covers browser autosave, **Sync progress** and an offline backup; (3) 4. How to Use, Tab 1 card mentions **Read here** plus the Bible Gateway (NLT) link; (4) "How Tracking & the Top Badge Work" adds **Sync progress** (one-click email sign-in link) next to Export/Import; (5) the Tab 1 Search banner and the Tab 5 Scripture Search intro now say "the 66 books, plus 1–2 Maccabees, Wisdom of Solomon, and 1–2 Enoch"; (6) the References & Tools overview script now opens "Welcome to References and Tools… five buttons" and covers Scripture Search; Brian and Emma re-recorded into `preview/audio/reference-brian.mp3` / `reference-emma.mp3`; (7) the Search message for books that are not built in (Tobit, Sirach, Jubilees, Judith, Baruch, 3 Enoch…) now says "<book> isn’t in the built-in text yet" and no longer claims reading cards or Bible Gateway links; only 3 Enoch adds that its reading card is in Era 7.
- **Medium:** (8) the no-JS summary and `preview/llms.txt` / `preview/llms-full.txt` gain a "Study tools" list (Read here, Scripture Search, optional email-link Sync, 5. References & Tools) via `tools/seo_geo.py` `polish=True`; the live files are not changed; (9) Start Here welcome text adds Scripture Search, References and Tools and optional Sync (`WELCOME_PARAS_V2`); `preview/audio/welcome-brian.mp3` / `welcome-emma.mp3` re-recorded (59–60 s, still under the 60 s test limit); (10) 4. How to Use, Tab 3 card adds Study Guide AI, Go Deeper and Comprehension Check, and workflow step 2 is now "Read Your Block" (Read here, Bible Gateway NLT as an option); (11) the Study Guide AI button "Search this site" is now "Find on this site"; (12) the 2 Enoch Timeline card note and Go Deeper notice now point to **Read here** (Morfill & Charles, 1896) instead of "use a published translation" / "could not check"; Go Deeper still does not summarize 2 Enoch; (13) Kings & Prophets and Weights, Measures & Money intros say "Passage links open Bible Gateway (NLT) in a new tab." (every link already opens in a new tab and carries a screen-reader label); I did not rewire them to Read here because the reader opens reading blocks, not arbitrary passages; (14) the Era 6 Gospel harmony scroll container gets `relative`, so the visually hidden table caption no longer widens the page: 608 px → 390 px at 390 px and 360 px at 360 px.
- **One addition beyond the list:** the Tab 1 progress-box button read "Sync across devices", but the live helper text and the new copy say "Sync progress", so on staging the button is labelled **Sync progress** (the dialog title is unchanged).
- **Audio:** re-recorded with edge-tts (`python3 tools/audio_build_extra.py --only=welcome` and `--only=reference`, same Brian and Emma recipe) into `preview/audio/` only; the manifest "welcome" and "reference" sections changed, the baked `AU_VER` changed with it. Live `audio/` is untouched; a live release must copy the four MP3s and those two manifest sections.
- **Tests (local, staging `/preview/`):** `tools/ui_test.py` no errors; `tools/search_test.py` 164/164 (added Tobit, Jubilees and 3 Enoch fallback checks); `tools/canon_test.py` ALL PASS; `tools/study_ai_test.py` 91/91; `tools/seo_geo_test.py` 77/77; `tools/audio_test.py` 223/223; new `tools/audit_polish_test.py` 50/50 (all 14 items, 0 console errors, axe 0 violations on all six tabs, no horizontal overflow on any tab or era at 390 px and 360 px). `tools/audio_test.py` and `tools/seo_geo_test.py` were adjusted for the intended staging-only differences (welcome/reference audio, polish copy).
- **Files:** `tools/audit_polish.py` (new), `tools/audit_polish_test.py` (new), `tools/build_preview.py`, `tools/seo_geo.py`, `tools/audio_build_extra.py`, `tools/search_test.py`, `tools/audio_test.py`, `tools/seo_geo_test.py`, rebuilt `preview/index.html`, `preview/llms.txt`, `preview/llms-full.txt`, `preview/audio/*`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched.

### 11:00 PM CST: LIVE RELEASE: Progress Card helper text updated for Sync
- **Change (John [pt233u]-[pt234u] "Go ahead and push it live."):** the Tab 1 Progress Card helper text no longer says "Export a backup to move it to another device or browser. No backup yet this session." Now that cross-device Sync is live, signed-out readers see **"Progress saves automatically in this browser. Use Sync progress to keep it across devices, or export an offline backup anytime."** ("No backup yet this session." is dropped). Signed-in readers see **"Progress saves automatically and syncs across your devices."**
- **How:** `tools/build_preview.py` rewrites `renderStorageNotice()` in both builds; `renderStorageNotice()` reads `window.CTS_SYNC_SIGNED_IN`, which `tools/sync.js` sets in its `render()` on sign-in and sign-out (and calls `renderStorageNotice()` when it changes). After **Export progress (file)** or **Copy progress code**, " Last backup: <time>." is still appended, in either state. The storage-blocked and embedded-frame (Google Sites) warnings keep their wording. `archive/v2-index.html` is unchanged (read-only base).
- **Tests (local, `/` and `/preview/`, desktop 1280 and mobile 390):** Playwright check 24/24: signed-out default text, no "No backup yet", "Last backup" kept after export, signed-in text with a mocked Sync session (button reads "Synced"), signed-out text again after Sign out, 0 console errors. `tools/ui_test.py` no errors on both; `tools/search_test.py` 158/158 on both; `tools/canon_test.py` ALL PASS on both.
- **Files:** `tools/build_preview.py`, `tools/sync.js`, rebuilt `index.html` and `preview/index.html`, `CHANGELOG.md`. **Google Drive:** not touched here.

### 10:26 PM CST: LIVE RELEASE: 5. References & Tools, Scripture Search and cross-device progress sync
- **Change (John [t232u] "Publish all three live: References & Tools, Scripture Search, and Cross-device Sync"):** `REFERENCE_HUB_LIVE = True`, `SEARCH_LIVE = True` and `SYNC_LIVE = True` (with `GLOSSARY_TAB_LIVE = True` already live) in `tools/build_preview.py`; `python3 tools/build_preview.py --live` rebuilt `index.html`. The live tab is now **5. References & Tools** (Scripture Search card, Kings & Prophets chart, Weights, Measures & Money + Quick Converter, Glossary, Maps & Places, Brian & Emma Reference overview audio, Study Guide AI Reference chips). **Search Scripture** button at the top of Tab 1 and **Ctrl/Cmd+K**; searches the 11 bundles already in `scripture/` (71 books, unchanged). **Sync progress** pill on the Tab 1 Progress Card and a *Returning reader? Sync your progress* link on Start Here (no Sync button in the header); the sign-in link returns to `location.origin + location.pathname`, i.e. `https://theologytimeline.com/` on the live page.
- **Audio:** `audio/reference-brian.mp3`, `audio/reference-emma.mp3` and the manifest `reference` section copied from `preview/audio/` to `audio/` (byte-identical) in [`8f260b8`](https://github.com/Johnquinby79/chronological-theology-studio/commit/8f260b8); the baked `AU_VER` cache-buster changes with the manifest. The Reference overview audio still says "Reference tab" (not yet re-recorded for the new name).
- **Live page:** root-relative `scripture/` and `audio/` paths (no `../`), no staging banner, no `noindex`, no `STAGING · ` title prefix. `preview/index.html`, `llms.txt`, `llms-full.txt` and `robots.txt` come out byte-identical (zero diff): the staging page already had all three on.
- **Tests (local, live `/` and staging `/preview/`):** `tools/ui_test.py` no errors on both; `tools/canon_test.py` ALL PASS on both; `tools/search_test.py` 158/158 on both (zero console errors, axe-core 0 violations, `scripture/*.json` loads, Read here and Timeline work); `tools/study_ai_test.py` 91/91 after deploy; `tools/seo_geo_test.py` 79/79 live, 77/77 staging. `tools/seo_geo_test.py` now SKIPS (prints, does not count) its reader-less live rebuild comparison, which can no longer be built (`TTS_NO_READER=1` trips `tools/a11y_fixes.py`; it failed the same way at the previous HEAD). Sync checked on live `index.html` at 1440 and 390 px: no header Sync button, Sync pill on the Tab 1 Progress Card, Start Here returning-reader link, sign-in request carries `redirect_to` = the page URL.
- **Before relying on Sync live:** the Supabase Auth Site URL / redirect URLs must include `https://theologytimeline.com/`, and custom SMTP must be set (the built-in sender only mails project team members, about 2 emails an hour); neither can be checked from this repo.
- **Files:** `tools/build_preview.py`, `tools/seo_geo_test.py`, rebuilt `index.html`, `CHANGELOG.md`. **Google Drive:** not touched in this release.

### 10:11 PM CST: STAGING: Kings & Prophets “Era 3/4/5 in the Timeline →” buttons removed (staging only)
- **Change (John [pt231u] “This set of links should be removed. It takes the viewer away from the page…”):** the three amber pill buttons **Era 3 in the Timeline →**, **Era 4 in the Timeline →** and **Era 5 in the Timeline →**, and their now-empty `<div class="ref-eras">` wrapper, are removed from the top of the **Kings & Prophets** card in **5. References & Tools** on staging. The intro paragraph is now followed directly by the chart filter buttons (All / United Monarchy / Israel / Judah / Exile & Return).
- **Source:** one line removed from `kings_html()` in `tools/reference_hub.py`; staging rebuilt with `python3 tools/build_preview.py`. The unused `.ref-era` styles and the click handler for `[data-ref-era]` are left in place (inert, nothing renders them now). No other Tab 5 card had “Era X in the Timeline →” buttons.
- **Tests (local staging):** `tools/ui_test.py` passed (no errors), `tools/search_test.py` 158/158, `tools/canon_test.py` ALL PASS, `tools/study_ai_test.py` 91/91. A desktop/mobile check confirms 0 `.ref-era` buttons, 0 “Era X in the Timeline” text, all 5 filter buttons present, 51 chart rows, the Israel filter still works, and 0 console errors. No test expected the removed buttons.
- **Files:** `tools/reference_hub.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff.

### 09:50 PM CST: STAGING: Scripture Search across every canon + Tab 5 renamed "5. References & Tools" (staging only)
- **Change (John [pt229u]–[pt230u] "option 1 ... make the tab name change to References & Tools"):** new **Scripture Search** (`tools/scripture_search.js` + `tools/scripture_search.css`, applied by `tools/build_preview.py` behind `SEARCH_LIVE = False`; `TTS_NO_SEARCH=1` builds staging without it). Option 1 placement: a **Search Scripture** button in a slim bar at the top of **1. Timeline & Reading Plan** (opens a focused dialog; **Ctrl/Cmd+K** opens it from any tab when not typing in a field; Escape, backdrop and Close all close it and return focus) and an embedded **Scripture Search** card at the top of Tab 5, right under its header (new jump pill **Scripture Search**). The header and tab bar have no search control.
- **Tab 5 rename (staging):** the tab, its heading, jump-pill label, the 4. How to Use card, the era cross-reference label and the Study Guide AI prompt text now say **5. References & Tools**. The live tab stays "5. Glossary & Maps". The Brian & Emma Reference overview audio still says "Reference tab" (re-record when this goes live).
- **Search:** one engine for both views, reading all 11 bundles in `scripture/` unchanged (71 books: 66 BSB; 1–2 Maccabees and Wisdom of Solomon WEB; 1 Enoch R. H. Charles 1917; 2 Enoch Morfill & Charles 1896). Nothing is fetched until the first search; then only the bundles the scope needs, shared with the reader's cache (John 3:16 fetches `gospels-acts.json` only). Reference lookup (John 3:16, Ps 23, 1 Cor 13:4, 1 Macc 2:15, Gen 1:1-5, Song of Solomon 2:1, Romans 8, Wis 3, 1 Enoch 1, Jude 3, "First John 4:8") and keyword search (All words, "quoted phrases", Exact phrase toggle, `love*` word endings; whole words, case and accent blind) with book-count chips, 50-at-a-time paging, and safe `<mark>` highlighting (all text escaped). Scope defaults to **Current canon** (follows the canon picker) with **All canons**; Section (OT / NT / Deuterocanonical / Extra-canonical) and Book filters follow the scope. Every deuterocanonical and extra-canonical result carries a **Deuterocanonical** / **Extra-canonical** badge, and non-BSB results show their translation (WEB, Charles 1917, Morfill & Charles 1896). Tobit, Sirach, Judith, Baruch, Jubilees and other books with no text in the bundles get an honest "not in the built-in text yet" message.
- **Deep links:** **Read here** opens the existing reader on that chapter and scrolls to and highlights the verse (a virtual one-chapter block: no reading status or saved progress is written, no Mark Completed); **Timeline** switches to Tab 1, selects the era and flashes the reading block that covers the chapter (hidden when no block in your canon covers it).
- **Tests (local staging):** new `tools/search_test.py` 158/158 (desktop 1440×900 and mobile 390×844: zero console / page errors, zero `scripture/*.json` requests on load, no sideways scroll, reference and keyword cases, filters, paging, XSS, Read here, Timeline, dialog focus handling, Catholic canon, axe-core 0 violations on Tab 1, Tab 5 and the dialog); `tools/ui_test.py` 0 errors; `tools/canon_test.py` all pass; `tools/study_ai_test.py` 91/91; `tools/seo_geo_test.py` 77/77 once its pre-existing reader-less live rebuild step is skipped (that step fails at HEAD too: `TTS_NO_READER` + `a11y_fixes`); `tools/reader_test.py` / `tools/era_nav_test.py` fail identically at HEAD (the staging Sync prompt covers the page) and give the same results as HEAD with `TTS_NO_SYNC=1`. Known and unchanged: Era 6 Gospel harmony table overflows 390 px (608 px).
- **Files:** `tools/scripture_search.js`, `tools/scripture_search.css`, `tools/build_preview.py`, `tools/seo_geo_test.py` ([`417e05f`](https://github.com/Johnquinby79/chronological-theology-studio/commit/417e05f)); `tools/search_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff; `GLOSSARY_TAB_LIVE = True`, `REFERENCE_HUB_LIVE = False`, `SYNC_LIVE = False` unchanged; no `scripture/*.json` change.

### 06:32 PM CST: LIVE RELEASE: Tab 5 "5. Glossary & Maps" (Glossary and Maps & Places moved out of Start Here)
- **Change (John [pt228u] "I want you to move only the Glossary and Maps over to tab 5 right now"):** the Tab 5 staged at 09:54 AM CST (`8362fc6`) is now on the live page (`GLOSSARY_TAB_LIVE = True`). The **Glossary** and **Maps & Places** cards move out of Start Here into a new tab, **5. Glossary & Maps** (`#tab-glossary` / `#view-glossary`), right after "4. How to Use", with the short intro card and the "Back to 1. Timeline & Reading Plan" button; `glossary` is in the saved-tab whitelist.
- **Stays staging-only:** the larger 5. Reference hub (`REFERENCE_HUB_LIVE = False`; live Tab 5 is labelled "5. Glossary & Maps", not "5. Reference", and has no Kings & Prophets chart, Weights & Measures converter or Reference audio) and cross-device Sync (`SYNC_LIVE = False`; live `index.html` has no `cts-sync` or `tts_sync_prompt` code). `preview/index.html` unchanged.
- **Tests:** `tools/seo_geo_test.py` local live-vs-staging comparison now drops only the staging-only Reference hub (`TTS_NO_REFERENCE`) once Tab 5 is live, and ignores the audio cache-buster `AU_VER`, which differs only because the staging-only Reference overview audio is in `preview/audio/manifest.json`.
- **Files:** `tools/build_preview.py`, rebuilt `index.html`, `tools/seo_geo_test.py`, `CHANGELOG.md`. `preview/index.html`, `llms.txt`, `llms-full.txt` and `robots.txt` unchanged.
- **Google Drive:** not touched in this release.

### 06:16 PM CST: STAGING: Sync moved out of the header + smart Sync prompt on visit 1 and visit 3 (staging only)
- **Placement (John [t225u]–[t226u]):** the header no longer has a Sync button (it stays clean, as on live; `tools/sync.js` removes the header button at load). The prominent **Sync progress** pill (warm amber border and soft tint when signed out; green-dot **Synced** pill when signed in) now sits on the Tab 1 Progress Card next to Export / Import / Reset. On **Start Here**, a quiet underlined link right below **Begin with Era 1 →** reads *Returning reader? Sync your progress* (signed in: green-dot *Progress synced*) and opens the Sync dialog.
- **Smart prompt (John [t223u]–[t224u]):** once a visitor has engaged with reading on **1. Timeline & Reading Plan**, a benefit-first dialog offers to save progress across devices. It triggers on the first of: a reading block status button (Reading now / Done), closing the **Read here** reader, or 20 s after the first lesson / era / block interaction on Tab 1. It never appears on Start Here, never over the open reader, never while any audio is playing (it waits until the reader closes or audio pauses/ends), and never while another tab is showing.
- **Cadence:** visits are counted once per browser session in `tts_sync_prompt_state` (guarded by `sessionStorage` `tts_sync_visit_counted`). Visit 1 may prompt; visit 2 is skipped; visit 3 may prompt once more after one dismissal; after a second dismissal it never auto-prompts again on that browser. **Not now**, ×, Escape and backdrop click close it without an email and count as a dismissal. It never auto-prompts a signed-in visitor, or anyone who opened or submitted Sync manually. The Tab 1 pill and Start Here link always open the dialog.
- **Prompt copy:** title “Save your reading progress across devices”; body “You’re making real progress—want to keep your place across your phone, tablet, and computer? …”; email field, optional unchecked updates checkbox, **Send sign-in link** + **Not now**; privacy line “Your email is used only to send your sign-in link and sync your progress—never sold or shared. Any personal Groq key stays strictly in this browser.” Manual opens keep the original “Sync across devices” wording.
- **Gate:** `SYNC_LIVE = False`; live `index.html` untouched.
- **Files:** `tools/sync.js`, `tools/sync.css`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff.

### 05:06 PM CST: STAGING: optional cross-device progress sync (Supabase email sign-in link) + 6-day keep-alive (staging only)
- **Change (John [t213u]–[t216u] "Lets do Supabase and you set up a ping every 6 days"):** a **Sync** button in the header (green dot when signed in) and a **Sync across devices** button next to Export / Import in the Tab 1 progress box open an accessible dialog (`role="dialog"`, `aria-modal`, Escape / close / backdrop close, focus trap, focus returns to the trigger). Signed out: 1-click email sign-in link (no password), optional unchecked updates checkbox, privacy line. Signed in: email, sync status + last synced time, Sync now, updates checkbox (`updates_opt_in`), Sign out (progress stays in the browser).
- **What syncs:** reading state (`theology_studio_state_v2`), reader progress (`tts-reader-progress-v1`), reader font (`tts-reader-font-v1`), audio preferences (`tts-audio-v1`) and canon (`cts-canon-v1`). The personal Groq key (`tts_groq_key`) is never read or sent. Merge on sign-in keeps every Done block from both sides, the furthest reader position per block, and the newer canon / audio / font / selected era (per-field timestamps in `cts-sync-meta-v1`); changes auto-sync with a 1.5 s debounce, re-pull when the tab becomes visible, and fall back silently to local storage when offline.
- **Backend:** Supabase project `theology-timeline-studio` (`ymfiguujvopxzylttafd`, us-east-1, Free tier, $0). `public.user_progress` (RLS, own row only, `authenticated` only; `anon` gets 401) and `public.health_check` (one row, read-only to `anon`). Security and performance advisors: 0 findings. Only the publishable key is in the page; supabase-js 2.49.4 is pinned with SRI and downloaded only when Sync is opened or a session exists.
- **Keep-alive:** `.github/workflows/supabase-keepalive.yml` reads `health_check` every 6 days (`0 14 */6 * *`, 8:00 AM CST) and on demand; disable it once there is regular weekly signed-in traffic.
- **Gate:** `SYNC_LIVE = False` in `tools/build_preview.py` (`TTS_NO_SYNC=1` builds staging without it; `tools/seo_geo_test.py` uses it for the live-vs-staging comparison). Before a live release, add the Supabase Auth Site URL / redirect URLs and custom SMTP (the built-in sender only mails project team members, about 2 emails an hour).
- **Tests (local staging):** Sync Playwright check 46/46 (1280 px + 390 px, open/close, Escape, focus return, axe-core 0 violations) and signed-in mock check 32/32 (merge, debounce, opt-in, sign-out, axe 0 on signed-in dialog); `tools/ui_test.py` 0 errors; `tools/canon_test.py` all pass; `tools/reader_test.py` 286/293 (the same pre-existing muted-link colour expectation and Era 6 390 px overflow, unrelated to sync); staging built with `TTS_NO_SYNC=1` is byte-identical to the previous `preview/index.html`.
- **Files:** `tools/sync.js`, `tools/sync.css`, `tools/build_preview.py`, `.github/workflows/supabase-keepalive.yml`, `tools/seo_geo_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff.

### 12:38 PM CST: LIVE RELEASE: BSB human audio credit line notes occasional phrasing variation
- **Change (John [pt207u] "The phrasing looks good, published that."):** the muted credit-line note staged at 11:56 AM CST (`4759da1`) is now on the live page. The line under the in-site reader's BSB human audio bar reads "Human audio: Berean Standard Bible, Public Domain · Occasional phrasing may vary slightly from the updated text."
- **Stays staging-only:** the Tab 5 / 5. Reference work. `GLOSSARY_TAB_LIVE = False` and `REFERENCE_HUB_LIVE = False` are unchanged, so live `index.html` still has no `view-glossary` tab or Reference hub.
- **Files:** rebuilt `index.html`, `CHANGELOG.md`. `preview/index.html` unchanged.
- **Google Drive:** not touched in this release.

### 11:56 AM CST: STAGING: BSB human audio credit line notes occasional phrasing variation (staging only)
- **Change (John [pt206u] "Yes, do this"):** the muted credit line under the in-site reader's BSB human audio bar now reads "Human audio: Berean Standard Bible, Public Domain · Occasional phrasing may vary slightly from the updated text." The human narrator recordings (Jordan Gilbert, Barry Hays, Bob Souer) can differ slightly from the current BSB text, which has been revised since they were recorded.
- **Tests (local staging):** `tools/audio_test.py` 220/221, the only failure being the known pre-existing 390 px Era 6 Gospel harmony overflow (`scrollWidth` 606); all three BSB audio bar credit-line checks pass. `tools/ui_test.py` passed with 0 errors.
- **Files:** `tools/audio.js`, `tools/audio_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff and no `*_LIVE` flags changed.

### 10:32 AM CST: LIVE RELEASE: Start Here order flipped, "Your canon" now above "How to use this studio"
- **Change (John [pt201u] "ok, publish the Your canon & How to use this studio flip"):** the Start Here order staged at 10:22 AM CST (`3f3f135`) is now on the live page (`START_ORDER_LIVE = True`). Inside `#view-start`, the **Your canon** picker (`#canonPickStartWrap`) and the **Choose your canon, then begin.** + **Begin with Era 1 →** block (`.canon-begin`) sit directly above the amber **How to use this studio** box, so the top **Choose Your Canon & Begin ↓** CTA lands on the picker right after the three primer cards, and step 1 ("Pick a pace below") sits just above the Pacing Guide.
- **Stays staging-only:** Tab 5 is not on the live page. `GLOSSARY_TAB_LIVE = False` (5. Glossary & Maps) and `REFERENCE_HUB_LIVE = False` (5. Reference) are unchanged; live `index.html` still has the Glossary and Maps & Places cards inside Start Here and no `view-glossary` tab. `preview/index.html` unchanged.
- **Files:** `tools/build_preview.py`, rebuilt `index.html`, `CHANGELOG.md`.
- **Google Drive:** not touched in this release.

### 10:31 AM CST: STAGING: Tab 5 becomes "5. Reference" (Kings & Prophets, Weights, Measures & Money, Reference audio, AI and cross-links; staging only)
- **Change (John [pt200u] "I like this, start building it. Ensure that all tools within the site connect to this new piece"):** new module `tools/reference_hub.py`, applied by `tools/build_preview.py` behind `REFERENCE_HUB_LIVE = False` (staging only; needs the Tab 5 block; `TTS_NO_REFERENCE=1` or `TTS_NO_GLOSSARY_TAB=1` builds staging without it). Tab 5 keeps `data-tab="glossary"` (saved-tab compatible) and is renamed **5. Reference**:
  - header card with the Brian & Emma **Reference overview** Listen button, four jump pills (**Glossary**, **Maps & Places**, **Kings & Prophets**, **Weights & Measures**; scroll to just below the sticky tab bar and move focus), and Study Guide AI quick-ask chips;
  - **Kings & Prophets** (`#refKings`): United Monarchy (3), Israel (19 kings), Judah (20 rulers incl. Athaliah) and Exile & Return (9 prophets / governors), with approximate Thiele-style BCE dates, Scripture's evaluation (did right / did evil / mixed / no evaluation given), prophets of the day, NLT Bible Gateway links, aria-pressed filters (All / United Monarchy / Israel / Judah / Exile & Return), Era 3/4/5 badges that open the era in Tab 1, and a balanced note on why reign dates differ (accession vs. non-accession reckoning, co-regencies, Thiele ~931/930 vs. Albright ~922 BCE);
  - **Biblical Weights, Measures & Money** (`#refMeasures`): Length, Volume, Weight and Money tables (scholarly approximations, 1–2 NLT passages per row), aria-pressed category filters, keyboard-scrollable table regions, and a Quick Converter with an `aria-live` output (US, metric, days' wages);
  - **AI:** Reference rows are indexed in the Study Guide AI instant search (and so sent as context to `/api/study-chat`); chips switch to 3. Seminar Tutor, fill and focus the question; the Grok/ChatGPT/Claude prompt and the copied seminar prompt mention the 5. Reference tab. `api/study-chat.js` unchanged (no Vercel redeploy needed);
  - **Cross-references:** "Kings & Prophets chart →" on Eras 3–5 and "Weights, Measures & Money →" on Eras 1 and 3–6; a Tab 5 card in 4. How to Use; see-also links on the Glossary and Maps & Places cards.
- **Audio:** `tools/audio_build_extra.py` adds the section `reference` (text `REFERENCE_PARAS` in `tools/reference_hub.py`, same edge-tts voices and mastering): `preview/audio/reference-brian.mp3` and `reference-emma.mp3` (43.2 s each), registered in `preview/audio/manifest.json` (new AU_VER). `tools/audio_test.py` expects 5 sections.
- **Files:** `tools/reference_hub.py`, `tools/build_preview.py`, `tools/audio_build_extra.py`, `tools/audio_test.py`, `preview/audio/` (2 MP3s + manifest), rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff and a `--live` rebuild is byte-identical. No IndexNow ping; Google Drive and Vercel not touched.

### 10:22 AM CST: STAGING: Start Here order flipped, "Your canon" now above "How to use this studio" (staging only)
- **Change (John [pt199u] "make this change"):** inside `#view-start`, the **Your canon** picker (`#canonPickStartWrap`) and the **Choose your canon, then begin.** + **Begin with Era 1 →** block (`.canon-begin`) moved directly above the amber **How to use this studio** box. Start Here now reads: Welcome + intro + **Choose Your Canon & Begin ↓** → three primer cards → **Your canon** + **Begin with Era 1 →** → **How to use this studio** → **Pacing Guide** → **Ready to start?** The moved blocks keep their `mt-4` spacing. Gated by the new `START_ORDER_LIVE = False` in `tools/build_preview.py` (staging only; `TTS_NO_START_ORDER=1` builds staging without it). Live `index.html` unchanged.
- **Tests:** `tools/canon_test.py` expects the picker before "How to use this studio" on staging (or once `START_ORDER_LIVE = True`) and the old order on live; `tools/seo_geo_test.py` builds its staging-vs-live comparison without the flip while it is staging-only.
- **Files:** `tools/build_preview.py`, `tools/canon_test.py`, `tools/seo_geo_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.

### 9:54 AM CST: STAGING: new Tab 5 "Glossary & Maps" (staging only)
- **Change (John [pt197u] "move it to Glossary & Maps to a #5 tab for now"):** the **Glossary** and **Maps & Places** cards moved out of Start Here into a new sixth tab, **5. Glossary & Maps** (`#tab-glossary` / `#view-glossary`, `data-tab="glossary"`), placed right after "4. How to Use". The new tab opens with a short intro card (Reference · Glossary & Maps) and a "Back to 1. Timeline & Reading Plan" button; the two cards keep their ids (`#glossaryList`, `#mapLinks`), so the existing renderer fills them unchanged. Start Here now ends with the Pacing Guide and the **Ready to start?** card (24 px gap). Tab switching, arrow/Home/End keys, `aria-selected`/`aria-controls` and the saved active tab all use the shared tab code; `glossary` was added to the saved-tab whitelist. Gated by `GLOSSARY_TAB_LIVE = False` in `tools/build_preview.py` (staging only; `TTS_NO_GLOSSARY_TAB=1` builds staging without it).
- **Tests:** `tools/seo_geo_test.py` now also visits the Glossary tab when present, builds its staging-vs-live comparison without Tab 5 while it is staging-only, and recognises the staging banner when it is an `<aside>` (the a11y fix). Other tests unchanged (none expected 5 tabs or Glossary inside Start Here).
- **Verification:** axe-core 0 violations and 0 horizontal overflow on all six tabs at 1280×800, 390×844 and 320×568; ui_test, canon_test, seo_geo_test and live_test pass on local and published staging.
- **Files:** `tools/build_preview.py`, `tools/seo_geo_test.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff. No IndexNow ping, Google Drive not touched.

### 9:21 AM CST: LIVE RELEASE: WCAG 2.1 AA accessibility fixes for all 26 audit findings
- **Change (John [pt195u] "publish changes"):** the 26 WCAG 2.1 AA accessibility fixes staged at 8:37 AM CST (commits `d4d3cfc`, `62fbe3c`) and the follow-up at 8:42 AM CST (`b4a152c`) are now on the live page (`A11Y_FIXES_LIVE = True`):
  - **Serious (10):** "Reading now" button text #1c1917 on amber (8.1:1); "Done" button on #047857 and ACTIVE era badge on #b45309, both with white text; placeholders #57534e; the follow-up darker muted "Or read on" links (#57534e) on tinted reading cards; global focus ring #1c1917 on light surfaces (#F7931A kept on the dark header, tab bar, dark panels and banner); accessible names match visible labels for Read here, playback speed, A−/A+, Next passage and Previous/Next era buttons; selected-state ARIA (aria-pressed) on era cards, Red Thread pills, seminar pills and tradition tabs; reader passage text and the Pacing Guide / Gospel harmony tables are keyboard-focusable scroll regions; Key Word Study list markup.
  - **Moderate (11):** era-card dates and counts stone-600; Era 6 dash stone-500 with an sr-only "not recorded"; header Report link hover #FFB454; form control borders #78716c (light) / #a8a29e (dark); role="group" on the legend and example chips; toast role="status" aria-live="polite"; Import panel reflows at 320 px; tab bar inside a nav landmark; reader head/foot no longer banner/contentinfo; "Think it through" parts are groups, not repeated regions; audio seek sliders have aria-valuetext and a 24 px hit area.
  - **Minor (5):** "Skip to main content" link; progress fill amber-700; 24 px minimum height for small links; global prefers-reduced-motion rule; visually hidden "(opens in a new tab)" on new-tab links.
- **Files:** `tools/build_preview.py`, rebuilt `index.html` (`preview/index.html` rebuilt, content unchanged), `CHANGELOG.md`.
- **Google Drive:** not touched in this release.

### 8:37 AM CST: STAGING: WCAG 2.1 AA accessibility fixes for the 26 audit findings (staging only)
- **Change (John [pt194u] "fix them in priority of severeness"):** all fixes live in one module, `tools/a11y_fixes.py`, applied by `tools/build_preview.py` behind `A11Y_FIXES_LIVE = False` (staging only). Worked in severity order:
  - **Serious (10):** "Reading now" button text #1c1917 on amber (8.1:1); "Done" button and ACTIVE era badge on emerald-700 #047857 / amber-700 #b45309 with white text; placeholders #57534e; global focus ring #1c1917 (orange #F7931A kept on the dark header, tab bar, dark panels and banner); label-in-name for Read here, playback speed, A−/A+, Next passage and Previous/Next era buttons; aria-pressed on era cards, Red Thread pills, seminar pills and tradition tabs; reader passage text and the Pacing Guide / Gospel harmony tables are keyboard-focusable regions; Key Word Study lists contain only list items.
  - **Moderate (11):** era-card dates and counts stone-600; Era 6 dash stone-500 with an sr-only "not recorded"; header Report link hover #FFB454; form control borders #78716c (light) / #a8a29e (dark); role="group" on the legend and example chips; toast role="status" aria-live="polite"; Import panel reflows at 320 px; tab bar inside a nav landmark; reader head/foot no longer banner/contentinfo; "Think it through" parts are groups, not repeated regions; audio seek sliders have aria-valuetext ("0:43 of 1:27") and a 24 px hit area.
  - **Minor (5):** "Skip to main content" link; progress fill amber-700; 24 px minimum height for small links; global prefers-reduced-motion rule and all smooth scrolls honour it; visually hidden "(opens in a new tab)" on new-tab links.
- **Verification (local staging):** axe-core 4.14.1 (wcag2a/aa, wcag21a/aa, best-practice) at 1280×800, 390×844, 320×568: 0 violations; custom focus-ring, dialog, live-region and reflow checks pass. Not added: a page footer landmark (a design call; not a WCAG requirement).
- **Files:** `tools/a11y_fixes.py`, `tools/build_preview.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff. No IndexNow ping, Google Drive not touched.

## 2026-12-11

### 10:31 PM CST: LIVE RELEASE: prominent Start Here CTAs, Option 2 canon-first anchor flow (mobile + desktop)
- **Change (John [pt191u] "Number 2 and apply to desktop as well"; published straight to live per the steering update [t192u]):** the three prominent Start Here call-to-action buttons staged at 10:20 PM CST are now on the live page (`START_CTA_LIVE = True`): **Choose Your Canon & Begin ↓** under the Welcome block (smooth-scrolls to the **Your canon** picker below the sticky tab bar, with "Defaults to Protestant (66 books)."), the orange **Begin with Era 1 →** under the canon picker, and a **Ready to start?** card at the bottom of Start Here with **Begin with Era 1 →** and **Change canon ↑**.
- **Files:** `tools/build_preview.py`, rebuilt `index.html` (`preview/index.html` unchanged), `CHANGELOG.md`.
- **Google Drive:** not touched in this release.

### 10:20 PM CST: STAGING: prominent Start Here CTAs, Option 2 canon-first anchor flow (staging only)
- **Change (John [pt190u] asked for more prominent Start Here CTAs on mobile; chose [pt191u] "Number 2 and apply to desktop as well"):** three prominent call-to-action buttons on the Start Here tab, on mobile and desktop, all using one explicit CSS class `.tts-cta-btn` (Bitcoin orange `#F7931A` background, `#1c1917` bold text, 48 px tall, rounded 0.75rem, `#c26a08` border, full width on mobile, inline on screens 640 px and wider, dark 3 px `:focus-visible` outline):
  1. Right under the Welcome block and above the three primer cards: **Choose Your Canon & Begin ↓**, with the caption "Defaults to Protestant (66 books)." It smooth-scrolls to the **Your canon** picker, stopping with the top of the picker below the sticky tab bar (the sticky bar height is measured in JavaScript, plus `scroll-margin-top`), and moves keyboard focus to the canon select.
  2. Under the **Your canon** picker: the existing **Begin with Era 1 →** button is restyled from the small black pill to the prominent orange button (same `data-goto-tab="timeline"` and `.guide-jump-btn`, so it still opens Tab 1).
  3. At the bottom of Start Here, below Glossary and Maps & Places: a **Ready to start?** card with **Begin with Era 1 →** and a secondary **Change canon ↑** button that scrolls back to the canon picker.
- **Files:** `tools/build_preview.py` (`START_CTA_LIVE = False`), rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff.

### 9:38 PM CST: LIVE RELEASE: square-crop-safe social card (og-image.png) with cache-busting `?v=2`
- **Change (John [pt188u] reported Facebook's mobile preview centre-cropping the wide card; approved [pt189u] "Yep, go ahead"):** `og-image.png` is replaced by the redesigned 1200×630 card. It keeps the same `#4A4A4A` background, the Bitcoin-orange (`#F7931A`) open-book icon, the white Newsreader title and the light-grey Inter subtitle and domain, but arranges them as a centred vertical stack (icon, "Theology" / "Timeline" / "Studio", "Free Chronological Bible Study" / "Creation to Revelation", theologytimeline.com). All content sits inside the centre 540×540 safe zone, so Facebook mobile's 630×630 centre square crop shows the whole card with at least 64px of margin on every side.
- **Cache-busting:** `og:image`, `twitter:image` and the WebSite JSON-LD `image` now point to `https://theologytimeline.com/og-image.png?v=2`, so Facebook and other scrapers fetch the new card instead of a cached copy. The `og:image:alt` / `twitter:image:alt` text now says the icon is "above the site name" (it was "beside").
- **Files:** `og-image.png`, `tools/build_preview.py`, `tools/seo_geo.py`, `tools/seo_geo_test.py` (its exact `og-image.png` assertions now expect `og-image.png?v=2`), rebuilt `index.html` and `preview/index.html`, `CHANGELOG.md`.
- **Google Drive:** not touched in this release.

### 9:17 PM CST: LIVE RELEASE: automatic cache-busting for the audio manifest and studio MP3s
- **Change (John [pt182u] "no it was only audio and yes add the auto cache-busting"; published straight to live per John [t183u]):** the Start Here welcome audio had stopped early for a returning visitor because the browser kept an older cached `audio/manifest.json` (with the previous 48 s welcome end time). Each build now bakes `AU_VER`, the first 8 hex characters of the SHA-256 of that build's `manifest.json` (`audio/manifest.json` for live, `preview/audio/manifest.json` for staging), into the page as `const AU_VER = '15255ac0';`. The audio player requests `audio/manifest.json?v=<AU_VER>` and every studio MP3 as `audio/<file>.mp3?v=<AU_VER>`, so a changed manifest or clip is always fetched fresh. The same-file check that avoids reloading the loaded MP3 on pause/resume, seeking and segment switches compares against the versioned URL. External URLs (the human BSB audio on openbible.com) are not changed.
- **Tests:** `tools/audio_test.py` file-name checks on `AU.el.src` now ignore a trailing `?v=` query.
- **Files:** `tools/audio.js`, `tools/build_preview.py`, `tools/audio_test.py`, rebuilt `index.html` and `preview/index.html`, `CHANGELOG.md`. The MP3s and both `manifest.json` files are unchanged.
- **Google Drive:** not touched in this release.

### 8:57 PM CST: LIVE RELEASE: Start Here Welcome block + revised Brian & Emma welcome audio + focus-outline fix
- **Release (John [pt180u] "publish"):** three approved staging changes are now on the live site (https://theologytimeline.com/).
  - **Start Here Welcome block** (`#startIntro`, staging `5259299`, `23d9f12`): the revised two-paragraph welcome, the same text Brian and Emma speak, is shown as the first text in Start Here, directly under the Listen button and above the three primer cards, styled in the site's light green with a darker green outline (`border-emerald-200 bg-emerald-50 text-emerald-950`). `WELCOME_INTRO_LIVE = True` in `tools/build_preview.py`.
  - **Welcome audio** (staging `27ec400`): `audio/welcome-brian.mp3` (55.6 s) and `audio/welcome-emma.mp3` (56.3 s) copied byte-for-byte from `preview/audio/`, with the matching `audio/manifest.json`.
  - **Focus outline** (staging `1bd41a9`): `.ws-title:focus` (Key Word Studies) and `.qp-legend:focus` (practice quiz) now use `outline: none`, so the orange box no longer appears after "Show two more"; keyboard and screen-reader focus still moves.
- **Files:** `audio/welcome-brian.mp3`, `audio/welcome-emma.mp3`, `audio/manifest.json`, `tools/build_preview.py`, rebuilt `index.html`, `CHANGELOG.md` (`preview/index.html` unchanged).
- **Google Drive:** not touched in this release.

### 8:53 PM CST: STAGING: Start Here welcome block styled light green with a darker green outline (staging only)
- **Change (John [pt179u] "color the Welcome block the light green with darker green outline that is used throughout the site"):** `#startIntro` in Start Here now uses the site's light-green callout colours: `border border-emerald-200 bg-emerald-50` with `text-emerald-950` (the same pairing as the Protestant Canon summary box in the Seminar Tutor and the Protestant Canon badges). It was `border-stone-200/80 bg-stone-50/50 text-stone-700`. Layout, spacing and wording are unchanged.
- **Files:** `tools/build_preview.py`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` and `audio/` have zero diff (`WELCOME_INTRO_LIVE = False`).

### 8:47 PM CST: STAGING: revised Start Here welcome, shown as the first text in Start Here, with matching Brian & Emma audio (staging only)
- **Change (John [t177u], approved [pt178u] "Awesome! lets get it in staging."):** the Start Here welcome no longer opens like the "What the Bible is" card and then moves to usage steps. It now introduces the studio and sums up what it offers for reading the Bible in chronological order. The same two paragraphs are shown as the first text in Start Here, directly under the Listen button (`#ttsAuWelcome`) and above the three primer cards (What the Bible is / How it is organized / Reading a reference), so readers can read along.
- **Single source of truth:** `WELCOME_PARAS` (the two paragraphs) and `WELCOME = ' '.join(WELCOME_PARAS)` in `tools/audio_build_extra.py`; `tools/build_preview.py` imports `WELCOME_PARAS` for the on-page block (`#startIntro`), so the screen text and the narration cannot drift apart.
- **Flag:** `WELCOME_INTRO_LIVE = False` in `tools/build_preview.py` (staging only; a `--live` build does not include the block).
- **Audio:** only the welcome narration was regenerated (`python3 tools/audio_build_extra.py --only=welcome`): `preview/audio/welcome-brian.mp3` (55.6 s, was 48.0 s) and `preview/audio/welcome-emma.mp3` (56.3 s, was 46.6 s). In `preview/audio/manifest.json` only the welcome durations and sizes changed; the 9 era entries and the words, threads and lenses sections are unchanged.
- **Files:** `tools/audio_build_extra.py`, `tools/build_preview.py`, `preview/audio/welcome-brian.mp3`, `preview/audio/welcome-emma.mp3`, `preview/audio/manifest.json`, rebuilt `preview/index.html`, `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` and `audio/` have zero diff. Google Drive not touched.

### 8:27 PM CST: STAGING: no orange outline on the new first word in Key Word Studies or the new first question in Practice Quiz (staging only)
- **Change (John reported [t174u], approved [t175u] "yes"):** after clicking "Show two more", keyboard/screen-reader focus still moves to the new first card (`tabindex="-1"` and `.focus()` unchanged), but the orange focus box that made the heading look clickable is gone. In `tools/gd.css`: `.ws-title:focus` and `.qp-legend:focus` changed from `outline: 3px solid #f59e0b; outline-offset: 2px;` to `outline: none;`. Focus rings on interactive controls (`button`, `a`, `select`, `textarea`, `.sai-q`) are unchanged.
- **Files:** `tools/gd.css`, rebuilt `preview/index.html` (`python3 tools/build_preview.py`), `CHANGELOG.md`.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff.

### 8:14 PM CST: LIVE RELEASE: Audio Reader (Brian & Emma + human BSB Scripture audio), era card order, and the 3-tier Study Guide AI are live
- **Approved by John ([pt173u] "looks good, lets publish").** Live page: https://theologytimeline.com/ (`index.html`, rebuilt with `python3 tools/build_preview.py --live`).
- **Flags (`tools/build_preview.py`):** `AUDIO_LIVE = True`, `ERA_CARD_ORDER_LIVE = True`, `AI_CHAT_LIVE = True` (already live: `SITE_ICON_LIVE`, `ERA_NAV_LIVE`, `READER_LIVE`, `MOBILE_FIX_LIVE`, `SEO_GEO_LIVE`).
- **Live assets:** the 33 files of `preview/audio/` (`manifest.json` + 32 MP3s; paths in the manifest are relative, `audio/...`, so they resolve to `/audio/...` on live) copied byte for byte to `audio/`; `preview/study-ai/qa-bank.json` copied to `study-ai/qa-bank.json` (`tools/study_ai.js` fetches `study-ai/qa-bank.json` relative to the page). The Study Guide AI relay (Vercel `api/study-chat.js`) already allows the `https://theologytimeline.com` origin.
- **Live page:** identical to staging except the staging title prefix, `noindex` and staging banner, which the live page does not have. Live now shows the Era Lesson audio bar and Listen buttons, the human BSB audio bar in the reader, Core Theological Turning Points above What You Might Miss on all 9 era cards, and the Study Guide AI panel.
- **Tests:** `tools/audio_test.py` and `tools/study_ai_test.py` now check that the live page HAS the audio player (and serves the same `audio/manifest.json`) and the Study Guide AI (and serves `study-ai/qa-bank.json`). `tools/README.md` updated.
- **Commits (≤4 files each, pushed together to `main`):** [`cf57668`](https://github.com/Johnquinby79/chronological-theology-studio/commit/cf57668), [`759650f`](https://github.com/Johnquinby79/chronological-theology-studio/commit/759650f), [`cc029bf`](https://github.com/Johnquinby79/chronological-theology-studio/commit/cc029bf), [`eda1c45`](https://github.com/Johnquinby79/chronological-theology-studio/commit/eda1c45), [`27d82d6`](https://github.com/Johnquinby79/chronological-theology-studio/commit/27d82d6), [`f31685b`](https://github.com/Johnquinby79/chronological-theology-studio/commit/f31685b), [`fc5fcda`](https://github.com/Johnquinby79/chronological-theology-studio/commit/fc5fcda), [`0e596d3`](https://github.com/Johnquinby79/chronological-theology-studio/commit/0e596d3), [`6d9709e`](https://github.com/Johnquinby79/chronological-theology-studio/commit/6d9709e), [`acb5cb0`](https://github.com/Johnquinby79/chronological-theology-studio/commit/acb5cb0), [`a89d3a4`](https://github.com/Johnquinby79/chronological-theology-studio/commit/a89d3a4), and this commit (`index.html`, `CHANGELOG.md`).

### 8:03 PM CST: STAGING: Study Guide AI "How it works" no longer mentions a Groq key (staging only)
- **Change (John [t170u]):** in the Study Guide AI panel's **How it works:** note, item 3 now reads "**Take it further** in another AI assistant." (was "...in another AI assistant, or use your own free Groq key."). The "Bring your own free Groq API key" option itself is unchanged.
- **Files:** `tools/study_ai.html`, rebuilt `preview/index.html`. `tools/study_ai_test.py` has no assertion on that fragment and is unchanged.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff (`AI_CHAT_LIVE = False`, `AUDIO_LIVE = False`, `ERA_CARD_ORDER_LIVE = False`).

### 7:55 PM CST: STAGING: Core Theological Turning Points moved up on every era card; Era Lesson audio now also speaks Ruling Powers & Setting and the Turning Points (staging only)
- **Era cards (John [pt171u]):** on all 9 era cards (Eras 1-8 and the 400-Year Bridge; one shared template) **Core Theological Turning Points** now sits directly under **Historical & Cultural Backdrop** and above **What You Might Miss (Chronology & Method Note)**. Card order: overview, Listen to Era Lesson, Historical & Cultural Backdrop, Core Theological Turning Points, What You Might Miss, buttons. On-screen text is unchanged. Gated by `ERA_CARD_ORDER_LIVE = False` in `tools/build_preview.py` (staging only).
- **Audio (John [pt171u], [pt172u]):** Brian and Emma's Era Lesson (all 9 eras) now speaks, after the title and dates, the **Ruling Powers & Setting** line ("Ruling powers and setting: ..."), then the overview and Historical & Cultural Backdrop as before, then "Core theological turning points." and each bullet. Spoken copy only (`tools/audio_build.py`: `load_eras()` reads `empires` and `theologicalAnchors`; `era_text()`; "→" is spoken "then" and " / " "or"). The English-locked "the first era" ... "the eighth era" wording is intact.
- **Regenerated:** only the 18 Era Lesson clips (9 eras x Brian and Emma); the 114 cached block-guide clips were reused unchanged, and welcome, words, threads and lenses audio and their manifest entries are untouched. Each Era Lesson grew by about 32 to 46 seconds; every block guide's start/end in `manifest.json` shifted by that amount.
- **Commits (pushed together to `main`):** [`7fd5ae3`](https://github.com/Johnquinby79/chronological-theology-studio/commit/7fd5ae3), [`a63c2f0`](https://github.com/Johnquinby79/chronological-theology-studio/commit/a63c2f0), [`756cfcc`](https://github.com/Johnquinby79/chronological-theology-studio/commit/756cfcc), [`5c5d61e`](https://github.com/Johnquinby79/chronological-theology-studio/commit/5c5d61e), [`9b2b8d2`](https://github.com/Johnquinby79/chronological-theology-studio/commit/9b2b8d2) (MP3 batches of 4, then the build scripts and `preview/index.html`), plus the final commit with `CHANGELOG.md`, `manifest.json` and the last two MP3s.
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff (`AUDIO_LIVE = False`, `AI_CHAT_LIVE = False`, `ERA_CARD_ORDER_LIVE = False`).

### 7:40 PM CST: STAGING: "Era 1" to "Era 8" no longer read in Spanish in the audio (staging only)
- **Cause:** Brian and Emma are Microsoft Multilingual voices; a standalone "Era 1." was auto-detected as Spanish and read "Era uno", "Era dos", and so on.
- **Fix (spoken copy only, in `tools/audio_build.py` `speak()`, used by both build scripts):** "Era N" is spoken "the <ordinal> era" ("The first era. Beginnings and Patriarchs."), and "Era N and M" / "Era N & M" "the <ordinal> and <ordinal> eras". Tested for Brian and Emma, Eras 1 to 8, against "Era one", "Biblical Era one", "Era number one" and "This is the first era" with a local faster-whisper transcription; "The first era" was clean for every era and both voices. The on-screen text is unchanged.
- **Regenerated (only changed text; cached clips reused):** era-1..5 and era-7..9 lesson MP3s for both voices (the 400-Year Bridge file era-6 had no "Era N" and is unchanged), plus welcome, words-1..4, threads and lenses for both voices (30 MP3s) and `preview/audio/manifest.json`. Staging audio total about 140.2 MB.
- **Commits (pushed together to `main`):** [`5de3232`](https://github.com/Johnquinby79/chronological-theology-studio/commit/5de3232), [`70bb4a5`](https://github.com/Johnquinby79/chronological-theology-studio/commit/70bb4a5), [`01c397a`](https://github.com/Johnquinby79/chronological-theology-studio/commit/01c397a), [`1668f8f`](https://github.com/Johnquinby79/chronological-theology-studio/commit/1668f8f), [`849029a`](https://github.com/Johnquinby79/chronological-theology-studio/commit/849029a), [`3b0044b`](https://github.com/Johnquinby79/chronological-theology-studio/commit/3b0044b), [`06b858d`](https://github.com/Johnquinby79/chronological-theology-studio/commit/06b858d), [`fe0d100`](https://github.com/Johnquinby79/chronological-theology-studio/commit/fe0d100).
- **Live (https://theologytimeline.com/):** untouched; `index.html` has zero diff (`AUDIO_LIVE` stays `False`).

### 7:00 PM CST: STAGING: results for the Study Guide AI (staging only)
- **Commits (pushed together to `main` at 6:55 PM CST):** [`4d67060`](https://github.com/Johnquinby79/chronological-theology-studio/commit/4d67060) (relay, `vercel.json`, Q&A bank; 3 files), [`6d18762`](https://github.com/Johnquinby79/chronological-theology-studio/commit/6d18762) (panel HTML/JS/CSS, `tools/build_preview.py`; 4 files), [`920906d`](https://github.com/Johnquinby79/chronological-theology-studio/commit/920906d) (rebuilt preview, `tools/study_ai_test.py`, CHANGELOG; 3 files), then this commit (CHANGELOG).
- **Vercel:** team `team_5kCx0yx8NVYxZ2U2RsB5UqLG` (johnquinby79's projects, Hobby), project `prj_Q0lw6NzqjQhvIYeEw5etXtAS7z6i`, production https://chronological-theology-studio.vercel.app/api/study-chat (deployment `dpl_7pvrU8KWrMJEorNrrvBayVSj3FUg`, READY). Env vars still to add: `GROQ_API_KEY` (live answers), `GITHUB_LOG_TOKEN` (Q&A log), optional `IP_HASH_SALT`.
- **Deployed staging (https://theologytimeline.com/preview/):** study_ai_test 90/90 (relay `NOT_CONFIGURED` as expected until `GROQ_API_KEY` is set), reader_test 296/296, audio_test 215/215, ui_test no errors, canon_test ALL PASS, live_test 46/46, words_test 620/620, seo_geo_test 71/71.
- **Live (https://theologytimeline.com/):** untouched; `index.html` served byte-identical to the repo and has no Study Guide AI.

### 6:53 PM CST: STAGING: Study Guide AI replaces the Live Chat Companion (staging only, `/preview/`; `AI_CHAT_LIVE = False`; John chose Choice 2 [pt153u])
- **Panel (Seminar Tutor tab, where the copy-paste Live Chat Companion was):** one question box with the Era / Reading Block pickers and the reader's canon setting shared by three tiers, in the same ink-and-gold card style; works at 390 px.
- **Tier 1, instant and free:** in-browser search of the page's own verified content (era overviews and reading blocks, 109 Key Word Studies, 5 Red Threads, Tradition Perspectives and seminar insights, Go Deeper statements) plus 20 pre-written, Scripture-checked answers in `preview/study-ai/qa-bank.json` covering all 9 eras, canon differences (Protestant, Catholic, Orthodox, Ethiopian), a word study, the Red Threads and tradition views. Follows the canon setting (hidden books' readings drop out), tags Deuterocanonical / Extra-Canonical, links verses to Bible Gateway (NLT; NRSVUE for deuterocanonical books) and has "Go to this section" jumps.
- **Tier 2, live Study Guide AI:** `api/study-chat.js` (no dependencies) on Vercel (project `chronological-theology-studio`, https://chronological-theology-studio.vercel.app/api/study-chat), deployed directly because the Vercel GitHub app is not installed on the repo. Scripture-grounded, non-denominational system prompt; off-topic questions get one neutral sentence; Groq models tried in order `openai/gpt-oss-120b`, `qwen/qwen3.8-27b`, `openai/gpt-oss-20b`, `llama-3.3-70b-versatile`; 15 live questions a day per anonymized visitor (best effort, per server instance); CORS only for theologytimeline.com, www, johnquinby79.github.io, localhost and *.vercel.app. Until `GROQ_API_KEY` is set it answers `NOT_CONFIGURED` and the page says live AI is finishing setup. With `GITHUB_LOG_TOKEN` set, on-topic answers are appended (no IP, no keys) to `logs/YYYY-MM-DD.jsonl` in the private repo `chronological-theology-studio-qa-log` as `pending-review`.
- **Tier 3, unlimited:** Ask Grok / Ask ChatGPT / Ask Claude open the question with the reading's context and the study's ground rules; the full seminar prompt (same builder as before) is kept below; "Bring your own free Groq API key" keeps a visitor's key only in their browser (`localStorage` `tts_groq_key`) with a Clear Key button.
- **Files:** `tools/study_ai.html`, `tools/study_ai.js`, `tools/study_ai.css` (added by `tools/build_preview.py` behind `AI_CHAT_LIVE = False`), `api/study-chat.js`, `vercel.json`, `preview/study-ai/qa-bank.json`, new test `tools/study_ai_test.py`.
- **Live:** untouched (a `--live` build is byte-identical to `index.html`).

### 6:37 PM CST: STAGING: Key Word Studies audio reads only the quoted Lexicon definitions (staging only)
- **Change (John):** each Key Word Study's audio now speaks its Lexicon line, right after the reading line and before "The text says", reading only the definitions inside the quotation marks: Strong's codes, transliterations, derivation notes and quoted KJV rendering lists are left out. One definition: "Lexicon: <def>."; several words on one card: "Lexicon: <def1>; <def2>."; a root introduced by "from ...": "Lexicon: <def1>. Root meaning: <def2>." Abbreviations inside the quotes are spoken as words (i.e. = that is, etc. = and so on). All 109 Key Word Studies have a Lexicon line. No page text changed.
- **Files:** only the `words` sprites were rebuilt (`tools/audio_build_extra.py --only=words`, same Brian / Emma recipes): with the added lines the word studies now need 4 sprites per voice (`words-1` to `words-4`, each under 15 MB). `welcome`, `threads`, `lenses` and the 18 `era-*.mp3` files are byte-identical; in `manifest.json` only `sections.words` changed.
- **Live:** untouched (`AUDIO_LIVE = False`; `index.html` unchanged).

### 6:12 PM CST: STAGING: results for the narrated sections (staging only)
- **Commits (pushed together to `main` at about 6:00 PM CST):** [`a04c824`](https://github.com/Johnquinby79/chronological-theology-studio/commit/a04c824) (welcome + threads MP3s), [`b6ec005`](https://github.com/Johnquinby79/chronological-theology-studio/commit/b6ec005) (lenses + words part 1), [`ed18e0d`](https://github.com/Johnquinby79/chronological-theology-studio/commit/ed18e0d) (words parts 2 to 3), [`5cafc45`](https://github.com/Johnquinby79/chronological-theology-studio/commit/5cafc45) (manifest, generator, player), [`89a9ec2`](https://github.com/Johnquinby79/chronological-theology-studio/commit/89a9ec2) (Listen buttons, rebuilt preview, audio_test, README), [`30597da`](https://github.com/Johnquinby79/chronological-theology-studio/commit/30597da) (CHANGELOG).
- **Deployed staging (https://theologytimeline.com/preview/):** audio_test 213/213, reader_test 296/296, live_test 46/46, canon_test ALL PASS, gd_all_test 1162/1162, toggle_test 173/173 desktop + 173/173 mobile, tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 390/390, seo_geo_test 71/71.
- **Live (https://theologytimeline.com/):** untouched; `index.html` unchanged and the live page has no audio player.

### 6:02 PM CST: STAGING: Brian & Emma narration for Start Here, Key Word Studies, Red Threads and Tradition Perspectives (staging only)
- **What:** `tools/audio_build_extra.py` (same locked Brian / Emma edge-tts recipes and ffmpeg mastering, imported from `tools/audio_build.py`; 64 kbps CBR mono with Xing header) narrates 4 more sections: the Start Here welcome (1 segment, about 47 s, drawn from the Start Here text), every Key Word Study card in `WORDS_BY_ERA` (109 segments across all 9 eras), every Red Thread (5) and every era's Tradition Perspectives (9). 12 new sprite MP3s in `preview/audio/`: `welcome-*`, `threads-*`, `lenses-*`, `words-1/2/3-*` (words split to stay under ~15 MB each); 106.99 MB new (staging audio total about 125.24 MB with the 18 era MP3s), `manifest.json` gains a `sections` key (the `brian` / `emma` era entries and the 18 `era-*.mp3` files are unchanged).
- **Player (`tools/audio.js`, `tools/audio.css`, `tools/build_preview.py`):** a compact `Listen` button under the Start Here title, in the footer of each Key Word Study card, beside each Red Thread's milestone count, and under "How Different Traditions Read This Era"; each plays its own segment in the shared pinned mini player and stops at its end, with the same Brian | Emma toggle, speed and one-clip-at-a-time coordinator. Thread stops and word-study lines the canon setting hides (1 Enoch / 3 Enoch stops, 1 Maccabees lines) are skipped when the reader's canon leaves them out.
- **Tests:** `tools/audio_test.py` now also checks the 4 sections (manifest coverage, every new MP3 200 + 206, Listen in each section, end-stop, voice switch mid-clip, canon skip, 390 px on Start Here, all 9 seminar eras and all 5 threads).
- **Live:** untouched (`AUDIO_LIVE = False`; `index.html` unchanged).

### 5:31 PM CST: STAGING: results for the Audio Reader (staging only)
- **Commits (≤ 4 files each, pushed together to `main` at 5:21 PM CST):** [`5edb82b`](https://github.com/Johnquinby79/chronological-theology-studio/commit/5edb82b) (era 1–4 Brian MP3s), [`e374d3e`](https://github.com/Johnquinby79/chronological-theology-studio/commit/e374d3e) (era 5–8 Brian), [`c6c63ac`](https://github.com/Johnquinby79/chronological-theology-studio/commit/c6c63ac) (era 9 Brian, era 1–3 Emma), [`68e9e6b`](https://github.com/Johnquinby79/chronological-theology-studio/commit/68e9e6b) (era 4–7 Emma), [`a341585`](https://github.com/Johnquinby79/chronological-theology-studio/commit/a341585) (era 8–9 Emma, `manifest.json`, `tools/audio_build.py`), [`3bc3284`](https://github.com/Johnquinby79/chronological-theology-studio/commit/3bc3284) (`tools/audio.js`, `tools/audio.css`, `tools/build_preview.py`, `tools/audio_test.py`), [`90ae83b`](https://github.com/Johnquinby79/chronological-theology-studio/commit/90ae83b) (`preview/index.html`, `tools/README.md`, CHANGELOG), then this commit (test updates below, CHANGELOG).
- **Test updates in this commit:** `tools/reader_test.py`: the "canon tag pills are not clickable" check now also allows the card's new `Listen` button (the canon pills are still not buttons). `tools/audio_test.py`: GitHub Pages serves `.mp3` as `audio/mp3` (an alias of `audio/mpeg` that browsers play), so both are accepted.
- **Deployed staging (https://theologytimeline.com/preview/):** audio_test 120/120 (manifest: 9 eras + 57 blocks for Brian and Emma; 18 MP3s HTTP 200 and 206 range; era bar, voice toggle kept after reload, voice switch mid-segment, block Listen stops at its segment end, one clip at a time; BSB audio for Genesis 1, Psalm 23, Matthew 1, Revelation 22, 1 Samuel 1, Song of Songs 1, 1 Corinthians 1, 3 John 1 for all three narrators 200/206; chapter-pill switch; 1 Maccabees and 1 Enoch show the fallback note; 390 px no sideways scrolling on all nine stops and in the reader; no console errors), reader_test 296/296 (with the live URL), live_test 46/46, canon_test all pass, gd_all_test 1162/1162, toggle_test 173/173 + 173/173, tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 390/390, seo_geo_test 71/71.
- **Live (https://theologytimeline.com/):** no root file changed; `index.html`, `robots.txt`, `llms.txt`, `llms-full.txt` served byte-identical to the repo; a `--live` build is byte-identical to `index.html`; the live page has no audio player (`/audio/manifest.json` is 404).

### 5:21 PM CST: STAGING: Audio Reader: Brian & Emma narration for every era lesson and reading-block guide, human BSB audio in the reader (staging only, `/preview/`; `AUDIO_LIVE = False`; John reviews before live) (John chose the voices and the full scope [pt135u], [pt136u])
- **Neural narration (two voices):** Brian (`en-US-BrianMultilingualNeural`, rate −7 %, pitch −10 Hz, warm low-shelf EQ) and Emma (`en-US-EmmaMultilingualNeural`, rate −7 %, pitch −3 Hz), both loudness-normalised to −16 LUFS. Each era's lesson (title, dates, overview, Historical & Cultural Backdrop) and each of its reading-block guides (passage, canon tag for non-Protestant cards, card note) are read word for word from the page's own `ERAS` data; only the spoken copy is normalised for speech (`~` → "around", `1–11` → "1 to 11", `&` → "and", `Dan 7` → "Daniel 7"). No page text changed.
- **Files:** 18 MP3s, `preview/audio/era-<1–9>-<brian|emma>.mp3` (64 kbps CBR mono, 24 kHz, Xing header for exact seeking; 18.25 MB in all, about 38 minutes), each era's lesson and block guides joined with 0.35 s of silence; `preview/audio/manifest.json` gives the start, end and duration of all 9 era lessons and all 57 block guides for both voices (132 segments, each 5.3 s or longer). Built by `tools/audio_build.py`. Era keys 1–9 follow the page order (6 is the 400-Year Bridge, 7–9 are Eras 6–8); each entry carries its era id.
- **Era lesson bar:** dark bar with an orange `#F7931A` play/pause button, "Listen to Era Lesson", seek bar with `m:ss / m:ss`, speed pill (0.85× / 1× / 1.15× / 1.25×) and a Brian | Emma voice toggle, above the Historical & Cultural Backdrop of each stop. Voice and speed are kept in `localStorage` (`tts-audio-v1`). Switching voice keeps the same relative point in the segment.
- **Listen on every card:** a small outlined "Listen" button beside the passage title on all 57 cards (it does not compete with the orange Read here button). It plays only that block's segment in a compact player fixed to the bottom of the screen (title, play/pause, seek scoped to the segment, speed, voice, close) and stops at the segment's end.
- **Human BSB audio in the reader:** a compact bar at the top of the in-site reader for every chapter of the 66 canonical books: play/pause, seek and time, speed, narrator (Jordan Gilbert default, Barry Hays, Bob Souer) and the credit "Human audio: Berean Standard Bible, Public Domain". Streamed from `https://openbible.com/audio/<narrator>/BSB_<nn>_<book>_<ccc>[_G|_H].mp3`; before exposing a narrator all 1,189 chapter URLs were checked for each (3,567 URLs, all HTTP 200 `audio/mpeg`). A chapter pill loads that chapter's audio (keeps playing if it was playing); at the end of a chapter it moves to the next chapter in the passage; closing the reader stops it. Deuterocanonical (WEB) and extra-canonical (1–2 Enoch) passages show "Human BSB audio covers the 66 canonical books." instead of a player.
- **One clip at a time:** starting any audio pauses every other audio on the page.
- **How:** `tools/audio.js`, `tools/audio.css`, added by `tools/build_preview.py` behind `AUDIO_LIVE = False` (skipped with `TTS_NO_READER=1`). A `--live` build is byte-identical to `index.html`; live `index.html` and all root files are untouched. New test `tools/audio_test.py` (119 checks).
- **Commits (≤ 4 files each):** hashes are listed in the results entry.

### 2:38 PM CST: LIVE RELEASE: results for the reader / progress bar / Era 6–7 mobile release
- **Commits (≤ 4 files each, pushed together to `main` at 2:24 PM CST):** [`67c2804`](https://github.com/Johnquinby79/chronological-theology-studio/commit/67c2804) (bundles pentateuch-1, pentateuch-2, history-1, CHANGELOG), [`1aaa8ab`](https://github.com/Johnquinby79/chronological-theology-studio/commit/1aaa8ab) (history-2, wisdom, major-prophets, CHANGELOG), [`397d42e`](https://github.com/Johnquinby79/chronological-theology-studio/commit/397d42e) (minor-prophets, gospels-acts, epistles-revelation, CHANGELOG), [`d7f32f5`](https://github.com/Johnquinby79/chronological-theology-studio/commit/d7f32f5) (deuterocanon, extra-canonical, `tools/README.md`, CHANGELOG), [`77591a5`](https://github.com/Johnquinby79/chronological-theology-studio/commit/77591a5) (`tools/build_preview.py`, `tools/reader.js`, `tools/reader.css`, CHANGELOG), [`5fb074a`](https://github.com/Johnquinby79/chronological-theology-studio/commit/5fb074a) (`tools/reader_test.py`, `tools/seo_geo_test.py`, `preview/index.html`, CHANGELOG), [`3b28b14`](https://github.com/Johnquinby79/chronological-theology-studio/commit/3b28b14) (`index.html`, CHANGELOG).
- **Local (http://localhost:8821/ and /preview/):** reader_test 293/293 both, live_test 44/44 live and 46/46 staging, canon_test all pass, gd_all_test 1162/1162, toggle_test 173/173 + 173/173, tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 400/400 live and 390/390 staging, seo_geo_test 84/84 live and 82/82 staging.
- **Deployed live (https://theologytimeline.com/):** reader_test 293/293, live_test 44/44, canon_test all pass, gd_all_test 1162/1162, toggle_test 173/173 + 173/173, tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 400/400, seo_geo_test 73/73. `index.html`, `robots.txt`, `llms.txt`, `llms-full.txt`, `sitemap.xml` and all 11 `/scripture/*.json` served HTTP 200 and byte-identical to the repo.
- **Deployed staging (https://theologytimeline.com/preview/):** the same suites pass (reader_test 293/293, live_test 46/46, era_nav_test 390/390, seo_geo_test 71/71).
- **IndexNow:** Bing ping for https://theologytimeline.com/ returned HTTP 200 at 2:25 PM CST.

### 2:23 PM CST: LIVE RELEASE: in-site scripture reader, progress bar + automatic status, Era 6/7 mobile fix (John approved [pt125u])
- **Published to https://theologytimeline.com/:** the full-width orange **Read here** reader on every reading block in all nine stops and five canons (52 cards in Everything), the in-reader progress bar with automatic `Not started` → `Reading now` → `Done` (external Bible Gateway / source links on a `Not started` card also set `Reading now`, never downgrading `Done`), and the Era 6 / Era 7 390 px horizontal-overflow fix. `tools/build_preview.py`: `READER_LIVE = True`, `MOBILE_FIX_LIVE = True`.
- **No PROTOTYPE badge:** the note above each stop's readings keeps the translation expectation (BSB for the 66 books, WEB for deuterocanonical books, public-domain translations for 1–2 Enoch; Bible Gateway NLT / NRSVUE links underneath) without the dark `Prototype` tag, on live and staging.
- **Bundles:** the 11 public-domain bundles are published at the root `scripture/` (byte-identical to `preview/scripture/`; a `--live` build copies them), so `reader.js` loads `scripture/<bundle>.json` next to whichever page it is on.
- **SEO / GEO unchanged:** the 13-node JSON-LD `@graph`, the 4,080-word `<noscript>` summary, head/canonical tags, `robots.txt`, `llms.txt`, `llms-full.txt` and `sitemap.xml` are byte-identical to a live build without the reader (new checks in `tools/seo_geo_test.py`); `tools/reader_test.py` now runs on the live root and staging.
- **Commits (≤ 4 files each):** committed in batches (bundles, tools, staging page, live page); hashes are listed in the results entry.
  - rebuilt live index.html with the reader, progress bar and Era 6/7 mobile fix
  - tests validate the live reader, no PROTOTYPE badge, root bundles and unchanged SEO/GEO (tools/reader_test.py, tools/seo_geo_test.py); rebuilt preview/index.html
  - READER_LIVE = True, MOBILE_FIX_LIVE = True, --live build copies bundles (tools/build_preview.py); PROTOTYPE tag dropped (tools/reader.js, tools/reader.css)
  - root scripture/ bundles deuterocanon, extra-canonical; tools/README.md
  - root scripture/ bundles minor-prophets, gospels-acts, epistles-revelation
  - root scripture/ bundles history-2, wisdom, major-prophets

### 1:27 PM CST: STAGING: results for the reader progress / Era 6–7 mobile release (staging only)
- **Commits (≤ 4 files each, pushed together to `main`):** [`afae989`](https://github.com/Johnquinby79/chronological-theology-studio/commit/afae989) (`tools/reader.js`, `tools/reader.css`, `CHANGELOG.md`), [`19db219`](https://github.com/Johnquinby79/chronological-theology-studio/commit/19db219) (`tools/build_preview.py`, `tools/era_nav_test.py`, `CHANGELOG.md`), [`139735e`](https://github.com/Johnquinby79/chronological-theology-studio/commit/139735e) (`preview/index.html`, `tools/reader_test.py`, `tools/README.md`, `CHANGELOG.md`).
- **Local (http://localhost:8821/preview/):** reader_test 285/285, live_test 46/46, canon_test all pass, gd_all_test 1162/1162, toggle_test 173/173 + 173/173, tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 390/390, seo_geo_test 77/77.
- **Deployed staging (https://theologytimeline.com/preview/):** reader_test 287/287 (with the live URL), live_test 46/46, canon_test all pass, gd_all_test 1162/1162, toggle_test 173/173 + 173/173, tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 390/390, seo_geo_test 71/71.
- **Live (https://theologytimeline.com/):** zero diff (no root file changed since the previous commit; `index.html`, `robots.txt`, `llms.txt`, `llms-full.txt` served byte-identical to the repo; a `--live` build is byte-identical to `index.html`); seo_geo_test 73/73; 13-node `@graph` and the 4,080-word `<noscript>` summary unchanged.

### 1:13 PM CST: STAGING: rebuild `preview/index.html` with the reader progress bar and the Era 6 / 7 mobile fix; reader_test extended (staging only, `/preview/`)
- `preview/index.html` rebuilt from `tools/build_preview.py` (`READER_LIVE = False`, `MOBILE_FIX_LIVE = False`; a `--live` build stays byte-identical to `index.html`).
- `tools/reader_test.py`: 285 checks (was 209): opening a Not started block -> Reading now; multi-passage block (`2 Samuel 6–10; 1 Chronicles 13–19 + Psalms …`, `e3-3`) shows the progress bar and the orange `Next: … →` with no Mark Completed mid-block, advances through the sections, shows Mark Completed on the last one and goes Done on scroll-to-bottom (not on arrival, not on a pill jump); `Completed ✓` undo; resume from saved progress; card Not started resets to 0%; card Done shows 100% and is never downgraded on reopen; Reset everything clears the progress; a short passage that fits one screen is not completed by opening or by a wheel gesture; external links on cards (NLT, NRSVUE, Psalms, 1 Enoch, Ctrl-click) start a Not started card and never change Reading now / Done; no horizontal overflow on all nine stops at 390 px and 1280 px (Protestant and Everything).
- **Files:** `preview/index.html`, `tools/reader_test.py`, `tools/README.md`, `CHANGELOG.md`. Live `index.html` and all root files: no change.

### 1:12 PM CST: STAGING: fix Era 6 and Era 7 sideways scrolling on phones (staging only, `/preview/`; `MOBILE_FIX_LIVE = False`) (John [pt121u])
- **Symptom:** at 390 px wide the Era 6 and Era 7 detail panels were 644 px and 564 px wide (content ~594 px / ~514 px) and the page scrolled sideways. Eras 1–5, the Bridge and Era 8 were fine.
- **Root cause:** the detail layout is `grid gap-6 lg:grid-cols-12`; below 1024 px that is one implicit `auto` column, and a grid item's minimum width is its content's min-content width. Era 6 and Era 7 each hold a wide table inside an `overflow-x-auto` wrapper (560 px and 480 px of table), so the single column grew to fit the table instead of letting the wrapper scroll.
- **Fix:** `#eraDetailContainer .grid > * { min-width: 0 }` (added in `tools/build_preview.py`, staging only: `MOBILE_FIX_LIVE = False`, skipped when `TTS_NO_READER=1` so the live-vs-staging comparison in `seo_geo_test` is unchanged). The column now shrinks to the screen and the table scrolls inside its own wrapper. Desktop is unchanged. All nine stops now have `scrollWidth <= innerWidth` at 390 px.
- **Also:** `build_preview.py` makes `Reset everything` clear the reader's saved progress. `tools/era_nav_test.py` now waits for the smooth scroll to finish instead of a fixed 900 ms (Era 7 is a longer page on a phone once it no longer overflows, so the scroll took longer than 900 ms; the app behaves the same).
- **Files:** `tools/build_preview.py`, `tools/era_nav_test.py`, `CHANGELOG.md`. Live `index.html` and all root files: no change.

### 1:12 PM CST: STAGING: reader progress bar, automatic Not started / Reading now / Done, one clear footer button; external reading link starts a card (staging only, `/preview/`; `READER_LIVE = False`) (John [pt120u], [pt121u])
- **Why:** in a multi-passage block the in-text `Next: Psalms … →` and the orange `Mark Completed` in the footer sat on top of each other and it was unclear whether Mark Completed meant "this passage" or "the whole reading"; and the card's `Not started` / `Reading now` / `Done` buttons never changed while reading.
- **Automatic status:** opening a block that is `Not started` sets the card to `Reading now` (via the page's own `setBlockStatus`; as everywhere on the page only one card is Reading now at a time). A block that is already `Done` stays Done when reopened. Manual clicks on the card's three buttons always override.
- **Progress bar (footer, `#F7931A` on a light stone track):** multi-passage blocks read `Section 2 of 3 · 1 Chronicles 13–19` with a percentage; single-passage blocks read `Chapter 4 of 11` (`Psalm n of m` for psalm lists). It fills as passages are finished (Next or scrolled to their end) and as you scroll the current one. Finished passage pills get a ✓. Progress is remembered per block in `localStorage` (`tts-reader-progress-v1`: finished sections, last section, scroll position), so reopening resumes where you stopped. Card `Not started` clears the saved progress (0%); `Reset everything` clears all of it; a Done block shows `Completed ✓` at 100%.
- **Footer buttons:** the duplicate in-text Next button is gone. Until the last passage the primary orange button is `Next: <passage> →` (ellipsis on narrow screens) beside `Close`; there is no Mark Completed mid-block. On the last passage (or a single-passage block) it is `Mark Completed`, which becomes a green `Completed ✓` (click to undo back to Reading now).
- **Auto-complete:** scrolling to the bottom of the last passage fills the bar to 100% and sets the card to Done. Opening a passage that fits on one screen does not (it needs a scroll to the end or the Mark Completed click); jumping with a chapter pill does not count as reading; after undoing with `Completed ✓` it does not complete again until you scroll away from the bottom and back.
- **External links on cards:** clicking an external reading link on a card (Bible Gateway NLT / NRSVUE, the Psalms link, the 1 Enoch source link) while the card is `Not started` sets it to `Reading now` (also for Ctrl / middle-click); a Reading now or Done card is never changed. (3 Enoch has no external link on its card.)
- **Files:** `tools/reader.js`, `tools/reader.css`, `CHANGELOG.md`. The rebuilt `preview/index.html` follows in a later commit of this release. Live `index.html` and all root files: no change.

### 12:20 PM CST: STAGING: in-site reader on every reading card in all nine stops and all five canons (staging only, `/preview/`; `READER_LIVE = False`; John reviews before live) (John approved the Era 1 design and asked for all eras [pt118u])
- **Every reading card:** the approved Era 1 layout now applies to all 52 reading blocks (Eras 1–8 and the 400-Year Intertestamental Bridge): full-width orange `#F7931A` **Read here** button (44 px, book icon), the card's original external link(s) underneath in muted grey `#78716c` with the exact same URLs and `target="_blank"` (`Or read on Bible Gateway (NLT) ↗`, `Or read on Bible Gateway (NRSVUE) ↗`, `Or read Psalms … on Bible Gateway (NLT) ↗`, `Or read 1 Enoch (…) ↗`), a clickable passage title, and the status buttons below. Wired per canon: Protestant 46, Catholic 49, Orthodox 49, Ethiopian 49, Everything 52. The four Bridge history-context cards have no reading and get no button. **3 Enoch (e7-5) has no button:** the only public-domain English translation (H. Odeberg, 1928) exists online only as OCR mixed with its critical apparatus, so there is no clean, verifiable text.
- **Multi-book blocks:** passages come from each card's own reading list (`b.q` and its psalms), so the drawer opens exactly what the card lists. Blocks with more than one passage get passage pills (e.g. `2 Kings 15–17 · 2 Chronicles 26–28 · Isaiah 1–27 · Amos 1–9 · Micah 1–7 · Hosea 1–14 · Psalms 73, 75, 77–78, 80–81, 88`), chapter pills (`Ch n`, or `Ps n` for psalms) and a **Next: … →** button at the end of each passage.
- **Texts (all public domain, verbatim, counts asserted by `tools/scripture_fetch.py`):** BSB (bereanbible.com/bsb.txt) for all 66 books: 1,189 chapters, 31,102 verse numbers, every verse cross-checked word for word against the HelloAO BSB (the 16 verse numbers the BSB leaves empty, e.g. Matthew 17:21, show a short italic editorial note, not text). WEB, ecumenical edition (ebible.org), for 1 Maccabees (16 ch, 924 vv), 2 Maccabees (15 ch, 555 vv) and Wisdom of Solomon (19 ch, 436 vv), verse counts cross-checked against the WEB USFM. 1 Enoch (R. H. Charles 1917, 108 ch) and 2 Enoch (Morfill & Charles 1896, 68 ch; the note on the missing chapters 69–73 stays) are the same verified texts as before. The plan's 66-book readings cover all 1,189 chapters.
- **Bundles:** the four Era 1 files (`genesis.json`, `job.json`, `1-enoch.json`, `2-enoch.json`) are replaced by 11 book-group bundles in `preview/scripture/` (each book once; fetched only when a passage in it is opened, then kept in memory): `pentateuch-1` 347 KB, `pentateuch-2` 410 KB, `history-1` 421 KB, `history-2` 599 KB, `wisdom` 426 KB, `major-prophets` 667 KB, `minor-prophets` 152 KB, `gospels-acts` 553 KB, `epistles-revelation` 386 KB, `deuterocanon` 277 KB, `extra-canonical` 281 KB (about 51–207 KB gzipped).
- **Staging note** at the top of each stop's readings now reads: BSB (public domain) for the 66 books, WEB (public domain) for deuterocanonical books, public-domain translations for extra-canonical texts (1 Enoch: Charles 1917; 2 Enoch: Morfill & Charles 1896), Bible Gateway (NLT / NRSVUE) links kept underneath. The drawer shows the translation badge, the canon tag (`[Deuterocanonical]` / `[Extra-Canonical]`), and the source and licence.
- **Unchanged:** reading-plan text, notes, refs, URLs and canon tags; live `index.html` and every root file (zero diff; a `--live` build is byte-identical); the SEO/GEO package (13-node JSON-LD `@graph`, 4,080-word `<noscript>` summary, `robots.txt` / `llms.txt` / `llms-full.txt` in both places).
- **Tests:** `tools/reader_test.py` rewritten for all nine stops and five canons (209 checks: every card's layout and exact links in every canon, every passage of all 52 blocks rendered in full, multi-book navigation, WEB / Charles badges, keyboard Enter / Space / Escape, desktop and mobile, Mark Completed, live untouched); `tools/seo_geo_test.py` now recognises the reader by `READER_INDEX`. Local results: reader_test 209/209, live_test 46/46, canon_test all pass, gd_all_test 1162/1162, toggle_test 173/173 + 173/173, tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 390/390 (live 400/400), seo_geo_test 77/77 (live 89/89).
- **Commits (≤ 4 files each, pushed together):** [`f14c588`](https://github.com/Johnquinby79/chronological-theology-studio/commit/f14c588) (bundles pentateuch-1, pentateuch-2, history-1), [`9b44aaa`](https://github.com/Johnquinby79/chronological-theology-studio/commit/9b44aaa) (history-2, wisdom, major-prophets), [`2d5a59e`](https://github.com/Johnquinby79/chronological-theology-studio/commit/2d5a59e) (minor-prophets, gospels-acts, epistles-revelation), [`96dce3f`](https://github.com/Johnquinby79/chronological-theology-studio/commit/96dce3f) (deuterocanon and extra-canonical bundles, tools/scripture_fetch.py), [`a7edaa3`](https://github.com/Johnquinby79/chronological-theology-studio/commit/a7edaa3) (tools/reader.js, reader.css, build_preview.py), [`80e3443`](https://github.com/Johnquinby79/chronological-theology-studio/commit/80e3443) (rebuilt preview/index.html, reader_test.py, seo_geo_test.py), [`0037c5b`](https://github.com/Johnquinby79/chronological-theology-studio/commit/0037c5b) (removed genesis.json, job.json, 1-enoch.json), [`2f3d333`](https://github.com/Johnquinby79/chronological-theology-studio/commit/2f3d333) (removed 2-enoch.json; tools/README.md), then a reader_test.py fix for its `-v` option (this commit). **Deployed staging (https://theologytimeline.com/preview/):** reader_test 209/209 (live checked too), live_test 46/46, canon_test all pass, gd_all_test 1162/1162, toggle_test 173/173 + 173/173, tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 390/390, seo_geo_test 71/71. **Live (https://theologytimeline.com/):** byte-identical to `index.html`; seo_geo_test 73/73, era_nav_test 400/400, live_test 44/44; root `robots.txt`, `llms.txt`, `llms-full.txt` byte-identical to the repo.

### 11:44 AM CST: STAGING: Era 1 reader: full-width "Read here", muted external link, clickable passage title (staging only, `/preview/`; John reviews before live) (John chose Options 1 + 2 [pt117u])
- **Option 1:** on each Era 1 card on `/preview/`, **Read here** is now a full-width orange `#F7931A` primary button (44 px tall, 0.75 rem rounded corners, book icon and label centred), styled like the **Next era** button.
- **Muted external link:** under it, small grey `#78716c` text, centred: `Or read on Bible Gateway (NLT) ↗` on Genesis and Job, and `Or read 1 Enoch (R. H. Charles 1917 translation, public domain) ↗` on 1 Enoch. Each keeps its exact existing URL and opens in a new tab. 2 Enoch had no external link before and still has none. The status buttons (Not started / Reading now / Done) sit below.
- **Option 2:** each Era 1 passage title (Genesis 1–11, 1 Enoch 1–108, 2 Enoch, Job 1–42, Genesis 12–50) is a button that opens the in-site reader on that block. It underlines in orange on hover and shows the standard focus outline for keyboard users; Enter or Space opens it. The canon tag pill beside it stays non-clickable.
- **Unchanged:** the reader itself, the scripture files, all reading content, Eras 2–8 and the Bridge, and the live page (`READER_LIVE = False`; a `--live` build is byte-identical to `index.html`).
- **Tests:** `tools/reader_test.py` adds checks for the full-width button, the muted link text and exact URLs, and title activation (click and Enter, Escape returns focus to the title) in all five canons on desktop and mobile.

### 10:59 AM CST: STAGING: Era 1 in-site reader prototype (staging only, `/preview/`; John reviews before live) (John asked for it [pt113u])
- **What:** each Era 1 reading card on `/preview/` gets an orange **Read here** button beside its existing link (Bible Gateway NLT links are unchanged). It opens a reader panel (right-hand drawer up to 720 px on desktop, full screen on phones) with the reading title, a translation badge, a one-line note on the version, an **Open on Bible Gateway** (NLT) link, A− / A+ text size (saved in the browser), chapter jump pills, the text, and a **Mark Completed / Completed ✓** button that uses the page's own progress (card, rail and progress bar update at once). Escape, ×, Close and a backdrop click close it; focus returns to the button. A short "Prototype" note sits at the top of the Era 1 list. Eras 2–8 and the Bridge are unchanged.
- **Text (verbatim, public domain, loaded only when a reader opens):** `preview/scripture/genesis.json` (Berean Standard Bible, 50 chapters, 1,533 verses, 210 KB) and `job.json` (BSB, 42 chapters, 1,070 verses, 103 KB) from the official https://bereanbible.com/bsb.txt, cross-checked verse by verse against bible.helloao.org's BSB; `1-enoch.json` (R. H. Charles, 1917, 108 chapters, 208 KB; Charles's verse numbers and brackets kept as printed) and `2-enoch.json` (Morfill & Charles, 1896, as reprinted by Platt 1926; 68 chapters, 322 verses, 73 KB), both tagged **[Extra-Canonical]**, from the sacred-texts.com plain texts (archived copies). 2 Enoch notes that the plan's 73-chapter count includes the Melchizedek appendix (chs 69–73), which the 1896 translation does not have. Era 1 has no deuterocanonical readings, so no WEB text is needed yet. `tools/scripture_fetch.py` rebuilds the files and asserts every count. No reading content, plan text or chapter count on the page changed.
- **How:** `tools/reader.js` + `tools/reader.css`, added by `tools/build_preview.py` behind `READER_LIVE = False`. A `--live` build is byte-identical to `index.html`; live `index.html` and the root files are untouched.
- **Tests:** new `tools/reader_test.py` (all five canons; desktop 1280×800 and mobile 390×844). `tools/seo_geo_test.py` now skips its "no visible change" comparison on staging while the reader is staging-only (it still runs on the live root) and compares live with a staging build made without the reader (`TTS_NO_READER=1`). Full suite passed locally.

### 10:01 AM CST: LIVE RELEASE: SEO + GEO package (John approved publishing staging be3290c [pt108u])
- **Published to live (https://theologytimeline.com/):** the expanded Schema.org JSON-LD `@graph` (13 nodes, 13.8 KB), the `<noscript>` text summary after `</main>` (about 4,080 words; visitors with JavaScript never see it), `aria-hidden="true"` on the decorative header book, and three new root files: `robots.txt` (User-agent *, Allow /, Sitemap line), `llms.txt` (about 800 words) and `llms-full.txt` (about 4,560 words). `sitemap.xml` is unchanged.
- **One change since staging:** `logo` was removed from the `WebSite` node (schema.org defines `logo` for Organization, not WebSite); `image` (og-image.png) stays. The staging page was rebuilt to match.
- **How:** `SEO_GEO_LIVE = True` in `tools/build_preview.py`, then the `--live` build (which now writes `robots.txt`, `llms.txt` and `llms-full.txt` to the repo root) and a staging rebuild. `index.html` differs from `preview/index.html` only in the staging-only parts: the "STAGING · " title prefix, the noindex tag and the staging banner.
- **No visible change:** rendered text and page height of all five tabs are identical to the page before the package, on desktop and mobile. No reading content or scripture was touched. Title, description, canonical, both Google verification tags, Open Graph / Twitter tags and icons are unchanged. `/preview/` keeps `noindex`.
- **Tests:** `tools/seo_geo_test.py` now validates the live page too (root text files, `@graph`, `<noscript>`, no `noindex`, live and staging differ only by the staging-only parts). On the local live build: live_test 44/44, canon_test all pass, gd_all_test 1162/1162, toggle_test pass (no errors), tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 400/400, seo_geo_test 89/89; seo_geo_test on local staging 87/87.
- **IndexNow:** after deployment (10:02 AM CST) the home page, `llms.txt` and `llms-full.txt` were submitted to https://api.indexnow.org/indexnow with the key file at /0f8cfdb0f6205609012cbe10a965afdb.txt; the response was HTTP 200.
- **Commits:** [bce9901](https://github.com/Johnquinby79/chronological-theology-studio/commit/bce9901) (flag, `logo` removal, test), [b2915d5](https://github.com/Johnquinby79/chronological-theology-studio/commit/b2915d5) (root `robots.txt`, `llms.txt`, `llms-full.txt`), [c12b3f1](https://github.com/Johnquinby79/chronological-theology-studio/commit/c12b3f1) (`index.html` and `preview/index.html`).

### 9:38 AM CST: STAGING: SEO + GEO package (`/preview/` only; John reviews before live) [pt107u]
- **Why:** the 2026-12-11 audit found the page had good basic SEO but a thin AI-search (GEO) footprint: the eras, canon comparison and reading lists are built by JavaScript, so crawlers that do not run JavaScript saw only the intro text; no `robots.txt`, `llms.txt` or `llms-full.txt`; and a basic JSON-LD block.
- **No visible change:** no footer, FAQ, layout, styling or reading content was added or altered, and no scripture was touched. Rendered text and page height of all five tabs are identical to the page before this change (checked on desktop and mobile by `tools/seo_geo_test.py` against commit 9756b91).
- **Expanded JSON-LD** (replaces the basic block on staging): one valid `@graph` of 13 nodes (13.8 KB): `WebSite` (`#website`: name, alternateName, url, description, `inLanguage`, publisher and creator Person John N. Quinby, image `og-image.png`, logo `icon-512.png`); `LearningResource` (`#study`: free, `learningResourceType` "Chronological Bible Study", `educationalUse` "Self-study", `EducationalAudience`, `about`, `dateModified` 2026-12-11, `hasPart` the nine stops); nine stop `LearningResource` nodes (exact titles, dates and overviews from the page's `ERAS` data); an `ItemList` of the nine stops in order; an `ItemList` of the five canon options (exact labels, descriptions from docs/CANON_FILTER.md, and 1,189 / 1,239 / 1,239 / 1,316 / 1,468 chapters). `logo` on `WebSite` follows John's brief; schema.org lists `logo` for Organization, so a strict validator may warn about it.
- **`<noscript>` summary** after `</main>` (about 4,080 words, 39.7 KB): title, subtitle, description, key facts, the "Choose your canon" paragraph, the five canon options, and all nine stops (Era 1 to 5, 400-Year Bridge, Era 6 to 8) with dates, ruling powers, overview, backdrop, "What you might miss" note, theological turning points and every reading block, each tagged (Extra-Canonical / Deuterocanonical / Historical Context) with the canons it is shown in and its Bible Gateway link (NLT; NRSVUE for deuterocanonical). Copied from the page's own data, never retyped. Visitors with JavaScript never see it; crawlers that do not run JavaScript do.
- **Accessibility:** the decorative header book `<svg>` now has `aria-hidden="true"` and `focusable="false"` (its wrapper already had `aria-hidden`).
- **Crawl and AI files on staging:** `preview/robots.txt` (User-agent *, Allow /, Sitemap line), `preview/llms.txt` (llms.txt-standard Markdown: description, key facts, canon options, nine stops; about 800 words) and `preview/llms-full.txt` (about 4,560 words: key facts, the beginner primer, canon explanations with counts, tags, every stop with its reading list). Crawlers only read these at the site root, so the `preview/` copies are for review; they are written to the repo root when `SEO_GEO_LIVE = True` and a `--live` build is run.
- **How:** `tools/seo_geo.py` (generator), `tools/seo_geo_extract.js` (reads the data arrays from the built page) and the new flag `SEO_GEO_LIVE = False` in `tools/build_preview.py` (same pattern as `SITE_ICON_LIVE` / `ERA_NAV_LIVE`). The build checks that the canon chapter totals add up to 1,189 / 1,239 / 1,239 / 1,316 / 1,468 or it fails. A `--live` build is byte-identical to `index.html`, writes no root text files, and `build_preview.py` has a new `--out=<path>` option for such checks.
- **Live untouched:** `index.html`, `sitemap.xml`, `CNAME`, the IndexNow key, the icons and `og-image.png` are unchanged. No `robots.txt`, `llms.txt` or `llms-full.txt` at the repo root. `/preview/` keeps `noindex` and the "STAGING · " title.
- **Tests:** new `tools/seo_geo_test.py` (90 checks on staging: JSON-LD syntax and fields, noscript coverage of all nine stops and five canons including Ethiopian and Jubilees, the three text files, noindex, aria-hidden, no visible change, zero diff on live). Full suite on local staging: live_test 46/46, canon_test all pass, gd_all_test 1162/1162, toggle_test pass (no errors), tit_test 542/542, words_test 620/620, think_quiz_test 1384/1384, ui_test no errors, era_nav_test 390/390.
- **Commits:** [d66ed27](https://github.com/Johnquinby79/chronological-theology-studio/commit/d66ed27) (generator, flag, test), [be3290c](https://github.com/Johnquinby79/chronological-theology-studio/commit/be3290c) (rebuilt `preview/index.html` and the three text files).

## 2026-12-10

### 8:11 PM CST: LIVE RELEASE: Previous era / Next era buttons at the bottom of each era's reading list (John approved publishing staging e0b08a0 [pt104u])
- **Published to live (`index.html`, https://theologytimeline.com/):** the Previous era / Next era buttons exactly as they are on staging (e0b08a0). Each era's reading list ends with a smaller "← Previous era: <era>" button on the left and a prominent flat Bitcoin-orange #F7931A "Next era: <era> →" button on the right. On narrow cards, including phones, the buttons stack with Next full-width on top.
- **Behaviour:** as on staging. A button selects the era the same way a click on the Chronological Rail does, so the rail's active card updates. The page then smooth-scrolls so the new era's header (the era intro) sits just below the sticky tab bar. Era 1 has no Previous button; Era 8 shows "You've reached the end of the reading plan.". No behaviour change from staging ([pt104u]: "go ahead and land on the header for the Eras intro to show and publish").
- **How:** `ERA_NAV_LIVE = True` in `tools/build_preview.py`, then the `--live` build. `index.html` now differs from `preview/index.html` only in the staging-only parts: the "STAGING · " title prefix, the noindex tag and the staging banner.
- **Tests:** `tools/era_nav_test.py` now runs the same full checks on the live page (it used to check that the buttons were absent on live). The full suite passed on both the local live page and local staging.
- **Unchanged:** all reading content, reading progress, status buttons, localStorage keys other than the era choice the rail already saved, the header, icons and link preview.

### 7:52 PM CST: STAGING: Previous era / Next era buttons at the bottom of each era's reading list (`/preview/` only; John reviews before live)
- **Why (John [t103u]):** after the last reading of an era, a visitor had to scroll back up to the Chronological Rail to reach the next era. This is most noticeable on mobile, where the reading list is at the very bottom of the page.
- **What:** in the "1. Timeline & Reading Plan" tab, a nav row now follows the last reading in every era. A prominent Bitcoin-orange #F7931A **"Next era: <era> →"** button (dark text, flat, no gradient) and a smaller white **"← Previous era: <era>"** button. On wide cards they sit side by side (Previous left, Next right); on narrow screens such as phones they stack with Next on top at full width. The first era has no Previous button; the last era (Era 8) shows "You've reached the end of the reading plan." instead of Next.
- **Behaviour:** a button selects the era exactly as a click on the rail does (`state.selectedEraId`, `saveState`, `renderEraRail`, `renderEraDetail`), so the rail's active state updates and the choice is remembered. The rail scrolls sideways to keep the chosen card in view, then the page smooth-scrolls so the new era's header and reading list start just below the sticky tab bar (instant if the visitor prefers reduced motion). Keyboard focus moves to the new era's title. Buttons have visible dark focus outlines and accessible names ("Next era: Era 4, Divided Kingdom & Prophets").
- **Canon filter:** the buttons use the same era list as the rail and skip any era with no readings in the chosen canon. In all five settings (Protestant, Catholic, Orthodox, Ethiopian, Show everything) every era still has readings, so the order is always Era 1 to Era 8 including the 400-Year Bridge between Era 5 and Era 6.
- **Unchanged:** all reading content, reading progress, status buttons and localStorage data. Only `selectedEraId` is written, as the rail already does.
- **Files:** `tools/era_nav.js`, `tools/era_nav.css` (new), `tools/build_preview.py` (new flag `ERA_NAV_LIVE = False`, so a `--live` build leaves `index.html` byte-identical), `preview/index.html` (rebuilt), `tools/era_nav_test.py` (new test: first/last era, walking Next through all nine eras and Previous back, rail active state, saved choice, scroll landing below the sticky bar, focus, keyboard, progress untouched; desktop and mobile, all five canon settings; on the live page it checks the buttons are absent).
- **Tests:** the full suite (live_test, canon_test, gd_all_test, toggle_test, tit_test, words_test, think_quiz_test, ui_test, mode checks inside live_test) passed on both the local live page and local staging, plus the new era_nav_test.

### 6:48 PM CST: LIVE RELEASE: site icon, link-preview image and centred grey header (John approved publishing staging 090154d)
- **Published to live (`index.html`, https://theologytimeline.com/):** exactly what was on staging at 090154d.
  - Site icons: `favicon.ico`, `favicon.svg`, `favicon-32.png` and `apple-touch-icon.png` (replacing the old inline data-URI favicon).
  - Link preview: `og:image` and `twitter:image` point at https://theologytimeline.com/og-image.png, and `twitter:card` is `summary_large_image`.
  - Centred grey #4A4A4A header: orange #F7931A book outline, white title, light-grey subtitle, Reading pill and "Report a possible error" link centred on one line with the wider gap (32 px desktop, 20 px mobile), restyled light/white tabs with an orange underline, and the sticky grey tab bar.
- **How:** `SITE_ICON_LIVE = True` in `tools/build_preview.py`, then the `--live` build.
- **Unchanged:** the title, description, canonical URL and both Google Search Console verification tags. Staging (`/preview/`) is byte-identical to before and keeps its "STAGING · " title prefix, noindex tag and staging banner; live has none of these.
- **Tests:** the full suite passed on both the live root and staging locally; no test or `mode_check.py` change was needed.

### 6:33 PM CST: More space between the Reading pill and the Report link in the centred header (staging only, `/preview/`; John reviews before live)
- **Change (John [pt101u], "just center it the way it is now but space the pill and the report a possible error out a bit more"):** the centred Option A header is kept exactly as in 44c2aa8; only the gap between the Reading pill ("Start: Era 1 · Genesis 1–11") and the "Report a possible error" link is widened, from 0.5 rem (8 px) to 2 rem (32 px) on desktop and 1.25 rem (20 px) on mobile. If the two wrap onto separate lines on very narrow screens (about 320 px), the vertical gap is 0.75 rem (12 px). The pair stays centred as a group.
- **How:** CSS only, in the staging-only grey-header block of `tools/build_preview.py` (gated by `SITE_ICON_LIVE = False`): `column-gap` / `row-gap` on the pill and link container. `preview/index.html` rebuilt with the staging build; a `--live` build leaves `index.html` byte-identical.

### 6:09 PM CST: Centred grey header, Option A (staging only, `/preview/`; John reviews before live)
- **Option A (John [pt97u], "Shouldnt this be centered?"):** in the grey brand row the orange book and the "Theology Timeline Studio" title sit together as a centred group (book left of title); the subtitle is centred beneath; the Reading pill and the "Report a possible error" link are centred on one line beneath that (on narrow screens they wrap and each line is centred). The nav tabs are centred, and each wrapped row is centred on mobile; the active tab keeps its orange underline.
- **How:** CSS only, in the staging-only block of `tools/build_preview.py` (gated by `SITE_ICON_LIVE = False`). `display: contents` on the two wrapper `<div>`s lifts the book, `<h1>`, subtitle and controls into one grid on the brand row, so the DOM order and all ids are unchanged. The book `<div>` is excluded from `display: contents` so it keeps its 3.5 rem / 5.5 rem size.
- **Unchanged:** colours and contrast, the sticky tab bar and the scroll behaviour (brand row scrolls away, tab bar stays).
- **Option B** (pill and Report link on the right of the brand row on screens 1152 px and wider) was prepared and screenshotted locally only; it is not committed or deployed.

### 5:49 PM CST: Grey header banner like the link-preview image; book stroke set directly (staging only, `/preview/`; John reviews before live)
- **Book colour check:** John saw the header badge's book outline as pale cream/white. In headless Chrome on the box, the deployed staging badge computed `stroke` was already `rgb(247, 147, 26)` (#F7931A) on the `<svg>` and the `<path>`, in light and dark colour schemes, and zoomed screenshots showed an orange book. No CSS rule or script in the page changes the stroke, colour or filter of the header badge or its SVG, and there is no `!important` on `.text-amber-300`. The page could not reproduce the pale book; a stale cached copy in the browser is the most likely explanation (GitHub Pages sends `cache-control: max-age=600`).
- **Made robust:** the staging header book no longer relies on `currentColor` / `text-amber-300`. `stroke="#F7931A"` is set directly on the `<svg>` and the `<path>`, and CSS adds `.tts-brand-book svg, .tts-brand-book svg path { stroke: #F7931A !important; }`. The badge square (`bg-stone-900` rounded square) is removed; the book is a larger outline on the banner.
- **Header restyled like `og-image.png` (John's specifics):** flat #4A4A4A banner; large white Newsreader title "Theology Timeline Studio" (48 px desktop, 32 px mobile); subtitle "Free Chronological Bible Study · Creation to Revelation · Choose Your Canon" in light grey #D4D4D4. The progress pill ("Start: Era 1 · Genesis 1–11") has a transparent fill, an orange #F7931A border, an orange dot and white text; the header "Report a possible error" link is light grey #D4D4D4 underlined and turns orange on hover. Nav tabs: inactive #E5E5E5, active white with an orange #F7931A underline, hover white with an orange underline. Mobile tab wrapping is unchanged.
- **Sticky behaviour:** the brand row (book, title, subtitle, pill, Report link) is no longer sticky and scrolls away. The tab bar is moved out of `<header>` into its own wrapper `.tts-tabbar` with `position: sticky; top: 0`, so only a slim grey tab bar stays at the top (about 43 px on desktop; on mobile the wrapped tabs make it about 127 px, the same as before).
- **Contrast on #4A4A4A:** white 8.86:1, #E5E5E5 7.04:1, #D4D4D4 5.98:1 (all AA for text); #F7931A 3.86:1, used only for the book outline, borders, dot and underlines (above the 3:1 needed for graphics).
- **Build:** gated by `SITE_ICON_LIVE = False` in `tools/build_preview.py`; a `--live` build leaves `index.html` unchanged (checked).

### 5:27 PM CST: Site icon and social link-preview image (staging only, `/preview/`; John reviews before live)
- **Icon design (John's choice):** the site's own header badge, kept minimal: a plain flat rounded square (rounded-lg) in neutral grey **#4A4A4A** with the Heroicons outline "book-open" (MIT) in Bitcoin orange **#F7931A**. Rendered from SVG with cairosvg, so it is crisp at every size.
- **New files in the repo root (shared; the live page does not reference them yet):** `favicon.ico` (16/32/48, rounded corners transparent; the stroke is thickened slightly at 16 and 32 px for legibility), `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png` (180×180, full square, grey to the edges), `icon-512.png` (512×512, full square) and `og-image.png` (1200×630: flat #4A4A4A background, the orange book on the left, "Theology Timeline Studio" in white, the subtitle "Free Chronological Bible Study · Creation to Revelation · Choose Your Canon" and "theologytimeline.com" in light grey). Because the badge and the og-image background are the same grey, the rounded square is not visible on the og-image; only the orange book shows.
- **Staging head tags:** the old inline SVG favicon is replaced on staging by `<link rel="icon">` for `/favicon.ico`, `/favicon.svg` and `/favicon-32.png`, plus `apple-touch-icon`. Added `og:image` (https://theologytimeline.com/og-image.png) with `og:image:width` 1200, `og:image:height` 630 and `og:image:alt`, `twitter:image` and `twitter:image:alt`; `twitter:card` changes from `summary` to `summary_large_image`.
- **Staging header badge:** background stone-900 → #4A4A4A and book amber-300 → #F7931A, set with an inline style (the compiled Tailwind CSS has no classes for these colours).
- **Build:** all of this is gated in `tools/build_preview.py` by `SITE_ICON_LIVE = False`, so a `--live` build leaves the live `index.html` unchanged (checked). Setting it to `True` adds the same tags and badge colours to live.
- **Tests:** `tools/mode_check.py` "favicon link present" now accepts one or more `rel="icon"` links (staging has three).

### 4:45 PM CST: Search-phrase wording published to live, page title shortened (John approved [pt87u])
- **Search phrases:** the wording staged at 4:25 PM CST (Start Here heading and text, Timeline heading, 400-Year Bridge overview, "Why the 400-Year Bridge Is Included") is now on the live `index.html` too. It comes from the same `tools/build_preview.py` replacements, so both builds match apart from the staging prefix, noindex and banner.
- **Title:** "Theology Timeline Studio – Free Bible Study from Creation to Revelation" → **"Theology Timeline Studio – Chronological Bible Study"** (52 characters) in `<title>`, og:title, twitter:title and JSON-LD `alternateName`, set through `SEO_TITLE` in `tools/build_preview.py`. Staging keeps "STAGING · " and noindex. `tools/mode_check.py` now expects the new live title.
- **Header subtitle** (under the "Theology Timeline Studio" h1): "NLT + 1–3 Enoch · 8 Eras & 400-Year Bridge · Non-Denominational Lens" → **"Free Chronological Bible Study · Creation to Revelation · Choose Your Canon"**, set in `tools/build_preview.py` for both builds. No test checked the old subtitle.
- **Unchanged:** the description (155 characters), both Google verification tags (8o4kYf… and ceo3A6…), canonical/og:url (https://theologytimeline.com/), and the sitemap (lastmod 2026-12-10).

### 4:25 PM CST: Search phrases in existing copy (staging only, `/preview/`; John reviews before live)
- Wording only, no new features. Changes are `rep()` calls in `tools/build_preview.py`, so a later `--live` build picks them up; the live `index.html` is not changed in this commit.
- **Start Here, heading:** "A Beginner’s Primer to the Bible and This Studio" → "A Beginner’s Primer to the Bible in Chronological Order".
- **Start Here, "How it is organized":** "This studio puts them back in story order." → "This studio puts them back in story order, so you can follow a chronological Bible reading plan and read the Bible in chronological order."
- **Start Here, "What the Bible is":** added: "The books found in Catholic and Orthodox Bibles but not in Protestant ones are called deuterocanonical; Protestants often call them the Apocrypha. Readers who want a chronological Catholic Bible reading plan, or the Bible with the Apocrypha in chronological order, can choose **Catholic** under **Your canon** below. That setting shows the optional deuterocanonical readings (1–2 Maccabees and Wisdom of Solomon) in their place on the 400-Year Bridge, each tagged Deuterocanonical."
- **1. Timeline & Reading Plan, heading:** "Your Complete Journey Through Redemptive History" → "Your Complete Journey Through Redemptive History: The Interactive Bible Timeline".
- **400-Year Bridge overview (era card):** added at the start: "These four centuries are the intertestamental period, sometimes called the “400 years of silence.” The phrase “400 years of silence” refers to the lack of new prophetic books in the Protestant canon between Malachi and the New Testament, not to a lack of history."
- **4. How to Use, "Why the 400-Year Bridge Is Included":** added: "Those centuries are the intertestamental period, sometimes called the “400 years of silence.”"
- Not changed: page title and description (the title is already 71 characters), no FAQ section exists so no FAQPage JSON-LD was added, and the page has no images so no alt text.

### 4:12 PM CST: Second Google Search Console verification tag (live + build template)
- Added `<meta name="google-site-verification" content="ceo3A6ORLdYNcDbuzcy5AEYxu0vq58udggc1ZTi2oQ4" />` directly after the existing `8o4kYf_4DfL9koNimxmvItY2iPpuSEnO51YyMf4RkDA` tag, in the live `index.html` and in the `tools/build_preview.py` template (`GOOGLE_VERIFICATION_2`), so both the `--live` and preview builds keep both tags. Nothing else on the live page changed.

### 3:50 PM CST: Rebrand to "Theology Timeline Studio" and custom domain theologytimeline.com (John approved)
- **Name:** "Chronological Theology Studio" is now **Theology Timeline Studio** in the page title (live: "Theology Timeline Studio – Free Bible Study from Creation to Revelation"; staging keeps the "STAGING · " prefix and noindex), the page heading, the "How to Use & Navigate" heading, og:site_name, og:title, twitter:title, JSON-LD name and alternateName, `tools/mode_check.py`, README, docs and the `tools/build_preview.py` templates (the build renames the headings, so `archive/v2-index.html` stays read only). Older CHANGELOG entries keep the name they were written under.
- **Not renamed on purpose:** the repository (`chronological-theology-studio`), the saved-progress key `APP_ID` (`chronological-theology-studio`; renaming it would break backups and import), the backup file name `chronological-theology-progress-….json`, and the Google Site address (`sites.google.com/view/chronological-theology-studio1`).
- **Domain:** `CNAME` file added (`theologytimeline.com`). Canonical, og:url, JSON-LD url and `sitemap.xml` now use `https://theologytimeline.com/`. `/preview/` stays noindex. The Google verification meta is unchanged. The staging banner links to `theologytimeline.com`.
- **Note for readers:** saved progress lives in the browser per web address, so progress saved at the old johnquinby79.github.io address does not appear at theologytimeline.com. Export a backup before switching and import it at the new address (the format is unchanged).
- Tests: see the release report; only `tools/mode_check.py` checked the old name.

### 3:25 PM CST: LIVE RELEASE: canon filter goes live (John approved [pt63u])
- The live root `index.html` now has the full canon-filter staging build: the **Your canon** picker (Start Here and beside the Canon Key), **Protestant as the default**, the five fixes of the second round (eb-3 split, Red Threads split, ebq05 relabel, second Bridge guide, Canon Key follows the setting), the indigo picker panels, collapsed "The text says" / "Translation notes" groups in Key Word Studies, the "Begin with Era 1 →" button below the picker, and the pacing guide that follows the canon (Protestant 1189 chapters; Catholic and Orthodox 1239; Ethiopian 1316; Show everything 1468).
- `tools/build_preview.py --live` now applies `tools/canon_build.py`. The live search head is kept: title, canonical, Open Graph, Twitter, JSON-LD and the Google verification meta. `sitemap.xml` lastmod is 2026-12-10 (already today).
- **Search description changed** (meta description, og:description, twitter:description and JSON-LD description, in `tools/build_preview.py`):
  - old: "Free, non-denominational, chronological Bible study from Creation to Revelation. Scripture-first, with reading plans, word studies, and comprehension checks."
  - new: "Free, non-denominational, chronological Bible study from Creation to Revelation. Readers can choose their canon: Protestant, Catholic, Orthodox, Ethiopian." (155 characters)
- Tests: gd_all, think_quiz, words, tit, toggle, ui and live_test now choose Show everything on the live root too (the live root defaults to Protestant); Counts, local live root and staging, Show everything: gd_all_test 1162/1162, think_quiz_test 1384/1384, words_test 620/620, tit_test 542/542, toggle_test 173/173 desktop and 173/173 mobile, ui_test no errors; canon_test all 5 settings × desktop and mobile pass on both; live_test 44/44 on the live root and 46/46 on staging (staging has two extra banner checks); mode_check passes on the live root.

### 1:25 PM CST: Pacing guide grows for longer canons (STAGING ONLY; live `index.html` unchanged)
- **Chapter counts for the canon-filtered blocks** (John approved): e1-2 "1 Enoch 1–108" = 108; e1-3 "2 Enoch" = 73 (longer recension, Andersen in Charlesworth, *Old Testament Pseudepigrapha* 1, 1983, which continues the numbering through the Melchizedek chapters 69–73; the shorter recension ends at 67); e7-5 "3 Enoch" = 48 (Odeberg 1928; Alexander in Charlesworth 1983); eb-5 "1 Maccabees 1–16" = 16; eb-6 "2 Maccabees 1–15" = 15; eb-7 "Wisdom of Solomon 1–19" = 19. **eb-3** (Bridge, "1 Enoch (Second Temple Literature)") stays at 0: it names no reading range, and e1-2 already assigns all of 1 Enoch, so counting it would count 1 Enoch twice.
- **Pacing totals** now add up every block shown in the selected canon, including the optional Bridge readings (eb-5, eb-6, eb-7). Progress tracking is unchanged (it still leaves optional blocks out). The Bridge row shows its chapter number and day ranges when it has readings; in Protestant it still shows "—" and "Read alongside (no chapters)".
- Totals: Protestant 1189 (≈3.3 / ≈6.5 a day, unchanged); Catholic 1239 (≈3.4 / ≈6.8); Eastern Orthodox 1239 (≈3.4 / ≈6.8); Ethiopian Orthodox 1316 (≈3.6 / ≈7.2); Show everything 1468 (≈4.0 / ≈8.1).
- **Summary wording:** Protestant keeps today's sentence exactly. The other settings read, for example (Catholic): "1239 chapters in this setting (each psalm counts as one): the 66-book plan plus 1 Maccabees, 2 Maccabees and Wisdom of Solomon (the optional Bridge readings are counted here but not in progress). 1-year plan ≈ 3.4 chapters a day; 6-month plan ≈ 6.8 chapters a day. 1 Enoch, 2 Enoch and 3 Enoch are not shown in this setting."
- canon_test: new pacing checks per setting (expected totals and per-era totals, recomputation from the visible blocks, day ranges recomputed, Protestant wording unchanged, block chapter counts), desktop and mobile.

### 1:00 PM CST: "Your canon" panels coloured, word-study lines collapsed, Begin button moved below the picker (STAGING ONLY; live `index.html` unchanged)
- **Your canon panels** (Start Here and beside the Canon Key): indigo tinted panel (`#eef2ff`) with a 1px `#c7d2fe` outline and a 4px `#4f46e5` left border, bold indigo-900 label (`#312e81`), and the select outlined in indigo-600 with bold indigo-950 text so the chosen canon stands out. Indigo is already used for tinted panels on the site and is not a canon badge colour (emerald Protestant, fuchsia Extra-Canonical, orange Deuterocanonical, purple 400-Yr Context). Contrast: label 10.22:1, status text 9.19:1, select text 15.99:1, select border 5.62:1 (WCAG AA).
- **Pacing guide and canon:** no change was needed. Every block the canon filter can hide has no chapter count (`ch: 0`): e1-2 (1 Enoch), e1-3 (2 Enoch), eb-3 (1 Enoch), eb-5 (1 Maccabees), eb-6 (2 Maccabees), eb-7 (Wisdom of Solomon) and e7-5 (3 Enoch), and the site stores no per-block reading-time data. So the pacing guide already shows the same figures in every setting: 1189 chapters; 1-year plan ≈ 3.3 a day; 6-month plan ≈ 6.5 a day; per era 92 / 188 / 242 / 232 / 175 / — (Bridge) / 89 / 149 / 22. canon_test now checks this against Show everything and against a recomputation from the block data.
- **Key Word Studies:** "The text says" and "Translation notes" are now collapsed by default under a +/− button (same look as the Go Deeper branch buttons; `aria-expanded`/`aria-controls`; Enter and Space work). The lines stay in the HTML. The 8 "The text is silent" lines are not in either part, so they stay visible; on one Bridge card a silent line sits between two "The text says" lines, which gives that card two "The text says" groups. The groups use their own `ws-group` classes, not `gd-branch-btn`, because reusing the Go Deeper class attached Go Deeper's branch handler and made toggle_test count them (285/293).
- **Start Here order:** the "Begin with Era 1 →" button moved out of the "How to use this studio" box to below the "Your canon" picker, under a short cue "Choose your canon, then begin." Same button markup and handler (`data-goto-tab="timeline"`), no modal. No existing test selected the button by position; canon_test has new checks for the order and that the button opens the Timeline.
- Tests (staging, Show everything): canon_test 5 settings × desktop and mobile all pass; gd_all_test 1162/1162, think_quiz_test 1384/1384, words_test 620/620, tit_test 542/542, toggle_test 173/173 desktop and 173/173 mobile, ui_test no errors, live_test 46/46. Live root: live_test 44/44. Rebuilding with `--live` gives a byte-identical `index.html`.

### 12:30 PM CST: Canon filter, second round: Protestant first, eb-3 and Red Threads splits, ebq05 relabelled, second Bridge guide, Canon Key follows the setting (STAGING ONLY; live `index.html` unchanged)
- **Protestant is now the default** for new visitors (first in the list, as before); a saved choice always wins. Picker note updated. Details, sources and counts: [docs/CANON_FILTER.md](docs/CANON_FILTER.md).
- **eb-3 split** into eb-3a "Dead Sea Scrolls (Second Temple Literature)" (400-Yr Context, tracked, shown in every setting; four Go Deeper items moved, none added) and eb-3 "1 Enoch (Second Temple Literature)" (still filtered; keeps its id and saved progress).
- **Red Threads**: "Maccabees & 1 Enoch" split into "Maccabees" (always shown) and "1 Enoch" (filtered); the sentence was divided, not rewritten.
- **ebq05** relabelled as a Jude 14–15 question: "Extra-canonical (1 Enoch)" prefix and tag removed; shown in every setting.
- **Second Bridge guide** (era-bridge-t1), untagged, shown in every setting: Daniel 8 and 11, Malachi 3–4, Matthew 11 and 24, Mark 1, John 1 and 10, Galatians 4; Daniel 11 read side by side (historical, type of Antichrist, final Antichrist). 22 items; 80 scripted checks, 0 failures, every passage opened in the NLT: [docs/verification/tit-bridge-t1-log.md](docs/verification/tit-bridge-t1-log.md).
- **Canon Key legend** shows only the badges that apply to the chosen setting.
- Left as they were: passing Enoch mentions, Enoch headings and names, the Jude questions qz07 and e7q19, the Ethiopian setting hiding 1–2 Maccabees.
- New files: `tools/canon_content.py`, `tools/canon_verify_bridge_guide.py`, `docs/verification/tit-bridge-t1-log.md`. The existing click tests now choose Show everything on staging URLs before the page loads, so their counts stay comparable.
- Counts changed on purpose (Show everything, staging): gd_all_test 1142 → 1162 (+20, new block eb-3a on desktop and mobile); tit_test 518 → 542 (+24, new guide on desktop and mobile); unchanged: think_quiz_test 1384, words_test 620, toggle_test 173/173, ui_test no errors, live_test 46 on staging and 44 on the live root. Per-setting counts and the reason for each change are in docs/CANON_FILTER.md.
- Canon test: 5 settings × desktop and mobile all pass; Protestant shows 0 deuterocanonical or extra-canonical items, badges and Enoch nodes; new checks for the default, saved choice, eb-3a, the history node, ebq05, the second Bridge guide and the Canon Key.

### 11:45 AM CST: "Your canon" filter, STAGING ONLY (`/preview/`; live `index.html` unchanged)
- New **Your canon** picker in Start Here and beside the Canon Key in Reading Blocks: Protestant (66), Catholic, Eastern Orthodox, Ethiopian Orthodox, Show everything (default). Saved in its own `localStorage` key (`cts-canon-v1`); saved progress and backups are unchanged. It hides readings and quoted passages from books outside the chosen canon; 400-Year Context history always stays; 2 Enoch and 3 Enoch appear only under Show everything. Progress, era counts, Comprehension Check totals and Red Threads milestone counts follow the setting; statuses and answers for hidden items are kept.
- Canon lists, sources (Westminster Confession 1.2–1.3; Catechism of the Catholic Church 120; OCA; American Bible Society chart; EOTC "The Canonical Books"; Cowley 1974; Wikipedia comparison table), what is tagged, counts per setting and 9 items for John's decision: [docs/CANON_FILTER.md](docs/CANON_FILTER.md).
- Tagged by book: 7 reading blocks, 39 Go Deeper items, 6 Comprehension Check questions, 1 Key Word Studies line, 1 Think It Through guide (+2 items), 3 Red Threads nodes. One tagged item (era-5-t0, Greek Esther, a tradition statement) is left visible as a passing mention.
- New files: `tools/canon_ui.js`, `tools/canon_build.py` (called by `tools/build_preview.py` only for the staging build), `tools/canon_test.py`. Rebuilding with `--live` gives a byte-identical `index.html`.
- Tests on staging: canon test all 5 settings × desktop and mobile pass (Protestant: 0 deuterocanonical or extra-canonical items, badges or thread nodes; no page wider than the screen); Show everything counts unchanged: Go Deeper 1142/1142, Think it through and Comprehension Check 1384/1384, Key Word Studies 620/620, guides 518/518, toggles 173/173 desktop and 173/173 mobile, UI test no errors, go-live test 46/46. Live root: go-live test 44/44, UI test no errors.

### 11:15 AM CST: Search-engine tags, Google verification tag, and sitemap.xml
- Search-engine tags added in the build (`tools/build_preview.py`), so every rebuild of the live root `index.html` and the staging copy `preview/index.html` keeps them. `archive/v2-index.html` is unchanged.
- New page title: "Chronological Theology Studio – Free Bible Study from Creation to Revelation" (staging keeps its "STAGING · " prefix and `noindex` tag). New meta description (157 characters): "Free, non-denominational, chronological Bible study from Creation to Revelation. Scripture-first, with reading plans, word studies, and comprehension checks."
- Added `<link rel="canonical">` pointing to the live root URL; Open Graph tags (`og:type` website, `og:site_name`, `og:title`, `og:description`, `og:url`, `og:locale`); Twitter card tags (`twitter:card` summary, `twitter:title`, `twitter:description`); and JSON-LD structured data (`WebSite` + `LearningResource`: name, description, url, `inLanguage` en, `isAccessibleForFree` true). No `og:image`: the repository has no suitable image.
- Google Search Console verification tag added: `<meta name="google-site-verification" content="8o4kYf_4DfL9koNimxmvItY2iPpuSEnO51YyMf4RkDA" />` (value held in `GOOGLE_VERIFICATION` in `tools/build_preview.py`).
- New root [`sitemap.xml`](https://johnquinby79.github.io/chronological-theology-studio/sitemap.xml) lists the live root URL with `lastmod` 2026-12-10. No robots.txt: it only works at the domain root, `johnquinby79.github.io`, which this repository does not control.
- `tools/mode_check.py`: the live title check now expects the new title.
- Tests on the live build: Go Deeper all eras 1142/1142; Think it through and Comprehension Check 1384/1384; Key Word Studies 620/620; Think it through guides 518/518; toggles 173/173 desktop and 173/173 mobile; UI test no errors; go-live test 44/44.

### Decision emails now sent from a no-reply address (docs only)
- [docs/FEEDBACK_PROCESS.md](docs/FEEDBACK_PROCESS.md), section 6: decision emails are sent from `noreply@jrkrholdingsllc.com` (send-as alias on the `ourteam@jrkrholdingsllc.com` account, display name "Chronological Theology Studio"; Gmail connector `user-Gmail--ourteam`, `send_email`, `from: noreply@jrkrholdingsllc.com`). A Gmail filter deletes mail sent to that address, so replies never reach John. All four templates end, after the signature, with a blank line and "This is an automated message from an unmonitored address. Please do not reply." The Declined template now invites resubmission through the site's Report a Possible Error form, not by replying. Approved by John on 2026-12-10.

### Feedback process: decision emails to submitters; process for Deferred items (docs only)
- [docs/FEEDBACK_PROCESS.md](docs/FEEDBACK_PROCESS.md): new section **6. Decision emails**. The form has an optional final question, "Your email (optional)". After a decision is recorded (for Published, only after the deploy succeeds), the submitter gets one plain-text email from `ourteam@jrkrholdingsllc.com` for Published, Declined or Deferred, and for a Deferred item later Built or Declined; never for Test or spam/bad-faith submissions, and only to the address in that submission. John gave standing authorization for exactly these emails. Columns are found by header name; `Emailed <date>` is added at the end of the Decision note, and the feedback log records the email or "Email failed". Includes four templates.
- New section **5. Deferred items**: Deferred covers feature requests and new-content ideas that are not corrections. The monthly report lists every open Deferred item, carry-overs included, in "Deferred items awaiting your decision", numbered with a build/decline recommendation; John answers yes or no per item; yes items are built and published under the full process and marked Published, no items are marked Declined; unanswered items roll into the next report.
- Docs only: no site content or built HTML changed.

### Feedback tracking by Timestamp; Status and Decision note columns on the responses sheet
- Responses sheet "Site Feedback Submissions (Responses)", tab "Form Responses 1": added **H = Status** (dropdown: Published, Declined, Deferred, Test (logged only)) and **I = Decision note**, to the right of the form-answer columns A–G.
- Tracking switched from row numbers to the form's Timestamp: `docs/verification/feedback-state.json` is now `{"processed_timestamps": []}`; `docs/verification/feedback-log.md` has a Timestamp column; `docs/FEEDBACK_PROCESS.md` explains finding rows by Timestamp, the TEST rule (validated and logged, Status "Test (logged only)", never published), and that sorting or deleting rows is safe.

### Error reports now go to a Google Form; header link added
- Every **Report a possible error** link now opens John's Google Form instead of a pre-filled GitHub issue (no GitHub account needed). The per-section links (Go Deeper layers, Think It Through, Key Word Studies) pre-fill **Which era?** and **Which section?** (dropdowns) and **Which item?**. The form entry ids are constants in `tools/gd_ui.js` (`REPORT_ENTRY_ERA`, `REPORT_ENTRY_SECTION`, `REPORT_ENTRY_ITEM`).
- A small **Report a possible error** link was added to the page header (live and staging). It opens the plain form. The staging banner's link now opens the form too.
- New: [docs/FEEDBACK_PROCESS.md](docs/FEEDBACK_PROCESS.md) (weekly review of form responses, validation under the accuracy standard, verified fixes published without owner review per John's authorization of 2026-12-10, monthly report), [docs/verification/feedback-log.md](docs/verification/feedback-log.md), and [docs/verification/feedback-state.json](docs/verification/feedback-state.json) (processed-row marker).
- `tools/live_test.py` now checks the Google Form links (era and section option texts, item, header link, no remaining GitHub-issue links).

## 2026-12-09

### 10:05 PM CST: GO LIVE: v3 is now the live page
- The live root page (`index.html`) is now the v3 build: Go Deeper, “Think it through”, Key Word Studies and the Comprehension Check for every era and the Intertestamental Bridge, plus the Live Seminar Prompt. John approved the go-live. The Google Site embed points at the root URL, so it shows v3 too.
- **Rollback copy:** the previous live page (blob `f6f66c5`) is kept as [`archive/v2-index.html`](archive/v2-index.html) with a `noindex` tag. To roll back, copy it over `index.html` (removing that one tag line) and commit, or revert [ca17297](https://github.com/Johnquinby79/chronological-theology-studio/commit/ca17297).
- **Staging:** `preview/` stays as the staging copy (not indexed, “Staging copy” banner). `python3 tools/build_preview.py` builds staging; `python3 tools/build_preview.py --live` builds the live root. Both build from `archive/v2-index.html`.
- **Saved progress:** unchanged storage key (`theology_studio_state_v2`). v2 progress (reading statuses, seen quiz answers, selected era) loads as before; new quiz progress is saved under new keys (`<era>-q100+i`, `quizBatch`) that cannot clash with v2’s (`<era>-q0…`). A v2-format export still imports. Checked by `tools/live_test.py`.
- Other changes: inline favicon (clears the console 404); the “Report a possible error” issue body names the live or staging page; the global preview banner is gone from the live page (the per-section Report links remain).
- Commits: [3d7de92](https://github.com/Johnquinby79/chronological-theology-studio/commit/3d7de92) (archive), [2154a52](https://github.com/Johnquinby79/chronological-theology-studio/commit/2154a52) (build `--live`, helpers), [7c0bfc8](https://github.com/Johnquinby79/chronological-theology-studio/commit/7c0bfc8) (staging copy, adapted tests), [ca17297](https://github.com/Johnquinby79/chronological-theology-studio/commit/ca17297) (go-live root page). Docs and records: the commit after these.
- Live tests at https://johnquinby79.github.io/chronological-theology-studio/ after the Pages deploy (page matches the build byte for byte; also checked the staging copy and the archive copy): Go Deeper all eras 1142/1142; Think it through and Comprehension Check 1384/1384; Key Word Studies 620/620; Think it through guides 518/518; toggles 173/173 desktop and 173/173 mobile; Era 1 UI test passed with no console errors; go-live test (migration, export/import, report links, no console or HTTP errors) 34/34 on live and on staging. Google Site check: the embedded frame loads the root URL and contains the v3 data; no banner. Drive copy: `chronological_theology_studio_v3.html` in the Bible Study folder.

### 8:20 PM CST: Key Word Studies and Comprehension Check rollout to Eras 2–8 and the Bridge (complete; still preview only)
- Repository record: added this changelog and a toggle click test (`tools/toggle_test.py`) that had only been kept on the working computer.
- Per-era entries are added below as each era is committed.
- 8:23 PM CST: changelog and toggle test: [a594ac4](https://github.com/Johnquinby79/chronological-theology-studio/commit/a594ac4).
- 8:35 PM CST, Era 2 (content and logs only; not yet in the preview): Key Word Studies **15** words (Torah and Goel kept and re-verified; 2 unsourced claims cut or narrowed) and Comprehension Check **20** questions (the original Tabernacle question replaced). Tools generalized for every era: [aa4be2e](https://github.com/Johnquinby79/chronological-theology-studio/commit/aa4be2e). Content and logs: [a9b702b](https://github.com/Johnquinby79/chronological-theology-studio/commit/a9b702b), [5bbe141](https://github.com/Johnquinby79/chronological-theology-studio/commit/5bbe141), [8a65192](https://github.com/Johnquinby79/chronological-theology-studio/commit/8a65192). Logs: [era-2-wordstudies-log.md](docs/verification/era-2-wordstudies-log.md), [era-2-quiz-log.md](docs/verification/era-2-quiz-log.md).
- 8:49 PM CST, Era 3 (content and logs only): Key Word Studies **14** words (279/279 mechanical checks; 7 lines rewritten in the blind check; Hevel kept by documented exception, studied at Psalm 39:5 because its Ecclesiastes 1:2 sense is a translation note) and Comprehension Check **20** questions (222/222; the original Samuel–Kings vs Chronicles question replaced). Greek/Hebrew tool support (Berean Greek with Strong’s alignment; English-numbered Hebrew fallback): [90e3c93](https://github.com/Johnquinby79/chronological-theology-studio/commit/90e3c93), [1c2d841](https://github.com/Johnquinby79/chronological-theology-studio/commit/1c2d841). Content: [15a2a47](https://github.com/Johnquinby79/chronological-theology-studio/commit/15a2a47), [ad30c9d](https://github.com/Johnquinby79/chronological-theology-studio/commit/ad30c9d). Logs: [era-3-wordstudies-log.md](docs/verification/era-3-wordstudies-log.md), [era-3-quiz-log.md](docs/verification/era-3-quiz-log.md).
- 8:55 PM CST, Era 4: **13** words (243/243; 2 rewritten) and **20** questions (222/222; the original empires question narrowed to 2 Kings 17:6 and 25:8–10). Commits: [e99f943](https://github.com/Johnquinby79/chronological-theology-studio/commit/e99f943), [fc5ff3c](https://github.com/Johnquinby79/chronological-theology-studio/commit/fc5ff3c). Logs: [era-4-wordstudies-log.md](docs/verification/era-4-wordstudies-log.md), [era-4-quiz-log.md](docs/verification/era-4-quiz-log.md).
- 9:01 PM CST, Era 5: **10** words (203/203; 4 rewritten; Apokalypsis moved to Era 8, where the word occurs) and **20** questions (222/222; 3 rewritten; the original 539 BCE question narrowed to Ezra 1:1–3). Verifier now reads Aramaic verses through the OSHB lemma tagging. Commits: [9096235](https://github.com/Johnquinby79/chronological-theology-studio/commit/9096235), [505ed90](https://github.com/Johnquinby79/chronological-theology-studio/commit/505ed90), [ad2f304](https://github.com/Johnquinby79/chronological-theology-studio/commit/ad2f304). Logs: [era-5-wordstudies-log.md](docs/verification/era-5-wordstudies-log.md), [era-5-quiz-log.md](docs/verification/era-5-quiz-log.md).
- 9:08 PM CST, Era 6 (first Greek era): **13** words (268/268; 9 rewritten; Euangelion and Metanoia kept, the imperial-herald and “not just feeling guilty” claims cut) and **18** questions (200/200; the original euangelion-background question replaced). Commits: [0d301d1](https://github.com/Johnquinby79/chronological-theology-studio/commit/0d301d1), [bdabd78](https://github.com/Johnquinby79/chronological-theology-studio/commit/bdabd78). Logs: [era-6-wordstudies-log.md](docs/verification/era-6-wordstudies-log.md), [era-6-quiz-log.md](docs/verification/era-6-quiz-log.md).
- 9:14 PM CST, Era 7: **11** words (217/217; 6 rewritten; Pistis and Ekklesia kept, “allegiance” and “counter-cultural assembly” claims cut) and **20** questions (222/222; 4 rewritten; 1 question tagged extra-canonical for 3 Enoch, answered from Genesis 5:24; the original Acts 15 question kept and narrowed). Commits: [42cd2f3](https://github.com/Johnquinby79/chronological-theology-studio/commit/42cd2f3), [dcc5580](https://github.com/Johnquinby79/chronological-theology-studio/commit/dcc5580). Logs: [era-7-wordstudies-log.md](docs/verification/era-7-wordstudies-log.md), [era-7-quiz-log.md](docs/verification/era-7-quiz-log.md).
- 9:17 PM CST, Era 8: **5** words (98/98; 3 rewritten; Martys and Kainos kept, “under Rome” and “renewed rather than replaced” claims cut) and **6** questions (68/68; the original “full circle” question narrowed to Revelation 22:1–2). Commits: [04d2eb8](https://github.com/Johnquinby79/chronological-theology-studio/commit/04d2eb8), [3b26309](https://github.com/Johnquinby79/chronological-theology-studio/commit/3b26309). Logs: [era-8-wordstudies-log.md](docs/verification/era-8-wordstudies-log.md), [era-8-quiz-log.md](docs/verification/era-8-quiz-log.md).
- 9:25 PM CST, Intertestamental Bridge: Key Word Studies **2** Greek words (47/47 mechanical checks; 1 line rewritten in the blind check): Synagōgē (kept; “absent in the Old Testament” and “grew during exile” not carried over, since the KJV and ASV of Psalm 74:8 read “synagogues”) and Enkainia (John 10:22, with a tagged deuterocanonical line from 1 Maccabees 4:59 and a translation note on the NLT’s “Hanukkah”). The Septuagint card was cut (a translation’s name, not a word in the text; its “two-thirds” figure had no source). Comprehension Check **6** questions (68/68; 2 rewritten): 4 deuterocanonical (1 Maccabees 1:54 and 4:59, 2 Maccabees 7:9, Wisdom 3:1), 1 extra-canonical (1 Enoch, answered only from Jude 14–15), and Luke 2:1 replacing the original 63 BCE question. Commits: [00775d1](https://github.com/Johnquinby79/chronological-theology-studio/commit/00775d1), [c252f72](https://github.com/Johnquinby79/chronological-theology-studio/commit/c252f72), [34e1ae1](https://github.com/Johnquinby79/chronological-theology-studio/commit/34e1ae1). Logs: [bridge-wordstudies-log.md](docs/verification/bridge-wordstudies-log.md), [bridge-quiz-log.md](docs/verification/bridge-quiz-log.md). Correction in the same push: the Era 7 quiz log now counts 4 rewritten questions, not 5 (a “SUPPORTED” note had been counted as a rewrite).
- 9:34 PM CST, preview build: every era and the Bridge now show their own Key Word Studies and Comprehension Check pools, two at a time. Word cards are labeled Hebrew (WLC), Aramaic (WLC) or Greek (Berean GNT); deuterocanonical and extra-canonical questions and word lines carry their canon badge, and deuterocanonical references open in NRSVUE. Saved progress uses each era’s own keys (Era 1’s existing `era-1-q100+i` and `quizBatch['era-1']` are unchanged). Banner updated. Commits: [637f9a0](https://github.com/Johnquinby79/chronological-theology-studio/commit/637f9a0) (build and interface), [a3f5ec1](https://github.com/Johnquinby79/chronological-theology-studio/commit/a3f5ec1) (preview page and tests), [3890913](https://github.com/Johnquinby79/chronological-theology-studio/commit/3890913) (tests and tools README).
- Live preview tests after the Pages deploy (9:34 PM CST): Go Deeper all eras 1138/1138; Think it through and Comprehension Check, all eras 1383/1384 (the one failure is the known favicon 404); Key Word Studies, all eras 620/620; Think it through guides 514/514; toggles 173/173 desktop and 173/173 mobile; Era 1 UI test passed (only the favicon 404 logged). The root `index.html` is unchanged (sha f6f66c5). Drive copy of the preview updated in place.

### 6:51 PM CST: “Think it through” for every era
- Guides for Eras 2–8 and the Intertestamental Bridge wired into each era’s Socratic section, the same as Era 1 (build globs `tools/content/tit-*.py`; only page data is published). Banner updated. New test `tools/tit_test.py`.
- Commits: [a73672e](https://github.com/Johnquinby79/chronological-theology-studio/commit/a73672e), [5c4724d](https://github.com/Johnquinby79/chronological-theology-studio/commit/5c4724d). Content commits: Era 2 [608b58f](https://github.com/Johnquinby79/chronological-theology-studio/commit/608b58f), Era 3 [ea33ae4](https://github.com/Johnquinby79/chronological-theology-studio/commit/ea33ae4), Era 4 [27d0c89](https://github.com/Johnquinby79/chronological-theology-studio/commit/27d0c89), Era 5 [8a8bc1c](https://github.com/Johnquinby79/chronological-theology-studio/commit/8a8bc1c), Bridge [292f113](https://github.com/Johnquinby79/chronological-theology-studio/commit/292f113), Era 6 [a36f7c7](https://github.com/Johnquinby79/chronological-theology-studio/commit/a36f7c7), Era 7 [8bbcff6](https://github.com/Johnquinby79/chronological-theology-studio/commit/8bbcff6), Era 8 [5bd0293](https://github.com/Johnquinby79/chronological-theology-studio/commit/5bd0293).
- Verification logs: [Era 2](docs/verification/tit-era-2-log.md), [Era 3](docs/verification/tit-era-3-log.md), [Era 4](docs/verification/tit-era-4-log.md), [Era 5](docs/verification/tit-era-5-log.md), [Era 6](docs/verification/tit-era-6-log.md), [Era 7](docs/verification/tit-era-7-log.md), [Era 8](docs/verification/tit-era-8-log.md), [Bridge](docs/verification/tit-bridge-log.md).

### 6:40 PM CST: Era 1 Key Word Studies (26 words, two at a time)
- Pool of 26 verified Hebrew word studies (Genesis 1–11: 19, Job: 2, Genesis 12–50: 5) with “Show two more,” a progress note, and “Start over from the first words.” The two original words were kept and re-verified; two unsourced claims on them were cut.
- Commits: [cf061f1](https://github.com/Johnquinby79/chronological-theology-studio/commit/cf061f1), [f5bf3db](https://github.com/Johnquinby79/chronological-theology-studio/commit/f5bf3db), [fe3c39d](https://github.com/Johnquinby79/chronological-theology-studio/commit/fe3c39d), [7a7d054](https://github.com/Johnquinby79/chronological-theology-studio/commit/7a7d054), [7f5054b](https://github.com/Johnquinby79/chronological-theology-studio/commit/7f5054b).
- Verification log: [era-1-wordstudies-log.md](docs/verification/era-1-wordstudies-log.md).

### 5:51 PM CST: Go Deeper for every era and the Bridge
- Go Deeper guided seminars merged for Eras 2–8 and the Intertestamental Bridge; canon tags; deuterocanonical references open in NRSVUE; empty “Scripture:” line hidden; Red Thread ids fixed; all-eras click test (`tools/gd_all_test.py`).
- Commits: build [1b62a6d](https://github.com/Johnquinby79/chronological-theology-studio/commit/1b62a6d), [d5c94b5](https://github.com/Johnquinby79/chronological-theology-studio/commit/d5c94b5). Content: pipeline [fa98209](https://github.com/Johnquinby79/chronological-theology-studio/commit/fa98209), Era 2 [a6a297c](https://github.com/Johnquinby79/chronological-theology-studio/commit/a6a297c) and [5313730](https://github.com/Johnquinby79/chronological-theology-studio/commit/5313730), Era 6 [3a8e6e7](https://github.com/Johnquinby79/chronological-theology-studio/commit/3a8e6e7), Methodist statements [8ee0110](https://github.com/Johnquinby79/chronological-theology-studio/commit/8ee0110), Era 3 [52bdce8](https://github.com/Johnquinby79/chronological-theology-studio/commit/52bdce8), Era 4 [6421019](https://github.com/Johnquinby79/chronological-theology-studio/commit/6421019), Era 5 [59be8b4](https://github.com/Johnquinby79/chronological-theology-studio/commit/59be8b4), Era 7 [866f81c](https://github.com/Johnquinby79/chronological-theology-studio/commit/866f81c), Era 8 [674070d](https://github.com/Johnquinby79/chronological-theology-studio/commit/674070d), Bridge [9169213](https://github.com/Johnquinby79/chronological-theology-studio/commit/9169213).
- Verification logs: [Era 2](docs/verification/era-2-log.md), [Era 3](docs/verification/era-3-log.md), [Era 4](docs/verification/era-4-log.md), [Era 5](docs/verification/era-5-log.md), [Era 6](docs/verification/era-6-log.md), [Era 7](docs/verification/era-7-log.md), [Era 8](docs/verification/era-8-log.md), [Bridge](docs/verification/bridge-log.md).

### 4:21 PM CST: Era 1 “Think it through” guides and two-at-a-time Comprehension Check
- Two guided reflection questions and a 20-question pool shown two at a time.
- Commits: [1726b67](https://github.com/Johnquinby79/chronological-theology-studio/commit/1726b67), [54bf095](https://github.com/Johnquinby79/chronological-theology-studio/commit/54bf095), [c46586e](https://github.com/Johnquinby79/chronological-theology-studio/commit/c46586e), [83196f3](https://github.com/Johnquinby79/chronological-theology-studio/commit/83196f3).
- Verification log: [era-1-log.md](docs/verification/era-1-log.md) (sections “Think it through” and “Comprehension Check”).

### 3:55 PM CST: Go Deeper toggle fix
- “+ Go deeper” branch toggles now collapse and expand; the CSS fix is kept in the build source.
- Commits: [48681ef](https://github.com/Johnquinby79/chronological-theology-studio/commit/48681ef), [8c7b073](https://github.com/Johnquinby79/chronological-theology-studio/commit/8c7b073).

### 2:57 PM CST: Preview created, with docs and tools
- `/preview/` added with Go Deeper (Era 1) and the Live Seminar Prompt. Docs: Accuracy Standard, Go Deeper design, future live AI plan, Era 1 verification log. Tools: build script, UI sources, verification scripts, headless UI test.
- Commits: [a9432d6](https://github.com/Johnquinby79/chronological-theology-studio/commit/a9432d6), [9416117](https://github.com/Johnquinby79/chronological-theology-studio/commit/9416117), [bfd5103](https://github.com/Johnquinby79/chronological-theology-studio/commit/bfd5103), [30b77c0](https://github.com/Johnquinby79/chronological-theology-studio/commit/30b77c0), [2751e70](https://github.com/Johnquinby79/chronological-theology-studio/commit/2751e70), [cae7121](https://github.com/Johnquinby79/chronological-theology-studio/commit/cae7121).
- Docs: [ACCURACY_STANDARD.md](docs/ACCURACY_STANDARD.md), [GO_DEEPER_DESIGN.md](docs/GO_DEEPER_DESIGN.md), [FUTURE_STATE_LIVE_AI.md](docs/FUTURE_STATE_LIVE_AI.md), [era-1-log.md](docs/verification/era-1-log.md).

### 1:01 PM CST: Repository created
- Initial commit and the Chronological Theology Studio v2 page with README: [fec8985](https://github.com/Johnquinby79/chronological-theology-studio/commit/fec8985), [71f1698](https://github.com/Johnquinby79/chronological-theology-studio/commit/71f1698).
