"""IRE Grade 8: 1.3 Selected Verses: Surah Luqman 12-19"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_ire8

ID, TITLE = "1-3", "Selected Verses: Surah Luqman 12-19"
KIQ = ["How can the teachings of these verses reform society?"]
OUT = [("a", "Read and explain the meaning of verses 12 to 15"), ("b", "Explain the teachings of verses 16 to 17"), ("c", "Explain the teachings of verses 18 to 19 and apply the teachings in daily life")]
GLOSS = [("Luqman", "A wise man mentioned in the Qur'an who advised his son."), ("Hikmah", "Wisdom."), ("Shukr", "Gratitude to Allah (S.W.T.)."), ("Shirk", "Associating partners with Allah (S.W.T.); the greatest sin."), ("Birr al-walidayn", "Kindness and obedience to parents."),
         ("Sabr", "Patience."), ("Kibr", "Arrogance and pride.")]
T = [
 dict(name="Verses 12 to 15: Gratitude, Tawhid and Parents",
  beats=[("In verse 12 Allah (S.W.T.) says that He gave Luqman wisdom and told him to be grateful to Allah. Whoever is grateful is grateful for his own benefit, and whoever is ungrateful, Allah is free of need and worthy of praise. In verse 13 Luqman tells his son: O my son, do not associate anything with Allah. Associating partners with Him is a great injustice.", "Gratitude and tawhid", ["v 12: wisdom; be grateful to Allah", "gratitude benefits the grateful", "v 13: do not join partners with Allah", "shirk is a great injustice"]),
         ("Verses 14 and 15 teach about parents. Allah commands man to be good to his parents. His mother carried him in weakness upon weakness and weaned him after two years. Be grateful to Allah and to your parents. If they strive to make you associate partners with Allah, do not obey them in that, yet keep company with them in this world with kindness.", "Parents"	, ["v 14: be good to parents", "mother bore him in hardship", "thank Allah and your parents", "v 15: do not obey in shirk, but stay kind"])],
  prac=[("match", "Match the verse to the teaching", [("Verse 12", "Be grateful to Allah"), ("Verse 13", "Do not join partners with Allah"), ("Verse 14", "Be good to your parents"), ("Verse 15", "Obey parents except in disobedience to Allah")]), ("act", "Chart", "Write verses 12 to 15 with their meaning on a chart.", ["Write the verses.", "Write the meaning.", "Add lessons.", "Display."])],
  rev=("tb", "What do Surah Luqman verses 12 to 15 teach?", ["Verse", "Teaching"], [["12", "Be grateful to Allah (S.W.T.)"], ["13", "Do not associate partners with Allah (shirk)"], ["14", "Be good to parents; gratitude to Allah and to them"], ["15", "Do not obey parents in shirk but keep kind company with them"]], False),
  ex=("According to verse 13, what did Luqman advise his son? (1 mark)", "Not to associate anything with Allah (S.W.T.)."),
  quiz=[("m", "The greatest sin in Islam is:", "shirk", ["lying", "hunger", "sleeping"]), ("m", "Verse 14 commands us to be good to:", "our parents", ["our enemies only", "no one", "strangers only"]), ("t", "Luqman was given wisdom by Allah.", True)]),
 dict(name="Verses 16 and 17: Allah Knows All; Prayer and Patience",
  beats=[("In verse 16 Luqman tells his son that even if something is the weight of a mustard seed, hidden in a rock, in the heavens or in the earth, Allah will bring it forth. Allah is subtle and well aware. This teaches that Allah (S.W.T.) knows and sees everything we do, so we should do good and avoid evil even in secret.", "Allah knows everything", ["even a mustard seed is known", "hidden in a rock or the heavens", "Allah is subtle and well aware", "do good even in secret"]),
         ("In verse 17 Luqman advises: O my son, establish prayer, enjoin what is right, forbid what is wrong, and be patient over what befalls you; indeed, that is of the matters requiring resolve. These are four duties: keeping up salah, commanding good, forbidding evil, and patience. Together they build a strong, responsible Muslim and a good society.", "Four duties", ["establish prayer", "enjoin what is right", "forbid what is wrong", "be patient"])],
  prac=[("sort", "Is it taught in verses 16 and 17?", [("y", "Taught"), ("n", "Not taught")], [("Allah knows even a mustard seed", "y"), ("Establish prayer", "y"), ("Be patient over what befalls you", "y"), ("Hide wrongdoing from people", "n"), ("Forbid what is wrong", "y")]), ("act", "Role-play", "Role-play enjoining good and forbidding evil politely.", ["Choose a situation.", "Act it.", "Discuss the manner.", "Report."])],
  rev=("ul", "What do verses 16 and 17 of Surah Luqman teach?", ["Allah (S.W.T.) <b>knows everything</b>, even something as small as a mustard seed.", "<b>Establish prayer</b> (salah).", "<b>Enjoin good and forbid evil</b>.", "Be <b>patient</b> in hardship."], True),
  ex=("List the four duties Luqman advised his son in verse 17. (4 marks)", "Establish prayer, enjoin good, forbid evil and be patient."),
  quiz=[("m", "The mustard seed in verse 16 shows that Allah:", "knows everything", ["is far", "forgets", "does not see"]), ("m", "Which is NOT in verse 17?", "Hoard wealth", ["Establish prayer", "Enjoin good", "Be patient"]), ("t", "Patience is part of Luqman's advice.", True)]),
 dict(name="Verses 18 and 19: Humility and Good Manners",
  beats=[("In verse 18 Luqman says: Do not turn your cheek in contempt toward people and do not walk through the earth exultantly. Indeed, Allah does not like everyone self-deluded and boastful. This forbids arrogance, pride and looking down on others. A Muslim is humble and respectful to everyone, whatever their status.", "Humility", ["do not look down on people", "do not walk proudly", "Allah dislikes the boastful", "be humble to all"]),
         ("In verse 19 Luqman says: Be moderate in your pace and lower your voice; indeed, the harshest of sounds is the voice of donkeys. Moderation in walking and speaking shows good manners and self-control. We should not shout, boast or be noisy, and should speak politely to parents, teachers and elders, in class and in public places.", "Moderation and manners", ["be moderate in your pace", "lower your voice", "harshest voice is the donkey's", "speak politely"])],
  prac=[("sort", "Is it the manner taught in verses 18 and 19?", [("y", "Yes"), ("n", "No")], [("Speaking in a low voice", "y"), ("Shouting at others", "n"), ("Walking humbly", "y"), ("Boasting about wealth", "n"), ("Respecting everyone", "y")]), ("act", "Apply", "List ways of applying verses 12 to 19 at home, school and mosque.", ["List 5 ways.", "Share.", "Make a pledge.", "Practise one."])],
  rev=("ul", "How can the teachings of Surah Luqman 12-19 reform society?", ["<b>Gratitude and tawhid</b>: worship Allah alone.", "<b>Kindness to parents</b> builds strong families.", "<b>Prayer, enjoining good, forbidding evil and patience</b> build a good community.", "<b>Humility and good manners</b> remove arrogance and noise."], True),
  ex=("State two lessons from verses 18 and 19 of Surah Luqman. (2 marks)", "Do not be proud and lower your voice."),
  quiz=[("m", "Verse 19 advises us to:", "lower our voice", ["shout", "run", "boast"]), ("m", "Verse 18 forbids:", "arrogance", ["gratitude", "patience", "prayer"]), ("t", "A Muslim should be humble.", True)])
]
GAME = [("A wise man who advised his son", "luqman"), ("Associating partners with Allah", "shirk"), ("Gratitude to Allah", "shukr"), ("Patience", "sabr")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_ire8.GLOSS.get(ID, []), more_ire8.extend(ID, T), GAME, hero='baraka')
