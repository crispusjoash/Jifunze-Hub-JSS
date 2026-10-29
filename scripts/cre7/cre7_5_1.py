"""CRE Grade 7: 5.1 Selected Forms of Worship"""
from c7 import *

ID, TITLE = "5-1", "Selected Forms of Worship"
KIQ = ["Why is prayer and fasting important in worship?"]
OUT = [("a", "Explain teachings on selected forms of worship"), ("b", "Discuss the importance of prayer and fasting and how to practise the teachings of Jesus on them"), ("c", "Practise different forms of worship in daily life to build a strong relationship with God")]
GLOSS = [("Worship", "Showing honour, love and thanks to God."), ("Praise", "Expressing joy and admiration for God."), ("Thanksgiving", "Thanking God for what He has done."), ("Prayer", "Communicating with God."), ("Fasting", "Going without food for a time for spiritual reasons."), ("Offering", "A gift given to God.")]
T = [
 tp("Forms of Worship",
  ("Worship is showing honour, love and reverence to God. Forms of worship include singing and praise (Psalm 150:1-5), prayer, thanksgiving, giving offerings, reading and studying the Bible, preaching, fasting, and taking part in the sacraments.", "Forms of worship", ["singing and praise", "prayer and thanksgiving", "giving offerings", "Bible reading and preaching"]),
  ("Exodus 30:11-12 and Psalm 96:1-2 teach that we should give to God and sing to Him. 1 Thessalonians 5:18 says give thanks in all circumstances. We worship in church, at home, at school and wherever we are, because God wants our whole life to honour Him.", "Teaching on worship", ["Psalm 96:1-2: sing to God", "1 Thessalonians 5:18: give thanks", "offerings honour God", "worship everywhere"]),
  [("sort", "Is it a form of worship?", [("y", "Worship"), ("n", "Not worship")], [("Singing praise", "y"), ("Praying", "y"), ("Quarrelling", "n"), ("Giving offerings", "y"), ("Gossiping", "n")]), ("act", "Sing", "Compose a song of praise from Psalm 150.", ["Read Psalm 150:1-5.", "Pick key lines.", "Make a tune.", "Sing."])],
  "What are some forms of worship?", ["Worship is <b>honour</b> to God.", "<b>Singing</b> and <b>praise</b> (Psalm 150).", "<b>Prayer</b>, <b>thanksgiving</b> and <b>offerings</b>.", "Bible <b>reading</b> and <b>fasting</b>."],
  ("State two forms of worship. (2 marks)", "Singing praise and giving offerings."),
  [("m", "Giving thanks to God is:", "a form of worship", ["a game", "a trade", "a punishment"]), ("m", "Psalm 150 is about:", "praising God", ["war", "farming", "tax"]), ("t", "We can worship God at home.", True)]),
 tp("Prayer",
  ("Prayer is talking to God. Jesus taught the Lord's Prayer (Matthew 6:9-13) which includes praise, asking for daily needs, forgiveness and protection. He also taught that we should pray in secret and not to show off (Matthew 6:5-8), and in faith (Luke 11:1-4).", "Jesus' teaching", ["Matthew 6:9-13: the Lord's Prayer", "pray in secret, not to show off", "ask in faith", "forgive others"]),
  ("Prayer is important because it builds our relationship with God, gives guidance and strength, helps us thank God and ask forgiveness, brings peace, and we pray for others. 1 Thessalonians 5:16-18 tells us to pray continually, and James 5:16 says the prayer of a righteous person is powerful.", "Importance of prayer", ["builds relationship with God", "gives guidance and strength", "thank God and ask forgiveness", "pray for others"]),
  [("order", "Order of the Lord's Prayer", ["Our Father in heaven, hallowed be Your name", "Your kingdom come", "Give us today our daily bread", "Forgive us our sins", "Lead us not into temptation"]), ("act", "Practice", "Write your own short prayer using the Lord's Prayer as a guide.", ["Praise God.", "Ask for needs.", "Ask forgiveness.", "Say amen."])],
  "Why is prayer important?", ["Jesus taught the <b>Lord's Prayer</b> (Matthew 6:9-13).", "Pray <b>sincerely</b>, not to show off.", "Prayer builds our <b>relationship with God</b>.", "It brings <b>guidance, strength and peace</b>."],
  ("State two reasons why prayer is important. (2 marks)", "It builds our relationship with God and gives us strength."),
  [("m", "The Lord's Prayer is found in:", "Matthew 6:9-13", ["Genesis 1", "John 3:16", "Acts 2"]), ("m", "Jesus taught that we should pray:", "sincerely", ["to be seen by others", "only in public", "never"]), ("t", "Prayer builds our relationship with God.", True)]),
 tp("Fasting and Practising Worship",
  ("Fasting is going without food, or certain foods, for a time to concentrate on God. Jesus fasted for forty days before His ministry (Matthew 4:1-2). He taught that fasting should be done sincerely and not to be seen by others (Matthew 6:16-18).", "Fasting", ["going without food for God", "Jesus fasted forty days", "fast sincerely", "not to show off"]),
  ("Fasting helps us to pray more seriously, show repentance, seek God's guidance and learn self-control. We practise worship in daily life by praying each day, thanking God, reading the Bible, giving offerings, helping others and attending church. These build a strong relationship with God.", "Practising worship daily", ["pray and thank God each day", "read the Bible", "give offerings and help others", "attend church"]),
  [("match", "Match the practice to its purpose", [("Fasting", "Concentrate on God"), ("Prayer", "Talk with God"), ("Offering", "Give to God"), ("Praise", "Honour God in song")]), ("act", "Journal", "Write a journal on how you practise worship.", ["List your practices.", "Note how often.", "Plan to improve.", "Share one."])],
  "What is fasting and how do we live worship?", ["<b>Fasting</b>: going without food to focus on God.", "Do it <b>sincerely</b> (Matthew 6:16-18).", "It builds <b>self-control</b> and repentance.", "Worship daily: <b>pray, read, give, serve</b>."],
  ("State two reasons why Christians fast. (2 marks)", "To pray seriously and to seek God's guidance."),
  [("m", "Jesus fasted for:", "forty days", ["one day", "seven days", "three days"]), ("m", "Fasting should be done:", "sincerely", ["to impress others", "for fun", "never"]), ("t", "Fasting can help build self-control.", True)])
]
GAME = [("Showing honour and love to God", "worship"), ("Communicating with God", "prayer"), ("Going without food for spiritual reasons", "fasting"), ("A gift given to God", "offering")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
