"""IRE Grade 7: 5.1 Dimensions of Morality in Islam"""
from h7 import *

ID, TITLE = "5-1", "Dimensions of Morality in Islam"
KIQ = ["Why should Muslims have good morals?"]
OUT = [("a", "Identify the sources of morality in Islam"), ("b", "Explain the purpose of morality in promoting uprightness"), ("c", "Practise Islamic moral values and regard them as a form of ibadah")]
GLOSS = [("Akhlaq", "Moral values; character and behaviour."), ("Khuluq", "A person's character."), ("Sunnah", "The way of the Prophet (S.A.W.): his words, actions and approvals."), ("Uprightness (istiqama)", "Being firm on the right path."), ("Ibadah", "Worship; every good deed done for Allah (S.W.T.).")]
T = [
 tp("Sources of Morality in Islam",
  ("The main sources of morality in Islam are the Qur'an and the Sunnah. The Qur'an gives principles, such as being truthful, just, kind, humble and patient, and forbids lying, cheating and cruelty. The Sunnah shows how to practise these values in daily life.", "Sources", ["the Qur'an", "the Sunnah", "Qur'an: principles", "Sunnah: how to practise"]),
  ("The Prophet (S.A.W.) is the best example of good morals. Allah (S.W.T.) said that he was of a great character (68:4), and the Prophet (S.A.W.) said that he was sent to perfect good character. Muslims also learn morals from the lives of the companions, the pious people, and from scholars and parents who teach according to the Qur'an and Sunnah.", "The example", ["Prophet had great character (68:4)", "sent to perfect good character", "learn from companions", "learn from scholars and parents"]),
  [("match", "Match the source with its role", [("Qur'an", "Gives moral principles"), ("Sunnah", "Shows how to practise them"), ("Prophet (S.A.W.)", "The best example of character"), ("Parents and scholars", "Teach morals from the sources")]), ("act", "Research", "Search for sources of morality in Islam and make notes.", ["Search books or the web.", "List sources.", "Give examples.", "Share."])],
  ("What are the sources of morality in Islam?", ["The <b>Qur'an</b> gives principles.", "The <b>Sunnah</b> shows how to practise them.", "The Prophet (S.A.W.) is the <b>best example</b> (68:4)."]),
  ("Name two sources of morality in Islam. (2 marks)", "The Qur'an and the Sunnah."),
  [("m", "A main source of Islamic morality is:", "the Qur'an", ["rumour", "fashion", "luck"]), ("m", "The best example of character is:", "Prophet Muhammad (S.A.W.)", ["a movie star", "a thief", "a ruler who oppresses"]), ("t", "The Sunnah shows how to practise good morals.", True)]),
 tp("Purpose of Morality",
  ("Morality promotes uprightness in society. Good morals make people honest, peaceful and respectful, protect rights and property, build trust, prevent crime, and strengthen families and communities. A society with good morals has peace and justice.", "Purpose", ["uprightness in society", "honesty and trust", "protect rights and property", "peace and justice"]),
  ("Good morals also bring a person's reward from Allah (S.W.T.). The Prophet (S.A.W.) said that nothing is heavier on the scale on the Day of Judgement than good character (Tirmidhi). A Muslim therefore keeps good morals in all places and with all people, including non-Muslims, family and neighbours.", "Reward", ["heavy on the scale", "good morals earn reward", "good morals everywhere", "with everyone"]),
  [("sort", "Does it promote uprightness?", [("y", "Promotes"), ("n", "Does not")], [("Telling the truth", "y"), ("Cheating in exams", "n"), ("Respecting elders", "y"), ("Stealing", "n"), ("Helping neighbours", "y")]), ("act", "Group discussion", "Discuss the purpose of morality and present in class.", ["List purposes.", "Give examples.", "Make a presentation.", "Share."])],
  ("What is the purpose of morality?", ["Promotes <b>uprightness, peace and justice</b>.", "Builds <b>trust</b> and protects rights.", "Brings <b>heavy reward</b> on the Day of Judgement."]),
  ("State two purposes of morality in Islam. (2 marks)", "To promote peace and to build trust."),
  [("m", "Good morals build:", "trust", ["crime", "hatred", "division"]), ("m", "On the scale on the Day of Judgement, nothing is heavier than:", "good character", ["wealth", "fame", "pride"]), ("t", "Good morals apply to everyone, not only to Muslims.", True)]),
 tp("Practising Morals as a Form of Ibadah",
  ("Islam teaches that good morals are part of worship. Smiling, greeting, helping an old person, telling the truth, being patient and removing something harmful from the road are all rewarded as acts of ibadah if done for Allah (S.W.T.). Morality and worship go together.", "Morals are ibadah", ["smiling and greeting", "truthfulness", "removing harm from the road", "rewarded if done for Allah"]),
  ("To practise morals: begin with good intention, learn the values, start at home with parents and siblings, take part in school clubs that teach values, and correct yourself when you make a mistake. Role play can help us to see how good morals look in daily life.", "How to practise", ["good intention", "start at home", "join values clubs", "correct yourself"]),
  [("order", "Order the steps for building good morals", ["Make a good intention", "Learn the values", "Practise at home", "Correct mistakes and keep going"]), ("act", "Role play", "Role play acts that show good morals.", ["Choose a scene.", "Act it out.", "Discuss the value.", "Share."])],
  ("How do we practise Islamic morals?", ["Do them with a <b>good intention</b> as ibadah.", "Begin <b>at home</b> and at school.", "<b>Correct yourself</b> and keep improving."]),
  ("State two good morals that are also acts of ibadah. (2 marks)", "Truthfulness and kindness to neighbours."),
  [("m", "Smiling at a fellow Muslim is:", "rewarded", ["forbidden", "wasteful", "shirk"]), ("m", "A good place to start practising morals is:", "at home", ["nowhere", "only in the market", "only in the mosque"]), ("t", "Good morals are part of worship.", True)])
]
GAME = [("Moral values", "akhlaq"), ("The way of the Prophet (S.A.W.)", "sunnah"), ("Worship", "ibadah"), ("Being firm on the right path", "istiqama")]

def module():
    return mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
