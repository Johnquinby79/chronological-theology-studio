# Intertestamental Bridge, second guide (era-bridge-t1): verification log

STAGING ONLY (`/preview/`). Guide text: `tools/canon_content.py`; checks: `python3 tools/canon_verify_bridge_guide.py --nlt --write`. The guide is untagged and shown in every canon setting: it rests only on Protestant-canon Scripture (Daniel, Malachi, Matthew, Mark, John, Galatians) and on history, commentary and tradition sources that are linked beside each statement.

Open-text witnesses: Berean Standard Bible (public domain, bereanbible.com), World English Bible and King James Version (public domain, ebible.org). NLT: every passage was opened on Bible Gateway to confirm that the link resolves and that the passage reads as the guide describes it; NLT text is not stored in this repository, and the guide quotes BSB/WEB wording only (the Galatians item points readers to the NLT link to compare wording).

## Method

1. Every Scripture reference exists in the BSB and the WEB.
2. Every quotation in a Scripture statement is found, after normalising case and punctuation, in the BSB, WEB or KJV text of the cited verses (the item names the translation when only one has the wording). Quotations in tradition statements are found in the linked source page or in the cited verses.
3. Every tradition excerpt is found by script in the linked source page.
4. Each "text leaves open" statement is checked by script: the named words do not occur in the cited verses.
5. Every cited passage opens in the NLT on Bible Gateway.

## Results: 80 checks, 0 failures

