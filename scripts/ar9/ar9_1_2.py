"""Arabic Grade 9: 1.2 Listening for Information, Family"""
from _h import *

ID, TITLE = "1-2", "Listening for Information: Family"
KIQ = ["Why should we listen attentively?"]
OUT = [("a", "Identify members of the extended family from an oral text"), ("b", "Paraphrase key ideas from an oral text"), ("c", "Appreciate the roles of extended family members")]
GLOSS = [("أسرة (usra)", "Family."), ("Nuclear family", "Parents and their children living together."), ("Extended family", "The nuclear family plus grandparents, uncles, aunts and cousins."), ("Paraphrase", "To say the same idea again in your own words."), ("جد / جدة (jadd / jadda)", "Grandfather / grandmother."), ("Vocabulary", "The words you know and can use.")]

T = [
 tp("Members of the Family",
    ("The nuclear family is أب ab, father; أم umm, mother; أخ akh, brother; and أخت ukht, sister. The extended family adds جد jadd, grandfather, and جدة jadda, grandmother. Listen to a recording and pick out each word you hear.", "Nuclear family", "أب: father|أم: mother|أخ: brother|أخت: sister"),
    ("Arabic has separate words for relatives on each side. عم amm is a father's brother and عمة amma his sister. خال khal is a mother's brother and خالة khala her sister. ابن العم ibn al-amm is a cousin.", "Extended family", "عم: father's brother|عمة: father's sister|خال: mother's brother|خالة: mother's sister"),
    ("Relative", [("جد", "Grandfather"), ("جدة", "Grandmother"), ("عم", "Paternal uncle"), ("خالة", "Maternal aunt")]),
    ("Sort-out", "Listen and list the family members you hear.", "Play the recording once.|Write each family word.|Mark nuclear or extended.|Compare lists with a partner."),
    ("Why should we listen attentively?", "Careful listening gives the <b>names</b> of relatives.|Listen again to <b>check</b> words.|Vocabulary grows by <b>hearing</b> it."),
    ("Write the Arabic word for grandmother. (1 mark)", "جدة (jadda)."),
    (("Which word means mother?", "أم", "أب|أخ|جد"), ("خال is a:", "mother's brother", "father's sister|grandfather|cousin"), ("Grandparents belong to the extended family.", True))),
 tp("Paraphrasing Key Ideas",
    ("To paraphrase is to say an idea again in other words and keep the meaning. After listening, note the key ideas: who, what and where. Then retell them briefly. Example: the original says عندي جد كبير, I have an old grandfather.", "What paraphrasing is", "listen for who, what, where|note only key ideas|retell in your own words|keep the meaning the same"),
    ("Do not copy the speaker word for word. Replace some words with others of the same meaning, such as أسرة and عائلة, both meaning family. Compare your retelling with a partner's and agree whether the meaning is the same.", "Same meaning, new words", "أسرة = عائلة: family|use synonyms|keep sentences short|check with a partner"),
    ("Term", [("Paraphrase", "Say it again in your own words"), ("Key idea", "The main point of what you heard"), ("أسرة", "Family"), ("عائلة", "Family, another word")]),
    ("Retell it", "Paraphrase a short recording about a family.", "Listen carefully.|Note two or three key ideas.|Retell them in your own words.|Ask your partner if the meaning is kept."),
    ("How do you paraphrase an oral text?", "Note the <b>key ideas</b> while listening.|Use <b>your own</b> words.|Keep the <b>meaning</b>."),
    ("What does it mean to paraphrase? (1 mark)", "To say an idea again in your own words and keep its meaning."),
    (("A good paraphrase keeps the same:", "meaning", "spelling|speaker|length"), ("Which word is a synonym of أسرة?", "عائلة", "مدرسة|شجرة|كتاب"), ("Paraphrasing means copying every word.", False))),
 tp("Roles of Extended Family Members",
    ("Extended family members help in many ways. Grandparents give advice and tell stories, uncles and aunts care for children and share in family duties, and cousins are friends and playmates. Listen to the roles that a speaker gives to each person.", "Who does what", "grandparents: advice and stories|uncles and aunts: care and support|cousins: friends and playmates|parents: lead the home"),
    ("In a role-play, act the nuclear and extended family. Introduce yourself, for example هذا جدي hadha jaddi, this is my grandfather, and هذه خالتي hadhihi khalati, this is my aunt. Say one thing the person does for the family.", "Role-play", "هذا جدي: this is my grandfather|هذه خالتي: this is my aunt|say what they do|respect every member"),
    ("Phrase", [("هذا أبي", "This is my father"), ("هذه أمي", "This is my mother"), ("هذا جدي", "This is my grandfather"), ("هذه جدتي", "This is my grandmother")]),
    ("Role-play", "Present your family to the class.", "Choose a family member.|Say هذا ... or هذه ...|Tell what they do.|Thank the listeners."),
    ("Why do we value the extended family?", "They give <b>advice</b> and support.|They share <b>duties</b> in the home.|We learn <b>respect</b> from them."),
    ("Say in Arabic: This is my grandmother. (1 mark)", "هذه جدتي (hadhihi jaddati)."),
    (("For a female relative we say:", "هذه", "هذا|ذلك|أين"), ("An aunt may:", "care for children", "never help|live nowhere|only sleep"), ("Respect for both genders is part of family life.", True))),
]
GAME = [("Father's brother, in Arabic", "amm"), ("Mother's sister, in Arabic", "khala"), ("To say it again in your own words", "paraphrase"), ("Grandparents, uncles and aunts together form the ___ family", "extended")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
