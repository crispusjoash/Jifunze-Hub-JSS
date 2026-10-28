"""CRE Grade 9: 5.3 Leisure"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "5-3", "Leisure"
KIQ = ["Why should we use leisure time wisely?", "How can Christian values help us to avoid alcohol, drug and substance abuse?"]
OUT = [("a", "Identify different forms of leisure today"), ("b", "Analyse how youth misuse leisure today"), ("c", "Evaluate the effects of alcohol, drug and substance abuse and Christian values to avoid it")]
GLOSS = [("Leisure", "Free time when you are not working or studying."), ("Recreation", "Activities done for enjoyment and renewal."), ("Substance abuse", "Harmful use of alcohol, drugs or other substances."), ("Addiction", "A strong dependence on a substance that is hard to stop."), ("Peer pressure", "Influence from friends to behave in a certain way."), ("Temperance", "Self-control, especially avoiding too much of something."), ("Rehabilitation", "Treatment to help someone recover from addiction."), ("Sabbath rest", "Rest set apart for renewal and worship.")]

T = [
 dict(name="Forms of Leisure Today",
  beats=[("Leisure is free time. Jesus rested and took His disciples aside to rest (Mark 6:31), and God rested on the seventh day. Forms of leisure today include sports and games, music and dance, reading, watching films, playing video games, using the internet and social media, hobbies, visiting friends and family, worship and voluntary service.", "Forms of leisure"	, ["sports and games", "music, reading, hobbies", "films, video games, social media", "worship and service"]),
         ("Good leisure refreshes the body and mind, builds friendships, develops talents and brings us closer to God. We should balance work, study, rest and recreation. Share how you spend your free time, and say which activities are healthy and which are risky.", "Wise use"	, ["refreshes body and mind", "builds friendships", "develops talents", "balance work and rest"])],
  prac=[("sort", "Is the leisure activity healthy or risky?", [("h", "Healthy"), ("r", "Risky")], [("Playing football", "h"), ("Drinking alcohol", "r"), ("Reading a book", "h"), ("Visiting bad websites", "r"), ("Volunteering", "h")]),
        ("act", "My leisure", "List your leisure activities and mark them healthy or risky.", ["List five activities.", "Mark each.", "Suggest changes.", "Share in pairs."])],
  rev=("ul", "Why should we use leisure time wisely?", ["Leisure <b>refreshes</b> and builds talents (Mark 6:31).", "<b>Balance</b> work, study, rest and recreation.", "Forms: sports, music, reading, <b>service</b>."], True),
  ex=("Give two forms of leisure. (2 marks)", "Sports and reading."),
  quiz=[("m", "Leisure means:", "free time", ["work time", "exam time", "sleep only"]), ("m", "God rested on the:", "seventh day", ["first day", "third day", "fifth day"]), ("t", "Good leisure builds friendships.", True)]),
 dict(name="Misuse of Leisure by Youth",
  beats=[("Many youths misuse leisure. They drink alcohol, take drugs, smoke, watch pornography, gamble, spend too long on phones and video games, join gangs, engage in sex or hang around with no purpose. Reasons include boredom, peer pressure, curiosity, stress and poor role models.", "How youth misuse leisure"	, ["alcohol, drugs, smoking", "pornography and gambling", "too much screen time", "reasons: boredom, peer pressure"]),
         ("Proverbs 20:1 warns that wine is a mocker and beer a brawler. Ephesians 5:18 says, Do not get drunk on wine, which leads to debauchery. 1 Corinthians 6:19-20 reminds us that our bodies are temples of the Holy Spirit. Misuse of leisure wastes time, money and health.", "What the Bible says"	, ["Proverbs 20:1", "Ephesians 5:18", "body is a temple", "wastes time, money, health"])],
  prac=[("sort", "Is it a cause of leisure misuse?", [("y", "Cause"), ("n", "Not a cause")], [("Boredom", "y"), ("Peer pressure", "y"), ("Having hobbies", "n"), ("Curiosity", "y"), ("Good role models", "n")]),
        ("act", "Discuss in groups", "Discuss why and how youth misuse leisure.", ["List five ways.", "List causes.", "Suggest solutions.", "Present."])],
  rev=("ul", "How do youths misuse leisure today?", ["<b>Alcohol</b>, drugs and smoking.", "Gambling, <b>pornography</b>, too much screen time.", "Causes: <b>boredom</b>, peer pressure, stress."], True),
  ex=("Give two causes of misuse of leisure. (2 marks)", "Boredom and peer pressure."),
  quiz=[("m", "Ephesians 5:18 warns against:", "drunkenness", ["prayer", "work", "rest"]), ("m", "A cause of misuse is:", "peer pressure", ["good advice", "prayer", "exercise"]), ("t", "Our bodies are temples of the Holy Spirit.", True)]),
 dict(name="Effects of Substance Abuse and Christian Values",
  beats=[("Effects of alcohol, drug and substance abuse: addiction, damaged health (liver, brain, lungs), mental illness, poor performance and dropping out of school, accidents, violence and crime, broken families, poverty, loss of self-respect, HIV risks and even death.", "Effects", ["addiction and ill health", "mental illness", "poor school performance", "violence, accidents, death"]),
         ("Christian values help us to avoid abuse: self-control (Galatians 5:23), respect for the body (1 Corinthians 6:19-20), obedience to God and parents, responsibility, wise choice of friends, and honesty. Practical steps: say no, keep busy with good activities, seek help from parents, teachers, counsellors and the church, and pray. Recite a poem against alcohol, drugs and substance abuse.", "Christian values"	, ["self-control", "respect for the body", "choose friends wisely", "say no; seek help; pray"])],
  prac=[("match", "Match the value to how it helps", [("Self-control", "Resisting temptation"), ("Respect for the body", "Avoiding harmful substances"), ("Wise friends", "Avoiding peer pressure"), ("Honesty", "Asking for help openly")]),
        ("act", "Anti-drug poem", "Write and recite a poem against alcohol, drug and substance abuse.", ["Choose a message.", "Write four lines.", "Recite it.", "Display it."])],
  rev=("ul", "How can Christian values help us to avoid substance abuse?", ["Effects: <b>addiction</b>, ill health, crime, broken families.", "Values: <b>self-control</b>, respect for the body, wise friends.", "<b>Say no</b>, seek help and pray."], True),
  ex=("Give two effects of drug abuse. (2 marks)", "Addiction and ill health."),
  quiz=[("m", "A Christian value against abuse is:", "self-control", ["greed", "pride", "anger"]), ("m", "A step to avoid abuse is to:", "say no", ["say yes", "hide", "copy friends"]), ("t", "Counsellors can help people with addiction.", True)]),
]
GAME = [("Free time", "leisure"), ("Harmful use of drugs or alcohol", "substance abuse"), ("Strong dependence on a substance", "addiction"), ("Self-control", "temperance")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
