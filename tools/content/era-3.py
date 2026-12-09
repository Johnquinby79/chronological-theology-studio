# Era 3 (United Kingdom: Saul, David & Solomon) Go Deeper content. Verification log: docs/verification/era-3-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
ERA_ID = 'era-3'; ERA_TITLE = 'Era 3 (United Kingdom: Saul, David & Solomon)'; WITNESS_NOTE = OT_WITNESSES
OCA_H = OCA + 'old-testament/history'; OCA_W = OCA + 'old-testament/wisdom'; OCA_P = OCA + 'old-testament/psalms'
UMC = 'https://www.umc.org/en/content/articles-of-religion'
UMC_NOTE = {'snote': 'Fetched with WebFetch on 2026-12-09; direct curl requests to umc.org return HTTP 403, so the excerpt was matched against that fetched copy.'}
APOL12 = BOC + 'defense/of-repentance/'
BLOCKS = [
# ---------------------------------------------------------------- e3-1
{ 'id': 'e3-1', 'ref': '1 Samuel 1–31', 'scope': ['1 Samuel 1-31', 'Psalm 57'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Hannah, who has no children, prays at Shiloh; she later gives birth to Samuel and gives him to the LORD.', ["1 Samuel 1:9-11", "1 Samuel 1:20", "1 Samuel 1:27-28"], {'v': ('PARTIAL', 'Shiloh is named in 1:9, which was not cited; added 1:9.')}),
      ('says', "The LORD calls the boy Samuel in the night, and Samuel answers, “Speak, for Your servant is listening.”", ['1 Samuel 3:10'], {}),
      ('says', "The elders of Israel ask Samuel to appoint a king to judge them like all the other nations.", ['1 Samuel 8:4-5'], {}),
      ('says', "Samuel pours oil on Saul’s head and tells him the LORD has anointed him ruler.", ['1 Samuel 10:1'], {}),
      ('says', 'Samuel tells Saul, “Obedience is better than sacrifice.”', ['1 Samuel 15:22'], {'v': ('PARTIAL', 'Quote matched to BSB (WEB “to obey”); “after Saul disobeys” was not in the cited verse.')}),
      ('says', "Samuel anoints David, the youngest of Jesse’s sons, and the Spirit of the LORD rushes upon David from that day forward.", ['1 Samuel 16:11-13'], {}),
      ('says', 'David strikes down the Philistine Goliath with a sling and a stone.', ["1 Samuel 17:4", "1 Samuel 17:49-50"], {'v': ('PARTIAL', 'Goliath is named in 17:4, which was not cited; added 17:4.')}),
      ('says', "Twice David has the chance to kill Saul and refuses to harm “the LORD’s anointed.”", ['1 Samuel 24:6', '1 Samuel 26:9-11'], {}),
      ('says', "Saul dies in battle with the Philistines on Mount Gilboa, falling on his own sword.", ['1 Samuel 31:1-4'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "When Samuel looks at Jesse’s sons, the LORD tells him that man looks at the outward appearance, but the LORD looks at the heart.", ['1 Samuel 16:6-7'], {}),
        ('says', "Jonathan, Saul’s son, loves David as himself and makes a covenant with him.", ['1 Samuel 18:1-3'], {}),
        ('says', "The title of Psalm 57 ties it to the time David fled from Saul into the cave.", ['Psalm 57:1'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "The LORD tells Samuel that in asking for a king the people have rejected not Samuel but the LORD as their king.", ['1 Samuel 8:7'], {}),
      ('says', "Samuel tells Saul that his kingdom will not endure and that the LORD has sought a man after His own heart.", ['1 Samuel 13:14'], {}),
      ('says', 'The Spirit of the LORD departs from Saul, and David’s playing of the harp brings Saul relief.', ['1 Samuel 16:14', '1 Samuel 16:23'], {'v': ('PARTIAL', 'BSB and WEB both say “harp,” not “lyre.”')}),
    ],
    'deeper': [
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "1 Samuel 28 never calls the woman at Endor a witch; BSB calls her a medium, and WEB a woman who has a familiar spirit.", ['1 Samuel 28:7'], {}),
        ('says', "Samuel warns that a king will take the people’s sons, daughters, fields, and a tenth of their flocks.", ['1 Samuel 8:11-17'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Catechism teaches that the infant Samuel “must have learned from his mother Hannah how ‘to stand before the LORD’ and from the priest Eli how to listen to his word.”", ['1 Samuel 1:26-28', '1 Samuel 3:9-10'], trad('Catholic', 'Catechism of the Catholic Church §2578', CCC('91'), 'the infant Samuel must have learned from his mother Hannah how "to stand before the LORD" and from the priest Eli how to listen to his word: "Speak, LORD, for your servant is listening."')),
      ('trad', "The Orthodox Church in America’s catechetical text says that until Saul “there was no king, for God Himself was to be King for His People,” and that God yielded “with reluctance” to Israel’s wish to be like all the nations.", ['1 Samuel 8:5-7'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “History”', OCA_H, 'Until Saul there was no king, for God Himself was to be King for His People. Yet Israel wished to be “like all the nations” and God yielded, with reluctance, to their desires')),
      ('trad', "The Talmud derives from Hannah’s silent prayer, whose lips moved while her voice was not heard, that one does not raise one’s voice in the Amida prayer.", ['1 Samuel 1:13'], trad('Jewish', 'Babylonian Talmud, Berakhot 31a', SEF('Berakhot.31a'), 'I might have thought that one may make his voice heard in his Amida prayer; it has already been articulated by Hannah in her prayer, as it is stated: “And Hannah spoke in her heart, only her lips moved and her voice could not be heard”')),
      ('trad', "The Mishnah gives the love of David and Jonathan as its example of a love that “did not depend on anything” and so never ceases.", ['1 Samuel 18:1-3'], trad('Jewish', 'Mishnah Avot 5:16', SEF('Mishnah_Avot.5.16'), 'And what is an example of love that did not depend on anything? Such was the love of David and Jonathan')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', "Hannah sings that the LORD brings low and exalts and lifts the needy from the ash heap; in Luke, Mary sings that God has brought down rulers and exalted the humble.", ['1 Samuel 2:7-8', 'Luke 1:52'], {}),
      ('says', "Hannah’s song ends with the LORD giving strength to His king and exalting the horn of His anointed.", ['1 Samuel 2:10'], {}),
      ('says', "In Acts, Paul recalls God’s words about David: “a man after My own heart.”", ['Acts 13:22', '1 Samuel 13:14'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "The LORD looks at the heart, not the outward appearance (1 Samuel 16:7). Where do you judge by appearances?", ['1 Samuel 16:7'], {}),
      ('q', "For a group: David twice refuses to harm Saul (1 Samuel 24; 26). What makes restraint hard when someone is treating us unjustly?", ['1 Samuel 24:4-7', '1 Samuel 26:9-11'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-2
{ 'id': 'e3-2', 'ref': '2 Samuel 1–5; 1 Chronicles 1–12', 'scope': ['2 Samuel 1-5', '1 Chronicles 1-12', 'Psalm 1', 'Psalm 2'], 'levels': {
  'observe': {
    'items': [
      ('says', "David laments over Saul and Jonathan: “How the mighty have fallen!”", ['2 Samuel 1:17', '2 Samuel 1:19'], {}),
      ('says', "The men of Judah anoint David king over the house of Judah at Hebron.", ['2 Samuel 2:4'], {}),
      ('says', "There is a long war between the house of Saul and the house of David.", ['2 Samuel 3:1'], {}),
      ('says', "All the tribes of Israel come to David at Hebron, and the elders anoint him king over Israel.", ['2 Samuel 5:1-3'], {}),
      ('says', "David is thirty years old when he becomes king, and he reigns forty years.", ['2 Samuel 5:4'], {}),
      ('says', "David captures the stronghold of Zion, which is called the City of David.", ['2 Samuel 5:7'], {}),
      ('says', "1 Chronicles begins its genealogies with Adam, Seth, Enosh.", ['1 Chronicles 1:1'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'At Abner’s burial King David walks behind the funeral bier and weeps at his tomb.', ['2 Samuel 3:31-32'], {'v': ('PARTIAL', 'The cited verses describe the burial, not the killing.')}),
        ('says', "1 Chronicles 10 tells of Saul’s death and says he died because of his unfaithfulness to the LORD and because he consulted a medium.", ['1 Chronicles 10:13-14'], {}),
        ('says', "Psalm 2 speaks of the kings of the earth setting themselves against the LORD and His Anointed, and the LORD says, “You are My Son; today I have become Your Father.”", ['Psalm 2:2', 'Psalm 2:7'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'An Amalekite tells David that he killed Saul at Saul’s request and brings him the crown from Saul’s head and the band from his arm.', ['2 Samuel 1:8-10'], {'v': ('PARTIAL', '“Wounded” and “armband” were looser than the text.')}),
      ('says', "David has the Amalekite struck down for saying he killed the LORD’s anointed.", ['2 Samuel 1:14-16'], {}),
      ('says', 'David realizes that the LORD has established him as king over Israel for the sake of His people.', ['2 Samuel 5:12'], {'v': ('PARTIAL', 'The text says David “realized” (WEB “perceived”); it does not quote him.')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Psalm 2:12 KJV, ASV, and BSB read “Kiss the Son,” and YLT “Kiss the Chosen One”; the NLT reads “Submit to God’s royal son.” Strong’s defines the verb nashaq as “to kiss, literally or figuratively (touch)” and the noun bar as “the heir (apparent to the throne).”", ['Psalm 2:12'], tn('Psalm 2:12', 'Strong’s H5401 (nashaq): “to kiss, literally or figuratively (touch)”; H1248 (bar): “the heir (apparent to the throne)”', r'\bkiss', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', "The two accounts of Saul’s end differ: 1 Samuel 31 says Saul fell on his own sword, while in 2 Samuel 1 an Amalekite claims he killed Saul.", ['1 Samuel 31:4', '2 Samuel 1:10'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Mishnah records Rabbi Yehuda’s view that a king may follow a funeral bier, “as that is what we found with regard to King David, who followed the bier of Abner,” and the Sages’ reply that David did so to appease the people.", ['2 Samuel 3:31-37'], trad('Jewish', 'Mishnah Sanhedrin 2:3', SEF('Mishnah_Sanhedrin.2.3'), 'Rabbi Yehuda says: If he wishes to follow the bier, he follows it, as that is what we found with regard to King David, who followed the bier of Abner. … The Sages said to Rabbi Yehuda: The matter was only to appease the people')),
      ('trad', "The Orthodox Church in America’s catechetical text notes that in the Septuagint Chronicles are called Paralipomena, “that which has been left out,” indicating their purpose of filling in what the earlier historical books exclude.", ['1 Chronicles 1:1'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “History”', OCA_H, 'In the Septuagint Bible the Chronicles are called Paralipomena which means “that which has been left out,” thus indicating their purpose as being to fill in what has been excluded from the earlier historical books of the Bible')),
      ('trad', "The Catechism notes that the blind men’s cry, “Have mercy on us, Son of David,” has been renewed in the traditional prayer known as the Jesus Prayer.", ['2 Samuel 5:3', 'Matthew 9:27'], trad('Catholic', 'Catechism of the Catholic Church §2616', CCC('93'), 'The urgent request of the blind men, "Have mercy on us, Son of David" or "Jesus, Son of David, have mercy on me!" has-been renewed in the traditional prayer to Jesus known as the Jesus Prayer')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', 'Psalm 2 says, “You are My Son; today I have become Your Father,” and Hebrews 1:5 quotes those words, asking to which of the angels God ever said them.', ['Psalm 2:7', 'Hebrews 1:5'], {'v': ('PARTIAL', '“Applies to the Son” went beyond the single cited verse.')}),
      ('says', "David becomes king at Hebron and later reigns in Jerusalem, which 2 Samuel calls the City of David.", ['2 Samuel 5:5', '2 Samuel 5:7'], {}),
      ('says', "The tribes tell David that the LORD said to him, “You will shepherd My people Israel.”", ['2 Samuel 5:2'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "David mourns Saul, who hunted him (2 Samuel 1:17-27). What does honest grief for a difficult person look like?", ['2 Samuel 1:17-27'], {}),
      ('q', "For a group: Psalm 1 contrasts the tree planted by streams with chaff (Psalm 1:3-4). What “streams” keep you rooted?", ['Psalm 1:3-4'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-3
{ 'id': 'e3-3', 'ref': '2 Samuel 6–10; 1 Chronicles 13–19', 'scope': ['2 Samuel 6-10', '1 Chronicles 13-19', 'Psalm 23', 'Psalm 24'], 'levels': {
  'observe': {
    'items': [
      ('says', "When the oxen stumble, Uzzah reaches out to the ark of God, and God strikes him down.", ['2 Samuel 6:6-7'], {}),
      ('says', "David dances before the LORD with all his might, wearing a linen ephod, as the ark is brought up.", ['2 Samuel 6:14-15'], {}),
      ('says', "Michal, Saul’s daughter, despises David when she sees him leaping and dancing.", ['2 Samuel 6:16'], {}),
      ('says', "David tells Nathan that he lives in a house of cedar while the ark of God remains in a tent.", ['2 Samuel 7:2'], {}),
      ('says', "Through Nathan, God says that David’s offspring will build a house for His Name, and He will establish the throne of his kingdom forever.", ['2 Samuel 7:12-13'], {}),
      ('says', "David shows kindness to Mephibosheth, Jonathan’s son, for Jonathan’s sake, and he eats at the king’s table.", ['2 Samuel 9:7', '2 Samuel 9:13'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "God says of David’s offspring, “I will be his Father, and he will be My son.”", ['2 Samuel 7:14'], {}),
        ('says', "1 Chronicles 16 includes a song of thanks that David gives to Asaph and his brothers.", ['1 Chronicles 16:7-8'], {}),
        ('says', "Psalm 24 asks, “Who may ascend the hill of the LORD?” and answers, “He who has clean hands and a pure heart.”", ['Psalm 24:3-4'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', '1 Chronicles says the LORD burst forth in anger the first time because the Levites were not with them, and this time the Levites carried the ark on their shoulders with the poles, as Moses had commanded.', ['1 Chronicles 15:13-15'], {'v': ('PARTIAL', '“Not carried properly” paraphrased 15:13 loosely; matched to the text.')}),
      ('says', 'God says He will establish a house for David, and that David’s house and kingdom will endure forever before Him.', ['2 Samuel 7:11', '2 Samuel 7:16'], {'v': ('PARTIAL', 'BSB “establish a house” (WEB “make you a house”); matched to BSB.')}),
      ('says', "David responds by asking, “Who am I, O Lord GOD, and what is my house, that You have brought me this far?”", ['2 Samuel 7:18'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In 2 Samuel 7:11 KJV, ASV, YLT, and BSB all say the LORD will make (or establish) “a house” for David; the NLT adds the explanation “a dynasty of kings.” Strong’s defines bayith as “a house (in the greatest variation of applications, especially family, etc.).” In 7:13 David’s offspring will build a “house” for God’s Name, using the same word.", ['2 Samuel 7:11', '2 Samuel 7:13'], tn('2 Samuel 7:11', 'Strong’s H1004 (bayith): “a house (in the greatest variation of applications, especially family, etc.)”', r'\bhouse', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', "In Psalm 23:4 KJV, ASV, and BSB read “the valley of the shadow of death,” and YLT “a valley of death-shade”; the NLT reads “the darkest valley.” Strong’s defines tsalmaveth as “shade of death, i.e. the grave (figuratively, calamity).”", ['Psalm 23:4'], tn('Psalm 23:4', 'Strong’s H6757 (tsalmaveth): “shade of death, i.e. the grave (figuratively, calamity)”', r'death', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', '2 Samuel 6:7 gives the reason in a single phrase, which BSB renders “for his irreverence” and WEB “for his error.”', ['2 Samuel 6:6-7'], {'v': ('PARTIAL', 'Recast from a silent claim (which could not be checked by script) to what the verse says, with both witnesses.')}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Catechism teaches that the prayer of the People of God “flourishes in the shadow of God’s dwelling place, first the ark of the covenant and later the Temple.”", ['2 Samuel 6:17', '1 Chronicles 16:1'], trad('Catholic', 'Catechism of the Catholic Church §2578', CCC('91'), 'The prayer of the People of God flourishes in the shadow of God\'s dwelling place, first the ark of the covenant and later the Temple')),
      ('trad', "The Catechism lists the ark of the covenant among images God ordained or permitted in the Old Testament that “pointed symbolically toward salvation by the incarnate Word.”", ['2 Samuel 6:2'], trad('Catholic', 'Catechism of the Catholic Church §2130', CCC('7F'), 'already in the Old Testament, God ordained or permitted the making of images that pointed symbolically toward salvation by the incarnate Word: so it was with the bronze serpent, the ark of the covenant, and the cherubim')),
      ('trad', "The Mishnah records that on the first day of the week the Levites in the Temple recited Psalm 24, “The earth is the Lord’s and all it contains.”", ['Psalm 24:1'], trad('Jewish', 'Mishnah Tamid 7:4', SEF('Mishnah_Tamid.7.4'), 'On the first day of the week they would recite the psalm beginning: “A psalm of David. The earth is the Lord’s and all it contains, the world and all who live in it” (Psalms, chapter 24)')),
      ('trad', "The Orthodox Church in America’s catechetical text says many of the psalms “are centered in the cultic rituals of the Jerusalem temple and the Davidic kingship.”", ['1 Chronicles 16:7-36'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Psalms”', OCA_P, 'Many of the psalms are centered in the cultic rituals of the Jerusalem temple and the Davidic kingship')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'kingdom', 'sacred-space'],
    'items': [
      ('says', "Gabriel tells Mary that God will give her son the throne of his father David and his kingdom will never end.", ['Luke 1:32-33', '2 Samuel 7:16'], {}),
      ('says', 'Hebrews 1:5 quotes God’s words to David, “I will be His Father, and He will be My Son.”', ['Hebrews 1:5', '2 Samuel 7:14'], {'v': ('PARTIAL', '“Of the Son” went beyond the single cited verse.')}),
      ('says', "Jesus says, “I am the good shepherd”; Psalm 23 begins, “The LORD is my shepherd.”", ['John 10:11', 'Psalm 23:1'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "David asks, “Who am I … that You have brought me this far?” (2 Samuel 7:18). What has God brought you through?", ['2 Samuel 7:18'], {}),
      ('q', "For a group: David dances with joy; Michal despises him (2 Samuel 6:14-16). What makes wholehearted worship uncomfortable for people?", ['2 Samuel 6:14-16'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-4
{ 'id': 'e3-4', 'ref': '2 Samuel 11–12; 1 Chronicles 20', 'scope': ['2 Samuel 11-12', '1 Chronicles 20', 'Psalm 32', 'Psalm 51'], 'levels': {
  'observe': {
    'items': [
      ('says', 'In the spring, at the time when kings march out to war, David stays in Jerusalem.', ['2 Samuel 11:1'], {'v': ('PARTIAL', 'Matched to the text’s wording.')}),
      ('says', "From his roof David sees Bathsheba, the wife of Uriah the Hittite, sends for her, and sleeps with her; she sends word that she is pregnant.", ['2 Samuel 11:2-5'], {}),
      ('says', 'David writes to Joab to put Uriah at the front of the fiercest battle so that he will be struck down, and Uriah dies.', ['2 Samuel 11:14-17'], {'v': ('PARTIAL', 'Matched to the text’s wording (“at the front”).')}),
      ('says', "The thing David had done was evil in the sight of the LORD.", ['2 Samuel 11:27'], {}),
      ('says', "Nathan tells David a story of a rich man who takes a poor man’s only ewe lamb, then says to David, “You are the man!”", ['2 Samuel 12:1-7'], {}),
      ('says', "David says, “I have sinned against the LORD,” and Nathan replies that the LORD has taken away his sin; he will not die.", ['2 Samuel 12:13'], {}),
      ('says', "The child born to Bathsheba dies; later she bears Solomon, and the LORD loves him.", ['2 Samuel 12:18', '2 Samuel 12:24'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "Uriah refuses to go home to his wife while the ark, Israel, and Judah are staying in tents.", ['2 Samuel 11:11'], {}),
        ('says', "Nathan says the sword will never depart from David’s house.", ['2 Samuel 12:10'], {}),
        ('says', "The title of Psalm 51 ties it to Nathan coming to David after his adultery with Bathsheba.", ['Psalm 51:1'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "In Psalm 51 the psalmist prays, “Create in me a clean heart, O God, and renew a right spirit within me.”", ['Psalm 51:10'], {}),
      ('says', "Psalm 51 says the sacrifices of God are a broken spirit and a broken and contrite heart.", ['Psalm 51:17'], {}),
      ('says', 'Psalm 32 says that when the psalmist kept silent he groaned all day long, and when he acknowledged his sin, the LORD forgave the guilt of his sin.', ['Psalm 32:3', 'Psalm 32:5'], {'v': ('PARTIAL', 'BSB “became brittle” and WEB “wasted away” differ; narrowed to wording both share.')}),
    ],
    'deeper': [
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "1 Chronicles 20 tells of the siege of Rabbah but does not mention Bathsheba or Uriah.", ['1 Chronicles 20:1-3'], {}),
        ('silent', 'In 2 Samuel 11 the only words given to Bathsheba are her message, “I am pregnant.”', ['2 Samuel 11:3', '2 Samuel 11:5'], {'v': ('PARTIAL', '“Thoughts” cannot be checked by script; narrowed to recorded words.')}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Catechism recalls that Nathan, to spur David to repentance, told the story of a rich man who envied a poor man and stole his one ewe lamb, in its teaching on the tenth commandment.", ['2 Samuel 12:1-7'], trad('Catholic', 'Catechism of the Catholic Church §2538', CCC('8U'), 'When the prophet Nathan wanted to spur King David to repentance, he told him the story about the poor man who had only one ewe lamb that he treated like his own daughter and the rich man who, despite the great number of his flocks, envied the poor man and ended by stealing his lamb')),
      ('trad', "The Catechism quotes a Byzantine absolution formula: “May the same God, who through the Prophet Nathan forgave David when he confessed his sins … forgive you.”", ['2 Samuel 12:13'], trad('Catholic', 'Catechism of the Catholic Church §1481', CCC('4H'), 'May the same God, who through the Prophet Nathan forgave David when he confessed his sins … forgive you')),
      ('trad', "The Apology of the Augsburg Confession describes David, reproved by Nathan, saying “I have sinned against the Lord” as contrition, and then hearing the absolution.", ['2 Samuel 12:13'], trad('Lutheran', 'Apology of the Augsburg Confession, Art. XII (Of Repentance)', APOL12, 'So David is reproved by Nathan, and, terrified, he says, 2 Sam. 12:13: I have sinned against the Lord. This is contrition. Afterward he hears the absolution')),
      ('trad', "The United Methodist Articles of Religion teach that after justification we may fall into sin and, “by the grace of God, rise again and amend our lives.”", ['Psalm 51:10-12'], trad('Methodist', 'United Methodist Articles of Religion, Article XII', UMC, 'After we have received the Holy Ghost, we may depart from grace given, and fall into sin, and, by the grace of God, rise again and amend our lives', **UMC_NOTE)),
      ('trad', "The Westminster Confession teaches that “every man is bound to make private confession of his sins to God, praying for the pardon thereof.”", ['Psalm 32:5'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 15.6', WCF, 'every man is bound to make private confession of his sins to God, praying for the pardon thereof')),
      ('trad', "The Talmud records the view of Rabbi Shmuel bar Naḥmani in the name of Rabbi Yonatan that “anyone who says that David sinned with Bathsheba is nothing other than mistaken,” and records Rav’s remark that Rabbi Yehuda HaNasi sought to read the verse in David’s favor.", ['2 Samuel 12:9'], trad('Jewish', 'Babylonian Talmud, Shabbat 56a', SEF('Shabbat.56a'), 'Rabbi Shmuel bar Naḥmani said that Rabbi Yonatan said: Anyone who says that David sinned with Bathsheba is nothing other than mistaken … Rav said: Rabbi Yehuda HaNasi, who descends from the house of David, seeks to teach the verse in favor of David')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', 'Matthew’s genealogy names David as the father of Solomon by Uriah’s wife.', ['Matthew 1:6'], {'v': ('PARTIAL', 'Quoted wording did not match BSB; unquoted.')}),
      ('says', "Paul quotes Psalm 32: “Blessed are they whose lawless acts are forgiven, whose sins are covered.”", ['Romans 4:7', 'Psalm 32:1'], {}),
      ('says', "Psalm 51 asks God to wash and cleanse the psalmist from sin and to restore the joy of His salvation.", ['Psalm 51:2', 'Psalm 51:12'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "David sees the injustice in Nathan’s story before he sees his own (2 Samuel 12:5-7). Why is it easier to see wrong in others?", ['2 Samuel 12:5-7'], {}),
      ('q', "For a group: Psalm 32:3-5 contrasts silence and confession. What helps people move from hiding to honesty?", ['Psalm 32:3-5'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-5
{ 'id': 'e3-5', 'ref': '2 Samuel 13–15', 'scope': ['2 Samuel 13-15', 'Psalm 3'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Amnon son of David forces his sister Tamar, and afterward hates her with an intense hatred.', ["2 Samuel 13:1", "2 Samuel 13:14-15"], {'v': ('PARTIAL', '“Half-sister” is an inference not stated in the cited verses; added 13:1 for “son of David.”')}),
      ('says', "Tamar puts ashes on her head, tears her robe, and lives desolate in her brother Absalom’s house.", ['2 Samuel 13:19-20'], {}),
      ('says', "When David hears of it he is very angry.", ['2 Samuel 13:21'], {}),
      ('says', "Two years later Absalom has his servants kill Amnon, then flees to Geshur.", ['2 Samuel 13:23', '2 Samuel 13:28-29', '2 Samuel 13:37'], {}),
      ('says', "Joab sends a wise woman from Tekoa to persuade David to bring Absalom back.", ['2 Samuel 14:1-3', '2 Samuel 14:21'], {}),
      ('says', "Absalom stands by the city gate and steals the hearts of the men of Israel.", ['2 Samuel 15:2', '2 Samuel 15:6'], {}),
      ('says', "Absalom has himself proclaimed king in Hebron, and David flees Jerusalem.", ['2 Samuel 15:10', '2 Samuel 15:14'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'No one in all Israel is as handsome and highly praised as Absalom, and he cuts his hair every year because it grows so heavy.', ['2 Samuel 14:25-26'], {'v': ('PARTIAL', 'Matched to the text’s wording.')}),
        ('says', "David goes up the Mount of Olives weeping, with his head covered and barefoot.", ['2 Samuel 15:30'], {}),
        ('says', "The title of Psalm 3 ties it to David fleeing from his son Absalom.", ['Psalm 3:1'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "Tamar pleads with Amnon, saying such a thing should not be done in Israel.", ['2 Samuel 13:12'], {}),
      ('says', 'The woman of Tekoa tells David that God devises ways that the banished one may not be cast out from Him.', ['2 Samuel 14:14'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ('says', "David sends the ark back to Jerusalem, saying that if he finds favor in the LORD’s eyes, the LORD will bring him back.", ['2 Samuel 15:25'], {}),
    ],
    'deeper': [
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "2 Samuel 13 says David was very angry, but it does not record that he punished Amnon.", ['2 Samuel 13:21-22'], {}),
        ('says', "Ittai the Gittite, a foreigner, vows to stay with David in life or death.", ['2 Samuel 15:19', '2 Samuel 15:21'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Mishnah gives the love of Amnon for Tamar as its example of a love that “depended on a something,” which ceases when that thing ceases.", ['2 Samuel 13:15'], trad('Jewish', 'Mishnah Avot 5:16', SEF('Mishnah_Avot.5.16'), 'All love that depends on a something, [when the] thing ceases, [the] love ceases … What is an example of love that depended on a something? Such was the love of Amnon for Tamar')),
      ('trad', "The Catechism teaches that David’s “submission to the will of God, his praise, and his repentance, will be a model for the prayer of the people.”", ['2 Samuel 15:25-26'], trad('Catholic', 'Catechism of the Catholic Church §2579', CCC('91'), 'His submission to the will of God, his praise, and his repentance, will be a model for the prayer of the people')),
      ('trad', "The Orthodox Church in America’s catechetical text says the psalms which lament the innocent suffering of the righteous “are sung as the plea of the Lord Himself.”", ['Psalm 3:1-4'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Psalms”', OCA_P, 'The psalms which lament the innocent suffering of the righteous are sung as the plea of the Lord Himself')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', 'Nathan had said the sword would never depart from David’s house; in 2 Samuel 13 Absalom has his brother Amnon killed.', ["2 Samuel 12:10", "2 Samuel 13:28-29", "2 Samuel 13:32"], {'v': ('PARTIAL', 'The death is stated in 13:32, which was not cited; added.')}),
      ('says', "Psalm 3 says, “Many are saying of me, ‘God will not deliver him,’” and then, “Salvation belongs to the LORD.”", ['Psalm 3:2', 'Psalm 3:8'], {}),
      ('says', 'David crosses the Kidron Valley as he flees; John says Jesus went out with his disciples across the Kidron Valley to a garden.', ['2 Samuel 15:23', 'John 18:1'], {'v': ('PARTIAL', '“On the night he was arrested” is not in John 18:1.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Tamar is left desolate while David is angry but silent (2 Samuel 13:20-21). What does this story ask of people who hold responsibility when harm is done?", ['2 Samuel 13:20-21'], {}),
      ('q', "For a group: David says, “Let Him do to me whatever seems good to Him” (2 Samuel 15:26). When is that kind of surrender hardest?", ['2 Samuel 15:25-26'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-6
{ 'id': 'e3-6', 'ref': '2 Samuel 16–18', 'scope': ['2 Samuel 16-18', 'Psalm 41', 'Psalm 55'], 'levels': {
  'observe': {
    'items': [
      ('says', "Shimei, from Saul’s family, curses David and throws stones at him as he flees.", ['2 Samuel 16:5-6'], {}),
      ('says', 'When Abishai offers to cut off Shimei’s head, David says, “Leave him alone and let him curse me, for the LORD has told him so.”', ['2 Samuel 16:9-11'], {'v': ('PARTIAL', 'Matched to the text’s wording.')}),
      ('says', 'In those days Ahithophel’s advice was like the consultation of the word of God.', ['2 Samuel 16:23'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ('says', 'Hushai says Ahithophel’s advice is not sound this time, and Absalom and the men of Israel say Hushai’s advice is better.', ['2 Samuel 17:7', '2 Samuel 17:14'], {'v': ('PARTIAL', 'Matched to the text’s wording.')}),
      ('says', "When his advice is not followed, Ahithophel goes home and hangs himself.", ['2 Samuel 17:23'], {}),
      ('says', "Absalom’s head catches in the branches of a great oak, and Joab thrusts three spears into his heart.", ['2 Samuel 18:9', '2 Samuel 18:14'], {}),
      ('says', "David weeps, “O my son Absalom! … If only I had died instead of you.”", ['2 Samuel 18:33'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'The narrator says the LORD had purposed to thwart the good counsel of Ahithophel in order to bring disaster on Absalom.', ['2 Samuel 17:14'], {'v': ('PARTIAL', '“Decreed” was not the text’s word (BSB “purposed,” WEB “ordained”).')}),
        ('says', "David orders his commanders to deal gently with the young man Absalom for his sake.", ['2 Samuel 18:5'], {}),
        ('says', 'In Psalm 55 the psalmist says it is not an enemy who insults him but a companion and close friend.', ['Psalm 55:12-13'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "David had prayed, “O LORD, please turn the counsel of Ahithophel into foolishness.”", ['2 Samuel 15:31'], {}),
      ('says', "Ten young men who carry Joab’s armor surround Absalom, strike him, and kill him.", ['2 Samuel 18:15'], {}),
      ('says', "Psalm 41 says, “Even my close friend whom I trusted, the one who shared my bread, has lifted up his heel against me.”", ['Psalm 41:9'], {}),
    ],
    'deeper': [
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "2 Samuel 18:9 says Absalom’s head caught in the oak; it does not say his hair caught.", ['2 Samuel 18:9'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Mishnah teaches that “Absalom was excessively proud of his hair, and therefore he was hanged by his hair,” as an example of measure-for-measure punishment.", ['2 Samuel 14:26', '2 Samuel 18:9'], trad('Jewish', 'Mishnah Sotah 1:8', SEF('Mishnah_Sotah.1.8'), 'Absalom was excessively proud of his hair, and therefore he was hanged by his hair')),
      ('trad', "The Mishnah teaches that David, who learned only two things from Ahithophel, still called him his master, his guide, and his beloved friend, citing Psalm 55.", ['Psalm 55:13'], trad('Jewish', 'Mishnah Avot 6:3', SEF('Mishnah_Avot.6.3'), 'for so we find with David, king of Israel, who learned from Ahitophel no more than two things, yet called him his master, his guide and his beloved friend')),
      ('trad', "The Catechism teaches that David “is par excellence the king ‘after God’s own heart,’ the shepherd who prays for his people and prays in their name.”", ['2 Samuel 15:31', '2 Samuel 18:33'], trad('Catholic', 'Catechism of the Catholic Church §2579', CCC('91'), 'David is par excellence the king "after God\'s own heart," the shepherd who prays for his people and prays in their name')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', 'In John, Jesus quotes Psalm 41, “The one who shares My bread has lifted up his heel against Me,” as Scripture being fulfilled.', ['John 13:18', 'Psalm 41:9'], {'v': ('PARTIAL', '“His betrayer” is not in the cited verse.')}),
      ('says', "Ahithophel hangs himself after his counsel fails; Matthew says Judas went away and hanged himself.", ['2 Samuel 17:23', 'Matthew 27:5'], {}),
      ('says', "David grieves for Absalom; Jesus weeps over Jerusalem.", ['2 Samuel 18:33', 'Luke 19:41'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "David lets Shimei’s curses stand (2 Samuel 16:11-12). When is it wise not to answer an insult?", ['2 Samuel 16:11-12'], {}),
      ('q', "For a group: David grieves the son who rebelled against him (2 Samuel 18:33). What does this show about love that outlasts betrayal?", ['2 Samuel 18:33'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-7
{ 'id': 'e3-7', 'ref': 'Davidic Psalms', 'scope': ['Psalm 26-27', 'Psalm 37', 'Psalm 39-40', 'Psalm 58', 'Psalm 61-62', 'Psalm 64', 'Psalm 70-71', 'Psalm 86'], 'levels': {
  'observe': {
    'items': [
      ('says', "Psalm 27 opens, “The LORD is my light and my salvation—whom shall I fear?”", ['Psalm 27:1'], {}),
      ('says', "Psalm 27 asks for one thing: to dwell in the house of the LORD all the days of my life.", ['Psalm 27:4'], {}),
      ('says', "Psalm 37 says, “Do not fret over those who do evil,” and, “Delight yourself in the LORD, and He will give you the desires of your heart.”", ['Psalm 37:1', 'Psalm 37:4'], {}),
      ('says', "Psalm 37 says the meek will inherit the land.", ['Psalm 37:11'], {}),
      ('says', "Psalm 39 asks the LORD to show the psalmist his end and the measure of his days.", ['Psalm 39:4'], {}),
      ('says', "Psalm 40 says, “I waited patiently for the LORD; He inclined to me and heard my cry,” and that He lifted the psalmist out of the pit.", ['Psalm 40:1-2'], {}),
      ('says', 'Psalm 62 says, “In God alone my soul finds rest; my salvation comes from Him.”', ['Psalm 62:1'], {'v': ('PARTIAL', 'Quote order matched to BSB.')}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "Psalm 70 closely matches the last verses of Psalm 40.", ['Psalm 70:1-5', 'Psalm 40:13-17'], {}),
        ('says', 'Psalm 71 asks God not to discard the psalmist in old age or forsake him when his strength fails.', ['Psalm 71:9'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
        ('says', "Psalm 86 says all the nations God has made will come and bow down before Him.", ['Psalm 86:9'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "Psalm 40 says God did not desire sacrifice and offering, and the psalmist says, “I delight to do Your will, O my God.”", ['Psalm 40:6', 'Psalm 40:8'], {}),
      ('says', 'Psalm 58 asks God to shatter the teeth in the mouths of the wicked.', ['Psalm 58:6'], {'v': ('PARTIAL', 'Matched to BSB wording (WEB “break”).')}),
      ('says', "Psalm 26 asks the LORD to vindicate the psalmist because he has walked with integrity.", ['Psalm 26:1'], {}),
    ],
    'deeper': [
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "Psalm 71 carries no title naming its author.", ['Psalm 71:1'], {}),
        ('says', "Psalm 39 ends with the plea, “Turn Your gaze away from me, that I may again be cheered before I depart and am no more.”", ['Psalm 39:13'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud records the teaching that “David wrote the book of Psalms by means of ten elders,” assembling a collection that included compositions of others along with his own.", ['Psalm 72:20'], trad('Jewish', 'Babylonian Talmud, Bava Batra 14b', SEF('Bava_Batra.14b'), 'David wrote the book of Psalms by means of ten elders of previous generations, assembling a collection that included compositions of others along with his own')),
      ('trad', "The Orthodox Church in America’s catechetical text says the Psalms are traditionally called the “psalms of David,” although many of them come from other authors of much later times.", ['Psalm 72:20'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Psalms”', OCA_P, 'They are traditionally called the “psalms of David,” although many of them most certainly come from other authors of much later times')),
      ('trad', "The Catechism teaches that “in the Psalms David, inspired by the Holy Spirit, is the first prophet of Jewish and Christian prayer.”", ['Psalm 27:1-4'], trad('Catholic', 'Catechism of the Catholic Church §2579', CCC('91'), 'In the Psalms David, inspired by the Holy Spirit, is the first prophet of Jewish and Christian prayer')),
      ('trad', "The Westminster Confession lists “singing of psalms with grace in the heart” among the parts of the ordinary religious worship of God.", ['Psalm 40:3'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 21.5', WCF, 'singing of psalms with grace in the heart; as also, the due administration and worthy receiving of the sacraments instituted by Christ, are all parts of the ordinary religious worship of God')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', "Jesus says, “Blessed are the meek, for they will inherit the earth”; Psalm 37 says the meek will inherit the land.", ['Matthew 5:5', 'Psalm 37:11'], {}),
      ('says', "Hebrews quotes Psalm 40, “Sacrifice and offering You did not desire,” and applies it to Christ.", ['Hebrews 10:5-7', 'Psalm 40:6-8'], {}),
      ('says', 'Psalm 72 ends, “Thus conclude the prayers of David son of Jesse.”', ['Psalm 72:20'], {'v': ('PARTIAL', 'Quote matched to BSB.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Psalm 37:7 says, “Be still before the LORD and wait patiently for Him.” What makes waiting hard for you?", ['Psalm 37:7'], {}),
      ('q', "For a group: Psalm 58 prays bluntly against the wicked (Psalm 58:6). What do psalms like this teach about bringing anger to God?", ['Psalm 58:6-11'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-8
{ 'id': 'e3-8', 'ref': '2 Samuel 19–24; 1 Chronicles 21–29', 'scope': ['2 Samuel 19-24', '1 Chronicles 21-29', 'Psalm 18', 'Psalm 22', 'Psalm 30', 'Psalm 110'], 'levels': {
  'observe': {
    'items': [
      ('says', "Sheba son of Bichri blows the ram’s horn and calls Israel away from David.", ['2 Samuel 20:1-2'], {}),
      ('says', "2 Samuel 22 records David’s song on the day the LORD delivered him from all his enemies and from Saul: “The LORD is my rock, my fortress, and my deliverer.”", ['2 Samuel 22:1-2'], {}),
      ('says', 'David orders Joab to register the troops of Israel, and after they are numbered his conscience is stricken.', ['2 Samuel 24:2', '2 Samuel 24:10'], {'v': ('PARTIAL', 'Matched to the cited verses.')}),
      ('says', 'David buys the threshing floor of Araunah, refusing to offer burnt offerings that cost him nothing, and builds an altar there.', ["2 Samuel 24:18", "2 Samuel 24:24-25"], {'v': ('PARTIAL', 'Araunah is named in 24:18, which was not cited; added.')}),
      ('says', "God tells David he may not build a house for His Name because he is a man of war who has shed blood.", ['1 Chronicles 28:3'], {}),
      ('says', "David gives Solomon the plans for the temple and gathers gold, silver, and other materials for it.", ['1 Chronicles 28:11', '1 Chronicles 29:2'], {}),
      ('says', "David dies at a good old age, and Solomon his son reigns in his place.", ['1 Chronicles 29:28'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "2 Samuel 22 and Psalm 18 are nearly the same song.", ['2 Samuel 22:2-3', 'Psalm 18:2'], {}),
        ('says', 'In David’s last words, the one who rules the people with justice, in the fear of God, is like the light of the morning.', ['2 Samuel 23:1', '2 Samuel 23:3-4'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
        ('says', "David prays that everything comes from the LORD and that they have given Him only what comes from His hand.", ['1 Chronicles 29:14'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "Psalm 22 begins, “My God, my God, why have You forsaken me?”", ['Psalm 22:1'], {}),
      ('says', "Psalm 110 begins, “The LORD said to my Lord: ‘Sit at My right hand until I make Your enemies a footstool for Your feet.’”", ['Psalm 110:1'], {}),
      ('says', "Psalm 110 says, “You are a priest forever in the order of Melchizedek.”", ['Psalm 110:4'], {}),
    ],
    'deeper': [
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', "The two accounts of the census name different instigators: 2 Samuel 24 says the LORD’s anger burned against Israel and He stirred up David; 1 Chronicles 21 says Satan rose up against Israel and incited David.", ['2 Samuel 24:1', '1 Chronicles 21:1'], {}),
        ('says', 'The two accounts give different figures: 2 Samuel 24 gives 800,000 for Israel and 500,000 for Judah, while 1 Chronicles 21 gives 1,100,000 for all Israel and 470,000 for Judah (BSB reads Judah as included in the total; WEB lists it separately).', ['2 Samuel 24:9', '1 Chronicles 21:5'], {'v': ('PARTIAL', 'The witnesses differ on whether 1 Chronicles includes Judah in the total; both readings shown.')}),
        ('says', "1 Chronicles calls the threshing-floor owner Ornan and gives the price as 600 shekels of gold; 2 Samuel calls him Araunah and gives fifty shekels of silver.", ['1 Chronicles 21:25', '2 Samuel 24:24'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Mishnah records that when the first fruits reached the Temple Court, the Levites sang Psalm 30: “I will extol You, O Lord, for You have raised me up.”", ['Psalm 30:1'], trad('Jewish', 'Mishnah Bikkurim 3:4', SEF('Mishnah_Bikkurim.3.4'), 'When he got to the Temple Court, the Levites would sing the song: “I will extol You, O Lord, for You have raised me up, and You have not let my enemies rejoice over me” (Psalms 30:2)')),
      ('trad', "The Catechism teaches that the Temple of Jerusalem, “the house of prayer that David wanted to build, will be the work of his son, Solomon.”", ['1 Chronicles 28:2-6'], trad('Catholic', 'Catechism of the Catholic Church §2580', CCC('91'), 'The Temple of Jerusalem, the house of prayer that David wanted to build, will be the work of his son, Solomon')),
      ('trad', "The Orthodox Church in America’s catechetical text says some psalms carry prophetic utterances about the messianic age, and gives as an example that Christ quotes Psalm 8.", ['Psalm 110:1', 'Psalm 22:1'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Psalms”', OCA_P, 'Still others carry prophetic utterances about events yet to come, particularly those of the messianic age. Thus, for example, we find Christ quoting Psalm 8')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom', 'sacred-space'],
    'items': [
      ('says', "Jesus asks how David can call the Christ “Lord” in Psalm 110 if the Christ is David’s son.", ['Mark 12:35-37', 'Psalm 110:1'], {}),
      ('says', "Jesus cries from the cross the opening words of Psalm 22.", ['Mark 15:34', 'Psalm 22:1'], {}),
      ('says', "2 Chronicles says Solomon built the temple on Mount Moriah, at the threshing floor of Ornan that David had prepared.", ['2 Chronicles 3:1'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "David will not offer the LORD what costs him nothing (2 Samuel 24:24). What does costly giving look like in your life?", ['2 Samuel 24:24'], {}),
      ('q', "For a group: David says, “Everything comes from You” (1 Chronicles 29:14). How might that change the way people think about what they own?", ['1 Chronicles 29:14'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-9
{ 'id': 'e3-9', 'ref': '1 Kings 1–11; 2 Chronicles 1–9', 'scope': ['1 Kings 1-11', '2 Chronicles 1-9', 'Psalm 72'], 'levels': {
  'observe': {
    'items': [
      ('says', "Zadok the priest anoints Solomon king at David’s command.", ['1 Kings 1:32-34', '1 Kings 1:39'], {}),
      ('says', 'At Gibeon the LORD appears to Solomon in a dream, and God says, “Ask, and I will give it to you!”', ['1 Kings 3:5'], {'v': ('PARTIAL', 'Quote matched to BSB.')}),
      ('says', "Solomon asks for an understanding heart to judge God’s people and to discern between good and evil.", ['1 Kings 3:9'], {}),
      ('says', 'When Solomon orders the living child cut in two, the woman whose son is alive pleads for his life, and Solomon rules that she is his mother.', ['1 Kings 3:24-27'], {'v': ('PARTIAL', 'The two women’s claims are in 3:16-22, which was not cited; narrowed to the cited verses.')}),
      ('says', "Solomon builds the house of the LORD, beginning in the fourth year of his reign, 480 years after the Israelites came out of Egypt.", ['1 Kings 6:1'], {}),
      ('says', "When the priests leave the Holy Place, a cloud fills the house of the LORD.", ['1 Kings 8:10-11'], {}),
      ('says', "Solomon has 700 wives and 300 concubines, and in his old age his wives turn his heart after other gods.", ['1 Kings 11:3-4'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "In his dedication prayer Solomon says the heavens, even the highest heavens, cannot contain God, much less this temple.", ['1 Kings 8:27'], {}),
        ('says', "Solomon asks God to hear the foreigner who comes from a distant land and prays toward the temple.", ['1 Kings 8:41-43'], {}),
        ('says', "The queen of Sheba comes to test Solomon with hard questions.", ['1 Kings 10:1'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "1 Kings says Solomon spoke 3,000 proverbs and his songs numbered 1,005.", ['1 Kings 4:32'], {}),
      ('says', "The LORD tells Solomon He will tear the kingdom away from him and give it to his servant, but not in his lifetime, for the sake of David.", ['1 Kings 11:11-12'], {}),
      ('says', 'Psalm 72, titled “Of Solomon,” asks God to endow the king with His justice so that he will judge the afflicted with justice.', ['Psalm 72:1-2', 'Psalm 72:4'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
    ],
    'deeper': [
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "2 Chronicles 1–9 does not mention Solomon’s foreign wives turning his heart or the LORD’s anger at Solomon.", ['2 Chronicles 1-9'], {}),
        ('says', "1 Kings says Solomon took seven years to build the LORD’s house and thirteen years to build his own palace.", ['1 Kings 6:38', '1 Kings 7:1'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Catechism teaches that Solomon’s prayer at the dedication of the Temple “relies on God’s promise and covenant, on the active presence of his name among his People, recalling his mighty deeds at the Exodus.”", ['1 Kings 8:22-30', '1 Kings 8:51'], trad('Catholic', 'Catechism of the Catholic Church §2580', CCC('91'), 'the prayer at the dedication of the Temple relies on God\'s promise and covenant, on the active presence of his name among his People, recalling his mighty deeds at the Exodus')),
      ('trad', "The Talmud derives from Solomon’s dedication prayer, which speaks of “the song and the prayer,” that one does not begin prayer with one’s own requests, but first with praise.", ['1 Kings 8:28'], trad('Jewish', 'Babylonian Talmud, Berakhot 31a', SEF('Berakhot.31a'), 'I might have thought that one should request his own needs first, and afterwards recite prayers of thanksgiving and praise; it has already been articulated by Solomon that this is not so')),
      ('trad', "The Mishnah teaches that a king “shall not add many wives for himself” (Deuteronomy 17:17), “but only eighteen,” recording Rabbi Yehuda’s view that he may add more provided they do not turn his heart away.", ['1 Kings 11:3-4', 'Deuteronomy 17:17'], trad('Jewish', 'Mishnah Sanhedrin 2:4', SEF('Mishnah_Sanhedrin.2.4'), 'The king “shall not add many wives for himself” (Deuteronomy 17:17), but only eighteen. Rabbi Yehuda says: He may add many wives for himself, provided that they are not like those who turn his heart away from reverence for God')),
      ('trad', "The Orthodox Church in America’s catechetical text says Solomon, “favored by God with great wisdom, enlarged his father’s kingdom and built the great temple for God on Mount Zion.”", ['1 Kings 3:12', '1 Kings 6:1'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “History”', OCA_H, 'David’s son, Solomon, favored by God with great wisdom, enlarged his father’s kingdom and built the great temple for God on Mount Zion')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['sacred-space', 'kingdom'],
    'items': [
      ('says', "Jesus says the queen of the South came to hear Solomon’s wisdom, and “now One greater than Solomon is here.”", ['Matthew 12:42', '1 Kings 10:1'], {}),
      ('says', 'Jesus says that not even Solomon in all his glory was adorned like the lilies of the field.', ['Matthew 6:28-29'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ('says', "The glory of the LORD fills the temple as it had filled the tabernacle in Exodus.", ['1 Kings 8:11', 'Exodus 40:34-35'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Solomon asks for an understanding heart rather than long life or riches (1 Kings 3:9-11). What would you ask for, and why?", ['1 Kings 3:9-11'], {}),
      ('q', "For a group: Solomon begins with great wisdom and ends with a divided heart (1 Kings 11:4). How can a strong start drift over time?", ['1 Kings 11:4'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-10
{ 'id': 'e3-10', 'ref': 'Proverbs 1–31', 'scope': ['Proverbs 1-31'], 'levels': {
  'observe': {
    'items': [
      ('says', "Proverbs opens as “the proverbs of Solomon son of David, king of Israel,” written for gaining wisdom and discipline.", ['Proverbs 1:1-2'], {}),
      ('says', "Proverbs says, “The fear of the LORD is the beginning of knowledge, but fools despise wisdom and discipline.”", ['Proverbs 1:7'], {}),
      ('says', "Proverbs says, “Trust in the LORD with all your heart, and lean not on your own understanding.”", ['Proverbs 3:5'], {}),
      ('says', "Wisdom calls out at the city gates and in the streets.", ['Proverbs 1:20-21', 'Proverbs 8:1-3'], {}),
      ('says', "Proverbs says, “Train up a child in the way he should go, and when he is old he will not depart from it.”", ['Proverbs 22:6'], {}),
      ('says', 'Proverbs 31 asks, “A wife of noble character, who can find?” and describes her work and her strength.', ["Proverbs 31:10", "Proverbs 31:13", "Proverbs 31:17"], {'v': ('PARTIAL', 'Her work is described in 31:13, which was not cited; added.')}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "Proverbs 26 says both “Do not answer a fool according to his folly” and “Answer a fool according to his folly.”", ['Proverbs 26:4-5'], {}),
        ('says', "Proverbs 25 says these additional proverbs of Solomon were copied by the men of Hezekiah king of Judah.", ['Proverbs 25:1'], {}),
        ('says', "Proverbs 30 is credited to Agur son of Jakeh, and Proverbs 31 to King Lemuel, from what his mother taught him.", ['Proverbs 30:1', 'Proverbs 31:1'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'In Proverbs 8 Wisdom speaks of her beginning “before His works of old” and says she was established “before the earth began.”', ['Proverbs 8:22-23'], {'v': ('PARTIAL', '“Brought forth” is not in the cited verses (it is the wording of 8:24); the verb in 8:22 is discussed in the translation note.')}),
      ('says', "Proverbs says, “Many plans are in a man’s heart, but the purpose of the LORD will prevail.”", ['Proverbs 19:21'], {}),
      ('says', "Proverbs says a gentle answer turns away wrath, but a harsh word stirs up anger.", ['Proverbs 15:1'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Proverbs 1:7 KJV, ASV, YLT, and BSB say the fear of the LORD is “the beginning” of knowledge; the NLT says it is “the foundation” of true knowledge. Strong’s defines reshiyth as “the first, in place, time, order or rank (specifically, a firstfruit).”", ['Proverbs 1:7'], tn('Proverbs 1:7', 'Strong’s H7225 (reshiyth): “the first, in place, time, order or rank (specifically, a firstfruit)”', r'beginning', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', "In Proverbs 8:22 KJV, ASV, and YLT say the LORD “possessed” Wisdom, while BSB says “created” and the NLT “formed.” Strong’s defines qanah as “to erect, i.e. create; by extension, to procure, especially by purchase … by implication to own,” a range that covers these renderings.", ['Proverbs 8:22'], tn('Proverbs 8:22', 'Strong’s H7069 (qanah): “to erect, i.e. create; by extension, to procure, especially by purchase … by implication to own”', r'possessed|created', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', "In Proverbs 31:10 KJV reads “a virtuous woman,” ASV “a worthy woman,” YLT “a woman of worth,” and BSB “a wife of noble character”; the NLT reads “a virtuous and capable wife.” Strong’s defines chayil as “probably a force, whether of men, means or other resources; an army, wealth, virtue, valor, strength.”", ['Proverbs 31:10'], tn('Proverbs 31:10', 'Strong’s H2428 (chayil): “probably a force, whether of men, means or other resources; an army, wealth, virtue, valor, strength”', r'virtuous|worth|noble', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud records the teaching that “Hezekiah and his colleagues wrote” Isaiah, Proverbs, Song of Songs, and Ecclesiastes.", ['Proverbs 25:1'], trad('Jewish', 'Babylonian Talmud, Bava Batra 15a', SEF('Bava_Batra.15a'), 'Hezekiah and his colleagues wrote the following, and a mnemonic to remember which books they wrote is yod , mem , shin , kuf : Isaiah [ Yeshaya ], Proverbs [ Mishlei ], Song of Songs [ Shir HaShirim ], and Ecclesiastes [ Kohelet ]')),
      ('trad', "The Catechism quotes Proverbs, “Many are the plans in the mind of a man, but it is the purpose of the LORD that will be established,” in its teaching on divine providence.", ['Proverbs 19:21'], trad('Catholic', 'Catechism of the Catholic Church §303', CCC('19'), 'As the book of Proverbs states: "Many are the plans in the mind of a man, but it is the purpose of the LORD that will be established."')),
      ('trad', "The Catechism defines prudence as the virtue that disposes practical reason to discern our true good, quoting Proverbs: “the prudent man looks where he is going.”", ['Proverbs 14:15'], trad('Catholic', 'Catechism of the Catholic Church §1806', CCC('65'), 'Prudence is the virtue that disposes practical reason to discern our true good in every circumstance and to choose the right means of achieving it; "the prudent man looks where he is going."')),
      ('trad', "The Orthodox Church in America’s catechetical text says Proverbs is read in its entirety at weekday Vespers during Great Lent, and that selections are read at feasts “since for Christians the Wisdom of God is personified and embodied in Christ.”", ['Proverbs 8:22-31'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Wisdom”', OCA_W, 'They are read in their entirety at the weekday Vesper services of the Church during Great Lent. Selections from the Proverbs are also read at the vigils of a number of feasts of the Church since for Christians the Wisdom of God is personified and embodied in Christ')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['wisdom'],
    'items': [
      ('says', "Paul says Christ became for us wisdom from God.", ['1 Corinthians 1:30'], {}),
      ('says', "Proverbs says the LORD disciplines those He loves, and Hebrews quotes it.", ['Proverbs 3:11-12', 'Hebrews 12:5-6'], {}),
      ('says', 'James and 1 Peter both say, “God opposes the proud, but gives grace to the humble”; Proverbs 3:34 says He mocks the mockers but gives grace to the humble.', ['James 4:6', '1 Peter 5:5', 'Proverbs 3:34'], {'v': ('PARTIAL', 'The New Testament wording differs from Proverbs 3:34 in BSB and WEB; both shown rather than calling it a quotation.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Proverbs 26:4-5 gives two opposite pieces of advice side by side. What does that suggest about how wisdom works?", ['Proverbs 26:4-5'], {}),
      ('q', "For a group: “A gentle answer turns away wrath” (Proverbs 15:1). Share a time a gentle answer changed a conversation.", ['Proverbs 15:1'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-11
{ 'id': 'e3-11', 'ref': 'Song of Solomon 1–8', 'scope': ['Song of Songs 1-8'], 'levels': {
  'observe': {
    'items': [
      ('says', "The book opens, “This is Solomon’s Song of Songs.”", ['Song of Songs 1:1'], {}),
      ('says', "The woman says, “I am dark, yet lovely, O daughters of Jerusalem.”", ['Song of Songs 1:5'], {}),
      ('says', "The woman says, “My beloved is mine and I am his.”", ['Song of Songs 2:16'], {}),
      ('says', "The daughters of Jerusalem are charged not to arouse or awaken love until the time is right.", ['Song of Songs 2:7', 'Song of Songs 3:5', 'Song of Songs 8:4'], {}),
      ('says', "The woman seeks the one she loves through the city at night.", ['Song of Songs 3:1-2'], {}),
      ('says', 'The book says love is as strong as death, and mighty waters cannot quench it.', ['Song of Songs 8:6-7'], {'v': ('PARTIAL', 'Matched to BSB (WEB “many waters”).')}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "The man calls the woman “my sister, my bride” and a garden locked up.", ['Song of Songs 4:12'], {}),
        ('says', "In chapter 5 the woman opens the door to her beloved, but he has turned and gone.", ['Song of Songs 5:6'], {}),
        ('says', 'The daughters of Zion are called to gaze at King Solomon, wearing the crown with which his mother crowned him on the day of his wedding.', ["Song of Songs 3:11"], {'v': ('PARTIAL', '“Wedding procession” is not in the text.')}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "The woman speaks of her beloved as a gazelle or a young stag.", ['Song of Songs 2:9'], {}),
      ('says', 'The daughters of Jerusalem ask the woman, “How is your beloved better than others?”', ['Song of Songs 5:9'], {'v': ('PARTIAL', '“The voices alternate” went beyond the single cited verse.')}),
      ('says', 'The woman says, “I belong to my beloved, and his desire is for me.”', ['Song of Songs 7:10'], {'v': ('PARTIAL', 'Quote matched to BSB.')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Song of Songs 8:6 ASV, YLT, and BSB compare jealousy to “Sheol,” and KJV to “the grave”; the NLT reads “as enduring as the grave.” Strong’s defines she’owl as “Hades or the world of the dead (as if a subterranean retreat).”", ['Song of Songs 8:6'], tn('Song of Songs 8:6', 'Strong’s H7585 (she’owl): “Hades or the world of the dead (as if a subterranean retreat)”', r'Sheol', witnesses=['ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'Apart from the last word of 8:6, which ASV renders “a very flame of Jehovah,” YLT “a flame of Jah,” and BSB “the fiercest blaze of all,” the Song never names God.', ['Song of Songs 1-8'], {'v': ('PARTIAL', 'WEB also reads the divine name in 8:6, so the claim is narrowed to “apart from 8:6”; “some readers” removed.')}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Mishnah records Rabbi Akiva’s statement that “all the writings are holy but the Song of Songs is the holy of holies.”", ['Song of Songs 1:1'], trad('Jewish', 'Mishnah Yadayim 3:5', SEF('Mishnah_Yadayim.3.5'), 'Rabbi Akiba said: Far be it! No man in Israel disputed that the Song of Songs … for all the writings are holy but the Song of Songs is the holy of holies')),
      ('trad', "The Catechism teaches that “Tradition has always seen in the Song of Solomon a unique expression of human love, a pure reflection of God’s love.”", ['Song of Songs 8:6-7'], trad('Catholic', 'Catechism of the Catholic Church §1611', CCC('51'), 'Tradition has always seen in the Song of Solomon a unique expression of human love, a pure reflection of God\'s love - a love "strong as death" that "many waters cannot quench."')),
      ('trad', "The Orthodox Church in America’s catechetical text says that in Orthodox tradition the Song is interpreted as “a mystical love story between man’s soul and God,” in line with the biblical tradition of viewing God and His People as conjugal love.", ['Song of Songs 2:16'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Wisdom”', OCA_W, 'In Orthodox Church Tradition it is interpreted as a mystical love story between man’s soul and God. … in line with the biblical tradition of viewing the interrelationship of God and His People as that of conjugal love')),
      ('trad', "The Thirty-Nine Articles list “Cantica, or Songs of Solomon” among the canonical books of the Old Testament.", ['Song of Songs 1:1'], trad('Anglican', 'Thirty-Nine Articles, Article VI', ART39, 'The Proverbs Ecclesiastes or Preacher Cantica, or Songs of Solomon')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants'],
    'items': [
      ('says', "Genesis says a man leaves his father and mother and is united to his wife, and they become one flesh.", ['Genesis 2:24'], {}),
      ('says', "Paul quotes Genesis 2:24 and says he is speaking about Christ and the church.", ['Ephesians 5:31-32'], {}),
      ('says', 'In Revelation 19 the marriage of the Lamb has come, and His bride has made herself ready.', ['Revelation 19:7'], {'v': ('PARTIAL', 'The voice is in 19:6, which was not cited.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "The Song repeats, “Do not arouse or awaken love until the time is right” (Song of Songs 2:7). What does patience in love look like?", ['Song of Songs 2:7'], {}),
      ('q', "For a group: Readers have taken the Song both as love poetry and as a picture of God and His people. What is gained by holding both readings in view?", ['Song of Songs 8:6-7'], {'qnote': 'Question premise refers to the reading traditions documented in this block (CCC §1611, OCA “Wisdom”, Mishnah Yadayim 3:5); no claim about the text itself.'}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e3-12
{ 'id': 'e3-12', 'ref': 'Ecclesiastes 1–12', 'scope': ['Ecclesiastes 1-12'], 'levels': {
  'observe': {
    'items': [
      ('says', "The book presents itself as the words of the Teacher, son of David, king in Jerusalem.", ['Ecclesiastes 1:1'], {}),
      ('says', "The Teacher says, “Futility of futilities! Everything is futile!”", ['Ecclesiastes 1:2'], {}),
      ('says', "The Teacher asks what a man gains from all his labor under the sun.", ['Ecclesiastes 1:3'], {}),
      ('says', "The Teacher says there is nothing new under the sun.", ['Ecclesiastes 1:9'], {}),
      ('says', "The Teacher says there is a season for everything: a time to be born and a time to die.", ['Ecclesiastes 3:1-2'], {}),
      ('says', "The book closes: Fear God and keep His commandments, because this is the whole duty of man.", ['Ecclesiastes 12:13'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "The Teacher tries pleasure, great works, and wealth, and finds it all futile, a chasing after the wind.", ['Ecclesiastes 2:1', 'Ecclesiastes 2:4', 'Ecclesiastes 2:8', 'Ecclesiastes 2:11'], {}),
        ('says', "Several times the Teacher says there is nothing better than to eat, drink, and find enjoyment in one’s work.", ['Ecclesiastes 2:24', 'Ecclesiastes 3:13', 'Ecclesiastes 8:15'], {}),
        ('says', "The Teacher says two are better than one, and a cord of three strands is not quickly broken.", ['Ecclesiastes 4:9', 'Ecclesiastes 4:12'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "The Teacher says the same fate comes to the wise and the fool.", ['Ecclesiastes 2:14'], {}),
      ('says', "The Teacher says God has made everything beautiful in its time and set eternity in the hearts of men, yet they cannot fathom the work God has done.", ['Ecclesiastes 3:11'], {}),
      ('says', "The Teacher says, “Remember your Creator in the days of your youth.”", ['Ecclesiastes 12:1'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Ecclesiastes 1:2 KJV, ASV, and YLT read “Vanity of vanities”; BSB reads “Futility of futilities” and the NLT “Everything is meaningless.” Strong’s defines hebel as “emptiness or vanity; figuratively, something transitory and unsatisfactory.”", ['Ecclesiastes 1:2'], tn('Ecclesiastes 1:2', 'Strong’s H1892 (hebel): “emptiness or vanity; figuratively, something transitory and unsatisfactory”', r'vanit', witnesses=['KJV', 'ASV', 'YLT'])),
        ('tn', "In Ecclesiastes 3:11 KJV says God has set “the world” in their heart, ASV and BSB “eternity,” and YLT “that knowledge”; the NLT also reads “eternity.” Strong’s defines olam as “properly, concealed, i.e. the vanishing point; generally, time out of mind (past or future), i.e. (practically) eternity.”", ['Ecclesiastes 3:11'], tn('Ecclesiastes 3:11', 'Strong’s H5769 (olam): “properly, concealed, i.e. the vanishing point; generally, time out of mind (past or future), i.e. (practically) eternity”', r'world|eternity', kind='range', witnesses=['KJV', 'ASV', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "The book never names Solomon; it calls its speaker the Teacher (KJV, WEB “the Preacher”), son of David, king in Jerusalem.", ['Ecclesiastes 1-12'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud records that the Sages sought to suppress Ecclesiastes because its statements seem to contradict each other, and did not, “because its beginning consists of matters of Torah and its end consists of matters of Torah.”", ['Ecclesiastes 1:3', 'Ecclesiastes 12:13'], trad('Jewish', 'Babylonian Talmud, Shabbat 30b', SEF('Shabbat.30b'), 'The Sages sought to suppress the book of Ecclesiastes and declare it apocryphal because its statements contradict each other and it is liable to confuse its readers. And why did they not suppress it? Because its beginning consists of matters of Torah and its end consists of matters of Torah')),
      ('trad', "The Mishnah records disagreement among the rabbis about Kohelet (Ecclesiastes), and Rabbi Akiva’s remark that “if they had a dispute, they had a dispute only about Kohelet.”", ['Ecclesiastes 1:1'], trad('Jewish', 'Mishnah Yadayim 3:5', SEF('Mishnah_Yadayim.3.5'), 'Rabbi Judah says: the Song of Songs defiles the hands, but there is a dispute about Kohelet. … If they had a dispute, they had a dispute only about Kohelet')),
      ('trad', "The Orthodox Church in America’s catechetical text calls Ecclesiastes “a book of common-sense meditations on the vanity of life in this world and the wisdom of fearing God and keeping His commandments,” traditionally ascribed to Solomon, and notes that scholars date it later.", ['Ecclesiastes 1:2', 'Ecclesiastes 12:13'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Wisdom”', OCA_W, 'Ecclesiastes is a book of common-sense meditations on the vanity of life in this world and the wisdom of fearing God and keeping His commandments … It is traditionally ascribed to Solomon, the Preacher. Scholars place the book in the third century before Christ')),
      ('trad', "The Westminster Confession lists Ecclesiastes among the books of the Old Testament that are “given by inspiration of God to be the rule of faith and life.”", ['Ecclesiastes 12:13'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 1.2', WCF, 'Proverbs … Ecclesiastes … All which are given by inspiration of God to be the rule of faith and life')),
      ('trad', "The United Methodist Articles of Religion list “Ecclesiastes or the Preacher” among the canonical books.", ['Ecclesiastes 1:1'], trad('Methodist', 'United Methodist Articles of Religion, Article V', UMC, 'The Psalms, The Proverbs, Ecclesiastes or the Preacher, Cantica or Songs of Solomon', **UMC_NOTE)),
    ],
    'deeper': []},
  'connect': {
    'threads': ['wisdom'],
    'items': [
      ('says', "Paul says creation was subjected to futility, in hope that it will be set free from its bondage to decay.", ['Romans 8:20-21'], {}),
      ('says', "Jesus tells of a rich man who stores up goods for many years, and God says, “You fool! This very night your life will be required of you.”", ['Luke 12:19-20'], {}),
      ('says', 'Proverbs calls the fear of the LORD the beginning of knowledge, and Ecclesiastes concludes, “Fear God and keep His commandments.”', ['Proverbs 1:7', 'Ecclesiastes 12:13'], {'v': ('PARTIAL', '“Central” was a characterization; restated as two plain statements.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "The Teacher says there is a time for everything (Ecclesiastes 3:1-8). Which “season” are you in right now?", ['Ecclesiastes 3:1-8'], {}),
      ('q', "For a group: Ecclesiastes questions whether work and wealth satisfy (Ecclesiastes 2:11), yet commends enjoying one’s work (2:24). How do those fit together?", ['Ecclesiastes 2:11', 'Ecclesiastes 2:24'], {}),
    ],
    'deeper': []},
}},
]

# ---------------------------------------------------------------- verification records (log only; not shown on the page)
CUT = [
  ('e3-10', 'Proverbs 1 names Solomon as the author of its proverbs, but Proverbs 30 and 31 name Agur and Lemuel, and Proverbs 25 says Hezekiah’s men copied some proverbs. [drafted as “silent”]', 'Mislabeled: this is what the text says, not a silence, and it duplicated the two “Patterns to notice” lines on Proverbs 25:1 and 30:1/31:1. Cut rather than relabeled.'),
]
ABSENCE = [
  ('e3-1.understand.d1.1', '1 Samuel 28 never uses the word “witch”', ['1 Samuel 28'], r'\bwitch', []),
  ('e3-4.understand.d1.1', '1 Chronicles 20 does not mention Bathsheba or Uriah', ['1 Chronicles 20'], r'Bathsheba|Uriah', []),
  ('e3-4.understand.d1.2', 'In 2 Samuel 11 no speech verb has Bathsheba (or “the woman”/“she”) as speaker except 11:5', ['2 Samuel 11'], r'\b(Bathsheba|the woman|she)\b[^.]{0,40}\b(said|saying|replied|answered|spoke)\b', ['2 Samuel 11:5']),
  ('e3-5.understand.d1.1', '2 Samuel 13 does not record David punishing or rebuking Amnon', ['2 Samuel 13'], r'punish|rebuk|banish', []),
  ('e3-6.understand.d1.1', '2 Samuel 18 never mentions Absalom’s hair', ['2 Samuel 18'], r'\bhair', []),
  ('e3-7.understand.d1.1', 'Psalm 71:1 carries no title or author name', ['Psalm 71:1'], r'David|Psalm of|choirmaster|Chief Musician|\bOf\b', []),
  ('e3-9.understand.d1.1', '2 Chronicles 1–9 does not mention Solomon’s wives turning his heart or the LORD’s anger at Solomon (allowed hits: 6:36 is Solomon’s prayer about God being angry with a sinning people; 7:19 and 7:22 are God’s warning about serving other gods)', ['2 Chronicles 1-9'], r'\bwives\b|concubine|other gods|turned (away )?his heart|angry', ['2 Chronicles 6:36', '2 Chronicles 7:19', '2 Chronicles 7:22']),
  ('e3-11.understand.d2.1', 'The Song never says “God,” “LORD,” or “Yahweh” except in 8:6', ['Song of Songs 1-8'], r'\bGod\b|\bLORD\b|Yahweh', ['Song of Songs 8:6']),
  ('e3-12.understand.d2.1', 'Ecclesiastes never names Solomon', ['Ecclesiastes 1-12'], r'Solomon', []),
]
TN_REVIEW = [
  ('Psalm 2:12', 'nashaq bar — “Kiss the Son” / NLT “Submit to God’s royal son”', 'kept', 'All four literal witnesses keep “Kiss”; YLT “the Chosen One” shows the range of bar.'),
  ('2 Samuel 7:11', 'bayith — “house” / NLT adds “a dynasty of kings”', 'kept', 'Range note: the same word is used for David’s house (dynasty) and God’s house (temple) in 7:11-13.'),
  ('Psalm 23:4', 'tsalmaveth — “shadow of death” / NLT “darkest valley”', 'kept', 'KJV, ASV, BSB “shadow of death,” YLT “death-shade.”'),
  ('Psalm 51:10', 'kun — “right spirit” (KJV/ASV) vs “steadfast spirit” (YLT/BSB)', 'dropped', 'The literal witnesses themselves split; no clear NLT-specific difference to report.'),
  ('1 Kings 3:9', 'shama — “understanding” vs YLT “hearkening” heart', 'dropped', 'Criterion (b) fails: only YLT has the “hearing” rendering.'),
  ('1 Samuel 28:7', 'ob — “familiar spirit” / “medium”', 'dropped', 'Handled as a “silent” claim (the text never says “witch”); no translation note needed.'),
  ('Proverbs 1:7', 'reshiyth — “beginning” / NLT “foundation”', 'kept', 'All four literal witnesses say “beginning.”'),
  ('Proverbs 8:22', 'qanah — “possessed” / “created” / NLT “formed”', 'kept', 'Range note only; no claim about which rendering is right.'),
  ('Proverbs 31:10', 'chayil — “virtuous” / “worthy” / “of worth” / “noble character”', 'kept', 'Range note; Strong’s gloss shows the word’s wide range.'),
  ('Song of Songs 8:6', 'she’owl — “Sheol” / NLT “the grave”', 'kept', 'ASV, YLT, BSB “Sheol.” Required a library fix: the interlinear tables label the book “Song of Solomon.”'),
  ('Ecclesiastes 1:2', 'hebel — “vanity” / “futility” / NLT “meaningless”', 'kept', 'KJV, ASV, YLT “vanity.”'),
  ('Ecclesiastes 3:11', 'olam — “world” / “eternity”', 'kept', 'Range note; KJV “world,” ASV/BSB “eternity.”'),
  ('Psalm 22:16', '“pierced” (debated Hebrew reading)', 'dropped', 'Depends on a textual question the open lexicon cannot settle; held back under the standard (section 5).'),
  ('(all other flags)', 'heart, soul, spirit, glory, holy, fear, olam, Sheol, anointed; archaic “meat,” “let,” “prevent,” “tempt”', 'dropped', 'Not reviewed verse by verse against the NLT: common words most translations share, or passages the Go Deeper text does not discuss.'),
]
COVERAGE_NOTE = ('Every Era 3 block has a Jewish statement (Mishnah or Talmud via Sefaria). Catholic (CCC) statements appear in every block except e3-12 (Ecclesiastes), where no Catechism paragraph addressing the book was found. '
  'Eastern Orthodox (OCA catechetical text) statements appear in every block except e3-4 and e3-6, which that text does not discuss. '
  'Protestant coverage: Lutheran (Apology XII), Methodist (Art. XII) and Reformed (WCF 15.6) in e3-4; Reformed (WCF 21.5) in e3-7; Anglican (Article VI) in e3-11; Reformed (WCF 1.2) and Methodist (Art. V) in e3-12. '
  'Blocks e3-1, e3-2, e3-3, e3-5, e3-6, e3-8, e3-9 and e3-10 have no Protestant statement because no confession text found speaks directly to these narratives, and none was paraphrased. '
  'Methodist excerpts were matched against a WebFetch copy of umc.org (curl returns HTTP 403).')
