"""Mandarin Grade 9: Theme 3 My Surroundings, Writing"""
from _h import *

ID, TITLE = "3-3", "Writing: Describing Animals"
KIQ = ["How can writing fluency be enhanced?"]
OUT = [("a", "Write the names and parts of animals correctly and complete sentences about them"), ("b", "Write short descriptions of a favourite animal and explain why animals are valuable")]
GLOSS = [("Mixed media", "Art that combines writing, drawing, painting or collage."), ("Gallery wall", "A wall where learners display their work for others to view."), ("Human-wildlife conflict", "Harm caused when people and wild animals compete for space."), ("眼睛 yǎnjing", "Eyes."), ("Peer feedback", "Comments from classmates that help you improve."), ("Word puzzle", "A game where you fit words into a grid.")]

T = [
 tp("Animal Words and Parts of the Body",
    ("Complete the word puzzle with the animal names: 狗 (gǒu), 猫 (māo), 牛 (niú), 狮子 (shīzi), 大象 (dàxiàng). Then write the parts of an animal: 眼睛 (yǎnjing, eyes), 耳朵 (ěrduo, ears), 牙齿 (yáchǐ, teeth) and 尾巴 (wěiba, tail).", "Animal words", "眼睛 yǎnjing: eyes|耳朵 ěrduo: ears|牙齿 yáchǐ: teeth|尾巴 wěiba: tail"),
    ("Complete the sentences with the right word: 狗有长尾巴 (gǒu yǒu cháng wěiba, the dog has a long tail). 大象的耳朵很大 (dàxiàng de ěrduo hěn dà, the elephant's ears are big). Match each description with its picture.", "Complete sentences", "狗有长尾巴 gǒu yǒu cháng wěiba|大象的耳朵很大|兔子的耳朵很长|match with pictures"),
    ("Part", [("眼睛 yǎnjing", "Eyes"), ("耳朵 ěrduo", "Ears"), ("牙齿 yáchǐ", "Teeth"), ("尾巴 wěiba", "Tail")]),
    ("Fill the gaps", "Complete sentences about animals.", "Read the sentence.|Choose the missing word.|Write it neatly.|Check the pinyin."),
    ("How can writing fluency be enhanced?", "Practise <b>common words</b> until you know them.|Complete <b>sentences</b> first.|Match writing to a <b>picture</b>."),
    ("Write the Chinese for tail, with pinyin. (1 mark)", "尾巴 (wěiba)."),
    (("牙齿 (yáchǐ) means:", "teeth", "ears|eyes|tail"), ("The elephant's ears are big, in Chinese:", "大象的耳朵很大", "大象的尾巴很小|大象很小|大象有眼睛"), ("Writing every word fully helps others read it.", True))),
 tp("Describing a Favourite Animal and Why Animals Matter",
    ("Write about your favourite animal: 我小狗的眼睛很大，牙齿很白。 (Wǒ xiǎo gǒu de yǎnjing hěn dà, yáchǐ hěn bái. My puppy's eyes are big and its teeth are white.) Describe the colour too: 白 (bái, white), 黑 (hēi, black).", "My favourite animal", "name the animal|its size and colour|its body parts|its character"),
    ("Draw your animal and write the description beside it to make a mixed media display. Put it on a gallery wall and give each other feedback. Discuss why animals matter: they give food and work and are part of nature, so we protect them (保护, bǎohù).", "Display and discuss", "draw the animal|write the description|show on the gallery wall|give peer feedback"),
    ("Colour or word", [("白 bái", "White"), ("黑 hēi", "Black"), ("保护 bǎohù", "To protect"), ("画 huà", "To draw")]),
    ("Gallery wall", "Make a display on your favourite animal.", "Draw your animal.|Write three sentences.|Place it on the wall.|Read and comment on others."),
    ("How can writing fluency be enhanced?", "Write <b>often</b> on topics you like.|Combine <b>drawing</b> and writing.|Use <b>feedback</b> to improve."),
    ("Say one way that animals are valuable in the community. (1 mark)", "They give food, milk or work, or attract tourists."),
    (("保护 (bǎohù) means:", "protect", "chase|sell|draw"), ("A gallery wall is used to:", "show work and get feedback", "hide notes|make noise|store food"), ("Humans and wild animals should live peacefully together.", True))),
]
GAME = [("Art that mixes writing and drawing", "mixed media"), ("Chinese 眼睛 (yǎnjing) in English", "eyes"), ("Chinese 保护 (bǎohù) in English", "protect"), ("Comments from classmates to help improve", "feedback")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
