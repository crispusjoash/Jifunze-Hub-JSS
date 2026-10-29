"""IRE Grade 7: 5.3 Prohibitions in Islam: Drug Abuse"""
from h7 import *

ID, TITLE = "5-3", "Prohibitions in Islam: Drug Abuse"
KIQ = ["What causes drug abuse?", "What are the effects of drug abuse in the society?", "What are the possible remedies for drug abuse?"]
OUT = [("a", "Identify drugs and describe the causes of drug abuse"), ("b", "Describe the effects of drug abuse"), ("c", "Examine the rationale behind the prohibition of drugs in Islam"), ("d", "Explain remedies for drug abuse and abstain from it")]
GLOSS = [("Drug abuse", "Using drugs wrongly or for non-medical reasons."), ("Khamr", "Intoxicants that cloud the mind, such as alcohol."), ("Addiction", "A strong need to keep using a substance."), ("Rehabilitation", "Treatment and support to help a person recover and rejoin society."), ("NACADA", "National Authority for the Campaign Against Alcohol and Drug Abuse in Kenya."), ("Peer pressure", "Pressure from friends to do something.")]
T = [
 tp("Types and Causes of Drug Abuse",
  ("Drugs that are often abused include alcohol, bhang (cannabis), heroin, cocaine, khat (miraa), tobacco and some medicines used without a doctor's advice. Islam prohibits what intoxicates the mind (5:90-91), because it harms the mind, body, family and society.", "Types of drugs", ["alcohol and tobacco", "bhang, heroin, cocaine", "khat and misused medicine", "intoxicants are forbidden (5:90-91)"]),
  ("Causes of drug abuse: peer pressure, curiosity, stress and problems at home, poverty and idleness, lack of parental guidance, easy access to drugs, advertising and weak faith. Knowing the causes helps us to avoid them and to help others.", "Causes", ["peer pressure and curiosity", "stress and family problems", "idleness and easy access", "weak faith"]),
  [("sort", "Is it a drug that is commonly abused?", [("d", "Commonly abused"), ("n", "Not a drug")], [("Bhang", "d"), ("Heroin", "d"), ("Water", "n"), ("Cocaine", "d"), ("Fresh fruit", "n")]), ("act", "Research", "List some types of drugs and the causes of drug abuse and present on a chart.", ["List drugs.", "List causes.", "Make a chart.", "Present."])],
  ("What are the types and causes of drug abuse?", ["Drugs: <b>alcohol, bhang, heroin, cocaine, khat</b>.", "Islam prohibits <b>intoxicants</b> (5:90-91).", "Causes: <b>peer pressure, stress, idleness, easy access</b>."]),
  ("State two causes of drug abuse. (2 marks)", "Peer pressure and stress."),
  [("m", "A drug that is abused is:", "bhang", ["milk", "water", "rice"]), ("m", "A cause of drug abuse is:", "peer pressure", ["good company", "prayer", "hard work"]), ("t", "Islam prohibits intoxicants.", True)]),
 tp("Effects of Drug Abuse",
  ("Effects on the person: addiction, damage to the brain, liver, lungs and heart, mental illness, poor performance and school dropout, loss of self-respect, and early death. Some drugs lead to infections when needles are shared.", "On the person", ["addiction", "damage to brain and organs", "mental illness and dropout", "early death"]),
  ("Effects on society: family breakdown, violence and crime, accidents on the road, loss of workers and wealth, spread of diseases, and shame. A person who abuses drugs wastes money, neglects duties such as prayer and loses reward from Allah (S.W.T.). We link this to Health Education and Life Skills.", "On society", ["family breakdown", "crime and accidents", "wasted money", "neglected prayer"]),
  [("match", "Match the effect", [("Addiction", "A strong need to keep using"), ("Family breakdown", "Quarrels and neglect"), ("Crime", "Stealing to buy drugs"), ("Poor school performance", "Lack of concentration")]), ("act", "Skit", "Perform a skit showing the effects of drug abuse.", ["Plan a scene.", "Act.", "Discuss effects.", "Share."])],
  ("What are the effects of drug abuse?", ["<b>Addiction</b> and damage to the brain and body.", "<b>Family breakdown, crime and accidents</b>.", "<b>Wasted money</b> and lost reward."]),
  ("State two effects of drug abuse on society. (2 marks)", "Crime and family breakdown."),
  [("m", "Drug abuse leads to:", "addiction", ["wisdom", "good health", "success"]), ("m", "An effect on society is:", "crime", ["peace", "unity", "prosperity"]), ("t", "Drug abuse can lead to early death.", True)]),
 tp("Rationale for the Prohibition of Drugs in Islam",
  ("Allah (S.W.T.) says that intoxicants and gambling are the work of Satan and commands believers to avoid them so that they may succeed (5:90-91). The Prophet (S.A.W.) said that every intoxicant is khamr and every khamr is forbidden. Islam forbids even small amounts that can intoxicate.", "The command", ["5:90-91", "work of Satan", "every intoxicant is forbidden", "even small amounts"]),
  ("The rationale: to protect the mind, health, life, wealth, family and faith (the objectives of Sharia). A clear mind is needed to worship and to make good decisions. Prohibiting drugs builds good character and helps the nation to develop with healthy citizens.", "Rationale", ["protect the mind", "protect health, life and wealth", "protect the family and faith", "healthy citizens for development"]),
  [("order", "Order the reasoning in the prohibition", ["Drugs harm the mind and body", "They destroy family and wealth", "Allah forbids intoxicants", "Muslims avoid them to protect society"]), ("act", "Notes", "Research why drugs are prohibited in Islam and make notes.", ["Read verses.", "List reasons.", "Make notes.", "Share."])],
  ("Why does Islam prohibit drugs?", ["Allah forbids <b>intoxicants</b> (5:90-91).", "To protect the <b>mind, health, life, wealth and family</b>.", "To build <b>healthy citizens</b> and a strong nation."]),
  ("State two reasons for the prohibition of drugs in Islam. (2 marks)", "To protect the mind and to protect health."),
  [("m", "Intoxicants are called in Arabic:", "khamr", ["salat", "zakat", "iman"]), ("m", "A reason for the prohibition is to protect:", "the mind", ["laziness", "drug dealers", "bad company"]), ("t", "Islam allows small amounts of intoxicants.", False)]),
 tp("Remedies for Drug Abuse",
  ("Remedies: strong faith and regular prayer, good guidance from parents and teachers, good friends, busy time with study, sport and hobbies, awareness campaigns by NACADA and others, laws against selling drugs, and avoiding places where drugs are found. A learner should say no firmly to offers of drugs.", "Prevention", ["faith and prayer", "parents and teachers guide", "good friends and hobbies", "say no firmly"]),
  ("For those already addicted: seek help early from a doctor, counsellor, imam or rehabilitation centre; repent sincerely to Allah (S.W.T.), who accepts repentance; and receive support without shame. A visit to a rehabilitation centre or a talk from a medical expert or a NACADA official can help learners understand. Abstaining from drugs earns Allah's pleasure.", "Help and repentance", ["seek early help", "doctor, counsellor, rehabilitation centre", "repent to Allah", "support without shame"]),
  [("sort", "Does it help prevent drug abuse?", [("y", "Helps"), ("n", "Does not help")], [("Regular prayer", "y"), ("Joining bad company", "n"), ("Sport and hobbies", "y"), ("Hiding the problem", "n"), ("Talking to a counsellor", "y")]), ("act", "Posters", "Make posters showing remedies for drug abuse and display them.", ["Choose a message.", "Draw.", "Write slogans.", "Display."])],
  ("What are the remedies for drug abuse?", ["<b>Faith, prayer</b>, good friends and busy hobbies.", "<b>Say no</b>; avoid bad company and drug places.", "<b>Seek help</b> early and <b>repent</b>."]),
  ("State two remedies for drug abuse. (2 marks)", "Keeping good friends and seeking help from counsellors."),
  [("m", "A person addicted to drugs should:", "seek help early", ["hide it", "use more", "run away"]), ("m", "Allah (S.W.T.) accepts:", "sincere repentance", ["no repentance", "lying", "boasting"]), ("t", "Sport and hobbies can help prevent drug abuse.", True)])
]
GAME = [("Intoxicants", "khamr"), ("A strong need to keep using a drug", "addiction"), ("Treatment to recover", "rehabilitation"), ("Pressure from friends", "peer pressure")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
