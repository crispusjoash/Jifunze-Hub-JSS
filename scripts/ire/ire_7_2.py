"""IRE Grade 9: 7.2 Unity of Muslims"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "7-2", "Unity of Muslims"
KIQ = ["Why is unity important among Muslims?", "How can Muslims promote unity?"]
OUT = [("a", "Explain factors that promote unity among Muslims"), ("b", "Examine challenges to the unity of Muslims"), ("c", "Suggest ways of promoting unity among Muslims")]
GLOSS = [("Ummah", "The worldwide community of Muslims."), ("Tawhid", "The oneness of Allah, the basis of Muslim unity."), ("Sectarianism", "Division into groups that oppose each other."), ("Brotherhood", "The bond of faith among Muslims."), ("Hajj", "The pilgrimage to Makkah."),
         ("Jumu'ah", "The Friday congregational prayer."), ("Tolerance", "Accepting people with different views."), ("Dialogue", "Peaceful discussion to understand others.")]

T = [
 dict(name="Factors That Promote Unity",
  beats=[("Muslims are united by common beliefs: one Allah, one Prophet, one Qur'an, one Ka'bah to face in prayer. Allah says: Indeed this ummah of yours is one ummah (Q 21:92) and Hold fast, all together, to the rope of Allah and do not become divided (Q 3:103). The Prophet (S.A.W.) said believers are like one body.", "United by belief"	, ["one Allah and one Qur'an", "one Ka'bah (qiblah)", "Q 3:103: hold fast together", "believers are like one body"]),
         ("Unity is also built by shared acts of worship: prayer in congregation and on Fridays, fasting in Ramadan, Eid, zakat and Hajj, where Muslims of all races and nations meet as equals. Islamic brotherhood, equality, justice, helping one another and a common concern for the ummah also unite Muslims.", "United by worship"	, ["Friday and congregational prayers", "fasting and Eid together", "zakat and Hajj", "brotherhood and equality"])],
  prac=[("sort", "Does it promote unity?", [("y", "Promotes unity"), ("n", "Weakens unity")], [("Praying together on Friday", "y"), ("Mocking other Muslims", "n"), ("Hajj", "y"), ("Spreading rumours", "n"), ("Helping a poor Muslim", "y")]),
        ("act", "Discuss", "Discuss what unites Muslims.", ["List five factors.", "Link to verses.", "Give examples.", "Present."])],
  rev=("ul", "Why is unity important among Muslims?", ["Common beliefs: one <b>Allah</b>, Prophet, Qur'an, qiblah.", "Hold fast <b>together</b> (Q 3:103).", "Shared worship: prayer, fasting, <b>Hajj</b>."], True),
  ex=("Quote a verse about unity. (1 mark)", "Hold fast, all together, to the rope of Allah (Q 3:103)."),
  quiz=[("m", "All Muslims face the:", "Ka'bah", ["Sun", "Mountain", "Sea"]), ("m", "Hajj shows:", "equality of Muslims", ["difference of Muslims", "wealth", "tribalism"]), ("t", "Muslims form one ummah.", True)]),
 dict(name="Challenges to Unity",
  beats=[("Muslims face challenges to unity. They include sectarianism and disagreements over minor matters of belief and practice; tribalism and racism; political differences and conflicts between countries; poverty and inequality; ignorance of the teachings of Islam; extremism; and foreign influence and propaganda.", "Challenges"	, ["sectarianism and disputes", "tribalism and racism", "political conflicts", "ignorance and extremism"]),
         ("Others are rumours and the misuse of social media, pride and arrogance, jealousy and lack of tolerance, and unfair treatment within communities. Division weakens the ummah, as Allah warns: Do not dispute, lest you lose courage and your strength depart (Q 8:46).", "More challenges"	, ["rumours and misuse of media", "pride and jealousy", "lack of tolerance", "division weakens the ummah (Q 8:46)"])],
  prac=[("sort", "Is it a challenge to unity?", [("y", "Challenge"), ("n", "Not a challenge")], [("Sectarianism", "y"), ("Tolerance", "n"), ("Tribalism", "y"), ("Dialogue", "n"), ("Spreading rumours", "y")]),
        ("act", "Group presentation", "Discuss and present challenges to Muslim unity.", ["List five challenges.", "Give an example.", "Suggest a solution.", "Present."])],
  rev=("ul", "What are the challenges to the unity of Muslims?", ["<b>Sectarianism</b> and tribalism.", "<b>Political</b> conflicts and poverty.", "<b>Ignorance</b>, extremism and rumours."], True),
  ex=("Give two challenges to unity. (2 marks)", "Sectarianism and tribalism."),
  quiz=[("m", "Division weakens the:", "ummah", ["market", "school", "road"]), ("m", "A challenge to unity is:", "sectarianism", ["tolerance", "dialogue", "brotherhood"]), ("t", "Misuse of social media can divide people.", True)]),
 dict(name="Promoting Unity",
  beats=[("Ways of promoting unity: return to the Qur'an and Sunnah; respect differences of opinion on minor matters; teach and learn Islam correctly; use dialogue and tolerance; avoid insults, rumours and labels; work together in community projects; support the needy; and make peace between disputing Muslims (Q 49:9-10).", "Ways to promote unity"	, ["return to the Qur'an and Sunnah", "respect differences on minor matters", "dialogue and tolerance", "make peace (Q 49:9-10)"]),
         ("Institutions help: mosques, madrasas, Muslim organisations, councils of scholars and Muslim schools. Individuals help by being kind, greeting each other with salaam and sharing food. Youth can start clubs, interfaith and community service, and use social media to share good messages. Unity also includes living peacefully with people of other faiths.", "Institutions and individuals"	, ["mosques and organisations", "greet with salaam", "youth clubs and service", "peace with other faiths"])],
  prac=[("match", "Match the action to its effect", [("Dialogue", "Understanding between groups"), ("Making peace", "End of a dispute"), ("Community service", "Working together"), ("Greeting with salaam", "Friendship")]),
        ("act", "Unity project", "Plan a unity project at school.", ["Choose a project.", "Plan roles.", "Carry it out.", "Evaluate."])],
  rev=("ul", "How can Muslims promote unity?", ["Return to the <b>Qur'an and Sunnah</b>.", "Use <b>dialogue</b> and tolerance.", "<b>Make peace</b> (Q 49:9-10); serve together."], True),
  ex=("Give two ways of promoting unity. (2 marks)", "Dialogue and community service."),
  quiz=[("m", "A way of promoting unity is:", "dialogue", ["rumours", "insults", "pride"]), ("m", "We greet each other with:", "salaam", ["a shout", "silence", "a frown"]), ("t", "Muslims should live peacefully with people of other faiths.", True)]),
]
GAME = [("The worldwide Muslim community", "ummah"), ("The oneness of Allah", "tawhid"), ("Division into opposing groups", "sectarianism"), ("The Friday prayer", "jumu'ah")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
