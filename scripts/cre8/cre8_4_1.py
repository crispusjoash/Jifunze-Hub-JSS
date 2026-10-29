"""CRE Grade 8: 4.1 Teaching on Prayer"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_cre8

ID, TITLE = "4-1", "Teaching on Prayer"
KIQ = ["How does the teaching of Jesus Christ on prayer help you in your day-to-day life?"]
OUT = [("a", "Outline the importance of prayer and of faith when we pray"), ("b", "Examine Jesus' teaching on how to pray and on praying for enemies"), ("c", "Apply the lessons on prayer in day-to-day life and desire to have faith in God")]
GLOSS = [("Prayer", "Talking and listening to God."), ("Hypocrite", "A person who pretends to be good but is not."), ("Faith", "Trust that God hears and answers."), ("Forgiveness", "Pardoning those who wrong us."), ("Intercession", "Praying on behalf of others."),
         ("The Lord's Prayer", "The prayer Jesus taught His disciples, beginning Our Father in heaven.")]
T = [
 dict(name="Importance of Prayer and Faith in Prayer",
  beats=[("Prayer is talking and listening to God. It is important because it builds our relationship with God, helps us to thank and praise Him, to confess our sins, to ask for our needs and guidance, to intercede for others, and to find peace. Jesus Himself prayed often.", "Why we pray", ["builds our relationship with God", "thanks, praise, confession", "ask for needs and guidance", "intercede for others"]),
         ("Faith is needed when we pray. Jesus said: Have faith in God. Whatever you ask for in prayer, believe that you have received it, and it will be yours (Mark 11:22-24). Faith does not mean God always gives what we want, but that we trust Him to answer in the best way and time.", "Faith in prayer", ["Mark 11:22-24", "believe you have received it", "trust God's answer", "pray with expectation"])],
  prac=[("sort", "Is it a reason for prayer?", [("y", "Reason for prayer"), ("n", "Not a reason")], [("To thank God", "y"), ("To show off to others", "n"), ("To ask for guidance", "y"), ("To confess sins", "y"), ("To make people admire us", "n")]), ("act", "Share", "Share experiences of how faith helped you in prayer.", ["Recall an experience.", "Say how you prayed.", "Say what God did.", "Share."])],
  rev=("ul", "Why is prayer important and why is faith important when we pray?", ["Prayer builds our <b>relationship with God</b> and lets us thank, confess and ask.", "We pray for <b>guidance</b> and for <b>others</b> (intercession).", "<b>Faith</b> means believing God hears us (Mark 11:22-24).", "We <b>trust God's</b> answer and timing."], True),
  ex=("State two reasons why Christians pray. (2 marks)", "To thank God and to ask for guidance."),
  quiz=[("m", "Mark 11:22-24 is about:", "faith in prayer", ["the flood", "the cross", "fasting only"]), ("m", "Praying for others is called:", "intercession", ["hypocrisy", "worship only", "meditation"]), ("t", "Prayer builds our relationship with God.", True)]),
 dict(name="How to Pray and Praying for Enemies",
  beats=[("Jesus taught us how to pray (Matthew 6:5-8). Do not pray like hypocrites who love to pray standing in the synagogues and street corners to be seen. Go into your room, close the door and pray to your Father in secret. Do not keep on babbling like pagans; your Father knows what you need before you ask.", "How to pray"	, ["not to be seen by others", "pray in secret", "no empty repetition", "the Father knows our needs"]),
         ("Jesus also taught us to love our enemies and pray for those who persecute us, that we may be children of our Father in heaven, who causes the sun to rise on the evil and the good and sends rain on the righteous and the unrighteous (Matthew 5:44-45). We pray for friends and enemies, for forgiveness and for peace.", "Praying for enemies", ["love your enemies", "pray for those who persecute you", "God sends sun and rain on all", "Matthew 5:44-45"])],
  prac=[("sort", "Is it the right way to pray?", [("y", "Right way"), ("n", "Wrong way")], [("Praying in secret", "y"), ("Praying to be seen", "n"), ("Praying for enemies", "y"), ("Babbling words without thinking", "n"), ("Praying with sincerity", "y")]), ("act", "Pray", "Pray for a friend and for someone you find difficult.", ["Choose two people.", "Pray silently.", "Write a prayer.", "Share."])],
  rev=("tb", "What did Jesus teach about how to pray?", ["Teaching", "Reference"], [["Do not pray to be seen; pray in secret", "Matthew 6:5-6"], ["Do not use empty repetition; God knows our needs", "Matthew 6:7-8"], ["Love enemies and pray for them", "Matthew 5:44-45"], ["Have faith when you pray", "Mark 11:22-24"]], False),
  ex=("According to Matthew 5:44, who should we pray for? (1 mark)", "Our enemies and those who persecute us."),
  quiz=[("m", "Jesus said hypocrites pray in order to be:", "seen by others", ["heard by God", "forgiven", "healed"]), ("m", "Matthew 5:44 says we should pray for our:", "enemies", ["bank", "pets", "shops"]), ("t", "God knows what we need before we ask.", True)]),
 dict(name="Applying the Teaching on Prayer",
  beats=[("We apply Jesus' teaching on prayer by praying every day, in the morning, before meals, before exams and at night, with sincerity and faith. We pray in secret and with others. We forgive those who hurt us and pray for them. We ask for God's will and trust Him.", "Daily prayer", ["pray every day", "sincere and faithful", "in secret and with others", "forgive and pray for those who hurt us"]),
         ("We can keep a prayer diary. We can also pray the Lord's Prayer (Matthew 6:9-13): hallowed be your name, your kingdom come, give us today our daily bread, forgive us our debts as we forgive our debtors, lead us not into temptation, deliver us from evil. Faith in prayer brings peace, courage and hope.", "The Lord's Prayer", ["Our Father in heaven", "daily bread", "forgive us as we forgive", "deliver us from evil"])],
  prac=[("order", "Put the parts of the Lord's Prayer in order", ["Our Father in heaven, hallowed be your name", "Your kingdom come", "Give us today our daily bread", "Forgive us our debts", "Deliver us from the evil one"]), ("act", "Prayer diary", "Start a prayer diary for one week.", ["Write daily prayers.", "Include thanks.", "Include others.", "Review."])],
  rev=("ul", "How does the teaching of Jesus on prayer help us in daily life?", ["It teaches us to pray <b>sincerely</b> and in <b>secret</b>.", "It teaches us to <b>forgive</b> and pray for <b>enemies</b>.", "The <b>Lord's Prayer</b> is our model (Matthew 6:9-13).", "Prayer with <b>faith</b> brings peace, courage and hope."], True),
  ex=("State two ways of applying Jesus' teaching on prayer. (2 marks)", "Pray every day with faith and pray for our enemies."),
  quiz=[("m", "The Lord's Prayer begins:", "Our Father in heaven", ["In the beginning", "Praise the Lord", "Dear God of Israel"]), ("m", "The Lord's Prayer is in:", "Matthew 6:9-13", ["Genesis 1", "Psalm 23", "John 3"]), ("t", "We should forgive those who hurt us.", True)])
]
GAME = [("Talking and listening to God", "prayer"), ("A person who pretends to be good", "hypocrite"), ("Praying on behalf of others", "intercession"), ("Pardoning those who wrong us", "forgiveness")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_cre8.GLOSS.get(ID, []), more_cre8.extend(ID, T), GAME, hero='zuri')
