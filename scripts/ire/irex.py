"""Extra IRE topics from RATIONALISED-GRADE-9-IRE-NOTES.pdf, appended to the matching modules.  ext(ID, OUT, T) -> (OUT, T)."""

def _t(name, b1, b2, prac, rev, ex, quiz):
    return dict(name=name, beats=[b1, b2], prac=prac, rev=rev, ex=ex, quiz=quiz)

X = {}
X["3-1"] = [
 ("Describe the signs of the Last Day, intercession, Paradise and Hell", _t("Signs of the Last Day and the Two Abodes",
  ("There are signs before the Last Day. Minor signs include the spread of immorality and injustice. Major signs include the appearance of the Dajjal (Antichrist), the return of Isa (A.S.), the coming of the Mahdi, Gog and Magog, the smoke, the beast, the sun rising from the west and three earthquakes. The Prophet (S.A.W.) said the Hour will not come until ten signs appear (Sahih Muslim 2911).", "Minor and major signs", ["minor: immorality and injustice", "major: Dajjal, Isa, Mahdi", "Gog and Magog, the smoke, the beast", "the sun rising from the west"]),
  ("On the Last Day the Prophet, angels and the righteous may intercede by Allah's permission (Q 19:87), so that some receive mercy even if their deeds fell short. After judgement there are two eternal abodes: Paradise (Jannah), the reward of the righteous, where there is no pain or sorrow (Q 18:107), and Hell (Jahannam), the punishment of those who rejected faith or did severe wrong (Q 78:21-22).", "Intercession, Jannah and Jahannam", ["intercession only by Allah's permission", "Jannah: eternal bliss (Q 18:107)", "Jahannam: punishment (Q 78:21-22)", "Allah is just and merciful"]),
  [("sort", "Is it a minor sign or a major sign of the Last Day?", [("m", "Minor sign"), ("j", "Major sign")], [("Spread of immorality", "m"), ("The Dajjal appears", "j"), ("Spread of injustice", "m"), ("The sun rises from the west", "j"), ("Return of Isa (A.S.)", "j"), ("Gog and Magog", "j")]),
   ("match", "Match the term to its meaning", [("Jannah", "Paradise, the reward of the righteous"), ("Jahannam", "Hell, the punishment of wrongdoers"), ("Intercession", "Pleading for others by Allah's permission"), ("Dajjal", "The Antichrist, a major sign")])],
  ("ul", "What are the signs of the Last Day and the two eternal abodes?", ["<b>Minor</b> signs: immorality and injustice. <b>Major</b> signs: Dajjal, Isa, Mahdi, sun from the west.", "<b>Intercession</b> is by Allah's permission only (Q 19:87).", "<b>Jannah</b> for the righteous; <b>Jahannam</b> for wrongdoers."], True),
  ("Name two major signs of the Last Day. (2 marks)", "The Dajjal and the sun rising from the west."),
  [("m", "A major sign of the Last Day is:", "the sun rising from the west", ["a rain shower", "a festival", "a market day"]), ("m", "Intercession on the Last Day is by:", "Allah's permission", ["any person's wish", "wealth", "chance"]), ("t", "Jannah is the reward of the righteous.", True)])),
]
X["4-1"] = [
 ("Identify the sources and schools of Shariah", _t("Sources and Schools of Shariah",
  ("Shariah has four main sources. The Qur'an is the primary source, with Allah's direct revelation. The Hadith or Sunnah, the sayings, actions and approvals of the Prophet (S.A.W.), explain and add to the Qur'an. Ijma is the consensus of scholars on a question when the Qur'an and Hadith give no direct ruling. Qiyas is reasoning by analogy, applying the principle of a similar case to a new one.", "The four sources", ["Qur'an: the primary source", "Hadith or Sunnah", "Ijma: consensus of scholars", "Qiyas: analogy"]),
  ("Shariah is interpreted in different schools of thought (madhahib). The four Sunni schools are the Hanafi, widely followed in South Asia and Turkey; the Maliki, in North and West Africa; the Shafi'i, in East Africa, South-East Asia and parts of Arabia; and the Hanbali, in parts of the Arabian Peninsula. The Shia also have their own interpretation. In East Africa, including coastal Kenya, most Muslims follow the Shafi'i school.", "Schools of thought", ["Hanafi, Maliki, Shafi'i, Hanbali", "Shafi'i: East Africa and South-East Asia", "Shia have their own interpretation", "differences are in details, not basics"]),
  [("match", "Match the source to its meaning", [("Qur'an", "The primary source: Allah's revelation"), ("Hadith", "Sayings and actions of the Prophet"), ("Ijma", "Consensus of scholars"), ("Qiyas", "Reasoning by analogy")]),
   ("match", "Match the school to where it is common", [("Hanafi", "South Asia and Turkey"), ("Maliki", "North and West Africa"), ("Shafi'i", "East Africa"), ("Hanbali", "Parts of Arabia")])],
  ("tb", "What are the sources and schools of Shariah?", ["Sources", "Schools"], [["Qur'an", "Hanafi"], ["Hadith", "Maliki"], ["Ijma", "Shafi'i (East Africa)"], ["Qiyas", "Hanbali"]], True),
  ("Name the four sources of Shariah. (4 marks)", "Qur'an, Hadith, ijma and qiyas."),
  [("m", "Qiyas is:", "reasoning by analogy", ["a prayer", "a fast", "a journey"]), ("m", "The school common in East Africa is the:", "Shafi'i", ["Hanafi", "Hanbali", "Maliki"]), ("t", "The Qur'an is the primary source of Shariah.", True)])),
 ("Describe the devotional acts in Shariah", _t("Devotional Acts in Shariah",
  ("The devotional acts, or ibadat, include the five pillars. The Shahada is the declaration that there is no god but Allah and that Muhammad is His messenger. Salat is prayer five times a day: Fajr (dawn), Dhuhr (noon), Asr (mid-afternoon), Maghrib (sunset) and Isha (night); it is obligatory unless one is excused by illness or other valid reasons (Q 20:14). Zakat is compulsory charity of 2.5 percent of wealth each year to the poor and needy.", "Shahada, salat and zakat", ["Shahada: declaration of faith", "five daily prayers", "Fajr, Dhuhr, Asr, Maghrib, Isha", "zakat: 2.5 percent to the needy"]),
  ("Saum is fasting from dawn to sunset in Ramadan, except for those excused by illness. Hajj is the pilgrimage to Makkah, once in a lifetime for those who are able. Other acts of devotion include reciting the Qur'an, du'a (supplication), dhikr (remembrance of Allah) and voluntary charity. These acts bring closeness to Allah, self-discipline, unity and care for the poor.", "Saum, hajj and more", ["saum: fasting in Ramadan", "hajj: pilgrimage once if able", "Qur'an, du'a, dhikr", "closeness to Allah and discipline"]),
  [("order", "Put the five daily prayers in order", ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]),
   ("match", "Match the act to its meaning", [("Shahada", "Declaration of faith"), ("Zakat", "Compulsory charity of 2.5 percent"), ("Saum", "Fasting in Ramadan"), ("Hajj", "Pilgrimage to Makkah")])],
  ("ul", "What are the devotional acts in Shariah?", ["<b>Shahada</b>, five daily <b>salat</b>, <b>zakat</b> (2.5 percent), <b>saum</b> and <b>hajj</b>.", "Also Qur'an recitation, du'a and dhikr.", "They bring closeness to Allah, discipline and unity."], True),
  ("State the fraction of wealth given as zakat. (1 mark)", "2.5 percent."),
  [("m", "Zakat is usually:", "2.5 percent of wealth yearly", ["half of wealth", "10 percent of food", "nothing"]), ("m", "Salat at sunset is:", "Maghrib", ["Fajr", "Dhuhr", "Isha"]), ("t", "Hajj is a pilgrimage to Makkah.", True)])),
 ("Explain the protection of dignity, intellect, life and property", _t("Maqasid: Protecting Dignity, Intellect, Life and Property",
  ("Beyond protecting religion, Shariah protects intellect, life, property and dignity. Intellect is a gift from Allah, so Muslims must seek knowledge and avoid intoxicants and harmful excess. Life is sacred: murder is forbidden, and self-harm is also forbidden. Property is a trust from Allah, to be earned lawfully, protected and used well; theft, fraud and corruption are forbidden and contracts protect both parties.", "Intellect, life and property", ["intellect: seek knowledge; avoid intoxicants", "life is sacred; no murder or self-harm", "property is a trust; no theft or fraud", "honour contracts"]),
  ("Dignity: every human being, whatever their race, status or religion, deserves respect. Islam forbids insults, backbiting, slander and false accusation, and protects privacy and honour. These objectives keep society just and safe: harm is removed and benefit is promoted.", "Dignity", ["every person deserves respect", "no insults, backbiting or slander", "privacy and honour protected", "removes harm; promotes benefit"]),
  [("sort", "Which objective does it protect?", [("i", "Intellect"), ("l", "Life"), ("p", "Property"), ("d", "Dignity")], [("Forbidding alcohol", "i"), ("Forbidding murder", "l"), ("Forbidding theft", "p"), ("Forbidding slander", "d"), ("Seeking knowledge", "i"), ("Honouring contracts", "p")])],
  ("ul", "How does Shariah protect intellect, life, property and dignity?", ["<b>Intellect</b>: seek knowledge; forbid intoxicants.", "<b>Life</b>: murder is forbidden. <b>Property</b>: theft and fraud are forbidden.", "<b>Dignity</b>: no insults or slander."], True),
  ("Give two ways Shariah protects property. (2 marks)", "It forbids theft and fraud."),
  [("m", "Slander violates:", "dignity", ["intellect", "life", "land"]), ("m", "Property in Islam is a:", "trust from Allah", ["curse", "game", "mystery"]), ("t", "Every human being deserves respect.", True)])),
]
X["4-2"] = [
 ("Describe the steps of tawbah", _t("Steps of Tawbah",
  ("The scholars describe the steps of repentance. First, recognise the sin and understand that it is wrong. Second, feel genuine regret and remorse for it and for its effect on your relationship with Allah. Third, stop the sin at once and commit not to return. Fourth, make a firm resolve never to repeat it. Fifth, seek Allah's forgiveness through sincere du'a and by calling on His names.", "Five steps", ["recognise the sin", "feel genuine regret", "stop the sin at once", "firm resolve; ask Allah's forgiveness"]),
  ("If the sin involved a person's rights, return what is owed or seek forgiveness. Allah says that He loves those who repent (Q 2:222) and that He forgives all sins to those who turn to Him (Q 39:53). Tawbah is accepted for deliberate and unintentional sins, until death approaches. A Muslim should also perform good deeds and avoid places and friends that lead to sin.", "After repentance", ["return others' rights", "Allah loves those who repent (Q 2:222)", "accepted until death approaches", "do good deeds; avoid temptations"]),
  [("order", "Put the steps of tawbah in order", ["Recognise the sin", "Feel genuine regret", "Stop the sin", "Make a firm resolve", "Ask Allah for forgiveness"]),
   ("act", "Reflect", "Write the steps of tawbah in your own words.", ["Write five steps.", "Give an example for each.", "Add a verse.", "Share."])],
  ("ol", "What are the steps of tawbah?", ["<b>Recognise</b> the sin.", "Feel genuine <b>regret</b>.", "<b>Stop</b> the sin.", "Make a firm <b>resolve</b>.", "Ask Allah for <b>forgiveness</b>."], True),
  ("State the first step of tawbah. (1 mark)", "Recognising the sin."),
  [("m", "The last step of tawbah is:", "seeking Allah's forgiveness", ["repeating the sin", "hiding it", "boasting"]), ("m", "Allah loves those who:", "repent", ["boast", "gossip", "steal"]), ("t", "Tawbah is accepted for unintentional sins too.", True)])),
]

def ext(ID, OUT, T):
    if ID not in X: return OUT, T
    OUT = list(OUT); T = list(T)
    for o, t in X[ID]: OUT.append(('+', o)); T.append(t)
    return OUT, T
