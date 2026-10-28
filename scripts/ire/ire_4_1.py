"""IRE Grade 9: 4.1 Shariah (Islamic Law)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "4-1", "Shariah (Islamic Law)"
KIQ = ["Why is Shariah important to Muslims?", "How does Shariah protect people's interests?"]
OUT = [("a", "Explain the purpose of Islamic Shariah (Maqasid al-Shariah)"), ("b", "Discuss the relevance of Islamic Shariah in the contemporary world"), ("c", "Describe the categories of actions in Shariah")]
GLOSS = [("Shariah", "Islamic law: the way of life based on the Qur'an and the Sunnah."), ("Maqasid al-Shariah", "The higher objectives of Shariah: protecting religion, life, intellect, lineage and property."), ("Fard (wajib)", "Obligatory; rewarded if done, punished if left."), ("Mandub", "Recommended; rewarded if done, not punished if left."), ("Mubah", "Permissible; neither rewarded nor punished."),
         ("Makruh", "Disliked; rewarded for leaving, not punished for doing."), ("Haram", "Forbidden; punished for doing, rewarded for avoiding."), ("Fiqh", "Understanding and application of Islamic law.")]

T = [
 dict(name="Purpose of Shariah: Maqasid al-Shariah",
  beats=[("Shariah is the Islamic way of life based on the Qur'an and the Sunnah. It guides worship, character and dealings with others. Its higher purposes, called Maqasid al-Shariah, are to protect five essentials: religion, life, intellect, lineage (family) and property. Every ruling in Shariah serves one or more of them.", "The five essentials"	, ["protection of religion", "protection of life", "protection of intellect", "protection of lineage and property"]),
         ("Religion is protected by freedom to worship. Life is protected by forbidding murder. Intellect is protected by forbidding alcohol and drugs and encouraging education. Lineage is protected by marriage and forbidding zina. Property is protected by forbidding theft, fraud and corruption. Shariah brings justice and mercy and removes harm.", "How each is protected"	, ["religion: freedom to worship", "life: no murder", "intellect: no intoxicants; seek knowledge", "lineage and property: marriage, no theft"])],
  prac=[("match", "Match the essential to how it is protected", [("Religion", "Freedom to worship"), ("Life", "Forbidding murder"), ("Intellect", "Forbidding intoxicants"), ("Property", "Forbidding theft")]),
        ("act", "Research", "Research the objectives of Shariah and present them.", ["List the five essentials.", "Give an example for each.", "Make a chart.", "Present."])],
  rev=("ul", "Why is Shariah important to Muslims?", ["It is a way of life from the <b>Qur'an and Sunnah</b>.", "Its aims (<b>Maqasid</b>) protect religion, life, intellect, lineage and property.", "It brings <b>justice</b> and mercy."], True),
  ex=("Name three essentials protected by Shariah. (3 marks)", "Religion, life and property."),
  quiz=[("m", "Shariah is based on the Qur'an and:", "the Sunnah", ["customs only", "opinion only", "trade"]), ("m", "Protection of intellect forbids:", "intoxicants", ["learning", "reading", "travel"]), ("t", "There are five Maqasid al-Shariah.", True)]),
 dict(name="Relevance of Shariah Today",
  beats=[("Shariah remains relevant in the modern world. It gives guidance on justice, human rights, family life, business, the environment, health and social relations. Its principles of honesty, fairness, mercy and responsibility fit every age and place. It protects the weak, women, children, orphans and the poor.", "Relevant today"	, ["justice and human rights", "family and business", "environment and health", "protects the weak"]),
         ("Examples: laws on fair trade and the ban on interest-based exploitation protect consumers; rules on marriage and inheritance protect families; the ban on harmful substances protects health; the duty of zakat reduces poverty. Muslims also follow the laws of the country they live in as long as they do not command what is forbidden by Allah.", "Examples"	, ["fair trade protects consumers", "marriage and inheritance protect families", "ban on harmful substances", "zakat reduces poverty"])],
  prac=[("sort", "Which area does the Shariah rule protect?", [("f", "Family"), ("e", "Economy"), ("h", "Health")], [("Inheritance rules", "f"), ("Zakat", "e"), ("Ban on alcohol", "h"), ("Marriage rules", "f"), ("Ban on fraud", "e"), ("Ban on smoking harm", "h")]),
        ("act", "Debate", "Debate: Shariah is relevant today.", ["Prepare three points.", "Use examples.", "Respect other views.", "Summarise."])],
  rev=("ul", "How does Shariah protect people's interests today?", ["Gives guidance on <b>justice</b>, family, business and health.", "Protects the <b>weak</b> and the poor.", "<b>Zakat</b> reduces poverty."], True),
  ex=("Give one way Shariah helps society today. (1 mark)", "Zakat reduces poverty."),
  quiz=[("m", "Zakat helps to reduce:", "poverty", ["knowledge", "peace", "justice"]), ("m", "Shariah protects:", "the weak and the poor", ["only the rich", "only leaders", "nobody"]), ("t", "Honesty and fairness are Shariah principles.", True)]),
 dict(name="Categories of Actions in Shariah",
  beats=[("Shariah classes human actions into five categories. Fard or wajib: obligatory acts like the five daily prayers, fasting in Ramadan, zakat and Hajj. Mandub (sunnah): recommended acts like extra prayers and voluntary charity. Mubah: permissible acts like eating lawful food. Makruh: disliked acts, such as wasting water. Haram: forbidden acts like theft, lying and zina.", "Five categories"	, ["fard: obligatory", "mandub: recommended", "mubah: permissible", "makruh: disliked; haram: forbidden"]),
         ("Doing a fard is rewarded and leaving it is punished. Doing a mandub is rewarded but leaving it is not punished. Mubah has neither reward nor punishment unless intention makes it good. Avoiding makruh brings reward; doing it is not a sin. Avoiding haram is rewarded and doing it is punished. Knowing the categories helps us to live correctly.", "Reward and punishment"	, ["fard: reward for doing, sin for leaving", "mandub: reward, no sin if left", "makruh: reward for leaving", "haram: sin for doing"])],
  prac=[("sort", "Which category is the action?", [("f", "Fard"), ("h", "Haram"), ("m", "Mubah")], [("Five daily prayers", "f"), ("Theft", "h"), ("Eating lawful food", "m"), ("Fasting in Ramadan", "f"), ("Lying", "h"), ("Walking in the park", "m")]),
        ("act", "Classify", "Classify ten actions into the five categories.", ["List ten actions.", "Classify each.", "Compare with a partner.", "Discuss differences."])],
  rev=("tb", "What are the categories of actions in Shariah?", ["Category", "Example"], [["Fard", "Five daily prayers"], ["Mandub", "Extra voluntary prayers"], ["Mubah", "Eating lawful food"], ["Makruh", "Wasting water"], ["Haram", "Theft, lying"]], True),
  ex=("Give an example of a haram action. (1 mark)", "Theft."),
  quiz=[("m", "Fard means:", "obligatory", ["forbidden", "optional", "disliked"]), ("m", "Haram means:", "forbidden", ["recommended", "permissible", "obligatory"]), ("t", "Mubah is permissible.", True)]),
]
GAME = [("Islamic law", "shariah"), ("Obligatory", "fard"), ("Forbidden", "haram"), ("Permissible", "mubah")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
