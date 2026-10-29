"""CRE Grade 7: 3.1 Functions of the Bible"""
from c7 import *

ID, TITLE = "3-1", "Functions of the Bible"
KIQ = ["How does the Bible help us in our daily lives?"]
OUT = [("a", "Outline the importance of the Bible in society today"), ("b", "Describe how the Bible promotes holistic growth"), ("c", "Analyse how God's Word inspires different services among Christians and appreciate the Bible as the inspired Word of God")]
GLOSS = [("Bible", "The holy book of Christians, made up of the Old and New Testaments."), ("Inspired", "Written under the guidance of God."), ("Holistic growth", "Growth of the whole person: spiritual, moral, social and intellectual."), ("Scripture", "Another word for the Bible or its writings."), ("Counselling", "Giving advice and guidance to help someone."), ("Evangelism", "Sharing the good news of Jesus Christ with others.")]
T = [
 tp("Importance of the Bible Today",
  ("The Bible is the inspired Word of God (2 Timothy 3:16). It is useful for teaching, correcting and training in right living. Hebrews 4:12 says that God's word is alive and active. The Bible guides our beliefs and behaviour.", "The Bible as God's Word", ["2 Timothy 3:16: inspired", "Hebrews 4:12: alive and active", "teaches and corrects", "guides beliefs and behaviour"]),
  ("In society today the Bible is used in worship, in teaching and preaching, in counselling and guidance, in schools and hospitals, in naming and in swearing oaths, and in spreading the gospel. It gives moral values and comfort in hard times.", "Uses today", ["worship and preaching", "teaching and counselling", "taking oaths", "comfort and moral guidance"]),
  [("match", "Match the verse to its message", [("2 Timothy 3:16", "All Scripture is inspired by God"), ("Hebrews 4:12", "God's word is alive and active")]), ("act", "Share", "Share experiences of how the Bible is used in your home or church.", ["Think of one use.", "Share with a partner.", "Note three uses.", "Report to class."])],
  "Why is the Bible important?", ["It is the <b>inspired Word of God</b> (2 Timothy 3:16).", "It <b>teaches</b>, <b>corrects</b> and trains.", "It is used in <b>worship</b> and <b>counselling</b>.", "It gives <b>moral values</b> and comfort."],
  ("State two ways the Bible is used in society today. (2 marks)", "In worship and in counselling."),
  [("m", "2 Timothy 3:16 says Scripture is:", "inspired by God", ["written by chance", "not useful", "only history"]), ("m", "The Bible is used in society for:", "worship and counselling", ["only decoration", "gambling", "nothing"]), ("t", "The Bible gives moral guidance.", True)]),
 tp("The Bible and Holistic Growth",
  ("The Bible promotes spiritual growth by teaching us about God and leading us to pray and obey. It promotes moral growth by showing right from wrong, and social growth by teaching love, forgiveness and respect for others.", "Spiritual, moral, social", ["spiritual: know and obey God", "moral: right from wrong", "social: love and forgive", "respect everyone"]),
  ("The Bible promotes intellectual growth since it encourages us to read, think and seek wisdom (Proverbs 4:7). It also builds emotional growth by giving comfort, hope and peace, as in Psalm 23. A person who reads the Bible grows in every part of life.", "Intellectual and emotional", ["encourages reading and wisdom", "Proverbs 4:7: get wisdom", "Psalm 23 gives comfort", "grows the whole person"]),
  [("sort", "Which type of growth?", [("s", "Spiritual"), ("m", "Moral"), ("so", "Social")], [("Praying and obeying God", "s"), ("Telling the truth", "m"), ("Forgiving others", "so"), ("Worshipping", "s"), ("Respecting elders", "so")]), ("act", "Groups", "Discuss how the Bible helps spiritual, moral, social and intellectual growth.", ["Take one area each.", "Give an example.", "Write on a chart.", "Present."])],
  "How does the Bible help us grow?", ["<b>Spiritual</b>: know and obey God.", "<b>Moral</b>: know right from wrong.", "<b>Social</b>: love, forgive, respect.", "<b>Intellectual</b>: seek wisdom (Proverbs 4:7)."],
  ("Name two kinds of growth promoted by the Bible. (2 marks)", "Spiritual growth and moral growth."),
  [("m", "Learning to forgive is mostly:", "social growth", ["physical growth", "no growth", "financial growth"]), ("m", "Proverbs 4:7 encourages us to get:", "wisdom", ["money", "fame", "power"]), ("t", "The Bible helps a person to grow in every part of life.", True)]),
 tp("God's Word Inspires Services",
  ("God's Word inspires many services among Christians: preaching and evangelism, teaching in Sunday school and Bible study groups, counselling, visiting the sick and prisoners, feeding the needy, running schools and hospitals, and mission work.", "Services inspired by the Bible", ["preaching and evangelism", "teaching and counselling", "visiting the sick and prisoners", "helping the poor"]),
  ("In the local community we see churches that run schools, children's homes and clinics, and groups that help orphans and the elderly. These services respond to Bible teachings on love and sharing (Matthew 25:35-40). We appreciate the Bible as the inspired Word of God.", "In our community", ["churches run schools and clinics", "help orphans and elderly", "Matthew 25:35-40: serve others", "thank God for His Word"]),
  [("match", "Match the service to the need", [("Preaching", "Spread the good news"), ("Counselling", "Guide and comfort"), ("Feeding the needy", "Share what we have"), ("Visiting the sick", "Give care and hope")]), ("act", "Songs", "Compose a song about the Bible.", ["Pick a verse.", "Write four lines.", "Choose a tune.", "Sing it."])],
  "How does the Bible inspire services?", ["It inspires <b>preaching</b> and <b>teaching</b>.", "It inspires <b>counselling</b> and care for the sick.", "Churches run <b>schools</b> and <b>clinics</b>.", "We <b>serve others</b> as Jesus taught (Matthew 25:35-40)."],
  ("State two services offered by Christians because of the Bible. (2 marks)", "Preaching and visiting the sick."),
  [("m", "Evangelism means:", "sharing the good news of Jesus", ["selling goods", "playing games", "building houses"]), ("m", "Feeding the needy is a service inspired by:", "the Bible", ["gambling", "laziness", "greed"]), ("t", "Churches run schools and hospitals because of Bible teachings.", True)])
]
GAME = [("The holy book of Christians", "Bible"), ("Written under God's guidance", "inspired"), ("Sharing the good news", "evangelism"), ("Guidance given to help someone", "counselling")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
