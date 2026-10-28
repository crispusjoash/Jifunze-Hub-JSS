"""IRE Grade 9: 5.2 Significance of Islamic Morality"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "5-2", "Significance of Islamic Morality"
KIQ = ["Why is morality important in Islam?", "How does Islamic morality earn Allah's rewards?"]
OUT = [("a", "Examine the significance of Islamic morality in promoting righteousness"), ("b", "Practise Islamic morality to earn Allah's rewards"), ("c", "Uphold Islamic moral values in society")]
GLOSS = [("Morality", "Principles of right and wrong behaviour."), ("Righteousness", "Living in a way that pleases Allah."), ("Khuluq", "Character."), ("Sincerity", "Doing good only for the sake of Allah."), ("Reward (ajr)", "What Allah gives for good deeds."), ("Role model", "A person whose behaviour is a good example."), ("Sunnah", "The way of the Prophet (S.A.W.)."), ("Justice", "Fairness; giving everyone their due.")]

T = [
 dict(name="Significance of Islamic Morality",
  beats=[("Good character is a main purpose of the Prophet's mission. He (S.A.W.) said: I was sent only to perfect good character (Ahmad). Morality is the practical side of faith: iman shows itself in behaviour. Allah praised the Prophet: And indeed you are of a great moral character (Q 68:4).", "Good character"	, ["purpose of the Prophet's mission", "faith shown in behaviour", "Q 68:4", "perfecting good character"]),
         ("Islamic morality promotes righteousness in the person and in society. It builds trust, peace, justice and cooperation, reduces crime and corruption, strengthens families and earns respect. The Prophet (S.A.W.) said that the heaviest thing on the scale on the Day of Judgement will be good character (Tirmidhi).", "Benefits to society"	, ["trust, peace, justice", "less crime and corruption", "stronger families", "heaviest on the scale"])],
  prac=[("sort", "Is it a benefit of good morals?", [("y", "Benefit"), ("n", "Not a benefit")], [("Peace in society", "y"), ("More corruption", "n"), ("Trust among people", "y"), ("More crime", "n"), ("Strong families", "y")]),
        ("act", "Dramatise", "Dramatise an act showing good morals.", ["Choose a moral value.", "Plan a short scene.", "Perform it.", "Discuss the lesson."])],
  rev=("ul", "Why is morality important in Islam?", ["The Prophet was sent to <b>perfect good character</b> (Ahmad).", "It builds <b>trust</b>, peace and justice.", "Good character is <b>heavy on the scale</b> (Tirmidhi)."], True),
  ex=("Quote one Hadith on character. (1 mark)", "I was sent only to perfect good character."),
  quiz=[("m", "The Prophet was sent to perfect:", "good character", ["trade", "war", "farming"]), ("m", "Good morals reduce:", "corruption", ["peace", "trust", "justice"]), ("t", "Faith is shown in behaviour.", True)]),
 dict(name="Practising Morality to Earn Rewards",
  beats=[("Muslims earn Allah's rewards by practising good morals with sincerity: honesty, kindness, patience, forgiveness, respect for parents and elders, helping the needy, keeping promises, justice and good neighbourliness. Allah says: Whoever does an atom's weight of good will see it (Q 99:7).", "Good deeds"	, ["honesty, kindness, patience", "respect for parents and elders", "help the needy", "an atom's weight of good"]),
         ("The Prophet (S.A.W.) said: The believers with the most perfect faith are those with the best character (Abu Dawud and Tirmidhi), and even a smile to your brother is charity (Tirmidhi). Make good morals a daily habit with sincere intention, and ask Allah to guide your character.", "Sincerity and habit"	, ["best faith, best character", "a smile is charity", "sincere intention", "make it a daily habit"])],
  prac=[("match", "Match the virtue to the action", [("Honesty", "Returning what is not yours"), ("Kindness", "Helping a classmate"), ("Patience", "Staying calm in difficulty"), ("Forgiveness", "Letting go of anger")]),
        ("act", "My moral plan", "Choose three moral habits to practise this week.", ["List the three habits.", "Say how you will do them.", "Record daily.", "Review."])],
  rev=("ul", "How does Islamic morality earn Allah's rewards?", ["Practise <b>honesty</b>, kindness, patience and forgiveness.", "Do good with <b>sincerity</b> (Q 99:7).", "Best faith is the <b>best character</b>."], True),
  ex=("Give two good morals. (2 marks)", "Honesty and kindness."),
  quiz=[("m", "A smile to your brother is:", "charity", ["a crime", "a debt", "a punishment"]), ("m", "We should do good with:", "sincerity", ["pride", "show", "greed"]), ("t", "Good morals can earn Allah's reward.", True)]),
 dict(name="Upholding Moral Values",
  beats=[("Uphold Islamic morality by being a role model at home, at school and in the community. Encourage good and discourage wrong with wisdom and kindness. Obey just laws, work for justice, protect the weak, care for the environment and avoid cheating, theft, corruption and violence.", "Upholding values"	, ["be a role model", "encourage good with kindness", "work for justice", "avoid cheating and corruption"]),
         ("Take part in community service, school clubs and campaigns for good character. Choose friends who encourage good. Remember Prophet Muhammad (S.A.W.) as the best example (Q 33:21). Write a short talk or poster on upholding good morals.", "In society"	, ["community service", "choose good friends", "the Prophet is the best example (Q 33:21)", "talk or poster"])],
  prac=[("sort", "Does it uphold Islamic morals?", [("y", "Upholds"), ("n", "Does not")], [("Reporting corruption", "y"), ("Cheating in exams", "n"), ("Helping the weak", "y"), ("Bullying", "n"), ("Keeping the environment clean", "y")]),
        ("act", "Poster", "Make a poster on upholding good morals.", ["Choose a value.", "Add a Hadith.", "Add a picture.", "Display."])],
  rev=("ul", "How can we uphold Islamic moral values in society?", ["Be a <b>role model</b> (Q 33:21).", "Work for <b>justice</b> and protect the weak.", "Avoid cheating, theft and <b>corruption</b>."], True),
  ex=("Who is the best example for Muslims? (1 mark)", "Prophet Muhammad (S.A.W.)."),
  quiz=[("m", "The best example for Muslims is:", "Prophet Muhammad (S.A.W.)", ["a king", "a trader", "a poet"]), ("m", "To uphold morals we avoid:", "corruption", ["honesty", "kindness", "justice"]), ("t", "Community service upholds good values.", True)]),
]
GAME = [("Character", "khuluq"), ("Principles of right and wrong", "morality"), ("Doing good for Allah alone", "sincerity"), ("Fairness", "justice")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
