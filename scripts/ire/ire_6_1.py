"""IRE Grade 9: 6.1 Domestic Violence"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "6-1", "Domestic Violence"
KIQ = ["What does Islam say about domestic violence?", "How can domestic violence be curbed?"]
OUT = [("a", "Explain the causes of domestic violence"), ("b", "Assess the effects of domestic violence on the family"), ("c", "Describe measures to curb domestic violence")]
GLOSS = [("Domestic violence", "Abuse or violence between family members in the home."), ("Mawaddah", "Love between spouses."), ("Rahmah", "Mercy and compassion."), ("Counselling", "Guidance from a trained person to solve problems."), ("Abuse", "Harmful treatment of another person."), ("Mediation", "Helping two sides reach an agreement."), ("Ihsan", "Doing good and treating others kindly."), ("Dignity", "The worth and respect every person deserves.")]

T = [
 dict(name="Causes of Domestic Violence",
  beats=[("Domestic violence is abuse by one family member towards another: physical, emotional, sexual or economic. Islam teaches love and mercy between spouses: And among His signs is that He created for you mates that you may find tranquillity in them, and He placed between you affection and mercy (Q 30:21). Violence goes against this teaching.", "What it is"	, ["abuse between family members", "physical, emotional, sexual, economic", "Islam teaches love and mercy (Q 30:21)", "violence goes against Islam"]),
         ("Causes: alcohol and drug abuse, poverty and unemployment, lack of communication, jealousy and suspicion, unfaithfulness, ignorance of rights and duties, harmful cultural beliefs, anger and stress, a history of violence in the family, early marriage, and misuse of religious texts. Many of these can be solved through education, counselling and faith.", "Causes"	, ["alcohol and drugs", "poverty and stress", "jealousy and poor communication", "harmful beliefs and anger"])],
  prac=[("sort", "Is it a cause of domestic violence?", [("y", "Cause"), ("n", "Not a cause")], [("Alcohol abuse", "y"), ("Open communication", "n"), ("Poverty and stress", "y"), ("Mutual respect", "n"), ("Jealousy", "y")]),
        ("act", "Discuss", "Discuss the causes of domestic violence in groups.", ["List five causes.", "Group them.", "Suggest solutions.", "Present."])],
  rev=("ul", "What does Islam say about domestic violence?", ["Islam teaches <b>love and mercy</b> in the home (Q 30:21).", "Causes: <b>alcohol</b>, poverty, jealousy, anger, poor communication.", "Violence goes against the teachings of Islam."], True),
  ex=("Give two causes of domestic violence. (2 marks)", "Alcohol abuse and poverty."),
  quiz=[("m", "Q 30:21 speaks of:", "affection and mercy between spouses", ["war", "trade", "travel"]), ("m", "A cause of domestic violence is:", "alcohol abuse", ["respect", "prayer", "honesty"]), ("t", "Islam teaches love and mercy in marriage.", True)]),
 dict(name="Effects of Domestic Violence",
  beats=[("Domestic violence harms everyone. On spouses: injuries, fear, depression, loss of self-esteem, divorce and sometimes death. On children: fear, trauma, poor school performance, running away, copying violence, and psychological problems. On the family: broken trust and a home without peace.", "On the family"	, ["injuries, fear, depression", "divorce or death", "trauma in children", "a home without peace"]),
         ("On the community: violence spreads, children may become street children or criminals, and healthcare, courts and police are burdened. It also stains the image of Islam, since the Prophet (S.A.W.) was never violent to his family. He said: The best of you are the best to their families (Tirmidhi).", "On the community"	, ["violence spreads", "street children and crime", "burden on services", "the best are best to their families"])],
  prac=[("sort", "Who is affected?", [("s", "Spouses"), ("c", "Children"), ("o", "Community")], [("Depression", "s"), ("Poor school performance", "c"), ("Increase in crime", "o"), ("Fear and trauma", "c"), ("Divorce", "s"), ("Burden on courts", "o")]),
        ("act", "Case study", "Discuss a case study of domestic violence.", ["Read the case.", "List the effects.", "Suggest actions.", "Present."])],
  rev=("ul", "What are the effects of domestic violence?", ["On spouses: <b>injury</b>, depression, divorce.", "On children: <b>trauma</b> and poor performance.", "On the community: crime and burden on services."], True),
  ex=("Quote the Hadith about the best of people. (1 mark)", "The best of you are the best to their families."),
  quiz=[("m", "A child's effect from violence is:", "trauma", ["joy", "peace", "wealth"]), ("m", "The Prophet said the best are best to their:", "families", ["enemies", "rivals", "strangers"]), ("t", "Domestic violence harms children.", True)]),
 dict(name="Curbing Domestic Violence",
  beats=[("Islam gives guidance to curb domestic violence. Treat spouses with kindness: live with them in kindness (Q 4:19). Solve problems by talking, patience and forgiveness. When there is conflict, involve elders or arbiters from both families to reconcile them (Q 4:35), and seek counselling.", "Islamic guidance"	, ["live with kindness (Q 4:19)", "talk, patience and forgiveness", "involve elders (Q 4:35)", "seek counselling"]),
         ("Other measures: teach rights and duties in marriage, avoid alcohol and drugs, teach anger management, help the poor, report abuse to the elders, police, chiefs or helplines, and protect victims. Governments pass laws against domestic violence, such as the Protection Against Domestic Violence Act. Everyone should speak up and not stay silent.", "Practical measures"	, ["teach rights and duties", "anger management", "report abuse", "laws protect victims"])],
  prac=[("match", "Match the problem to the measure", [("Conflict between spouses", "Involve elders to reconcile"), ("Anger", "Anger management"), ("Abuse happening", "Report to the authorities"), ("Ignorance of rights", "Teach rights and duties")]),
        ("act", "Role play", "Role-play a family seeking reconciliation.", ["Choose roles: spouses and elders.", "Discuss the problem calmly.", "Reach a solution.", "Reflect."])],
  rev=("ul", "How can domestic violence be curbed?", ["Live with <b>kindness</b> (Q 4:19).", "Seek <b>reconciliation</b> through elders (Q 4:35) and counselling.", "<b>Report</b> abuse; laws protect victims."], True),
  ex=("Give two measures to curb domestic violence. (2 marks)", "Counselling and reporting abuse."),
  quiz=[("m", "Q 4:35 advises:", "involving arbiters from both families", ["revenge", "silence", "separation without talk"]), ("m", "We should report abuse to:", "the authorities", ["no one", "strangers", "friends only"]), ("t", "Victims should be protected.", True)]),
]
GAME = [("Abuse between family members", "domestic violence"), ("Love between spouses", "mawaddah"), ("Mercy", "rahmah"), ("Helping two sides agree", "mediation")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
