"""IRE Grade 9: 1.1 Ulum al-Qur'an"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "1-1", "Ulum al-Qur'an"
KIQ = ["How does the miraculous nature of the Qur'an strengthen iman?", "Why is the language of the Qur'an important?"]
OUT = [("a", "Describe the miraculous nature of the Qur'an to strengthen iman"), ("b", "Explain the language of the Qur'an for better understanding"), ("c", "Appreciate the styles of the Qur'an")]
GLOSS = [("Qur'an", "The final revelation of Allah (S.W.T.) to Prophet Muhammad (S.A.W.)."), ("Mu'jizah", "A miracle given to a prophet by Allah to prove his message."), ("Iman", "Faith; belief in Allah and the articles of faith."), ("I'jaz", "The inimitability of the Qur'an: nothing can match it."), ("Surah", "A chapter of the Qur'an."),
         ("Ayah", "A verse of the Qur'an."), ("Fasahah", "Eloquence in the use of language."), ("Balaghah", "Rhetoric; the art of speaking and writing with beauty and effect.")]

T = [
 dict(name="The Miraculous Nature of the Qur'an",
  beats=[("A miracle (mu'jizah) is an event beyond human power that Allah (S.W.T.) gives to a prophet as proof of his message. The greatest and everlasting miracle of Prophet Muhammad (S.A.W.) is the Qur'an. Other miracles ended with the prophets, but the Qur'an remains for all times.", "The greatest miracle"	, ["a miracle proves a prophet", "the Qur'an is everlasting", "the greatest miracle of Muhammad (S.A.W.)", "challenge to produce its like"]),
         ("The Qur'an is miraculous in many ways. Its language is unmatched in eloquence. It has been preserved without change since its revelation. It contains true predictions, laws for all times, and facts that match later science, such as the stages of the embryo. It also has a profound effect on hearts and changes lives. Allah challenged people to bring a chapter like it, and none could.", "Why it is a miracle"	, ["unmatched eloquence", "preserved without change", "true predictions and timeless laws", "challenge: bring a chapter like it"])],
  prac=[("sort", "Is it a sign of the Qur'an's miraculous nature?", [("y", "Sign of a miracle"), ("n", "Not a sign")], [("Unmatched eloquence", "y"), ("Preserved without change", "y"), ("Contains errors", "n"), ("Challenge nobody could meet", "y"), ("Changes hearts", "y")]),
        ("act", "Notes", "Research and make notes on the miraculous nature of the Qur'an.", ["Find three proofs.", "Note key points.", "Present on a chart.", "Discuss how it strengthens iman."])],
  rev=("ul", "How does the miraculous nature of the Qur'an strengthen iman?", ["It is the <b>everlasting miracle</b> of Prophet Muhammad (S.A.W.).", "Unmatched <b>language</b>; <b>preserved</b> without change.", "Allah <b>challenged</b> people to produce the like of it."], True),
  ex=("What is a mu'jizah? (1 mark)", "A miracle given to a prophet as proof of his message."),
  quiz=[("m", "The greatest miracle of Prophet Muhammad (S.A.W.) is the:", "Qur'an", ["staff", "ark", "she-camel"]), ("m", "A chapter of the Qur'an is a:", "surah", ["ayah", "juz only", "hadith"]), ("t", "The Qur'an has been preserved without change.", True)]),
 dict(name="The Language of the Qur'an",
  beats=[("The Qur'an was revealed in clear Arabic (Q 12:2; Q 26:195). Arabic was chosen because it is rich, precise and was the language of the first listeners, the Arabs, who were famous for their poetry and eloquence. The meaning is best understood in Arabic, though translations help non-Arabic speakers.", "Clear Arabic"	, ["revealed in clear Arabic", "rich and precise", "the first listeners were Arabs", "translations help but are not the original"]),
         ("The Qur'an has its own distinct style. Its verses (ayat) are grouped in chapters (suras); its words have unique rhythm and rhyme; it uses stories, parables, commands, warnings, glad tidings and arguments. Learning the Arabic of the Qur'an, its words and grammar, helps us to read, understand and apply it correctly.", "Style and learning"	, ["ayat and suras", "rhythm and rhyme", "stories, parables, warnings", "learn Arabic to understand"])],
  prac=[("match", "Match the term to its meaning", [("Ayah", "A verse of the Qur'an"), ("Surah", "A chapter of the Qur'an"), ("I'jaz", "Inimitability"), ("Fasahah", "Eloquence")]),
        ("act", "Language study", "Find the meaning of five Arabic words used in the Qur'an.", ["Choose five words.", "Find their meanings.", "Use them in sentences.", "Share."])],
  rev=("ul", "Why is the language of the Qur'an important?", ["It was revealed in <b>clear Arabic</b> (Q 12:2).", "Arabic is <b>rich</b> and precise.", "Learning it helps us <b>understand</b> and apply the Qur'an."], True),
  ex=("In which language was the Qur'an revealed? (1 mark)", "Arabic."),
  quiz=[("m", "The Qur'an was revealed in:", "Arabic", ["Latin", "Greek", "Hebrew"]), ("m", "A verse is called an:", "ayah", ["surah", "juz", "sirah"]), ("t", "Translations help non-Arabic speakers.", True)]),
 dict(name="Styles of the Qur'an",
  beats=[("The Qur'an uses different styles to teach. It tells stories of earlier prophets and nations for lessons (Q 12:111). It gives parables, such as the parable of the seed (Q 2:261), to explain deep ideas in a simple way. It uses commands and prohibitions to guide behaviour.", "Teaching styles"	, ["stories of the prophets", "parables", "commands and prohibitions", "lessons for life"]),
         ("It also gives glad tidings of Paradise for the righteous, warnings of punishment for wrongdoers, arguments that appeal to reason and observation of the universe, and prayers (du'a). Appreciate these styles by reading with understanding, reflecting, memorising selected verses, and applying the lessons in daily life.", "Appreciating the styles"	, ["glad tidings and warnings", "arguments and reflection", "prayers (du'a)", "read, reflect, apply"])],
  prac=[("sort", "Which style is it?", [("s", "Story"), ("p", "Parable"), ("w", "Warning")], [("The story of Prophet Yusuf", "s"), ("The seed that grows seven ears", "p"), ("Punishment for wrongdoers", "w"), ("The story of Prophet Musa", "s"), ("The example of a good word like a good tree", "p"), ("A warning about the Day of Judgement", "w")]),
        ("act", "Recite and reflect", "Read a short surah and reflect on its style.", ["Read it carefully.", "Name the style used.", "State the lesson.", "Share."])],
  rev=("ul", "What are the styles of the Qur'an?", ["<b>Stories</b> of prophets and nations.", "<b>Parables</b> and arguments.", "<b>Commands</b>, warnings, glad tidings and prayers."], True),
  ex=("Name two styles used in the Qur'an. (2 marks)", "Stories and parables."),
  quiz=[("m", "The Qur'an gives glad tidings of:", "Paradise", ["the market", "the desert", "the sea only"]), ("m", "A parable is:", "a story with a lesson", ["a prayer", "a law", "a chapter"]), ("t", "The Qur'an uses arguments that appeal to reason.", True)]),
]
GAME = [("The final revelation to Prophet Muhammad", "qur'an"), ("A miracle given to a prophet", "mu'jizah"), ("A chapter of the Qur'an", "surah"), ("A verse of the Qur'an", "ayah")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
