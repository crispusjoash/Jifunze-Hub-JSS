"""IRE Grade 7: 6.2 Trade and Finance in Islam"""
from h7 import *

ID, TITLE = "6-2", "Trade and Finance in Islam"
KIQ = ["How do Muslims spend their income?", "Why should Muslims spend their income in a halal manner?", "Why are some sources of earning considered haram in Islam?"]
OUT = [("a", "Identify the halal and haram sources of earning"), ("b", "Describe the legitimate ways of spending income"), ("c", "Analyse the effects of spending income in haram ways"), ("d", "Explain the importance of lawful earnings as ibadah and apply it")]
GLOSS = [("Halal", "What is allowed in Islam."), ("Haram", "What is forbidden in Islam."), ("Riba", "Interest; extra payment on a loan, which is forbidden."), ("Rizq", "Provision from Allah (S.W.T.)."), ("Israf", "Wasting wealth."), ("Sadaqa", "Charity given for Allah's sake.")]
T = [
 tp("Halal and Haram Sources of Earning",
  ("Allah (S.W.T.) commands believers to earn from lawful sources and to eat from what is good (2:168). Halal sources include honest employment, farming, fair trade, business, crafts and professional skills, payment for work done, inheritance, gifts and the lawful profit from partnership.", "Halal sources", ["honest work and employment", "farming and fair trade", "crafts and skills", "inheritance and gifts"]),
  ("Haram sources include theft, robbery, bribery and corruption, cheating in trade, riba (interest), gambling, selling alcohol and drugs, selling forbidden goods, fraud and taking the property of orphans. Islam forbids them because they harm individuals and society (2:275; 5:90).", "Haram sources", ["theft, robbery, corruption", "bribery and cheating", "riba and gambling", "selling drugs and alcohol"]),
  [("sort", "Halal or haram source of earning?", [("h", "Halal"), ("x", "Haram")], [("Selling vegetables honestly", "h"), ("Taking a bribe", "x"), ("Teaching and being paid", "h"), ("Gambling", "x"), ("Selling drugs", "x")]), ("act", "Research", "Search for halal and haram sources of earning and present in pairs.", ["Search.", "List.", "Prepare.", "Present."])],
  ("What are halal and haram sources of earning?", ["<b>Halal</b>: honest work, farming, fair trade, skills.", "<b>Haram</b>: theft, bribery, riba, gambling, selling drugs.", "Allah commands <b>lawful earnings</b> (2:168)."]),
  ("State two haram sources of earning. (2 marks)", "Bribery and gambling."),
  [("m", "A halal source of income is:", "honest trade", ["theft", "bribery", "gambling"]), ("m", "Interest is called:", "riba", ["zakat", "sadaqa", "mahr"]), ("t", "Selling drugs is a haram source of income.", True)]),
 tp("Legitimate Ways of Spending Income",
  ("A Muslim spends income on halal needs: food, clothing, shelter, health and education for self and family; paying Zakat and giving sadaqa; helping relatives, orphans and the needy; paying debts; saving for the future and investing in halal businesses. Spending on the family is an act of worship.", "Halal spending", ["family needs and education", "Zakat and sadaqa", "helping relatives and the needy", "pay debts; save for the future"]),
  ("Islam teaches moderation: not to waste (israf) and not to be stingy. The servants of the Most Merciful are those who are neither extravagant nor miserly but between the two (25:67). A Muslim plans a budget and spends according to priorities. We relate this to business skills.", "Moderation", ["not wasteful (israf)", "not stingy", "25:67: the middle way", "plan a budget"]),
  [("match", "Match the spending with its type", [("School fees for a child", "Needs of the family"), ("Zakat", "Duty to Allah"), ("Helping an orphan", "Sadaqa"), ("Buying drugs", "Haram, a waste")]), ("act", "Role play", "Role play the benefits of spending income in legitimate ways.", ["Plan a family scene.", "Show a budget.", "Act.", "Discuss."])],
  ("What are legitimate ways of spending income?", ["Family <b>needs</b>, Zakat and <b>sadaqa</b>.", "Helping <b>relatives and the needy</b>; saving.", "<b>Moderation</b>: neither wasteful nor stingy (25:67)."]),
  ("State two legitimate ways of spending income. (2 marks)", "Paying Zakat and providing for the family."),
  [("m", "Wasting wealth is called:", "israf", ["sadaqa", "hajj", "nikah"]), ("m", "Islam teaches spending in:", "moderation", ["wastefulness", "stinginess", "secret only"]), ("t", "Spending on the family is an act of worship.", True)]),
 tp("Effects of Spending Income in Haram Ways",
  ("Spending in haram ways, for example on alcohol, drugs, gambling or immoral entertainment, brings harm: poverty and debt, addiction, family quarrels, crime, bad health and loss of blessing (barakah). Allah (S.W.T.) does not accept duas and deeds made with haram wealth.", "Effects", ["poverty and debt", "addiction and bad health", "family quarrels and crime", "loss of barakah"]),
  ("The Prophet (S.A.W.) taught that on the Day of Judgement a person will be asked how they earned their wealth and how they spent it (Tirmidhi). A Muslim therefore keeps honest records, avoids waste and haram spending, and repents when they have made a mistake, returning rights to those they have wronged.", "Accountability", ["asked how earned and spent", "keep honest records", "avoid waste and haram", "repent and return rights"]),
  [("sort", "Is it halal spending?", [("h", "Halal"), ("x", "Haram")], [("Paying school fees", "h"), ("Gambling", "x"), ("Giving charity", "h"), ("Buying alcohol", "x"), ("Buying food for the family", "h")]), ("act", "Brainstorm", "Brainstorm effects of haram spending and present in class.", ["List effects.", "Group.", "Explain.", "Present."])],
  ("What are the effects of haram spending?", ["<b>Poverty, debt, addiction</b> and family quarrels.", "<b>Loss of barakah</b>; deeds not accepted.", "We shall be asked <b>how we earned and spent</b>."]),
  ("State two effects of spending income in haram ways. (2 marks)", "Poverty and addiction."),
  [("m", "Haram spending leads to:", "loss of blessing", ["more barakah", "good health", "peace"]), ("m", "On the Day of Judgement a person will be asked about:", "how they earned and spent wealth", ["their favourite food", "their clothing colour", "the weather"]), ("t", "Haram wealth brings barakah.", False)]),
 tp("Importance of Lawful Earnings",
  ("Lawful earnings are an act of ibadah. The Prophet (S.A.W.) said that Allah is good and accepts only what is good, and that seeking halal income is a duty after the other duties. Halal earnings give acceptance of duas and prayers, barakah, a clean conscience, and respect in society.", "Importance", ["an act of ibadah", "duas are accepted", "barakah", "clean conscience"]),
  ("How to apply: choose halal work, be honest in measures and weights, avoid bribes and interest, pay Zakat, work hard and thank Allah (S.W.T.) for what you receive. Learners can apply this by being honest with pocket money, not cheating in tuck shops or exams, and saving to help others.", "Applying it", ["honest weights and measures", "avoid bribes and interest", "work hard and thank Allah", "honesty with pocket money"]),
  [("order", "Order the steps of earning lawfully", ["Choose a halal job", "Work honestly", "Pay Zakat and give sadaqa", "Thank Allah for the income"]), ("act", "Reflection", "Write three ways you will be honest with money at school.", ["Think.", "Write.", "Share.", "Practise."])],
  ("Why are lawful earnings important?", ["They are <b>ibadah</b>.", "They bring <b>barakah</b> and acceptance of duas.", "They keep a <b>clean conscience</b> and honest society."]),
  ("State two reasons why lawful earnings are important. (2 marks)", "They are acts of worship and they bring barakah."),
  [("m", "Lawful earnings bring:", "barakah", ["curses", "poverty", "shame"]), ("m", "A way to earn lawfully is:", "honest work", ["theft", "bribery", "cheating"]), ("t", "Seeking halal income is a duty.", True)])
]
GAME = [("Allowed in Islam", "halal"), ("Forbidden in Islam", "haram"), ("Interest", "riba"), ("Wasting wealth", "israf")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
