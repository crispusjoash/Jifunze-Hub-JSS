"""IRE Grade 7: 5.2 Virtues in Islam"""
from h7 import *

ID, TITLE = "5-2", "Virtues in Islam"
KIQ = ["Why should a Muslim be truthful?", "Why is it important for a Muslim to forgive?"]
OUT = [("a", "Explain Islamic teachings on truthfulness"), ("b", "Explain Islamic teachings on forgiveness"), ("c", "Assess the significance of truthfulness and forgiveness and practise them")]
GLOSS = [("Sidq", "Truthfulness; saying and doing what is true."), ("Kadhib", "Lying; saying what is false."), ("Afw", "Forgiveness; pardoning a person who wronged you."), ("Integrity", "Being honest and having strong moral principles."), ("Harmony", "Living together in peace.")]
T = [
 tp("Truthfulness in Islam",
  ("Truthfulness (sidq) is to speak the truth, to keep promises and to be honest in deeds. Allah (S.W.T.) commands believers to fear Him and be with the truthful (9:119). The Prophet (S.A.W.) was known as As-Sadiq Al-Amin, the truthful and trustworthy, even before prophethood.", "Meaning", ["speaking the truth", "keeping promises", "be with the truthful (9:119)", "the Prophet: As-Sadiq Al-Amin"]),
  ("The Prophet (S.A.W.) said that truthfulness leads to righteousness, and righteousness leads to Paradise; lying leads to wickedness, and wickedness leads to the Fire (Bukhari and Muslim). Lying is a sign of a hypocrite. A Muslim should be truthful in speech, in trade, in exams and at home.", "Teachings", ["truthfulness leads to Paradise", "lying leads to the Fire", "lying is a sign of hypocrisy", "be truthful everywhere"]),
  [("sort", "Truthfulness or lying?", [("t", "Truthfulness"), ("l", "Lying")], [("Admitting a mistake", "t"), ("Cheating in an exam", "l"), ("Keeping a promise", "t"), ("Giving a false excuse", "l"), ("Telling the exact price in trade", "t")]), ("act", "Discussion", "Discuss Islamic teachings on truthfulness in groups and present.", ["Read the verses.", "List teachings.", "Give examples.", "Present."])],
  ("What does Islam teach about truthfulness?", ["<b>Speak the truth</b> and keep promises (9:119).", "Truthfulness leads to <b>righteousness and Paradise</b>.", "Lying is a sign of <b>hypocrisy</b>."]),
  ("State two teachings of Islam on truthfulness. (2 marks)", "Speak the truth and keep promises."),
  [("m", "The Prophet (S.A.W.) was known as:", "As-Sadiq Al-Amin", ["Abu Jahl", "Al-Fatih", "Al-Walid"]), ("m", "Truthfulness leads to:", "righteousness", ["wickedness", "pride", "quarrel"]), ("t", "A Muslim should be truthful in trade.", True)]),
 tp("Forgiveness in Islam",
  ("Forgiveness (afw) is to pardon those who have wronged us and not take revenge when we are able to. Allah (S.W.T.) praises those who restrain anger and pardon people (3:134), and says: let them pardon and overlook; would you not like Allah to forgive you? (24:22).", "Meaning", ["pardon those who wronged us", "restrain anger", "3:134 praises forgiving", "24:22: would you not like Allah to forgive you?"]),
  ("The Prophet (S.A.W.) forgave the people of Makkah who had harmed him when he returned there with victory, saying: go, you are free. Forgiveness does not mean allowing injustice; a wrong may still be reported when needed. A Muslim forgives and asks forgiveness from Allah (S.W.T.) and from people.", "The example", ["the Prophet forgave Makkah", "go, you are free", "forgiving is not allowing injustice", "ask forgiveness too"]),
  [("order", "Order the steps of forgiving", ["Control anger", "Think of Allah's forgiveness", "Pardon the person", "Restore the relationship"]), ("act", "Research", "Search for the significance of forgiveness and make notes.", ["Read verses.", "List benefits.", "Make notes.", "Share."])],
  ("What does Islam teach about forgiveness?", ["<b>Pardon</b> those who wronged you (24:22).", "<b>Restrain anger</b> (3:134).", "The Prophet (S.A.W.) <b>forgave the people of Makkah</b>."]),
  ("State two teachings on forgiveness in Islam. (2 marks)", "Pardon people who wronged you and restrain anger."),
  [("m", "Forgiveness means:", "pardoning someone", ["taking revenge", "ignoring Allah", "hiding the truth"]), ("m", "The Prophet (S.A.W.) forgave the people of:", "Makkah", ["Rome", "Yemen", "Egypt"]), ("t", "Forgiveness does not mean allowing injustice to continue.", True)]),
 tp("Significance and Practice of Truthfulness and Forgiveness",
  ("Truthfulness and forgiveness bring harmony, trust, peace and unity. They reduce quarrels, anger and revenge, protect families and communities from conflict, and bring reward and forgiveness from Allah (S.W.T.). A truthful and forgiving person is respected and has peace of heart.", "Significance", ["harmony and trust", "less quarrel and revenge", "reward from Allah", "peace of heart"]),
  ("To practise: speak truth even when it is hard, keep your promises, apologise quickly, forgive classmates and family, and make dua for those who wronged you. Learners may dramatise acts of truthfulness and forgiveness and record short videos to share responsibly with the teacher's guidance.", "Practice", ["speak truth even when hard", "keep promises", "apologise and forgive", "share good videos responsibly"]),
  [("sort", "Is it a way to practise the virtue?", [("y", "Practises it"), ("n", "Does not")], [("Apologising to a friend", "y"), ("Telling a lie to avoid punishment", "n"), ("Forgiving a sibling", "y"), ("Taking revenge", "n"), ("Keeping a secret you promised", "y")]), ("act", "Dramatisation", "Dramatise acts of truthfulness and forgiveness in school and record a short video with permission.", ["Plan roles.", "Act.", "Record safely.", "Share."])],
  ("Why are truthfulness and forgiveness important?", ["They bring <b>harmony and trust</b>.", "They reduce <b>quarrels and revenge</b>.", "They earn <b>reward</b> from Allah (S.W.T.)."]),
  ("State two benefits of forgiveness in society. (2 marks)", "It reduces quarrels and brings peace."),
  [("m", "Truthfulness and forgiveness bring:", "harmony", ["conflict", "hatred", "revenge"]), ("m", "A good way to practise forgiveness is to:", "apologise and pardon", ["take revenge", "quarrel", "gossip"]), ("t", "Truthfulness and forgiveness reduce conflict.", True)])
]
GAME = [("Truthfulness", "sidq"), ("Forgiveness", "afw"), ("Lying", "kadhib"), ("Living together in peace", "harmony")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
