"""IRE Grade 7: 6.1 Marriage"""
from h7 import *

ID, TITLE = "6-1", "Marriage"
KIQ = ["Why is marriage important in Islam?", "What are the rights of a husband and wife in Islam?"]
OUT = [("a", "Explain the purpose of marriage as a means of fulfilling one's faith"), ("b", "State the conditions for a valid marriage in Islam"), ("c", "Describe the rights and responsibilities of a husband and wife and regard marriage as the basis of a family")]
GLOSS = [("Nikah", "Marriage contract in Islam."), ("Mahr", "The gift the husband gives the wife at marriage."), ("Wali", "The guardian of the bride."), ("Ijab and qabul", "Offer and acceptance in the marriage contract."), ("Shahidi", "Witness; two Muslim witnesses are needed."), ("Mawadda wa rahma", "Love and mercy between spouses.")]
T = [
 tp("Purpose of Marriage",
  ("Marriage (nikah) is a Sunnah of the Prophet (S.A.W.) and half of one's faith. Its purposes are to obey Allah (S.W.T.), to protect oneself from sin and keep chastity, to find love and peace in companionship (30:21), to have children and continue the human race, and to build a family and a stable society.", "Purposes", ["obey Allah, follow the Sunnah", "keep chastity", "love and peace (30:21)", "children and family"]),
  ("Marriage also teaches responsibility, shared work and patience. It makes a lawful home for children where they are cared for and taught about Allah (S.W.T.). A Muslim who marries to keep chastity and to please Allah earns reward. Marriage links families and strengthens the community.", "Benefits", ["responsibility and patience", "a lawful home for children", "reward for the sincere", "links families"]),
  [("match", "Match the purpose with its meaning", [("Chastity", "Protection from sin"), ("Mawadda wa rahma", "Love and mercy"), ("Children", "Continuing the human race"), ("Family", "Basis of a stable society")]), ("act", "Group discussion", "Discuss the purpose of marriage and share in class.", ["List purposes.", "Give examples.", "Make notes.", "Share."])],
  ("What is the purpose of marriage in Islam?", ["To <b>obey Allah</b> and follow the Sunnah.", "To <b>keep chastity</b> and find <b>love and peace</b> (30:21).", "To have <b>children</b> and build a <b>family</b>."]),
  ("State two purposes of marriage in Islam. (2 marks)", "To keep chastity and to build a family."),
  [("m", "Marriage in Arabic is:", "nikah", ["swalah", "zakat", "hajj"]), ("m", "The Qur'an says spouses find:", "love and mercy", ["hatred", "anger", "revenge"]), ("t", "Marriage is a Sunnah of the Prophet (S.A.W.).", True)]),
 tp("Conditions for a Valid Marriage",
  ("For a valid Islamic marriage these are needed: both the man and the woman agree freely, without force; the bride's guardian (wali) gives her in marriage; two Muslim witnesses are present; the mahr is agreed and given to the bride; and the offer (ijab) and acceptance (qabul) are made.", "Conditions", ["free consent of both", "bride's guardian (wali)", "two witnesses", "mahr agreed and given"]),
  ("Other points: the spouses must be Muslims (a Muslim man may also marry a chaste woman of the people of the Book as the Qur'an allows) and not be close relatives forbidden to marry. They must be of age and able to take responsibility. Marriage is announced openly, and a wedding feast (walima) is encouraged. Secret and forced marriages are not allowed.", "Other rules", ["not close relatives", "of age and ready", "announce it openly; walima", "no forced marriage"]),
  [("order", "Order the steps of a valid nikah", ["Both agree freely", "Guardian and witnesses are present", "Mahr is agreed", "Ijab and qabul are said", "Marriage is announced and walima held"]), ("act", "Notes", "Discuss in groups the conditions of a valid marriage and make notes.", ["List conditions.", "Explain each.", "Make notes.", "Share."])],
  ("What are the conditions of a valid marriage?", ["<b>Free consent</b> of both partners.", "<b>Wali</b>, <b>two witnesses</b> and <b>mahr</b>.", "<b>Ijab and qabul</b>; announced openly."]),
  ("State three conditions of a valid marriage in Islam. (3 marks)", "Free consent, two witnesses and mahr."),
  [("m", "The gift the husband gives the wife is:", "mahr", ["zakat", "sadaqa", "fitra"]), ("m", "A valid marriage needs how many witnesses?", "two", ["none", "one", "ten"]), ("t", "A forced marriage is valid in Islam.", False)]),
 tp("Rights and Responsibilities in Marriage",
  ("The husband's responsibilities: to provide for the family, protect and treat his wife with love and respect (4:19), to be fair and to teach family members about Islam. The wife's rights include the mahr, maintenance, kind treatment and respect. She also has the right to own property and keep her own wealth.", "Husband and wife's rights", ["husband provides and protects", "treats wife kindly (4:19)", "wife: mahr, maintenance, respect", "wife owns her property"]),
  ("The wife's responsibilities: to be faithful, to look after the home and children in cooperation with her husband, and to respect him. Both should consult one another, be patient, forgive, and make the home peaceful. Rights and responsibilities are shared; good marriages are the basis of a strong family.", "Shared responsibilities", ["wife is faithful and respects", "cares for home together", "consult and forgive", "family built on mercy"]),
  [("sort", "Whose responsibility is this?", [("h", "Husband"), ("w", "Wife"), ("b", "Both")], [("Providing for the family", "h"), ("Being faithful", "b"), ("Consulting one another", "b"), ("Giving the mahr", "h"), ("Caring for the children together", "b")]), ("act", "Dramatisation", "Dramatise a couple practising their rights and responsibilities.", ["Plan roles.", "Act.", "Discuss.", "Share."])],
  ("What are the rights and responsibilities in marriage?", ["Husband: <b>provide and protect</b>, treat his wife kindly.", "Wife: <b>faithful, respectful</b>, owns her wealth, receives <b>mahr</b>.", "Both: <b>consult, forgive</b> and raise children well."]),
  ("State two responsibilities of a husband. (2 marks)", "Providing for the family and treating his wife kindly."),
  [("m", "A wife has the right to:", "mahr and maintenance", ["no property", "being ignored", "being abused"]), ("m", "A good marriage is based on:", "love and mercy", ["fear", "revenge", "pride"]), ("t", "A husband should treat his wife kindly.", True)])
]
GAME = [("Marriage contract in Islam", "nikah"), ("Gift from husband to wife", "mahr"), ("Guardian of the bride", "wali"), ("Wedding feast", "walima")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
