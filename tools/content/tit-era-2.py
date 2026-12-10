# Era 2 (Exodus & Promised Land) "Think it through" guides. Verification log: docs/verification/tit-era-2-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tit_common import *
ERA_ID = 'era-2'; ERA_TITLE = 'Era 2 (Exodus & Promised Land): Think it through'; WITNESS_NOTE = OT_WITNESSES
RASHI_EX3118 = SEF('Rashi_on_Exodus.31.18'); YEV83 = SEF('Mishnah_Yevamot.8.3'); MEG14B = SEF('Megillah.14b')
OCA_H = OCA + 'old-testament/history'
THINK = [
 {
  'id': 'era-2-t0',
  'orig': 'Why does Exodus spend nearly half its chapters detailing the architecture of the Tabernacle (Exodus 25–40)? What does that say about the goal of liberation?',
  'q': 'Exodus 25–31 gives instructions for the tabernacle and Exodus 35–40 records it being built, with the golden calf story (Exodus 32–34) in between. What does the text say the tabernacle is for, and how does that connect with what God says he brought Israel out of Egypt to do?',
  'audit': 'Original presupposed that (1) Exodus 25–40 is all tabernacle detail, though chapters 32–34 are the golden calf narrative and its aftermath, and (2) that these chapters are “nearly half” the book (25–40 is 16 of 40 chapters, three of them not about the tabernacle), and (3) a single stated “goal of liberation,” which the reader should look for rather than be given. Reworded to the text’s own structure and its own purpose statements.',
  'scope': ['Exodus 25:8-9', 'Exodus 29:45-46', 'Exodus 40:34-35', 'Exodus 7:16', 'Exodus 4:23', 'Exodus 32:1', 'Exodus 33:3', 'Exodus 33:14-16', 'Exodus 1:13-14', 'Hebrews 8:5', 'Acts 7:44-48', '1 Kings 8:27', 'John 1:14'],
  'parts': {
   'says': [
    ('says', 'God tells Moses to have the people make a sanctuary so that he may dwell among them, built according to the pattern he shows Moses.', ['Exodus 25:8-9'], {}),
    ('says', 'God says he will dwell among the Israelites and be their God, and that they will know he is the LORD their God, who brought them out of Egypt so that he might dwell among them.', ['Exodus 29:45-46'], {}),
    ('says', 'When Moses finishes the work, the cloud covers the Tent of Meeting and the glory of the LORD fills the tabernacle, so that Moses cannot enter.', ["Exodus 40:33-35"], {'v': ('PARTIAL', 'The finishing of the work is in 40:33, which was not cited; added 40:33 and used its wording.')}),
    ('says', 'God sends Moses to tell Pharaoh, “Let My people go, so that they may worship Me in the wilderness.”', ['Exodus 7:16'], {'v': ('PARTIAL', 'The words are a message God sends through Moses; narrowed to that.')}),
   ],
   'tension': [
    ('says', 'While Moses is on the mountain receiving these instructions, the people ask Aaron to make them gods who will go before them.', ['Exodus 24:18', 'Exodus 25:1', 'Exodus 31:18', 'Exodus 32:1'], {}),
    ('says', 'After the golden calf, God says he will not go with the people because they are stiff-necked; then God tells Moses, “My Presence will go with you,” and Moses says that if God’s Presence does not go with them, they should not go up from there.', ["Exodus 32:4", "Exodus 33:3", "Exodus 33:14-16"], {'v': ('PARTIAL', 'The calf is in 32:4 (not cited), and the order was reversed: God’s promise (33:14) comes before Moses’ reply (33:15–16). Added 32:4 and followed the text’s order.')}),
    ('says', 'Solomon later asks whether God will really dwell on the earth, since even the highest heavens cannot contain him, and Stephen says the Most High does not dwell in houses made by human hands.', ['1 Kings 8:27', 'Acts 7:48'], {}),
    ('says', 'Hebrews calls the place where the priests serve a copy and shadow of what is in heaven, quoting the warning to Moses to make everything according to the pattern shown on the mountain.', ['Hebrews 8:5'], {'v': ('PARTIAL', 'Hebrews 8:5 calls “the place where they serve” a copy and shadow and calls the quoted words a warning to Moses; narrowed to that wording.')}),
    ('says', 'John says the Word became flesh and made his dwelling among us, and that “we have seen His glory.”', ['John 1:14'], {}),
   ],
   'traditions': [
    ('trad', 'Rashi comments that there is no strict chronological order in the Torah, and that the golden calf incident happened a considerable time before the command about the tabernacle was given.', ['Exodus 31:18', 'Exodus 32:1'], trad('Jewish', 'Rashi on Exodus 31:18 (Sefaria)', RASHI_EX3118, 'There is no “earlier” or “later” (no chronological order) in the events related in the Torah: in fact the incident of the golden calf (related in ch. 32) happened a considerable time before the command regarding the work of the Tabernacle was given')),
    ('trad', 'The Catechism says the cloud, “now obscure, now luminous,” reveals the living and saving God while veiling the transcendence of his glory, naming Sinai, the tent of meeting, and the wandering in the desert.', ['Exodus 24:16', 'Exodus 40:34-35'], trad('Catholic', 'Catechism of the Catholic Church §697', CCC('21'), 'the cloud, now obscure, now luminous, reveals the living and saving God, while veiling the transcendence of his glory - with Moses on Mount Sinai,…at the tent of meeting,…and during the wandering in the desert')),
    ('trad', 'The Westminster Confession says God gave Israel ceremonial laws “containing several typical ordinances, partly of worship, prefiguring Christ,” and that these ceremonial laws are now abrogated under the new testament.', ['Hebrews 8:5'], trad('Reformed', 'Westminster Confession of Faith 19.3 (OPC)', WCF, 'God was pleased to give to the people of Israel, as a church under age, ceremonial laws, containing several typical ordinances, partly of worship, prefiguring Christ, his graces, actions, sufferings, and benefits;…All which ceremonial laws are now abrogated, under the new testament')),
   ],
   'open': [
    ('silent', 'Exodus 25:8–9 and 29:45–46 give God’s dwelling among the people as the reason for the sanctuary; they do not explain why the design needed so much detail.', ['Exodus 25:8-9', 'Exodus 29:45-46'], {}),
    ('tn', 'In Exodus 7:16 the NLT reads “so they can worship me,” and BSB reads “worship Me.” The Hebrew verb is the common word for work or serve; KJV, ASV, YLT, and WEB read “serve.” The same verb is used for the forced labor Egypt imposed in Exodus 1:13–14.', ['Exodus 7:16', 'Exodus 1:13-14'], tn('Exodus 7:16', 'Strong’s H5647 (abad): “to work (in any sense); by implication, to serve, till, (causatively) enslave, etc.”', r'\bserve\b', witnesses=['KJV', 'ASV', 'YLT', 'WEB'])),
   ],
   'next': [
    ('q', 'Read Exodus 29:45–46 and Exodus 7:16 together. What two purposes for leaving Egypt does each name, and how might they relate?', ['Exodus 29:45-46', 'Exodus 7:16'], {}),
    ('q', 'Exodus 33 comes between the instructions and the building. What does Moses ask for there, and what does it suggest about why God’s presence mattered to the people?', ['Exodus 33:14-16'], {}),
   ],
  },
 },
 {
  'id': 'era-2-t1',
  'orig': 'How does the inclusion of Rahab (a Canaanite) in Joshua and Ruth (a Moabite) in Ruth complicate simplistic ideas of "insiders vs. outsiders" in the Old Testament?',
  'q': 'Rahab of Jericho and Ruth the Moabite both end up within Israel’s story, and both are named in Jesus’ genealogy in Matthew. What does the text say about how each comes to belong, and how do their stories sit alongside the laws about Canaanites and Moabites in Deuteronomy 7 and 23?',
  'audit': 'Original presupposed (1) that the Old Testament holds “simplistic” views of insiders and outsiders, a characterization, not a text claim, and (2) that Joshua calls Rahab a Canaanite, which it does not (she is a woman of Jericho). Reworded to what each book says and to the specific laws the stories sit beside.',
  'scope': ['Joshua 2:1', 'Joshua 2:9-11', 'Joshua 6:25', 'Ruth 1:4', 'Ruth 1:16', 'Ruth 2:10', 'Ruth 4:10', 'Ruth 4:13', 'Ruth 4:17', 'Matthew 1:5', 'Hebrews 11:31', 'James 2:25', 'Deuteronomy 7:1-3', 'Deuteronomy 23:3', 'Nehemiah 13:1-3', 'Exodus 12:38', 'Exodus 12:48-49', 'Isaiah 56:6-7'],
  'parts': {
   'says': [
    ('says', 'Rahab, a prostitute in Jericho, hides Joshua’s spies and tells them the LORD their God is God in the heavens above and on the earth below.', ["Joshua 2:1", "Joshua 2:4", "Joshua 2:9-11"], {'v': ('PARTIAL', 'The hiding is in 2:4, which was not cited; added 2:4.')}),
    ('says', 'Joshua spares Rahab and her father’s household because she hid the spies, and she lives among the Israelites “to this day.”', ['Joshua 6:25'], {}),
    ('says', 'Ruth, a Moabite woman, tells Naomi, “your people will be my people, and your God will be my God.”', ["Ruth 1:4", "Ruth 1:15-16"], {'v': ('PARTIAL', 'Ruth 1:16 alone does not show she is answering Naomi; added 1:15.')}),
    ('says', 'Ruth marries Boaz, and their son Obed becomes the father of Jesse, the father of David.', ['Ruth 4:13', 'Ruth 4:17'], {}),
    ('says', 'Matthew’s genealogy says Salmon was the father of Boaz by Rahab, and Boaz the father of Obed by Ruth.', ['Matthew 1:5'], {'v': ('PARTIAL', 'Narrowed to the verse’s own wording (“father … by”).')}),
    ('says', 'Hebrews says Rahab did not perish “by faith,” and James says she was justified by her actions when she welcomed the spies.', ['Hebrews 11:31', 'James 2:25'], {}),
   ],
   'tension': [
    ('says', 'Deuteronomy commands Israel to devote the seven nations of the land, including the Canaanites, to destruction, to make no treaty with them, and not to intermarry with them.', ['Deuteronomy 7:1-3'], {}),
    ('says', 'Deuteronomy says no Ammonite or Moabite may enter the assembly of the LORD, even to the tenth generation.', ['Deuteronomy 23:3'], {}),
    ('says', 'In Nehemiah’s time the people read this law and exclude from Israel all of foreign descent.', ['Nehemiah 13:1-3'], {}),
    ('says', 'Ruth calls herself a foreigner, and Boaz calls her “Ruth the Moabitess” when he takes her as his wife.', ['Ruth 2:10', 'Ruth 4:10'], {}),
    ('says', 'Other passages also speak of outsiders among Israel: a mixed multitude goes up with them, a foreigner whose males are circumcised may keep the Passover, and Isaiah speaks of foreigners who join themselves to the LORD, whose offerings will be accepted.', ['Exodus 12:38', 'Exodus 12:48-49', 'Isaiah 56:6-7'], {'v': ('PARTIAL', 'Exodus 12:38 does not say the mixed multitude joined themselves to the LORD, and 12:48 requires the males of the household to be circumcised; narrowed to each verse.')}),
   ],
   'traditions': [
    ('trad', 'The Mishnah rules that Ammonite and Moabite male converts are prohibited from entering the congregation for all generations, but that “their female counterparts, even the convert herself, are permitted immediately.”', ['Deuteronomy 23:3'], trad('Jewish', 'Mishnah Yevamot 8:3 (Sefaria, William Davidson translation)', YEV83, 'Ammonite and Moabite converts are prohibited from entering into the congregation and marrying a woman who was born Jewish, and their prohibition is eternal, for all generations. However, their female counterparts, even the convert herself, are permitted immediately')),
    ('trad', 'The Talmud records a teaching that eight prophets who were also priests, Jeremiah among them, descended from Rahab.', ['Joshua 6:25'], trad('Jewish', 'Babylonian Talmud, Megillah 14b (Sefaria)', MEG14B, 'Eight prophets, who were also priests, descended from Rahab the prostitute, and they are: Neriah; his son Baruch; Seraiah; Mahseiah; Jeremiah')),
    ('trad', 'The Orthodox Church in America describes Ruth as “the Moabite woman whom God blessed to be the wife of Boaz, the great-grandmother of David the King.”', ['Ruth 4:13', 'Ruth 4:17'], trad('Orthodox', 'Orthodox Church in America, The Orthodox Faith: Old Testament History', OCA_H, 'The Book of Ruth is a very short story of the Moabite woman whom God blessed to be the wife of Boaz, the great-grandmother of David the King')),
   ],
   'open': [
    ('silent', 'The Book of Ruth never mentions the law of Deuteronomy 23:3 or explains how Ruth’s marriage relates to it.', ['Ruth 1:1-4:22', 'Deuteronomy 23:3'], {}),
    ('silent', 'Joshua does not call Rahab a Canaanite; it names her as a prostitute of Jericho.', ['Joshua 2:1-24', 'Joshua 6:22-25'], {}),
    ('tn', 'In Deuteronomy 23:3 the NLT reads “for ten generations.” The Hebrew verse ends with a word for a long or unending time: KJV and ASV read “for ever,” YLT “to the age,” and WEB “forever.” BSB, like the NLT, does not render it. Nehemiah 13:1 reports the law as “should ever enter.”', ['Deuteronomy 23:3', 'Nehemiah 13:1'], tn('Deuteronomy 23:3', 'Strong’s H5769 (olam): “properly, concealed, i.e. the vanishing point; generally, time out of mind (past or future), i.e. (practically) eternity”', r'for ?ever|to the age', witnesses=['KJV', 'ASV', 'YLT', 'WEB'])),
   ],
   'next': [
    ('q', 'Compare what Rahab says in Joshua 2:9–11 with what Ruth says in Ruth 1:16. What does each say about Israel’s God?', ['Joshua 2:9-11', 'Ruth 1:16'], {}),
    ('q', 'Read Deuteronomy 23:3 and Nehemiah 13:1–3, then Ruth 4:13–17. What questions do these passages raise when read side by side?', ['Deuteronomy 23:3', 'Nehemiah 13:1-3', 'Ruth 4:13-17'], {}),
   ],
  },
 },
]
BLOCKS = think_blocks(THINK)
CUT = []
ABSENCE = [
 ('era-2-t0.open.1', 'Exodus 25:8–9 / 29:45–46 give no reason for the amount of detail (no “because/reason/detail” wording)', ['Exodus 25:8-9', 'Exodus 29:45-46'], r'because|reason|detail', []),
 ('era-2-t1.open.1', 'Ruth never mentions the assembly law, Ammonites, or the tenth generation', ['Ruth 1:1-4:22'], r'assembly|Ammonite|tenth generation|congregation', []),
 ('era-2-t1.open.2', 'Joshua 2 and 6:22–25 never call Rahab a Canaanite', ['Joshua 2:1-24', 'Joshua 6:22-25'], r'Canaanit', []),
]
TN_REVIEW = [
  ('Exodus 7:16', 'abad — “serve” (KJV/ASV/YLT/WEB) / “worship” (BSB, NLT)', 'kept', 'Four literal witnesses read “serve”; the same verb is used for Egypt’s forced labor in Exodus 1:13–14 (interlinear H5647 in both verses).'),
  ('Deuteronomy 23:3', 'olam — “for ever” / NLT “for ten generations”', 'kept', 'KJV, ASV, YLT, WEB render the closing word; BSB and NLT do not. Relevant to the Mishnah statement in the same guide (“eternal”).'),
  ('Joshua 2:11', 'NLT adds “supreme” (“the supreme God of the heavens”)', 'dropped', 'The guide quotes the BSB wording, which matches KJV/ASV/YLT; one note per guide on Rahab is not needed to read the question.'),
  ('John 1:14', 'skenoo — “dwelt” / YLT “did tabernacle” / NLT “made his home”', 'dropped', 'Criterion (b) fails: only YLT has the tent/tabernacle rendering.'),
  ('Other watch-list flags (yada, kavod, theos, ethne, sarx, logos, charis, levav, pistis, torah, qodesh)', 'common glosses', 'dropped', 'Literal witnesses and BSB agree on the ordinary gloss in these verses; no wording in the guides depends on a difference.'),
]
COVERAGE_NOTE = ('Thin coverage. era-2-t0: no Orthodox statement specific to the tabernacle’s purpose was found on the OCA doctrine pages (the Law page summarizes Exodus without addressing it). '
  'era-2-t1: no Catholic or Protestant official text addressing Rahab or Ruth as outsiders was found; nothing was paraphrased from memory to fill the gap.')
