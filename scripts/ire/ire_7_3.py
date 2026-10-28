"""IRE Grade 9: 7.3 Muslim Institutions"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "7-3", "Muslim Institutions"
KIQ = ["What is the role of Muslim institutions in preserving Islamic heritage?", "What challenges do Muslim institutions face?"]
OUT = [("a", "Describe the role of mosques, madrasas and Muslim NGOs in preserving Islamic heritage"), ("b", "Examine the challenges facing Muslim institutions"), ("c", "Suggest solutions to the challenges facing Muslim institutions")]
GLOSS = [("Mosque (masjid)", "A Muslim place of worship and community centre."), ("Madrasa", "A school for teaching Islamic knowledge."), ("NGO", "A non-governmental organisation that serves the community."), ("Heritage", "Traditions and values passed down from the past."), ("Imam", "A person who leads prayers in a mosque."),
         ("Waqf", "Property given for charitable purposes in Islam."), ("Muslim institution", "An organisation serving Muslims, such as a mosque, school or NGO."), ("Da'wah", "Inviting people to Islam with wisdom.")]

T = [
 dict(name="Role of Mosques, Madrasas and Muslim NGOs",
  beats=[("The mosque (masjid) is the centre of Muslim life. It is used for the five daily prayers, Jumu'ah, Eid prayers and Taraweeh; for teaching the Qur'an and Islam; for weddings and funerals; for meetings, counselling and settling disputes; and for charity. In history it was also a school, court and community hall.", "Mosques"	, ["prayers and Jumu'ah", "teaching Qur'an and Islam", "weddings, funerals, counselling", "charity and community meetings"]),
         ("The madrasa teaches children and youth the Qur'an, Arabic, Hadith, fiqh and morals. It preserves the Islamic language and values. Muslim NGOs, such as those running schools, clinics, orphanages, relief and da'wah programmes, support the poor, the sick and orphans and promote education. Together they preserve Islamic heritage and serve the nation.", "Madrasas and NGOs"	, ["Qur'an, Arabic, Hadith, fiqh", "preserve Islamic values", "schools, clinics, orphanages", "relief and da'wah"])],
  prac=[("match", "Match the institution to its role", [("Mosque", "Prayer and community life"), ("Madrasa", "Teaching Qur'an and Islamic studies"), ("Muslim NGO", "Education, health and relief"), ("Imam", "Leads the prayers")]),
        ("act", "Resource person", "Invite a resource person to talk about the role of institutions.", ["Prepare questions.", "Listen and note.", "Make a chart.", "Present."])],
  rev=("ul", "What is the role of Muslim institutions in preserving Islamic heritage?", ["<b>Mosques</b>: prayer, teaching, community.", "<b>Madrasas</b>: Qur'an, Arabic and values.", "<b>NGOs</b>: schools, clinics, relief and da'wah."], True),
  ex=("Give two roles of the mosque. (2 marks)", "Prayer and teaching the Qur'an."),
  quiz=[("m", "A madrasa teaches:", "the Qur'an and Islamic studies", ["engines", "cooking only", "football"]), ("m", "The imam:", "leads prayers", ["sells goods", "drives a bus", "plants crops"]), ("t", "Muslim NGOs can run schools and clinics.", True)]),
 dict(name="Challenges Facing Muslim Institutions",
  beats=[("Muslim institutions face challenges. These include a lack of funds and resources; poor management and lack of accountability; shortage of trained teachers and imams; poor buildings and facilities; competition from modern schools; a lack of a modern curriculum that combines Islamic and secular education; and misuse of waqf property.", "Challenges"	, ["lack of funds", "poor management", "shortage of trained teachers", "poor facilities and competition"]),
         ("Others: disunity among Muslims and leadership wrangles; negative public image and suspicion; extremism that damages their reputation; the influence of foreign culture and media on the youth; and failure to adapt to technology. These weaken their ability to preserve the Islamic heritage.", "More challenges"	, ["disunity and leadership wrangles", "bad image from extremism", "foreign cultural influence", "slow to adopt technology"])],
  prac=[("sort", "Is it a challenge to Muslim institutions?", [("y", "Challenge"), ("n", "Not a challenge")], [("Lack of funds", "y"), ("Good management", "n"), ("Disunity", "y"), ("Trained teachers", "n"), ("Misuse of waqf", "y")]),
        ("act", "Group discussion", "Discuss challenges facing Muslim institutions.", ["List five challenges.", "Give an example.", "Suggest a solution.", "Present."])],
  rev=("ul", "What challenges do Muslim institutions face?", ["Lack of <b>funds</b> and trained teachers.", "Poor <b>management</b> and misuse of waqf.", "<b>Disunity</b> and a poor public image."], True),
  ex=("State two challenges of Muslim institutions. (2 marks)", "Lack of funds and poor management."),
  quiz=[("m", "A challenge is:", "lack of funds", ["good teachers", "unity", "honesty"]), ("m", "Waqf property should be used for:", "charitable purposes", ["private gain", "gambling", "waste"]), ("t", "Disunity weakens institutions.", True)]),
 dict(name="Solutions to the Challenges",
  beats=[("Solutions: raise funds through zakat, sadaqah and waqf, and fundraising; train teachers and imams; manage institutions with honesty, transparency and accountability; improve buildings and facilities; and combine Islamic and modern education in the curriculum. Join hands as one community.", "Solutions"	, ["zakat, sadaqah, waqf", "train teachers and imams", "honest, transparent management", "combine Islamic and modern education"]),
         ("Also: promote unity among Muslims; work with government and other organisations; use technology and media for da'wah and education; present a true image of Islam by service to all, including non-Muslims; and involve youth. Students can support their institutions by volunteering, giving, and using their skills.", "Working together"	, ["unity and partnership", "technology and media", "a true image of Islam", "involve the youth"])],
  prac=[("match", "Match the challenge to a solution", [("Lack of funds", "Zakat, waqf and fundraising"), ("Shortage of teachers", "Train teachers and imams"), ("Poor management", "Transparency and accountability"), ("Poor image", "Service to all")]),
        ("act", "Action plan", "Make an action plan to support a Muslim institution.", ["Choose an institution.", "List three needs.", "Plan how to help.", "Present."])],
  rev=("ul", "How can the challenges facing Muslim institutions be solved?", ["Raise funds through <b>zakat</b>, sadaqah and waqf.", "<b>Train</b> teachers and manage honestly.", "Promote <b>unity</b> and use technology."], True),
  ex=("Give two solutions. (2 marks)", "Train teachers and honest management."),
  quiz=[("m", "A source of funds is:", "zakat", ["theft", "bribes", "fines"]), ("m", "Institutions should be managed with:", "honesty", ["secrecy", "pride", "waste"]), ("t", "Youth can help their institutions.", True)]),
]
GAME = [("A Muslim place of worship", "mosque"), ("A school for Islamic knowledge", "madrasa"), ("One who leads the prayer", "imam"), ("Property given for charity", "waqf")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
