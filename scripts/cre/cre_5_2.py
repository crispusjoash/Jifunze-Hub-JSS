"""CRE Grade 9: 5.2 Responsible Parenthood"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "5-2", "Responsible Parenthood"
KIQ = ["How is responsible parenthood shown?", "What is the role of parents in shaping children's character?"]
OUT = [("a", "Describe biblical teachings on responsible parenthood"), ("b", "Discuss causes of irresponsible parenting today"), ("c", "Appraise the role of parents and guardians in shaping the character of children")]
GLOSS = [("Parenthood", "The state of being a parent."), ("Responsible parenting", "Caring for children's physical, emotional, spiritual and educational needs."), ("Discipline", "Training that teaches right behaviour."), ("Neglect", "Failing to give proper care."), ("Guardian", "A person legally responsible for a child who is not their own."), ("Character", "The set of qualities that make up a person's behaviour."), ("Role model", "A person whose behaviour others copy."), ("Nurture", "To care for and encourage growth.")]

T = [
 dict(name="Biblical Teachings on Parenthood",
  beats=[("The Bible gives clear teachings on parenthood. Children are a gift from God (Psalm 127:3). Parents are to love and teach their children God's word at all times (Deuteronomy 11:18-21; Deuteronomy 6:6-7), to train a child in the way he should go (Proverbs 22:6), to discipline in love (Proverbs 13:24) and not to exasperate them (Colossians 3:21; Ephesians 6:4).", "What parents must do"	, ["children are a gift (Psalm 127:3)", "teach God's word", "train in the right way", "discipline in love; do not exasperate"]),
         ("Children also have duties: Honour your father and your mother (Exodus 20:12), obey parents (Colossians 3:20) and listen to their advice (Proverbs 15:20). As the Lord has compassion on His children, so parents should have compassion for theirs (Psalm 103:13). Responsible parents provide food, shelter, education, health care, love and a good example.", "Children's duties and parents' provision"	, ["honour your parents", "obey and listen", "parents show compassion", "provide needs and example"])],
  prac=[("match", "Match the verse to the teaching", [("Psalm 127:3", "Children are a gift"), ("Proverbs 22:6", "Train a child in the right way"), ("Exodus 20:12", "Honour your parents"), ("Colossians 3:21", "Do not exasperate children")]),
        ("act", "Make a chart", "Make a chart of biblical teachings on parenthood.", ["Read the verses.", "Write each teaching.", "Add an example for each.", "Present."])],
  rev=("ul", "How is responsible parenthood shown?", ["<b>Love</b> and provide for children (Psalm 103:13).", "<b>Teach</b> and train them (Proverbs 22:6).", "<b>Discipline</b> in love; do not exasperate (Colossians 3:21)."], True),
  ex=("Quote one verse on parenthood. (1 mark)", "Train up a child in the way he should go (Proverbs 22:6)."),
  quiz=[("m", "Children are a gift from:", "God", ["the king", "friends", "no one"]), ("m", "Exodus 20:12 tells children to:", "honour their parents", ["leave home", "disobey", "ignore elders"]), ("t", "Parents should discipline in love.", True)]),
 dict(name="Irresponsible Parenting Today",
  beats=[("Irresponsible parenting means failing to care properly for children. Signs: neglect, abuse, favouritism, lack of discipline, harsh punishment, absence from children's lives and failing to provide basic needs.", "Signs"	, ["neglect and abuse", "favouritism", "no discipline or harsh punishment", "failing to provide needs"]),
         ("Causes today: poverty, drug and alcohol abuse, family breakdown, busy working parents, lack of parenting skills, early parenthood, peer influence, the effect of technology and a lack of faith. Eli failed to restrain his sons (1 Samuel 3:13). Solutions: parenting education, family counselling, support from church and community and prayer.", "Causes and solutions"	, ["poverty and substance abuse", "family breakdown, busy lives", "lack of parenting skills", "solutions: education and counselling"])],
  prac=[("sort", "Is it responsible or irresponsible parenting?", [("r", "Responsible"), ("i", "Irresponsible")], [("Providing food and school fees", "r"), ("Neglecting children", "i"), ("Teaching values", "r"), ("Favouring one child", "i"), ("Disciplining in love", "r"), ("Drunkenness at home", "i")]),
        ("act", "Discuss causes", "Discuss the causes of irresponsible parenting.", ["List five causes.", "Suggest solutions.", "Share with the class.", "Pray for families."])],
  rev=("ul", "What are the causes of irresponsible parenting today?", ["<b>Poverty</b> and substance abuse.", "<b>Family breakdown</b> and busy lives.", "Lack of <b>parenting skills</b>.", "Eli's failure (1 Samuel 3:13)."], True),
  ex=("Give two causes of irresponsible parenting. (2 marks)", "Poverty and drug abuse."),
  quiz=[("m", "Neglect means:", "failing to give care", ["giving gifts", "teaching", "praying"]), ("m", "Eli failed to:", "restrain his sons", ["pray", "travel", "build"]), ("t", "Parenting education can help.", True)]),
 dict(name="Parents Shaping Character",
  beats=[("Parents and guardians shape the character of children by teaching values, being role models, giving love and attention, setting limits, praying with them and encouraging education. Children copy what they see. Timothy learnt faith from his grandmother Lois and mother Eunice (2 Timothy 1:5).", "Role of parents"	, ["teach values", "be role models", "love and attention", "Timothy's faith from Lois and Eunice"]),
         ("Good character in children: honesty, respect, responsibility, kindness, self-discipline. Parents should listen, communicate openly, spend time together and correct mistakes gently. Children should appreciate their parents. Write a poem or thank-you card to your parents or guardians.", "Good character"	, ["honesty, respect, responsibility", "listen and talk openly", "spend time together", "thank your parents"])],
  prac=[("match", "Match the parent action to the result", [("Being a role model", "Children copy good behaviour"), ("Listening to children", "Children feel valued"), ("Teaching values", "Children grow in character"), ("Praying together", "Faith grows")]),
        ("act", "Thank-you card", "Write a thank-you card to your parents or guardian.", ["Think of three things they do.", "Write a message.", "Add a Bible verse.", "Give it to them."])],
  rev=("ul", "What is the role of parents in shaping children's character?", ["Be <b>role models</b> and teach values.", "Give <b>love</b> and attention.", "<b>Pray</b> with children, as Lois and Eunice did (2 Timothy 1:5)."], True),
  ex=("Who taught Timothy the faith? (1 mark)", "His grandmother Lois and mother Eunice."),
  quiz=[("m", "Children learn by:", "copying what they see", ["ignoring", "sleeping", "silence"]), ("m", "A role model is someone who:", "others copy", ["hides", "shouts", "runs"]), ("t", "We should thank our parents.", True)]),
]
GAME = [("Caring for children's needs", "responsible parenting"), ("Training that teaches right behaviour", "discipline"), ("Failing to give proper care", "neglect"), ("A person whose behaviour others copy", "role model")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
