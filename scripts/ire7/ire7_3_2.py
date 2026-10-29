"""IRE Grade 7: 3.2 Shirk"""
from h7 import *

ID, TITLE = "3-2", "Shirk"
KIQ = ["Why should a Muslim avoid shirk?", "How can a Muslim avoid shirk?"]
OUT = [("a", "Describe the types of shirk"), ("b", "Describe the ways in which shirk is manifested"), ("c", "Explain the effects of shirk"), ("d", "Perform acts free of shirk and recognise belief in One God as the foundation of Iman")]
GLOSS = [("Shirk", "Associating partners with Allah (S.W.T.)."), ("Shirk akbar", "Major shirk, which takes a person out of Islam."), ("Shirk asghar", "Minor shirk, such as showing off in deeds."), ("Riya", "Showing off in worship."), ("Tawbah", "Repentance; turning back to Allah (S.W.T.)."), ("Talisman (tamima)", "A charm worn for protection or luck.")]
T = [
 tp("Types of Shirk",
  ("Shirk is the greatest sin: to make anything a partner with Allah (S.W.T.) in His lordship, His names and attributes, or in worship (4:48; 31:13). There are two types. Major shirk (akbar) is to worship anyone besides Allah, pray to idols or ask the dead and others for what only Allah can give. It takes a person out of Islam.", "Major shirk", ["partner with Allah", "greatest sin", "worshipping others besides Allah", "takes one out of Islam"]),
  ("Minor shirk (asghar) is smaller but still serious. It includes riya (showing off in good deeds), swearing by other than Allah, and believing that charms or things bring luck or protection by themselves. It does not take a person out of Islam, but it destroys the reward of the deeds and must be avoided and repented of.", "Minor shirk", ["riya: showing off", "swearing by other than Allah", "trusting charms for luck", "destroys reward; repent"]),
  [("sort", "Major or minor shirk?", [("a", "Major (akbar)"), ("s", "Minor (asghar)")], [("Praying to an idol", "a"), ("Showing off in prayer", "s"), ("Asking the dead for help", "a"), ("Swearing by other than Allah", "s"), ("Trusting a charm to bring luck", "s")]), ("act", "Research", "Search for the types of shirk and make notes.", ["Use reference books.", "Define shirk.", "Write the two types.", "Share."])],
  ("What are the types of shirk?", ["<b>Major shirk</b>: worshipping others besides Allah; leaves Islam.", "<b>Minor shirk</b>: showing off, swearing by others, trusting charms.", "Shirk is the <b>greatest sin</b> (4:48)."]),
  ("Name the two types of shirk. (2 marks)", "Major shirk (akbar) and minor shirk (asghar)."),
  [("m", "The greatest sin in Islam is:", "shirk", ["lateness", "forgetting", "sleeping"]), ("m", "Showing off in worship is:", "minor shirk", ["Tawheed", "Iman", "Zakat"]), ("t", "Shirk means making partners with Allah.", True)]),
 tp("How Shirk Is Manifested",
  ("Shirk is shown in many ways: bowing to or praying to idols, graves, trees, rivers or stones; asking the dead or others for help; believing in magic, witchcraft, fortune-telling and horoscopes; wearing charms and amulets for protection; and believing that leaders or things have powers equal to Allah.", "Ways", ["worshipping idols, graves, trees", "asking others for what only Allah gives", "magic, witchcraft, fortune-telling", "charms and amulets"]),
  ("It is also shown by showing off in worship, following the desires of the heart over Allah's commands, loving anyone or anything more than Allah, and swearing by other than Allah. A Muslim must be careful and ask scholars when unsure. Skits can be used to teach how to refuse shirk in the community.", "Others", ["showing off in worship", "loving anything more than Allah", "swearing by others", "ask scholars when unsure"]),
  [("sort", "Is it shirk?", [("y", "Shirk"), ("n", "Not shirk")], [("Visiting a witchdoctor for protection", "y"), ("Praying to Allah alone", "n"), ("Wearing an amulet for luck", "y"), ("Reading the Qur'an for guidance", "n"), ("Bowing before a statue", "y")]), ("act", "Skit", "Perform a skit showing how shirk happens and how a Muslim refuses it.", ["Plan a scene.", "Show the temptation.", "Show the refusal.", "Discuss."])],
  ("How is shirk manifested?", ["Praying to <b>idols, graves, trees</b> or the dead.", "Believing in <b>magic, fortune-telling and charms</b>.", "<b>Showing off</b> and loving others more than Allah."]),
  ("State two ways in which shirk is manifested. (2 marks)", "Wearing charms for protection and consulting fortune-tellers."),
  [("m", "Consulting a witchdoctor is:", "shirk", ["Tawheed", "Swalah", "Zakat"]), ("m", "A charm for protection is:", "a form of shirk", ["a pillar of Islam", "an act of Hajj", "a prayer"]), ("t", "Praying to a grave is shirk.", True)]),
 tp("Effects of Shirk",
  ("Effects: if a person dies in major shirk without repentance, Allah (S.W.T.) does not forgive them, and the deeds are lost (4:48; 39:65). Shirk lowers the dignity of a person who bows to creation, brings fear, superstition and confusion, and makes people depend on falsehood.", "On the person", ["not forgiven without repentance", "deeds lost", "fear and superstition", "loss of dignity"]),
  ("In society shirk divides people, leads to cheating by fake healers, wastes money, delays proper medical help, and weakens trust in Allah. The remedy is repentance (tawbah), learning Tawheed, relying on Allah (S.W.T.), and saying the dua for protection from shirk.", "In society and remedy", ["divides and cheats people", "wastes money; delays medical help", "repent (tawbah)", "learn Tawheed"]),
  [("match", "Match the effect", [("Dying in major shirk unrepented", "Not forgiven"), ("Fake healers", "People lose money"), ("Fear of charms", "Weak trust in Allah"), ("Tawbah", "Returning to Allah")]), ("act", "Pair discussion", "Discuss the effects of shirk and present in class.", ["List effects.", "Group them.", "Suggest remedies.", "Present."])],
  ("What are the effects of shirk?", ["Not forgiven if one dies in <b>major shirk</b> without repentance.", "<b>Fear, superstition</b> and loss of dignity.", "<b>Divides</b> society and wastes money."]),
  ("State two effects of shirk. (2 marks)", "Loss of deeds and fear or superstition."),
  [("m", "A remedy for shirk is:", "tawbah", ["more charms", "lying", "gossip"]), ("m", "Shirk makes people:", "depend on falsehood", ["trust Allah more", "strong in Iman", "wise"]), ("t", "Allah forgives all who repent sincerely.", True)]),
 tp("Acts Free of Shirk and One God as the Foundation of Iman",
  ("Acts free of shirk: say the Shahada sincerely, pray only to Allah (S.W.T.), ask only Him for help, use medicine and seek treatment from doctors while trusting Allah, refuse magic and charms, avoid showing off, and swear only by Allah when needed. Teach others kindly about Tawheed.", "Acts free of shirk", ["sincere Shahada", "dua to Allah only", "medicine and trust in Allah", "refuse charms; avoid riya"]),
  ("Belief in One God is the foundation of Iman. The other articles of Iman, belief in angels, books, prophets, the Last Day and destiny, rest on it. A Muslim who holds Tawheed firmly enjoys peace and strength and gains success in both worlds.", "Foundation", ["One God is the foundation", "other pillars rest on it", "gives peace and strength", "success in both worlds"]),
  [("order", "Order the steps to remove shirk from our lives", ["Learn Tawheed", "Recognise acts of shirk", "Repent sincerely", "Replace them with acts free of shirk"]), ("act", "Reflection", "Write three things you will do to keep your Iman free of shirk.", ["Think.", "Write.", "Share.", "Practise."])],
  ("How can we perform acts free of shirk?", ["Worship and ask <b>only Allah</b>.", "Use <b>medicine</b> but trust Allah.", "<b>Avoid</b> magic, charms and showing off."]),
  ("State two acts free of shirk. (2 marks)", "Making dua to Allah alone and refusing charms."),
  [("m", "The foundation of Iman is belief in:", "One God", ["many gods", "luck", "charms"]), ("m", "A person avoids shirk by:", "worshipping Allah alone", ["following magic", "boasting", "wasting"]), ("t", "Seeking medical treatment goes against Tawheed.", False)])
]
GAME = [("Associating partners with Allah", "shirk"), ("Showing off in worship", "riya"), ("Repentance", "tawbah"), ("Belief that Allah is One", "tawheed")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
