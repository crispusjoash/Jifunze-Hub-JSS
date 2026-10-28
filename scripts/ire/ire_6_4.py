"""IRE Grade 9: 6.4 Polygamy in Islam"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "6-4", "Polygamy in Islam"
KIQ = ["Why did Islam allow polygamy under conditions?", "What are the conditions for polygamy?"]
OUT = [("a", "Explain the reasons for polygamy in Islam for social stability"), ("b", "Justify the reasons for the Prophet's multiple marriages"), ("c", "State the conditions for polygamy in Islam")]
GLOSS = [("Polygamy", "Marriage to more than one spouse; in Islam, a man may marry up to four wives under conditions."), ("Monogamy", "Marriage to one spouse."), ("Justice (adl)", "Fair and equal treatment."), ("Widow", "A woman whose husband has died."), ("Orphan", "A child who has lost a parent."),
         ("Maintenance", "Financial support for food, clothing and housing."), ("Ummul Mu'minin", "Mothers of the Believers: the wives of the Prophet (S.A.W.)."), ("Alliance", "A bond of friendship between groups.")]

T = [
 dict(name="Reasons for Polygamy in Islam",
  beats=[("Before Islam, men married any number of women with no limits. Islam limited polygamy to four wives at most and attached strict conditions (Q 4:3). The verse was revealed in the context of caring for orphans and widows after the battle of Uhud, when many men died. Polygamy was allowed to protect the weak, not for pleasure.", "Islam limits polygamy"	, ["no limit before Islam", "limited to four (Q 4:3)", "after the battle of Uhud", "to protect orphans and widows"]),
         ("Reasons that may justify it: widows and orphans needing protection after wars and disasters, an imbalance between the numbers of men and women, the illness or inability of a first wife to bear children, and avoiding illegal relationships. It brings social stability when done with justice. It is permitted, not encouraged; monogamy remains the general pattern.", "Reasons"	, ["widows and orphans", "more women than men", "illness or childlessness", "avoids illegal relationships"])],
  prac=[("sort", "Is it a valid reason for polygamy in Islam?", [("y", "Valid reason"), ("n", "Not a valid reason")], [("Protecting widows and orphans", "y"), ("Showing off wealth", "n"), ("A first wife unable to have children", "y"), ("Mistreating the first wife", "n"), ("Avoiding illegal relationships", "y")]),
        ("act", "Group discussion", "Discuss the reasons for polygamy in Islam.", ["List four reasons.", "Link to Q 4:3.", "Discuss responsibility.", "Present."])],
  rev=("ul", "Why did Islam allow polygamy under conditions?", ["Limited to <b>four</b> wives (Q 4:3).", "To protect <b>widows</b> and orphans.", "It brings stability when done with <b>justice</b>."], True),
  ex=("What is the maximum number of wives in Islam? (1 mark)", "Four."),
  quiz=[("m", "Q 4:3 limits wives to:", "four", ["two", "ten", "unlimited"]), ("m", "Polygamy is allowed to protect:", "widows and orphans", ["the rich", "the strong", "kings"]), ("t", "Monogamy is the general pattern.", True)]),
 dict(name="The Prophet's Marriages",
  beats=[("Prophet Muhammad (S.A.W.) married Khadijah, his first wife, at 25 and remained married to her alone until she died, about 25 years. Only after her death, in his 50s, did he marry again. Most of his later marriages had social, educational and humanitarian purposes, not desire.", "Khadijah"	, ["married Khadijah at 25", "monogamous for 25 years", "later marriages for good reasons", "not for desire"]),
         ("Reasons: to give protection to widows (like Sawdah and Umm Salamah), to build bonds and ties of peace between tribes (like Juwayriyyah and Safiyyah), to teach women's matters through his wives (like Aishah), and to show the law in practice (like Zaynab bint Jahsh). His wives are the Mothers of the Believers and passed on his teachings.", "Reasons"	, ["protection of widows", "ties between tribes", "women's education: Aishah", "to show the law in practice"])],
  prac=[("match", "Match the marriage to its reason", [("Sawdah and Umm Salamah", "Protecting widows"), ("Juwayriyyah and Safiyyah", "Building ties of peace"), ("Aishah", "Teaching women's matters"), ("Khadijah", "First wife, monogamy for 25 years")]),
        ("act", "Research", "Research the reasons for the Prophet's marriages.", ["Choose three wives.", "Find each reason.", "Make a chart.", "Present."])],
  rev=("ul", "What were the reasons for the Prophet's multiple marriages?", ["He was married to <b>Khadijah</b> alone for about 25 years.", "To protect <b>widows</b> and build ties between tribes.", "To <b>teach</b> and pass on the faith through his wives."], True),
  ex=("Who was the Prophet's first wife? (1 mark)", "Khadijah."),
  quiz=[("m", "The Prophet's first wife was:", "Khadijah", ["Aishah", "Hafsah", "Sawdah"]), ("m", "His wives are called:", "Mothers of the Believers", ["Queens", "Teachers", "Sisters"]), ("t", "Most later marriages had social purposes.", True)]),
 dict(name="Conditions for Polygamy",
  beats=[("The Qur'an sets conditions. First, justice: But if you fear that you will not be just, then marry only one (Q 4:3). A man must treat his wives equally in maintenance, housing, time and kindness. Second, the ability to support all wives and children financially. Third, a limit of four wives at most.", "Main conditions"	, ["justice among the wives", "ability to support them", "no more than four", "if you fear injustice, marry one"]),
         ("The Qur'an adds: You will never be able to be just between wives, however much you desire to (Q 4:129), meaning perfect equality in feelings is not possible, but one must avoid obvious injustice. Other conditions: the wives' consent and rights are respected, the first wife is not harmed, and children are cared for. If the conditions cannot be met, polygamy is not allowed.", "Q 4:129 and more"	, ["perfect equality of feelings is impossible", "avoid obvious injustice", "respect the wives' rights", "if conditions are not met, do not"])],
  prac=[("sort", "Is it a condition for polygamy?", [("y", "Condition"), ("n", "Not a condition")], [("Justice among wives", "y"), ("Wealth for showing off", "n"), ("Ability to support all", "y"), ("Neglecting the first wife", "n"), ("Not more than four", "y")]),
        ("act", "Debate", "Debate the conditions for polygamy.", ["List three conditions.", "Quote the verses.", "Discuss challenges.", "Summarise."])],
  rev=("ul", "What are the conditions for polygamy?", ["<b>Justice</b> among wives (Q 4:3).", "<b>Ability to support</b> all wives and children.", "<b>Not more than four</b> wives."], True),
  ex=("Name two conditions for polygamy. (2 marks)", "Justice and ability to support."),
  quiz=[("m", "The main condition for polygamy is:", "justice", ["wealth only", "age", "fame"]), ("m", "If a man fears he cannot be just, he should marry:", "one", ["two", "three", "four"]), ("t", "A man must be able to support all his wives.", True)]),
]
GAME = [("Marriage to more than one spouse", "polygamy"), ("Marriage to one spouse", "monogamy"), ("Fair treatment", "justice"), ("Wives of the Prophet", "mothers of the believers")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
