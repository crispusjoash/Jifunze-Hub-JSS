"""CRE Grade 9: 2.1 Christian Moral Values: Sexual Purity"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import crex

ID, TITLE = "2-1", "Christian Moral Values: Sexual Purity"
KIQ = ["How can you live a morally upright life?", "Why should you maintain sexual purity as a Christian youth?"]
OUT = [("a", "Elaborate Christian moral values a young person should uphold"), ("b", "Describe forbidden sexual practices outlined in the Bible"), ("c", "Use Christian moral values and life skills that foster sexual purity"), ("d", "Desire to live a morally upright life as guided by the Bible")]
GLOSS = [("Sexual purity", "Keeping oneself free from sexual immorality, in thought and action."), ("Abstinence", "Choosing not to have sex before marriage."), ("Immorality", "Behaviour that goes against what is morally right."), ("Temptation", "A strong pull to do something wrong."), ("Self-control", "The ability to manage your own desires and actions."), ("Integrity", "Being honest and having strong moral principles."), ("Peer pressure", "Influence from people your age to behave in a certain way."), ("Assertiveness", "Saying no firmly and respectfully.")]

T = [
 dict(name="Christian Moral Values for Youth",
  beats=[("A moral value is a standard of right living. The Bible calls young people to holiness: God's will is for you to be holy and to avoid sexual immorality (1 Thessalonians 4:3). Be holy because God is holy (Leviticus 11:44). Your body is a temple of the Holy Spirit (1 Corinthians 6:19-20).", "Holy living", ["God's will: holiness", "avoid sexual immorality", "be holy as God is holy", "the body is a temple"]),
         ("Values to uphold: self-control, respect for oneself and others, integrity, honesty, faithfulness, love and responsibility. 1 Corinthians 15:33 warns that bad company corrupts good character. Choose friends who encourage right living and read the Bible and pray for strength.", "Values", ["self-control and respect", "integrity and honesty", "choose good friends", "pray and read the Bible"])],
  prac=[("match", "Match the scripture to the teaching", [("1 Thessalonians 4:3", "God's will is holiness"), ("Leviticus 11:44", "Be holy as God is holy"), ("1 Corinthians 15:33", "Bad company corrupts"), ("1 Corinthians 6:19-20", "Your body is a temple")]),
        ("act", "Brainstorm", "List the moral values a youth should hold.", ["Write five values.", "Say how each helps you.", "Link one to a Bible verse.", "Share with the class."])],
  rev=("ul", "How can you live a morally upright life?", ["Be <b>holy</b> (Leviticus 11:44; 1 Thessalonians 4:3).", "Treat the body as a <b>temple</b> (1 Corinthians 6:19-20).", "Choose <b>good friends</b> (1 Corinthians 15:33).", "Practise self-control, integrity and respect."], True),
  ex=("Give two moral values for youths. (2 marks)", "Self-control and integrity."),
  quiz=[("m", "Bad company corrupts:", "good character", ["bad weather", "food", "buildings"]), ("m", "Your body is a:", "temple of the Holy Spirit", ["machine", "tool", "toy"]), ("t", "Self-control is a moral value.", True)]),
 dict(name="Forbidden Sexual Practices",
  beats=[("The Bible forbids sexual practices that go against God's design. These include fornication (sex outside marriage), adultery (sex with another's spouse), incest, homosexual practice, bestiality and prostitution (Galatians 5:19; Leviticus 18:5-23; Romans 1:26-27; 1 Corinthians 6:13, 18).", "What the Bible forbids", ["fornication, adultery", "incest", "homosexual practice, bestiality", "prostitution"]),
         ("These practices hurt people: they cause diseases, unwanted pregnancy, broken relationships, guilt and loss of self-respect. God forbids them because He loves us and wants what is best for us. Marriage between a man and a woman is God's plan for sexual relations.", "Why forbidden", ["diseases and unwanted pregnancy", "broken relationships and guilt", "God loves us", "marriage is God's plan"])],
  prac=[("sort", "Does the Bible permit or forbid it?", [("p", "Permitted within marriage"), ("f", "Forbidden")], [("Sex within marriage", "p"), ("Adultery", "f"), ("Fornication", "f"), ("Faithfulness in marriage", "p"), ("Incest", "f")]),
        ("act", "Skit", "Perform a skit on avoiding being lured into immorality.", ["Choose a lure, such as peer pressure.", "Show how to say no.", "Show who to talk to.", "Discuss the lessons."])],
  rev=("ul", "Which sexual practices does the Bible forbid?", ["<b>Fornication</b> and <b>adultery</b> (Galatians 5:19).", "<b>Incest</b>, bestiality, prostitution (Leviticus 18).", "Homosexual practice (Romans 1:26-27)."], True),
  ex=("What is adultery? (1 mark)", "Sex between a married person and someone who is not their spouse."),
  quiz=[("m", "Sex outside marriage is called:", "fornication", ["marriage", "baptism", "worship"]), ("m", "Galatians 5:19 lists:", "acts of the sinful nature", ["fruits of the Spirit", "healing miracles", "parables"]), ("t", "God forbids these practices because He loves us.", True)]),
 dict(name="Life Skills for Purity",
  beats=[("Life skills help us to stay pure. Self-awareness: know your weaknesses and triggers. Assertiveness: say no firmly. Decision-making: think about consequences before acting. Self-esteem: value yourself. Self-control: master your desires. Respect: treat others with dignity.", "Skills"	, ["self-awareness", "assertiveness: say no", "decision-making", "self-esteem and self-control"]),
         ("Practical steps: avoid places and media that lure you, keep busy with sports and hobbies, choose good friends, talk to parents, guardians or counsellors when faced with moral decisions, and pray, as in the Lord's Prayer: Lead us not into temptation (Matthew 6:13). Jesus overcame temptation with the word of God.", "Steps"	, ["avoid risky places and media", "keep busy; good friends", "talk to parents or counsellors", "pray: Matthew 6:13"])],
  prac=[("match", "Match the life skill to what it means", [("Assertiveness", "Saying no firmly"), ("Self-control", "Mastering your desires"), ("Decision-making", "Thinking about consequences"), ("Self-esteem", "Valuing yourself")]),
        ("act", "Role play", "Role-play how to say no to peer pressure.", ["Choose a pressure situation.", "Say no firmly and politely.", "Suggest another activity.", "Discuss how it felt."])],
  rev=("ul", "How can you maintain sexual purity?", ["Use life skills: <b>assertiveness</b>, self-control, decision-making.", "Avoid <b>lures</b>; keep busy; choose good friends.", "<b>Talk</b> to parents or counsellors and <b>pray</b> (Matthew 6:13)."], True),
  ex=("Name two life skills that help purity. (2 marks)", "Assertiveness and self-control."),
  quiz=[("m", "Assertiveness is:", "saying no firmly and politely", ["staying silent", "shouting", "running"]), ("m", "Jesus overcame temptation by:", "the word of God", ["anger", "running", "silence"]), ("t", "We can talk to counsellors about moral decisions.", True)]),
 dict(name="Living an Upright Life",
  beats=[("A morally upright life brings peace, a good name, healthy relationships, success in studies and pleasure to God. Psalm 119:9 asks: How can a young person stay on the path of purity? By living according to your word. The Bible guides us in every area.", "Why live uprightly", ["peace and a good name", "healthy relationships", "success in studies", "pleases God"]),
         ("If we fail, God forgives those who confess and turn away from sin (1 John 1:9). Choose today to live by the Bible. Make a personal commitment, find an accountability friend or mentor, and encourage others to do the same.", "God forgives"	, ["God forgives (1 John 1:9)", "make a commitment", "find a mentor", "encourage others"])],
  prac=[("sort", "Does it help you live uprightly?", [("y", "Helps"), ("n", "Does not help")], [("Reading the Bible", "y"), ("Bad company", "n"), ("Prayer", "y"), ("Watching immoral content", "n"), ("A mentor", "y")]),
        ("act", "Commitment", "Write a personal commitment to live a pure life.", ["Write three promises.", "Add a Bible verse.", "Sign it.", "Keep it in your Bible."])],
  rev=("ul", "Why should you maintain sexual purity as a Christian youth?", ["It <b>pleases God</b> and protects health.", "It builds <b>respect</b>, a good name and a bright future.", "God <b>forgives</b> those who confess (1 John 1:9)."], True),
  ex=("Quote Psalm 119:9 in your own words. (2 marks)", "A young person stays pure by living by God's word."),
  quiz=[("m", "Psalm 119:9 says purity comes by:", "living by God's word", ["money", "luck", "fame"]), ("m", "God forgives those who:", "confess and turn away", ["hide sin", "boast", "blame others"]), ("t", "A mentor can help us stay on track.", True)]),
]
GAME = [("Keeping free from sexual immorality", "sexual purity"), ("Choosing not to have sex before marriage", "abstinence"), ("A strong pull to do wrong", "temptation"), ("Saying no firmly and politely", "assertiveness")]

def module():
    O2, T2 = crex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='zuri')
