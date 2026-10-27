"""HRE Grade 9: 3.1 Sikh Principles of Dharma"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "3-1", "Sikh Principles of Dharma"
KIQ = ["How are the Sikh Principles of Dharma relevant today?", "How do you implement the Sikh Principles of Dharma in your spiritual growth?"]
OUT = [("a", "State the Sikh Principles of Dharma"), ("b", "Describe the three pillars of Sikh Dharma"), ("c", "Display the Sikh Principles of Dharma in the school environment")]
GLOSS = [("Dharma", "Righteous living and duty."), ("Daya", "Compassion."), ("Santokh", "Contentment; satisfaction with what one has."), ("Sat", "Truth."), ("Nimrata", "Humility."), ("Pyaar", "Love."), ("Naam Japna", "Remembering God's name through prayer and meditation."), ("Kirat Karni", "Earning an honest living.")]

T = [
 dict(name="The Sikh Principles of Dharma",
  beats=[("Sikh Dharma is the Sikh way of righteous living. Its principles guide character. They include compassion (Daya), contentment (Santokh), truth (Sat), humility (Nimrata) and love (Pyaar). Together they form the five virtues that a Sikh strives to practise.", "Five principles"	, ["compassion: Daya", "contentment: Santokh", "truth: Sat", "humility and love"]),
         ("Compassion means caring for others, especially those who suffer. Contentment means being satisfied with what God has given without greed. Truth means being honest in thought, word and deed. Humility means putting aside pride and serving others. Love means treating all as equal in the eyes of God.", "Meaning"	, ["Daya: care for those who suffer", "Santokh: no greed", "Sat: honesty", "Nimrata: put aside pride"])],
  prac=[("match", "Match the principle to its meaning", [("Daya", "Compassion"), ("Santokh", "Contentment"), ("Sat", "Truth"), ("Nimrata", "Humility")]),
        ("act", "Discuss with peers", "Discuss the Sikh principles of Dharma.", ["List the five principles.", "Give an example of each.", "Say which is hardest.", "Share."])],
  rev=("tb", "How are the Sikh Principles of Dharma relevant today?", ["Principle", "Meaning"], [["Daya", "Compassion"], ["Santokh", "Contentment"], ["Sat", "Truth"], ["Nimrata", "Humility"], ["Pyaar", "Love"]], True),
  ex=("Give two Sikh principles of Dharma. (2 marks)", "Truth and humility."),
  quiz=[("m", "Santokh means:", "contentment", ["anger", "pride", "greed"]), ("m", "Nimrata means:", "humility", ["wealth", "speed", "fear"]), ("t", "Truth is a Sikh principle.", True)]),
 dict(name="The Three Pillars of Sikh Dharma",
  beats=[("Guru Nanak Dev ji taught three pillars of Sikh life. Naam Japna: remember God through prayer and meditation. Kirat Karni: earn an honest living by one's own effort. Vand Chhakna: share what one has with those in need. These pillars bring spiritual, moral and social balance.", "Three pillars"	, ["Naam Japna: remember God", "Kirat Karni: honest living", "Vand Chhakna: share with others", "balanced life"]),
         ("Naam Japna uplifts the spirit; Kirat Karni builds honesty and dignity of work; Vand Chhakna builds community and removes selfishness. The langar, the free community kitchen in every Gurdwara, is an example of sharing and equality, where everyone eats together as equals.", "In practice"	, ["prayer uplifts the spirit", "honest work gives dignity", "sharing builds community", "langar: free kitchen for all"])],
  prac=[("sort", "Which pillar is it?", [("n", "Naam Japna"), ("k", "Kirat Karni"), ("v", "Vand Chhakna")], [("Praying each morning", "n"), ("Working honestly", "k"), ("Giving food to the needy", "v"), ("Meditating on God's name", "n"), ("Refusing bribes", "k"), ("Serving in the langar", "v")]),
        ("act", "Poster", "Create a poster of the three pillars.", ["Draw three pillars.", "Name each one.", "Add an example.", "Display it."])],
  rev=("ul", "What are the three pillars of Sikh Dharma?", ["<b>Naam Japna</b>: remember God.", "<b>Kirat Karni</b>: earn an honest living.", "<b>Vand Chhakna</b>: share with others."], True),
  ex=("What does Vand Chhakna mean? (1 mark)", "Sharing what one has with others."),
  quiz=[("m", "Kirat Karni means:", "honest living", ["idleness", "fighting", "boasting"]), ("m", "The langar is a:", "free community kitchen", ["school", "bank", "market"]), ("t", "The three pillars were taught by Guru Nanak Dev ji.", True)]),
 dict(name="Dharma in the School Environment",
  beats=[("We can display the Sikh principles of Dharma at school. Be truthful in your work and speech. Show compassion by helping a classmate in need. Show humility by listening and not boasting. Be content with what you have, and share your food and books. Work honestly and avoid cheating.", "Living the principles"	, ["be truthful", "help a classmate", "be humble", "share and work honestly"]),
         ("Make posters and video clips, start a service project such as cleaning the compound or collecting food, and encourage friends to follow the principles. Principles of Dharma help to remove evils in society such as greed, corruption, pride and hatred, and they build character.", "Spreading the message"	, ["posters and video clips", "service projects", "encourage friends", "remove evils: greed, pride, hatred"])],
  prac=[("sort", "Does the action show a principle of Dharma?", [("y", "Shows Dharma"), ("n", "Against Dharma")], [("Sharing lunch", "y"), ("Cheating in a test", "n"), ("Helping a new student", "y"), ("Boasting", "n"), ("Telling the truth", "y")]),
        ("act", "Service project", "Plan a school service project based on the three pillars.", ["Choose a project.", "Plan roles.", "Carry it out.", "Reflect on it."])],
  rev=("ul", "How do you implement the Sikh Principles of Dharma in your spiritual growth?", ["Be <b>truthful</b>, humble and compassionate.", "Practise the <b>three pillars</b>.", "Do <b>service</b> and share."], True),
  ex=("Give one way to show humility at school. (1 mark)", "Listening to others without boasting."),
  quiz=[("m", "Sharing food shows:", "Vand Chhakna", ["greed", "pride", "anger"]), ("m", "Dharma helps remove:", "greed and pride", ["kindness", "honesty", "love"]), ("t", "Service projects can show Dharma.", True)]),
]
GAME = [("Righteous living", "dharma"), ("Compassion", "daya"), ("Contentment", "santokh"), ("Free community kitchen", "langar")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
