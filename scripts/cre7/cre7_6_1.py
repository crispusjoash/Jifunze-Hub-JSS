"""CRE Grade 7: 6.1 Human Sexuality"""
from c7 import *

ID, TITLE = "6-1", "Human Sexuality"
KIQ = ["How can you use values and life skills to keep sexual purity?"]
OUT = [("a", "Explain the meaning of human sexuality for holistic development"), ("b", "Discuss healthy and unhealthy relationships and the circumstances that lead to unhealthy relationships"), ("c", "Outline the consequences of sex before marriage and apply Christian values in relating with others")]
GLOSS = [("Human sexuality", "Being male or female, and how we feel and relate as sexual beings."), ("Relationship", "A connection between people."), ("Purity", "Keeping oneself holy and free from sexual immorality."), ("Temptation", "A pull to do what is wrong."), ("Abstinence", "Choosing not to have sex before marriage."), ("Peer pressure", "Influence from friends to act in a certain way.")]
T = [
 tp("Meaning of Human Sexuality",
  ("Human sexuality is the way we are made as male and female and how we feel, think and relate as men and women. It includes our bodies, feelings, attitudes and roles. God created human beings as male and female and said it was good (Genesis 1:27-31).", "What it is", ["being male or female", "our bodies and feelings", "how we relate", "Genesis 1:27-31: God made us"]),
  ("Sexuality is a gift from God and part of holistic development: physical, emotional, social, moral and spiritual. We should respect our bodies, which are temples of the Holy Spirit (1 Corinthians 6:19-20), and use our sexuality in ways that honour God and others.", "A gift to honour God", ["gift from God", "holistic development", "bodies are temples of the Holy Spirit", "use it to honour God"]),
  [("sort", "Does it fit human sexuality?", [("y", "Part of sexuality"), ("n", "Not part")], [("Being male or female", "y"), ("Our feelings as men and women", "y"), ("Learning mathematics", "n"), ("Respect for our bodies", "y"), ("Playing football", "n")]), ("act", "Brainstorm", "Brainstorm the meaning of human sexuality.", ["Write the meaning.", "Share with a partner.", "Add a Bible verse.", "Present."])],
  "What is human sexuality?", ["Being <b>male or female</b> and how we relate.", "It is a <b>gift from God</b> (Genesis 1:27-31).", "It affects our <b>whole growth</b>.", "Our bodies are <b>temples of the Holy Spirit</b>."],
  ("Define human sexuality. (2 marks)", "Being male or female and how we feel and relate as men and women."),
  [("m", "Human beings were created as:", "male and female", ["only male", "only female", "neither"]), ("m", "1 Corinthians 6:19-20 says our bodies are:", "temples of the Holy Spirit", ["houses", "tools", "toys"]), ("t", "Sexuality is a gift from God.", True)]),
 tp("Healthy and Unhealthy Relationships",
  ("Healthy relationships are marked by respect, honesty, trust, love, care, responsibility and good communication. Philippians 4:8-9 tells us to think about what is true, noble, right and pure. The fruit of the Spirit (Galatians 5:22-23) guides how we relate.", "Healthy relationships", ["respect and honesty", "trust and care", "good communication", "fruit of the Spirit"]),
  ("Unhealthy relationships involve force, abuse, manipulation, secrecy, jealousy, disrespect and pressure to do wrong. They are led to by peer pressure, drugs and alcohol, bad company, immoral films and the internet, lack of parental guidance, poverty and gifts offered for favours.", "Unhealthy relationships", ["force, abuse, manipulation", "jealousy and disrespect", "peer pressure, drugs", "bad company and wrong media"]),
  [("sort", "Healthy or unhealthy?", [("h", "Healthy"), ("u", "Unhealthy")], [("Respect for one another", "h"), ("Forcing someone to act", "u"), ("Honesty", "h"), ("Secret meetings with strangers", "u"), ("Mutual care", "h")]), ("act", "Journal", "Keep a journal of values and life skills you use when relating with others.", ["Pick a day.", "List your interactions.", "Note values used.", "Plan to improve."])],
  "What makes a relationship healthy?", ["Healthy: <b>respect, honesty, trust, love</b>.", "Guided by the <b>fruit of the Spirit</b> (Galatians 5:22-23).", "Unhealthy: <b>force, abuse, manipulation</b>.", "Causes: <b>peer pressure, drugs, bad company</b>."],
  ("State two causes of unhealthy relationships. (2 marks)", "Peer pressure and drug abuse."),
  [("m", "A healthy relationship has:", "respect", ["abuse", "force", "secrecy"]), ("m", "A cause of unhealthy relationships is:", "peer pressure", ["prayer", "honesty", "respect"]), ("t", "Honesty and trust make relationships healthy.", True)]),
 tp("Sex before Marriage and Christian Values",
  ("The Bible teaches that sexual immorality is wrong (1 Corinthians 6:9-18; 1 Thessalonians 4:3). Consequences of sex before marriage include unplanned pregnancy, dropping out of school, sexually transmitted infections including HIV, guilt and shame, broken relationships and loss of self-respect.", "Consequences", ["unplanned pregnancy", "dropping out of school", "STIs and HIV", "guilt and shame"]),
  ("We avoid temptation by choosing good friends, avoiding tempting places and media, praying, setting boundaries, talking to parents and counsellors and keeping busy with good activities. Values of self-control, respect, honesty and abstinence help us to keep pure, as 1 Thessalonians 4:3 teaches.", "Staying pure", ["choose good friends", "avoid tempting places", "pray and set boundaries", "talk to parents and counsellors"]),
  [("order", "Order the steps to overcome a tempting situation", ["Recognise the temptation", "Say no firmly", "Leave the place", "Talk to a trusted adult", "Pray"]), ("act", "Role play", "Role-play how to overcome a tempting situation.", ["Pick a situation.", "Act the temptation.", "Act saying no.", "Discuss."])],
  "How do we keep sexual purity?", ["Sex before marriage brings <b>pregnancy, STIs, shame</b>.", "<b>1 Thessalonians 4:3</b>: avoid sexual immorality.", "<b>Avoid</b> tempting places and bad company.", "Use <b>self-control</b> and seek guidance."],
  ("State two consequences of sex before marriage. (2 marks)", "Unplanned pregnancy and sexually transmitted infections."),
  [("m", "Choosing not to have sex before marriage is:", "abstinence", ["pride", "peer pressure", "gossip"]), ("m", "A way to avoid temptation is:", "avoiding tempting places", ["visiting such places", "secret meetings", "skipping prayer"]), ("t", "Self-control helps us to remain pure.", True)])
]
GAME = [("Being male or female and how we relate", "sexuality"), ("Choosing not to have sex before marriage", "abstinence"), ("Influence from friends", "peer pressure"), ("Keeping oneself holy", "purity")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
