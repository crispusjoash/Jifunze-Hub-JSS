"""HRE Grade 7: 5.2 Path of Devotion (Bhakti Yog)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "5-2", "Path of Devotion (Bhakti Yog)"
KIQ = ["Why is devotion important in our lives?", "How can we use the key elements of Bhakti Yog to strengthen devotion?"]
OUT = [("a", "Describe Bhakti Yog in the four faiths"), ("b", "Explore the personal elements: mantras, mala, meditation and chanting"), ("c", "Explore the communal elements: Satsang, Sangha and Sangat"), ("d", "Practise Bhakti Yog and acknowledge its role in spiritual growth")]
GLOSS = [("Bhakti", "Devotion and loving trust in God."), ("Mantra", "A sacred word or verse repeated in prayer."), ("Mala", "A string of beads used to count prayers."), ("Satsang", "A gathering of devotees (Hindu/Vedic) to pray and learn."), ("Sangha", "The community of Buddhist monks, nuns and followers."),
         ("Sangat", "The Sikh congregation.")]
T = [
 dict(name="Bhakti Yog in the Four Faiths",
  beats=[("Bhakti Yog is the path of loving devotion to God. It is found in all four faiths. Sanatan or Vedic followers sing bhajans and chant the names of God. Jains show devotion by praising the Tirthankars and reciting the Navkar Mantra. Buddhists show devotion by honouring the Buddha with homage and offerings. Sikhs sing kirtan and remember God through Naam Simran.", "Four Faiths", ["Sanatan: bhajans and names of God", "Jain: Navkar Mantra", "Buddhist: homage and offerings", "Sikh: kirtan and Naam Simran"]),
         ("The shared message is that love and trust in the Divine bring peace, humility and the wish to serve. Devotion is not only words. It is shown by kind actions. A resource person from each faith can explain how members practise it.", "Common Ideas", ["Love and trust", "Peace and humility", "Shown by kind actions", "Learn from resource persons"])],
  prac=[("match", "Match the faith to its devotion", [("Jain", "Navkar Mantra"), ("Sikh", "Kirtan and Naam Simran"), ("Buddhist", "Homage and offerings to the Buddha"), ("Sanatan/Vedic", "Bhajans and chanting")]), ("act", "Poster", "Design a poster of Bhakti Yog in the four faiths.", ["Divide into four sections.", "Draw each practice.", "Label it.", "Present."])],
  rev=("ul", "Bhakti in four faiths", ["Bhakti Yog is <b>loving devotion</b>.", "Each faith has its own <b>way</b>: bhajan, Navkar Mantra, homage, kirtan.", "All teach <b>love, humility and service</b>.", "Devotion shows in <b>actions</b>."], True),
  ex=("Give one way a Sikh practises devotion. (1 mark)", "Kirtan (hymn singing) or Naam Simran."),
  quiz=[("m", "Bhakti Yog is the path of:", "devotion", ["war", "trade", "travel"]), ("m", "Kirtan is practised by:", "Sikhs", ["Jains only", "nobody", "sailors"]), ("t", "All four faiths have forms of devotion.", True)]),
 dict(name="Personal Elements of Bhakti Yog",
  beats=[("Personal devotion is practised alone or with family. A mantra is a sacred word or verse repeated with attention. A mala is a string of beads, often 108, used to count the repetitions. Meditation quiets the mind. Chanting or reciting aloud, such as a hymn or prayer, fills the mind with devotion.", "Personal Practices", ["Mantra", "Mala", "Meditation", "Chanting or recitation"]),
         ("To use the mala, hold it between the fingers and move one bead at each repetition. This helps one to keep the mind focused. Personal devotion should be done with a calm place, an upright posture and a sincere heart. Regular short practice, daily, has more value than a long one done rarely.", "How to Practise", ["Calm place", "One bead per repetition", "Sit upright", "Short and regular"])],
  prac=[("sort", "Personal or communal?", [("p", "Personal"), ("c", "Communal")], [("Counting a mantra on a mala", "p"), ("Quiet meditation at home", "p"), ("Singing hymns with the congregation", "c"), ("Chanting alone", "p")]), ("act", "Compose", "Compose and recite your own short devotional poem.", ["Think of God's goodness.", "Write 4 lines.", "Recite it.", "Share the feeling."])],
  rev=("ul", "Personal devotion", ["<b>Mantra</b>: sacred words repeated.", "<b>Mala</b>: beads for counting.", "<b>Meditation</b> and <b>chanting</b>.", "Practise <b>daily</b> with sincerity."], True),
  ex=("What is a mala used for? (1 mark)", "To count repetitions of a mantra or prayer."),
  quiz=[("m", "A mala is a:", "string of beads", ["book", "drum", "lamp"]), ("m", "A mantra is a:", "sacred word or verse", ["game", "meal", "map"]), ("t", "Personal devotion can be done alone.", True)]),
 dict(name="Communal Elements: Satsang, Sangha, Sangat",
  beats=[("Devotion is also shared in a community. In the Hindu and Vedic tradition, Satsang is a gathering of devotees to pray, sing, listen to teachings and discuss good living. In Buddhism, the Sangha is the community of monks, nuns and followers who practise together. In Sikhism, the Sangat is the congregation that sings kirtan and prays together before the Guru Granth Sahib.", "Communal", ["Satsang (Hindu)", "Sangha (Buddhist)", "Sangat (Sikh)", "Pray and learn together"]),
         ("Community devotion gives support and encouragement. It reminds us that we are not alone, builds trust and friendship, and lets us serve together. In a school, a prayer or devotional circle where learners show faith and trust in each other is a form of communal Bhakti. All learners, including those with special needs, should be included.", "Why It Matters", ["Support and encouragement", "Trust and friendship", "Serve together", "Include everyone"])],
  prac=[("match", "Match the term to the faith", [("Satsang", "Hindu/Vedic gathering of devotees"), ("Sangha", "Buddhist community"), ("Sangat", "Sikh congregation")]), ("act", "Role-play", "Role-play a communal prayer circle where everyone is included.", ["Choose roles.", "Seat everyone.", "Pray or sing.", "Discuss how it felt."])],
  rev=("ul", "Communal devotion", ["<b>Satsang</b>, <b>Sangha</b>, <b>Sangat</b>.", "Pray, sing and learn <b>together</b>.", "Builds <b>trust and friendship</b>.", "Everyone should be <b>included</b>."], True),
  ex=("What is the Sikh congregation called? (1 mark)", "Sangat."),
  quiz=[("m", "The Buddhist community is the:", "Sangha", ["Sangat", "Satsang", "Sutra"]), ("m", "Satsang means a gathering of:", "devotees", ["soldiers", "traders", "sailors"]), ("t", "Communal devotion builds trust.", True)]),
 dict(name="Practising Bhakti Yog",
  beats=[("We can strengthen devotion by practising daily. Start with a short prayer or mantra in the morning, thank God at meals, and read or listen to uplifting stories. Join the community for prayer and service, and let devotion show in kindness, honesty and respect for all. A devotional song or poem expresses love for God.", "Daily Bhakti", ["Morning prayer", "Gratitude at meals", "Join the community", "Show kindness"]),
         ("Bhakti Yog helps spiritual growth because it softens pride, brings peace and gives courage and hope. A devotee trusts that goodness will prevail. Devotion that leads to helping others is real devotion. Faith and trust among learners also make the classroom a better place.", "Why Bhakti", ["Softens pride", "Brings peace", "Gives hope", "Leads to service"])],
  prac=[("sort", "Does it show real devotion?", [("y", "Yes"), ("n", "No")], [("Praying and then helping a friend", "y"), ("Praying but mocking others", "n"), ("Singing a hymn with sincerity", "y"), ("Boasting about how holy you are", "n")]), ("act", "Plan", "Make a weekly plan of Bhakti practices you can do.", ["List five practices.", "Assign days.", "Do them.", "Reflect."])],
  rev=("ul", "Bhakti every day", ["Daily <b>prayer and gratitude</b>.", "Join <b>community</b> worship.", "Show devotion through <b>kind actions</b>.", "Bhakti brings <b>peace and hope</b>."], True),
  ex=("State two ways to practise Bhakti Yog daily. (2 marks)", "Morning prayer or mantra; thanking God at meals; joining community prayer; acts of kindness."),
  quiz=[("m", "Real devotion leads to:", "kind actions", ["pride", "quarrels", "laziness"]), ("t", "Bhakti Yog can bring peace.", True), ("t", "Devotion is only words.", False)])
]
GAME = [("Path of devotion", "bhakti yog"), ("String of prayer beads", "mala"), ("Sikh congregation", "sangat"), ("Buddhist community", "sangha")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
