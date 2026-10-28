"""CRE Grade 9: 5.1 Courtship and Marriage"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "5-1", "Courtship and Marriage"
KIQ = ["Why is early marriage harmful to young people?", "How should a Christian approach courtship and marriage?"]
OUT = [("a", "Elaborate the causes and consequences of early marriage today"), ("b", "Discuss moral values and life skills needed to avoid early marriage"), ("c", "Analyse Christian approaches to courtship and marriage")]
GLOSS = [("Courtship", "The period when a man and a woman get to know each other before marriage."), ("Marriage", "A lifelong union of a man and a woman."), ("Early marriage", "Marriage of a person before the legal age of eighteen."), ("Abstinence", "Choosing not to have sex before marriage."), ("Consent", "Free agreement to something."), ("Dowry", "Gifts given to the bride's family as a sign of respect and commitment."), ("Fidelity", "Faithfulness to one's spouse."), ("Peer pressure", "Influence from friends to behave in a certain way.")]

T = [
 dict(name="Early Marriage: Causes and Consequences",
  beats=[("Early marriage is marriage before the age of eighteen. Its causes include poverty, peer pressure, cultural practices, teenage pregnancy, lack of knowledge and parental pressure for dowry. The Constitution of Kenya sets 18 as the age of marriage.", "Causes", ["poverty and dowry", "culture and peer pressure", "teenage pregnancy", "lack of knowledge"]),
         ("Consequences include dropping out of school, health problems from early pregnancy, poverty, domestic violence, divorce, emotional stress and lost dreams. It affects girls and boys, and families and communities. Young people are not yet mature enough to carry the responsibilities of marriage.", "Consequences", ["dropping out of school", "health problems", "poverty and violence", "lost dreams"])],
  prac=[("sort", "Is it a cause or a consequence of early marriage?", [("c", "Cause"), ("e", "Consequence")], [("Poverty", "c"), ("Dropping out of school", "e"), ("Peer pressure", "c"), ("Health problems", "e"), ("Teenage pregnancy", "c"), ("Divorce", "e")]),
        ("act", "Buzz session", "Discuss how early marriage can be prevented.", ["List five causes.", "Suggest solutions for each.", "Share with the class.", "Make a poster."])],
  rev=("tb", "Why is early marriage harmful to young people?", ["Causes", "Consequences"], [["Poverty, dowry", "Dropping out of school"], ["Peer pressure, culture", "Health problems"], ["Teenage pregnancy", "Poverty, violence, divorce"]], True),
  ex=("State two consequences of early marriage. (2 marks)", "Dropping out of school and health problems."),
  quiz=[("m", "The legal age of marriage in Kenya is:", "18", ["12", "15", "10"]), ("m", "A cause of early marriage is:", "poverty", ["education", "wealth", "maturity"]), ("t", "Early marriage can make girls drop out of school.", True)]),
 dict(name="Values and Skills to Avoid Early Marriage",
  beats=[("Moral values and life skills help young people to avoid early marriage: self-control, abstinence, respect, responsibility, integrity, assertiveness, decision-making and self-esteem. Timothy was told, Don't let anyone look down on you because you are young, but set an example in speech, conduct, love, faith and purity (1 Timothy 4:12).", "Values and skills"	, ["self-control and abstinence", "respect and responsibility", "assertiveness and decision-making", "1 Timothy 4:12"]),
         ("Practical steps: concentrate on education, set goals, choose good friends, avoid risky places, ask for help from parents, teachers and counsellors, and pray. Report any pressure to marry early to the authorities. Wait for the right time, and prepare for marriage by growing in maturity and character.", "Practical steps"	, ["focus on education and goals", "choose good friends", "ask for help; report pressure", "wait for the right time"])],
  prac=[("match", "Match the skill to what it helps you do", [("Assertiveness", "Say no to pressure"), ("Decision-making", "Choose wisely"), ("Self-control", "Master your desires"), ("Goal-setting", "Focus on your future")]),
        ("act", "Flashcards", "Write values and life skills on flashcards.", ["Write five on cards.", "Explain each.", "Use them in a scenario.", "Share."])],
  rev=("ul", "How can young people avoid early marriage?", ["Hold values: <b>self-control</b>, respect, responsibility.", "Use <b>assertiveness</b>, decision-making, goal-setting.", "<b>Set an example</b> (1 Timothy 4:12); seek help."], True),
  ex=("Name two life skills that help avoid early marriage. (2 marks)", "Assertiveness and decision-making."),
  quiz=[("m", "1 Timothy 4:12 tells youth to be:", "an example", ["silent", "hidden", "proud"]), ("m", "Who can help you avoid early marriage?", "Parents and counsellors", ["Strangers", "Bad friends", "Nobody"]), ("t", "Education helps you to plan your future.", True)]),
 dict(name="Christian Courtship and Marriage",
  beats=[("Courtship is a period of getting to know someone as a possible husband or wife. A Christian approach to courtship is based on love, honesty, respect, purity, prayer and the advice of parents and church leaders. Qualities to look for: faith in God, good character, responsibility, respect and shared values.", "Courtship"	, ["love, honesty and respect", "purity and prayer", "advice of parents and leaders", "faith and good character"]),
         ("Marriage is a lifelong union of a man and a woman, God's gift from creation (Genesis 2:24; Matthew 19:4-6). It is based on love, faithfulness, consent, commitment and mutual respect (Ephesians 5:21-33). Christian marriage is a covenant before God and the community, and ends only with death.", "Marriage"	, ["lifelong union", "Genesis 2:24", "love, faithfulness, consent", "a covenant before God"])],
  prac=[("sort", "Is it a Christian approach to courtship?", [("y", "Christian"), ("n", "Not Christian")], [("Praying about a relationship", "y"), ("Lying to a partner", "n"), ("Seeking advice from parents", "y"), ("Pressuring a partner into sex", "n"), ("Respecting each other", "y")]),
        ("act", "Qualities", "List qualities to look for in a future partner.", ["List five qualities.", "Give a Bible reason for each.", "Compare in pairs.", "Report to the class."])],
  rev=("ul", "How should a Christian approach courtship and marriage?", ["Courtship: <b>love</b>, honesty, purity, prayer, advice of parents.", "Marriage is a <b>lifelong union</b> (Genesis 2:24).", "It is based on <b>faithfulness</b>, consent and respect."], True),
  ex=("Define courtship. (1 mark)", "The period of getting to know someone before marriage."),
  quiz=[("m", "Marriage is a union of:", "a man and a woman", ["two men", "two women", "three people"]), ("m", "Genesis 2:24 is about:", "marriage", ["creation of animals", "the flood", "the exodus"]), ("t", "Christian marriage is based on faithfulness.", True)]),
]
GAME = [("Getting to know someone before marriage", "courtship"), ("Marriage before age 18", "early marriage"), ("Choosing not to have sex before marriage", "abstinence"), ("Faithfulness to one's spouse", "fidelity")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
