# Era 2 (Exodus & Promised Land) Go Deeper content. Verification log: docs/verification/era-2-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
ERA_ID = 'era-2'; ERA_TITLE = 'Era 2 (Exodus & Promised Land)'; WITNESS_NOTE = OT_WITNESSES
BLOCKS = [
# ---------------------------------------------------------------- e2-1
{ 'id': 'e2-1', 'ref': 'Exodus 1–40', 'scope': ['Exodus 1-40'], 'levels': {
  'observe': {
    'items': [
      ('says', 'A new king over Egypt, who did not know Joseph, puts the Israelites to forced labor.', ['Exodus 1:8-11'], {}),
      ('says', 'God speaks to Moses from a bush that burns without being consumed and sends him to bring the Israelites out of Egypt.', ['Exodus 3:2-10'], {}),
      ('says', 'When Moses asks God’s name, God answers, “I AM WHO I AM.”', ['Exodus 3:13-14'], {}),
      ('says', 'On the night of the Passover the LORD strikes down the firstborn of Egypt and passes over the houses marked with blood.', ['Exodus 12:12-13', 'Exodus 12:29'], {'v': ('PARTIAL', 'Draft said “the lamb’s blood”; the cited verses mention blood on the houses but not the lamb (12:7 is not cited). Narrowed.')}),
      ('says', 'Israel crosses the sea on dry ground, and the returning waters cover Pharaoh’s army.', ['Exodus 14:21-22', 'Exodus 14:28'], {}),
      ('says', 'At Sinai God speaks the commandments, beginning, “I am the LORD your God, who brought you out of the land of Egypt.” Exodus later calls them the ten commandments.', ['Exodus 20:1-3', 'Exodus 34:28'], {}),
      ('says', 'While Moses is on the mountain, the people ask Aaron for gods, and he makes a golden calf.', ['Exodus 32:1-4'], {}),
      ('says', 'When the tabernacle is set up, the cloud covers the tent of meeting and the glory of the LORD fills it.', ['Exodus 40:17', 'Exodus 40:34'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Exodus says both that the LORD will harden Pharaoh’s heart and that Pharaoh hardened his own heart.', ['Exodus 7:3', 'Exodus 8:15'], {}),
        ('says', 'The bread from heaven, called manna, comes six days a week: twice as much on the sixth day and none on the seventh, the Sabbath.', ["Exodus 16:4-5", "Exodus 16:26", "Exodus 16:31"], {'v': ('PARTIAL', 'The word “manna” was not in the cited verses; added Exodus 16:31, which names it, and matched “twice as much” to the text.')}),
        ('says', 'After the golden calf, the LORD passes before Moses proclaiming himself gracious and slow to anger.', ['Exodus 34:6-7'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'God tells Moses he is the God of Abraham, Isaac, and Jacob and that he has heard his people’s cry, tying Exodus back to Genesis.', ['Exodus 3:6-7'], {}),
      ('says', 'The Passover is to be kept as a lasting ordinance, and when children ask what it means, parents are to explain it.', ['Exodus 12:14', 'Exodus 12:26-27'], {}),
      ('says', 'At Sinai God calls Israel to be “a kingdom of priests and a holy nation.”', ['Exodus 19:5-6'], {}),
      ('says', 'Moses sprinkles blood on the people and calls it “the blood of the covenant.”', ['Exodus 24:8'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'Where the NLT says “You must not misuse the name of the LORD,” KJV, ASV, and BSB read “take the name of the LORD … in vain,” and YLT “take up the name … for a vain thing.” The Hebrew pairs a verb for lifting or carrying with a noun Strong’s defines as uselessness or vanity.', ['Exodus 20:7'], tn('Exodus 20:7', 'Strong’s H5375 (nasa): “to lift … carry”; H7723 (shav): “evil (as destructive) … uselessness … vain, vanity”', r'\bvain', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'The NLT’s “You must not murder” matches YLT, BSB, and WEB; the KJV and ASV read “Thou shalt not kill.” Strong’s defines the Hebrew verb as killing a human being, “especially to murder.”', ['Exodus 20:13'], tn('Exodus 20:13', 'Strong’s H7523 (ratsach): “properly, to dash in pieces, i.e. kill (a human being), especially to murder”', r'murder', kind='range', witnesses=['YLT', 'BSB'])),
        ('tn', 'Where the NLT speaks of the Ark’s cover as “the place of atonement,” KJV, ASV, and BSB say “mercy seat” and YLT “mercy-seat.” Strong’s defines the Hebrew word as the lid of the sacred Ark. Hebrews 9:5 refers to the same object.', ['Exodus 25:17', 'Hebrews 9:5'], tn('Exodus 25:17', 'Strong’s H3727 (kapporeth): “a lid (used only of the cover of the sacred Ark)”', r'mercy.?seat', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'Exodus never gives the personal name of the Pharaoh of the oppression or of the exodus; he is called only Pharaoh or the king of Egypt.', ['Exodus 1:8', 'Exodus 5:1-2'], {}),
        ('says', 'Numbers to compare: Exodus counts about 600,000 men on foot, besides children, and gives 430 years for Israel’s stay in Egypt.', ['Exodus 12:37', 'Exodus 12:40'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that in revealing the name YHWH (“I AM WHO I AM”) God says who he is, and that the name is mysterious “just as God is mystery.”', ['Exodus 3:14'], trad('Catholic', 'Catechism of the Catholic Church §206', CCC('16'), 'In revealing his mysterious name, YHWH … God says who he is and by what name he is to be called. This divine name is mysterious just as God is mystery.')),
      ('trad', 'The Catechism teaches that by celebrating the Last Supper during the Passover meal, Jesus gave the Jewish Passover its definitive meaning.', ['Exodus 12:1-14', 'Luke 22:15-20'], trad('Catholic', 'Catechism of the Catholic Church §1340', CCC('3Z'), 'By celebrating the Last Supper with his apostles in the course of the Passover meal, Jesus gave the Jewish Passover its definitive meaning.')),
      ('trad', 'The Mishnah records Rabban Gamliel’s teaching that whoever has not spoken of three things at Passover—the Passover lamb, matzah, and bitter herbs—has not fulfilled the obligation, and it explains each from Exodus.', ['Exodus 12:27', 'Exodus 12:39', 'Exodus 1:14'], trad('Jewish', 'Mishnah Pesachim 10:5', SEF('Mishnah_Pesachim.10.5'), 'Rabban Gamliel would say: Anyone who did not say these three matters on Passover has not fulfilled his obligation: The Paschal lamb, matza , and bitter herbs.')),
      ('trad', 'The Westminster Confession teaches that the moral law was delivered at Sinai in ten commandments on two tables: the first four about duty toward God, the other six about duty to others.', ['Exodus 20:1-17', 'Exodus 34:28'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 19.2', WCF, 'was delivered by God upon Mount Sinai, in ten commandments, and written in two tables: the first four commandments containing our duty towards God; and the other six, our duty to man.')),
      ('trad', 'Luther’s Small Catechism explains the First Commandment: “We should fear, love, and trust in God above all things.”', ['Exodus 20:3'], trad('Lutheran', 'Luther’s Small Catechism, The Ten Commandments', BOC + 'small-catechism/ten-commandments/', 'We should fear, love, and trust in God above all things.')),
      ('trad', 'The Orthodox Church in America’s catechetical text summarizes Exodus as the deliverance of Israel from slavery, the revelation of God’s name, the passover, and the gift of the Ten Commandments at Sinai.', ['Exodus 3:14', 'Exodus 20:1-17'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Law”', OCA + 'old-testament/law', 'The Book of Exodus relates the deliverance of the people of Israel by Moses from the slavery in Egypt')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'sacred-space'],
    'items': [
      ('says', 'Paul calls Christ “our Passover” who has been sacrificed.', ['1 Corinthians 5:7'], {}),
      ('says', 'At the Last Supper Jesus speaks of his blood “of the covenant,” poured out for many.', ['Matthew 26:27-28', 'Exodus 24:8'], {}),
      ('says', 'Jesus says it was not Moses who gave the bread from heaven, but his Father who gives the true bread from heaven.', ['John 6:31-32'], {}),
      ('says', 'Hebrews calls the place where the priests served “a copy and shadow” of what is in heaven, citing the pattern shown to Moses.', ['Hebrews 8:5', 'Exodus 25:40'], {}),
      ('says', 'Peter applies Sinai language to believers: “a royal priesthood, a holy nation.”', ['1 Peter 2:9', 'Exodus 19:6'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'God names the rescue before he gives the commands (Exodus 20:2). How does that order shape the way you hear the commandments?', ['Exodus 20:1-3'], {}),
      ('q', 'For a group: The people grow impatient while Moses delays on the mountain (Exodus 32:1). What makes waiting on God hard, and what did they put in its place?', ['Exodus 32:1-6'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e2-2
{ 'id': 'e2-2', 'ref': 'Leviticus 1–27', 'scope': ['Leviticus 1-27'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Leviticus opens with the LORD calling to Moses from the tent of meeting and giving instructions for offerings.', ['Leviticus 1:1-2'], {}),
      ('says', 'Moses consecrates Aaron and his sons, sprinkling them and their garments with anointing oil and blood.', ['Leviticus 8:1-2', 'Leviticus 8:30'], {'v': ('PARTIAL', '“Ordains … as priests” went beyond the cited verses, which speak of consecrating. Narrowed to 8:30.')}),
      ('says', 'Nadab and Abihu offer fire before the LORD that he had not commanded, and fire comes out from the LORD and consumes them.', ['Leviticus 10:1-2'], {}),
      ('says', 'Chapter 11 distinguishes clean from unclean animals for eating.', ['Leviticus 11:46-47'], {}),
      ('says', 'On the Day of Atonement Aaron confesses Israel’s iniquities over a live goat and sends it into the wilderness, and atonement is made to cleanse the people.', ['Leviticus 16:21-22', 'Leviticus 16:29-30', 'Leviticus 23:27'], {}),
      ('says', 'God says, “Be holy, because I am holy.”', ['Leviticus 11:44', 'Leviticus 19:2'], {}),
      ('says', 'Israel is told to love their neighbor as themselves, and to love the foreigner living among them as themselves.', ['Leviticus 19:18', 'Leviticus 19:34'], {}),
      ('says', 'Every fiftieth year is a Jubilee, when liberty is proclaimed and each person returns to his property and his family.', ['Leviticus 25:10'], {}),
      ('says', 'Chapter 26 sets out blessings for obeying the commands and consequences for refusing them.', ['Leviticus 26:3-4', 'Leviticus 26:14-16'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Leviticus gives the reason for not eating blood: the life of the creature is in the blood, and God has given it on the altar to make atonement.', ['Leviticus 17:11'], {}),
        ('says', 'In chapter 19, commands about the poor, the deaf, the blind, and honest weights are followed again and again by “I am the LORD.”', ['Leviticus 19:9-10', 'Leviticus 19:14', 'Leviticus 19:35-36'], {}),
        ('says', 'Chapter 23 lists appointed times, including the Sabbath, the Passover, the Day of Atonement, and a seven-day feast in the seventh month when Israel lives in booths.', ['Leviticus 23:3', 'Leviticus 23:5', 'Leviticus 23:27', 'Leviticus 23:34', 'Leviticus 23:42-43'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Jesus names “Love your neighbor as yourself” as the second great commandment, after loving God.', ['Matthew 22:37-40', 'Leviticus 19:18'], {}),
      ('says', 'Peter quotes Leviticus: “Be holy, because I am holy.”', ['1 Peter 1:15-16'], {}),
      ('says', 'Hebrews says only the high priest entered the second room, once a year, and never without blood.', ['Hebrews 9:7'], {'v': ('PARTIAL', 'Draft said “inner room”; BSB says “second room” and WEB “the second.” Aligned.')}),
      ('says', 'The booths of the seventh-month feast are explained as a reminder that God made Israel live in booths when he brought them out of Egypt.', ['Leviticus 23:42-43'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Leviticus 2:1 the KJV’s “meat offering” does not mean an offering of meat: the offering is of fine flour. “Meat” is an older English word for food in general. ASV reads “meal-offering,” BSB “grain offering,” and YLT “present.”', ['Leviticus 2:1'], tn('Leviticus 2:1', 'Strong’s H4503 (minchah): “a donation; euphemistically, tribute; specifically a sacrificial offering (usually bloodless and voluntary)”', r'meal|grain|present', kind='archaic-english', witnesses=['ASV', 'YLT', 'BSB'])),
        ('tn', 'In Leviticus 16:8 the KJV, BSB, and WEB say “scapegoat,” the ASV keeps the Hebrew word “Azazel,” and YLT reads “a goat of departure”; the NLT speaks of “the wilderness of Azazel.” Strong’s explains the word as “goat of departure; the scapegoat.”', ['Leviticus 16:8', 'Leviticus 16:10'], tn('Leviticus 16:8', 'Strong’s H5799 (azazel): “goat of departure; the scapegoat”', r'Azazel|departure', kind='range', witnesses=['ASV', 'YLT', 'BSB'])),
        ('tn', 'Leviticus 17:11 uses the Hebrew nephesh twice. KJV, ASV, YLT, and BSB render it “life” (“the life of the flesh is in the blood”) and then “souls” (“atonement for your souls”), showing the word’s range from life to person or self.', ['Leviticus 17:11'], tn('Leviticus 17:11', 'Strong’s H5315 (nephesh): “properly, a breathing creature … used very widely in a literal, accommodated or figurative sense”', r'\bsouls?\b', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent', 'items': [
        ('silent', 'Leviticus 10 does not state why Nadab and Abihu offered the fire; it says only that the LORD had not commanded it.', ['Leviticus 10:1-3'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The United Methodist Articles of Religion teach that the law given through Moses about ceremonies and rites does not bind Christians, but that no Christian is free from obeying the commandments called moral.', ['Leviticus 1:1-2', 'Leviticus 19:18'], trad('Methodist', 'United Methodist Articles of Religion, Article VI', 'https://www.umc.org/en/content/articles-of-religion', 'Although the law given from God by Moses as touching ceremonies and rites doth not bind Christians … yet notwithstanding, no Christian whatsoever is free from the obedience of the commandments which are called moral.', **{'snote': 'Fetched with WebFetch on 2026-12-09; direct curl requests to umc.org return HTTP 403, so the excerpt was matched against that fetched copy.'})),
      ('trad', 'The Catechism recalls that the high priest invoked the name of the Savior God once a year, in atonement for Israel’s sins, after sprinkling the mercy seat in the Holy of Holies with the sacrificial blood.', ['Leviticus 16:14-15', 'Leviticus 16:34'], trad('Catholic', 'Catechism of the Catholic Church §433', CCC('1E'), 'The name of the Saviour God was invoked only once in the year by the high priest in atonement for the sins of Israel, after he had sprinkled the mercy seat in the Holy of Holies with the sacrificial blood.')),
      ('trad', 'The Talmud records that on Yom Kippur the synagogue reading is the portion beginning “After the death” (Leviticus 16), with a prophetic reading from Isaiah on fasting and repentance.', ['Leviticus 16:1-34', 'Isaiah 58:5-7'], trad('Jewish', 'Babylonian Talmud, Megillah 31a', SEF('Megillah.31a'), 'On Yom Kippur they read the portion of “After the death” (Leviticus 16) , and they read as the haftara the portion of “For thus says the High and Lofty One” (Isaiah 57:14–58:14), which deals with fasting and repentance.')),
      ('trad', 'The Mishnah teaches that Yom Kippur atones for transgressions between a person and God, but not for those between people until the wronged person has been appeased.', ['Leviticus 16:30'], trad('Jewish', 'Mishnah Yoma 8:9', SEF('Mishnah_Yoma.8.9'), 'for transgressions between a person and God, Yom Kippur atones; however, for transgressions between a person and another, Yom Kippur does not atone until he appeases the other')),
      ('trad', 'The Westminster Confession teaches that God gave Israel ceremonial laws that prefigured Christ, and that these ceremonial laws are now abrogated under the new testament.', ['Leviticus 1:1-9', 'Hebrews 10:1'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 19.3', WCF, 'ceremonial laws, containing several typical ordinances, partly of worship, prefiguring Christ … All which ceremonial laws are now abrogated, under the new testament.')),
      ('trad', 'The Thirty-Nine Articles teach that the ceremonies and rites of the Law given by Moses do not bind Christians, yet no Christian is free from obeying the moral commandments.', ['Leviticus 19:18', 'Leviticus 11:46-47'], trad('Anglican', 'Thirty-Nine Articles, Article VII', ART39, 'Although the Law given from God by Moses, as touching Ceremonies and Rites, do not bind Christian men … yet notwithstanding, no Christian man whatsoever is free from the obedience of the Commandments which are called Moral.')),
      ('trad', 'The Orthodox Church in America’s catechetical text describes Leviticus as a book of laws mainly about the priestly and ritual offices carried out by men of the tribe of Levi.', ['Leviticus 8:1-2'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Law”', OCA + 'old-testament/law', 'The Book of Leviticus is a further book of laws, primarily concerned with the priestly and ritual offices of the people which were conducted by men taken from the tribe of Levi.')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['sacred-space', 'covenants'],
    'items': [
      ('says', 'Hebrews says that Christ entered the holy place once for all by his own blood, not by the blood of goats and calves.', ['Hebrews 9:11-12'], {}),
      ('says', 'Hebrews also says it is impossible for the blood of bulls and goats to take away sins.', ['Hebrews 10:4'], {}),
      ('says', 'Mark comments that Jesus’ teaching about what defiles a person made all foods clean.', ['Mark 7:18-19'], {}),
      ('says', 'In Peter’s vision a voice tells him not to call impure what God has made clean.', ['Acts 10:13-15'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Leviticus ties holiness to ordinary matters: leaving the edges of the harvest, honest weights, care for the deaf and blind. Where does holiness touch your ordinary week?', ['Leviticus 19:9-10', 'Leviticus 19:14', 'Leviticus 19:35-36'], {}),
      ('q', 'For a group: Leviticus asks Israel to love both the neighbor and the foreigner “as yourself.” Who counts as a neighbor in your setting? Compare the question put to Jesus in Luke 10:29.', ['Leviticus 19:18', 'Leviticus 19:34', 'Luke 10:29'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e2-3
{ 'id': 'e2-3', 'ref': 'Numbers 1–14 + Psalm 90', 'scope': ['Numbers 1-14', 'Psalm 90'], 'levels': {
  'observe': {
    'items': [
      ('says', 'In the wilderness of Sinai, Moses is told to count the men twenty years old and older who are able to serve in Israel’s army.', ['Numbers 1:1-3'], {}),
      ('says', 'The Levites are not counted with the other tribes; they are put in charge of the tabernacle.', ['Numbers 1:47-50'], {}),
      ('says', 'God gives Aaron a blessing for Israel: “The LORD bless you and keep you …”', ['Numbers 6:22-26'], {}),
      ('says', 'When the cloud lifts from the tabernacle, Israel sets out; where it settles, they camp.', ['Numbers 9:17-18'], {}),
      ('says', 'The people weep for meat and complain about the manna; God sends quail, along with a plague.', ['Numbers 11:4-6', 'Numbers 11:31-33'], {}),
      ('says', 'When Miriam and Aaron speak against Moses, God says he speaks with Moses plainly, not in riddles.', ['Numbers 12:1-2', 'Numbers 12:8'], {}),
      ('says', 'The men who scouted Canaan with Caleb say Israel cannot go up against its people; Caleb and Joshua urge the people not to fear.', ["Numbers 13:30-32", "Numbers 14:6-9"], {'v': ('PARTIAL', '“Twelve” and “ten” are not stated in the cited verses (ten is an inference). Narrowed to what 13:30–32 says.')}),
      ('says', 'Because the people grumble against him, God says that all those counted, twenty years and older, will die in the wilderness except Caleb and Joshua, and that their children will be in the wilderness forty years.', ['Numbers 14:29-30', 'Numbers 14:33-34'], {'v': ('PARTIAL', 'Draft said “because the people refuse”; 14:29 gives grumbling as the reason. “Wander” matched WEB only; narrowed to “be in the wilderness.”')}),
      ('says', 'Psalm 90, titled a prayer of Moses, sets God’s everlasting nature beside the shortness of human life.', ['Psalm 90:1-2', 'Psalm 90:10'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Moses intercedes for the people by repeating the LORD’s own words that he is slow to anger and forgives iniquity.', ['Numbers 14:17-19', 'Exodus 34:6-7'], {}),
        ('says', 'When two men prophesy in the camp, Moses says he wishes all the LORD’s people were prophets.', ['Numbers 11:26-29'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Hebrews says those who came out of Egypt with Moses could not enter God’s rest because of unbelief.', ['Hebrews 3:16-19'], {'v': ('PARTIAL', '“Uses … as a warning” characterizes the passage; narrowed to what 3:16–19 states.')}),
      ('says', 'Paul says these events happened as examples and were written down as warnings, and he names grumbling.', ['1 Corinthians 10:6', '1 Corinthians 10:10-11'], {}),
      ('says', 'Psalm 95 recalls the testing in the wilderness and the forty years, and Hebrews quotes it.', ['Psalm 95:8-11', 'Hebrews 3:7-11'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'Where the NLT says “grow in wisdom,” KJV, ASV, YLT, and BSB keep the Hebrew word “heart” (ASV and BSB: “a heart of wisdom”). Strong’s connects this word with lev, which it says is used figuratively for the feelings, the will, and even the intellect.', ['Psalm 90:12'], tn('Psalm 90:12', 'Strong’s H3824 (lebab): “the heart (as the most interior organ)”; H3820 (lev), which Strong’s lists as a form of it: “used (figuratively) very widely for the feelings, the will and even the intellect”', r'\bheart', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Numbers to compare', 'items': [
        ('says', 'The census total in Numbers 1 is 603,550, the same figure given in Exodus 38 for those counted.', ['Numbers 1:46', 'Exodus 38:26'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Mishnah teaches that on the Ninth of Av it was decreed that the ancestors would die in the wilderness and not enter the land; the same date is remembered for the destruction of both Temples.', ['Numbers 14:29-35'], trad('Jewish', 'Mishnah Taanit 4:6', SEF('Mishnah_Taanit.4.6'), 'On the Ninth of Av it was decreed upon our ancestors that they would all die in the wilderness and not enter Eretz Yisrael; and the Temple was destroyed the first time')),
      ('trad', 'The Mishnah describes how the priestly blessing was recited: outside the Temple as three blessings with the people answering “amen,” and in the Temple as one blessing.', ['Numbers 6:22-27'], trad('Jewish', 'Mishnah Sotah 7:6', SEF('Mishnah_Sotah.7.6'), 'How is the Priestly Benediction recited? In the country, i.e., outside the Temple, the priest recites the verses as three blessings, pausing between each verse while the people respond amen. And in the Temple, the priests recite all three verses as one blessing')),
      ('trad', 'The Catechism teaches that the manna in the desert prefigured the Eucharist, “the true bread from heaven.”', ['Numbers 11:6-9', 'John 6:32'], trad('Catholic', 'Catechism of the Catholic Church §1094', CCC('2X'), 'manna in the desert prefigured the Eucharist, "the true bread from heaven."')),
      ('trad', 'The Orthodox Church in America’s catechetical text describes Numbers as chiefly a census of the people, with laws and the story of Israel’s journey through the wilderness toward the promised land.', ['Numbers 1:1-3', 'Numbers 10:11-12'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Law”', OCA + 'old-testament/law', 'The Book of Numbers concerns itself primarily with a census of the people.')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['exile', 'sacred-space'],
    'items': [
      ('says', 'Jesus says that the ancestors ate manna in the wilderness and died, and calls himself the bread of life.', ['John 6:48-50'], {}),
      ('says', 'Numbers exempts only Caleb and Joshua from the sentence on those twenty years and older, and in Joshua 14 Caleb receives the land Moses promised him.', ['Numbers 14:30', 'Joshua 14:6-14'], {'v': ('PARTIAL', '“The two who urged trust” was a characterization; restated to what Numbers 14:30 and Joshua 14:6–14 say.')}),
      ('says', 'Hebrews speaks of a Sabbath rest that still remains for the people of God.', ['Hebrews 4:8-9'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Twelve men saw the same land; ten were afraid and two urged trust. What shaped the difference in what they concluded?', ['Numbers 13:27-33', 'Numbers 14:6-9'], {}),
      ('q', 'For a group: Psalm 90 asks God to teach us to number our days. What would change in your week if you prayed that seriously?', ['Psalm 90:10-12'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e2-4
{ 'id': 'e2-4', 'ref': 'Numbers 15–36', 'scope': ['Numbers 15-36'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Israel is told to put tassels on the corners of their garments so that, seeing them, they will remember the LORD’s commands.', ['Numbers 15:38-39'], {}),
      ('says', 'Korah, with Dathan and Abiram, rises against Moses and Aaron; the ground opens and swallows them.', ['Numbers 16:1-3', 'Numbers 16:31-33'], {}),
      ('says', 'Aaron’s staff sprouts, blossoms, and produces almonds.', ['Numbers 17:8'], {}),
      ('says', 'Told to speak to the rock, Moses strikes it twice; God says Moses and Aaron will not bring the assembly into the land.', ['Numbers 20:8-12'], {}),
      ('says', 'When anyone who has been bitten looks at the bronze snake Moses sets on a pole, that person lives.', ['Numbers 21:8-9'], {'v': ('PARTIAL', 'The snakes themselves are described in 21:6, which is not cited; narrowed to 21:8–9.')}),
      ('says', 'Balak, king of Moab, summons Balaam to curse Israel, but Balaam blesses them instead.', ['Numbers 22:4-6', 'Numbers 24:10'], {}),
      ('says', 'In an oracle Balaam says a star will come out of Jacob and a scepter will rise out of Israel.', ['Numbers 24:17'], {'v': ('PARTIAL', '“Last” is not supported: further oracles follow in 24:20–24. Cut.')}),
      ('says', 'In a second census, no one counted in the first remains except Caleb and Joshua.', ['Numbers 26:63-65'], {}),
      ('says', 'The daughters of Zelophehad ask for their father’s inheritance, and the LORD says their request is right.', ['Numbers 27:1-7'], {}),
      ('says', 'Joshua is commissioned before the congregation to succeed Moses.', ['Numbers 27:18-23'], {}),
      ('says', 'Cities of refuge are set apart where someone who kills a person unintentionally may flee.', ['Numbers 35:11-12'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Balaam’s donkey sees the angel of the LORD standing in the road before Balaam does.', ['Numbers 22:23', 'Numbers 22:31'], {}),
        ('says', 'Aaron dies on Mount Hor after his garments are put on his son Eleazar.', ["Numbers 20:25-28"], {'v': ('PARTIAL', 'Mount Hor is named in 20:25, not 20:28; widened the reference. “Priestly” garments was not stated; cut.')}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Jesus says that as Moses lifted up the serpent in the wilderness, the Son of Man must be lifted up.', ['John 3:14-15'], {}),
      ('says', 'King Hezekiah later breaks up the bronze snake Moses had made, called Nehushtan, because the Israelites had been burning incense to it.', ['2 Kings 18:4'], {'v': ('PARTIAL', '“Centuries” is not stated in the verse. Cut.')}),
      ('says', 'Numbers later blames Balaam’s advice for Israel’s unfaithfulness at Peor.', ['Numbers 31:16', 'Numbers 25:1-3'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Numbers 21:8 the KJV and ASV read “a fiery serpent” and YLT “a burning [serpent].” Strong’s defines the Hebrew saraph as “burning,” that is, poisonous, and also as a symbolic creature; the same word is rendered “seraphim” in Isaiah 6:2.', ['Numbers 21:8', 'Isaiah 6:2'], tn('Numbers 21:8', 'Strong’s H8314 (saraph): “burning, i.e. (figuratively) poisonous (serpent); specifically, a saraph or symbolical creature (from their copper color)”', r'fiery|burning', witnesses=['KJV', 'ASV', 'YLT'])),
        ('tn', 'In Numbers 22:6 the KJV’s “I wot” is older English for “I know.” ASV and BSB read “I know,” and YLT “I have known.”', ['Numbers 22:6'], tn('Numbers 22:6', 'Strong’s H3045 (yada): “to know”', r'\bknow|\bknown', kind='archaic-english', witnesses=['ASV', 'YLT', 'BSB'])),
        ('tn', 'In Numbers 22:22 the angel of the LORD stands in the road “for an adversary” against Balaam (KJV, ASV, YLT); BSB reads “to oppose him” and the NLT “to block his way.” The Hebrew word is satan, which Strong’s defines as “an opponent” and, with the article, as Satan. Here it describes the angel of the LORD, and it has no article.', ['Numbers 22:22'], tn('Numbers 22:22', 'Strong’s H7854 (satan): “an opponent; especially (with the article prefixed) Satan, the arch-enemy of good”', r'adversary', witnesses=['KJV', 'ASV', 'YLT'])),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that already in the Old Testament God ordained or permitted images that pointed to salvation by the incarnate Word, naming the bronze serpent among them.', ['Numbers 21:8-9'], trad('Catholic', 'Catechism of the Catholic Church §2130', CCC('7F'), 'already in the Old Testament, God ordained or permitted the making of images that pointed symbolically toward salvation by the incarnate Word: so it was with the bronze serpent')),
      ('trad', 'The Mishnah discusses the paragraphs of the daily Shema and explains that the paragraph on ritual fringes is placed last because that command applies only by day.', ['Numbers 15:37-41'], trad('Jewish', 'Mishnah Berakhot 2:2', SEF('Mishnah_Berakhot.2.2'), 'Why did VeHaya im Shamoa precede VaYomer ? Because the paragraph of VeHaya im Shamoa is practiced both by day and by night, while VaYomer , which discusses the mitzva of ritual fringes, is only practiced during the day.')),
      ('trad', 'The Talmud records a tradition that Moses wrote his own book, the portion of Balaam, and the book of Job.', ['Numbers 22:1-24:25'], trad('Jewish', 'Babylonian Talmud, Bava Batra 14b', SEF('Bava_Batra.14b'), 'Moses wrote his own book, i.e., the Torah, and the portion of Balaam in the Torah, and the book of Job.')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'kingdom'],
    'items': [
      ('says', 'Jude names Cain, Balaam, and Korah together as warnings.', ['Jude 1:11'], {}),
      ('says', 'Peter speaks of those who have followed the way of Balaam, who loved the wages of wrongdoing.', ['2 Peter 2:15'], {}),
      ('says', 'In Revelation’s message to the church in Pergamum, some are faulted for holding the teaching of Balaam, who taught Balak to put a stumbling block before Israel.', ["Revelation 2:12", "Revelation 2:14"], {'v': ('PARTIAL', 'The speaker is identified in 1:13–18, not in the cited verse; narrowed and added 2:12 for Pergamum.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Moses was told to speak to the rock and struck it instead. What does God’s response in Numbers 20:12 say about how leaders represent him?', ['Numbers 20:8-12'], {}),
      ('q', 'For a group: The daughters of Zelophehad bring a hard case, and the law is clarified. What does their request show about bringing difficult questions to God and to the community?', ['Numbers 27:1-7'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e2-5
{ 'id': 'e2-5', 'ref': 'Deuteronomy 1–34 + Psalm 91', 'scope': ['Deuteronomy 1-34', 'Psalm 91'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Moses speaks to all Israel beyond the Jordan, in the land of Moab.', ['Deuteronomy 1:1', 'Deuteronomy 1:5'], {}),
      ('says', 'Moses repeats the commandments of the covenant the LORD made at Horeb.', ['Deuteronomy 5:2', 'Deuteronomy 5:6-21'], {'v': ('PARTIAL', 'The phrase “Ten Commandments” is not in 5:2 or 5:6–21. Narrowed.')}),
      ('says', '“Hear, O Israel: The LORD our God, the LORD is one.” Israel is to love the LORD with all their heart, soul, and strength.', ['Deuteronomy 6:4-5'], {}),
      ('says', 'These words are to be on their hearts, taught to their children, and written on their doorposts and gates.', ['Deuteronomy 6:6-9'], {}),
      ('says', 'The LORD did not choose Israel because they were more numerous, but because he loved them and kept his oath to their fathers.', ['Deuteronomy 7:7-8'], {}),
      ('says', 'God humbled Israel with hunger and fed them manna to teach that man does not live on bread alone.', ['Deuteronomy 8:2-3'], {}),
      ('says', 'Moses says the LORD will raise up a prophet like him from among their brothers.', ['Deuteronomy 18:15'], {}),
      ('says', 'Blessings are promised for obedience and curses for disobedience.', ['Deuteronomy 28:1-2', 'Deuteronomy 28:15'], {}),
      ('says', 'Moses sets before Israel life and death, blessing and curse, and urges them to choose life.', ['Deuteronomy 30:19'], {}),
      ('says', 'Moses dies in Moab and is buried there; no one knows his burial place to this day.', ['Deuteronomy 34:5-6'], {}),
      ('says', 'Psalm 91 speaks of dwelling in the shelter of the Most High and says God will command his angels to guard you.', ['Psalm 91:1', 'Psalm 91:11'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Deuteronomy grounds the Sabbath in remembering slavery in Egypt, while Exodus grounds it in the six days of creation.', ['Deuteronomy 5:15', 'Exodus 20:11'], {}),
        ('says', 'Deuteronomy repeatedly tells Israel to remember: the wilderness journey, the LORD who gives power to gain wealth, and their own slavery.', ['Deuteronomy 8:2', 'Deuteronomy 8:18', 'Deuteronomy 24:18'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'When tempted in the wilderness, Jesus answers three times with words from Deuteronomy.', ['Matthew 4:4', 'Deuteronomy 8:3', 'Matthew 4:7', 'Deuteronomy 6:16', 'Matthew 4:10', 'Deuteronomy 6:13'], {}),
      ('says', 'In the same scene the devil quotes Psalm 91 about angels guarding him.', ['Matthew 4:6', 'Psalm 91:11-12'], {}),
      ('says', 'Asked which commandment is first, Jesus quotes “Hear, O Israel … the Lord is one” and the command to love God with all the heart.', ['Mark 12:28-30'], {}),
      ('says', 'In Acts, a sermon about Jesus quotes Moses’ promise that God will raise up a prophet like him.', ['Acts 3:20-22'], {'v': ('PARTIAL', 'The speaker (Peter) is named in 3:12, which is not cited, and “applies” characterized the quotation. Narrowed.')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Deuteronomy 25:4 the KJV’s “corn” is older English for grain in general, not maize. ASV and BSB read “grain.” Paul quotes this verse in 1 Corinthians 9:9.', ['Deuteronomy 25:4', '1 Corinthians 9:9'], tn('Deuteronomy 25:4', 'Strong’s H1758 (dush): “to trample or thresh”', r'grain|thresh', kind='archaic-english', witnesses=['ASV', 'YLT', 'BSB'])),
        ('tn', 'In Deuteronomy 6:16 the KJV and ASV say “Ye shall not tempt the LORD.” “Tempt” here has its older sense of “test”: YLT reads “try” and BSB “test.” Jesus quotes the verse in Matthew 4:7.', ['Deuteronomy 6:16', 'Matthew 4:7'], tn('Deuteronomy 6:16', 'Strong’s H5254 (nasah): “to test; by implication, to attempt”', r'\btest|\btry\b', kind='archaic-english', witnesses=['YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent', 'items': [
        ('silent', 'The account of Moses’ death at the end of Deuteronomy does not name who wrote it.', ['Deuteronomy 34:5-12'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that Jesus summed up our duties toward God in the command to love God with all the heart, and that this echoes the call “Hear, O Israel: the LORD our God is one LORD.”', ['Deuteronomy 6:4-5', 'Matthew 22:37'], trad('Catholic', 'Catechism of the Catholic Church §2083', CCC('7A'), 'Jesus summed up man\'s duties toward God in this saying: "You shall love the Lord your God with all your heart, and with all your soul, and with all your mind." … This immediately echoes the solemn call: "Hear, O Israel: the LORD our God is one LORD."')),
      ('trad', 'The opening of the Mishnah asks from what time the evening Shema is recited, reading “when you lie down” in Deuteronomy 6:7 as the time people go to sleep.', ['Deuteronomy 6:4-7'], trad('Jewish', 'Mishnah Berakhot 1:1', SEF('Mishnah_Berakhot.1.1'), 'From when, that is, from what time, does one recite Shema in the evening?')),
      ('trad', 'The Talmud records a dispute about the last verses of the Torah, which tell of Moses’ death: one view says Joshua wrote them; Rabbi Shimon says God dictated them and Moses wrote them “with tears.”', ['Deuteronomy 34:5-12'], trad('Jewish', 'Babylonian Talmud, Bava Batra 15a', SEF('Bava_Batra.15a'), 'Moses wrote the entire Torah until this point, and Joshua wrote from this point forward … the Holy One, Blessed be He, dictated and Moses wrote with tears.')),
      ('trad', 'The Orthodox Church in America’s catechetical text calls Deuteronomy the “second law” and says that in the tradition of Israel and of the Church the Law remains essentially connected with Moses, while noting evidence of several oral and written traditions.', ['Deuteronomy 1:1', 'Deuteronomy 34:10'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Law”', OCA + 'old-testament/law', 'The Book of Deuteronomy, which means the “second law,” … in the Tradition of Israel and of the Christian Church, the Law remains essentially connected with Moses')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'exile'],
    'items': [
      ('says', 'Paul quotes Deuteronomy 30 (“The word is near you”) and applies it to the message of faith.', ['Romans 10:6-8', 'Deuteronomy 30:12-14'], {}),
      ('says', 'Paul quotes “Cursed is everyone who is hung on a tree” and says Christ became a curse for us.', ['Galatians 3:13', 'Deuteronomy 21:23'], {}),
      ('says', 'Deuteronomy warns that disobedience would lead to Israel being scattered among the nations, and promises restoration if they return.', ['Deuteronomy 28:64', 'Deuteronomy 30:1-3'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Deuteronomy says God let Israel hunger to teach that man does not live on bread alone. Has a season of lack ever taught you something you could not learn another way?', ['Deuteronomy 8:2-3'], {}),
      ('q', 'For a group: “Choose life” (Deuteronomy 30:19–20). What does the passage connect with life: what actions, what relationship?', ['Deuteronomy 30:15-20'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e2-6
{ 'id': 'e2-6', 'ref': 'Joshua 1–24', 'scope': ['Joshua 1-24'], 'levels': {
  'observe': {
    'items': [
      ('says', 'After Moses’ death, the LORD commissions Joshua and tells him to be strong and courageous.', ['Joshua 1:1-2', 'Joshua 1:6-9'], {}),
      ('says', 'Rahab of Jericho hides the two spies and asks that her family be spared.', ["Joshua 2:1", "Joshua 2:4", "Joshua 2:12-13"], {'v': ('PARTIAL', 'Hiding is stated in 2:4, which was not cited. Reference added; wording unchanged.')}),
      ('says', 'When the priests carrying the ark step into the Jordan, the water stops and Israel crosses on dry ground.', ['Joshua 3:15-17'], {}),
      ('says', 'Twelve stones from the Jordan are set up at Gilgal so that future children will ask what they mean.', ['Joshua 4:20-24'], {}),
      ('says', 'After Israel marches around Jericho seven days, the people shout and the wall falls.', ['Joshua 6:15-16', 'Joshua 6:20'], {}),
      ('says', 'Joshua spares Rahab and her family.', ['Joshua 6:25'], {}),
      ('says', 'Achan takes some of the devoted things, and Israel is defeated at Ai.', ['Joshua 7:1', 'Joshua 7:4-5'], {}),
      ('says', 'At Gibeon the sun stands still and the moon stops until Israel defeats its enemies.', ['Joshua 10:12-13'], {}),
      ('says', 'The land is divided among the tribes by lot; the tribe of Levi receives no land inheritance but forty-eight towns with pasturelands.', ["Joshua 13:14", "Joshua 14:1-2", "Joshua 21:41"], {'v': ('PARTIAL', '“Rather than a territory” needed 13:14 (no inheritance for Levi); added it and matched 21:41.')}),
      ('says', 'Joshua tells the people to choose whom they will serve: “As for me and my house, we will serve the LORD.”', ['Joshua 24:15'], {}),
    ],
    'deeper': [
      { 'label': 'Two statements to hold together', 'items': [
        ('says', 'Joshua 21 says that not one of the LORD’s good promises to Israel failed.', ['Joshua 21:45'], {}),
        ('says', 'Joshua 13 says that very much of the land remained to be taken.', ['Joshua 13:1'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Hebrews says the walls of Jericho fell by faith and that Rahab, by faith, did not perish.', ['Hebrews 11:30-31'], {}),
      ('says', 'James cites Rahab’s welcome of the messengers as an example of being justified by works.', ['James 2:25'], {}),
      ('says', 'Matthew’s genealogy of Jesus names Rahab as the mother of Boaz.', ['Matthew 1:5'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Joshua 6:17 the KJV says Jericho is “accursed,” while ASV, YLT, and BSB say “devoted” (BSB: “devoted to the LORD for destruction”). Strong’s defines the Hebrew cherem as “usually a doomed object” and, in the abstract, “extermination.”', ['Joshua 6:17', 'Joshua 7:1'], tn('Joshua 6:17', 'Strong’s H2764 (cherem): “physical (as shutting in) a net … usually a doomed object; abstractly extermination”', r'devoted', kind='range', witnesses=['ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', 'Joshua cites the Book of Jashar for the account of the sun standing still; 2 Samuel cites it for David’s lament. The Bible quotes from this book but does not include it.', ['Joshua 10:13', '2 Samuel 1:18'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that Baptism is prefigured in the crossing of the Jordan, by which God’s people received the promised land, an image of eternal life.', ['Joshua 3:14-17'], trad('Catholic', 'Catechism of the Catholic Church §1222', CCC('3I'), 'Baptism is prefigured in the crossing of the Jordan River by which the People of God received the gift of the land promised to Abraham\'s descendants, an image of eternal life.')),
      ('trad', 'The Talmud records a tradition that Joshua wrote his own book and the eight verses at the end of the Torah describing Moses’ death.', ['Joshua 1:1', 'Deuteronomy 34:5-12'], trad('Jewish', 'Babylonian Talmud, Bava Batra 14b', SEF('Bava_Batra.14b'), 'Joshua wrote his own book and eight verses in the Torah, which describe the death of Moses.')),
      ('trad', 'The Orthodox Church in America’s catechetical text summarizes Joshua as the crossing of the Jordan, Israel’s victories, and the settlement of the twelve tribes in the territories Moses had appointed.', ['Joshua 3:17', 'Joshua 14:1-2'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “History”', OCA + 'old-testament/history', 'The Book of Joshua begins with the People of Israel crossing over the Jordan River and into the promised land led by Joshua, the successor of Moses.')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'kingdom'],
    'items': [
      ('says', 'Hebrews says that if Joshua had given them rest, God would not have spoken later of another day.', ['Hebrews 4:8'], {}),
      ('says', 'Stephen recalls that the tabernacle was brought into the land with Joshua.', ['Acts 7:44-45'], {}),
      ('says', 'Judges opens after Joshua’s death and tells of tribes that did not drive out the inhabitants.', ['Judges 1:1', 'Judges 1:27-28'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Joshua sets up stones so that children will ask, “What do these stones mean?” What marks God’s faithfulness in your life, so that others might ask?', ['Joshua 4:6-7', 'Joshua 4:21-24'], {}),
      ('q', 'For a group: Rahab, a woman of Jericho, is spared and later appears in Jesus’ genealogy. What does her place in the story suggest about who belongs to God’s people?', ['Joshua 6:25', 'Matthew 1:5'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e2-7
{ 'id': 'e2-7', 'ref': 'Judges 1–21', 'scope': ['Judges 1-21'], 'levels': {
  'observe': {
    'items': [
      ('says', 'After Joshua’s generation dies, another generation grows up that does not know the LORD or what he had done for Israel.', ['Judges 2:10'], {}),
      ('says', 'A cycle repeats: Israel does evil, the LORD gives them over to enemies, he raises up judges who save them, and after each judge dies they turn back to worse ways.', ['Judges 2:11-16', 'Judges 2:18-19'], {}),
      ('says', 'Deborah, a prophetess, is judging Israel; with Barak, Israel defeats Sisera’s army, and Jael kills Sisera.', ['Judges 4:4', 'Judges 4:14-15', 'Judges 4:21'], {}),
      ('says', 'Gideon asks for signs with a fleece, and God reduces his army to three hundred men.', ['Judges 6:36-40', 'Judges 7:7'], {}),
      ('says', 'When Israel asks Gideon to rule over them, he answers that the LORD will rule over them.', ['Judges 8:22-23'], {}),
      ('says', 'Jephthah makes a vow before battle; when his daughter comes out to meet him, he grieves, and he does to her as he had vowed.', ['Judges 11:30-31', 'Judges 11:34-35', 'Judges 11:39'], {}),
      ('says', 'Samson is to be a Nazirite from birth; after his hair is cut he is captured, and at his death he pulls down the Philistine temple.', ['Judges 13:5', 'Judges 16:19-21', 'Judges 16:29-30'], {}),
      ('says', 'The book closes: “In those days there was no king in Israel; everyone did what was right in his own eyes.”', ['Judges 21:25'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'The phrase “in those days there was no king in Israel” comes four times in the closing chapters.', ['Judges 17:6', 'Judges 18:1', 'Judges 19:1', 'Judges 21:25'], {}),
        ('says', 'Among the deliverers the LORD raises up are Ehud, a left-handed Benjamite, and Gideon, who calls his clan the weakest in Manasseh.', ['Judges 3:15', 'Judges 6:15'], {'v': ('PARTIAL', '“Unlikely places” is an interpretation. Cut.')}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Hebrews names Gideon, Barak, Samson, and Jephthah among those who acted by faith.', ['Hebrews 11:32-34'], {}),
      ('says', 'The book of Ruth is set “in the days when the judges ruled.”', ['Ruth 1:1'], {}),
      ('says', 'Later, when Israel asks Samuel for a king, the LORD says they have rejected him as their king.', ['1 Samuel 8:5-7'], {}),
    ],
    'deeper': [
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'Judges does not name its author.', ['Judges 1:1', 'Judges 21:25'], {}),
        ('silent', 'Hebrews lists Jephthah among those who acted by faith but does not mention his vow.', ['Hebrews 11:32', 'Judges 11:30-31'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Talmud records a tradition that Samuel wrote his own book, the book of Judges, and the book of Ruth.', ['Judges 1:1'], trad('Jewish', 'Babylonian Talmud, Bava Batra 14b', SEF('Bava_Batra.14b'), 'Samuel wrote his own book, the book of Judges, and the book of Ruth.')),
      ('trad', 'The Catechism names Deborah among the women through whom God, “against all human expectation,” showed his faithfulness to his promises.', ['Judges 4:4-5'], trad('Catholic', 'Catechism of the Catholic Church §489', CCC('1K'), 'Against all human expectation God chooses those who were considered powerless and weak to show forth his faithfulness to his promises: Hannah, the mother of Samuel; Deborah; Ruth; Judith and Esther')),
      ('trad', 'The Orthodox Church in America’s catechetical text says that in the period of the judges the Israelites were often unfaithful to God and constantly at war with themselves and their neighbors.', ['Judges 2:11-19', 'Judges 21:25'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “History”', OCA + 'old-testament/history', 'During this period, the Israelites were often unfaithful to God and given to evil. They were constantly at war with themselves and their neighbors.')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', 'The closing refrain about having no king leads into 1 Samuel, where Israel asks for a king like the nations.', ['Judges 21:25', '1 Samuel 8:5'], {}),
      ('says', 'Samuel later names Jerubbaal, another name for Gideon, and Jephthah among those the LORD sent to deliver Israel.', ["1 Samuel 12:11", "Judges 7:1"], {'v': ('UNSUPPORTED', 'The second name differs between witnesses (BSB “Barak,” WEB “Bedan”), so it was removed; “farewell speech” was not in the verse. Added Judges 7:1 (Jerubbaal = Gideon).')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', '“Everyone did what was right in his own eyes.” Where do you see that pattern today, and where in yourself?', ['Judges 21:25'], {}),
      ('q', 'For a group: The cycle in Judges 2 repeats again and again. According to the text, what interrupts the cycle each time, and why does it not last?', ['Judges 2:16-19'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e2-8
{ 'id': 'e2-8', 'ref': 'Ruth 1–4', 'scope': ['Ruth 1-4'], 'levels': {
  'observe': {
    'items': [
      ('says', 'In the days of the judges, a famine sends Elimelech, Naomi, and their two sons to Moab, where the three men die.', ['Ruth 1:1-5'], {}),
      ('says', 'Ruth refuses to leave Naomi: “Where you go, I will go … your people will be my people, and your God my God.”', ['Ruth 1:16'], {}),
      ('says', 'Ruth gleans in a field that belongs to Boaz, a relative of Elimelech.', ['Ruth 2:1-3'], {}),
      ('says', 'Naomi tells Ruth that Boaz is one of their kinsman-redeemers.', ['Ruth 2:20'], {}),
      ('says', 'After a nearer relative declines, Boaz acquires Elimelech’s property and takes Ruth as his wife.', ['Ruth 4:6', 'Ruth 4:9-10'], {}),
      ('says', 'Ruth bears Obed, the father of Jesse, the father of David.', ['Ruth 4:13', 'Ruth 4:17'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Naomi says the LORD has brought her back empty and asks to be called Mara; near the end she takes Obed on her lap and becomes his nurse.', ["Ruth 1:20-21", "Ruth 4:16-17"], {'v': ('PARTIAL', '“Grandson” is an inference (the women say “a son has been born to Naomi”). Narrowed to 4:16.')}),
        ('says', 'Boaz blesses Ruth as one who has come to take refuge under the LORD’s wings.', ['Ruth 2:12'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'The law told harvesters to leave gleanings for the poor and the foreigner.', ['Leviticus 19:9-10', 'Leviticus 23:22'], {}),
      ('says', 'Deuteronomy directs a man to marry his dead brother’s widow so that the dead brother’s name is not blotted out; Boaz speaks of preserving the name of the dead.', ['Deuteronomy 25:5-6', 'Ruth 4:10'], {}),
      ('says', 'Matthew’s genealogy names Boaz as the father of Obed by Ruth.', ['Matthew 1:5'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'The Hebrew word for the “wings” under which Ruth takes refuge (2:12) is the same word Ruth uses when she asks Boaz to spread his “skirt” or “corner of your garment” over her (3:9), as KJV, ASV, YLT, and BSB render it.', ['Ruth 2:12', 'Ruth 3:9'], tn('Ruth 3:9', 'Strong’s H3671 (kanaph): “an edge or extremity; specifically (of a bird or army) a wing, (of a garment or bedclothing) a flap”', r'skirt|corner', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text needs care', 'items': [
        ('says', 'Deuteronomy 23 excludes Moabites from the assembly of the LORD, and Ruth is repeatedly called “the Moabite.”', ['Deuteronomy 23:3', 'Ruth 1:22', 'Ruth 2:2', 'Ruth 4:10'], {}),
        ('silent', 'The book of Ruth does not mention Deuteronomy 23:3 or explain how the two relate.', ['Ruth 1:1-4:22'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism says the books of Ruth and Tobit bear moving witness to an elevated sense of marriage and to the fidelity and tenderness of spouses.', ['Ruth 4:13'], trad('Catholic', 'Catechism of the Catholic Church §1611', CCC('51'), 'The books of Ruth and Tobit bear moving witness to an elevated sense of marriage and to the fidelity and tenderness of spouses.')),
      ('trad', 'The Talmud records that the order of the Writings begins with Ruth, followed by Psalms, Job, and Proverbs.', ['Ruth 1:1'], trad('Jewish', 'Babylonian Talmud, Bava Batra 14b', SEF('Bava_Batra.14b'), 'The order of the Writings is: Ruth and the book of Psalms, and Job and Proverbs')),
      ('trad', 'The Orthodox Church in America’s catechetical text calls Ruth a short story of the Moabite woman whom God blessed to be the wife of Boaz and the great-grandmother of King David.', ['Ruth 4:13-17'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “History”', OCA + 'old-testament/history', 'The Book of Ruth is a very short story of the Moabite woman whom God blessed to be the wife of Boaz, the great-grandmother of David the King.')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom', 'covenants'],
    'items': [
      ('says', 'Ruth ends with a genealogy from Perez to David.', ['Ruth 4:18-22'], {'v': ('PARTIAL', '“Leading into the story of David’s kingship” went beyond the verses. Cut.')}),
      ('says', 'Luke’s genealogy of Jesus also passes through David, Jesse, Obed, and Boaz.', ['Luke 3:31-32'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Ruth’s loyalty and Boaz’s generosity both go beyond what was required. Which is harder for you to practice?', ['Ruth 1:16-17', 'Ruth 2:15-16'], {}),
      ('q', 'For a group: Naomi says the LORD has brought her back empty, and the book does not rush past her grief. How does Ruth handle sorrow and hope together?', ['Ruth 1:20-21', 'Ruth 4:14-17'], {}),
    ],
    'deeper': []},
}},
]
CUT = []
TN_REVIEW = []
COVERAGE_NOTE = ''

# ---------------------------------------------------------------- verification records (log only; not shown on the page)
CUT = []   # nothing was cut whole; every first-pass PARTIAL/UNSUPPORTED claim was narrowed (see 'v' notes)
ABSENCE = [
  ('e2-1.understand.d2.1', 'No personal name for Pharaoh anywhere in Exodus (names of known pharaohs; “Rameses” is a city)', ['Exodus 1-40'],
   r'\b(Rameses|Ramses|Raamses|Thutmose|Merneptah|Amenhotep|Ahmose|Necho|Hophra|Shishak)\b', ['Exodus 1:11', 'Exodus 12:37']),
  ('e2-2.understand.d2.1', 'No stated reason for Nadab and Abihu’s act', ['Leviticus 10:1-3'], r'\b(because|why|since|for they)\b', []),
  ('e2-5.understand.d2.1', 'No writer named for the account of Moses’ death', ['Deuteronomy 34'], r'\b(wrote|written|writ|author)\b', []),
  ('e2-7.understand.d1.1', 'No author named in Judges (8:14 is a young man writing down officials’ names)', ['Judges 1-21'], r'\b(wrote|written|writ|author)\b', ['Judges 8:14']),
  ('e2-7.understand.d1.2', 'No mention of a vow anywhere in Hebrews', ['Hebrews 1-13'], r'\bvow', []),
  ('e2-8.understand.d2.2', 'No reference to the assembly or a law about Moabites in Ruth (“in-law” excluded)', ['Ruth 1-4'], r'\bassembly\b|(?<!in-)\blaw\b', []),
]
TN_REVIEW = [
  ('Exodus 20:7', 'shav (vain) — NLT “misuse”', 'kept', 'NLT lacks “vain”; KJV/ASV/YLT/BSB keep it.'),
  ('Exodus 20:13', 'ratsach — KJV/ASV “kill”', 'kept', 'Range note: NLT agrees with YLT/BSB/WEB “murder”; KJV/ASV “kill.”'),
  ('Exodus 25:17', 'kapporeth — NLT “place of atonement”', 'kept', 'All four literal witnesses say “mercy seat”; NLT does not.'),
  ('Leviticus 2:1', 'archaic “meat offering”', 'kept', 'Offering is flour; ASV/YLT/BSB do not say meat.'),
  ('Leviticus 16:8', 'azazel', 'kept', 'Range note; first draft wrongly said BSB keeps “Azazel” (BSB reads “scapegoat”); corrected before publication.'),
  ('Leviticus 17:11', 'nephesh — life / souls', 'kept', 'Same verse renders the word two ways in all four literal witnesses.'),
  ('Leviticus 16:30', 'kaphar — NLT “purification” vs “atonement”', 'dropped', 'Real difference (KJV/BSB “atonement”), but the Leviticus block already carries three notes; recommended for a later revision.'),
  ('Psalm 90:12', 'levav — NLT “grow in wisdom”', 'kept', 'Literal witnesses keep “heart.” First draft quoted more NLT text than needed and paraphrased the lexicon; trimmed.'),
  ('Numbers 21:8', 'saraph — NLT “poisonous snake”', 'kept', 'KJV/ASV “fiery,” YLT “burning”; NLT lacks both.'),
  ('Numbers 22:6', 'archaic “wot”', 'kept', 'ASV/BSB “know,” YLT “have known.”'),
  ('Numbers 22:22', 'satan — NLT “block his way”', 'kept', 'KJV/ASV/YLT “for an adversary.” “No article” confirmed from OSHB morphology HR/Ncmsa (preposition + noun, no article).'),
  ('Numbers 16:30', 'Sheol — NLT “the grave”', 'dropped', 'BSB keeps “Sheol,” but KJV “the pit” and the others vary; Sheol is better treated once where it is central (planned for Era 3/4 Psalms or Job-type passages).'),
  ('Numbers 11:17', 'ruach', 'dropped', 'NLT also says “Spirit”; no difference to explain.'),
  ('Exodus 34:6', 'chesed — NLT “unfailing love”', 'dropped', 'Held back as in Era 1: the Strong’s entry is too thin for a fair note on this word.'),
  ('Exodus 33:18', 'kavod — NLT “glorious presence”', 'dropped', 'NLT keeps the root (“glorious”); difference is slight.'),
  ('Exodus 12:14', 'olam — “for ever” vs “for all time”', 'dropped', 'NLT “for all time” is close to the literal sense; not worth a note.'),
  ('Exodus 17:2', 'nasah / archaic “tempt”', 'dropped', 'Covered by the Deuteronomy 6:16 note on the same verb and the same event.'),
  ('Leviticus 4:3', 'mashiach — NLT “high priest”', 'dropped', 'Defensible (the anointed priest is the high priest); a note would add little here.'),
  ('Deuteronomy 18:13', 'tamim', 'dropped', 'NLT agrees with BSB “blameless”; only the KJV “perfect” differs.'),
  ('Deuteronomy 6:25', 'tsedaqah — NLT “counted as righteous”', 'dropped', 'NLT keeps the righteous idea; difference is syntax, not word.'),
  ('Ruth 4:4', 'gaal — redeem', 'dropped', 'NLT also says “redeem.”'),
  ('Deuteronomy 25:4', 'archaic “corn”', 'kept', 'ASV/BSB “grain,” YLT “threshing.”'),
  ('Deuteronomy 6:16', 'archaic “tempt”', 'kept', 'YLT “try,” BSB “test.”'),
  ('Joshua 6:17', 'cherem — KJV “accursed”', 'kept', 'ASV/YLT/BSB “devoted.”'),
  ('Ruth 3:9', 'kanaph — skirt / corner / wings (2:12)', 'kept', 'Same Strong’s number H3671 in both verses (interlinear).'),
  ('(all other flags)', 'holy, know, justice, law, heart (lev), seed, glory etc.; archaic “meat” (food), “let,” “charger,” “cunning,” “divers,” “suffer”', 'dropped', 'Not reviewed verse by verse against the NLT: the literal word is common to most translations, or the archaic hit sits in a passage the Go Deeper text does not discuss. Notes are limited to verses the page already uses.'),
]
COVERAGE_NOTE = ('Coverage is thin by design where no official statement was confirmed: Catholic (CCC) and Jewish (Talmud/Mishnah via Sefaria) statements carry most blocks; '
  'Reformed (WCF), Anglican (Thirty-Nine Articles), Lutheran (Book of Concord) and Orthodox (OCA) statements appear only where a primary text speaks to the block. '
  'Where a tradition is absent, nothing was written for it rather than paraphrasing unconfirmed views. A Methodist statement (UMC Articles of Religion, Art. VI) appears in Leviticus; umc.org returns HTTP 403 to curl, so that excerpt was matched against a WebFetch copy of the official page.')
