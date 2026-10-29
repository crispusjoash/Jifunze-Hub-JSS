"""IRE Grade 7: 4.3 Saum"""
from h7 import *

ID, TITLE = "4-3", "Saum"
KIQ = ["What are the benefits of Saum in the life of a Muslim?"]
OUT = [("a", "Describe the types of Saum: Fardh, Sunnah, Nadhir, Kaffara and Qadha"), ("b", "Assess the significance of Saum for spiritual growth and health"), ("c", "Observe Saum to earn taqwa and appreciate it")]
GLOSS = [("Saum", "Fasting; abstaining from food, drink and sexual relations from dawn to sunset with the intention to worship."), ("Fardh", "Obligatory."), ("Nadhir", "A fast promised to Allah (S.W.T.) by a vow."), ("Kaffara", "A fast to make up for breaking certain rules."), ("Qadha", "Making up missed fasts."), ("Taqwa", "God-consciousness; fear of displeasing Allah (S.W.T.).")]
T = [
 tp("Types of Saum",
  ("Fardh fasting is the fast of Ramadan, the fourth pillar of Islam (2:183-185); it is obligatory on every adult Muslim who is healthy and not travelling. Sunnah fasts are voluntary fasts the Prophet (S.A.W.) encouraged, such as Mondays and Thursdays, the six days of Shawwal, the day of Arafah, Ashura and the white days.", "Fardh and Sunnah", ["Ramadan is obligatory", "fourth pillar of Islam", "Sunnah: Mondays and Thursdays", "six days of Shawwal, Arafah, Ashura"]),
  ("Nadhir is a fast a person has vowed to Allah (S.W.T.) and must fulfil. Kaffara is a fast to make up for breaking certain rules, such as breaking a Ramadan fast on purpose or breaking an oath. Qadha means making up the days of Ramadan missed because of illness, travel or other valid reasons.", "Nadhir, Kaffara and Qadha", ["Nadhir: a vow fulfilled", "Kaffara: make-up for breaking a rule", "Qadha: replace missed days", "valid reasons: illness, travel"]),
  [("match", "Match the fast with its meaning", [("Fardh", "The obligatory fast of Ramadan"), ("Sunnah", "A voluntary fast the Prophet (S.A.W.) encouraged"), ("Nadhir", "A fast promised by a vow"), ("Qadha", "Making up missed fasts")]), ("act", "Chart", "Make a chart of the types of Saum and present in class.", ["Research.", "Draw the chart.", "Give examples.", "Present."])],
  ("What are the types of Saum?", ["<b>Fardh</b>: Ramadan.", "<b>Sunnah</b>: voluntary, e.g. Mondays and Thursdays.", "<b>Nadhir</b> (vow), <b>Kaffara</b> (atonement) and <b>Qadha</b> (making up)."]),
  ("Name three types of Saum. (3 marks)", "Fardh, Sunnah and Qadha."),
  [("m", "The obligatory fast is in the month of:", "Ramadan", ["Rajab", "Muharram", "Shawwal"]), ("m", "Making up missed fasts is called:", "Qadha", ["Nadhir", "Sunnah", "Fardh"]), ("t", "Fasting on Mondays and Thursdays is Sunnah.", True)]),
 tp("Significance of Saum",
  ("Saum is for Allah (S.W.T.) and He rewards it Himself. It trains self-control, patience, humility and thankfulness, reminds us of the hungry and poor, strengthens love for the Qur'an, and teaches discipline. A fast also guards the tongue and body from sin: lying, quarrels and bad speech.", "Spiritual", ["for Allah, rewarded by Him", "self-control and patience", "remembering the poor", "guards the tongue"]),
  ("Fasting has health benefits too. It gives the digestive system rest, builds discipline in eating, and may help to reduce some lifestyle diseases when done properly. The sick, young children, travellers, pregnant and breastfeeding women have exemptions, and they should follow guidance and consult a doctor. We relate this to health education in Integrated Science.", "Health", ["rest for the digestive system", "discipline in eating", "may reduce lifestyle diseases", "exemptions for the sick and travellers"]),
  [("sort", "Is it a benefit of Saum?", [("y", "Benefit"), ("n", "Not a benefit")], [("Self-control", "y"), ("Remembering the hungry", "y"), ("Lying and quarrelling", "n"), ("Patience", "y"), ("Greed", "n")]), ("act", "Poem", "Compose a short poem on the benefits of Saum and recite it.", ["Think of benefits.", "Write rhymes.", "Practise.", "Recite."])],
  ("What is the significance of Saum?", ["Trains <b>self-control, patience and humility</b>.", "Reminds us of the <b>poor</b>.", "Has <b>health</b> benefits and brings <b>taqwa</b>."]),
  ("State two benefits of Saum. (2 marks)", "It teaches self-control and reminds us of the poor."),
  [("m", "Saum teaches:", "self-control", ["greed", "laziness", "pride"]), ("m", "Saum is performed to earn:", "taqwa", ["wealth only", "fame", "praise"]), ("t", "Saum guards the tongue from lying and quarrels.", True)]),
 tp("Observing Saum and Earning Taqwa",
  ("To observe Saum well: make the intention before dawn, eat suhoor, avoid food, drink and sexual relations from dawn (Fajr) to sunset (Maghrib), break the fast with dates and water when the sun sets, and make dua. Increase prayer, Qur'an recitation and charity, and avoid lying, backbiting and anger.", "How to fast", ["intention before dawn", "suhoor", "break fast at sunset", "avoid sins; do more good"]),
  ("The aim of fasting is taqwa (2:183). A Muslim who fasts with sincerity grows closer to Allah (S.W.T.), leaves bad habits and cares for others. We appreciate Saum by taking part joyfully, encouraging others, and thanking Allah (S.W.T.) for the chance to fast.", "Taqwa", ["aim is taqwa (2:183)", "closer to Allah", "leave bad habits", "care for others"]),
  [("order", "Order the day of a fasting person", ["Make the intention and eat suhoor", "Fast from dawn", "Pray and read the Qur'an", "Break the fast at sunset"]), ("act", "Reflection", "Write three ways you will improve your behaviour during Ramadan.", ["Think.", "Write.", "Share.", "Practise."])],
  ("How do we observe Saum and earn taqwa?", ["Make the <b>intention</b>, eat <b>suhoor</b> and fast to sunset.", "Do more <b>good</b> and avoid <b>sin</b>.", "The aim is <b>taqwa</b> (2:183)."]),
  ("State two things a fasting Muslim avoids. (2 marks)", "Food and drink from dawn to sunset; lying and backbiting."),
  [("m", "A fast is broken at:", "sunset", ["dawn", "noon", "midnight"]), ("m", "The meal before dawn is:", "suhoor", ["iftar", "Eid", "wudu"]), ("t", "The aim of fasting is taqwa.", True)])
]
GAME = [("Fasting", "saum"), ("Making up missed fasts", "qadha"), ("God-consciousness", "taqwa"), ("The meal before dawn", "suhoor")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
