"""CRE Grade 7: 6.2 Christian Marriage and Family"""
from c7 import *

ID, TITLE = "6-2", "Christian Marriage and Family"
KIQ = ["What values and life skills are needed to promote stability in families?"]
OUT = [("a", "Discuss the biblical teachings on marriage and family"), ("b", "Explain ways the Church promotes values among young people before marriage"), ("c", "Identify values and life skills needed to maintain stability in families and appreciate the family as a sacred institution")]
GLOSS = [("Marriage", "A lasting union of a man and a woman."), ("Family", "A group of people related by blood, marriage or adoption."), ("Nuclear family", "Parents and their children."), ("Extended family", "Parents, children and other relatives."), ("Faithfulness", "Staying loyal to your spouse."), ("Sacred", "Holy; set apart by God.")]
T = [
 tp("Biblical Teachings on Marriage and Family",
  ("God instituted marriage. A man leaves his father and mother and is united to his wife, and the two become one (Genesis 2:23-24). Marriage is a lifelong union of love, faithfulness and respect. Ephesians 5:22-33 teaches husbands to love their wives and wives to respect their husbands.", "Marriage", ["Genesis 2:23-24: one flesh", "lifelong union", "husband loves, wife respects", "Ephesians 5:22-33"]),
  ("Children are a gift from God (Psalm 127:3-5). They should honour their parents (Exodus 20:12) and parents should bring them up without provoking them (Ephesians 6:4). Types of families include nuclear, extended, single-parent and child-headed, and all should receive love and support.", "Family", ["children are a gift (Psalm 127:3-5)", "honour parents (Exodus 20:12)", "parents train children (Ephesians 6:4)", "many types of families"]),
  [("match", "Match the verse to the teaching", [("Genesis 2:23-24", "Two become one"), ("Ephesians 5:22-33", "Love and respect in marriage"), ("Exodus 20:12", "Honour your parents"), ("Psalm 127:3-5", "Children are a gift from God")]), ("act", "Pairs", "List types of families and the biblical teachings on them.", ["List four types.", "Note one need of each.", "Read the verses.", "Summarise."])],
  "What does the Bible teach about marriage and family?", ["Marriage is a <b>lifelong union</b> (Genesis 2:23-24).", "Husbands <b>love</b>, wives <b>respect</b> (Ephesians 5).", "Children are a <b>gift</b> from God.", "Children <b>honour</b> parents."],
  ("State two biblical teachings on marriage. (2 marks)", "It is a lifelong union and husbands should love their wives."),
  [("m", "A man leaves his parents and is united to his wife in:", "Genesis 2:24", ["Exodus 20:12", "John 3:16", "Acts 2:1"]), ("m", "Children are described in Psalm 127 as:", "a gift from God", ["a burden", "a punishment", "a tax"]), ("t", "Parents should bring up children in the training of the Lord.", True)]),
 tp("The Church and Preparing Young People for Marriage",
  ("The Church promotes values among young people before marriage by preaching and teaching, running youth groups and camps, providing counselling and guidance, offering pre-marriage classes, encouraging abstinence, and giving them role models of faithful Christian families.", "How the Church helps", ["preaching and teaching", "youth groups and camps", "counselling and guidance", "pre-marriage classes"]),
  ("Values young people need before marriage include faithfulness, honesty, love, respect, self-control, responsibility and readiness to forgive. They also need life skills such as communication, decision making, managing money and resolving conflicts, so that they build stable families.", "Values and skills before marriage", ["faithfulness and honesty", "self-control and respect", "communication", "managing money and conflict"]),
  [("sort", "Value or life skill?", [("v", "Value"), ("s", "Life skill")], [("Faithfulness", "v"), ("Communication", "s"), ("Respect", "v"), ("Managing money", "s"), ("Decision making", "s")]), ("act", "Interview", "Interview a pastor on how the Church prepares young people for marriage.", ["Prepare questions.", "Interview.", "Take notes.", "Report to class."])],
  "How does the Church prepare young people?", ["Teaching, <b>youth groups</b> and camps.", "<b>Counselling</b> and pre-marriage classes.", "Values: <b>faithfulness, respect, self-control</b>.", "Skills: <b>communication</b> and decision making."],
  ("State two ways the Church prepares youth for marriage. (2 marks)", "By counselling them and running youth groups."),
  [("m", "A pre-marriage value is:", "faithfulness", ["jealousy", "pride", "greed"]), ("m", "The church prepares youth through:", "counselling", ["gambling", "gossip", "fights"]), ("t", "Communication is a life skill needed in marriage.", True)]),
 tp("Stability and Sacredness of the Family",
  ("Values and life skills that maintain stable families are love, faithfulness, respect, honesty, forgiveness, patience, communication, sharing responsibilities, good money management, conflict resolution, prayer together and spending time as a family.", "Stability in families", ["love, faithfulness, respect", "forgiveness and patience", "communication and sharing duties", "pray and spend time together"]),
  ("The family is a sacred institution ordained by God. It provides love, security, education, moral guidance and care, and it is where faith is first learned. We appreciate our families by obeying parents, helping with chores, respecting everyone and praying for them.", "A sacred institution", ["ordained by God", "gives love and security", "first school of faith", "obey, help, respect, pray"]),
  [("order", "Order the steps in resolving a family disagreement", ["Calm down", "Listen to one another", "Speak truth in love", "Forgive", "Pray together"]), ("act", "Charts", "Make a chart on values and life skills for stable families.", ["List values.", "List skills.", "Illustrate.", "Display."])],
  "What keeps families stable?", ["<b>Love, faithfulness</b> and respect.", "<b>Forgiveness</b> and good communication.", "<b>Sharing</b> duties and managing money.", "The family is <b>sacred</b>, ordained by God."],
  ("Name two values that keep a family stable. (2 marks)", "Love and forgiveness."),
  [("m", "The family was ordained by:", "God", ["the government", "the school", "neighbours"]), ("m", "A value needed in families is:", "forgiveness", ["revenge", "jealousy", "pride"]), ("t", "The family is a sacred institution.", True)])
]
GAME = [("A lasting union of a man and a woman", "marriage"), ("Parents and their children", "nuclear"), ("Staying loyal to your spouse", "faithfulness"), ("Holy; set apart by God", "sacred")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
