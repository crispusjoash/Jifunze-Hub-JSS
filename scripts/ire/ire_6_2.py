"""IRE Grade 9: 6.2 Iddah"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "6-2", "Iddah"
KIQ = ["What is iddah and why is it observed?", "What are the rules of iddah for a divorcee and a widow?"]
OUT = [("a", "Describe the iddah for a divorcee and a widow in Islam"), ("b", "Explain the rationale for observing iddah"), ("c", "Appreciate iddah as an act of ibadah")]
GLOSS = [("Iddah", "The waiting period a woman observes after divorce or the death of her husband."), ("Talaq", "Divorce."), ("Widow", "A woman whose husband has died."), ("Divorcee", "A woman who has been divorced."), ("Lineage", "Family descent."), ("Ibadah", "Worship; acts done to obey Allah."), ("Mourning (ihdad)", "The period of simple, restrained living by a widow."), ("Sakinah", "Peace and tranquillity.")]

T = [
 dict(name="Rules of Iddah",
  beats=[("Iddah is the waiting period a woman observes after her marriage ends, before she can marry another man. For a divorced woman who still has her monthly courses, the iddah is three menstrual cycles (Q 2:228). For one who no longer has courses or has not yet had them, it is three months (Q 65:4).", "Divorcee"	, ["three menstrual cycles (Q 2:228)", "three months if no courses (Q 65:4)", "pregnant woman: until delivery", "she lives in the marital home"]),
         ("For a pregnant woman, whether divorced or widowed, the iddah ends when she delivers the child (Q 65:4). For a widow, the iddah is four months and ten days (Q 2:234). During this period she observes mourning: she avoids adornment and perfume, does not marry or accept a proposal, and generally stays in her home, leaving only for necessary reasons.", "Widow and pregnant woman"	, ["pregnant: until delivery", "widow: four months and ten days (Q 2:234)", "mourning: no adornment", "do not marry in iddah"])],
  prac=[("match", "Match the woman to her iddah", [("Divorcee with courses", "Three menstrual cycles"), ("Divorcee without courses", "Three months"), ("Pregnant woman", "Until she gives birth"), ("Widow", "Four months and ten days")]),
        ("act", "Research", "Research the rules of iddah and present them.", ["List the types of iddah.", "Quote the verses.", "Make a chart.", "Present."])],
  rev=("tb", "What are the rules of iddah?", ["Woman", "Length"], [["Divorcee with courses", "Three menstrual cycles (Q 2:228)"], ["Divorcee without courses", "Three months (Q 65:4)"], ["Pregnant", "Until delivery (Q 65:4)"], ["Widow", "Four months and ten days (Q 2:234)"]], True),
  ex=("How long is the iddah of a widow? (1 mark)", "Four months and ten days."),
  quiz=[("m", "The iddah of a pregnant woman ends:", "when she delivers", ["after a week", "after a year", "at once"]), ("m", "The iddah of a widow is:", "four months and ten days", ["one month", "one year", "ten days"]), ("t", "A woman does not marry during iddah.", True)]),
 dict(name="Rationale for Iddah",
  beats=[("Iddah has wise purposes. It confirms whether the woman is pregnant, so that the lineage of children is clear and protected. It gives the couple time to reconsider and return in the case of a revocable divorce (Q 65:1). It shows respect for the marriage which has ended, and for the memory of the dead husband.", "Purposes"	, ["clear lineage", "time to reconsider", "respect for the marriage", "respect for the dead husband"]),
         ("It also gives the woman time to heal, mourn and plan her future, and protects her from hasty decisions. It protects the rights of the woman (such as maintenance during the iddah of a divorcee) and of the children. Iddah shows that Islam treats marriage as a serious bond and looks after women's welfare.", "Protecting the woman"	, ["time to heal and mourn", "protects from hasty decisions", "maintenance in iddah", "marriage is a serious bond"])],
  prac=[("sort", "Is it a purpose of iddah?", [("y", "Purpose"), ("n", "Not a purpose")], [("Confirming pregnancy and lineage", "y"), ("Punishing the woman", "n"), ("Time for the couple to reconsider", "y"), ("Time to mourn and heal", "y"), ("Preventing education", "n")]),
        ("act", "Group discussion", "Discuss the wisdom behind iddah.", ["List four purposes.", "Link to a verse.", "Discuss how it protects the woman.", "Report."])],
  rev=("ul", "Why is iddah observed?", ["Confirms <b>pregnancy</b> and protects lineage.", "Gives time to <b>reconsider</b> (Q 65:1).", "Gives time to <b>mourn</b> and plan; protects the woman."], True),
  ex=("Give two reasons for iddah. (2 marks)", "To confirm pregnancy and to give time to mourn."),
  quiz=[("m", "Iddah protects:", "lineage", ["trade", "taxes", "travel"]), ("m", "A revocable divorce gives time to:", "reconsider", ["marry another", "forget", "quarrel"]), ("t", "The divorcee receives maintenance during iddah.", True)]),
 dict(name="Iddah as an Act of Worship",
  beats=[("Observing iddah is obedience to Allah, and so it is an act of ibadah. A Muslim woman observes it with sincerity and patience, trusting Allah's wisdom. Allah rewards patience and obedience. The community should support women in iddah with respect, comfort and help where needed.", "Obedience to Allah"	, ["obedience to Allah", "sincerity and patience", "Allah rewards patience", "community support"]),
         ("Divine guidance is for the good of the individual and society. We should respect those in iddah, not pressure them to marry or to break the rules, support widows and divorcees, and teach younger people the rules. Understanding iddah helps youths to appreciate the care Islam gives to family life.", "Respecting the rules"	, ["respect those in iddah", "do not pressure them", "support widows", "teach the rules"])],
  prac=[("sort", "How should the community treat a woman in iddah?", [("y", "Appropriate"), ("n", "Inappropriate")], [("Comforting her", "y"), ("Pressuring her to marry", "n"), ("Helping with needs", "y"), ("Ridiculing her", "n"), ("Respecting her mourning", "y")]),
        ("act", "Reflection", "Reflect on how iddah shows Islam's care for family.", ["Write three points.", "Link to ibadah.", "Share.", "Pray for widows."])],
  rev=("ul", "Why is iddah an act of ibadah?", ["It is <b>obedience</b> to Allah.", "Observed with <b>patience</b> and sincerity.", "The community should <b>support</b> women in iddah."], True),
  ex=("What is ibadah? (1 mark)", "Worship; acts done to obey Allah."),
  quiz=[("m", "Ibadah means:", "worship", ["trade", "travel", "play"]), ("m", "Women in iddah deserve:", "respect and support", ["ridicule", "pressure", "neglect"]), ("t", "Iddah shows that marriage is a serious bond.", True)]),
]
GAME = [("The waiting period after divorce or death", "iddah"), ("Divorce", "talaq"), ("Worship", "ibadah"), ("Family descent", "lineage")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