| Claim | Check | Result | Detail |
|---|---|---|---|
| era-bridge-t1.says.0 | ref Daniel 8:20-22 in BSB and WEB | pass |  |
| era-bridge-t1.says.0 | quote “the kings of Media and Persia,” | pass | BSB/WEB/KJV |
| era-bridge-t1.says.0 | quote “the king of Greece,” | pass | BSB/WEB |
| era-bridge-t1.says.0 | quote “the first king” | pass | BSB/WEB/KJV |
| era-bridge-t1.says.1 | ref Daniel 11:2-4 in BSB and WEB | pass |  |
| era-bridge-t1.says.1 | quote “the four winds,” | pass | BSB/WEB/KJV |
| era-bridge-t1.says.2 | ref Malachi 3:1 in BSB and WEB | pass |  |
| era-bridge-t1.says.2 | ref Malachi 4:5-6 in BSB and WEB | pass |  |
| era-bridge-t1.says.2 | quote “will prepare the way before” | pass | BSB/WEB |
| era-bridge-t1.says.2 | quote “will suddenly come to his temple.” | pass | BSB/WEB |
| era-bridge-t1.says.2 | quote “Elijah the prophet” | pass | BSB/WEB/KJV |
| era-bridge-t1.says.3 | ref Galatians 4:4-5 in BSB and WEB | pass |  |
| era-bridge-t1.says.3 | quote “when the fullness of the time came” | pass | WEB |
| era-bridge-t1.says.3 | quote “when the time had fully come” | pass | BSB |
| era-bridge-t1.says.4 | ref John 10:22-23 in BSB and WEB | pass |  |
| era-bridge-t1.tension.0 | ref Daniel 8:17 in BSB and WEB | pass |  |
| era-bridge-t1.tension.0 | ref Daniel 8:19 in BSB and WEB | pass |  |
| era-bridge-t1.tension.0 | ref Daniel 8:23 in BSB and WEB | pass |  |
| era-bridge-t1.tension.0 | quote “the time of the end” | pass | BSB/WEB/KJV |
| era-bridge-t1.tension.0 | quote “the appointed time of the end” | pass | BSB/WEB |
| era-bridge-t1.tension.1 | ref Daniel 11:31 in BSB and WEB | pass |  |
| era-bridge-t1.tension.1 | ref Matthew 24:15 in BSB and WEB | pass |  |
| era-bridge-t1.tension.1 | quote “the abomination that makes desolate” | pass | WEB |
| era-bridge-t1.tension.1 | quote “the abomination of desolation” | pass | BSB/WEB/KJV |
| era-bridge-t1.tension.1 | quote “let the reader understand.” | pass | BSB/WEB |
| era-bridge-t1.tension.2 | ref Malachi 4:5 in BSB and WEB | pass |  |
| era-bridge-t1.tension.2 | ref Matthew 11:14 in BSB and WEB | pass |  |
| era-bridge-t1.tension.2 | ref John 1:21 in BSB and WEB | pass |  |
| era-bridge-t1.tension.2 | quote “if you are willing to accept it, he is the Elijah ” | pass | BSB |
| era-bridge-t1.tension.2 | quote “If you are willing to receive it, this is Elijah, ” | pass | WEB |
| era-bridge-t1.tension.2 | quote “Are you Elijah?” | pass | BSB/WEB |
| era-bridge-t1.tension.2 | quote “I am not.” | pass | BSB/WEB/KJV |
| era-bridge-t1.tension.3 | ref Galatians 4:4 in BSB and WEB | pass |  |
| era-bridge-t1.tension.3 | ref Mark 1:14-15 in BSB and WEB | pass |  |
| era-bridge-t1.tension.3 | quote “the fullness of the time came,” | pass | WEB |
| era-bridge-t1.tension.3 | quote “the time is fulfilled” | pass | BSB/WEB/KJV |
| era-bridge-t1.traditions.0 | ref Daniel 11:5 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.0 | ref Daniel 11:21 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.0 | quote “describe the dynastic histories of the Ptolemies i” | pass | source |
| era-bridge-t1.traditions.0 | quote “begins the career of Antiochus IV Epiphanes.” | pass | source |
| era-bridge-t1.traditions.0 | tradition excerpt found in https://bible.usccb.org/bible/daniel/11 | pass | describe the dynastic histories of the Ptolemies in Egypt (t |
| era-bridge-t1.traditions.0 | tradition excerpt found in https://bible.usccb.org/bible/daniel/11 | pass | Here begins the career of Antiochus IV Epiphanes |
| era-bridge-t1.traditions.1 | ref Daniel 11:5 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.1 | ref Daniel 11:21 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.1 | quote “is generally considered to relate to the events wh” | pass | source |
| era-bridge-t1.traditions.1 | quote “to Antiochus Epiphanes, who was a cruel and violen” | pass | source |
| era-bridge-t1.traditions.1 | tradition excerpt found in https://biblehub.com/commentaries/mhc/daniel/11.htm | pass | is generally considered to relate to the events which came t |
| era-bridge-t1.traditions.1 | tradition excerpt found in https://biblehub.com/commentaries/mhc/daniel/11.htm | pass | to relate to Antiochus Epiphanes, who was a cruel and violen |
| era-bridge-t1.traditions.2 | ref Daniel 11:31 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.2 | quote “Antiochus’ actings are described in language which” | pass | source |
| era-bridge-t1.traditions.2 | tradition excerpt found in https://biblehub.com/commentaries/jfb/daniel/11.htm | pass | Here Antiochus' actings are described in language which reac |
| era-bridge-t1.traditions.3 | ref Daniel 11:4 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.3 | ref Daniel 11:5 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.3 | quote “Tregelles puts a chasm between the fourth and fift” | pass | source |
| era-bridge-t1.traditions.3 | tradition excerpt found in https://biblehub.com/commentaries/jfb/daniel/11.htm | pass | Tregelles puts a chasm between the fourth and fifth verses,  |
| era-bridge-t1.traditions.4 | ref Galatians 4:4 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.4 | quote “is an event of such immensity that God willed to p” | pass | source |
| era-bridge-t1.traditions.4 | tradition excerpt found in https://www.vatican.va/archive/ENG0015/__P1L.HTM | pass | The coming of God's Son to earth is an event of such immensi |
| era-bridge-t1.traditions.5 | ref Galatians 4:4 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.5 | quote “is a conscious echo of the lengthy time of prepara” | pass | source |
| era-bridge-t1.traditions.5 | tradition excerpt found in https://www.oca.org/reflections/fr.-steven-kostoff/accepting-the-lords-invitation | pass | is a conscious echo of the lengthy time of preparation, dete |
| era-bridge-t1.traditions.6 | ref John 10:22 in BSB and WEB | pass |  |
| era-bridge-t1.traditions.6 | tradition excerpt found in https://www.sefaria.org/Shabbat.21b | pass | On the twenty-fifth of Kislev, the days of Hanukkah are eigh |
| era-bridge-t1.open.0 | ref Daniel 11:5-45 in BSB and WEB | pass |  |
| era-bridge-t1.open.0 | quote “the king of the south” | pass | BSB/WEB/KJV |
| era-bridge-t1.open.0 | quote “the king of the north” | pass | BSB/WEB/KJV |
| era-bridge-t1.open.0 | silent: none of the named words appear in the cited verses | pass | [] |
| era-bridge-t1.open.1 | ref Malachi 3:1 in BSB and WEB | pass |  |
| era-bridge-t1.open.1 | ref Malachi 4:5-6 in BSB and WEB | pass |  |
| era-bridge-t1.open.1 | silent: none of the named words appear in the cited verses | pass | [] |
| era-bridge-t1.open.2 | ref Galatians 4:4-5 in BSB and WEB | pass |  |
| era-bridge-t1.open.2 | silent: none of the named words appear in the cited verses | pass | [] |
| era-bridge-t1.open.3 | ref John 10:22-23 in BSB and WEB | pass |  |
| era-bridge-t1.open.3 | silent: none of the named words appear in the cited verses | pass | [] |
| era-bridge-t1.next.0 | ref Daniel 8:20-25 in BSB and WEB | pass |  |
| era-bridge-t1.next.0 | ref Daniel 11:2-4 in BSB and WEB | pass |  |
| era-bridge-t1.next.1 | ref Malachi 3:1 in BSB and WEB | pass |  |
| era-bridge-t1.next.1 | ref Malachi 4:5-6 in BSB and WEB | pass |  |
| era-bridge-t1.next.1 | ref Matthew 11:10-14 in BSB and WEB | pass |  |
| era-bridge-t1.next.1 | ref John 1:19-21 in BSB and WEB | pass |  |

