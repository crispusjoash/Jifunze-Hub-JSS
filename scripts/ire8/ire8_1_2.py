"""IRE Grade 8: 1.2 Divisions of the Qur'an"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import more_ire8

ID, TITLE = "1-2", "Divisions of the Qur'an"
KIQ = ["How do the divisions of the Qur'an help in studying it?"]
OUT = [("a", "Explain the divisions of the Qur'an: ayat, surah, juzuu, manzil and ruku"), ("b", "Describe the characteristics of Makkan and Madinan surahs"), ("c", "Use the divisions to make reading and reciting the Qur'an easier")]
GLOSS = [("Ayah (ayat)", "A verse of the Qur'an; the plural is ayat."), ("Surah", "A chapter of the Qur'an. There are 114."), ("Juzuu", "One of the 30 equal parts of the Qur'an."), ("Manzil", "One of the 7 parts for completing the Qur'an in a week."), ("Ruku", "A section within a surah, marked with the letter ain in the margin."),
         ("Makkan surah", "A surah revealed before the Hijra."), ("Madinan surah", "A surah revealed after the Hijra.")]
T = [
 dict(name="The Divisions of the Qur'an",
  beats=[("The Qur'an is divided so that it is easy to read, learn and refer to. The smallest unit is the ayah, or verse. A group of ayat forms a surah, or chapter. There are 114 surahs in the Qur'an. The longest is Al-Baqarah with 286 ayat, and the shortest is Al-Kawthar with 3 ayat.", "Ayat and surah", ["ayah = verse", "surah = chapter", "114 surahs", "Al-Baqarah 286 ayat; Al-Kawthar 3 ayat"]),
         ("The Qur'an is also divided into 30 equal parts called juzuu, so one can finish it in a month, reading one juzuu a day. It is divided into 7 manazil, so one can finish it in a week. Each surah is divided into sections called ruku, marked in the margin with the letter ain. These help in recitation and in prayer.", "Juzuu, manzil and ruku", ["30 juzuu: one a day in a month", "7 manazil: one a day in a week", "ruku: a section marked with ain", "help in reading and prayer"])],
  prac=[("match", "Match the division to its number or meaning", [("Surah", "114 chapters"), ("Juzuu", "30 parts"), ("Manzil", "7 parts"), ("Ayah", "A verse")]), ("act", "Mus'haf work", "Find the juzuu, surah and ruku in a Mus'haf and make notes.", ["Open a Mus'haf.", "Find a surah.", "Find its ruku marks.", "Make notes."])],
  rev=("tb", "What are the divisions of the Qur'an?", ["Division", "Meaning", "Number"], [["Ayah", "A verse", "6 236 (approx.)"], ["Surah", "A chapter", "114"], ["Juzuu", "An equal part for a month", "30"], ["Manzil", "A part for a week", "7"], ["Ruku", "A section within a surah", "(marked ع)"]], False),
  ex=("How many surahs and juzuu are in the Qur'an? (2 marks)", "114 surahs and 30 juzuu."),
  quiz=[("m", "The number of surahs in the Qur'an is:", "114", ["30", "7", "99"]), ("m", "A manzil is one of:", "7 parts", ["30 parts", "114 parts", "5 parts"]), ("t", "A juzuu is one of 30 equal parts of the Qur'an.", True)]),
 dict(name="Makkan and Madinan Surahs",
  beats=[("A Makkan surah is one revealed before the Hijra, the migration of the Prophet (S.A.W.) to Madinah. Makkan surahs are mostly short, with strong and rhythmic verses. They teach tawhid, the Day of Judgement, the stories of earlier prophets and good morals, and they warn those who denied the message.", "Makkan surahs", ["revealed before the Hijra", "short and powerful verses", "tawhid and the Hereafter", "stories of earlier prophets"]),
         ("A Madinan surah is one revealed after the Hijra. Madinan surahs are mostly longer. They give laws and rules such as prayer, fasting, zakat, Hajj, marriage, inheritance and trade; deal with the community and its relations with others; and speak about the hypocrites. Examples: Al-Baqarah, Al-Imran, An-Nisa. Makkan examples: Al-Ikhlas, Al-Kawthar, Yasin.", "Madinan surahs", ["revealed after the Hijra", "longer, with laws and rules", "community and the hypocrites", "Al-Baqarah, Al-Imran, An-Nisa"])],
  prac=[("sort", "Makkan or Madinan characteristic?", [("k", "Makkan"), ("d", "Madinan")], [("Short, powerful verses", "k"), ("Laws on inheritance and trade", "d"), ("Stories of earlier prophets", "k"), ("Rules for the Muslim community", "d"), ("Calls to tawhid and warns of the Day of Judgement", "k")]), ("act", "Class presentation", "Research the characteristics of Makkan and Madinan surahs and present.", ["Research.", "Make a chart.", "Give 3 examples.", "Present."])],
  rev=("tb", "What are the characteristics of Makkan and Madinan surahs?", ["Feature", "Makkan", "Madinan"], [["Time", "Before the Hijra", "After the Hijra"], ["Length", "Mostly short", "Mostly long"], ["Themes", "Tawhid, the Hereafter, earlier prophets, morals", "Laws, community, hypocrites"], ["Examples", "Al-Ikhlas, Yasin", "Al-Baqarah, An-Nisa"]], False),
  ex=("State two differences between Makkan and Madinan surahs. (2 marks)", "Makkan surahs are mostly short and about tawhid; Madinan surahs are longer and about laws."),
  quiz=[("m", "A Madinan surah was revealed:", "after the Hijra", ["before the Hijra", "in the cave", "on Mount Arafat"]), ("m", "Al-Baqarah is a:", "Madinan surah", ["Makkan surah", "juzuu", "manzil"]), ("t", "Makkan surahs are mostly short.", True)]),
 dict(name="Using the Divisions for Reading and Recitation",
  beats=[("The divisions help us in many ways. With juzuu and manazil we can plan to finish the Qur'an in a month or a week. With surahs and ayat we can find verses quickly and refer to them, as in Qur'an 2:255. Ruku divisions show where to pause or how much to recite in a rakah of prayer.", "Benefits"	, ["plan to complete the Qur'an", "find verses quickly", "refer to verses: 2:255", "ruku guide recitation in prayer"]),
         ("Plan to read: a juzuu each day for a month, or a manzil a day for a week, especially in Ramadan. Use the surah number and ayah number to find verses. Memorise in small portions, revise often and recite with tajweed. We appreciate the divisions because they make the Qur'an easy to recite and to study.", "Making a plan"	, ["a juzuu a day or a manzil a day", "use surah and ayah numbers", "memorise small portions", "revise and use tajweed"])],
  prac=[("order", "Put in order to plan reading the Qur'an in a month", ["Take the Mus'haf and find juzuu 1", "Read one juzuu each day", "Revise what you read", "Finish juzuu 30 at the end of the month", "Make dua of khatm"]), ("act", "Recite", "Recite a short surah using ruku divisions as guides.", ["Choose a surah.", "Mark the ruku.", "Recite.", "Revise."])],
  rev=("ul", "How do the divisions help in studying the Qur'an?", ["<b>Juzuu</b> and <b>manzil</b> help to plan completing the Qur'an.", "<b>Surah and ayah numbers</b> help to find and cite verses.", "<b>Ruku</b> guides recitation and prayer.", "They make the Qur'an <b>easy to recite and study</b>."], True),
  ex=("State two ways in which the divisions help in studying the Qur'an. (2 marks)", "They help to plan reading and to find verses."),
  quiz=[("m", "To finish the Qur'an in a month, one reads:", "one juzuu a day", ["one surah a day", "one ayah a day", "one manzil a day"]), ("m", "A reference like 2:255 shows:", "surah and ayah", ["juzuu and manzil", "ruku only", "the page"]), ("t", "The divisions make recitation easier.", True)])
]
GAME = [("A verse of the Qur'an", "ayah"), ("A chapter of the Qur'an", "surah"), ("One of 30 equal parts of the Qur'an", "juzuu"), ("A surah revealed after the Hijra", "madinan surah")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS + more_ire8.GLOSS.get(ID, []), more_ire8.extend(ID, T), GAME, hero='baraka')
