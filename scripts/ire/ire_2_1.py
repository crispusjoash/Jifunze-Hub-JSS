"""IRE Grade 9: 2.1 Ulum al-Hadith"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "2-1", "Ulum al-Hadith"
KIQ = ["Why do Muslims study the books of Hadith?", "How are Hadith classified?"]
OUT = [("a", "Identify the six authentic books of Hadith"), ("b", "Describe the characteristics of the classes of Hadith"), ("c", "Appreciate the compilation of Hadith")]
GLOSS = [("Hadith", "A saying, action or approval of Prophet Muhammad (S.A.W.) reported by his companions."), ("Sahih", "Authentic; a Hadith with a sound chain and sound text."), ("Hasan", "Good; a Hadith slightly lower than sahih in reliability."), ("Dhaif", "Weak; a Hadith with a flaw in its chain or text."), ("Isnad", "The chain of narrators of a Hadith."),
         ("Matn", "The text of a Hadith."), ("Sahabah", "The companions of Prophet Muhammad (S.A.W.)."), ("Tabi'un", "The generation that followed the companions.")]

T = [
 dict(name="The Six Authentic Books of Hadith",
  beats=[("The Hadith are the second source of guidance after the Qur'an. They explain the Qur'an and show how the Prophet (S.A.W.) lived. Six collections are known as the authentic books (Kutub al-Sittah): Sahih al-Bukhari, Sahih Muslim, Sunan Abu Dawud, Jami' al-Tirmidhi, Sunan al-Nasa'i and Sunan Ibn Majah.", "The six books"	, ["Sahih al-Bukhari", "Sahih Muslim", "Abu Dawud, Tirmidhi", "Nasa'i and Ibn Majah"]),
         ("Imam al-Bukhari (d. 870 CE) and Imam Muslim (d. 875 CE) are the most respected, and their books are called the Sahihayn. They collected Hadith by travelling widely and checking the narrators' honesty and memory. Muslims use these books to learn the Sunnah and live by it.", "The collectors"	, ["Bukhari and Muslim: the Sahihayn", "travelled widely", "checked narrators", "learn and live the Sunnah"])],
  prac=[("sort", "Is it one of the six authentic books of Hadith?", [("y", "One of the six"), ("n", "Not one of the six")], [("Sahih al-Bukhari", "y"), ("Sahih Muslim", "y"), ("Sunan Ibn Majah", "y"), ("The Torah", "n"), ("Jami' al-Tirmidhi", "y")]),
        ("act", "Share the Hadith books", "Research and share about the six Hadith books.", ["List the six books.", "Name their compilers.", "Make a chart.", "Present."])],
  rev=("ol", "Which are the six authentic books of Hadith?", ["<b>Sahih al-Bukhari</b>", "<b>Sahih Muslim</b>", "<b>Sunan Abu Dawud</b>", "<b>Jami' al-Tirmidhi</b>", "<b>Sunan al-Nasa'i</b> and <b>Sunan Ibn Majah</b>"], True),
  ex=("Name the two most respected Hadith books. (2 marks)", "Sahih al-Bukhari and Sahih Muslim."),
  quiz=[("m", "The second source of guidance in Islam is:", "Hadith", ["Torah", "Poetry", "Custom"]), ("m", "The Sahihayn are by:", "Bukhari and Muslim", ["Tirmidhi and Nasa'i", "Abu Dawud and Ibn Majah", "Malik and Shafi'i"]), ("t", "There are six authentic books of Hadith.", True)]),
 dict(name="Classes of Hadith",
  beats=[("Hadith are classified by reliability. A Hadith has two parts: the isnad (chain of narrators) and the matn (text). A Sahih (authentic) Hadith has an unbroken chain of narrators who are honest and have excellent memory, and a text with no flaw or contradiction.", "Isnad, matn and sahih"	, ["isnad: chain of narrators", "matn: the text", "sahih: authentic", "unbroken chain; honest narrators"]),
         ("A Hasan (good) Hadith meets the conditions of a sahih Hadith but the narrators' memory is slightly weaker. A Dhaif (weak) Hadith fails one or more conditions, such as a broken chain or a narrator known for poor memory or dishonesty. Sahih and hasan Hadith are used for rulings; weak Hadith are not used for matters of belief or law.", "Hasan and dhaif"	, ["hasan: good, slightly weaker memory", "dhaif: weak", "sahih and hasan used for rulings", "weak not used for law or belief"])],
  prac=[("match", "Match the class to its feature", [("Sahih", "Unbroken chain, honest narrators with excellent memory"), ("Hasan", "Narrators' memory slightly weaker"), ("Dhaif", "Has a flaw in its chain or text"), ("Isnad", "Chain of narrators")]),
        ("act", "Classify", "Discuss why Hadith need to be classified.", ["List the three classes.", "Give a feature of each.", "Explain why a chain matters.", "Present."])],
  rev=("tb", "How are Hadith classified?", ["Class", "Feature"], [["Sahih", "Authentic; unbroken chain and sound text"], ["Hasan", "Good; slightly weaker memory"], ["Dhaif", "Weak; flaw in chain or text"]], True),
  ex=("What is an isnad? (1 mark)", "The chain of narrators of a Hadith."),
  quiz=[("m", "A sahih Hadith is:", "authentic", ["weak", "forged", "unknown"]), ("m", "The matn is the:", "text of the Hadith", ["chain", "title", "book"]), ("t", "Weak Hadith are not used for matters of law.", True)]),
 dict(name="Compilation of Hadith",
  beats=[("The Hadith were first memorised and practised by the companions (sahabah) and taught orally. Some companions also wrote them down. Prophet Muhammad (S.A.W.) told them to convey his teachings. The companions were careful to report exactly what they heard and saw.", "The first generation"	, ["companions memorised Hadith", "taught orally", "some wrote them down", "careful and exact"]),
         ("The next generation, the Tabi'un, continued, and under Caliph Umar ibn Abd al-Aziz (about 100 AH) the collection of Hadith began officially. In the third century AH scholars such as Bukhari and Muslim compiled the major books, testing every narrator. We appreciate this work by learning and practising the Sunnah faithfully and by never inventing or spreading false Hadith.", "Compilation"	, ["Tabi'un continued", "Umar ibn Abd al-Aziz ordered collection", "major books in the 3rd century AH", "never spread false Hadith"])],
  prac=[("order", "Put the compilation in order", ["Companions memorised and taught Hadith", "The Tabi'un continued the work", "Official collection began", "The major books were compiled"]),
        ("act", "Discuss", "Discuss why we must never spread false Hadith.", ["Say why accuracy matters.", "Give an example of false news.", "Say what to do before sharing.", "Share."])],
  rev=("ul", "Why do Muslims study the books of Hadith?", ["Companions <b>memorised</b> and taught Hadith.", "Collection began under <b>Umar ibn Abd al-Aziz</b>.", "Bukhari and Muslim <b>tested</b> every narrator."], True),
  ex=("Who were the Tabi'un? (1 mark)", "The generation that followed the companions."),
  quiz=[("m", "The companions of the Prophet are called:", "Sahabah", ["Tabi'un", "Imams", "Scribes"]), ("m", "We must never:", "spread false Hadith", ["learn Hadith", "teach Hadith", "recite the Qur'an"]), ("t", "Narrators were tested for honesty.", True)]),
]
GAME = [("A saying or action of the Prophet", "hadith"), ("The chain of narrators", "isnad"), ("Authentic Hadith", "sahih"), ("The companions of the Prophet", "sahabah")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
