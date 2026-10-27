"""HRE Grade 9: 6.1 Sikh Sanskaars"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "6-1", "Sikh Sanskaars"
KIQ = ["Why does a person need Sanskaars in life?", "How do Sanskaars connect people to their faith?"]
OUT = [("a", "Outline the five Sanskaars as per Sikh Dharma"), ("b", "Illustrate the significance of the five Sikh Sanskaars"), ("c", "Appreciate the Sikh Sanskaars for harmonious living")]
GLOSS = [("Sanskaar", "A rite of passage marking an important stage in life."), ("Naam Karan", "The naming ceremony of a baby."), ("Dastar Bandhan", "The turban-tying ceremony."), ("Amrit Sanchar", "The initiation (baptism) into the Khalsa."), ("Anand Karaj", "The Sikh marriage ceremony, meaning blissful union."),
         ("Antim Sanskaar", "The last rites after death."), ("Hukamnama", "A random verse read from the Guru Granth Sahib as the day's guidance."), ("Khalsa", "The community of initiated Sikhs.")]

T = [
 dict(name="The Five Sikh Sanskaars",
  beats=[("Sanskaars are rites of passage that mark important stages of life and strengthen faith. Sikh Dharma has five. Naam Karan, the naming ceremony. Dastar Bandhan, the tying of the turban. Amrit Shakna (Amrit Sanchar), the baptism or initiation into the Khalsa. Anand Karaj, the marriage. Antim Sanskaar, the last rites at death.", "Five Sanskaars"	, ["naam karan: naming", "dastar bandhan: turban", "amrit shakna: baptism", "anand karaj and antim sanskaar"]),
         ("They follow the stages of life: birth, youth, initiation, marriage and death. They are performed in the presence of the Guru Granth Sahib with prayers (Ardas), hymns (kirtan) and a shared meal. Families and the community take part, reminding everyone of their faith and duties.", "Stages of life"	, ["birth, youth, initiation", "marriage and death", "Ardas, kirtan, shared meal", "families and community take part"])],
  prac=[("order", "Put the Sanskaars in the order of life", ["Naam Karan", "Dastar Bandhan", "Amrit Shakna", "Anand Karaj", "Antim Sanskaar"]),
        ("act", "Presentation", "Make a presentation on the five Sikh Sanskaars.", ["Prepare a flip chart.", "Explain each Sanskaar.", "Present to the class.", "Answer questions."])],
  rev=("ol", "What are the five Sikh Sanskaars?", ["<b>Naam Karan</b>: naming.", "<b>Dastar Bandhan</b>: turban tying.", "<b>Amrit Shakna</b>: baptism.", "<b>Anand Karaj</b>: marriage.", "<b>Antim Sanskaar</b>: last rites."], True),
  ex=("Name two Sikh Sanskaars. (2 marks)", "Naam Karan and Anand Karaj."),
  quiz=[("m", "Naam Karan is the:", "naming ceremony", ["marriage", "funeral", "baptism"]), ("m", "Anand Karaj is:", "the marriage ceremony", ["a naming", "a funeral", "a feast"]), ("t", "There are five Sikh Sanskaars.", True)]),
 dict(name="Significance of the Sanskaars",
  beats=[("Naam Karan welcomes the child into the community. The family attends the Gurdwara; the Guru Granth Sahib is opened at random, and the first letter of the Hukamnama is used to choose the name. Dastar Bandhan marks a boy's or girl's growth in responsibility, as the turban stands for honour, courage and equality.", "Naming and the turban"	, ["welcomes the child", "name from the Hukamnama", "turban: honour and courage", "growth in responsibility"]),
         ("Amrit Shakna initiates a person into the Khalsa with a commitment to the Sikh code, including the five Ks. Anand Karaj joins two people in a blissful union before the Guru Granth Sahib, who walk four rounds (lavan). Antim Sanskaar is performed with hymns and prayers, reminding us that life is temporary and the soul returns to God.", "Initiation, marriage and death"	, ["Khalsa commitment and five Ks", "four lavan in marriage", "hymns at the last rites", "life is temporary"])],
  prac=[("match", "Match the Sanskaar to its significance", [("Naam Karan", "Welcomes the child into the community"), ("Dastar Bandhan", "Honour and responsibility"), ("Amrit Shakna", "Commitment to the Khalsa"), ("Anand Karaj", "Blissful union before the Guru")]),
        ("act", "Interview", "Interview a Sikh resource person or visit a Gurdwara.", ["Prepare questions.", "Note the answers.", "Write a short report.", "Share with the class."])],
  rev=("tb", "Why does a person need Sanskaars in life?", ["Sanskaar", "Significance"], [["Naam Karan", "Welcomes the child; the name is chosen from the Hukamnama"], ["Dastar Bandhan", "Honour, courage, responsibility"], ["Amrit Shakna", "Initiation into the Khalsa"], ["Anand Karaj", "Union before the Guru, four lavan"], ["Antim Sanskaar", "Hymns and prayers at death"]], True),
  ex=("What does the turban stand for? (1 mark)", "Honour, courage and equality."),
  quiz=[("m", "In Anand Karaj the couple walk:", "four rounds", ["one round", "ten rounds", "no rounds"]), ("m", "The Khalsa initiation is:", "Amrit Shakna", ["Naam Karan", "Anand Karaj", "Antim Sanskaar"]), ("t", "Sanskaars are done before the Guru Granth Sahib.", True)]),
 dict(name="Sanskaars and Harmonious Living",
  beats=[("Sanskaars connect people to their faith and community at the key stages of life. They teach values: gratitude, responsibility, commitment, love, equality and acceptance of life and death. They bring families and neighbours together to share joy and sorrow.", "Why they matter"	, ["connect us to faith", "teach values", "bring families together", "share joy and sorrow"]),
         ("Appreciate the Sanskaars by respecting the customs of your faith and others, taking part with understanding, listening to discourses, and showing kindness at weddings, naming ceremonies and funerals. Write a short reflection on a Sanskaar you have attended and what it taught you.", "Appreciating them"	, ["respect all customs", "take part with understanding", "be kind at ceremonies", "write a reflection"])],
  prac=[("sort", "Does the action show respect for Sanskaars?", [("y", "Shows respect"), ("n", "Disrespectful")], [("Attending quietly with a covered head", "y"), ("Laughing during the ceremony", "n"), ("Helping serve food", "y"), ("Taking photos without asking", "n"), ("Listening to the discourse", "y")]),
        ("act", "Reflection", "Write a short reflection on a Sanskaar you have attended.", ["Describe the ceremony.", "Say what it taught you.", "Say how it unites people.", "Share."])],
  rev=("ul", "How do Sanskaars connect people to their faith?", ["They mark <b>stages of life</b> with prayer.", "They teach <b>values</b> and commitment.", "They unite <b>families</b> and community."], True),
  ex=("Give one value taught by the Sanskaars. (1 mark)", "Responsibility."),
  quiz=[("m", "Sanskaars connect people to their:", "faith and community", ["enemies", "jobs", "phones"]), ("m", "At ceremonies we should be:", "respectful", ["rude", "noisy", "careless"]), ("t", "Sanskaars bring families together.", True)]),
]
GAME = [("A rite of passage", "sanskaar"), ("The naming ceremony", "naam karan"), ("The Sikh marriage ceremony", "anand karaj"), ("The community of initiated Sikhs", "khalsa")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
