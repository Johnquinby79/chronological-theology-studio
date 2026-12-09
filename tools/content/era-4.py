# Era 4 (Divided Kingdom & the Prophets) Go Deeper content. Verification log: docs/verification/era-4-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
ERA_ID = 'era-4'; ERA_TITLE = 'Era 4 (Divided Kingdom & the Prophets)'; WITNESS_NOTE = OT_WITNESSES
OCA_H = OCA + 'old-testament/history'; OCA_P = OCA + 'old-testament/prophets'
UMC = 'https://www.umc.org/en/content/articles-of-religion'
UMC_NOTE = {'snote': 'Fetched with WebFetch on 2026-12-09; direct curl requests to umc.org return HTTP 403, so the excerpt was matched against that fetched copy.'}
SMALCALD_II1 = BOC + 'smalcald-articles/ii/first-and-chief-article/'
BLOCKS = [
# ---------------------------------------------------------------- e4-1
{ 'id': 'e4-1', 'ref': '1 Kings 12–22; 2 Chronicles 10–20; Obadiah', 'scope': ['1 Kings 12-22', '2 Chronicles 10-20', 'Obadiah 1', 'Psalm 82', 'Psalm 83'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Rehoboam rejects the advice of the elders and answers the people harshly, and Israel answers, “What portion do we have in David?”', ["1 Kings 12:13-16"], {'v': ('PARTIAL', '“Northern tribes” is not the text’s wording (it says “all Israel”); quoted the people’s reply instead.')}),
      ('says', 'Jeroboam makes two golden calves, sets one in Bethel and one in Dan, and tells the people these are their gods who brought them up out of Egypt.', ["1 Kings 12:26", "1 Kings 12:28-29"], {'v': ('PARTIAL', 'Jeroboam is named in 12:26, which was not cited (12:28 says “the king”); added 12:26.')}),
      ('says', "Ahab son of Omri does more evil in the sight of the LORD than all who were before him; he marries Jezebel and serves Baal.", ["1 Kings 16:30-31"], {}),
      ('says', 'Elijah tells Ahab that there will be neither dew nor rain in these years except at his word.', ["1 Kings 17:1"], {'v': ('PARTIAL', '“Coming years” narrowed to the text’s “these years.”')}),
      ('says', 'Ravens bring Elijah bread and meat by a brook, and later a widow’s flour and oil do not run out.', ["1 Kings 17:5-6", "1 Kings 17:10", "1 Kings 17:14-16"], {'v': ('PARTIAL', 'The widow is named in 17:10, which was not cited; added 17:10.')}),
      ('says', 'On Mount Carmel Elijah prays, the fire of the LORD falls and consumes the sacrifice, and the people fall facedown and cry, “The LORD, He is God!”', ["1 Kings 18:19-20", "1 Kings 18:36-39"], {'v': ('PARTIAL', 'That it was Elijah’s sacrifice and prayer is in 18:36-37, which was not cited; added and reworded.')}),
      ('says', "At Horeb the LORD is not in the wind, the earthquake, or the fire; after the fire comes “a still, small voice.”", ["1 Kings 19:8", "1 Kings 19:11-12"], {}),
      ('says', 'Jezebel writes letters that lead to Naboth being stoned, and Ahab then takes possession of his vineyard.', ["1 Kings 21:1-2", "1 Kings 21:8-10", "1 Kings 21:13-16"], {'v': ('PARTIAL', 'Jezebel’s letters (21:8-10) were not cited; added and reworded to follow the text.')}),
      ('says', "Jehoshaphat sends officials and Levites to teach in the cities of Judah, taking the Book of the Law of the LORD with them.", ["2 Chronicles 17:7-9"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "King after king of Israel is said to walk in the way of Jeroboam and in the sin he caused Israel to commit.", ["1 Kings 15:34", "1 Kings 16:19", "1 Kings 16:26"], {}),
        ('says', 'The other prophets speak favorably to the king with one accord; Micaiah says he will speak only what the LORD tells him, and declares that he saw all Israel scattered like sheep without a shepherd.', ["1 Kings 22:13-17"], {'v': ('PARTIAL', 'Micaiah first echoes the others (22:15), so “alone foretells disaster” overstated; “mountains” is WEB only (BSB “hills”).')}),
        ('says', "Obadiah announces judgment on Edom for standing aloof on the day foreigners entered the gates and cast lots for Jerusalem.", ["Obadiah 1:1", "Obadiah 1:10-11"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'The LORD tells Rehoboam and Judah not to fight against their brothers the Israelites, because this is His doing.', ["1 Kings 12:23-24"], {'v': ('PARTIAL', 'Quoted wording was not in BSB (“this is My doing”); paraphrased and added 12:23 (the addressees).')}),
      ('says', "Elijah asks the people how long they will waver between two opinions: if the LORD is God, follow Him; but if Baal, follow him.", ["1 Kings 18:21"], {}),
      ('says', "The LORD tells Elijah that He has reserved seven thousand in Israel whose knees have not bowed to Baal.", ["1 Kings 19:18"], {}),
      ('says', "Facing a vast army, Jehoshaphat prays, “We do not know what to do, but our eyes are upon You.”", ["2 Chronicles 20:2", "2 Chronicles 20:12"], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In 1 Kings 19:12 KJV, ASV, BSB, and WEB read “a still small voice” and YLT “a voice still small”; the NLT reads “the sound of a gentle whisper.” Strong’s defines the Hebrew demamah as “quiet” (KJV renderings: “calm, silence, still”).", ["1 Kings 19:12"], tn("1 Kings 19:12", "Strong’s H1827 (demamah): “quiet”; KJV renderings “calm, silence, still”", r"\bstill\b", witnesses=["KJV", "ASV", "YLT", "BSB"])),
        ('tn', "In 1 Kings 18:21 BSB and the NLT have Elijah ask how long the people will “waver,” the NLT adding “hobbling”; KJV reads “halt,” ASV “go ye limping,” and YLT “leaping.” Strong’s defines the Hebrew pasach as “to hop … by implication, to hesitate; also (literally) to limp, to dance.”", ["1 Kings 18:21"], tn("1 Kings 18:21", "Strong’s H6452 (pasach): “to hop, i.e. (figuratively) skip over (or spare); by implication, to hesitate; also (literally) to limp, to dance”", r"halt|limping|leaping", kind="range", witnesses=["KJV", "ASV", "YLT"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "The book of Obadiah names its author only as Obadiah; it gives no father, home town, or king’s reign by which to date it.", ["Obadiah 1"], {}),
        ('says', "1 Kings also has an Obadiah, the official over Ahab’s household who hid a hundred prophets of the LORD in caves.", ["1 Kings 18:3-4"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Catechism calls Elijah the “father” of the prophets and says his name, “The Lord is my God,” foretells the people’s cry in response to his prayer on Mount Carmel.", ["1 Kings 18:39"], trad("Catholic", "Catechism of the Catholic Church §2582", CCC("91"), "Elijah is the \"father\" of the prophets … Elijah's name, \"The Lord is my God,\" foretells the people's cry in response to his prayer on Mount Carmel")),
      ('trad', "The Catechism teaches that Elijah “learned mercy during his retreat at the Wadi Cherith” and that he teaches the widow of Zarephath to believe in the Word of God.", ["1 Kings 17:3-16"], trad("Catholic", "Catechism of the Catholic Church §2583", CCC("91"), "After Elijah had learned mercy during his retreat at the Wadi Cherith, he teaches the widow of Zarephath to believe in the Word of God")),
      ('trad', "The Orthodox Church in America’s catechetical text says that after Solomon died two rival states emerged, Israel and Judah, in a time of “great decadence and evil” that “was the time of Elijah and many of the great prophets of God.”", ["1 Kings 12:19-20"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “History”", OCA_H, "No sooner had Solomon died, than the kingdom collapsed. Two rival states emerged, Israel and Judah … This was a time of great decadence and evil … It was the time of Elijah and many of the great prophets of God")),
      ('trad', "In the Mishnah’s order for public fast days, one of the blessings concludes, “He Who answered Elijah on Mount Carmel … He will answer you.”", ["1 Kings 18:36-38"], trad("Jewish", "Mishnah Taanit 2:4", SEF("Mishnah_Taanit.2.4"), "He Who answered Elijah on Mount Carmel (see I Kings, chapter 18), He will answer you and hear the sound of your cry on this day")),
      ('trad', "The Mishnah names Jeroboam son of Nebat and Ahab, kings of Israel, among three kings who have no share in the World-to-Come.", ["1 Kings 12:28-30", "1 Kings 16:30"], trad("Jewish", "Mishnah Sanhedrin 10:2", SEF("Mishnah_Sanhedrin.10.2"), "Three prominent kings … have no share in the World-to-Come. The three kings are: Jeroboam, son of Nebat, and Ahab, both of whom were kings of Israel")),
      ('trad', "The Talmud records a tradition, in the name of Rabbi Meir, that Obadiah was an Edomite convert and so prophesied about Edom.", ["Obadiah 1:1"], trad("Jewish", "Babylonian Talmud, Sanhedrin 39b", SEF("Sanhedrin.39b"), "said in the name of Rabbi Meir: Obadiah was an Edomite convert. Consequently, he prophesied with regard to Edom")),
      ('trad', "The Mishnah records that Psalm 82, “God stands in the divine assembly,” was the psalm the Levites recited in the Temple on the third day of the week.", ["Psalm 82:1"], trad("Jewish", "Mishnah Tamid 7:4", SEF("Mishnah_Tamid.7.4"), "On the third day they would recite the psalm beginning: “A psalm of Asaph. God stands in the divine assembly; among the judges He delivers judgment” (Psalms, chapter 82)")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['prophets'],
    'items': [
      ('says', 'Jesus recalls that in Elijah’s day there were many widows in Israel, yet Elijah was sent to a widow in Zarephath of Sidon.', ["Luke 4:25-26"], {'v': ('PARTIAL', 'Nazareth is named in Luke 4:16, which was not cited; removed.')}),
      ('says', 'James says Elijah was a man just like us; he prayed that it would not rain, and it did not rain on the land for three and a half years.', ["James 5:17"], {'v': ('PARTIAL', 'Matched the figure to BSB wording (WEB “three years and six months”).')}),
      ('says', "Paul points to the seven thousand who had not bowed the knee to Baal and says that at the present time there is a remnant chosen by grace.", ["Romans 11:2-5"], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Elijah asks, “How long will you waver between two opinions?” (1 Kings 18:21). Where are you tempted to keep two loyalties?", ["1 Kings 18:21"], {}),
      ('q', "For a group: Rehoboam follows the young men who grew up with him rather than the elders (1 Kings 12:8). What makes good counsel hard to hear?", ["1 Kings 12:8"], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e4-2
{ 'id': 'e4-2', 'ref': '2 Kings 1–14; 2 Chronicles 21–25; Jonah', 'scope': ['2 Kings 1-14', '2 Chronicles 21-25', 'Jonah 1-4', 'Psalm 42-45', 'Psalm 49', 'Psalm 84-85', 'Psalm 87'], 'levels': {
  'observe': {
    'items': [
      ('says', "Elisha asks Elijah for a double portion of his spirit.", ["2 Kings 2:9"], {}),
      ('says', "A chariot of fire with horses of fire separates the two men, and Elijah goes up to heaven in a whirlwind while Elisha watches.", ["2 Kings 2:11-12"], {}),
      ('says', "The oil of a prophet’s widow keeps flowing until every jar she has gathered is full.", ["2 Kings 4:1-6"], {}),
      ('says', "Naaman, commander of the army of the king of Aram, dips himself seven times in the Jordan as Elisha said, and his flesh is restored.", ["2 Kings 5:1", "2 Kings 5:14"], {}),
      ('says', 'Jehu is anointed king over Israel and told to strike down the house of Ahab; Jezebel is thrown down from a window.', ["2 Kings 9:6-7", "2 Kings 9:30", "2 Kings 9:32-33"], {'v': ('PARTIAL', 'The window is in 9:30 and 9:32, which were not cited; added.')}),
      ('says', "The boy Joash is hidden in the house of the LORD for six years and is made king at seven years old.", ["2 Kings 11:2-3", "2 Kings 11:12", "2 Kings 11:21"], {}),
      ('says', "The LORD tells Jonah to go to Nineveh, but Jonah runs away toward Tarshish.", ["Jonah 1:1-3"], {}),
      ('says', "The LORD appoints a great fish to swallow Jonah, and he is in its belly three days and three nights.", ["Jonah 1:17"], {}),
      ('says', "When God sees that the people of Nineveh have turned from their evil ways, He relents from the disaster He had threatened.", ["Jonah 3:10"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "Elisha’s works echo Elijah’s: each strikes the Jordan with Elijah’s cloak and the water divides, and each gives a mother back her son alive.", ["2 Kings 2:8", "2 Kings 2:14", "1 Kings 17:22-23", "2 Kings 4:34-36"], {}),
        ('says', "A psalm of the sons of Korah begins, “As the deer pants for streams of water, so my soul longs after You, O God.”", ["Psalm 42:1"], {}),
        ('says', "Jonah prays from the belly of the fish and ends, “Salvation is from the LORD!”", ["Jonah 2:1", "Jonah 2:9"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "Jonah tells the LORD he fled because he knew that He is a gracious and compassionate God, slow to anger, who relents from sending disaster.", ["Jonah 4:2"], {}),
      ('says', 'The book ends with the LORD asking whether He should not care about Nineveh, with more than 120,000 people who cannot tell their right hand from their left, and many cattle as well.', ["Jonah 4:11"], {'v': ('PARTIAL', '“Animals” matched to the text’s “cattle.”')}),
      ('says', 'When Elisha prays, the LORD opens his servant’s eyes and he sees horses and chariots of fire all around Elisha.', ["2 Kings 6:17"], {'v': ('PARTIAL', '“Mountain” is WEB only (BSB “hills”); removed.')}),
      ('says', "Chronicles says Joash did what was right all the days of Jehoiada the priest; after Jehoiada died, Jehoiada’s son Zechariah was stoned at the king’s command.", ["2 Chronicles 24:2", "2 Chronicles 24:17", "2 Chronicles 24:20-21"], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Jonah 2:2 ASV, YLT, BSB, and WEB say Jonah cried “out of the belly of Sheol,” and KJV “out of the belly of hell”; the NLT reads “from the land of the dead.” Strong’s defines she’owl as “Hades or the world of the dead (as if a subterranean retreat).”", ["Jonah 2:2"], tn("Jonah 2:2", "Strong’s H7585 (she’owl): “Hades or the world of the dead (as if a subterranean retreat)”", r"Sheol|\bhell\b", witnesses=["KJV", "ASV", "YLT", "BSB"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "The book of Jonah never calls the creature a whale; it is “a great fish.”", ["Jonah 1-4"], {}),
        ('silent', "The book ends with the LORD’s question; no answer from Jonah is recorded.", ["Jonah 4:10-11"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud records that the book of Jonah, “which mentions the repentance of the people of Nineveh,” is read as the haftara at the afternoon service of Yom Kippur.", ["Jonah 3:10"], trad("Jewish", "Babylonian Talmud, Megillah 31a", SEF("Megillah.31a"), "And they read as the haftara the book of Jonah, which mentions the repentance of the people of Nineveh")),
      ('trad', "On public fast days, the Mishnah has the eldest member of the community remind the people that the verse does not say God saw Nineveh’s sackcloth and fasting, but “their deeds, that they had turned from their evil way.”", ["Jonah 3:10"], trad("Jewish", "Mishnah Taanit 2:1", SEF("Mishnah_Taanit.2.1"), "Our brothers, it is not stated with regard to the people of Nineveh: And God saw their sackcloth and their fasting. Rather, the verse says: “And God saw their deeds, that they had turned from their evil way” (Jonah 3:10)")),
      ('trad', "The Orthodox Church in America’s catechetical text calls Jonah “most likely a prophetic allegory intended to foretell the Lord’s salvation of the gentiles,” probably written after the exile, and notes that it is read in its entirety at the vigil of Great Saturday.", ["Jonah 4:11"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "The book of Jonah is most likely a prophetic allegory intended to foretell the Lord’s salvation of the gentiles in the time of His final messianic presence in the world. It was probably written in post-exilic times. It is read in its entirety in the Church at the Easter vigil of Great Saturday")),
      ('trad', "The Catechism teaches that Jesus speaks of his own Resurrection as the “sign of Jonah.”", ["Jonah 1:17", "Matthew 12:39-40"], trad("Catholic", "Catechism of the Catholic Church §994", CCC("2H"), "announcing thereby his own Resurrection, though it was to be of another order. He speaks of this unique event as the \"sign of Jonah,\"")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['prophets'],
    'items': [
      ('says', "Jesus says no sign will be given except the sign of the prophet Jonah: as Jonah was three days and three nights in the belly of the great fish, so the Son of Man will be three days and three nights in the heart of the earth.", ["Matthew 12:39-40"], {}),
      ('says', "Jesus says the men of Nineveh repented at the preaching of Jonah, and now one greater than Jonah is here.", ["Matthew 12:41"], {}),
      ('says', "Jesus recalls that there were many lepers in Israel in Elisha’s time, yet none was cleansed except Naaman the Syrian.", ["Luke 4:27"], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Jonah is angry that God spares Nineveh (Jonah 4:1-2). Whom do you find it hard to want God to forgive?", ["Jonah 4:1-2"], {}),
      ('q', "For a group: Naaman almost refuses a simple instruction (2 Kings 5:11-14). Why can simple acts of trust feel harder than great ones?", ["2 Kings 5:11-14"], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e4-3
{ 'id': 'e4-3', 'ref': '2 Kings 15–17; 2 Chronicles 26–28; Isaiah 1–27; Amos; Micah; Hosea', 'scope': ['2 Kings 15-17', '2 Chronicles 26-28', 'Isaiah 1-27', 'Amos 1-9', 'Micah 1-7', 'Hosea 1-14', 'Psalm 73', 'Psalm 75', 'Psalm 77-78', 'Psalm 80-81', 'Psalm 88'], 'levels': {
  'observe': {
    'items': [
      ('says', "In the year King Uzziah died, Isaiah sees the Lord seated on a high throne, and seraphim call to one another, “Holy, holy, holy is the LORD of Hosts.”", ["Isaiah 6:1-3"], {}),
      ('says', 'A seraph touches Isaiah’s mouth with a coal from the altar; when the Lord asks, “Whom shall I send?” Isaiah answers, “Here am I. Send me!”', ["Isaiah 6:6-8"], {'v': ('PARTIAL', '“Burning” is not the text’s word (BSB “glowing”).')}),
      ('says', "Isaiah tells Ahaz that the virgin will conceive and bear a son and will call him Immanuel.", ["Isaiah 7:10-14"], {}),
      ('says', 'The LORD tells Hosea to take a wife of prostitution (BSB “a prostitute as your wife”), and Hosea marries Gomer.', ["Hosea 1:2-3"], {'v': ('PARTIAL', '“Promiscuous” is not in either witness; matched to the text’s wording.')}),
      ('says', 'Amos, one of the sheepherders of Tekoa, calls for justice to roll on like a river and righteousness like an ever-flowing stream.', ["Amos 1:1", "Amos 5:24"], {'v': ('PARTIAL', 'Matched “sheepherders” to BSB.')}),
      ('says', "Micah says the LORD requires this: to act justly, to love mercy, and to walk humbly with your God.", ["Micah 6:8"], {}),
      ('says', 'Uzziah becomes powerful and unfaithful, enters the temple of the LORD to burn incense, and leprosy breaks out on his forehead.', ["2 Chronicles 26:16", "2 Chronicles 26:19"], {'v': ('PARTIAL', 'Narrowed to the text’s wording (“arrogance,” “leprosy broke out on his forehead”).')}),
      ('says', "In the ninth year of Hoshea the king of Assyria captures Samaria and carries Israel away to Assyria.", ["2 Kings 17:6"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "Isaiah and Micah share nearly the same words: they will beat their swords into plowshares, and nation will no longer take up the sword against nation.", ["Isaiah 2:4", "Micah 4:3"], {}),
        ('says', "2 Kings says all this happened because the Israelites sinned against the LORD their God, who brought them out of Egypt, and worshiped other gods.", ["2 Kings 17:7"], {}),
        ('says', "Psalm 80 repeats a refrain asking God to restore us and make His face shine upon us, that we may be saved.", ["Psalm 80:3", "Psalm 80:7", "Psalm 80:19"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Through Hosea the LORD says, “I desire mercy, not sacrifice,” and the knowledge of God rather than burnt offerings.', ["Hosea 6:6"], {'v': ('PARTIAL', 'BSB in fact reads “mercy” here; the parenthesis was wrong and was removed.')}),
      ('says', "Isaiah says that though your sins are like scarlet, they will be as white as snow.", ["Isaiah 1:18"], {}),
      ('says', "Isaiah announces a child born to us, a son given, who will be called Wonderful Counselor, Mighty God, Everlasting Father, Prince of Peace.", ["Isaiah 9:6"], {}),
      ('says', "Isaiah says a shoot will spring up from the stump of Jesse, and the Spirit of the LORD will rest on him.", ["Isaiah 11:1-2"], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Isaiah 6:10 KJV, ASV, and WEB read “Make the heart of this people fat,” and YLT “Declare fat the heart”; BSB reads “calloused” and the NLT “Harden the hearts.” Strong’s defines the Hebrew verb shaman as “to shine, i.e. (by analogy) be (causatively, make) oily or gross.”", ["Isaiah 6:10"], tn("Isaiah 6:10", "Strong’s H8080 (shaman): “to shine, i.e. (by analogy) be (causatively, make) oily or gross”", r"\bfat\b", witnesses=["KJV", "ASV", "YLT"])),
        ('tn', "In Hosea 2:16 KJV and ASV keep the Hebrew words: “thou shalt call me Ishi; and shalt call me no more Baali”; YLT, BSB, and the NLT translate them, “my husband” and “my master” (YLT “my lord”). Strong’s defines Baali as “a symbolical name for Jehovah,” and the related word ba’al as “a master; hence, a husband.”", ["Hosea 2:16"], tn("Hosea 2:16", "Strong’s H1180 (Baali): “a symbolical name for Jehovah”; H1167 (ba’al): “a master; hence, a husband”", r"Ishi|Baali", kind="range", witnesses=["KJV", "ASV"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "The phrase “ten lost tribes” does not appear in 2 Kings 17; the chapter says Israel was carried away to Assyria and settled in Halah, by the Habor, and in the cities of the Medes.", ["2 Kings 17"], {}),
        ('says', "Amos says he was not a prophet or a prophet’s son but a herdsman and a tender of sycamore figs, and the LORD took him from following the flock.", ["Amos 7:14-15"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud says Micah “established the 613 mitzvot upon three” in Micah 6:8, and Amos upon one: “Seek Me and live.”", ["Micah 6:8", "Amos 5:4"], trad("Jewish", "Babylonian Talmud, Makkot 24a", SEF("Makkot.24a"), "Micah came and established the 613 mitzvot upon three … Amos came and established the 613 mitzvot upon one, as it is stated: “So says the Lord to the house of Israel: Seek Me and live” (Amos 5:4)")),
      ('trad', "The Mishnah records that Psalm 81, “Sing for joy to God, our strength,” was the Levites’ psalm in the Temple on the fifth day of the week.", ["Psalm 81:1"], trad("Jewish", "Mishnah Tamid 7:4", SEF("Mishnah_Tamid.7.4"), "On the fifth day they would recite the psalm beginning: “For the leader; upon the Gittith, a psalm of Asaph. Sing for joy to God, our strength")),
      ('trad', "The Orthodox Church in America’s catechetical text calls Amos “the great proclaimer of the justice of God against the injustices of His People,” and says Hosea tells of the unwavering love of God that will triumph over His People’s unfaithfulness.", ["Amos 5:24", "Hosea 2:19-20"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "Amos is the great proclaimer of the justice of God against the injustices of His People. Hosea tells of the unwavering love of God which will ultimately triumph over the adulterous harlotry of His People")),
      ('trad', "The same text says Isaiah’s vision in chapter six is included in the eucharistic prayers of the Orthodox Church, and that chapters six to twelve, concerning the coming of the Messiah-King, are of central importance.", ["Isaiah 6:3", "Isaiah 9:6-7"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "The famous vision of the prophet in chapter six is included in the eucharistic prayers of the Orthodox Church. Of central importance in Isaiah are the prophecies in the first part of the book, especially chapters six to twelve, concerning the coming of the Messiah-King")),
      ('trad', "The Catechism teaches that the characteristics of the awaited Messiah begin to appear in the “Book of Emmanuel,” especially in the first two verses of Isaiah 11.", ["Isaiah 11:1-2"], trad("Catholic", "Catechism of the Catholic Church §712", CCC("22"), "The characteristics of the awaited Messiah begin to appear in the \"Book of Emmanuel\" … especially in the first two verses of Isaiah 11")),
      ('trad', "The Catechism teaches that the prophets, seeing God’s covenant with Israel “in the image of exclusive and faithful married love,” prepared a deeper understanding of the unity and indissolubility of marriage.", ["Hosea 2:19-20"], trad("Catholic", "Catechism of the Catholic Church §1611", CCC("51"), "Seeing God's covenant with Israel in the image of exclusive and faithful married love, the prophets prepared the Chosen People's conscience for a deepened understanding of the unity and indissolubility of marriage")),
      ('trad', "The Westminster Confession teaches that God, “as a righteous Judge, for former sins,” blinds and hardens wicked and ungodly men.", ["Isaiah 6:9-10"], trad("Reformed / Presbyterian", "Westminster Confession of Faith 5.6", WCF, "As for those wicked and ungodly men whom God, as a righteous Judge, for former sins, doth blind and harden")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['prophets', 'messiah'],
    'items': [
      ('says', 'Jesus says, “Go and learn what this means: ‘I desire mercy, not sacrifice.’”', ["Matthew 9:13", "Hosea 6:6"], {'v': ('PARTIAL', 'The critics are named in Matthew 9:11, which was not cited; removed.')}),
      ('says', 'Matthew says the child’s stay in Egypt until the death of Herod fulfilled the words, “Out of Egypt I called My Son.”', ["Matthew 2:14-15", "Hosea 11:1"], {'v': ('PARTIAL', 'The verse speaks of the stay in Egypt, not the return; added 2:14.')}),
      ('says', "John quotes Isaiah 6:10 and says Isaiah said this because he saw Jesus’ glory and spoke about Him.", ["John 12:40-41"], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Isaiah answers, “Here am I. Send me!” (Isaiah 6:8). What would it take for you to say that?", ["Isaiah 6:8"], {}),
      ('q', "For a group: Amos calls for justice to roll on like a river (Amos 5:24). Where does your community most need that?", ["Amos 5:24"], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e4-4
{ 'id': 'e4-4', 'ref': '2 Kings 18–21; 2 Chronicles 29–33; Isaiah 28–66; Nahum', 'scope': ['2 Kings 18-21', '2 Chronicles 29-33', 'Isaiah 28-66', 'Nahum 1-3', 'Psalm 46', 'Psalm 48', 'Psalm 50', 'Psalm 76'], 'levels': {
  'observe': {
    'items': [
      ('says', "Hezekiah trusts in the LORD, the God of Israel, so that there was no one like him among all the kings of Judah.", ["2 Kings 18:5"], {}),
      ('says', 'Hezekiah demolishes the bronze snake Moses had made, because the Israelites had been burning incense to it.', ["2 Kings 18:4"], {'v': ('PARTIAL', 'Matched the verb to the text (“demolished”).')}),
      ('says', 'Sennacherib king of Assyria attacks the fortified cities of Judah, and his officials challenge Hezekiah’s trust in the LORD.', ["2 Kings 18:13", "2 Kings 18:17", "2 Kings 18:19-22"], {'v': ('PARTIAL', '“Mocks” was a characterization; narrowed, and added 18:19-21 (the speech).')}),
      ('says', "Hezekiah spreads Sennacherib’s letter out before the LORD in His house and prays.", ["2 Kings 19:14-15"], {}),
      ('says', "That night the angel of the LORD strikes down 185,000 in the camp of the Assyrians.", ["2 Kings 19:35"], {}),
      ('says', "When Hezekiah is mortally ill and prays, the LORD says He will add fifteen years to his life.", ["2 Kings 20:1-2", "2 Kings 20:5-6"], {}),
      ('says', 'Manasseh rebuilds the high places, sacrifices his own son in the fire (WEB “made his son to pass through the fire”), and does great evil in the sight of the LORD.', ["2 Kings 21:2-3", "2 Kings 21:6"], {'v': ('PARTIAL', 'Gave both witnesses’ wording.')}),
      ('says', "Chronicles says Manasseh was taken to Babylon in bronze shackles, humbled himself and prayed, and the LORD brought him back to Jerusalem.", ["2 Chronicles 33:11-13"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "Isaiah 40 opens, “Comfort, comfort My people,” and speaks of a voice calling to prepare the way of the LORD in the wilderness.", ["Isaiah 40:1", "Isaiah 40:3"], {}),
        ('says', "Isaiah names Cyrus, calling him the LORD’s shepherd and His anointed.", ["Isaiah 44:28", "Isaiah 45:1"], {}),
        ('says', "Nahum announces the downfall of Nineveh.", ["Nahum 1:1", "Nahum 3:7"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Isaiah describes the LORD’s Servant as despised and rejected by men, pierced for our transgressions and crushed for our iniquities.', ["Isaiah 52:13", "Isaiah 53:3", "Isaiah 53:5"], {'v': ('PARTIAL', '“Servant” appears in 52:13, which was not cited; added.')}),
      ('says', "Isaiah says those who wait upon the LORD will renew their strength and mount up with wings like eagles.", ["Isaiah 40:31"], {}),
      ('says', "The LORD says through Isaiah that His thoughts are not our thoughts, nor His ways our ways.", ["Isaiah 55:8"], {}),
      ('says', 'The LORD tells His Servant, “I will also make You a light for the nations.”', ["Isaiah 49:6"], {'v': ('PARTIAL', 'The purpose clause differs between witnesses (WEB “that you may be my salvation”); narrowed to the shared words.')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Isaiah 53:5 KJV and ASV read “wounded for our transgressions”; YLT, BSB, and the NLT read “pierced.” Strong’s defines the Hebrew root chalal as “properly, to bore, i.e. (by implication) to wound.”", ["Isaiah 53:5"], tn("Isaiah 53:5", "Strong’s H2490 (chalal): “properly, to bore, i.e. (by implication) to wound, to dissolve”", r"wounded|pierced", kind="range", witnesses=["KJV", "ASV", "YLT", "BSB"])),
        ('tn', "In Isaiah 53:3 KJV, ASV, and BSB call the servant “acquainted with grief,” YLT “acquainted with sickness,” and WEB “acquainted with disease”; the NLT reads “deepest grief.” Strong’s defines the Hebrew choli as “malady, anxiety, calamity” (KJV renderings: “disease, grief, (is) sick(-ness)”).", ["Isaiah 53:3"], tn("Isaiah 53:3", "Strong’s H2483 (choli): “malady, anxiety, calamity”; KJV renderings “disease, grief, (is) sick(-ness)”", r"grief|sickness", kind="range", witnesses=["KJV", "ASV", "YLT", "BSB"])),
        ('tn', "In Isaiah 45:7 KJV and ASV read “I make peace, and create evil,” and YLT “preparing evil”; BSB and WEB read “calamity,” and the NLT “I send good times and bad times.” Strong’s defines the Hebrew ra as “bad or (as noun) evil (natural or moral).”", ["Isaiah 45:7"], tn("Isaiah 45:7", "Strong’s H7451 (ra): “bad or (as noun) evil (natural or moral)”", r"\bevil\b", witnesses=["KJV", "ASV", "YLT"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "Isaiah 52:13–53:12 never names the servant; elsewhere, in Isaiah 49:3, the LORD says to His servant, “You are My servant, Israel.”", ["Isaiah 52:13-53:12", "Isaiah 49:3"], {}),
        ('silent', "2 Kings 21 does not mention Manasseh being taken to Babylon, his prayer, or his return, which 2 Chronicles 33 records.", ["2 Kings 21", "2 Chronicles 33:11-13"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Smalcald Articles confess that Jesus Christ alone is the Lamb of God who takes away the sins of the world, citing Isaiah 53:6: “God has laid upon Him the iniquities of us all.”", ["Isaiah 53:6"], trad("Lutheran", "Smalcald Articles, Part II, Article I", SMALCALD_II1, "And He alone is the Lamb of God which taketh away the sins of the world , John 1:29; and God has laid upon Him the iniquities of us all , Is. 53:6")),
      ('trad', "The Catechism teaches that the Scriptures foretold the putting to death of “the righteous one, my Servant” as a mystery of universal redemption.", ["Isaiah 53:11"], trad("Catholic", "Catechism of the Catholic Church §601", CCC("1O"), "The Scriptures had foretold this divine plan of salvation through the putting to death of \"the righteous one, my Servant\" as a mystery of universal redemption")),
      ('trad', "The Catechism teaches that the Messiah’s characteristics “are revealed above all in the ‘Servant songs.’”", ["Isaiah 42:1", "Isaiah 53:12"], trad("Catholic", "Catechism of the Catholic Church §713", CCC("22"), "The Messiah's characteristics are revealed above all in the \"Servant songs.\"")),
      ('trad', "The Orthodox Church in America’s catechetical text names as central the prophecies at the end of Isaiah “about the salvation of all creation in the suffering servant of the Lord,” and notes that the entire book is read in the Church during Great Lent.", ["Isaiah 53:4-5"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "the prophecies at the end of the book, about the salvation of all creation in the suffering servant of the Lord. The entire book of Isaiah is read in the Church during Great Lent")),
      ('trad', "The classic Jewish commentary of Rashi reads the servant of Isaiah 52:13–53 as the people of Israel: “he mentions all Israel as one man.”", ["Isaiah 52:13", "Isaiah 53:3"], trad("Jewish", "Rashi on Isaiah 53:3", SEF("Rashi_on_Isaiah.53.3.1"), "So is the custom of this prophet: he mentions all Israel as one man, e.g., (44:2), “Fear not, My servant Jacob”")),
      ('trad', "The Mishnah records disagreement about Manasseh: the Sages list him among kings with no share in the World-to-Come, while Rabbi Yehuda says he has a share, citing his prayer in 2 Chronicles 33:13.", ["2 Chronicles 33:13"], trad("Jewish", "Mishnah Sanhedrin 10:2", SEF("Mishnah_Sanhedrin.10.2"), "and Manasseh, king of Judea. Rabbi Yehuda says: Manasseh has a share in the World-to-Come, as it is stated concerning Manasseh: “And he prayed to Him")),
      ('trad', "The Talmud attributes to Hezekiah a tradition from the house of David: “Even if a sharp sword rests upon a person’s neck, he should not prevent himself from praying for mercy.”", ["2 Kings 20:1-3"], trad("Jewish", "Babylonian Talmud, Berakhot 10a", SEF("Berakhot.10a"), "I have received a tradition from the house of my father’s father, from King David … Even if a sharp sword rests upon a person’s neck, he should not prevent himself from praying for mercy")),
      ('trad', "The Westminster Confession teaches that “there is no sin so great, that it can bring damnation upon those who truly repent.”", ["2 Chronicles 33:12-13"], trad("Reformed / Presbyterian", "Westminster Confession of Faith 15.4", WCF, "so there is no sin so great, that it can bring damnation upon those who truly repent")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['messiah'],
    'items': [
      ('says', 'Philip begins with Isaiah’s words about the one led like a sheep to the slaughter and tells the eunuch the good news about Jesus.', ["Acts 8:32-35"], {'v': ('PARTIAL', '“Ethiopian official” is in Acts 8:27, which was not cited; matched to “eunuch.”')}),
      ('says', 'Peter writes that Christ bore our sins in His body on the tree, and “by His stripes you are healed.”', ["1 Peter 2:21", "1 Peter 2:24"], {'v': ('PARTIAL', '“Christ” is named in 2:21, which was not cited; added.')}),
      ('says', "Matthew applies Isaiah’s “voice of one calling in the wilderness” to John the Baptist.", ["Matthew 3:1-3", "Isaiah 40:3"], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Hezekiah spreads the threatening letter before the LORD (2 Kings 19:14). What would you lay before God right now?", ["2 Kings 19:14"], {}),
      ('q', "For a group: Chronicles tells of Manasseh humbling himself and praying (2 Chronicles 33:12-13). What does his story say about how far repentance can reach?", ["2 Chronicles 33:12-13"], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e4-5
{ 'id': 'e4-5', 'ref': '2 Kings 22–25; 2 Chronicles 34–36; Zephaniah; Jeremiah 1–40', 'scope': ['2 Kings 22-25', '2 Chronicles 34-36', 'Zephaniah 1-3', 'Jeremiah 1-40', 'Psalm 89'], 'levels': {
  'observe': {
    'items': [
      ('says', "During Josiah’s reign, Hilkiah the high priest finds the Book of the Law in the house of the LORD.", ["2 Kings 22:1", "2 Kings 22:8"], {}),
      ('says', "When Josiah hears the words of the Book of the Law, he tears his clothes.", ["2 Kings 22:11"], {}),
      ('says', "Josiah reads the Book of the Covenant to all the people and makes a covenant before the LORD.", ["2 Kings 23:2-3"], {}),
      ('says', "Josiah keeps a Passover such as had not been kept since the days of the judges.", ["2 Kings 23:21-22"], {}),
      ('says', "The LORD tells Jeremiah, “Before I formed you in the womb I knew you,” and appointed him a prophet to the nations.", ["Jeremiah 1:5"], {}),
      ('says', "At the gate of the LORD’s house Jeremiah warns the people not to trust in deceptive words: “This is the temple of the LORD.”", ["Jeremiah 7:2-4"], {}),
      ('says', 'Jeremiah watches a potter form a flawed vessel into another vessel.', ["Jeremiah 18:3-4"], {'v': ('PARTIAL', 'Matched to the text (“flawed”).')}),
      ('says', "Zedekiah’s sons are slaughtered before his eyes; then his eyes are put out and he is taken to Babylon.", ["2 Kings 25:7"], {}),
      ('says', "Nebuzaradan burns the house of the LORD and the king’s palace, and the Chaldean army tears down the walls of Jerusalem.", ["2 Kings 25:8-10"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'While Jerusalem is under siege, Jeremiah buys a field at Anathoth, and the LORD says houses, fields, and vineyards will again be bought in this land.', ["Jeremiah 32:2", "Jeremiah 32:9", "Jeremiah 32:15"], {'v': ('PARTIAL', '“As a sign” is not the text’s word; restated as two plain statements.')}),
        ('says', "King Jehoiakim cuts up Jeremiah’s scroll and burns it in the fire; Jeremiah has Baruch write another scroll.", ["Jeremiah 36:23", "Jeremiah 36:32"], {}),
        ('says', "Jeremiah is let down into a cistern and sinks in the mud; Ebed-melech the Cushite has him pulled out.", ["Jeremiah 38:6-7", "Jeremiah 38:10-13"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "The LORD promises a new covenant with the house of Israel and the house of Judah: He will put His law in their minds and write it on their hearts.", ["Jeremiah 31:31", "Jeremiah 31:33"], {}),
      ('says', 'Jeremiah’s letter tells the exiles in Babylon to seek the prosperity (WEB “peace”) of the city to which they were sent and to pray to the LORD on its behalf.', ["Jeremiah 29:1", "Jeremiah 29:4", "Jeremiah 29:7"], {'v': ('PARTIAL', 'The letter is in 29:1, which was not cited; “welfare” matched to the witnesses.')}),
      ('says', 'Jeremiah says that when Babylon’s seventy years are complete, the LORD will restore the exiles to this place.', ["Jeremiah 29:10"], {'v': ('PARTIAL', 'Matched to the text’s wording.')}),
      ('says', "Zephaniah warns that the great day of the LORD is near.", ["Zephaniah 1:14"], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Jeremiah 29:11 KJV, ASV, YLT, and WEB read “thoughts of peace, and not of evil”; BSB reads “plans to prosper you,” and the NLT “plans for good and not for disaster.” The Hebrew word is shalom, which Strong’s defines as “safe, i.e. (figuratively) well, happy, friendly; also (abstractly) welfare, i.e. health, prosperity, peace.”", ["Jeremiah 29:11"], tn("Jeremiah 29:11", "Strong’s H7965 (shalom): “safe, i.e. (figuratively) well, happy, friendly; also (abstractly) welfare, i.e. health, prosperity, peace”", r"\bpeace\b", witnesses=["KJV", "ASV", "YLT"])),
        ('tn', "In Jeremiah 17:9 KJV and the NLT call the heart “desperately wicked”; ASV and WEB read “exceedingly corrupt,” and YLT and BSB “incurable” / “beyond cure.” Strong’s defines the Hebrew anash as “to be frail, feeble, or (figuratively) melancholy” (KJV renderings: “desperate(-ly wicked), incurable, sick, woeful”).", ["Jeremiah 17:9"], tn("Jeremiah 17:9", "Strong’s H605 (anash): “to be frail, feeble, or (figuratively) melancholy”; KJV renderings “desperate(-ly wicked), incurable, sick, woeful”", r"incurable|beyond cure|corrupt", kind="range", witnesses=["ASV", "YLT", "BSB"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "Neither 2 Kings 25 nor 2 Chronicles 36 says what became of the ark of the covenant when the temple was burned.", ["2 Kings 25", "2 Chronicles 36"], {}),
        ('says', "Chronicles says the land enjoyed its Sabbath rests until seventy years were complete, to fulfill the word of the LORD through Jeremiah.", ["2 Chronicles 36:21"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Catechism teaches that through the prophets God forms his people “in the expectation of a new and everlasting Covenant intended for all, to be written on their hearts.”", ["Jeremiah 31:31-33"], trad("Catholic", "Catechism of the Catholic Church §64", CCC("G"), "Through the prophets, God forms his people in the hope of salvation, in the expectation of a new and everlasting Covenant intended for all, to be written on their hearts")),
      ('trad', "The Catechism describes the New Law as “the interior law of charity” and quotes the promise to write God’s laws on their hearts.", ["Jeremiah 31:33"], trad("Catholic", "Catechism of the Catholic Church §1965", CCC("6W"), "through him it becomes the interior law of charity: \"I will establish a New Covenant with the house of Israel")),
      ('trad', "The Orthodox Church in America’s catechetical text calls Jeremiah “a most reluctant prophet” who “suffered greatly at the hands of the people.”", ["Jeremiah 20:7-9", "Jeremiah 38:6"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "Jeremiah, a most reluctant prophet, suffered greatly at the hands of the people and was constantly persecuted for his proclamation of the Word of the Lord")),
      ('trad', "The Westminster Confession teaches that under the law the covenant was administered by “promises, prophecies, sacrifices” and other ordinances, “all foresignifying Christ to come,” and is called the old testament.", ["Jeremiah 31:31"], trad("Reformed / Presbyterian", "Westminster Confession of Faith 7.5", WCF, "under the law, it was administered by promises, prophecies, sacrifices, circumcision, the paschal lamb, and other types and ordinances delivered to the people of the Jews, all foresignifying Christ to come")),
      ('trad', "The Thirty-Nine Articles teach that “The Old Testament is not contrary to the New: for both in the Old and New Testament everlasting life is offered to mankind by Christ.”", ["Jeremiah 31:31-34"], trad("Anglican", "Thirty-Nine Articles, Article VII", ART39, "The Old Testament is not contrary to the New: for both in the Old and New Testament everlasting life is offered to mankind by Christ")),
      ('trad', "The United Methodist Articles of Religion say the same in nearly the same words: “The Old Testament is not contrary to the New.”", ["Jeremiah 31:31-34"], trad("Methodist", "United Methodist Articles of Religion, Article VI", UMC, "The Old Testament is not contrary to the New; for both in the Old and New Testament everlasting life is offered to mankind by Christ", **UMC_NOTE)),
      ('trad', "The Talmud records a tradition that Josiah buried the Ark, because he foresaw that the people would be exiled and did not want the Ark disgraced in exile.", ["2 Chronicles 35:3"], trad("Jewish", "Babylonian Talmud, Yoma 52b", SEF("Yoma.52b"), "And who buried the Ark? Josiah, king of Judea, buried it. … Since he knew that the Jewish people would ultimately be exiled, he felt it was better that the Ark should not be disgraced in exile")),
      ('trad', "The Talmud says “Jeremiah wrote his own book, and the book of Kings, and Lamentations.”", ["Jeremiah 1:1"], trad("Jewish", "Babylonian Talmud, Bava Batra 15a", SEF("Bava_Batra.15a"), "Jeremiah wrote his own book, and the book of Kings, and Lamentations")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants'],
    'items': [
      ('says', 'Hebrews quotes the promise of a new covenant from Jeremiah and says that by speaking of a new covenant, He has made the first one obsolete.', ["Hebrews 8:8", "Hebrews 8:13", "Jeremiah 31:31"], {'v': ('PARTIAL', 'Hebrews does not name Jeremiah; added Jeremiah 31:31 and matched the wording.')}),
      ('says', 'After supper Jesus takes the cup and says, “This cup is the new covenant in My blood.”', ["Luke 22:20"], {'v': ('PARTIAL', '“Last Supper” is a later name; matched to the text.')}),
      ('says', "Matthew applies Jeremiah’s words about Rachel weeping for her children to Herod’s killing of the boys in Bethlehem.", ["Matthew 2:16-18", "Jeremiah 31:15"], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Jeremiah tells the exiles to seek the welfare of the city where they live (Jeremiah 29:7). How might you do that where you are?", ["Jeremiah 29:7"], {}),
      ('q', "For a group: Josiah tears his clothes when he hears the Book of the Law read (2 Kings 22:11). What helps a community hear Scripture as addressed to them?", ["2 Kings 22:11"], {}),
    ],
    'deeper': []},
}},
]

# ---------------------------------------------------------------- verification records (log only; not shown on the page)
CUT = []
ABSENCE = [
  ('e4-1.understand.d2.1', 'Obadiah 1 gives no father, place, or reign for its author', ['Obadiah 1'], r'\bson of\b|\bking\b|in the days of|\breign|Tishbite|of Tekoa|of Anathoth', []),
  ('e4-2.understand.d2.1', 'Jonah 1–4 never uses the word “whale”', ['Jonah 1-4'], r'whale', []),
  ('e4-2.understand.d2.2', 'Jonah 4:10-11 records no reply from Jonah', ['Jonah 4:10-11'], r'Jonah (said|answered|replied)|\bhe (said|answered|replied)', []),
  ('e4-3.understand.d2.1', '2 Kings 17 never uses “lost” or “ten tribes”', ['2 Kings 17'], r'\blost\b|ten tribes', []),
  ('e4-4.understand.d2.1', 'Isaiah 52:13–53:12 never names the servant (Israel, Jacob, Cyrus, Messiah, David)', ['Isaiah 52:13-53:12'], r'Israel|Jacob|Cyrus|Messiah|David', []),
  ('e4-4.understand.d2.2', '2 Kings 21 does not mention Babylon, shackles, humbling, or prayer by Manasseh', ['2 Kings 21'], r'Babylon|shackle|fetter|humbl|prayed|entreat', []),
  ('e4-5.understand.d2.1', '2 Kings 25 and 2 Chronicles 36 never mention the ark', ['2 Kings 25', '2 Chronicles 36'], r'\bark\b', []),
]
TN_REVIEW = [
  ('1 Kings 19:12', 'demamah — “still small voice” / NLT “gentle whisper”', 'kept', 'KJV, ASV, YLT, BSB, and WEB all keep “still”; NLT does not.'),
  ('1 Kings 18:21', 'pasach — “halt” / “limping” / “leaping” / “waver”', 'kept', 'Range note; Strong’s gloss covers hesitate, limp, and dance.'),
  ('Jonah 2:2', 'she’owl — “Sheol” / “hell” / NLT “the land of the dead”', 'kept', 'ASV, YLT, BSB, WEB “Sheol”; KJV “hell.”'),
  ('Isaiah 6:10', 'shaman — “make … fat” / “calloused” / NLT “Harden”', 'kept', 'KJV, ASV, YLT (and WEB) keep “fat.”'),
  ('Hosea 2:16', 'Ishi / Baali — transliterated (KJV, ASV) vs translated', 'kept', 'Range note; KJV and ASV keep the Hebrew words.'),
  ('Isaiah 53:5', 'chalal — “wounded” / “pierced”', 'kept', 'Range note; witnesses divide (KJV/ASV vs YLT/BSB).'),
  ('Isaiah 53:3', 'choli — “grief” / “sickness” / “disease”', 'kept', 'Range note; YLT and WEB differ from KJV/ASV/BSB.'),
  ('Isaiah 45:7', 'ra — “evil” / “calamity” / NLT “bad times”', 'kept', 'KJV, ASV, YLT “evil.”'),
  ('Jeremiah 29:11', 'shalom — “thoughts of peace” / NLT “plans for good”', 'kept', 'KJV, ASV, YLT, WEB “peace.”'),
  ('Jeremiah 17:9', 'anash — “desperately wicked” / “exceedingly corrupt” / “incurable”', 'kept', 'Range note; witnesses divide three ways.'),
  ('Isaiah 7:14', 'almah — “virgin”', 'dropped', 'All literal witnesses and the NLT read “virgin”; a note on the word’s range would need a fuller lexicon than Strong’s (standard, section 5).'),
  ('Hosea 6:6; Micah 6:8; Jonah 4:2', 'chesed — “mercy” / “loving devotion” / “lovingkindness”', 'dropped', 'Held back: needs a fuller lexicon than Strong’s (standard, section 5).'),
  ('2 Kings 2:9', '“double portion” (literally “a mouth of two”)', 'dropped', 'NLT “double share” keeps the sense; no difference worth a note.'),
  ('Isaiah 40:31', 'chalaph — “renew” / YLT “pass on”', 'dropped', 'Only YLT differs, so criterion (b) cannot be met.'),
  ('(all other flags)', 'know, heart, spirit, justice, olam, soul, holy, law, glory, seed; archaic “let,” “meat,” “corn,” “bowels”', 'dropped', 'Not reviewed verse by verse against the NLT: common words most translations share, or passages the Go Deeper text does not discuss.'),
]
COVERAGE_NOTE = ('Every Era 4 block has Catholic (CCC), Eastern Orthodox (OCA catechetical text) and Jewish (Mishnah, Talmud, or Rashi via Sefaria) statements. '
  'Protestant coverage: Reformed (WCF 5.6) in e4-3; Lutheran (Smalcald Articles II.1) and Reformed (WCF 15.4) in e4-4; Reformed (WCF 7.5), Anglican (Article VII) and Methodist (Art. VI) in e4-5. '
  'Blocks e4-1 (Elijah, the divided kingdom) and e4-2 (Elisha, Jonah) have no Protestant statement because no confession text found speaks directly to these narratives, and none was paraphrased. '
  'The Jewish statement on Isaiah 53 comes from Rashi, the standard classical Jewish commentary, because the Talmud passages found do not address the Servant passage directly. '
  'Methodist excerpts were matched against a WebFetch copy of umc.org (curl returns HTTP 403).')
