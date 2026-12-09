# Era 5 (Exile & Return) Go Deeper content. Verification log: docs/verification/era-5-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
ERA_ID = 'era-5'; ERA_TITLE = 'Era 5 (Exile & Return)'; WITNESS_NOTE = OT_WITNESSES
OCA_H = OCA + 'old-testament/history'; OCA_P = OCA + 'old-testament/prophets'; OCA_PS = OCA + 'old-testament/psalms'
SD_XI = BOC + 'solid-declaration/election/'
APOL_IV = BOC + 'defense/of-love-and-fulfilling-the-law/'
BLOCKS = [
# ---------------------------------------------------------------- e5-1
{ 'id': 'e5-1', 'ref': 'Habakkuk; Jeremiah 41–52; Lamentations', 'scope': ['Habakkuk 1-3', 'Jeremiah 41-52', 'Lamentations 1-5', 'Psalm 74', 'Psalm 79', 'Psalm 102', 'Psalm 137'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Habakkuk asks the LORD how long he must call for help while He does not hear.', ["Habakkuk 1:2"], {'v': ('PARTIAL', '“Before He listens” went beyond the verse (“You do not hear”).')}),
      ('says', "The LORD answers that He is raising up the Chaldeans.", ["Habakkuk 1:5-6"], {}),
      ('says', "The LORD tells Habakkuk to write down the vision plainly on tablets; though it lingers, he is to wait for it.", ["Habakkuk 2:2-3"], {}),
      ('says', "Habakkuk ends: though the fig tree does not bud and there is no fruit on the vines, yet I will rejoice in the LORD.", ["Habakkuk 3:17-18"], {}),
      ('says', "Ishmael son of Nethaniah strikes down Gedaliah, whom the king of Babylon had appointed over the land.", ["Jeremiah 41:2"], {}),
      ('says', 'Disobeying the LORD’s command to stay in Judah, the commanders take the remnant of Judah, including Jeremiah, to Egypt.', ["Jeremiah 43:4-7"], {'v': ('PARTIAL', '“Through Jeremiah” is in 43:1-2, which was not cited; matched to the cited verses.')}),
      ('says', "Lamentations opens: How lonely lies the city, once so full of people!", ["Lamentations 1:1"], {}),
      ('says', "By the rivers of Babylon we sat and wept when we remembered Zion.", ["Psalm 137:1"], {}),
      ('says', "Jeremiah 52 ends with Jehoiachin released from prison in Babylon and given a regular allowance by the king for the rest of his life.", ["Jeremiah 52:31-34"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'In the middle of Lamentations the poet says the LORD’s mercies never fail; they are new every morning; great is Your faithfulness.', ["Lamentations 3:22-23"], {'v': ('PARTIAL', 'The text addresses God (“Your faithfulness”).')}),
        ('says', "Psalms 74 and 79 ask God “How long?” in the face of the enemy and His anger.", ["Psalm 74:10", "Psalm 79:5"], {}),
        ('says', "Jeremiah 50–51 announce that Babylon itself will be captured and will suddenly fall.", ["Jeremiah 50:1-2", "Jeremiah 51:8"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "The LORD tells Habakkuk that the righteous will live by faith (WEB “by his faith”).", ["Habakkuk 2:4"], {}),
      ('says', "Lamentations says the Lord will not cast off forever, and He does not willingly bring affliction or grief.", ["Lamentations 3:31-33"], {}),
      ('says', 'Lamentations ends with a plea, “Restore us to Yourself, O LORD,” and a last line that speaks of God having utterly rejected His people and being angry with them (BSB frames it as “unless”).', ["Lamentations 5:21-22"], {'v': ('PARTIAL', '5:22 is not a question in either witness (BSB “unless You have utterly rejected us”; WEB “But you have utterly rejected us”).')}),
      ('says', "Psalm 102 says the earth and the heavens will perish, but God remains, and His years will never end.", ["Psalm 102:25-27"], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Habakkuk 2:4 KJV, ASV, and WEB say the righteous will live “by his faith,” BSB “by faith,” YLT “by his stedfastness,” and the NLT “by their faithfulness to God.” Strong’s defines the Hebrew emunah as “literally firmness; figuratively security; morally fidelity” (KJV renderings include “faith(-ful, -ly, -ness …)”).", ["Habakkuk 2:4"], tn("Habakkuk 2:4", "Strong’s H530 (emunah): “literally firmness; figuratively security; morally fidelity”", r"\bfaith\b|stedfastness", kind="range", witnesses=["KJV", "ASV", "YLT", "BSB"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "Lamentations never names its author; Jeremiah’s name does not appear in the book.", ["Lamentations 1-5"], {}),
        ('says', 'Two accounts give different days for Nebuzaradan’s arrival in Jerusalem, when he burned the house of the LORD: 2 Kings 25:8 says the seventh day of the fifth month, Jeremiah 52:12 the tenth day.', ["2 Kings 25:8-9", "Jeremiah 52:12-13"], {'v': ('PARTIAL', 'The dates are given for Nebuzaradan’s entry, followed by the burning; reworded to match.')}),
        ('says', "Psalm 137 ends by calling blessed the one who seizes Babylon’s infants and dashes them against the rocks.", ["Psalm 137:8-9"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud says that Habakkuk “established the 613 mitzvot upon one,” the verse “But the righteous person shall live by his faith.”", ["Habakkuk 2:4"], trad("Jewish", "Babylonian Talmud, Makkot 24a", SEF("Makkot.24a"), "Rather, say: Habakkuk came and established the 613 mitzvot upon one, as it is stated: “But the righteous person shall live by his faith” (Habakkuk 2:4)")),
      ('trad', "The Mishnah lists among the disasters of the Ninth of Av that “the Temple was destroyed the first time, in the days of Nebuchadnezzar.”", ["Jeremiah 52:12-13"], trad("Jewish", "Mishnah Taanit 4:6", SEF("Mishnah_Taanit.4.6"), "On the Ninth of Av it was decreed upon our ancestors that they would all die in the wilderness … and the Temple was destroyed the first time, in the days of Nebuchadnezzar")),
      ('trad', "The Catechism teaches that the Exile, “apparently the failure of the promises,” is in fact “the mysterious fidelity of the Savior God and the beginning of a promised restoration.”", ["Lamentations 3:22-23", "Jeremiah 52:27"], trad("Catholic", "Catechism of the Catholic Church §710", CCC("22"), "it is the Exile, apparently the failure of the promises, which is in fact the mysterious fidelity of the Savior God and the beginning of a promised restoration")),
      ('trad', "The Catechism describes the Psalms, “whether hymns or prayers of lamentation,” as “a mirror of God’s marvelous deeds in the history of his people.”", ["Psalm 74:1", "Psalm 137:1"], trad("Catholic", "Catechism of the Catholic Church §2588", CCC("91"), "Whether hymns or prayers of lamentation or thanksgiving, whether individual or communal, whether royal chants, songs of pilgrimage or wisdom meditations, the Psalms are a mirror of God's marvelous deeds in the history of his people")),
      ('trad', "The Orthodox Church in America’s catechetical text dates Nahum, Habakkuk, and Zephaniah to the later seventh century before Christ and says that, like Jeremiah, they foretell the wrath of a just God and “also foretell the restoration of Israel by the merciful Lord.”", ["Habakkuk 3:2"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "Nahum, Habakkuk, and Zephaniah are dated in the later part of the seventh century before Christ. They imitate Jeremiah, prophesying the wrath of a good and just God upon a wicked and unjust people. Like Jeremiah, they also foretell the restoration of Israel by the merciful Lord")),
      ('trad', "The same text says that in the Church the psalms calling for victory over enemies refer to the devil, so that “Babylon thus signifies the realm of Satan, and Jerusalem, the eternal Kingdom of God.”", ["Psalm 137:1", "Psalm 137:8-9"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Psalms”", OCA_PS, "The psalms calling for victory over the enemies in battle refer to the only real Enemy, the devil, and all of his wicked works which Christ has come to destroy. Babylon thus signifies the realm of Satan, and Jerusalem, the eternal Kingdom of God")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['faith'],
    'items': [
      ('says', "Paul quotes Habakkuk: “The righteous will live by faith.”", ["Romans 1:17", "Habakkuk 2:4"], {}),
      ('says', "Hebrews quotes the same verse, “My righteous one will live by faith,” to urge endurance.", ["Hebrews 10:36-38"], {}),
      ('says', "As Jesus approaches Jerusalem he weeps over it and foretells that its enemies will not leave one stone on another.", ["Luke 19:41-44"], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Habakkuk resolves to rejoice even if the fig tree does not bud (Habakkuk 3:17-18). What would that look like in your circumstances?", ["Habakkuk 3:17-18"], {}),
      ('q', "For a group: Lamentations gives grief a full voice before it speaks of hope (Lamentations 3:19-23). Why might honest lament matter for a community?", ["Lamentations 3:19-23"], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e5-2
{ 'id': 'e5-2', 'ref': 'Ezekiel 1–48; Joel', 'scope': ['Ezekiel 1-48', 'Joel 1-3', 'Psalm 94'], 'levels': {
  'observe': {
    'items': [
      ('says', "Among the exiles by the River Kebar the heavens open and Ezekiel sees visions of God.", ["Ezekiel 1:1"], {}),
      ('says', 'He sees four living creatures and wheels, and the appearance of the likeness of the glory of the LORD.', ["Ezekiel 1:5", "Ezekiel 1:15-16", "Ezekiel 1:28"], {'v': ('PARTIAL', '“Above them” is in 1:26, which was not cited; removed.')}),
      ('says', "God makes Ezekiel a watchman for the house of Israel.", ["Ezekiel 3:17"], {}),
      ('says', "The glory of the LORD departs from the threshold of the temple and later stands over the mountain east of the city.", ["Ezekiel 10:18", "Ezekiel 11:23"], {}),
      ('says', "The LORD says the soul who sins is the one who will die; a son will not bear the iniquity of his father.", ["Ezekiel 18:20"], {}),
      ('says', "In a valley of dry bones, breath enters the bones and they come to life and stand on their feet, a vast army.", ["Ezekiel 37:1", "Ezekiel 37:10"], {}),
      ('says', "Ezekiel sees water flowing out from under the threshold of the temple until it becomes a river too deep to cross.", ["Ezekiel 47:1", "Ezekiel 47:5"], {}),
      ('says', "Joel describes a land stripped by locusts and calls the people: rend your hearts and not your garments, and return to the LORD.", ["Joel 1:4", "Joel 2:13"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'The phrase “know that I am the LORD” recurs again and again in Ezekiel.', ["Ezekiel 6:7", "Ezekiel 6:10", "Ezekiel 6:13", "Ezekiel 6:14"], {'v': ('PARTIAL', 'Not every cited instance ends an oracle; restated as a recurring phrase.')}),
        ('says', "God addresses Ezekiel as “son of man.”", ["Ezekiel 2:1", "Ezekiel 2:3"], {}),
        ('says', "The book ends by naming the city: “THE LORD IS THERE.”", ["Ezekiel 48:35"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "The LORD promises to give a new heart and put a new spirit within His people, removing the heart of stone and giving a heart of flesh.", ["Ezekiel 36:26"], {}),
      ('says', "The LORD says He takes no pleasure in the death of the wicked, but rather that the wicked turn from his ways and live.", ["Ezekiel 33:11"], {}),
      ('says', "The LORD says He Himself will search for His sheep and will set over them one shepherd, His servant David.", ["Ezekiel 34:11", "Ezekiel 34:23"], {}),
      ('says', "Joel says the LORD will pour out His Spirit on all people, and sons and daughters will prophesy.", ["Joel 2:28"], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Ezekiel 37:9 one Hebrew word, ruach, is rendered three ways: KJV and ASV read “Prophesy unto the wind … Come from the four winds, O breath,” BSB uses “breath” throughout, and YLT “Spirit”; the NLT reads “winds” and “breath.” Strong’s defines ruach as “wind; by resemblance breath … by resemblance spirit.” The same word appears in 37:14, “I will put My Spirit in you.”", ["Ezekiel 37:9", "Ezekiel 37:14"], tn("Ezekiel 37:9", "Strong’s H7307 (ruach): “wind; by resemblance breath, i.e. a sensible (or even violent) exhalation … by resemblance spirit”", r"wind|breath|Spirit", kind="range", witnesses=["KJV", "ASV", "YLT", "BSB"])),
        ('tn', "In Joel 2:28 KJV, ASV, YLT, and WEB read “I will pour out my spirit upon all flesh”; BSB and the NLT read “all people.” Strong’s defines the Hebrew basar as “flesh (from its freshness); by extension, body, person.”", ["Joel 2:28"], tn("Joel 2:28", "Strong’s H1320 (basar): “flesh (from its freshness); by extension, body, person”", r"\bflesh\b", witnesses=["KJV", "ASV", "YLT"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "Ezekiel 1 does not call the living creatures cherubim; in chapter 10 Ezekiel says he knew they were cherubim.", ["Ezekiel 1", "Ezekiel 10:20"], {}),
        ('silent', "Joel names no king and no reign, so the book does not date itself.", ["Joel 1-3"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud records that the Sages sought to suppress the book of Ezekiel because its contents “contradict matters of Torah,” until Hananya ben Hizkiya resolved the apparent contradictions.", ["Ezekiel 44:31"], trad("Jewish", "Babylonian Talmud, Shabbat 13b", SEF("Shabbat.13b"), "as if not for him, the book of Ezekiel would have been suppressed because its contents, in many details, contradict matters of Torah. … he homiletically interpreted all of those verses in the book of Ezekiel that seemed contradictory, and resolved the contradictions")),
      ('trad', "The Mishnah rules that one may not expound “the Design of the Divine Chariot” (Ezekiel 1) by oneself “unless he is wise and understands most matters on his own.”", ["Ezekiel 1:4-28"], trad("Jewish", "Mishnah Chagigah 2:1", SEF("Mishnah_Chagigah.2.1"), "nor may one expound by oneself the Design of the Divine Chariot, a mystical teaching with regard to the ways God conducts the world, unless he is wise and understands most matters on his own")),
      ('trad', "The Talmud records a dispute about the dry bones: Rabbi Eliezer says the dead Ezekiel revived stood, sang, and died, while another view holds, “In truth, it was a parable.”", ["Ezekiel 37:1-14"], trad("Jewish", "Babylonian Talmud, Sanhedrin 92b", SEF("Sanhedrin.92b"), "Rabbi Eliezer says: The dead that Ezekiel revived stood on their feet and recited song to God and died. … Rather, it means: In truth, it was a parable")),
      ('trad', "The Mishnah records that Psalm 94, “O Lord God, to Whom vengeance belongs,” was the Levites’ psalm in the Temple on the fourth day of the week.", ["Psalm 94:1"], trad("Jewish", "Mishnah Tamid 7:4", SEF("Mishnah_Tamid.7.4"), "On the fourth day they would recite the psalm beginning: “O Lord God, to Whom vengeance belongs")),
      ('trad', "The Orthodox Church in America’s catechetical text says the passage on the dry bones of dead Israel, raised through the breathing in of God’s Holy Spirit, is read over the tomb of Christ at the Great Saturday service.", ["Ezekiel 37:1-14"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "The moving passage about God’s resurrection of the “dry bones” of dead Israel through the breathing in of His Holy Spirit is read over the tomb of Christ at the Great Saturday service of the Orthodox Church")),
      ('trad', "The same text says the prophecy of Joel was quoted by Saint Peter in reference to the coming of the Holy Spirit at Pentecost.", ["Joel 2:28-32"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "The prophecy of Joel, quoted by Saint Peter in reference to the coming of the Holy Spirit on the day of Pentecost (Acts 2)")),
      ('trad', "The Catechism teaches that, according to the prophetic promises of the Spirit, “at the ‘end time’ the Lord’s Spirit will renew the hearts of men, engraving a new law in them.”", ["Ezekiel 36:26-27", "Joel 2:28"], trad("Catholic", "Catechism of the Catholic Church §715", CCC("22"), "According to these promises, at the \"end time\" the Lord's Spirit will renew the hearts of men, engraving a new law in them")),
      ('trad', "The Formula of Concord cites Ezekiel 33:11, teaching that as God does not will sin, “so He does not wish the death of the sinner either.”", ["Ezekiel 33:11", "Ezekiel 18:23"], trad("Lutheran", "Formula of Concord, Solid Declaration XI", SD_XI, "And as God does not will sin, and has no pleasure in sin, so He does not wish the death of the sinner either, Ezek. 33:11")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['spirit'],
    'items': [
      ('says', "At Pentecost Peter says this is what was spoken through the prophet Joel: God will pour out His Spirit on all people.", ["Acts 2:16-17"], {}),
      ('says', "Jesus says, “I am the good shepherd.”", ["John 10:11", "Ezekiel 34:11-12"], {}),
      ('says', "Revelation shows the river of the water of life flowing from the throne of God and of the Lamb.", ["Revelation 22:1"], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Ezekiel is asked, “Son of man, can these bones live?” (Ezekiel 37:3). What in your life feels like dry bones?", ["Ezekiel 37:3"], {}),
      ('q', "For a group: Ezekiel 18:20 says each person bears his own iniquity. How does that sit alongside shared, communal responsibility?", ["Ezekiel 18:20"], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e5-3
{ 'id': 'e5-3', 'ref': 'Daniel 1–12', 'scope': ['Daniel 1-12', 'Psalm 92', 'Psalm 93'], 'levels': {
  'observe': {
    'items': [
      ('says', "Daniel resolves not to defile himself with the king’s food and wine.", ["Daniel 1:8"], {}),
      ('says', "Daniel tells Nebuchadnezzar his dream of a statue of gold, silver, bronze, iron, and clay, struck by a stone that becomes a great mountain.", ["Daniel 2:31-35"], {}),
      ('says', "Shadrach, Meshach, and Abednego refuse to serve the king’s gods or worship the golden image, are thrown into the furnace, and a fourth figure is seen walking with them in the fire.", ["Daniel 3:18", "Daniel 3:21", "Daniel 3:25"], {}),
      ('says', 'At Belshazzar’s feast a hand writes on the wall, and that very night Belshazzar is killed.', ["Daniel 5:1", "Daniel 5:5", "Daniel 5:30"], {'v': ('PARTIAL', 'The feast is in 5:1, which was not cited; added.')}),
      ('says', "Daniel keeps praying three times a day toward Jerusalem, is thrown into the lions’ den, and God shuts the lions’ mouths.", ["Daniel 6:10", "Daniel 6:16", "Daniel 6:22"], {}),
      ('says', "In a vision Daniel sees four great beasts come up out of the sea.", ["Daniel 7:2-3"], {}),
      ('says', 'He sees one like a son of man (BSB “One like the Son of Man”) coming with the clouds of heaven, who is given an everlasting dominion.', ["Daniel 7:13-14"], {'v': ('PARTIAL', 'The two witnesses differ in capitalization and article; both are now shown.')}),
      ('says', "After reading in Jeremiah that the desolation of Jerusalem would last seventy years, Daniel confesses Israel’s sins in prayer.", ["Daniel 9:2-5"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "Foreign kings who see God’s deliverance praise the God of Daniel and his friends: Nebuchadnezzar, and later Darius.", ["Daniel 3:28", "Daniel 4:37", "Daniel 6:25-26"], {}),
        ('says', "Psalm 93 opens, “The LORD reigns; He is robed in majesty.”", ["Psalm 93:1"], {}),
        ('says', "Daniel’s visions are given in the reigns of Belshazzar, Darius, and Cyrus.", ["Daniel 7:1", "Daniel 9:1", "Daniel 10:1"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "The three men tell the king that God is able to deliver them, but even if He does not, they will not serve his gods.", ["Daniel 3:17-18"], {}),
      ('says', "Nebuchadnezzar, restored, praises the Most High, whose dominion is an everlasting dominion.", ["Daniel 4:34"], {}),
      ('says', "Gabriel tells Daniel that seventy weeks are decreed for his people and his holy city.", ["Daniel 9:21", "Daniel 9:24"], {}),
      ('says', "Daniel is told that many who sleep in the dust of the earth will awake, some to everlasting life, and others to shame and everlasting contempt.", ["Daniel 12:2"], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Daniel 9:25 KJV reads “unto the Messiah the Prince,” YLT “till Messiah the Leader,” and BSB “until the Messiah, the Prince”; ASV and WEB read “the anointed one, the prince,” and the NLT “a ruler—the Anointed One.” Strong’s defines the Hebrew mashiach as “anointed; usually a consecrated person (as a king, priest, or saint); specifically, the Messiah.”", ["Daniel 9:25"], tn("Daniel 9:25", "Strong’s H4899 (mashiach): “anointed; usually a consecrated person (as a king, priest, or saint); specifically, the Messiah”", r"Messiah", witnesses=["KJV", "YLT", "BSB"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "The book of Daniel never calls Daniel a prophet; it uses the word only of Jeremiah and of “Your servants the prophets.”", ["Daniel 1-12"], {}),
        ('says', "The fourth figure in the furnace is described by the king as looking like “a son of the gods” (KJV “the Son of God”).", ["Daniel 3:25"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Catechism teaches that Christ’s being seated at the Father’s right hand is “the fulfilment of the prophet Daniel’s vision concerning the Son of man.”", ["Daniel 7:13-14"], trad("Catholic", "Catechism of the Catholic Church §664", CCC("1T"), "Being seated at the Father's right hand signifies the inauguration of the Messiah's kingdom, the fulfilment of the prophet Daniel's vision concerning the Son of man")),
      ('trad', "The Orthodox Church in America’s catechetical text says Daniel is read at the vigil of Easter, that scholars consider it among the latest books of the Old Testament, and that the heavenly Son of Man of its vision “in the New Testament, is identified with Christ.”", ["Daniel 7:13-14"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "The prophecy of Daniel, read in the Church at the vigil of Easter … Scholars consider this book among the latest written in the Old Testament … Central among the book’s messages is the redemption of Israel in the victorious coming of the heavenly Son of Man, who, in the New Testament, is identified with Christ")),
      ('trad', "The same text says the Song of the Three Youths, Susanna, and Bel and the Dragon form “a genuine part of the Bible in the Orthodox Church.” [These additions to Daniel are deuterocanonical: in Catholic and Orthodox Bibles, not in Protestant or Jewish ones.]", ["Daniel 3:23"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "The Song of the Three Youths which goes together with Daniel and which is placed by the non-Orthodox among the apocryphal writings, forms a genuine part of the Bible in the Orthodox Church, as do the books of Susanna and Bel and the Dragon")),
      ('trad', "The Thirty-Nine Articles place “The Song of the Three Children,” “The Story of Susanna,” and “Of Bel and the Dragon” among the books the Church reads “for example of life and instruction of manners” but does not use “to establish any doctrine.”", ["Daniel 3:23"], trad("Anglican", "Thirty-Nine Articles, Article VI", ART39, "the Church doth read for example of life and instruction of manners; but yet doth it not apply them to establish any doctrine; such are these following … The Song of the Three Children The Story of Susanna Of Bel and the Dragon")),
      ('trad', "The Westminster Confession teaches that “the books commonly called Apocrypha, not being of divine inspiration, are no part of the canon of the Scripture.”", ["Daniel 12:4"], trad("Reformed / Presbyterian", "Westminster Confession of Faith 1.3", WCF, "The books commonly called Apocrypha, not being of divine inspiration, are no part of the canon of the Scripture")),
      ('trad', "The Apology of the Augsburg Confession says that in his counsel to Nebuchadnezzar (Daniel 4:27; 4:24 in its numbering) Daniel speaks “concerning repentance, the forgiveness of sins, reconciliation to God,” and that “faith is required.”", ["Daniel 4:27"], trad("Lutheran", "Apology of the Augsburg Confession, Art. IV (Of Love and the Fulfilling of the Law)", APOL_IV, "Thus also in the sermon of Daniel 4:24, faith is required. … But Daniel is speaking to his king, not only concerning his office as king, but concerning repentance, the forgiveness of sins, reconciliation to God")),
      ('trad', "The Talmud says the members of the Great Assembly wrote Ezekiel, the Twelve Prophets, Daniel, and the Scroll of Esther.", ["Daniel 1:1"], trad("Jewish", "Babylonian Talmud, Bava Batra 15a", SEF("Bava_Batra.15a"), "The members of the Great Assembly wrote the following … Ezekiel [ Yeḥezkel ], and the Twelve Prophets [ Sheneim Asar ], Daniel [ Daniel ], and the Scroll of Esther")),
      ('trad', "The Mishnah records that the Levites sang Psalm 93 on the sixth day and Psalm 92, “a song for Shabbat day,” on the Sabbath, interpreting it as a song “for the day that will be entirely Shabbat and rest for everlasting life.”", ["Psalm 92:1", "Psalm 93:1"], trad("Jewish", "Mishnah Tamid 7:4", SEF("Mishnah_Tamid.7.4"), "On the sixth day they would recite the psalm beginning: “The Lord reigns: He is robed in majesty … On Shabbat they would recite the psalm beginning: “A psalm, a song for Shabbat day” (Psalms, chapter 92). This is interpreted as a psalm, a song for the future, for the day that will be entirely Shabbat and rest for everlasting life")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', 'Jesus speaks of “the abomination of desolation” spoken of by the prophet Daniel.', ["Matthew 24:4", "Matthew 24:15"], {'v': ('PARTIAL', 'The speaker is named in 24:4, which was not cited; added.')}),
      ('says', "Before the high priest Jesus says they will see the Son of Man sitting at the right hand of Power and coming on the clouds of heaven.", ["Matthew 26:63-64"], {}),
      ('says', 'Hebrews speaks of those who through faith shut the mouths of lions and quenched the raging fire (WEB “the power of fire”).', ["Hebrews 11:33-34"], {'v': ('PARTIAL', 'Matched to BSB and gave WEB’s wording.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "The three men say “even if He does not” rescue them (Daniel 3:17-18). What does faith look like when the outcome is uncertain?", ["Daniel 3:17-18"], {}),
      ('q', "For a group: Daniel serves foreign kings while refusing some of their demands (Daniel 1:8; 6:10). Where are the lines today between serving well and compromising?", ["Daniel 1:8", "Daniel 6:10"], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e5-4
{ 'id': 'e5-4', 'ref': 'Ezra 1–6; Haggai; Zechariah; Esther', 'scope': ['Ezra 1-6', 'Haggai 1-2', 'Zechariah 1-14', 'Esther 1-10', 'Psalm 107', 'Psalm 111-118', 'Psalm 120-136'], 'levels': {
  'observe': {
    'items': [
      ('says', "Cyrus king of Persia proclaims that the LORD has appointed him to build Him a house at Jerusalem, and invites His people to go up.", ["Ezra 1:1-3"], {}),
      ('says', "When the foundation of the temple is laid, many shout for joy while older priests and leaders who had seen the first temple weep aloud.", ["Ezra 3:11-12"], {}),
      ('says', "Haggai asks whether it is time for the people to live in paneled houses while this house lies in ruins.", ["Haggai 1:4"], {}),
      ('says', "The temple is completed in the sixth year of Darius and dedicated with joy.", ["Ezra 6:15-16"], {}),
      ('says', "Zechariah hears: “Not by might nor by power, but by My Spirit,” says the LORD of Hosts.", ["Zechariah 4:6"], {}),
      ('says', "Zechariah announces: your King comes to you, righteous, lowly, and riding on a donkey.", ["Zechariah 9:9"], {}),
      ('says', 'Esther becomes queen, and Haman seeks to destroy all the Jews in the kingdom.', ["Esther 2:17", "Esther 3:5-6"], {'v': ('PARTIAL', 'Haman is named in 3:5, which was not cited; added.')}),
      ('says', "Mordecai asks Esther whether she has come to her royal position for such a time as this, and Esther answers, “If I perish, I perish.”", ["Esther 4:14", "Esther 4:16"], {}),
      ('says', "The Jews establish the days of Purim to be kept every year.", ["Esther 9:26-28"], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', "Psalm 118 says the stone the builders rejected has become the cornerstone.", ["Psalm 118:22"], {}),
        ('says', "Every verse of Psalm 136 ends with the same refrain: His loving devotion (WEB “loving kindness”) endures forever.", ["Psalm 136"], {}),
        ('says', "Psalms 120 through 134 each open with the title “A song of ascents.”", ["Psalm 120:1", "Psalm 121:1", "Psalm 122:1", "Psalm 123:1", "Psalm 124:1", "Psalm 125:1", "Psalm 126:1", "Psalm 127:1", "Psalm 128:1", "Psalm 129:1", "Psalm 130:1", "Psalm 131:1", "Psalm 132:1", "Psalm 133:1", "Psalm 134:1"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Haggai says the latter glory of this house will be greater than the former (KJV “the glory of this latter house”).', ["Haggai 2:9"], {'v': ('PARTIAL', 'BSB reads “the latter glory of this house”; matched and gave the KJV wording.')}),
      ('says', 'Zechariah foresees ten men from the nations taking hold of a Jew’s robe and saying, “Let us go with you, for we have heard that God is with you.”', ["Zechariah 8:23"], {'v': ('PARTIAL', 'Matched to the text (“ten men from the nations”).')}),
      ('says', "Zechariah says they will look on Me, the One they have pierced, and mourn for Him as one mourns for an only child.", ["Zechariah 12:10"], {}),
      ('says', 'Esther 8 says that for the Jews it was a time of light and gladness, joy and honor.', ["Esther 8:16"], {'v': ('PARTIAL', '“After the danger passes” is not in the verse; the fighting comes later (ch. 9).')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Zechariah 9:9 KJV, ASV, and WEB call the coming king “lowly,” YLT “afflicted,” and BSB and the NLT “humble.” Strong’s defines the Hebrew ani as “depressed, in mind or circumstances” (KJV renderings: “afflicted, humble, lowly, needy, poor”).", ["Zechariah 9:9"], tn("Zechariah 9:9", "Strong’s H6041 (ani): “depressed, in mind or circumstances”; KJV renderings “afflicted, humble, lowly, needy, poor”", r"lowly|afflicted|humble", kind="range", witnesses=["KJV", "ASV", "YLT", "BSB"])),
        ('tn', "In Haggai 2:7 KJV reads “the desire of all nations shall come,” YLT “they have come to the desire of all the nations,” ASV “the precious things of all nations,” and BSB, WEB, and the NLT “treasure(s).” Strong’s defines the Hebrew chemdah as “delight” (KJV renderings: “desire, goodly, pleasant, precious”).", ["Haggai 2:7"], tn("Haggai 2:7", "Strong’s H2532 (chemdah): “delight”; KJV renderings “desire, goodly, pleasant, precious”", r"desire|precious|treasure", kind="range", witnesses=["KJV", "ASV", "YLT", "BSB"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "The book of Esther never mentions God or prayer.", ["Esther 1-10"], {}),
        ('says', "Esther asks the Jews of Susa to fast for her for three days before she goes to the king.", ["Esther 4:16"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud records Rabbi Akiva’s view that “the book of Esther was said with the inspiration of the Divine Spirit,” and similar statements by other sages.", ["Esther 2:15", "Esther 2:22"], trad("Jewish", "Babylonian Talmud, Megillah 7a", SEF("Megillah.7a"), "Rabbi Akiva says: The book of Esther was said with the inspiration of the Divine Spirit, as it is stated: “And Esther obtained favor in the sight of all those who looked upon her” (Esther 2:15)")),
      ('trad', "The Mishnah describes Levite musicians in the Temple standing on fifteen stairs “corresponding to the fifteen Songs of the Ascents in Psalms.”", ["Psalm 120:1", "Psalm 134:1"], trad("Jewish", "Mishnah Sukkah 5:4", SEF("Mishnah_Sukkah.5.4"), "The musicians would stand on the fifteen stairs that descend from the Israelites’ courtyard to the Women’s Courtyard, corresponding to the fifteen Songs of the Ascents in Psalms")),
      ('trad', "The Mishnah records that hallel is recited at the Passover meal, with Beit Shammai and Beit Hillel differing on whether the first part ends at Psalm 113:9 or Psalm 114:8.", ["Psalm 113:9", "Psalm 114:8"], trad("Jewish", "Mishnah Pesachim 10:6", SEF("Mishnah_Pesachim.10.6"), "Until where does one recite hallel ? Beit Shammai say: Until “Who makes the barren woman dwell in her house as a joyful mother of children, halleluya ” (Psalms 113:9). And Beit Hillel say: Until “Who turned the rock into a pool of water")),
      ('trad', "The Catechism names Esther among the holy women who “kept alive the hope of Israel’s salvation.”", ["Esther 4:14"], trad("Catholic", "Catechism of the Catholic Church §64", CCC("G"), "Such holy women as Sarah, Rebecca, Rachel, Miriam, Deborah, Hannah, Judith and Esther kept alive the hope of Israel's salvation")),
      ('trad', "The Orthodox Church in America’s catechetical text says Zechariah is famous for the oracle of the Savior-King riding on an ass, which referred to Christ’s entry into Jerusalem on Palm Sunday.", ["Zechariah 9:9"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "Zechariah is famous for the oracle of the appearance of the Savior-King, “triumphant and victorious as he is, humble and riding on an ass . . .” (9.9) which referred to Christ’s triumphal entry into Jerusalem on Palm Sunday")),
      ('trad', "The Thirty-Nine Articles list “The Book of Esther” among the canonical books, and “The rest of the Book of Esther” among the books read for example of life but not used to establish doctrine. [The Greek additions to Esther are deuterocanonical.]", ["Esther 10:3"], trad("Anglican", "Thirty-Nine Articles, Article VI", ART39, "The Book of Esther … The rest of the Book of Esther")),
      ('trad', "The Westminster Confession lists Ezra, Nehemiah, and Esther among the books “given by inspiration of God to be the rule of faith and life.”", ["Ezra 1:1", "Esther 1:1"], trad("Reformed / Presbyterian", "Westminster Confession of Faith 1.2", WCF, "Ezra … Nehemiah … Esther … All which are given by inspiration of God to be the rule of faith and life")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['messiah'],
    'items': [
      ('says', 'Matthew says Jesus’ entry into Jerusalem on a donkey fulfilled the prophet’s words, “Your King comes to you, gentle and riding on a donkey.”', ["Matthew 21:1-2", "Matthew 21:4-5", "Matthew 21:7", "Zechariah 9:9"], {'v': ('PARTIAL', 'Jesus and Jerusalem are named in 21:1-2 and 21:7, which were not cited; added.')}),
      ('says', "Jesus quotes Psalm 118: “The stone the builders rejected has become the cornerstone.”", ["Matthew 21:42", "Psalm 118:22"], {}),
      ('says', 'John’s account of the crucifixion quotes another Scripture: “They will look on the One they have pierced.”', ["John 19:34", "John 19:37", "Zechariah 12:10"], {'v': ('PARTIAL', 'John does not name Zechariah; reworded and added 19:34.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Mordecai asks whether Esther came to her position “for such a time as this” (Esther 4:14). Where might you be placed for such a time?", ["Esther 4:14"], {}),
      ('q', "For a group: Older people weep while others shout for joy at the new foundation (Ezra 3:12-13). How can a community hold grief and joy together?", ["Ezra 3:12-13"], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e5-5
{ 'id': 'e5-5', 'ref': 'Ezra 7–10; Nehemiah 1–13; Malachi', 'scope': ['Ezra 7-10', 'Nehemiah 1-13', 'Malachi 1-4', 'Psalm 119', 'Psalm 146-150'], 'levels': {
  'observe': {
    'items': [
      ('says', "Ezra, a scribe skilled in the Law of Moses, comes up from Babylon.", ["Ezra 7:6"], {}),
      ('says', "Hearing that the people have intermarried with the peoples of the land, Ezra tears his garments and prays in confession at the evening sacrifice.", ["Ezra 9:1-3", "Ezra 9:5-6"], {}),
      ('says', "Nehemiah, the king’s cupbearer, weeps and prays when he hears that the wall of Jerusalem is broken down.", ["Nehemiah 1:3-4", "Nehemiah 1:11"], {}),
      ('says', 'Laborers carrying materials work with one hand and hold a weapon with the other.', ["Nehemiah 4:17"], {'v': ('PARTIAL', 'Matched to the text.')}),
      ('says', "The wall is completed in fifty-two days.", ["Nehemiah 6:15"], {}),
      ('says', "Ezra reads the Book of the Law aloud from daybreak until noon, and the people weep as they hear it.", ["Nehemiah 8:3", "Nehemiah 8:9"], {}),
      ('says', 'Early in Malachi the LORD says, “I have loved you.”', ["Malachi 1:2"], {'v': ('PARTIAL', '1:2 is not the opening verse (1:1 is the heading).')}),
      ('says', "Through Malachi the LORD tells the people to bring the whole tithe into the storehouse and test Him.", ["Malachi 3:10"], {}),
      ('says', 'Near its close Malachi gives the promise: I will send you Elijah the prophet before the great and awesome (WEB “terrible”) Day of the LORD.', ["Malachi 4:5"], {'v': ('PARTIAL', '“Dreadful” is KJV; matched to BSB and gave WEB.')}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Nehemiah repeatedly prays short prayers asking God to remember him favorably.', ["Nehemiah 5:19", "Nehemiah 13:31"], {'v': ('PARTIAL', '“For good” is not BSB’s wording.')}),
        ('says', "Psalm 119 says, “Your word is a lamp to my feet and a light to my path.”", ["Psalm 119:105"], {}),
        ('says', "Psalms 146 through 150 each begin and end with “Hallelujah!” (WEB “Praise Yah!”, once “Praise Yahweh!”).", ["Psalm 146:1", "Psalm 146:10", "Psalm 147:1", "Psalm 147:20", "Psalm 148:1", "Psalm 148:14", "Psalm 149:1", "Psalm 149:9", "Psalm 150:1", "Psalm 150:6"], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', "The readers of the Law explain it so that the people can understand what is read.", ["Nehemiah 8:8"], {}),
      ('says', "Nehemiah tells the people not to grieve, “for the joy of the LORD is your strength.”", ["Nehemiah 8:10"], {}),
      ('says', "Through Malachi the LORD says He will send His messenger, who will prepare the way before Him.", ["Malachi 3:1"], {}),
      ('says', "Through Malachi the LORD says, “I, the LORD, do not change.”", ["Malachi 3:6"], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', "In Ezra 7:10 KJV and YLT say Ezra “prepared his heart,” and ASV, BSB, and WEB “set his heart,” to seek the law of the LORD; the NLT reads “Ezra had determined.” The Hebrew word is levav, which Strong’s defines as “the heart (as the most interior organ).”", ["Ezra 7:10"], tn("Ezra 7:10", "Strong’s H3824 (levav): “the heart (as the most interior organ)”", r"\bheart\b", witnesses=["KJV", "ASV", "YLT", "BSB"])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', "Ezra 7–10 never mentions Nehemiah, and Nehemiah 1–7 never mentions Ezra; the two are named together in Nehemiah 8:9.", ["Ezra 7-10", "Nehemiah 1-7", "Nehemiah 8:9"], {}),
        ('says', "Nehemiah 8 says the people found written in the Law that they should live in booths during the feast of the seventh month.", ["Nehemiah 8:14"], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', "The Talmud cites the teaching of Rabbi Yosei that “Ezra was suitable, given his greatness, for the Torah to be given by him to the Jewish people, had Moses not come first.”", ["Ezra 7:6"], trad("Jewish", "Babylonian Talmud, Sanhedrin 21b", SEF("Sanhedrin.21b"), "Rabbi Yosei says: Ezra was suitable, given his greatness, for the Torah to be given by him to the Jewish people, had Moses not come first and received the Torah already")),
      ('trad', "A baraita quoted in the Talmud says that “after the last prophets Haggai, Zechariah, and Malachi died, the Divine Spirit of prophetic revelation departed from the Jewish people.”", ["Malachi 1:1"], trad("Jewish", "Babylonian Talmud, Yoma 9b", SEF("Yoma.9b"), "After the last prophets Haggai, Zechariah, and Malachi died, the Divine Spirit of prophetic revelation departed from the Jewish people")),
      ('trad', "The Mishnah records differing views of what Elijah will come to do; the Sages say he will come “to make peace in the world,” citing Malachi.", ["Malachi 4:5-6"], trad("Jewish", "Mishnah Eduyot 8:7", SEF("Mishnah_Eduyot.8.7"), "And the Sages say: neither to put away nor to bring near, but to make peace in the world, for it is said, “Behold I send to you El")),
      ('trad', "The Orthodox Church in America’s catechetical text calls Malachi “ferocious against the sins of the priests” and “the last of the prophets before John the Baptist whose coming he foretells.”", ["Malachi 1:6", "Malachi 3:1"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “Prophets”", OCA_P, "Malachi, who is ferocious against the sins of the priests, is the last of the prophets before John the Baptist whose coming he foretells")),
      ('trad', "The same source says the books of Ezra and Nehemiah tell of the resettlement of the Jews and the rebuilding and reopening of the temple in Jerusalem.", ["Ezra 7:27", "Nehemiah 12:27"], trad("Eastern Orthodox", "OCA, The Orthodox Faith, Vol. I: “History”", OCA_H, "The books of Ezra and Nehemiah tell of the resettlement of the Jews, and of the rebuilding and the reopening of the temple in Jerusalem")),
      ('trad', "The Catechism says the psalms “were gradually collected into the five books of the Psalter (or ‘Praises’), the masterwork of prayer in the Old Testament.”", ["Psalm 150:6"], trad("Catholic", "Catechism of the Catholic Church §2585", CCC("91"), "Thus the psalms were gradually collected into the five books of the Psalter (or \"Praises\"), the masterwork of prayer in the Old Testament")),
      ('trad', "The Westminster Confession counts “the reading of the Scriptures with godly fear” and the “conscionable hearing of the Word … with understanding” among the parts of religious worship.", ["Nehemiah 8:8"], trad("Reformed / Presbyterian", "Westminster Confession of Faith 21.5", WCF, "The reading of the Scriptures with godly fear, the sound preaching and conscionable hearing of the Word, in obedience unto God, with understanding")),
    ],
    'deeper': []},
  'connect': {
    'threads': ['prophets'],
    'items': [
      ('says', 'Jesus says John the Baptist is the one of whom it is written, “Behold, I will send My messenger ahead of You.”', ["Matthew 11:7", "Matthew 11:10", "Malachi 3:1"], {'v': ('PARTIAL', '11:10 does not name Jesus or John; added 11:7.')}),
      ('says', 'Jesus says that if they are willing to accept it, John is the Elijah who was to come.', ["Matthew 11:7", "Matthew 11:13-14"], {'v': ('PARTIAL', 'Jesus and John are named in 11:7 and 11:13, which were not cited; added.')}),
      ('says', "The angel tells Zechariah that John will go before the Lord in the spirit and power of Elijah, to turn the hearts of the fathers to their children.", ["Luke 1:13", "Luke 1:17", "Malachi 4:6"], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', "Nehemiah prays to God before answering the king (Nehemiah 2:4-5). What would a quick prayer before a hard conversation look like for you?", ["Nehemiah 2:4-5"], {}),
      ('q', "For a group: The people weep when they hear the Law, and are told the day is holy and not for grief (Nehemiah 8:9-10). How do conviction and joy belong together?", ["Nehemiah 8:9-10"], {}),
    ],
    'deeper': []},
}},
]

# ---------------------------------------------------------------- verification records (log only; not shown on the page)
CUT = []
ABSENCE = [
  ('e5-1.understand.d2.1', 'Lamentations 1–5 never names Jeremiah or any author', ['Lamentations 1-5'], r'Jeremiah', []),
  ('e5-2.understand.d2.1', 'Ezekiel 1 never uses the word “cherub/cherubim”', ['Ezekiel 1'], r'cherub', []),
  ('e5-2.understand.d2.2', 'Joel 1–3 names no king and no reign', ['Joel 1-3'], r'\bking\b|\breign|in the days of (?!your)', []),
  ('e5-3.understand.d2.1', 'Daniel 1–12 uses “prophet(s)” only of Jeremiah and “Your servants the prophets”', ['Daniel 1-12'], r'\bprophets?\b', ['Daniel 9:2', 'Daniel 9:6', 'Daniel 9:10']),
  ('e5-4.understand.d2.1', 'Esther 1–10 never mentions God, the LORD, or prayer', ['Esther 1-10'], r'\bGod\b|\bLORD\b|Yahweh|\bpray', []),
  ('e5-5.understand.d2.1', 'Ezra 7–10 never mentions Nehemiah', ['Ezra 7-10'], r'Nehemiah', []),
  ('e5-5.understand.d2.1', 'Nehemiah 1–7 never mentions Ezra', ['Nehemiah 1-7'], r'\bEzra\b', []),
]
TN_REVIEW = [
  ('Habakkuk 2:4', 'emunah — “faith” / “stedfastness” / NLT “faithfulness to God”', 'kept', 'Range note; KJV/ASV/BSB “faith,” YLT “stedfastness.”'),
  ('Ezekiel 37:9', 'ruach — “wind” / “breath” / “Spirit”', 'kept', 'Range note; one Hebrew word rendered three ways across witnesses.'),
  ('Joel 2:28', 'basar — “all flesh” / NLT “all people”', 'kept', 'KJV, ASV, YLT (and WEB) keep “flesh.”'),
  ('Daniel 9:25', 'mashiach — “Messiah” / “anointed one”', 'kept', 'KJV, YLT, BSB “Messiah”; ASV and WEB “anointed one.”'),
  ('Zechariah 9:9', 'ani — “lowly” / “afflicted” / “humble”', 'kept', 'Range note; witnesses divide three ways.'),
  ('Haggai 2:7', 'chemdah — “desire” / “precious things” / “treasure”', 'kept', 'Range note; KJV/YLT “desire” vs ASV/BSB/WEB.'),
  ('Ezra 7:10', 'levav — “prepared/set his heart” / NLT “determined”', 'kept', 'All literal witnesses keep “heart.”'),
  ('Daniel 3:25', 'bar elahin — “a son of the gods” / KJV “the Son of God”', 'dropped', 'Aramaic interlinear carries no Strong’s numbers, so criterion (a) cannot be met; kept as a plain “says” item in the care section.'),
  ('Lamentations 3:22', 'chesed — “loving devotion” / “mercies” / “lovingkindness”', 'dropped', 'Held back: needs a fuller lexicon than Strong’s (standard, section 5).'),
]
COVERAGE_NOTE = ('Every Era 5 block has Catholic (CCC), Eastern Orthodox (OCA catechetical text) and Jewish (Mishnah or Talmud via Sefaria) statements. '
  'Protestant coverage: Lutheran (Formula of Concord SD XI) in e5-2; Lutheran (Apology IV), Anglican (Article VI) and Reformed (WCF 1.3) in e5-3; Anglican (Article VI) and Reformed (WCF 1.2) in e5-4; Reformed (WCF 21.5) in e5-5. '
  'Block e5-1 (Habakkuk, the fall of Jerusalem, Lamentations) has no Protestant statement because no confession text found speaks directly to these passages, and none was paraphrased. '
  'The deuterocanonical additions to Daniel and Esther are tagged as such wherever mentioned; Article VI and WCF 1.3 are quoted only for how each tradition classifies them.')
