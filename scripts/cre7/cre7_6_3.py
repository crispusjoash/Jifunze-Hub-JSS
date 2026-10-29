"""CRE Grade 7: 6.3 Alcohol, Drugs and Substance Abuse"""
from c7 import *

ID, TITLE = "6-3", "Alcohol, Drugs and Substance Abuse"
KIQ = ["How can you stay free from alcohol, drugs and substance abuse?"]
OUT = [("a", "Identify drugs commonly abused by youths in Kenya and discuss reasons why young people abuse them"), ("b", "Explore the effects of alcohol, drug and substance abuse on an individual and the family"), ("c", "Analyse biblical teachings on alcohol and drug abuse and use values and life skills to stay free from them")]
GLOSS = [("Drug", "A substance that changes how the body or mind works."), ("Substance abuse", "Wrong or harmful use of alcohol, drugs or other substances."), ("Addiction", "Being unable to stop using a substance."), ("Peer pressure", "Influence from friends to act in a certain way."), ("Rehabilitation", "Treatment to help a person recover from addiction."), ("Self-control", "The ability to master one's desires.")]
T = [
 tp("Commonly Abused Drugs and Why",
  ("Drugs commonly abused by youths in Kenya include alcohol, tobacco and cigarettes, bhang (marijuana), miraa (khat), glue and petrol sniffing, heroin, cocaine and misuse of some prescription medicines. Some are legal for adults but harmful, and others are illegal.", "Common drugs", ["alcohol, tobacco and cigarettes", "bhang and miraa", "glue and petrol", "heroin and cocaine"]),
  ("Young people abuse drugs because of peer pressure, curiosity, stress and depression, boredom, family problems, poor role models, lack of parental guidance, poverty and idleness, influence of the media and easy availability. Some believe drugs will make them forget their problems or look grown-up.", "Reasons for abuse", ["peer pressure and curiosity", "stress and family problems", "idleness and boredom", "media and easy availability"]),
  [("sort", "Reason for abuse or a way to avoid it?", [("r", "Reason for abuse"), ("a", "Way to avoid")], [("Peer pressure", "r"), ("Joining a youth club", "a"), ("Boredom", "r"), ("Praying and counselling", "a"), ("Family problems", "r")]), ("act", "Discuss", "Discuss reasons why young people abuse drugs.", ["List drugs.", "List reasons.", "Discuss.", "Report."])],
  "Which drugs and why?", ["Common: <b>alcohol, tobacco, bhang, miraa</b>.", "Others: <b>glue, heroin, cocaine</b>.", "Reasons: <b>peer pressure</b>, stress, boredom.", "Also <b>media</b> and easy availability."],
  ("Name two drugs abused by youth in Kenya. (2 marks)", "Alcohol and bhang."),
  [("m", "A reason for drug abuse is:", "peer pressure", ["prayer", "exercise", "reading"]), ("m", "Which is a drug?", "alcohol", ["milk", "water", "bread"]), ("t", "Boredom can lead to drug abuse.", True)]),
 tp("Effects of Alcohol and Drug Abuse",
  ("Effects on the individual: addiction, poor health and diseases, mental problems, poor school performance, dropping out, crime, accidents, loss of job and self-respect, early death and a bad relationship with God.", "On the individual", ["addiction and poor health", "mental problems", "poor performance, crime", "accidents and early death"]),
  ("Effects on the family: quarrels and violence, poverty from money spent on drugs, neglected children, divorce, shame, health costs, loss of trust and sorrow. Society also suffers from insecurity and loss of productive people.", "On the family", ["quarrels and violence", "poverty", "neglected children", "divorce and shame"]),
  [("sort", "Individual or family effect?", [("i", "Individual"), ("f", "Family")], [("Addiction", "i"), ("Domestic violence", "f"), ("Poor health", "i"), ("Neglected children", "f"), ("Loss of job", "i")]), ("act", "Research", "Search online or in the library for effects of drug abuse and make a presentation.", ["Search.", "Note effects.", "Make notes.", "Present."])],
  "What are the effects of drug abuse?", ["Individual: <b>addiction, poor health, crime</b>.", "Family: <b>poverty, violence, neglect</b>.", "Leads to <b>divorce</b> and shame.", "Society loses <b>productive people</b>."],
  ("State two effects of alcohol abuse on the family. (2 marks)", "Quarrels and poverty."),
  [("m", "An effect on the individual is:", "addiction", ["success", "good health", "wealth"]), ("m", "An effect on the family is:", "poverty", ["peace", "wealth", "trust"]), ("t", "Drug abuse can lead to crime.", True)]),
 tp("Biblical Teachings and Staying Free",
  ("The Bible warns against drunkenness. Ephesians 5:18 says do not get drunk on wine but be filled with the Spirit. Proverbs 20:1 says wine is a mocker and beer a brawler. 1 Corinthians 6:9-10 says drunkards will not inherit the kingdom of God, and our bodies are temples of the Holy Spirit (1 Corinthians 6:19).", "Bible teaching", ["Ephesians 5:18: do not get drunk", "Proverbs 20:1: wine is a mocker", "1 Corinthians 6:9-10", "bodies are temples"]),
  ("To stay free we need values and life skills: self-control, assertiveness to say no, decision making, critical thinking, coping with stress, choosing good friends, honesty, prayer and seeking help from parents, teachers and counsellors. Joining clubs and sports keeps us busy. Those addicted can seek rehabilitation.", "Values and life skills", ["self-control and saying no", "decision making", "good friends and clubs", "seek counselling and prayer"]),
  [("match", "Match the verse to its message", [("Ephesians 5:18", "Do not get drunk but be filled with the Spirit"), ("Proverbs 20:1", "Wine is a mocker"), ("1 Corinthians 6:9-10", "Drunkards will not inherit the kingdom"), ("1 Corinthians 6:19", "Our bodies are temples of the Holy Spirit")]), ("act", "Debate", "Debate skills and values needed to avoid drug abuse.", ["Form two groups.", "List skills.", "Debate.", "Summarise."])],
  "How do we stay free from drugs?", ["Bible: <b>do not get drunk</b> (Ephesians 5:18).", "Our bodies are <b>temples</b> of the Holy Spirit.", "Use <b>self-control</b>, say no, choose good friends.", "<b>Seek help</b> from parents and counsellors."],
  ("Quote one Bible text that teaches against drunkenness. (1 mark)", "Ephesians 5:18."),
  [("m", "Ephesians 5:18 says we should be filled with:", "the Spirit", ["wine", "anger", "money"]), ("m", "A life skill to avoid drugs is:", "saying no", ["giving in", "hiding", "lying"]), ("t", "Joining a youth club can help us avoid drug abuse.", True)])
]
GAME = [("Being unable to stop using a substance", "addiction"), ("Wrong use of drugs or alcohol", "abuse"), ("Treatment to recover from addiction", "rehabilitation"), ("Influence from friends", "peer pressure")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
