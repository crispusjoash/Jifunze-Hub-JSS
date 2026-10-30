"""Mandarin Grade 9: Theme 3 My Surroundings, Reading"""
from _h import *

ID, TITLE = "3-2", "Reading: Animals in Texts"
KIQ = ["What strategies can you use to actively read texts?"]
OUT = [("a", "Pick out and group the animal words in a reading text"), ("b", "Paraphrase the key points of a short text about animals")]
GLOSS = [("Active reading", "Reading with a purpose: underlining, asking questions and noting key words."), ("Paraphrase", "Say the same idea in different words."), ("Key word", "A word that carries the main meaning."), ("Talking wall", "A classroom wall where learners display posters and ideas."), ("爱护 àihù", "To care for and protect."), ("Jumbled words", "Words in the wrong order that you rearrange into a sentence.")]

T = [
 tp("Finding Animal Words in a Text",
    ("Read the text and underline the animal names. 我家有一只猫和一只狗。奶奶有牛、羊和鸡。草原上有狮子、大象和犀牛。 (Wǒ jiā yǒu yì zhī māo hé yì zhī gǒu. Nǎinai yǒu niú, yáng hé jī. Cǎoyuán shàng yǒu shīzi, dàxiàng hé xīniú.)", "Underline the animals", "猫 māo, 狗 gǒu: pets|牛 niú, 羊 yáng, 鸡 jī: farm|狮子, 大象, 犀牛: wild|只 zhī counts animals"),
    ("Now group them. Pets are 宠物 (chǒngwù), farm animals are 家畜 (jiāchù) and wild animals are 野生的 (yěshēng de). Read each group aloud with a partner and add the leopard 花豹 (huābào) and the buffalo 水牛 (shuǐniú) to the wild group.", "Group the animals", "宠物 chǒngwù: pets|家畜 jiāchù: farm animals|野生的 yěshēng de: wild|花豹 huābào, 水牛 shuǐniú"),
    ("Group", [("猫 māo", "Pet"), ("鸡 jī", "Farm animal"), ("花豹 huābào", "Wild animal"), ("狗 gǒu", "Pet or guard animal")]),
    ("Underline and sort", "Read, underline and categorise.", "Read the short text.|Underline each animal.|Put it in a group.|Read your groups aloud."),
    ("What strategies can you use to actively read texts?", "<b>Underline</b> the key words.|<b>Group</b> words into categories.|Read your findings <b>aloud</b>."),
    ("What does 只 (zhī) do in 一只猫 (yì zhī māo)? (1 mark)", "It is the measure word for animals, meaning one cat."),
    (("花豹 (huābào) is a:", "leopard", "pet cat|farm cow|fish"), ("牛 (niú) belongs to the group:", "家畜 (jiāchù)", "宠物 (chǒngwù)|野生动物 (yěshēng dòngwù)|食物 (shíwù)"), ("Underlining key words is a reading strategy.", True))),
 tp("Paraphrasing Descriptions and Caring for Animals",
    ("Read: 大象很大，也很温柔。小狗很小，也很调皮。 (Dàxiàng hěn dà, yě hěn wēnróu. Xiǎo gǒu hěn xiǎo, yě hěn tiáopí.) Paraphrase using other words: 胖 (pàng, fat), 瘦 (shòu, thin), 快 (kuài, fast), 慢 (màn, slow).", "Rephrase with adjectives", "大 dà and 小 xiǎo: size|胖 pàng and 瘦 shòu|快 kuài and 慢 màn|调皮 tiáopí: naughty"),
    ("Rearrange jumbled words into a sentence: 很 / 兔子 / 可爱 → 兔子很可爱 (tùzi hěn kě'ài). Then make a talking wall on 爱护动物 (àihù dòngwù, caring for animals): feed them, give them water and keep them safe.", "Sentences and care", "很 / 兔子 / 可爱|兔子很可爱|爱护动物 àihù dòngwù|a talking wall"),
    ("Pair of opposites", [("大 dà", "Big"), ("瘦 shòu", "Thin"), ("快 kuài", "Fast"), ("调皮 tiáopí", "Naughty or playful")]),
    ("Word order", "Rebuild a sentence from jumbled words.", "Read the jumbled words.|Find the subject first.|Add 很 and the adjective.|Read the sentence aloud."),
    ("What strategies can you use to actively read texts?", "<b>Rephrase</b> with different adjectives.|Rebuild <b>jumbled</b> sentences.|Share ideas on a <b>talking wall</b>."),
    ("What is the opposite of 快 (kuài)? (1 mark)", "慢 (màn, slow)."),
    (("瘦 (shòu) means:", "thin", "fat|tall|loud"), ("The correct order is:", "兔子很可爱", "可爱很兔子|很兔子可爱|兔子可爱很"), ("爱护动物 (àihù dòngwù) means to care for animals.", True))),
]
GAME = [("Reading with a purpose, underlining key words", "active reading"), ("Say the same idea in other words", "paraphrase"), ("Chinese 瘦 (shòu) in English", "thin"), ("A classroom wall for posters and ideas", "talking wall")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
