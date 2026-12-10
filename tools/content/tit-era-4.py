# Era 4 (Divided Kingdom & Prophets) "Think it through" guides. Verification log: docs/verification/tit-era-4-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tit_common import *
ERA_ID = 'era-4'; ERA_TITLE = 'Era 4 (Divided Kingdom & Prophets): Think it through'; WITNESS_NOTE = OT_WITNESSES
MAK24A = SEF('Makkot.24a'); RASHI_AM524 = SEF('Rashi_on_Amos.5.24'); RASHI_JER3713 = SEF('Rashi_on_Jeremiah.37.13')
OCA_PR = OCA + 'old-testament/prophets'
THINK = [
 {
  'id': 'era-4-t0',
  'orig': 'In Amos 5:21–24, God says He hates Israel’s worship festivals because they lack justice. How does that challenge modern ideas of what makes someone "religious"?',
  'q': 'In Amos 5:21–24 the LORD says he hates Israel’s feasts and will not accept their offerings, and calls instead for justice to roll on like a river. What does the rest of Amos 5 say was happening in Israel, and what does the passage leave unsaid about whether worship itself was the problem?',
  'audit': 'Original presupposed that verses 21–24 give the reason (“because they lack justice”); those verses contain no “because” clause, and the charges of injustice come earlier in the chapter (5:10–12). “Modern ideas of what makes someone religious” cannot be checked against the text. Reworded to point the reader to the chapter’s own charges and to what the passage leaves open.',
  'scope': ['Amos 5:4', 'Amos 5:10-12', 'Amos 5:21-25', 'Amos 4:4-5', 'Leviticus 23:2', 'Hosea 6:6', 'Micah 6:6-8', 'Isaiah 1:11', 'Isaiah 1:15-17', 'Matthew 9:13'],
  'parts': {
   'says': [
    ('says', 'The LORD says, “I hate, I despise your feasts,” and that he will not accept their burnt offerings and grain offerings or listen to the music of their harps.', ['Amos 5:21-23'], {}),
    ('says', 'Instead he says, “let justice roll on like a river, and righteousness like an ever-flowing stream.”', ['Amos 5:24'], {}),
    ('says', 'Earlier in the chapter Amos charges that they trample on the poor, take bribes, and deprive the poor of justice in the gate.', ['Amos 5:11-12'], {}),
    ('says', 'The same chapter records the LORD saying to the house of Israel, “Seek Me and live!”', ['Amos 5:4'], {}),
   ],
   'tension': [
    ('says', 'The Law itself commands appointed feasts, which it calls “the feasts of the LORD,” to be proclaimed as sacred assemblies.', ['Leviticus 23:2'], {'v': ('UNSUPPORTED', 'Amos says “your feasts”; the cited verses do not show they were the same feasts as Leviticus 23 (1 Kings 12:32 records a feast Jeroboam ordained at Bethel). Narrowed to what Leviticus says.')}),
    ('says', 'In Amos 4 the LORD tells Israel, “Go to Bethel and transgress,” and to bring their sacrifices and tithes, “For that is what you children of Israel love to do.”', ['Amos 4:4-5'], {'v': ('PARTIAL', '“Mockingly” is an interpretation of tone; replaced with the verse’s own words.')}),
    ('says', 'Other prophets say something similar: Hosea says God desires mercy, not sacrifice; Isaiah says God will not listen to their prayers and tells them to seek justice; Micah says the LORD requires them to act justly, love mercy, and walk humbly with God.', ['Hosea 6:6', 'Isaiah 1:15-17', 'Micah 6:6-8'], {}),
    ('says', 'Jesus quotes Hosea: “go and learn what this means: ‘I desire mercy, not sacrifice.’”', ['Matthew 9:13'], {}),
   ],
   'traditions': [
    ('trad', 'Rashi reads Amos 5:24 as a condition: “And you shall do this, and I will accept you,” explaining that the justice they had hidden would be revealed and stream among them like water.', ['Amos 5:24'], trad('Jewish', 'Rashi on Amos 5:24 (Sefaria)', RASHI_AM524, 'And you shall do this, and I will accept you. The justice that you have hidden and concealed shall be revealed and stream among you like water')),
    ('trad', 'The Talmud says that Amos “established the 613 mitzvot upon one,” citing Amos 5:4, “Seek Me and live”; Rav Naḥman bar Yitzḥak objects that the verse need not mean that.', ['Amos 5:4'], trad('Jewish', 'Babylonian Talmud, Makkot 24a (Sefaria)', MAK24A, 'Amos came and established the 613 mitzvot upon one, as it is stated: “So says the Lord to the house of Israel: Seek Me and live” (Amos 5:4). Rav Naḥman bar Yitzḥak objects to this: There is no proof that the verse in Amos is establishing all the mitzvot upon one')),
    ('trad', 'The Catechism says the prophets “often denounced sacrifices that were not from the heart or not coupled with love of neighbor,” and that outward sacrifice, to be genuine, must express spiritual sacrifice.', ['Amos 5:21-24', 'Hosea 6:6'], trad('Catholic', 'Catechism of the Catholic Church §2100', CCC('7D'), 'Outward sacrifice, to be genuine, must be the expression of spiritual sacrifice:…The prophets of the Old Covenant often denounced sacrifices that were not from the heart or not coupled with love of neighbor')),
    ('trad', 'The Orthodox Church in America calls Amos “the great proclaimer of the justice of God against the injustices of His People.”', ['Amos 5:24'], trad('Orthodox', 'Orthodox Church in America, The Orthodox Faith: Old Testament Prophets', OCA_PR, 'Amos is the great proclaimer of the justice of God against the injustices of His People')),
   ],
   'open': [
    ('silent', 'Amos 5:21–24 does not say that the feasts or offerings themselves were forbidden or wrongly performed.', ['Amos 5:21-24'], {}),
    ('silent', 'Amos 5:25 asks whether Israel brought sacrifices and offerings during the forty years in the wilderness, but does not give the answer.', ['Amos 5:25'], {}),
   ],
   'next': [
    ('q', 'Read Amos 5:10–12 and then 5:21–24. Which specific actions in the first passage does the call for justice in the second seem to answer?', ['Amos 5:10-12', 'Amos 5:21-24'], {}),
    ('q', 'Compare Amos 5:21–24 with Micah 6:6–8. What does each prophet set against offerings, and what does each ask for instead?', ['Amos 5:21-24', 'Micah 6:6-8'], {}),
   ],
  },
 },
 {
  'id': 'era-4-t1',
  'orig': 'Why did Jeremiah’s contemporaries consider him a traitor for telling Judah to surrender to Babylon?',
  'q': 'Jeremiah told the people of Jerusalem that whoever surrendered to the Babylonians would live. What do his accusers say about him in their own words, and what does Jeremiah say his message is based on?',
  'audit': 'Original presupposed the word “traitor.” The Hebrew text never uses it: Irijah accuses Jeremiah of deserting to the Chaldeans (37:13), and the officials say he is weakening the soldiers and not seeking the people’s welfare (38:4). “Traitor” comes from the NLT’s rendering of 38:4 (see the translation note). Reworded to the accusers’ own words.',
  'scope': ['Jeremiah 21:8-10', 'Jeremiah 37:11-15', 'Jeremiah 38:2-4', 'Jeremiah 38:17-18', 'Jeremiah 26:8-11', 'Jeremiah 26:16-19', 'Jeremiah 28:2-4', 'Jeremiah 28:15-17', 'Jeremiah 7:4', 'Jeremiah 1:9', 'Jeremiah 20:9', 'Jeremiah 27:12', 'Isaiah 37:33-35', 'Deuteronomy 18:21-22', 'Jeremiah 39:11-12'],
  'parts': {
   'says': [
    ('says', 'The LORD tells Jeremiah to tell the people that he sets before them the way of life and the way of death: whoever stays in the city will die, but whoever surrenders to the Chaldeans will live.', ['Jeremiah 21:8-9'], {'v': ('PARTIAL', '21:8 is an instruction to Jeremiah (“you are to tell this people”); stated as such.')}),
    ('says', 'When Jeremiah tries to leave Jerusalem for the land of Benjamin, Irijah the captain of the guard seizes him, saying, “You are deserting to the Chaldeans!” Jeremiah answers, “That is a lie.”', ['Jeremiah 37:12-14'], {}),
    ('says', 'The officials tell the king that Jeremiah ought to die because he is discouraging the warriors and all the people, and that he is not seeking the well-being of these people but their ruin.', ['Jeremiah 38:4'], {}),
    ('says', 'Jeremiah presents the message as the LORD’s word: “This is what the LORD says.” At his call the LORD tells him, “I have put My words in your mouth.”', ["Jeremiah 38:1-3", "Jeremiah 1:9"], {'v': ('PARTIAL', 'That Jeremiah is the speaker of 38:2–3 is shown in 38:1, which was not cited; added.')}),
    ('says', 'Jeremiah tells King Zedekiah that if he surrenders to the officers of the king of Babylon, he will live and the city will not be burned.', ['Jeremiah 38:17-18'], {}),
   ],
   'tension': [
    ('says', 'In Hezekiah’s day, Isaiah sent Hezekiah the LORD’s word that the king of Assyria would not enter Jerusalem and that the LORD would defend the city.', ["Isaiah 37:21", "Isaiah 37:33-35"], {'v': ('PARTIAL', '“A century earlier” is a date not stated in the cited verses, and the addressee is shown only in 37:21 (not cited). Removed the date and added 37:21.')}),
    ('says', 'The prophet Hananiah says in the LORD’s name that within two years the LORD will break the yoke of the king of Babylon; Jeremiah says the LORD did not send him, and Hananiah dies that year.', ["Jeremiah 28:2-4", "Jeremiah 28:11", "Jeremiah 28:15-17"], {'v': ('PARTIAL', 'In 28:3 “within two years” applies to the temple articles; the yoke within two years is in 28:11, which was not cited. Added 28:11.')}),
    ('says', 'Jeremiah is sent to the temple gate to warn the people not to trust in deceptive words: “This is the temple of the LORD.”', ["Jeremiah 7:2", "Jeremiah 7:4"], {'v': ('PARTIAL', 'The speaker and setting are in 7:2, which was not cited; added.')}),
    ('says', 'When priests and prophets say Jeremiah deserves death for prophesying against the city, some elders recall that Micah prophesied that Jerusalem would become a heap of rubble, and that Hezekiah did not put him to death.', ['Jeremiah 26:11', 'Jeremiah 26:17-19'], {'v': ('PARTIAL', '“A similar message” is a judgment; replaced with what the elders say Micah prophesied.')}),
    ('says', 'Deuteronomy says a prophet whose message does not come to pass has spoken presumptuously.', ['Deuteronomy 18:21-22'], {}),
    ('says', 'After the city falls, Nebuchadnezzar orders that Jeremiah be looked after and that no harm come to him.', ['Jeremiah 39:11-12'], {}),
   ],
   'traditions': [
    ('trad', 'Rashi explains that the captain at the Gate of Benjamin was appointed to guard “so that no man should leave the city to make peace with the Chaldeans.”', ['Jeremiah 37:13'], trad('Jewish', 'Rashi on Jeremiah 37:13 (Sefaria)', RASHI_JER3713, 'Appointed to guard so that no man should leave the city to make peace with the Chaldeans')),
    ('trad', 'The Orthodox Church in America calls Jeremiah “a most reluctant prophet” who “suffered greatly at the hands of the people and was constantly persecuted for his proclamation of the Word of the Lord.”', ['Jeremiah 20:9', 'Jeremiah 37:15'], trad('Orthodox', 'Orthodox Church in America, The Orthodox Faith: Old Testament Prophets', OCA_PR, 'Jeremiah, a most reluctant prophet, suffered greatly at the hands of the people and was constantly persecuted for his proclamation of the Word of the Lord')),
   ],
   'open': [
    ('tn', 'In Jeremiah 38:4 the NLT has the officials say, “This man is a traitor!” The Hebrew reads that this man is not seeking the shalom (welfare, peace) of the people but their harm: KJV and ASV read “seeketh not the welfare of this people, but the hurt,” YLT “not seeking for the peace of this people,” and BSB “not seeking the well-being of these people.” The same verb “seek” and the same noun shalom appear in Jeremiah 29:7, where the exiles are told to seek the peace (BSB “prosperity”) of Babylon.', ['Jeremiah 38:4', 'Jeremiah 29:7'], tn('Jeremiah 38:4', 'Strong’s H7965 (shalom): “safe, i.e. (figuratively) well, happy, friendly; also (abstractly) welfare, i.e. health, prosperity, peace”; H1875 (darash): “to seek or ask”', r'welfare|peace|well-being', witnesses=['KJV', 'ASV', 'YLT', 'BSB', 'WEB'])),
    ('silent', 'Jeremiah 37:11–15 does not say whether Jeremiah was in fact leaving to join the Chaldeans; it gives his purpose (to claim his portion in Benjamin) and his denial.', ['Jeremiah 37:11-15'], {'v': ('PARTIAL', 'The absence check covered 37:11–15, not all of 37–38; scope narrowed to what was checked.')}),
   ],
   'next': [
    ('q', 'Read Jeremiah 38:4 in two translations. How does the officials’ accusation read when it is “not seeking their welfare” rather than “traitor”?', ['Jeremiah 38:4'], {}),
    ('q', 'Jeremiah 28 shows two prophets speaking in the LORD’s name with opposite messages. What test does Deuteronomy 18:21–22 give, and how does Jeremiah 28:15–17 end?', ['Jeremiah 28:15-17', 'Deuteronomy 18:21-22'], {}),
   ],
  },
 },
]
BLOCKS = think_blocks(THINK)
CUT = []
ABSENCE = [
 ('era-4-t0.open.1', 'Amos 5:21–24 has no wording that the feasts were forbidden, unlawful, or performed incorrectly', ['Amos 5:21-24'], r'forbid|unlawful|wrong|incorrect|improper|not commanded', []),
 ('era-4-t0.open.2', 'Amos 5:25 has no answer clause', ['Amos 5:25'], r'\b(yes|no)\b|you did|you did not', []),
 ('era-4-t1.open.2', 'Jeremiah 37:11–15 never says he was in fact going over to the Chaldeans', ['Jeremiah 37:11-15'], r'deserting|defecting|falling away|fall away', ['Jeremiah 37:13', 'Jeremiah 37:14']),
]
TN_REVIEW = [
  ('Jeremiah 38:4', 'shalom — “welfare” (KJV/ASV/WEB) / “peace” (YLT) / “well-being” (BSB) / NLT “This man is a traitor!”', 'kept', 'Directly bears on the question’s original wording; interlinear H1875 + H7965 present in 38:4.'),
  ('Amos 5:24', 'galal — “let justice roll” (BSB/WEB/ASV) / NLT “Instead, I want to see a mighty flood of justice”', 'dropped', 'The NLT’s wording keeps the sense of the command form; no meaning the question depends on is lost.'),
  ('Jeremiah 38:4', 'raphah — “weakens the hands” (KJV/ASV/WEB/YLT) / BSB “discouraging” / NLT “undermine the morale”', 'dropped', 'Idiom; the BSB, NLT and literal witnesses agree in sense.'),
]
COVERAGE_NOTE = ('Thin coverage. era-4-t1: no Catholic or Protestant official text on Jeremiah’s accusers was found (the Catechism mentions Jeremiah only for Jeremiah 31:3 and the canon list); '
  'era-4-t0: no Protestant confessional text on Amos 5 was found. Nothing was paraphrased from memory to fill the gaps.')
