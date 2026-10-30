"""Arabic Grade 9: 2.2 Guided Reading, Reading Aloud (family, stress)"""
from _h import *

ID, TITLE = "2-2", "Reading Aloud: Family and Stress"
KIQ = ["How can you read aloud about family members clearly?", "Why does stress matter when reading aloud?"]
OUT = [("a", "Identify target words about the family and particles (huruf) in sentences"), ("b", "Use appropriate stress when reading aloud"), ("c", "Appreciate the role of extended family members")]
GLOSS = [("تشديد (tashdid)", "The sign shadda, written ّ, which doubles a letter."), ("شدة (shadda)", "The mark above a letter showing it is pronounced twice."), ("أداة التعريف (al)", "The definite article, like the in English."), ("Stress", "Giving more force to a sound, syllable or word."), ("Intonation", "The rise and fall of the voice."), ("Target word", "A word you are learning to read and use.")]

T = [
 tp("Family Words and Particles",
    ("Read aloud this short text: هَذِهِ أُسْرَتِي. أَبِي مُعَلِّمٌ وَأُمِّي طَبِيبَةٌ. جَدِّي فِي الْقَرْيَةِ مَعَ جَدَّتِي. Note the family words أب, أم, جد, جدة and the particles في, مع, with the meaning: in the village with my grandmother.", "A family text", "أبي: my father|أمي: my mother|جدي: my grandfather|جدتي: my grandmother"),
    ("The ending ي on a noun means my: أبي, my father; أمي, my mother; أخي, my brother; أختي, my sister. Particles join the words: مع أخي, with my brother; في بيتنا, in our house; إلى جدتي, to my grandmother.", "My and our", "ي: my|نا: our|مع أخي: with my brother|في بيتنا: in our house"),
    ("Word", [("أخي", "My brother"), ("أختي", "My sister"), ("بيتنا", "Our house"), ("مع جدتي", "With my grandmother")]),
    ("Circle it", "Find family words and particles in a text.", "Read the text silently.|Circle the family words.|Underline each particle.|Read it aloud."),
    ("How can you read aloud about family members clearly?", "Know the <b>family words</b> first.|Read particles with the noun they <b>govern</b>.|Read phrase by <b>phrase</b>."),
    ("Write the Arabic for: my sister. (1 mark)", "أختي (ukhti)."),
    (("The ending ي on a noun means:", "my", "your|our|their"), ("The particle مع means:", "with", "in|on|from"), ("بيتنا means our house.", True))),
 tp("Stress: The Shadda and the Definite Article",
    ("The shadda ّ is a small sign above a letter that means the letter is doubled and said with stress. In جَدَّة jadda, the د is pronounced twice, jad-da, and in أُمّ umm, the م is doubled.", "The shadda", "جدّة: jad-da, grandmother|أمّ: umm, mother|read the letter twice|the sign changes the sound"),
    ("The definite article is ال. Before sun letters such as ش، س، ت، ن، د، the ل is not pronounced and the next letter is stressed with a shadda: الشَّمْسُ ash-shams, the sun. Before moon letters, it is pronounced: الْقَمَرُ al-qamar, the moon.", "Sun and moon letters", "الشمس: ash-shams (sun letter)|القمر: al-qamar (moon letter)|sun letters double|moon letters keep the l"),
    ("Sign", [("شدة ّ", "Doubles the letter"), ("ال", "The definite article"), ("حرف شمسي", "The l is silent"), ("حرف قمري", "The l is heard")]),
    ("Stress drill", "Read words with the shadda aloud.", "Read جدّة.|Read أمّ.|Read الشمس.|Read القمر and compare."),
    ("Why does stress matter when reading aloud?", "The shadda <b>doubles</b> a letter.|Wrong stress can change the <b>meaning</b>.|Intonation makes reading <b>lively</b>."),
    ("What does the shadda show? (1 mark)", "That the letter is doubled and stressed."),
    (("In الشمس, the ل is:", "silent", "doubled twice|the first letter|written twice"), ("القمر is read:", "al-qamar", "ash-qamar|aq-qamar|l-qamar"), ("The shadda doubles a letter in speech.", True))),
 tp("Reading About Extended Family",
    ("Read a paragraph about visiting relatives: في الْعُطْلَةِ أَزُورُ عَمِّي وَخَالَتِي. أَلْعَبُ مَعَ ابْنِ عَمِّي. جَدَّتِي تَحْكِي قِصَّةً. Use a warm, steady voice. Stress the shadda words and pause at the full stop.", "A holiday visit", "عمي: my uncle|خالتي: my aunt|ابن عمي: my cousin|تحكي قصة: tells a story"),
    ("Answer in a sentence or two. Who does the writer visit? What does the grandmother do? Then say why relatives are important: they teach us customs, help in need and keep the family together. Read the text again to a partner with more expression.", "Why extended family matters", "who does the writer visit|what does grandmother do|relatives help in need|read again with feeling"),
    ("Role", [("جدة", "Tells stories"), ("عم", "Cares for the nephew"), ("خالة", "Cares for the child"), ("ابن العم", "Plays with you")]),
    ("Reader", "Read a family paragraph aloud.", "Read silently.|Mark the shadda words.|Read aloud with feeling.|Answer two questions."),
    ("Why should we appreciate our extended family?", "They <b>teach</b> customs and stories.|They <b>help</b> in time of need.|They keep the <b>family</b> together."),
    ("Name one role of a grandmother. (1 mark)", "She tells stories (or gives advice)."),
    (("ابن عمي means:", "my cousin", "my uncle|my brother|my friend"), ("The full stop tells the reader to:", "pause", "shout|skip|stop forever"), ("Reading with feeling makes the text lively.", True))),
]
GAME = [("The doubling sign in Arabic", "shadda"), ("My grandmother, in Arabic", "jaddati"), ("The definite article", "al"), ("The rise and fall of the voice", "intonation")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
