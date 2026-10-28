"""CRE Grade 9: 1.1 Work: God Worked"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "1-1", "Work: God Worked"
KIQ = ["Why is it important to work hard at home, school and in the community?", "How does the Bible guide us on work?"]
OUT = [("a", "Interpret the scriptures on work to foster responsibility"), ("b", "Discuss virtues related to Christian work ethics"), ("c", "Choose a career related to work and talents"), ("d", "Appreciate the importance of work")]
GLOSS = [("Work", "Any useful activity done with body or mind to earn a living or help others."), ("Work ethics", "Good values that guide how we work, such as honesty and diligence."), ("Diligence", "Steady and careful effort in work."), ("Sabbath", "The day of rest that God set apart."), ("Talent", "A natural ability that can be developed."), ("Career", "A job or profession that a person trains for."), ("Idleness", "Laziness; avoiding work."), ("Responsibility", "Duty to do what is expected of you.")]

T = [
 dict(name="God the First Worker",
  beats=[("The Bible shows that God worked. In Genesis 1 and 2, God created the heavens, the earth, plants, animals and people over six days, and on the seventh day He rested (Genesis 2:1-3; Exodus 20:11). God gave work a good place from the beginning.", "God worked", ["God created in six days", "He rested on the seventh", "Genesis 2:1-3", "work is good"]),
         ("People were made in God's image and given work: Adam was put in the garden of Eden to work it and take care of it (Genesis 2:15). Work is therefore a duty and a gift. We work at home, at school and in the community to serve God and others.", "Humans given work", ["made in God's image", "Adam tended the garden", "work is a duty and gift", "serve God and others"])],
  prac=[("order", "Put the days of rest and work in order", ["God created the world", "God finished His work", "God rested on the seventh day", "People were given work to do"]),
        ("act", "Work at home", "List the work you do at home and school.", ["Write five tasks.", "Say how each serves others.", "Link it to Genesis 2:15.", "Share with the class."])],
  rev=("ul", "How does the Bible guide us on work?", ["<b>God worked</b> in creation and rested on the seventh day (Genesis 2:1-3).", "Humans were given work to <b>care for</b> the garden (Genesis 2:15).", "Work is a <b>duty</b> and a gift."], True),
  ex=("What did God do on the seventh day? (1 mark)", "He rested."),
  quiz=[("m", "God rested on the:", "seventh day", ["first day", "third day", "sixth day"]), ("m", "Adam was put in Eden to:", "work and take care of it", ["sleep", "hide", "build a city"]), ("t", "The Bible shows that God worked.", True)]),
 dict(name="Teachings on Work",
  beats=[("The Bible teaches us about work. Proverbs 6:6-11 tells the lazy person to learn from the ant, which prepares food in summer. Proverbs 10:4 says lazy hands make a man poor, but diligent hands bring wealth. Colossians 3:23 says to work at everything as if for the Lord.", "What the Bible says", ["learn from the ant", "lazy hands make poor", "diligent hands bring wealth", "work as for the Lord"]),
         ("2 Thessalonians 3:10-12 says that if anyone will not work, he shall not eat. Christians must earn their own living, not depend on others without need. Hard work shows love for family and respect for God, and it helps to meet the needs of those who cannot work.", "Not eating without work", ["2 Thessalonians 3:10-12", "earn your own living", "hard work shows love", "help those who cannot work"])],
  prac=[("match", "Match the scripture to the teaching", [("Proverbs 6:6-11", "Learn from the ant"), ("Colossians 3:23", "Work as for the Lord"), ("2 Thessalonians 3:10", "If you will not work, do not eat"), ("Proverbs 10:4", "Diligent hands bring wealth")]),
        ("act", "Buzz session", "Discuss: What happens to a lazy person?", ["Read Proverbs 6:6-11.", "List consequences of idleness.", "Share one example.", "Say what you will do differently."])],
  rev=("tb", "How does the Bible guide us on work?", ["Scripture", "Teaching"], [["Proverbs 6:6-11", "Learn diligence from the ant"], ["Colossians 3:23", "Work wholeheartedly as for the Lord"], ["2 Thessalonians 3:10", "Whoever does not work should not eat"]], True),
  ex=("Quote one teaching on work. (1 mark)", "If anyone will not work, he shall not eat."),
  quiz=[("m", "The ant teaches us:", "diligence", ["laziness", "anger", "pride"]), ("m", "Colossians 3:23 says work as:", "for the Lord", ["for fun", "for no one", "for the king"]), ("t", "Idleness is encouraged in the Bible.", False)]),
 dict(name="Christian Work Ethics",
  beats=[("Christian work ethics are the values that guide how we work. They include honesty, diligence, punctuality, responsibility, cooperation, respect for others, accountability and contentment. Joseph worked faithfully in Potiphar's house and in prison, and God blessed his work (Genesis 39).", "Virtues in work", ["honesty and diligence", "punctuality and responsibility", "cooperation and respect", "Joseph worked faithfully"]),
         ("Employers and workers should be fair: pay just wages, give rest, avoid cheating and bribery. Workers should not steal time or goods. A Christian shows the love of Christ in the workplace by serving others with a good attitude. Discuss how to apply these virtues at school and at home.", "Applying them", ["fair wages and rest", "no cheating or bribery", "do not steal time", "serve with a good attitude"])],
  prac=[("sort", "Is it a Christian work ethic?", [("y", "Work ethic"), ("n", "Against work ethics")], [("Honesty", "y"), ("Taking bribes", "n"), ("Punctuality", "y"), ("Stealing time", "n"), ("Cooperation", "y")]),
        ("act", "Work ethic charts", "Make a chart of work ethics.", ["List five work ethics.", "Give an example of each.", "Add a Bible verse.", "Display it."])],
  rev=("ul", "Which virtues guide Christian work?", ["<b>Honesty</b>, diligence, punctuality.", "<b>Responsibility</b>, cooperation, respect.", "Joseph worked <b>faithfully</b> (Genesis 39)."], True),
  ex=("Give two Christian work ethics. (2 marks)", "Honesty and diligence."),
  quiz=[("m", "Joseph worked in:", "Potiphar's house", ["a school", "a shop", "a ship"]), ("m", "Which is a work ethic?", "Punctuality", ["Bribery", "Theft", "Laziness"]), ("t", "Honesty is a Christian work ethic.", True)]),
 dict(name="Careers and Talents",
  beats=[("God gives each person talents and abilities. In the parable of the talents (Matthew 25:14-30) the servants who used their talents were praised and the one who buried his talent was rebuked. We should discover our talents and develop them.", "Talents"	, ["God gives each person talents", "Matthew 25:14-30", "use them, do not bury them", "discover and develop them"]),
         ("Choose a career by considering your talents, interests, values, school subjects and the needs of society. Ask for advice from parents, teachers and career guides, and pray for guidance. Research careers online or in a library and present what you find. Any honest work can serve God and others.", "Choosing a career", ["your talents and interests", "your values and subjects", "advice from parents and teachers", "pray for guidance"])],
  prac=[("sort", "Is it a wise way of choosing a career?", [("y", "Wise"), ("n", "Not wise")], [("Considering my talents", "y"), ("Choosing only for money", "n"), ("Seeking advice", "y"), ("Copying a friend without thinking", "n"), ("Praying for guidance", "y")]),
        ("act", "Career research", "Research one career and present it.", ["Choose a career.", "Find the skills needed.", "Link it to your talents.", "Present to the class."])],
  rev=("ul", "How should a Christian choose a career?", ["Consider <b>talents</b>, interests and values.", "Seek <b>advice</b> and pray.", "Use your talents, as in the <b>parable of the talents</b>."], True),
  ex=("What does the parable of the talents teach? (2 marks)", "We should use the abilities God has given us."),
  quiz=[("m", "The parable of the talents is in:", "Matthew 25", ["Genesis 1", "Acts 2", "Psalm 23"]), ("m", "We should use our talents to:", "serve God and others", ["hide them", "waste them", "boast"]), ("t", "We can ask parents and teachers for career advice.", True)]),
]
GAME = [("A day of rest", "sabbath"), ("A natural ability", "talent"), ("Steady effort in work", "diligence"), ("A job a person trains for", "career")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