## NLT passages opened on Bible Gateway

- Daniel 11:2-4: resolves, reads as described
- Daniel 11:21: resolves, reads as described
- Daniel 11:31: resolves, reads as described
- Daniel 11:4: resolves, reads as described
- Daniel 11:5: resolves, reads as described
- Daniel 11:5-45: resolves, reads as described
- Daniel 8:17: resolves, reads as described
- Daniel 8:19: resolves, reads as described
- Daniel 8:20-22: resolves, reads as described
- Daniel 8:20-25: resolves, reads as described
- Daniel 8:23: resolves, reads as described
- Galatians 4:4: resolves, reads as described
- Galatians 4:4-5: resolves, reads as described
- John 10:22: resolves, reads as described
- John 10:22-23: resolves, reads as described
- John 1:19-21: resolves, reads as described
- John 1:21: resolves, reads as described
- Malachi 3:1: resolves, reads as described
- Malachi 4:5: resolves, reads as described
- Malachi 4:5-6: resolves, reads as described
- Mark 1:14-15: resolves, reads as described
- Matthew 11:10-14: resolves, reads as described
- Matthew 11:14: resolves, reads as described
- Matthew 24:15: resolves, reads as described

## Claims and sources

- **era-bridge-t1.says.0** (says): Daniel 8 says the two-horned ram is “the kings of Media and Persia,” the goat is “the king of Greece,” and the large horn between its eyes is “the first king”; four kingdoms rise from that nation where the broken horn stood, without the same power. Refs: Daniel 8:20-22.
- **era-bridge-t1.says.1** (says): Daniel 11 says three more kings will arise in Persia and a fourth, far richer, will stir up everyone against Greece; then a mighty king arises, and his kingdom is broken up and divided toward “the four winds,” not to his descendants. Refs: Daniel 11:2-4.
- **era-bridge-t1.says.2** (says): Malachi 3:1 says God will send a messenger who “will prepare the way before” him, and that the Lord the people seek “will suddenly come to his temple.” Malachi 4:5–6 says God will send “Elijah the prophet” before the great day of the LORD, and that he will turn the hearts of fathers and children to each other. Refs: Malachi 3:1, Malachi 4:5-6.
- **era-bridge-t1.says.3** (says): Galatians 4:4–5 says that “when the fullness of the time came” (BSB: “when the time had fully come”), God sent his Son, born of a woman, born under the law, to redeem those under the law. Translations word the phrase differently; compare them in the NLT link. Refs: Galatians 4:4-5.
- **era-bridge-t1.says.4** (says): John 10:22–23 says it was the Feast of Dedication at Jerusalem, it was winter, and Jesus was walking in the temple in Solomon’s Colonnade. Refs: John 10:22-23.
- **era-bridge-t1.tension.0** (says): In Daniel 8 the angel says the vision concerns “the time of the end” (8:17) and “the appointed time of the end” (8:19), and also places the rise of a fierce king in the latter part of the four kingdoms’ reign (8:23). Refs: Daniel 8:17, Daniel 8:19, Daniel 8:23.
- **era-bridge-t1.tension.1** (says): Daniel 11:31 speaks of forces that desecrate the sanctuary, abolish the daily sacrifice and set up the abomination of desolation (WEB: “the abomination that makes desolate”). In Matthew 24:15 Jesus speaks of “the abomination of desolation” as spoken of by the prophet Daniel, standing in the holy place, and adds, “let the reader understand.” Refs: Daniel 11:31, Matthew 24:15.
- **era-bridge-t1.tension.2** (says): Malachi 4:5 says God will send Elijah the prophet. Jesus says of John the Baptist, “if you are willing to accept it, he is the Elijah who was to come” (BSB; WEB: “If you are willing to receive it, this is Elijah, who is to come”). Yet when asked, “Are you Elijah?”, John answers, “I am not.” Refs: Malachi 4:5, Matthew 11:14, John 1:21.
- **era-bridge-t1.tension.3** (says): Galatians 4:4 says God sent his Son when “the fullness of the time came,” and in Mark 1:14–15 Jesus comes into Galilee proclaiming that “the time is fulfilled” and the kingdom of God is near. Refs: Galatians 4:4, Mark 1:14-15.
- **era-bridge-t1.traditions.0** (trad): The notes to the New American Bible, Revised Edition (United States Conference of Catholic Bishops) say Daniel 11:5–45 “describe the dynastic histories of the Ptolemies in Egypt (the king of the south) and the Seleucids in Syria (the king of the north),” and that at 11:21 “begins the career of Antiochus IV Epiphanes.” Refs: Daniel 11:5, Daniel 11:21. Source: United States Conference of Catholic Bishops, New American Bible (Revised Edition), notes to Daniel 11 <https://bible.usccb.org/bible/daniel/11>
- **era-bridge-t1.traditions.1** (trad): Matthew Henry’s concise commentary, a Protestant work, says Daniel 11:5–30 “is generally considered to relate to the events which came to pass” under the Persian and Grecian empires, and that from verse 21 it relates “to Antiochus Epiphanes, who was a cruel and violent persecutor of the Jews.” Refs: Daniel 11:5, Daniel 11:21. Source: Matthew Henry, Concise Commentary, Daniel 11 (Bible Hub) <https://biblehub.com/commentaries/mhc/daniel/11.htm>
- **era-bridge-t1.traditions.2** (trad): The commentary of Jamieson, Fausset and Brown, another Protestant work, says of Daniel 11:31 that “Antiochus’ actings are described in language which reach beyond him the type to Antichrist the antitype,” reading Antiochus as a type of Antichrist. Refs: Daniel 11:31. Source: Jamieson, Fausset and Brown, Commentary Critical and Explanatory, Daniel 11 (Bible Hub) <https://biblehub.com/commentaries/jfb/daniel/11.htm>
- **era-bridge-t1.traditions.3** (trad): The same commentary reports another Protestant view: “Tregelles puts a chasm between the fourth and fifth verses, making the transition to the final Antichrist here.” Refs: Daniel 11:4, Daniel 11:5. Source: Jamieson, Fausset and Brown, Commentary Critical and Explanatory, Daniel 11 (Bible Hub) <https://biblehub.com/commentaries/jfb/daniel/11.htm>
- **era-bridge-t1.traditions.4** (trad): The Catechism says the coming of God’s Son “is an event of such immensity that God willed to prepare for it over centuries.” Refs: Galatians 4:4. Source: Catechism of the Catholic Church §522 <https://www.vatican.va/archive/ENG0015/__P1L.HTM>
- **era-bridge-t1.traditions.5** (trad): An Orthodox Church in America reflection says the Orthodox liturgical preparation for the Nativity “is a conscious echo of the lengthy time of preparation, determined by God and embodied in the history of Israel, before the sending of His only-begotten Son into the world ‘in the fullness of time’” (Galatians 4:4). Refs: Galatians 4:4. Source: Orthodox Church in America, Fr. Steven Kostoff, “Accepting the Lord’s invitation” <https://www.oca.org/reflections/fr.-steven-kostoff/accepting-the-lords-invitation>
- **era-bridge-t1.traditions.6** (trad): The Talmud explains Hanukkah as eight days from the twenty-fifth of Kislev, instituted after the Hasmonean monarchy overcame the Greeks and a single cruse of oil lit the candelabrum for eight days. Refs: John 10:22. Source: Babylonian Talmud, Shabbat 21b (Sefaria) <https://www.sefaria.org/Shabbat.21b>
- **era-bridge-t1.open.0** (silent): Daniel 11:5–45 speaks of “the king of the south” and “the king of the north” and does not name them. Refs: Daniel 11:5-45.
- **era-bridge-t1.open.1** (silent): Malachi 3:1 and 4:5–6 do not say when the messenger or Elijah will come. Refs: Malachi 3:1, Malachi 4:5-6.
- **era-bridge-t1.open.2** (silent): Galatians 4:4–5 does not date the sending of the Son or list the events that made the time full. Refs: Galatians 4:4-5.
- **era-bridge-t1.open.3** (silent): John 10:22–23 names the Feast of Dedication but does not describe its origin. Refs: John 10:22-23.
- **era-bridge-t1.next.0** (q): Read Daniel 8:20–25 and Daniel 11:2–4. Which kingdoms does each passage name, and where does it describe a ruler without naming him? Refs: Daniel 8:20-25, Daniel 11:2-4.
- **era-bridge-t1.next.1** (q): Read Malachi 3:1 and 4:5–6, then Matthew 11:10–14 and John 1:19–21. How does each passage describe the messenger or Elijah, and what do you notice when you read them side by side? Refs: Malachi 3:1, Malachi 4:5-6, Matthew 11:10-14, John 1:19-21.

## Notes for the reviewer

- Daniel 11 is described side by side: the historical reading (Catholic NABRE notes; Matthew Henry), the reading of Antiochus as a type of Antichrist (Jamieson, Fausset and Brown), and a reading that moves to the final Antichrist after verse 4 (Tregelles, as reported by Jamieson, Fausset and Brown). The three Protestant commentary items are commentaries, not confessional statements; they are labelled Protestant and named in the item text.
- Tradition coverage: Catholic, Protestant, Eastern Orthodox and Jewish. The Orthodox item is a reflection published by the Orthodox Church in America, not a synodal statement.
- Left out on purpose: Daniel 8:14 (the 2,300 evenings and mornings) and Daniel 9, because readings of their numbers differ widely and could not be described side by side without more sources.
- Mark 1:15 and Galatians 4:4 are worded differently in the BSB, WEB and NLT; the guide quotes the BSB and WEB and says so.
