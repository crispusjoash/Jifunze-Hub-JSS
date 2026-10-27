"""HRE Grade 9: 2.1 Scriptural Texts and Role of Sikh Scriptures"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "2-1", "Scriptural Texts and Role of Sikh Scriptures"
KIQ = ["How do scriptures influence one's lifestyle?", "How does the recitation of scriptures help to acquire efficacy?"]
OUT = [("a", "Outline the role of Sikh scriptures for guidance in one's life"), ("b", "Explain the compilation of Sri Sukhmani Sahib in Sri Guru Granth Sahib ji"), ("c", "Interpret the universal message embedded in the Sri Sukhmani Sahib")]
GLOSS = [("Scripture", "A sacred writing of a religion."), ("Sri Guru Granth Sahib", "The holy scripture of the Sikhs, treated as the living Guru."), ("Sukhmani Sahib", "A prayer of peace composed by Guru Arjan Dev ji, in the Guru Granth Sahib."), ("Ashtpadi", "A hymn of eight verses."), ("Gurbani", "The words of the Gurus; sacred Sikh hymns."),
         ("Naam", "The name of God; remembrance of God."), ("Gurdwara", "The Sikh place of worship."), ("Guru Arjan Dev", "The fifth Sikh Guru who compiled the first Sikh scripture.")]

T = [
 dict(name="The Role of Sikh Scriptures",
  beats=[("Sikh scriptures guide a Sikh's life. The Sri Guru Granth Sahib ji contains the hymns, called Gurbani, of the Sikh Gurus and saints from several faiths. Sikhs treat it as the living Guru, the final spiritual guide. It is kept with great respect in the Gurdwara.", "Sri Guru Granth Sahib ji"	, ["hymns of the Gurus and saints", "Gurbani", "the living Guru", "kept with respect in the Gurdwara"]),
         ("The scripture teaches one God, truth, equality, service, honest work and sharing. Sikhs read, recite and sing Gurbani daily for peace and guidance. Reading it shapes lifestyle: it teaches humility, kindness, courage and the remembrance of God (Naam). Reciting scripture with understanding builds focus, calm and character.", "How it guides"	, ["one God and equality", "service and honest work", "daily reading and singing", "peace, focus and character"])],
  prac=[("sort", "Is it a role of the Sikh scriptures?", [("y", "Role"), ("n", "Not a role")], [("Guidance for daily life", "y"), ("Teaching equality and service", "y"), ("Promoting hatred", "n"), ("Giving peace through Gurbani", "y"), ("Teaching violence", "n")]),
        ("act", "Presentation", "Prepare a presentation on the role of Sikh scriptures.", ["Collect three points.", "Make slides or a chart.", "Present to the class.", "Receive feedback."])],
  rev=("ul", "How do scriptures influence one's lifestyle?", ["The <b>Guru Granth Sahib</b> is the living Guru.", "It teaches <b>one God</b>, equality, service and honest work.", "Daily recitation gives <b>peace</b> and guidance."], True),
  ex=("What is Gurbani? (1 mark)", "The words of the Gurus; sacred Sikh hymns."),
  quiz=[("m", "The Sikh holy scripture is the:", "Guru Granth Sahib", ["Mahabharata only", "Torah", "Dhammapada"]), ("m", "The Sikh place of worship is the:", "Gurdwara", ["Mosque", "Church", "Mandir"]), ("t", "Sikhs treat the Guru Granth Sahib with great respect.", True)]),
 dict(name="Compilation of Sukhmani Sahib",
  beats=[("Guru Arjan Dev ji, the fifth Guru, composed Sukhmani Sahib, the Psalm of Peace. It has 24 Ashtpadis, which are hymns of eight verses each. It speaks of the greatness of God's name, the peace gained by remembering God and the qualities of a God-conscious person. Sikhs recite it for comfort in joy and sorrow.", "Sukhmani Sahib"	, ["composed by Guru Arjan Dev ji", "24 Ashtpadis", "the Psalm of Peace", "recited for comfort"]),
         ("In 1604 Guru Arjan Dev ji compiled the first scripture, the Adi Granth, from the hymns of the Gurus and saints, including Sukhmani Sahib. Later Guru Gobind Singh ji added the hymns of Guru Tegh Bahadur and declared the scripture the eternal Guru, Sri Guru Granth Sahib ji, in 1708. Ashtpadis 17 to 24 are studied in this class.", "Compilation"	, ["1604: Adi Granth compiled", "includes Sukhmani Sahib", "1708: scripture declared the Guru", "study Ashtpadis 17 to 24"])],
  prac=[("order", "Put the events in order", ["Guru Arjan Dev composed Sukhmani Sahib", "Guru Arjan Dev compiled the Adi Granth in 1604", "Guru Tegh Bahadur's hymns were added", "Guru Gobind Singh declared the scripture the Guru in 1708"]),
        ("act", "Research", "Research the compilation of Ashtpadis 17 to 24.", ["Use a library or device.", "Note key points.", "Make a PowerPoint.", "Present for feedback."])],
  rev=("ul", "How was Sukhmani Sahib compiled in the Guru Granth Sahib?", ["Composed by <b>Guru Arjan Dev ji</b>: 24 Ashtpadis.", "Compiled in the Adi Granth in <b>1604</b>.", "Scripture declared the <b>Guru</b> in 1708."], True),
  ex=("How many Ashtpadis are in Sukhmani Sahib? (1 mark)", "Twenty-four."),
  quiz=[("m", "Sukhmani Sahib was composed by:", "Guru Arjan Dev ji", ["Guru Nanak only", "Buddha", "Mahavir"]), ("m", "An Ashtpadi has:", "eight verses", ["two verses", "ten verses", "one verse"]), ("t", "Sukhmani Sahib is called the Psalm of Peace.", True)]),
 dict(name="The Universal Message of Sukhmani Sahib",
  beats=[("Sukhmani Sahib carries a universal message for all people. It teaches that there is one God who pervades everything, that remembering God's name (Naam) brings peace, that humility and service are the marks of a spiritual person, and that all people are equal.", "Universal message"	, ["one God in all", "Naam brings peace", "humility and service", "all people are equal"]),
         ("Its lessons apply in daily life: be calm in trouble, free yourself from pride and anger, serve others without expecting reward, and see the same light in all people. Reflect on a verse, write down its meaning, and share how you can live it at school and at home. The message promotes peace, unity and respect for all faiths.", "Living the message"	, ["be calm in trouble", "free from pride and anger", "serve others", "unity and respect for all faiths"])],
  prac=[("match", "Match the idea to the lesson", [("One God", "All people are equal"), ("Naam", "Remembering God brings peace"), ("Humility", "Mark of a spiritual person"), ("Service", "Helping others without reward")]),
        ("act", "Reflect", "Reflect on a verse and say how to live it.", ["Choose a verse.", "Write its meaning.", "Give an example.", "Share with a partner."])],
  rev=("ul", "How does recitation of scriptures help to acquire efficacy?", ["Teaches <b>one God</b> and equality.", "<b>Naam</b> brings peace.", "Builds <b>humility</b>, service and calm."], True),
  ex=("Give two messages of Sukhmani Sahib. (2 marks)", "One God and equality of all people."),
  quiz=[("m", "Naam is the:", "name of God", ["name of a city", "name of a book", "name of a king"]), ("m", "Sukhmani Sahib teaches:", "peace and humility", ["hatred", "war", "greed"]), ("t", "The message of Sukhmani Sahib is universal.", True)]),
]
GAME = [("The holy scripture of the Sikhs", "guru granth sahib"), ("Sikh place of worship", "gurdwara"), ("A hymn of eight verses", "ashtpadi"), ("The words of the Gurus", "gurbani")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
