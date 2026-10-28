"""IRE Grade 9: 5.1 Virtues in Islam"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "5-1", "Virtues in Islam"
KIQ = ["Why are modesty, contentment and trustworthiness important in Islam?", "How can Muslims practise these virtues?"]
OUT = [("a", "Explain Islamic teachings on modesty, contentment and trustworthiness"), ("b", "Describe ways in which Muslims can practise modesty, contentment and trustworthiness"), ("c", "Appreciate the virtues as a way of obeying Allah")]
GLOSS = [("Akhlaq", "Moral values and good character in Islam."), ("Haya", "Modesty and shyness from doing wrong."), ("Qana'ah", "Contentment with what Allah has given."), ("Amanah", "Trust; being trustworthy and keeping what is entrusted to you."), ("Hijab", "Modest dress and behaviour."),
         ("Sadaqah", "Voluntary charity."), ("Honesty", "Telling the truth and being sincere."), ("Greed", "Wanting more than one needs.")]

T = [
 dict(name="Modesty (Haya)",
  beats=[("Modesty (haya) is a part of faith. The Prophet (S.A.W.) said: Modesty is part of faith (Bukhari and Muslim), and every religion has a distinguishing character; the character of Islam is modesty (Ibn Majah). Modesty includes decent dress, humble speech, lowering the gaze and avoiding immoral places and talk.", "What modesty is"	, ["part of faith", "decent dress", "humble speech", "lowering the gaze"]),
         ("Muslim men and women are commanded to lower their gaze and guard their private parts (Q 24:30-31), and women to dress modestly. Modesty protects dignity, prevents temptation and earns respect. It also applies to behaviour: do not boast, show off, or use obscene words. Practise modesty at school and online.", "Practising modesty"	, ["lower the gaze (Q 24:30-31)", "dress decently", "do not boast or show off", "modest online behaviour"])],
  prac=[("sort", "Does it show modesty?", [("y", "Modest"), ("n", "Not modest")], [("Wearing decent clothes", "y"), ("Using obscene words", "n"), ("Lowering the gaze", "y"), ("Showing off wealth", "n"), ("Speaking humbly", "y")]),
        ("act", "Group discussion", "Discuss ways to practise modesty today.", ["List five ways.", "Link to a Hadith.", "Discuss online modesty.", "Present."])],
  rev=("ul", "Why is modesty important in Islam?", ["Modesty is <b>part of faith</b> (Bukhari and Muslim).", "It includes <b>decent dress</b>, humble speech and lowering the gaze.", "It protects <b>dignity</b>."], True),
  ex=("What is haya? (1 mark)", "Modesty."),
  quiz=[("m", "Modesty is:", "part of faith", ["a sin", "a weakness", "an option"]), ("m", "Q 24:30-31 commands:", "lowering the gaze", ["fighting", "trading", "travelling"]), ("t", "Modesty includes humble speech.", True)]),
 dict(name="Contentment (Qana'ah)",
  beats=[("Contentment is being satisfied with what Allah has given. The Prophet (S.A.W.) said: Wealth is not in having many possessions, but true wealth is the richness of the soul (Bukhari and Muslim). He also said: He who is content with what Allah gave him has succeeded (Muslim).", "What contentment is"	, ["satisfied with what Allah gave", "richness of the soul", "success", "no greed"]),
         ("The content person works hard but does not envy others or complain. Contentment reduces greed, stress and corruption and brings peace. Practise it by thanking Allah, looking at those who have less, avoiding wasteful spending, saving, sharing and avoiding comparison with others.", "Practising contentment"	, ["thank Allah", "look at those with less", "avoid waste and envy", "save and share"])],
  prac=[("sort", "Does it show contentment?", [("y", "Contentment"), ("n", "Greed")], [("Thanking Allah for what I have", "y"), ("Envying a friend's phone", "n"), ("Sharing with those who have less", "y"), ("Spending beyond my means", "n"), ("Saving some money", "y")]),
        ("act", "Gratitude list", "Write a list of blessings from Allah.", ["List ten blessings.", "Say how to thank Allah.", "Share one.", "Keep the list."])],
  rev=("ul", "Why is contentment important in Islam?", ["True wealth is <b>richness of the soul</b> (Bukhari and Muslim).", "Contentment reduces <b>greed</b> and stress.", "Practise: thank Allah, avoid <b>envy</b> and waste."], True),
  ex=("Give one way to practise contentment. (1 mark)", "Thanking Allah for what I have."),
  quiz=[("m", "True wealth is:", "richness of the soul", ["gold only", "land only", "cattle only"]), ("m", "Contentment reduces:", "greed", ["peace", "faith", "work"]), ("t", "A content person works hard.", True)]),
 dict(name="Trustworthiness (Amanah)",
  beats=[("Amanah means trust. A trustworthy person is honest and keeps what is entrusted to him, whether money, property, a secret or a duty. Allah commands: Allah commands you to render back your trusts to those to whom they are due (Q 4:58). The Prophet (S.A.W.) was known as Al-Amin, the Trustworthy, even before prophethood.", "Amanah"	, ["keeping what is entrusted", "Q 4:58", "Al-Amin: the Trustworthy", "honesty in all things"]),
         ("The Prophet (S.A.W.) said that the signs of a hypocrite are three: when he speaks he lies, when he promises he breaks it, and when he is trusted he betrays (Bukhari and Muslim). Practise trustworthiness by telling the truth, keeping promises, returning borrowed items, doing your duties faithfully and keeping secrets.", "Signs of a hypocrite and practice"	, ["lying, breaking promises, betrayal", "tell the truth", "keep promises", "return borrowed things"])],
  prac=[("sort", "Does it show trustworthiness?", [("y", "Trustworthy"), ("n", "Betrayal")], [("Returning a lost purse", "y"), ("Breaking a promise", "n"), ("Keeping a secret", "y"), ("Lying to a teacher", "n"), ("Doing your duty well", "y")]),
        ("act", "Role play", "Role-play a situation where you are trusted with something.", ["Choose a situation.", "Show a trustworthy response.", "Show a betrayal.", "Discuss effects."])],
  rev=("ul", "How can Muslims practise trustworthiness?", ["Keep what is <b>entrusted</b> to you (Q 4:58).", "Tell the <b>truth</b> and keep promises.", "The Prophet was known as <b>Al-Amin</b>."], True),
  ex=("Give one sign of a hypocrite. (1 mark)", "Lying when he speaks."),
  quiz=[("m", "Al-Amin means:", "the Trustworthy", ["the Brave", "the Wise", "the Rich"]), ("m", "Amanah means:", "trust", ["gift", "travel", "prayer"]), ("t", "Keeping promises shows trustworthiness.", True)]),
]
GAME = [("Moral values", "akhlaq"), ("Modesty", "haya"), ("Contentment", "qana'ah"), ("Trust", "amanah")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
