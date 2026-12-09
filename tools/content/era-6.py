# Era 6 (Life of Jesus: The Gospels) Go Deeper content. Verification log: docs/verification/era-6-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
ERA_ID = 'era-6'; ERA_TITLE = 'Era 6 (Life of Jesus: The Gospels)'; WITNESS_NOTE = NT_WITNESSES
OCA_G = OCA + 'new-testament/gospels'
SC = BOC + 'small-catechism/'
BLOCKS = [
# ---------------------------------------------------------------- e6-1
{ 'id': 'e6-1', 'ref': 'Matthew 1–4; Mark 1; Luke 1–5; John 1', 'scope': ['Matthew 1-4', 'Mark 1', 'Luke 1-5', 'John 1'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Matthew opens with a genealogy of Jesus Christ, “the son of David, the son of Abraham.”', ['Matthew 1:1', 'Matthew 1:17'], {}),
      ('says', 'The angel Gabriel tells Mary, a virgin pledged to be married to Joseph, that she will conceive and give birth to a son and is to name him Jesus.', ['Luke 1:26-31'], {}),
      ('says', 'While Joseph and Mary are in Bethlehem, Mary gives birth and lays the child in a manger because there is no room for them in the inn.', ['Luke 2:4-7'], {}),
      ('says', 'Magi from the east come to Jerusalem asking where the one born king of the Jews is.', ['Matthew 2:1-2'], {}),
      ('says', 'John the Baptist appears in the wilderness preaching a baptism of repentance for the forgiveness of sins.', ['Mark 1:4'], {}),
      ('says', 'As Jesus comes up from the water after his baptism, the Spirit descends on him like a dove and a voice from heaven says, “You are my beloved Son.”', ['Mark 1:9-11'], {}),
      ('says', 'The Spirit drives Jesus into the wilderness, where he is tempted by Satan for forty days.', ['Mark 1:12-13'], {}),
      ('says', 'Jesus calls Simon and Andrew, then James and John, and they leave their nets and follow him.', ['Mark 1:16-20'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'In Matthew, Jesus answers each of the devil’s three tests with “It is written,” quoting words found in Deuteronomy.', ['Matthew 4:4', 'Matthew 4:7', 'Matthew 4:10', 'Deuteronomy 8:3', 'Deuteronomy 6:16', 'Deuteronomy 6:13'], {}),
        ('says', 'Luke traces Jesus’ genealogy back through Adam, “the son of God.”', ['Luke 3:23', 'Luke 3:38'], {}),
        ('says', 'In the synagogue at Nazareth Jesus reads from Isaiah, “The Spirit of the Lord is on me,” and says, “Today this Scripture is fulfilled in your hearing.”', ['Luke 4:16-21'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'John’s Gospel opens, “In the beginning was the Word,” and says that the Word became flesh and made his dwelling among us.', ['John 1:1', 'John 1:14'], {'v': ('PARTIAL', '“Dwelt” is the KJV/ASV wording; BSB reads “made His dwelling,” WEB “lived.” Matched to BSB (the KJV/YLT wording is discussed in the translation note).')}),
      ('says', 'Matthew says the birth fulfilled what the Lord spoke through the prophet: the virgin will give birth to a son called Immanuel, which means “God with us.”', ['Matthew 1:22-23', 'Isaiah 7:14'], {}),
      ('says', 'Mark introduces John the Baptist with words “written in Isaiah the prophet” about a voice calling in the wilderness.', ['Mark 1:2-4'], {}),
      ('says', 'John the Baptist calls Jesus “the Lamb of God, who takes away the sin of the world.”', ['John 1:29'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Luke 2:7 KJV, ASV, and BSB say there was no room “in the inn,” and YLT “in the guest-chamber”; the NLT says there was “no lodging available.” Strong’s defines the Greek kataluma as “a lodging-place.” Luke uses the same word in 22:11 for the room where Jesus eats the Passover, which KJV, ASV, YLT, and BSB render “guest chamber” or “guest room.”', ['Luke 2:7', 'Luke 22:11'], tn('Luke 2:7', 'Strong’s G2646 (kataluma): “properly, a dissolution (breaking up of a journey), i.e. (by implication) a lodging-place”', r'\binn\b|guest', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'Where John 1:14 says the Word “dwelt among us” (KJV, ASV), YLT reads “did tabernacle among us.” Strong’s defines the Greek verb as “to tent or encamp” and notes its special use “to reside (as God did in the Tabernacle of old).” BSB reads “made His dwelling” and the NLT “made his home among us.”', ['John 1:14', 'Exodus 40:34'], tn('John 1:14', 'Strong’s G4637 (skenoo): “to tent or encamp, i.e. (figuratively) to occupy (as a mansion) or (specially), to reside (as God did in the Tabernacle of old, a symbol of protection and communion)”', r'dwelt|tabernacle|dwelling', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', 'Matthew and Luke give different lines between David and Joseph: Matthew traces the line through Solomon, Luke through Nathan.', ['Matthew 1:6-7', 'Luke 3:31'], {}),
        ('silent', 'Mark begins with John the Baptist and never mentions Bethlehem or a manger; John mentions Bethlehem only when some of the people say the Christ is to come from there.', ["Mark 1:1-4", "John 7:40-42"], {'v': ('PARTIAL', '“A crowd” was looser than the text (“some of the people,” 7:40); added 7:40.')}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The United Methodist Articles of Religion teach that the Son “took man’s nature in the womb of the blessed Virgin,” so that Godhead and manhood were joined in one person.', ['Luke 1:35', 'John 1:14'], trad('Methodist', 'United Methodist Articles of Religion, Article II', 'https://www.umc.org/en/content/articles-of-religion', 'took man\'s nature in the womb of the blessed Virgin; so that two whole and perfect natures, that is to say, the Godhead and Manhood, were joined together in one person', **{'snote': 'Fetched with WebFetch on 2026-12-09; direct curl requests to umc.org return HTTP 403, so the excerpt was matched against that fetched copy.'})),
      ('trad', 'The Catechism teaches that Jesus’ public life begins with his baptism by John in the Jordan, which it calls the manifestation (“Epiphany”) of Jesus as Messiah of Israel and Son of God.', ['Mark 1:9-11'], trad('Catholic', 'Catechism of the Catholic Church §535', CCC('1L'), 'Jesus\' public life begins with his baptism by John in the Jordan. … This is the manifestation ("Epiphany") of Jesus as Messiah of Israel and Son of God.')),
      ('trad', 'The Catechism teaches that Jesus’ temptations in the desert “recapitulate the temptations of Adam in Paradise and of Israel in the desert.”', ['Matthew 4:1-11'], trad('Catholic', 'Catechism of the Catholic Church §538', CCC('1L'), 'Jesus rebuffs these attacks, which recapitulate the temptations of Adam in Paradise and of Israel in the desert')),
      ('trad', 'The Westminster Confession teaches that the Son of God took on human nature, “being conceived by the power of the Holy Ghost, in the womb of the virgin Mary,” so that the Godhead and the manhood were joined in one person.', ['Luke 1:35', 'John 1:14'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 8.2', WCF, 'being conceived by the power of the Holy Ghost, in the womb of the virgin Mary, of her substance. So that two whole, perfect, and distinct natures, the Godhead and the manhood, were inseparably join')),
      ('trad', 'The Thirty-Nine Articles teach that the Son “took Man’s nature in the womb of the blessed Virgin,” joining Godhead and manhood in one Person, “very God, and very Man.”', ['Luke 1:35', 'John 1:14'], trad('Anglican', 'Thirty-Nine Articles, Article II', ART39, 'took Man\'s nature in the womb of the blessed Virgin, of her substance: so that two whole and perfect Natures, that is to say, the Godhead and Manhood, were joined together in one Person, never to be divided, whereof is one Christ, very God, and very Man')),
      ('trad', 'Luther’s Small Catechism confesses that Jesus Christ is “true God, begotten of the Father from eternity, and also true man, born of the Virgin Mary.”', ['Luke 1:31-35'], trad('Lutheran', 'Luther’s Small Catechism, The Creed, Second Article', SC + 'the-creed/', 'I believe that Jesus Christ, true God, begotten of the Father from eternity, and also true man, born of the Virgin Mary, is my Lord')),
      ('trad', 'The Orthodox Church in America’s catechetical text notes that Luke alone among the four gospels has a full account of the births of both Jesus and John the Baptist, and that tradition considers Mary the source for these events.', ['Luke 1:5-2:20'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Gospels”', OCA_G, 'The gospel of Saint Luke, alone among the four canonical gospels, has a complete account of the birth of both Jesus and John the Baptist. Traditionally, the source for these events recorded by Saint Luke is considered to be Mary, the mother of Christ.')),
      ('trad', 'The Mishnah records the Sages’ teaching that Elijah will come “to make peace in the world,” citing Malachi’s promise to send Elijah.', ['Malachi 4:5-6', 'Luke 1:17'], trad('Jewish', 'Mishnah Eduyot 8:7', SEF('Mishnah_Eduyot.8.7'), 'And the Sages say: neither to put away nor to bring near, but to make peace in the world, for it is said, “Behold I send to you El')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom', 'covenants'],
    'items': [
      ('says', 'Gabriel says God will give Jesus the throne of his father David and his kingdom will never end; in 2 Samuel God tells David that his throne will be established forever.', ['Luke 1:32-33', '2 Samuel 7:16'], {'v': ('PARTIAL', '“Echoing” characterized the relationship; restated as two plain statements.')}),
      ('says', 'Zechariah blesses God for remembering his holy covenant, the oath he swore to Abraham.', ['Luke 1:72-73'], {}),
      ('says', 'Jesus begins preaching, “The time is fulfilled, and the kingdom of God is near. Repent and believe in the gospel.”', ['Mark 1:14-15'], {}),
      ('says', 'John says the law was given through Moses; grace and truth came through Jesus Christ.', ['John 1:17'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Jesus answers each temptation with Scripture (Matthew 4:1-11). Which words of Scripture do you lean on when you are tested?', ['Matthew 4:1-11'], {}),
      ('q', 'For a group: The first disciples leave their nets at once (Mark 1:16-20). What might “leaving the nets” look like today, and what makes it hard?', ['Mark 1:16-20'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e6-2
{ 'id': 'e6-2', 'ref': 'Matthew 5–13; Mark 2–5; Luke 6–8; John 2–6', 'scope': ['Matthew 5-13', 'Mark 2-5', 'Luke 6-8', 'John 2-6'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Going up on the mountain to teach, Jesus begins, “Blessed are the poor in spirit, for theirs is the kingdom of heaven.”', ['Matthew 5:1-3'], {'v': ('PARTIAL', '“Sermon on the Mount” is a traditional title, not in the text; restated from 5:1–3.')}),
      ('says', 'Jesus says he did not come to abolish the Law or the Prophets but to fulfill them.', ['Matthew 5:17'], {}),
      ('says', 'Jesus teaches, “This is how you should pray: Our Father in heaven, hallowed be your name.”', ['Matthew 6:9'], {'v': ('PARTIAL', 'The audience in Matthew 6:9 is not stated as only the disciples; narrowed to the verse.')}),
      ('says', 'At a wedding in Cana Jesus turns water into wine, which John calls the first of his signs.', ['John 2:1-11'], {}),
      ('says', 'Jesus tells Nicodemus that no one can see the kingdom of God unless he is born again.', ['John 3:1-3'], {}),
      ('says', 'At a well in Samaria a woman speaks of the coming Messiah, and Jesus answers, “I who speak to you am he.”', ['John 4:7', 'John 4:25-26'], {}),
      ('says', 'Jesus feeds about five thousand men from five barley loaves and two fish, and later says, “I am the bread of life.”', ['John 6:9-11', 'John 6:35'], {}),
      ('says', 'Jesus rebukes the wind and the sea and it becomes calm; those with him ask one another, “Who is this, that even the wind and the sea obey him?”', ['Mark 4:39-41'], {'v': ('PARTIAL', 'The storm itself (4:37) was not cited, and the question was paraphrased; matched to 4:39–41.')}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'In the parable of the sower, seed falls along the path, on rocky ground, among thorns, and on good soil.', ['Mark 4:3-8'], {}),
        ('says', 'Jesus heals a paralyzed man lowered through a roof, saying this shows that the Son of Man has authority on earth to forgive sins.', ['Mark 2:3-5', 'Mark 2:10-11'], {}),
        ('says', 'Several times in Matthew 5 Jesus sets what “was said” beside “But I tell you.”', ['Matthew 5:21-22', 'Matthew 5:27-28', 'Matthew 5:43-44'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'When his disciples pick heads of grain on the Sabbath, Jesus says, “The Sabbath was made for man, not man for the Sabbath,” and that the Son of Man is Lord even of the Sabbath.', ['Mark 2:23-28'], {}),
      ('says', 'Matthew says Jesus speaks in parables in fulfillment of the prophecy of Isaiah about hearing but never understanding.', ['Matthew 13:13-14'], {}),
      ('says', 'Jesus says everyone who hears his words and does them is like a wise man who built his house on the rock.', ['Matthew 7:24'], {}),
      ('says', 'In John 5 Jesus says the Father has given all judgment to the Son.', ['John 5:22'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'KJV, ASV, YLT, and BSB all keep “the poor in spirit” in Matthew 5:3; the NLT expands the phrase into a description of people who realize their need for God. Strong’s defines the Greek ptochos as “a beggar,” “strictly denoting absolute or public mendicancy.”', ['Matthew 5:3'], tn('Matthew 5:3', 'Strong’s G4434 (ptochos): “a beggar (as cringing), i.e. pauper (strictly denoting absolute or public mendicancy, although also used in a qualified or relative sense …)”', r'poor in spirit', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'In Matthew 6:25 the KJV’s “Take no thought for your life” uses “thought” in an older sense of anxious care. ASV and YLT read “Be not anxious,” and BSB “do not worry.” Strong’s defines the Greek verb as “to be anxious about.”', ['Matthew 6:25'], tn('Matthew 6:25', 'Strong’s G3309 (merimnao): “to be anxious about”', r'anxious|worry', kind='archaic-english', witnesses=['ASV', 'YLT', 'BSB'])),
        ('tn', 'In John 3:3 KJV, BSB, and the NLT say “born again,” ASV “born anew,” and YLT “born from above.” Strong’s gives the Greek anothen a range: “from above; by analogy, from the first; by implication, anew.” The same word appears in John 3:31, where all four render it “from above.”', ['John 3:3', 'John 3:31'], tn('John 3:3', 'Strong’s G509 (anothen): “from above; by analogy, from the first; by implication, anew”', r'again|anew|above', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', 'Matthew sets the beatitudes on a mountainside; Luke gives a shorter list after Jesus comes down and stands on a level place.', ['Matthew 5:1-3', 'Luke 6:17', 'Luke 6:20'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that the Beatitudes “are at the heart of Jesus’ preaching” and take up the promises made to the chosen people since Abraham.', ['Matthew 5:3-12'], trad('Catholic', 'Catechism of the Catholic Church §1716', CCC('5I'), 'The Beatitudes are at the heart of Jesus\' preaching. They take up the promises made to the chosen people since Abraham.')),
      ('trad', 'The Catechism teaches that through his parables Jesus invites people to the feast of the kingdom but also asks for a radical choice.', ['Mark 4:1-34', 'Matthew 13:44-46'], trad('Catholic', 'Catechism of the Catholic Church §546', CCC('1L'), 'Through his parables he invites people to the feast of the kingdom, but he also asks for a radical choice: to gain the kingdom, one must give everything.')),
      ('trad', 'The Catechism notes that Luke gives a brief Lord’s Prayer of five petitions and Matthew a fuller one of seven, and that the Church’s liturgical tradition has kept Matthew’s text.', ['Matthew 6:9-13'], trad('Catholic', 'Catechism of the Catholic Church §2759', CCC('9V'), 'St. Luke presents a brief text of five petitions, 2 while St. Matthew gives a more developed version of seven petitions. 3 The liturgical tradition of the Church has retained St. Matthew\'s text')),
      ('trad', 'Luther’s Small Catechism explains “Hallowed be thy name”: God’s name is holy in itself, but we pray that it may become holy among us also.', ['Matthew 6:9'], trad('Lutheran', 'Luther’s Small Catechism, The Lord’s Prayer', SC + 'the-lords-prayer/', 'God\'s name is indeed holy in itself; but we pray in this petition that it may become holy among us also.')),
      ('trad', 'The Westminster Confession teaches that the Sabbath is kept holy by rest and by worship, together with “the duties of necessity and mercy.”', ['Mark 2:27', 'Matthew 12:12'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 21.8', WCF, 'This Sabbath is then kept holy unto the Lord … in the public and private exercises of his worship, and in the duties of necessity and mercy.')),
      ('trad', 'The Orthodox Church in America’s catechetical text says that Matthew’s text is the one used most consistently in Orthodox worship, for example its beatitudes and Lord’s Prayer.', ['Matthew 5:3-12', 'Matthew 6:9-13'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Gospels”', OCA_G, 'Generally, in the Orthodox Church, it is the text of the gospel of Saint Matthew which is used most consistently in liturgical worship, e.g., the version of the beatitudes and the Lord’s Prayer.')),
      ('trad', 'The Mishnah lists thirty-nine primary categories of labor forbidden on the Sabbath, beginning with sowing, plowing, and reaping.', ['Mark 2:23-24'], trad('Jewish', 'Mishnah Shabbat 7:2', SEF('Mishnah_Shabbat.7.2'), 'primary categories of labor prohibited on Shabbat, which number forty-less-one. … One who sows, and one who plows, and one who reaps')),
      ('trad', 'The Mishnah teaches that even a doubt whether a life is in danger overrides the Sabbath.', ['Mark 3:4'], trad('Jewish', 'Mishnah Yoma 8:6', SEF('Mishnah_Yoma.8.6'), 'And a case of uncertainty concerning a life-threatening situation overrides Shabbat.')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom', 'sacred-space'],
    'items': [
      ('says', 'Matthew says Jesus’ healings fulfilled Isaiah’s words: “He took our infirmities and carried our diseases.”', ['Matthew 8:16-17', 'Isaiah 53:4'], {}),
      ('says', 'Jesus says, “Destroy this temple, and in three days I will raise it up,” and John explains that he was speaking of the temple of his body.', ['John 2:19-21'], {}),
      ('says', 'Jesus says that as Moses lifted up the snake in the wilderness, so the Son of Man must be lifted up.', ['John 3:14', 'Numbers 21:9'], {}),
      ('says', 'Jesus says that something greater than the temple is here.', ['Matthew 12:6'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Jesus says the wise builder hears his words and does them (Matthew 7:24-27). Which of his words in Matthew 5–7 is hardest for you to do, and why?', ['Matthew 7:24-27'], {}),
      ('q', 'For a group: In the parable of the sower (Mark 4:3-20), what “thorns” crowd out the word today?', ['Mark 4:3-20'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e6-3
{ 'id': 'e6-3', 'ref': 'Matthew 14–20; Mark 6–10; Luke 9–18; John 7–11', 'scope': ['Matthew 14-20', 'Mark 6-10', 'Luke 9-18', 'John 7-11'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Jesus feeds about five thousand men, besides women and children, from five loaves and two fish.', ['Matthew 14:17-21'], {}),
      ('says', 'Jesus walks on the sea; Peter walks toward him but begins to sink when he sees the wind.', ['Matthew 14:25', 'Matthew 14:29-30'], {}),
      ('says', 'Asked “Who do you say I am?”, Peter answers, “You are the Christ, the Son of the living God.”', ['Matthew 16:15-16'], {}),
      ('says', 'From then on Jesus begins to show his disciples that he must suffer, be killed, and be raised on the third day.', ['Matthew 16:21'], {}),
      ('says', 'On a high mountain Jesus is transfigured before Peter, James, and John; Moses and Elijah appear, and a voice says, “This is my beloved Son … Listen to him!”', ['Matthew 17:1-5'], {}),
      ('says', 'Jesus tells of a Samaritan who cares for a man beaten by robbers after others pass by.', ['Luke 10:30-34'], {}),
      ('says', 'Jesus tells of a younger son who squanders his share of the estate and whose father runs to embrace him when he comes home.', ['Luke 15:11-13', 'Luke 15:20'], {'v': ('PARTIAL', '“Inheritance” is not the text’s word (“share of the estate,” “wealth”).')}),
      ('says', 'Jesus calls Lazarus out of the tomb after he has been dead four days.', ['John 11:17', 'John 11:43-44'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Luke 15 has three parables of something lost and found: a sheep, a coin, and a son.', ['Luke 15:4-6', 'Luke 15:8-9', 'Luke 15:24'], {}),
        ('says', 'Mark records Jesus telling his disciples three times that he will be killed and rise after three days.', ['Mark 8:31', 'Mark 9:31', 'Mark 10:33-34'], {}),
        ('says', 'In these chapters of John, Jesus calls himself “the light of the world,” “the good shepherd,” and “the resurrection and the life.”', ['John 8:12', 'John 10:11', 'John 11:25'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Jesus tells Peter, “You are Peter, and on this rock I will build my church,” and promises him the keys of the kingdom of heaven.', ['Matthew 16:18-19'], {}),
      ('says', 'Jesus says the Son of Man did not come to be served, but to serve, and to give his life as a ransom for many.', ['Mark 10:45'], {}),
      ('says', 'Luke says that as the time of his being taken up approached, Jesus resolutely set out for Jerusalem.', ['Luke 9:51'], {}),
      ('says', 'Jesus says, “Before Abraham was born, I am,” and they pick up stones to throw at him.', ['John 8:58-59'], {'v': ('PARTIAL', 'The text says “they,” not “the crowd.”')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Matthew 16:18 Peter’s name is the Greek Petros, and the word for “rock” is petra. Strong’s defines Petros as “a (piece of) rock” and petra as “a (mass of) rock.” KJV, ASV, and BSB read “you are Peter, and on this rock”; YLT renders the name: “thou art a rock, and upon this rock.” The NLT adds an explanation: “Peter (which means ‘rock’).”', ['Matthew 16:18'], tn('Matthew 16:18', 'Strong’s G4074 (Petros): “a (piece of) rock (larger than G3037 (λίθος)); as a name, Petrus, an apostle”; G4073 (petra): “a (mass of) rock (literally or figuratively)”', r'\brock\b', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'In Matthew 20:2 the KJV’s “a penny a day” renders the Greek denarion, a coin. YLT reads “a denary,” BSB “a denarius,” and ASV “a shilling”; the NLT gives the sense as “the normal daily wage.” Strong’s defines the word as “a denarius (or ten asses).”', ['Matthew 20:2'], tn('Matthew 20:2', 'Strong’s G1220 (denarion): “a denarius (or ten asses)”', r'denar|shilling', kind='archaic-english', witnesses=['ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', 'Of the conversation at the Transfiguration, Luke says only that Moses and Elijah spoke about Jesus’ departure, which he was about to accomplish at Jerusalem.', ['Luke 9:30-31'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that Simon Peter holds the first place among the Twelve and that, after Peter’s confession, Jesus entrusted a unique mission to him.', ['Matthew 16:16-19'], trad('Catholic', 'Catechism of the Catholic Church §552', CCC('1L'), 'Simon Peter holds the first place in the college of the Twelve; 283 Jesus entrusted a unique mission to him.')),
      ('trad', 'The Catechism places the Transfiguration in the context of Jesus’ first announcement of his suffering, after Peter’s confession.', ['Matthew 16:21', 'Matthew 17:1-8'], trad('Catholic', 'Catechism of the Catholic Church §554', CCC('1L'), 'From the day Peter confessed that Jesus is the Christ, the Son of the living God, the Master "began to show his disciples that he must go to Jerusalem and suffer many things. . . and be killed, and on the third day be raised." … In this context the mysterious episode of Jesus\' Transfiguration takes place')),
      ('trad', 'The Orthodox Church in America’s catechetical text says each of the first three gospels centers on the apostles’ confession of Jesus as Messiah, with the Transfiguration and Jesus’ announcement that he must suffer, die, and rise.', ['Mark 8:29-31', 'Mark 9:2-8'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Gospels”', OCA_G, 'Each centers on the apostles’ confession of Jesus as the promised Messiah of God, with the corresponding event of the transfiguration, and the announcement by Christ of His need to suffer and die and be raised again on the third day.')),
      ('trad', 'The same Orthodox text notes that some parables are found only in Luke, including the prodigal son and Lazarus and the rich man.', ['Luke 15:11-32', 'Luke 16:19-31'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Gospels”', OCA_G, 'are found only in the gospel of Saint Luke, for example, those of the publican and the pharisee, the prodigal son, and Lazarus and the rich man')),
      ('trad', 'The Mishnah describes the water libation at the Festival (Sukkot): water drawn from the Siloam pool in a golden jug and poured at the altar.', ['John 7:2', 'John 7:37-38'], trad('Jewish', 'Mishnah Sukkah 4:9', SEF('Mishnah_Sukkah.4.9'), 'the rite of water libation performed in the Temple during the Festival, how was it performed? One would fill a golden jug with a capacity of three log with water from the Siloam pool.')),
      ('trad', 'The Talmud explains Hanukkah as eight days beginning on the twenty-fifth of Kislev, recalling that the Hasmoneans overcame the Greeks, who had defiled the Sanctuary’s oils.', ['John 10:22'], trad('Jewish', 'Babylonian Talmud, Shabbat 21b', SEF('Shabbat.21b'), 'On the twenty-fifth of Kislev, the days of Hanukkah are eight. … When the Greeks entered the Sanctuary they defiled all the oils that were in the Sanctuary by touching them. And when the Hasmonean monarchy overcame them')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom', 'sacred-space'],
    'items': [
      ('says', 'Jesus calls himself the good shepherd who lays down his life for the sheep; in Ezekiel God says he will appoint over them one shepherd, his servant David.', ['John 10:11', 'Ezekiel 34:23'], {'v': ('PARTIAL', 'Matched Ezekiel’s wording (“appoint over them”).')}),
      ('says', 'Jesus tells the Twelve that everything the prophets wrote about the Son of Man will be fulfilled in Jerusalem.', ['Luke 18:31'], {}),
      ('says', 'John sets a scene in winter at the Feast of Dedication, with Jesus walking in the temple courts in Solomon’s Colonnade.', ['John 10:22-23'], {}),
      ('says', 'At the Transfiguration Peter offers to put up three shelters: for Jesus, Moses, and Elijah.', ['Matthew 17:4'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Jesus asks, “Who do you say I am?” (Matthew 16:15). How would you answer in your own words today?', ['Matthew 16:13-17'], {}),
      ('q', 'For a group: In the parable of the lost son (Luke 15:11-32), which son do you find yourself in, and why?', ['Luke 15:11-32'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e6-4
{ 'id': 'e6-4', 'ref': 'Matthew 21–28; Mark 11–16; Luke 19–24; John 12–21', 'scope': ['Matthew 21-28', 'Mark 11-16', 'Luke 19-24', 'John 12-21'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Jesus sits on a colt as those going ahead and following shout, “Hosanna! Blessed is he who comes in the name of the Lord!” and he enters Jerusalem.', ["Mark 11:7-9", "Mark 11:11"], {'v': ('PARTIAL', '“Rides into Jerusalem” needed 11:11, which was not cited; added it and matched the wording.')}),
      ('says', 'Jesus drives out those buying and selling in the temple, saying, “My house will be called a house of prayer for all the nations.”', ['Mark 11:15-17'], {}),
      ('says', 'During supper Jesus washes his disciples’ feet.', ['John 13:2-5'], {}),
      ('says', 'Jesus takes bread and says, “This is my body,” and the cup, saying, “This is my blood of the covenant, which is poured out for many.”', ['Mark 14:22-24'], {}),
      ('says', 'In Gethsemane Jesus prays, “Yet not what I will, but what you will.”', ['Mark 14:32', 'Mark 14:36'], {}),
      ('says', 'Pilate hands Jesus over to be crucified, and the charge written against him reads, “The King of the Jews.”', ['Mark 15:15', 'Mark 15:26'], {}),
      ('says', 'Jesus cries out, “My God, my God, why have you forsaken me?” and then breathes his last.', ['Mark 15:34', 'Mark 15:37'], {}),
      ('says', 'Early on the first day of the week women find the stone rolled away, and a young man in a white robe tells them, “He has risen! He is not here.”', ['Mark 16:2-6'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'On the road to Emmaus Jesus himself joins two disciples and explains what was written about himself in all the Scriptures, beginning with Moses and all the Prophets.', ["Luke 24:13", "Luke 24:15", "Luke 24:27"], {'v': ('PARTIAL', '“Risen” was not in the cited verses; added 24:15 and narrowed.')}),
        ('says', 'Jesus tells Thomas to put his finger here and look at his hands, and to put his hand into his side, and Thomas says, “My Lord and my God!”', ['John 20:27-28'], {'v': ('PARTIAL', '“Risen” and “touch” paraphrased; matched to 20:27–28.')}),
        ('says', 'After he has been raised from the dead, Jesus asks Peter three times, “Do you love me?” and tells him to feed his lambs and shepherd and feed his sheep.', ["John 21:14-17"], {'v': ('PARTIAL', '“Risen” needed 21:14 (“after He was raised from the dead”); added it and matched the three commands.')}),
        ('says', 'On a mountain in Galilee Jesus tells the eleven disciples to make disciples of all nations, baptizing them in the name of the Father and of the Son and of the Holy Spirit.', ["Matthew 28:16-19"], {'v': ('PARTIAL', '“Risen” was not in the cited verses; restated with the setting given in 28:16.')}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Asked which commandment is most important, Jesus quotes “Hear, O Israel, the Lord our God, the Lord is one,” then the command to love God, and adds “Love your neighbor as yourself.”', ['Mark 12:28-31', 'Deuteronomy 6:4-5', 'Leviticus 19:18'], {}),
      ('says', 'In Luke Jesus calls the cup “the new covenant in my blood.”', ['Luke 22:20'], {}),
      ('says', 'In John Jesus says, “I am the way and the truth and the life. No one comes to the Father except through me.”', ['John 14:6'], {}),
      ('says', 'John says the soldiers did not break Jesus’ legs, so that the Scripture would be fulfilled: “Not one of his bones will be broken.”', ['John 19:33', 'John 19:36'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Matthew 26:28 the KJV reads “my blood of the new testament,” while ASV and BSB read “covenant,” YLT “new covenant,” and the NLT speaks of the blood that “confirms the covenant.” The Greek diatheke covers both senses: Strong’s defines it as “a disposition, i.e. (specially) a contract (especially a devisory will)” and lists both “covenant” and “testament” among KJV renderings. Hebrews 9:16-17 plays on the “will” sense.', ['Matthew 26:28', 'Hebrews 9:15-17'], tn('Matthew 26:28', 'Strong’s G1242 (diatheke): “properly, a disposition, i.e. (specially) a contract (especially a devisory will)”', r'covenant|testament', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'In John 21:15-17 English “love” renders two Greek verbs. Jesus’ first two questions use agapao and his third uses phileo; Peter answers with phileo each time. KJV, ASV, and BSB say “love” throughout; YLT marks the second verb with “dearly love.” Strong’s defines agapao as “to love (in a social or moral sense)” and phileo as “to be a friend to … have affection for.”', ['John 21:15-17'], tn('John 21:15', 'Strong’s G25 (agapao): “to love (in a social or moral sense)”; G5368 (phileo): “to be a friend to (fond of (an individual or an object)), i.e. have affection for”', r'\blove', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'In John 14:16 KJV, ASV, and YLT say “another Comforter,” while BSB and the NLT say “another Advocate.” Strong’s defines the Greek parakletos as “an intercessor, consoler,” a range that covers both renderings.', ['John 14:16'], tn('John 14:16', 'Strong’s G3875 (parakletos): “an intercessor, consoler”', r'comforter|advocate', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', 'Mark and John name the women at the tomb differently: Mark names Mary Magdalene, Mary the mother of James, and Salome; John tells of Mary Magdalene going to the tomb.', ['Mark 16:1', 'John 20:1'], {'v': ('PARTIAL', 'Only Mark and John were cited; “the Gospels” overstated the scope.')}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The United Methodist Articles of Religion teach that Christ “did truly rise again from the dead, and took again his body,” with which he ascended into heaven.', ['Luke 24:39', 'Luke 24:51'], trad('Methodist', 'United Methodist Articles of Religion, Article III', 'https://www.umc.org/en/content/articles-of-religion', 'Christ did truly rise again from the dead, and took again his body, with all things appertaining to the perfection of man\'s nature, wherewith he ascended into heaven', **{'snote': 'Fetched with WebFetch on 2026-12-09; direct curl requests to umc.org return HTTP 403, so the excerpt was matched against that fetched copy.'})),
      ('trad', 'The Catechism teaches that Jesus chose the time of Passover to fulfill what he had announced at Capernaum: giving his disciples his Body and his Blood.', ['Luke 22:7-20', 'John 6:51'], trad('Catholic', 'Catechism of the Catholic Church §1339', CCC('3Z'), 'Jesus chose the time of Passover to fulfill what he had announced at Capernaum: giving his disciples his Body and his Blood')),
      ('trad', 'The Catechism calls the Resurrection of Jesus “the crowning truth of our faith in Christ.”', ['Mark 16:6', 'Luke 24:34'], trad('Catholic', 'Catechism of the Catholic Church §638', CCC('1S'), 'The Resurrection of Jesus is the crowning truth of our faith in Christ')),
      ('trad', 'The Westminster Confession teaches that Jesus instituted the Lord’s Supper on the night he was betrayed, “for the perpetual remembrance of the sacrifice of himself in his death.”', ['Luke 22:19-20'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 29.1', WCF, 'Our Lord Jesus, in the night wherein he was betrayed, instituted the sacrament of his body and blood, called the Lord’s Supper, to be observed in his church, unto the end of the world, for the perpetual remembrance of the sacrifice of himself in his death')),
      ('trad', 'The Westminster Confession teaches that Jesus was crucified, died, and was buried, and that on the third day he arose “with the same body in which he suffered.”', ['Mark 15:37', 'Luke 24:39'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 8.4', WCF, 'was crucified, and died, was buried, and remained under the power of death, yet saw no corruption. On the third day he arose from the dead, with the same body in which he suffered')),
      ('trad', 'The Thirty-Nine Articles teach that Christ “did truly rise again from death, and took again his body,” with which he ascended into heaven.', ['Luke 24:39', 'Luke 24:51'], trad('Anglican', 'Thirty-Nine Articles, Article IV', ART39, 'Christ did truly rise again from death, and took again his body, with flesh, bones, and all things appertaining to the perfection of Man\'s nature; wherewith he ascended into Heaven')),
      ('trad', 'The Thirty-Nine Articles teach that for those who receive it rightly and with faith, the bread broken in the Lord’s Supper is “a partaking of the Body of Christ.”', ['Mark 14:22'], trad('Anglican', 'Thirty-Nine Articles, Article XXVIII', ART39, 'to such as rightly, worthily, and with faith, receive the same, the Bread which we break is a partaking of the Body of Christ')),
      ('trad', 'Luther’s Small Catechism teaches that the Sacrament of the Altar “is the true body and blood of our Lord Jesus Christ, under the bread and wine,” instituted by Christ himself.', ['Matthew 26:26-28'], trad('Lutheran', 'Luther’s Small Catechism, The Sacrament of the Altar', SC + 'the-sacrament-of-the-altar/', 'It is the true body and blood of our Lord Jesus Christ, under the bread and wine, for us Christians to eat and to drink, instituted by Christ Himself.')),
      ('trad', 'The Orthodox Church in America’s catechetical text notes that John’s gospel is the first read in the Church’s lectionary, beginning at the Divine Liturgy on Easter night.', ['John 1:1-17', 'John 20:1-18'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Gospels”', OCA_G, 'it is the one which is first read in the Church’s lectionary beginning at the divine Liturgy on Easter night')),
      ('trad', 'The Mishnah records Rabbi Yehoshua ben Korḥa’s teaching that the Shema comes first in the daily recitation so that one first accepts “the yoke of the kingdom of Heaven” and then the yoke of the commandments.', ['Mark 12:29-30', 'Deuteronomy 6:4-5'], trad('Jewish', 'Mishnah Berakhot 2:2', SEF('Mishnah_Berakhot.2.2'), 'Rabbi Yehoshua ben Korḥa said: Why, in the mitzva of the recitation of Shema , did the portion of Shema precede that of VeHaya im Shamoa ? This is so that one will first accept upon himself the yoke of the kingdom of Heaven … and only then accept upon himself the yoke of the mitzvot')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'sacred-space', 'kingdom'],
    'items': [
      ('says', 'Jeremiah promised a new covenant; at the Supper Jesus speaks of “the new covenant in my blood.”', ['Jeremiah 31:31', 'Luke 22:20'], {}),
      ('says', 'When Jesus yields up his spirit, the veil of the temple is torn in two from top to bottom.', ['Matthew 27:50-51'], {'v': ('PARTIAL', 'Matched the text’s wording (“yielded up His spirit,” “veil”).')}),
      ('says', 'Jesus’ cry from the cross repeats the opening words of Psalm 22.', ['Mark 15:34', 'Psalm 22:1'], {}),
      ('says', 'Jesus quotes Psalm 118: “The stone the builders rejected has become the cornerstone.”', ['Mark 12:10', 'Psalm 118:22'], {}),
      ('says', 'Jesus says they will see the Son of Man coming in the clouds with great power and glory; in Daniel’s vision one like a son of man comes with the clouds of heaven.', ['Mark 13:26', 'Daniel 7:13'], {'v': ('PARTIAL', '“Language that echoes” characterized the relationship; restated as two plain statements.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Jesus prays, “Not what I will, but what you will” (Mark 14:36). Where is that prayer hardest for you to pray?', ['Mark 14:32-36'], {}),
      ('q', 'For a group: Peter denies Jesus three times (Mark 14:66-72), and the risen Jesus asks him three times, “Do you love me?” (John 21:15-17). What does this scene suggest about restoration after failure?', ['Mark 14:66-72', 'John 21:15-17'], {}),
    ],
    'deeper': []},
}},
]

# ---------------------------------------------------------------- verification records (log only; not shown on the page)
CUT = []   # nothing was cut whole; every first-pass PARTIAL claim was narrowed (see 'v' notes)
ABSENCE = [
  ('e6-1.understand.d2.2', 'Mark never mentions Bethlehem or a manger', ['Mark 1-16'], r'\b(Bethlehem|manger)\b', []),
  ('e6-1.understand.d2.2', 'John mentions Bethlehem only at 7:42 (some of the people speaking) and never a manger', ['John 1-21'], r'\b(Bethlehem|manger)\b', ['John 7:42']),
]
TN_REVIEW = [
  ('Luke 2:7', 'kataluma — inn / guest-chamber / NLT “lodging”', 'kept', 'Range note; same word at Luke 22:11 (interlinear G2646 in both verses).'),
  ('John 1:14', 'skenoo — NLT “made his home”', 'kept', 'YLT “did tabernacle”; Strong’s gloss mentions the Tabernacle.'),
  ('Matthew 5:3', 'ptochos — NLT expands “poor in spirit”', 'kept', 'All four literal witnesses keep “poor in spirit.”'),
  ('Matthew 6:25', 'archaic “take no thought”', 'kept', 'ASV/YLT “be not anxious,” BSB “do not worry.”'),
  ('John 3:3', 'anothen — again / anew / from above', 'kept', 'Range note; John 3:31 uses the same word.'),
  ('Matthew 16:18', 'Petros / petra', 'kept', 'Descriptive only; both Strong’s numbers present in the verse; no claim about what “this rock” refers to.'),
  ('Matthew 20:2', 'archaic “penny” (denarion)', 'kept', 'ASV/YLT/BSB render the coin; added after the candidate review.'),
  ('Mark 10:14', 'archaic “suffer” = allow', 'dropped', 'Failed criterion (b): only BSB modernizes; KJV, ASV, and YLT all keep “Suffer.”'),
  ('Matthew 26:28', 'diatheke — testament / covenant', 'kept', 'Range note; Strong’s lists both renderings.'),
  ('John 21:15-17', 'agapao / phileo', 'kept', 'Range note limited to which verb appears where (interlinear G25/G5368); no claim about the significance, which is debated.'),
  ('John 14:16', 'parakletos — Comforter / Advocate', 'kept', 'Range note added after the candidate review.'),
  ('Matthew 26:41', 'sarx — NLT/BSB “body” vs “flesh”', 'dropped', 'Real difference (KJV/ASV/YLT “flesh”), but the e6-4 block already has three notes; recommended for a later revision.'),
  ('Matthew 28:20', 'aion — “world” vs “age”', 'dropped', 'NLT already agrees with YLT/BSB “age”; only KJV/ASV differ.'),
  ('Mark 8:35', 'psyche — life', 'dropped', 'All witnesses and the NLT say “life.”'),
  ('John 14:2', 'archaic “mansions”', 'dropped', 'Only BSB modernizes (“rooms”); KJV, ASV, YLT keep “mansions,” so criterion (b) cannot be met.'),
  ('(all other flags)', 'God, kingdom, spirit, word, brothers, world, Christ, faith, flesh; archaic “meat,” “tempt,” “Ghost,” “divers,” “scrip,” “charger”', 'dropped', 'Not reviewed verse by verse against the NLT: common words most translations share, or passages the Go Deeper text does not discuss.'),
]
COVERAGE_NOTE = ('Every Gospel block has Catholic (CCC), Eastern Orthodox (OCA catechetical text) and Jewish (Mishnah/Talmud via Sefaria) statements. '
  'Protestant coverage: Reformed (WCF 8.2, 8.4, 21.8, 29.1), Anglican (Articles II, IV, XXVIII) and Lutheran (Small Catechism) statements appear in e6-1, e6-2 and e6-4; '
  'e6-3 (Peter’s confession, Transfiguration) has no Protestant statement because no confession text found speaks directly to it, and none was paraphrased. '
  'Jewish statements describe Jewish practice and teaching (Sabbath, Sukkot, Hanukkah, the Shema, Elijah); they are not Jewish views of Jesus. Methodist statements (UMC Articles of Religion, Arts. II and III) appear in e6-1 and e6-4; umc.org returns HTTP 403 to curl, so those excerpts were matched against a WebFetch copy of the official page.')
