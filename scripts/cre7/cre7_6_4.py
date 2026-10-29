"""CRE Grade 7: 6.4 Gambling"""
from c7 import *

ID, TITLE = "6-4", "Gambling"
KIQ = ["How can we avoid gambling?"]
OUT = [("a", "Identify types of gambling and explain biblical teachings on gambling"), ("b", "Discuss the causes and effects of gambling on individuals and families"), ("c", "Explore measures to help young people overcome gambling and apply skills and values to live gambling-free")]
GLOSS = [("Gambling", "Risking money or valuables on a game or event in the hope of winning more."), ("Betting", "Staking money on the result of a game or race."), ("Greed", "A strong desire for more money or things than needed."), ("Addiction", "Being unable to stop doing something harmful."), ("Lottery", "A game in which tickets are bought for a chance to win a prize."), ("Contentment", "Being satisfied with what one has.")]
T = [
 tp("Types of Gambling and Biblical Teaching",
  ("Gambling is risking money or valuables on a game or event hoping to win more. Types include betting on sports, casinos, lotteries, raffles, card and dice games, pool and slot machines, online betting and gaming sites, and 'pyramid' money schemes.", "Types of gambling", ["sports betting", "casinos and lotteries", "card and dice games", "online betting"]),
  ("The Bible warns against the love of money and desire to get rich quickly. 1 Timothy 6:9-10 says the love of money is a root of all kinds of evil. Proverbs 13:11 says money gained quickly dwindles, but money gathered little by little grows. Hebrews 13:5 tells us to be content.", "Bible teaching", ["1 Timothy 6:9-10: love of money", "Proverbs 13:11: quick money dwindles", "Hebrews 13:5: be content", "Proverbs 28:20-22"]),
  [("sort", "Gambling or not?", [("g", "Gambling"), ("n", "Not gambling")], [("Sports betting", "g"), ("Saving money", "n"), ("Casino games", "g"), ("Honest work", "n"), ("Online betting", "g")]), ("act", "Search", "Identify types of gambling using digital devices or textbooks.", ["List types.", "Say how each works.", "Note risks.", "Share."])],
  "What is gambling and what does the Bible say?", ["Gambling: <b>risking money</b> to win more.", "Types: <b>betting, casinos, lotteries, online</b>.", "<b>1 Timothy 6:9-10</b>: love of money.", "<b>Work honestly</b> and be content."],
  ("Give two types of gambling. (2 marks)", "Betting and lotteries."),
  [("m", "1 Timothy 6:10 warns about:", "the love of money", ["saving", "giving", "working"]), ("m", "A type of gambling is:", "betting", ["farming", "teaching", "fishing"]), ("t", "Proverbs 13:11 says money gained quickly dwindles.", True)]),
 tp("Causes and Effects of Gambling",
  ("Causes of gambling in society include greed and desire for quick wealth, poverty and unemployment, peer pressure, idleness, advertising and easy access through phones, curiosity and excitement, lack of parental guidance and the hope to solve money problems.", "Causes", ["greed and quick money", "poverty and unemployment", "peer pressure and idleness", "advertising and phones"]),
  ("Effects on individuals include addiction, loss of money and property, debt, stealing, stress, dropping out of school and loss of relationships. On families: poverty, quarrels, broken marriages, neglected children and shame. Society also suffers from crime and loss of productive work.", "Effects", ["addiction and debt", "stealing and stress", "family poverty and quarrels", "broken marriages"]),
  [("sort", "Cause or effect of gambling?", [("c", "Cause"), ("e", "Effect")], [("Greed", "c"), ("Debt", "e"), ("Peer pressure", "c"), ("Broken marriages", "e"), ("Advertising", "c")]), ("act", "Role play", "Role-play the effects of gambling on a family.", ["Choose roles.", "Act a gambler returning home.", "Show effects.", "Discuss."])],
  "Why do people gamble and what happens?", ["Causes: <b>greed, poverty, peer pressure</b>.", "Advertising makes it <b>easy</b>.", "Effects: <b>addiction, debt, stealing</b>.", "Families suffer <b>poverty and break-ups</b>."],
  ("State two effects of gambling on a family. (2 marks)", "Poverty and quarrels."),
  [("m", "A cause of gambling is:", "greed", ["contentment", "honesty", "prayer"]), ("m", "An effect of gambling is:", "debt", ["wealth", "peace", "savings"]), ("t", "Gambling can lead to addiction.", True)]),
 tp("Overcoming Gambling",
  ("Measures taken by Christians and the government include teaching against gambling in church, counselling and rehabilitation, youth programmes and sports, creating jobs and loans, licensing and regulating betting firms, restricting gambling by minors, taxing betting companies and public awareness campaigns.", "Measures", ["church teaching and counselling", "youth programmes", "regulation and age limits", "awareness campaigns"]),
  ("To live gambling-free we need values and skills like contentment, hard work, honesty, self-control, saying no to peer pressure, good decision making, budgeting and saving. We can share success stories of people who left gambling and desire to live a gambling-free life.", "Values and life skills", ["contentment and hard work", "self-control, say no", "budget and save", "seek help early"]),
  [("match", "Match the measure to who does it", [("Counselling", "The Church"), ("Licensing betting firms", "The government"), ("Awareness campaigns", "Both"), ("Saving and budgeting", "The individual")]), ("act", "Debate", "Debate skills and values needed to avoid gambling.", ["List values.", "List skills.", "Debate.", "Summarise."])],
  "How can young people overcome gambling?", ["<b>Church</b>: teaching, counselling, programmes.", "<b>Government</b>: laws and regulation.", "Be <b>content</b>, work hard, <b>budget and save</b>.", "Say <b>no</b> to peer pressure."],
  ("State two measures that help young people avoid gambling. (2 marks)", "Counselling and youth programmes."),
  [("m", "A value that helps avoid gambling is:", "contentment", ["greed", "envy", "pride"]), ("m", "The government can help by:", "regulating betting firms", ["promoting betting", "ignoring it", "advertising it"]), ("t", "Saving money is better than gambling.", True)])
]
GAME = [("Risking money hoping to win more", "gambling"), ("A strong desire for more than needed", "greed"), ("Being satisfied with what you have", "contentment"), ("Unable to stop doing something harmful", "addiction")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
