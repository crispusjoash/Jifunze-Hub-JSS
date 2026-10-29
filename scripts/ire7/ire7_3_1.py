"""IRE Grade 7: 3.1 Significance of Tawheed"""
from h7 import *

ID, TITLE = "3-1", "Significance of Tawheed"
KIQ = ["Why do Muslims believe in Tawheed?", "How is Tawheed manifested in a Muslim?"]
OUT = [("a", "Explain the significance of Tawheed in the life of a Muslim"), ("b", "Describe ways of showing belief in Tawheed and appreciate it as the basis of faith")]
GLOSS = [("Tawheed", "Believing that Allah (S.W.T.) is One and that He alone is worshipped."), ("Iman", "Faith; belief in the heart, speech and action."), ("Ibadah", "Worship; all deeds that please Allah (S.W.T.)."), ("Tawakkul", "Trusting Allah (S.W.T.) after doing one's best."), ("Shahada", "The declaration of faith that there is no god but Allah and Muhammad is His Messenger.")]
T = [
 tp("Significance of Tawheed",
  ("Tawheed means believing that Allah (S.W.T.) is One in His lordship, in His names and attributes, and in worship (112:1-4). It is the first pillar of Iman and the basis of Islam. All the Prophets from Adam to Muhammad (S.A.W.) called people to Tawheed (16:36).", "Meaning", ["Allah is One", "Surah Al-Ikhlas 112", "basis of Islam", "all prophets called to it"]),
  ("Significance: Tawheed frees people from fear of anyone but Allah, gives peace of mind and trust in Him, unites believers, gives purpose in life, and is required for forgiveness and Paradise. Without Tawheed no deed is accepted. It makes a Muslim honest, humble and hopeful.", "Why it matters", ["freedom from fear of others", "peace and trust in Allah", "unites believers", "needed for acceptance of deeds"]),
  [("match", "Match the benefit of Tawheed", [("Peace of mind", "Trust in Allah alone"), ("Unity", "All believers worship One God"), ("Purpose", "Living to please Allah"), ("Acceptance", "Deeds are accepted")]), ("act", "Class presentation", "Research the significance of Tawheed and present in groups.", ["Research.", "Make notes.", "Discuss.", "Present."])],
  ("Why is Tawheed significant?", ["It is the <b>basis of Islam</b> and the first pillar of Iman.", "It gives <b>peace, trust and unity</b>.", "It is needed for <b>acceptance of deeds</b>."]),
  ("State two benefits of belief in Tawheed. (2 marks)", "Peace of mind and unity of believers."),
  [("m", "Tawheed means believing that Allah is:", "One", ["Two", "Three", "Many"]), ("m", "Tawheed is the:", "basis of Islamic faith", ["end of Islam", "part of trade", "name of a city"]), ("t", "All the Prophets called people to Tawheed.", True)]),
 tp("Showing Belief in Tawheed",
  ("A Muslim shows belief in Tawheed by saying the Shahada, worshipping Allah (S.W.T.) alone through Swalah, fasting, Zakat and Hajj, making dua only to Him, asking for help only from Him, swearing only by His name, and trusting Him (tawakkul).", "In worship", ["Shahada", "worship Allah alone", "dua only to Allah", "trust in Allah"]),
  ("In daily life Tawheed is shown by being honest, grateful for blessings, patient in hardship, avoiding magic, charms and fortune-telling, respecting Allah's creation, and refusing to bow to anything or anyone except Allah. A Muslim loves Tawheed and teaches others about it with wisdom.", "In daily life", ["honest and grateful", "patient in hardship", "no magic or fortune-telling", "respect Allah's creation"]),
  [("sort", "Does it show belief in Tawheed?", [("y", "Shows Tawheed"), ("n", "Does not")], [("Making dua to Allah alone", "y"), ("Wearing a charm for protection", "n"), ("Thanking Allah for food", "y"), ("Asking a fortune-teller about the future", "n"), ("Trusting Allah after doing one's best", "y")]), ("act", "Role play", "Role play ways of showing belief in Tawheed.", ["Plan scenes.", "Act.", "Discuss.", "Share."])],
  ("How can a Muslim show belief in Tawheed?", ["<b>Worship Allah alone</b> and make dua to Him.", "<b>Trust</b> and thank Allah.", "<b>Avoid</b> charms, magic and fortune-telling."]),
  ("State two ways a Muslim shows belief in Tawheed. (2 marks)", "Worshipping Allah alone and making dua to Him only."),
  [("m", "A sign of Tawheed is:", "making dua to Allah alone", ["wearing charms", "asking fortune-tellers", "praying to idols"]), ("m", "Tawakkul means:", "trusting Allah", ["fearing people", "boasting", "wasting"]), ("t", "Tawheed is the basis of Islamic faith.", True)])
]
GAME = [("Belief that Allah is One", "tawheed"), ("Faith", "iman"), ("Worship", "ibadah"), ("Trusting Allah", "tawakkul")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
