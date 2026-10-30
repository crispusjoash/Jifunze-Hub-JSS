"""Arabic Grade 9: 3.3 Guided Writing, Vocabulary and sentences (animals)"""
from _h import *

ID, TITLE = "3-3", "Writing About Animals"
KIQ = ["How can writing skills help in learning Arabic?", "How do sentences help us to describe?"]
OUT = [("a", "Outline vocabulary on animals and birds in writing"), ("b", "Construct simple sentences describing animals"), ("c", "Appreciate writing skills in Arabic")]
GLOSS = [("جملة اسمية (jumla ismiyya)", "A nominal sentence, which begins with a noun, such as القطة صغيرة."), ("مبتدأ (mubtada')", "The subject of a nominal sentence."), ("خبر (khabar)", "The part that tells something about the subject."), ("مذكر (mudhakkar)", "Masculine."), ("مؤنث (mu'annath)", "Feminine."), ("Mosaic", "A picture made from many small pieces.")]

T = [
 tp("Writing Animal Vocabulary",
    ("Write the names of animals and birds in Arabic. Pets: قطة، كلب، أرنب (rabbit). Farm: بقرة، خروف، ماعز، حمار (donkey), دجاجة. Wild: أسد، فيل، زرافة، قرد (monkey). Birds: طائر، نسر (eagle)، بجعة (swan).", "Animal words", "pets: قطة، كلب، أرنب|farm: بقرة، خروف، حمار|wild: أسد، فيل، قرد|birds: طائر، نسر"),
    ("Make a vocabulary chart with the animal's name, a drawing and its colour. Group animals as pets, farm and wild. Write the plural, too: كلاب kilab, dogs; أسود usud, lions; طيور tuyur, birds.", "Chart and plurals", "name, picture and colour|group the animals|كلب ← كلاب: dogs|أسد ← أسود: lions"),
    ("Singular and plural", [("كلب", "Dog, plural كلاب"), ("أسد", "Lion, plural أسود"), ("طائر", "Bird, plural طيور"), ("بقرة", "Cow, plural أبقار")]),
    ("Chart it", "Make a chart of animals in Arabic.", "Choose six animals.|Write each in Arabic.|Draw and colour them.|Group them."),
    ("How can writing skills help in learning Arabic?", "Writing fixes <b>spelling</b> in memory.|Charts <b>organise</b> words.|You must know each word's <b>shape</b>."),
    ("Write the plural of كلب in Arabic. (1 mark)", "كلاب (kilab)."),
    (("The plural of أسد is:", "أسود", "كلاب|طيور|أبقار"), ("A group made of animals that live free is:", "wild animals", "pets|farm animals|toys"), ("Learning each plural with its singular is helpful.", True))),
 tp("Simple Sentences About Animals",
    ("A nominal sentence جملة اسمية starts with a noun, the mubtada', followed by the khabar. الأسد قوي, the lion is strong. القطة صغيرة, the cat is small. The noun after ال is the subject and the next word describes it.", "Noun then description", "الأسد قوي: the lion is strong|القطة صغيرة: the cat is small|first the subject|then the description"),
    ("Build more sentences using colour and size. الحصان كبير وأسود, the horse is big and black. البقرة بيضاء وكبيرة, the cow is white and big. For a feminine noun the adjective adds ة, or changes shape, as in أحمر ← حمراء.", "Colour and size", "الحصان كبير وأسود: the horse is big and black|البقرة بيضاء وكبيرة: the cow is white and big|feminine adds ة|check by reading aloud"),
    ("Sentence", [("الأسد قوي", "The lion is strong"), ("القطة صغيرة", "The cat is small"), ("الحصان أسود", "The horse is black"), ("البقرة كبيرة", "The cow is big")]),
    ("Write six", "Write six sentences about animals.", "Choose an animal.|Write the subject.|Add size or colour.|Check the gender match."),
    ("How do sentences help us to describe?", "A noun names <b>what</b> we describe.|An adjective tells <b>how</b> it is.|The adjective <b>agrees</b> in gender."),
    ("Write in Arabic: The lion is strong. (1 mark)", "الأسد قوي (al-asad qawi)."),
    (("The subject of a nominal sentence is called:", "مبتدأ", "خبر|حرف|فعل"), ("A feminine noun takes an adjective that is:", "feminine", "masculine only|missing|plural only"), ("القطة صغيرة is a nominal sentence.", True))),
 tp("Appreciating Writing: Captions and Posters",
    ("Use your writing for something real. Make a mosaic or a poster of a farm animal and write a sentence under it: هذه بقرة بيضاء. تعطينا الحليب. Captions should be short and correct.", "Writing for display", "pick an animal|write a short caption|check spelling|display for others"),
    ("Show your work at the class exhibition and explain in Arabic what you wrote. Say something about the animal's role: it gives milk, eggs or wool or carries loads. Writing helps you to remember words, to think clearly and to share what you know.", "Share your writing", "explain your poster|say the animal's role|ask for feedback|thank your helpers"),
    ("Caption", [("هذه بقرة", "This is a cow"), ("تعطينا الحليب", "It gives us milk"), ("هذا خروف", "This is a sheep"), ("يعطينا الصوف", "It gives us wool")]),
    ("Poster", "Make a poster with an Arabic caption.", "Draw an animal.|Write the caption.|Check the writing.|Present your poster."),
    ("Why do we value writing skills in Arabic?", "It helps us <b>remember</b> words.|It helps us <b>think</b> and share.|Careful writing shows <b>respect</b> for readers."),
    ("Say in Arabic: This is a cow. (1 mark)", "هذه بقرة (hadhihi baqara)."),
    (("For a feminine noun we say:", "هذه", "هذا|ذلك|ذاك"), ("تعطينا الحليب means it gives us:", "milk", "wool|eggs|meat"), ("Writing for an audience improves care.", True))),
]
GAME = [("Dogs, plural in Arabic", "kilab"), ("A sentence that starts with a noun", "nominal"), ("The subject of such a sentence", "mubtada"), ("Cow, in Arabic", "baqara")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
