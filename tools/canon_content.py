# STAGING ONLY. A second "Think it through" guide for the Intertestamental Bridge, built only on Protestant-canon Scripture and history
# (Daniel 8 and 11, Malachi 3-4, Matthew 11, Mark 1, John 1 and 10, Galatians 4). Untagged; visible in every canon setting.
# Same item format as tools/content/tit-*.py. Verification: tools/canon_verify_bridge_guide.py -> docs/verification/tit-bridge-t1-log.md.
# Injected into THINK_OTHER['era-bridge'] by tools/canon_build.py (the live build never imports this file).
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content'))
from tit_common import *
SHAB21B = SEF('Shabbat.21b')
USCCB_DAN11 = 'https://bible.usccb.org/bible/daniel/11'
MHC_DAN11 = 'https://biblehub.com/commentaries/mhc/daniel/11.htm'
JFB_DAN11 = 'https://biblehub.com/commentaries/jfb/daniel/11.htm'
OCA_KOSTOFF = 'https://www.oca.org/reflections/fr.-steven-kostoff/accepting-the-lords-invitation'
THINK = [
 {
  'id': 'era-bridge-t1',
  'q': 'Daniel 8 and 11 speak of kingdoms that rise and fall after Persia, Malachi 3–4 promises a messenger and Elijah, and Galatians 4:4 says God sent his Son when “the fullness of the time” had come. What do these texts say about God’s timing, and what do they leave unsaid?',
  'scope': ['Daniel 8:17', 'Daniel 8:19', 'Daniel 8:20-22', 'Daniel 8:23', 'Daniel 11:2-4', 'Daniel 11:5', 'Daniel 11:21', 'Daniel 11:31', 'Malachi 3:1', 'Malachi 4:5-6',
            'Matthew 11:10', 'Matthew 11:14', 'Matthew 24:15', 'Mark 1:14-15', 'John 1:21', 'John 10:22-23', 'Galatians 4:4-5'],
  'parts': {
   'says': [
    ('says', 'Daniel 8 says the two-horned ram is “the kings of Media and Persia,” the goat is “the king of Greece,” and the large horn between its eyes is “the first king”; four kingdoms rise from that nation where the broken horn stood, without the same power.', ['Daniel 8:20-22'], {}),
    ('says', 'Daniel 11 says three more kings will arise in Persia and a fourth, far richer, will stir up everyone against Greece; then a mighty king arises, and his kingdom is broken up and divided toward “the four winds,” not to his descendants.', ['Daniel 11:2-4'], {}),
    ('says', 'Malachi 3:1 says God will send a messenger who “will prepare the way before” him, and that the Lord the people seek “will suddenly come to his temple.” Malachi 4:5–6 says God will send “Elijah the prophet” before the great day of the LORD, and that he will turn the hearts of fathers and children to each other.', ['Malachi 3:1', 'Malachi 4:5-6'], {}),
    ('says', 'Galatians 4:4–5 says that “when the fullness of the time came” (BSB: “when the time had fully come”), God sent his Son, born of a woman, born under the law, to redeem those under the law. Translations word the phrase differently; compare them in the NLT link.', ['Galatians 4:4-5'], {}),
    ('says', 'John 10:22–23 says it was the Feast of Dedication at Jerusalem, it was winter, and Jesus was walking in the temple in Solomon’s Colonnade.', ['John 10:22-23'], {}),
   ],
   'tension': [
    ('says', 'In Daniel 8 the angel says the vision concerns “the time of the end” (8:17) and “the appointed time of the end” (8:19), and also places the rise of a fierce king in the latter part of the four kingdoms’ reign (8:23).', ['Daniel 8:17', 'Daniel 8:19', 'Daniel 8:23'], {}),
    ('says', 'Daniel 11:31 speaks of forces that desecrate the sanctuary, abolish the daily sacrifice and set up the abomination of desolation (WEB: “the abomination that makes desolate”). In Matthew 24:15 Jesus speaks of “the abomination of desolation” as spoken of by the prophet Daniel, standing in the holy place, and adds, “let the reader understand.”', ['Daniel 11:31', 'Matthew 24:15'], {}),
    ('says', 'Malachi 4:5 says God will send Elijah the prophet. Jesus says of John the Baptist, “if you are willing to accept it, he is the Elijah who was to come” (BSB; WEB: “If you are willing to receive it, this is Elijah, who is to come”). Yet when asked, “Are you Elijah?”, John answers, “I am not.”', ['Malachi 4:5', 'Matthew 11:14', 'John 1:21'], {}),
    ('says', 'Galatians 4:4 says God sent his Son when “the fullness of the time came,” and in Mark 1:14–15 Jesus comes into Galilee proclaiming that “the time is fulfilled” and the kingdom of God is near.', ['Galatians 4:4', 'Mark 1:14-15'], {}),
   ],
   'traditions': [
    ('trad', 'The notes to the New American Bible, Revised Edition (United States Conference of Catholic Bishops) say Daniel 11:5–45 “describe the dynastic histories of the Ptolemies in Egypt (the king of the south) and the Seleucids in Syria (the king of the north),” and that at 11:21 “begins the career of Antiochus IV Epiphanes.”', ['Daniel 11:5', 'Daniel 11:21'],
     trad('Catholic', 'United States Conference of Catholic Bishops, New American Bible (Revised Edition), notes to Daniel 11', USCCB_DAN11, 'describe the dynastic histories of the Ptolemies in Egypt (the king of the south) and the Seleucids in Syria (the king of the north)', ex2='Here begins the career of Antiochus IV Epiphanes')),
    ('trad', 'Matthew Henry’s concise commentary, a Protestant work, says Daniel 11:5–30 “is generally considered to relate to the events which came to pass” under the Persian and Grecian empires, and that from verse 21 it relates “to Antiochus Epiphanes, who was a cruel and violent persecutor of the Jews.”', ['Daniel 11:5', 'Daniel 11:21'],
     trad('Protestant', 'Matthew Henry, Concise Commentary, Daniel 11 (Bible Hub)', MHC_DAN11, 'is generally considered to relate to the events which came to pass', ex2='to relate to Antiochus Epiphanes, who was a cruel and violent persecutor of the Jews')),
    ('trad', 'The commentary of Jamieson, Fausset and Brown, another Protestant work, says of Daniel 11:31 that “Antiochus’ actings are described in language which reach beyond him the type to Antichrist the antitype,” reading Antiochus as a type of Antichrist.', ['Daniel 11:31'],
     trad('Protestant', 'Jamieson, Fausset and Brown, Commentary Critical and Explanatory, Daniel 11 (Bible Hub)', JFB_DAN11, 'Here Antiochus\' actings are described in language which reach beyond him the type to Antichrist the antitype')),
    ('trad', 'The same commentary reports another Protestant view: “Tregelles puts a chasm between the fourth and fifth verses, making the transition to the final Antichrist here.”', ['Daniel 11:4', 'Daniel 11:5'],
     trad('Protestant', 'Jamieson, Fausset and Brown, Commentary Critical and Explanatory, Daniel 11 (Bible Hub)', JFB_DAN11, 'Tregelles puts a chasm between the fourth and fifth verses, making the transition to the final Antichrist here')),
    ('trad', 'The Catechism says the coming of God’s Son “is an event of such immensity that God willed to prepare for it over centuries.”', ['Galatians 4:4'],
     trad('Catholic', 'Catechism of the Catholic Church §522', CCC('1L'), 'The coming of God\'s Son to earth is an event of such immensity that God willed to prepare for it over centuries')),
    ('trad', 'An Orthodox Church in America reflection says the Orthodox liturgical preparation for the Nativity “is a conscious echo of the lengthy time of preparation, determined by God and embodied in the history of Israel, before the sending of His only-begotten Son into the world ‘in the fullness of time’” (Galatians 4:4).', ['Galatians 4:4'],
     trad('Eastern Orthodox', 'Orthodox Church in America, Fr. Steven Kostoff, “Accepting the Lord’s invitation”', OCA_KOSTOFF, 'is a conscious echo of the lengthy time of preparation, determined by God and embodied in the history of Israel, before the sending of His only-begotten Son into the world')),
    ('trad', 'The Talmud explains Hanukkah as eight days from the twenty-fifth of Kislev, instituted after the Hasmonean monarchy overcame the Greeks and a single cruse of oil lit the candelabrum for eight days.', ['John 10:22'],
     trad('Jewish', 'Babylonian Talmud, Shabbat 21b (Sefaria)', SHAB21B, 'On the twenty-fifth of Kislev, the days of Hanukkah are eight.…And when the Hasmonean monarchy overcame them and emerged victorious over them, they searched and found only one cruse of oil…A miracle occurred and they lit the candelabrum from it eight days')),
   ],
   'open': [
    ('silent', 'Daniel 11:5–45 speaks of “the king of the south” and “the king of the north” and does not name them.', ['Daniel 11:5-45'], {}),
    ('silent', 'Malachi 3:1 and 4:5–6 do not say when the messenger or Elijah will come.', ['Malachi 3:1', 'Malachi 4:5-6'], {}),
    ('silent', 'Galatians 4:4–5 does not date the sending of the Son or list the events that made the time full.', ['Galatians 4:4-5'], {}),
    ('silent', 'John 10:22–23 names the Feast of Dedication but does not describe its origin.', ['John 10:22-23'], {}),
   ],
   'next': [
    ('q', 'Read Daniel 8:20–25 and Daniel 11:2–4. Which kingdoms does each passage name, and where does it describe a ruler without naming him?', ['Daniel 8:20-25', 'Daniel 11:2-4'], {}),
    ('q', 'Read Malachi 3:1 and 4:5–6, then Matthew 11:10–14 and John 1:19–21. How does each passage describe the messenger or Elijah, and what do you notice when you read them side by side?', ['Malachi 3:1', 'Malachi 4:5-6', 'Matthew 11:10-14', 'John 1:19-21'], {}),
   ],
  },
 },
]
def page_guides():
    """Page data for the guide (same shape as the other THINK_OTHER guides)."""
    return page_json(THINK)
