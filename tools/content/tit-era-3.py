# Era 3 (United Kingdom: Saul, David & Solomon) "Think it through" guides. Verification log: docs/verification/tit-era-3-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tit_common import *
ERA_ID = 'era-3'; ERA_TITLE = 'Era 3 (United Kingdom: Saul, David & Solomon): Think it through'; WITNESS_NOTE = OT_WITNESSES
SAN20B = SEF('Sanhedrin.20b'); BER7B = SEF('Berakhot.7b'); BB14B = SEF('Bava_Batra.14b')
OCA_H = OCA + 'old-testament/history'; OCA_P = OCA + 'old-testament/psalms'
THINK = [
 {
  'id': 'era-3-t0',
  'orig': 'Why did God warn Israel about the abuses of kingship in 1 Samuel 8, yet still bind His ultimate redemption plan to David’s royal line in 2 Samuel 7?',
  'q': 'In 1 Samuel 8 the LORD tells Samuel to warn the people about what a king will take from them, yet in 2 Samuel 7 the LORD promises David a house, a kingdom, and a throne established forever. What does each passage say, and how might the two fit together?',
  'audit': 'Original presupposed (1) that God himself delivered the warning, whereas the LORD tells Samuel to warn the people and Samuel speaks it (8:9–10), and (2) that 2 Samuel 7 binds an “ultimate redemption plan” to David’s line, an interpretation the chapter does not state in those terms. Reworded to what each passage says.',
  'scope': ['1 Samuel 8:5-20', 'Deuteronomy 17:14-17', '2 Samuel 7:12-16', '1 Samuel 12:12-13', '1 Kings 11:3-4', 'Psalm 89:3-4', 'Psalm 89:38-39', 'Luke 1:32-33', 'Judges 8:22-23'],
  'parts': {
   'says': [
    ('says', 'The elders ask Samuel for a king to judge them like all the other nations, and the LORD tells Samuel that the people have rejected not Samuel but the LORD as their king.', ['1 Samuel 8:4-7'], {}),
    ('says', 'The LORD tells Samuel to listen to the people but to solemnly warn them about “the manner of the king.”', ['1 Samuel 8:9'], {}),
    ('says', 'Samuel warns that a king will take their sons, their daughters, their best fields, and a tenth of their flocks, and that they will become his slaves.', ['1 Samuel 8:11-17'], {}),
    ('says', 'Through Nathan, the LORD promises David that he will raise up David’s offspring, establish his kingdom, and establish the throne of his kingdom forever; that offspring will build a house for the LORD’s Name.', ["2 Samuel 7:4-5", "2 Samuel 7:12-13"], {'v': ('PARTIAL', 'The promise is a word given to Nathan to tell David (7:4–5), which was not cited; added and stated.')}),
    ('says', 'The LORD says that when David’s offspring does wrong he will discipline him, but his loving devotion will not be removed from him as it was from Saul.', ['2 Samuel 7:14-15'], {'v': ('PARTIAL', 'The verses speak of David’s descendant/offspring (7:12), not “son”; narrowed to the text’s word.')}),
   ],
   'tension': [
    ('says', 'Deuteronomy already anticipates Israel saying, “Let us set a king over us like all the nations,” and says the king must be one the LORD chooses, who must not acquire many horses, take many wives, or accumulate large amounts of silver and gold.', ['Deuteronomy 17:14-17'], {'v': ('PARTIAL', '“Allows” understated the command (“you are to appoint … the king whom the LORD your God shall choose”); restated in the text’s terms.')}),
    ('says', 'Gideon earlier refuses to rule over Israel, saying, “The LORD shall rule over you.”', ['Judges 8:22-23'], {}),
    ('says', 'Samuel later tells the people they asked for a king even though the LORD their God was their king, and also says the LORD has placed a king over them.', ['1 Samuel 12:12-13'], {}),
    ('says', 'Solomon has seven hundred wives, and his wives turn his heart after other gods.', ['1 Kings 11:3-4'], {}),
    ('says', 'Psalm 89 recalls God’s sworn covenant with David to establish his offspring forever, then says God has renounced the covenant with his servant.', ['Psalm 89:3-4', 'Psalm 89:38-39'], {}),
   ],
   'traditions': [
    ('trad', 'The Talmud records a dispute over 1 Samuel 8:11–17: Shmuel (as reported by Rav Yehuda) says a king is permitted to do all the actions stated there, while Rav says the passage was stated only to make the people revere the king.', ['1 Samuel 8:11-17'], trad('Jewish', 'Babylonian Talmud, Sanhedrin 20b (Sefaria)', SAN20B, 'Rav Yehuda says that Shmuel says: Concerning all the actions that are stated in the biblical passage about the king (see I Samuel 8:11–17), it is permitted for a king to perform them. Rav says: This biblical passage was stated only in order to threaten the Jewish people, so that they would accept the king’s sovereignty with reverence')),
    ('trad', 'The same page records Rabbi Yehuda listing the appointment of a king among three commandments given to Israel on entering the land, and Rabbi Nehorai saying the passage about appointing a king was stated only in response to the people’s complaint.', ['Deuteronomy 17:14-15', '1 Samuel 8:19-20'], trad('Jewish', 'Babylonian Talmud, Sanhedrin 20b (Sefaria)', SAN20B, 'Three mitzvot were commanded to the Jewish people upon their entrance into Eretz Yisrael, which apply only in Eretz Yisrael: They were commanded to establish a king for themselves…Rabbi Nehorai says: This biblical passage about appointing a king was stated only in response to the Jewish people’s complaint')),
    ('trad', 'The Catechism says that “after David, Israel gave in to the temptation of becoming a kingdom like other nations,” and that the Kingdom promised to David would be the work of the Holy Spirit.', ['1 Samuel 8:5', '2 Samuel 7:12-16'], trad('Catholic', 'Catechism of the Catholic Church §709', CCC('22'), 'But after David, Israel gave in to the temptation of becoming a kingdom like other nations. the Kingdom, however, the object of the promise made to David,…would be the work of the Holy Spirit')),
    ('trad', 'The Orthodox Church in America says that until Saul “God Himself was to be King for His People,” and that when Israel wished to be like all the nations, God yielded to their desires “with reluctance.”', ['1 Samuel 8:5-7'], trad('Orthodox', 'Orthodox Church in America, The Orthodox Faith: Old Testament History', OCA_H, 'Until Saul there was no king, for God Himself was to be King for His People. Yet Israel wished to be “like all the nations” and God yielded, with reluctance, to their desires')),
   ],
   'open': [
    ('silent', '1 Samuel 8 does not mention David or say what kind of king God would choose.', ['1 Samuel 8:1-22'], {}),
    ('tn', 'In 1 Samuel 8:9 the NLT reads “the way a king will reign,” and in 8:11 “how a king will reign.” The Hebrew noun is mishpat, a word from the same root as the verb “judge” in the people’s request for a king “to judge us” (8:5, 8:20); KJV, ASV, and BSB read “the manner of the king,” and YLT “the custom of the king.”', ['1 Samuel 8:9', '1 Samuel 8:11', '1 Samuel 8:5', '1 Samuel 8:20'], tn('1 Samuel 8:9', 'Strong’s H4941 (mishpat): “properly, a verdict (favorable or unfavorable) pronounced judicially” … “abstractly, justice”; from H8199 (shaphat): “to judge, i.e. pronounce sentence (for or against)”', r'\bmanner\b|\bcustom\b', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
   ],
   'next': [
    ('q', 'Read Deuteronomy 17:14–17 next to 1 Samuel 8:11–17. Which of the king’s limits in Deuteronomy does Samuel’s warning touch on?', ['Deuteronomy 17:14-17', '1 Samuel 8:11-17'], {}),
    ('q', 'Luke 1:32–33 speaks of the throne of David and a kingdom that will never end. How does that compare with 2 Samuel 7:13–16 and Psalm 89:38–39?', ['Luke 1:32-33', '2 Samuel 7:13-16', 'Psalm 89:38-39'], {}),
   ],
  },
 },
 {
  'id': 'era-3-t1',
  'orig': 'How does reading the Psalms alongside the historical crises in 1–2 Samuel change the way you read biblical prayer?',
  'q': 'Several psalm titles tie a psalm to a moment in David’s life that 1–2 Samuel also tells, such as Psalm 3 (fleeing Absalom), Psalm 51 (after Nathan confronts him), and Psalm 57 (fleeing Saul into the cave). What changes, and what stays uncertain, when you read one of those psalms beside the story its title names?',
  'audit': 'Original presupposed that “the Psalms” as a whole can be read alongside crises in 1–2 Samuel. Only some psalms carry titles that name a moment from David’s life, so the question was narrowed to those titles and asks the reader to notice what the titles do and do not settle.',
  'scope': ['Psalm 3:1-2', '2 Samuel 15:13-14', 'Psalm 51:1-4', 'Psalm 51:16-19', '2 Samuel 12:9-13', 'Psalm 57:1', '1 Samuel 22:1', '1 Samuel 24:3', 'Psalm 34:1', '1 Samuel 21:10-13', 'Psalm 18:1-2', '2 Samuel 22:1-3'],
  'parts': {
   'says': [
    ('says', 'Psalm 3 is titled “A Psalm of David, when he fled from his son Absalom”; 2 Samuel 15 tells how David told his servants to flee Jerusalem from Absalom.', ['Psalm 3:1', '2 Samuel 15:13-14'], {}),
    ('says', 'Psalm 51 is titled for the time Nathan the prophet came to David after Bathsheba, and asks God to blot out his transgressions; in 2 Samuel 12 David tells Nathan, “I have sinned against the LORD.”', ['Psalm 51:1', '2 Samuel 12:13'], {}),
    ('says', 'Psalm 57 is titled for when David fled from Saul into the cave and prays, “in the shadow of Your wings I will take shelter.”', ['Psalm 57:1'], {}),
    ('says', 'The song David sang on the day the LORD delivered him from all his enemies and from Saul (2 Samuel 22) and Psalm 18, whose title names the same occasion, share wording such as “The LORD is my rock, my fortress, and my deliverer.”', ['2 Samuel 22:1-3', 'Psalm 18:1-2'], {'v': ('PARTIAL', '“Closely matches” is a judgment about two whole songs that the cited verses alone cannot show; narrowed to shared wording visible in the cited verses.')}),
   ],
   'tension': [
    ('says', 'In Psalm 51 David says, “Against You, You only, have I sinned,” while in 2 Samuel 12 Nathan names what he did to Uriah and Uriah’s wife.', ['Psalm 51:4', '2 Samuel 12:9'], {}),
    ('says', 'Psalm 51 says God does not delight in sacrifice, then closes by saying that God will delight in righteous sacrifices and whole burnt offerings.', ['Psalm 51:16-19'], {}),
    ('says', 'The title of Psalm 34 says David pretended to be insane before Abimelech; 1 Samuel 21 tells of David feigning madness before Achish king of Gath.', ['Psalm 34:1', '1 Samuel 21:10-13'], {}),
    ('says', '1 Samuel places David in a cave in two different episodes: the cave of Adullam, and the cave where Saul went in while David and his men were hiding.', ['1 Samuel 22:1', '1 Samuel 24:3'], {'v': ('PARTIAL', '“Twice” implied an exhaustive count; narrowed to the two episodes cited.')}),
   ],
   'traditions': [
    ('trad', 'The Talmud asks why Psalm 3 is called “A Psalm of David” rather than a lament, and Rabbi Shimon ben Avishalom answers with a parable: like a man who is despondent before repaying a debt and glad afterward, David had been despondent after Nathan’s word “Behold, I will raise up evil against you from your house.”', ['Psalm 3:1', '2 Samuel 12:11'], trad('Jewish', 'Babylonian Talmud, Berakhot 7b (Sefaria)', BER7B, 'A Psalm of David? It should have said: A lament of David. Rabbi Shimon ben Avishalom said a parable:…Before he repaid it, he was despondent,…After he repaid it, he was glad. So too was the case with David.…“Behold, I will raise up evil against you from your house” (II Samuel 12:11), David was despondent')),
    ('trad', 'The Talmud says David wrote the book of Psalms “by means of ten elders,” including compositions of others along with his own.', ['Psalm 3:1'], trad('Jewish', 'Babylonian Talmud, Bava Batra 14b (Sefaria)', BB14B, 'David wrote the book of Psalms by means of ten elders of previous generations, assembling a collection that included compositions of others along with his own')),
    ('trad', 'The Catechism calls David “the shepherd who prays for his people and prays in their name,” and says his submission, praise, and repentance will be a model for the prayer of the people.', ['Psalm 51:1-4'], trad('Catholic', 'Catechism of the Catholic Church §2579', CCC('91'), 'David is par excellence the king "after God\'s own heart," the shepherd who prays for his people and prays in their name. His submission to the will of God, his praise, and his repentance, will be a model for the prayer of the people')),
    ('trad', 'The Orthodox Church in America says the psalms are traditionally called the “psalms of David,” although many come from other, later authors, and that the Orthodox Church follows the Septuagint numbering and wording.', ['Psalm 3:1'], trad('Orthodox', 'Orthodox Church in America, The Orthodox Faith: Psalms', OCA_P, 'They are traditionally called the “psalms of David,” although many of them most certainly come from other authors of much later times. The enumeration and the wording of the psalms differ in various scriptural traditions. The Orthodox Church follows the Septuagint version of the psalter')),
   ],
   'open': [
    ('silent', 'The narratives in 1–2 Samuel do not mention these psalms or say that David wrote a psalm on those occasions; the link comes from the psalm titles.', ['1 Samuel 21:10-22:1', '1 Samuel 24:1-22', '2 Samuel 12:1-25', '2 Samuel 15:13-37'], {}),
    ('silent', 'The title of Psalm 57 does not say which cave is meant.', ['Psalm 57:1'], {}),
    ('silent', 'Neither the psalm titles nor 1–2 Samuel say when the titles were added or by whom.', ['Psalm 3:1', 'Psalm 51:1', 'Psalm 57:1'], {}),
   ],
   'next': [
    ('q', 'Read 2 Samuel 12:1–13 and then Psalm 51:1–12. What does the psalm add that the story does not tell?', ['2 Samuel 12:1-13', 'Psalm 51:1-12'], {}),
    ('q', 'Compare 2 Samuel 22:1–7 with Psalm 18:1–6. Where do the two match, and what small differences do you notice?', ['2 Samuel 22:1-7', 'Psalm 18:1-6'], {}),
   ],
  },
 },
]
BLOCKS = think_blocks(THINK)
CUT = []
ABSENCE = [
 ('era-3-t0.open.1', '1 Samuel 8 never names David or describes the king God would choose', ['1 Samuel 8:1-22'], r'David|choose|chosen', ['1 Samuel 8:18']),
 ('era-3-t1.open.1', 'The narratives never mention a psalm, song, or writing on these occasions', ['1 Samuel 21:10-22:1', '1 Samuel 24:1-22', '2 Samuel 12:1-25', '2 Samuel 15:13-37'], r'psalm|song|\bsang|\bwr[io]te', []),
 ('era-3-t1.open.2', 'Psalm 57 title names no cave (Adullam, En Gedi)', ['Psalm 57:1'], r'Adullam|Engedi|En Gedi|En-gedi', []),
 ('era-3-t1.open.3', 'No statement about who added the titles or when', ['Psalm 3:1', 'Psalm 51:1', 'Psalm 57:1'], r'\badded|\btitle|\bwr[io]te', []),
]
TN_REVIEW = [
  ('1 Samuel 8:9; 8:11', 'mishpat — “manner” (KJV/ASV/BSB) / “custom” (YLT) / NLT “the way a king will reign”', 'kept', 'Lexicon H4941 (from H8199); shaphat “judge” occurs in 8:5, 8:6, and 8:20 (interlinear).'),
  ('2 Samuel 7:15', 'chesed — “mercy” / “lovingkindness” / “loving devotion” / NLT “favor”', 'dropped', 'Held back: needs a fuller lexicon than Strong’s (Accuracy Standard, section 5), as in the Era 5 Go Deeper log.'),
]
COVERAGE_NOTE = ('Thin coverage. No Protestant confessional text addressing 1 Samuel 8 or the psalm titles was found in the Westminster Confession, the Thirty-Nine Articles, or the Book of Concord pages checked; '
  'nothing was paraphrased from memory to fill the gap.')
