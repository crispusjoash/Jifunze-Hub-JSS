"""CRE Grade 9: 5.4 Wealth, Money and Poverty"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "5-4", "Wealth, Money and Poverty"
KIQ = ["How should a Christian view wealth and money?", "What are the causes of poverty and how can they be solved?"]
OUT = [("a", "Discuss Christian teachings on wealth, money and poverty"), ("b", "Appraise how the love of money can hinder one from inheriting the Kingdom of God"), ("c", "Assess the causes and remedies of poverty in society")]
GLOSS = [("Wealth", "A large amount of money, property or valuable things."), ("Poverty", "Lacking enough money and resources for basic needs."), ("Stewardship", "Managing what God has given wisely."), ("Tithe", "One tenth of one's income given to God."), ("Greed", "An excessive desire for more money or things."), ("Generosity", "Willingness to give to others."), ("Contentment", "Being satisfied with what you have."), ("Almsgiving", "Giving to the poor.")]

T = [
 dict(name="Christian Teachings on Wealth and Money",
  beats=[("The Bible teaches that wealth comes from God: Remember the Lord your God, for it is He who gives you the ability to produce wealth (Deuteronomy 8:18). Wealth is not evil in itself, but we must use it wisely as stewards. Hard work leads to profit (Proverbs 14:23; Proverbs 10:4).", "Wealth from God"	, ["God gives the ability to produce wealth", "wealth is not evil", "we are stewards", "hard work brings profit"]),
         ("Warnings: whoever loves money never has enough (Ecclesiastes 5:10); no one can serve both God and money (Matthew 6:24); do not store up treasure on earth but in heaven (Matthew 6:19-21). Jesus told the parable of the rich fool who stored up goods but forgot God (Luke 12:13-21), and asked, What good is it to gain the whole world and lose your soul? (Luke 9:25).", "Warnings"	, ["whoever loves money is never satisfied", "cannot serve God and money", "treasure in heaven", "the rich fool"])],
  prac=[("match", "Match the verse to the teaching", [("Deuteronomy 8:18", "God gives the ability to produce wealth"), ("Matthew 6:24", "You cannot serve God and money"), ("Proverbs 14:23", "All hard work brings a profit"), ("Luke 9:25", "Gaining the world and losing your soul")]),
        ("act", "Notes on wealth", "Make notes on Christian teachings about wealth.", ["Read the verses.", "Write one lesson from each.", "Add an example.", "Present."])],
  rev=("ul", "How should a Christian view wealth and money?", ["Wealth comes from <b>God</b> (Deuteronomy 8:18).", "Use it wisely as a <b>steward</b>.", "Do not <b>love money</b> (Matthew 6:24)."], True),
  ex=("Quote one verse on wealth. (1 mark)", "No one can serve both God and money (Matthew 6:24)."),
  quiz=[("m", "Wealth comes from:", "God", ["luck", "evil spirits", "the stars"]), ("m", "We cannot serve both God and:", "money", ["people", "family", "friends"]), ("t", "Hard work brings a profit.", True)]),
 dict(name="Love of Money and the Kingdom of God",
  beats=[("The love of money is a root of all kinds of evil (1 Timothy 6:10). Greed can lead to lying, stealing, corruption, injustice and neglect of God and the poor. Jesus met a rich young man who kept the commandments but could not give up his wealth to follow Him. He went away sad (Mark 10:17-27).", "Danger of loving money"	, ["root of all kinds of evil", "greed leads to corruption", "the rich young man", "he went away sad"]),
         ("Jesus said how hard it is for the rich to enter the kingdom of God, easier for a camel to go through the eye of a needle (Mark 10:25). Not because wealth is evil, but because trust in riches replaces trust in God. We should seek first the kingdom (Matthew 6:33), be content (Hebrews 13:5) and give generously.", "Seek God first"	, ["camel through the eye of a needle", "trust in riches replaces trust in God", "seek the kingdom first", "be content; give generously"])],
  prac=[("sort", "Does it show love of money or love of God?", [("m", "Love of money"), ("g", "Love of God")], [("Stealing to get rich", "m"), ("Giving to the poor", "g"), ("Taking bribes", "m"), ("Being content", "g"), ("Giving tithes and offerings", "g")]),
        ("act", "Role play", "Role-play the rich young man.", ["Read Mark 10:17-27.", "Choose roles.", "Act it.", "Discuss what Jesus asked."])],
  rev=("ul", "How can the love of money hinder one from inheriting the Kingdom of God?", ["It is a <b>root of evil</b> (1 Timothy 6:10).", "It makes us trust <b>riches</b> instead of God (Mark 10:25).", "Seek the <b>kingdom first</b> (Matthew 6:33)."], True),
  ex=("Who went away sad? (1 mark)", "The rich young man."),
  quiz=[("m", "The love of money is a root of:", "evil", ["peace", "joy", "wisdom"]), ("m", "The rich young man could not:", "give up his wealth", ["read", "walk", "sing"]), ("t", "Hebrews 13:5 teaches contentment.", True)]),
 dict(name="Causes and Remedies of Poverty",
  beats=[("Causes of poverty: unemployment, laziness, corruption, drought and floods, war, poor education, injustice, debt, overpopulation, poor leadership, and misuse of resources. The Bible says the poor will always be in the land (Deuteronomy 15:11), and so we should be generous.", "Causes"	, ["unemployment, laziness", "corruption and injustice", "drought, floods and war", "debt and poor leadership"]),
         ("Remedies: work hard (Proverbs 14:23), manage money wisely, save, educate people, create jobs, fight corruption, share with the poor (Luke 3:11), defend the rights of the poor (Proverbs 31:8-9), and do justice. Jesus came to preach good news to the poor (Luke 4:18). The church supports the needy through giving, schools, clinics and training.", "Remedies"	, ["work hard; save", "create jobs; fight corruption", "share with the poor (Luke 3:11)", "church helps with schools, clinics"])],
  prac=[("match", "Match the cause to a remedy", [("Unemployment", "Create jobs and skills"), ("Corruption", "Fight it and promote honesty"), ("Drought", "Water storage and farming skills"), ("Ignorance", "Education")]),
        ("act", "Presentation", "Present causes and remedies of poverty.", ["List five causes.", "Suggest a remedy for each.", "Add a Bible verse.", "Present with a chart."])],
  rev=("tb", "What are the causes of poverty and how can they be solved?", ["Cause", "Remedy"], [["Unemployment", "Create jobs; learn skills"], ["Corruption", "Honesty and justice"], ["Drought", "Farming skills; water storage"], ["Ignorance", "Education"]], True),
  ex=("Give two remedies for poverty. (2 marks)", "Hard work and education."),
  quiz=[("m", "Luke 3:11 says to:", "share with the needy", ["hoard", "ignore", "sell"]), ("m", "A remedy for poverty is:", "education", ["corruption", "laziness", "waste"]), ("t", "Jesus came to preach good news to the poor.", True)]),
]
GAME = [("A large amount of money or property", "wealth"), ("Lacking enough for basic needs", "poverty"), ("Excessive desire for more", "greed"), ("Being satisfied with what you have", "contentment")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
