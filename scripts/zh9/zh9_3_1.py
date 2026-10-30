"""Mandarin Grade 9: Theme 3 My Surroundings, Speaking"""
from _h import *

ID, TITLE = "3-1", "Speaking: Animals and Descriptions"
KIQ = ["How can you make clear descriptions in oral communication?"]
OUT = [("a", "Tell the sounds and names of pets, farm animals and wild animals apart"), ("b", "Make simple descriptions of an animal's size and character")]
GLOSS = [("宠物 chǒngwù", "Pet, an animal kept at home for company."), ("家畜 jiāchù", "Farm animal, kept for milk, meat, work or eggs."), ("野生动物 yěshēng dòngwù", "Wild animal that lives free in nature."), ("Adjective", "A word that describes a noun, such as big or friendly."), ("Animal welfare", "Caring for animals so they are healthy and safe."), ("Phonological awareness", "Hearing and telling the sounds in spoken words apart.")]

T = [
 tp("Pets, Farm Animals and Wild Animals",
    ("Listen and repeat the pets 宠物 (chǒngwù): 狗 (gǒu, dog), 猫 (māo, cat) and 兔子 (tùzi, rabbit). Farm animals are 家畜 (jiāchù): 牛 (niú, cow), 羊 (yáng, sheep or goat), 猪 (zhū, pig), 鸡 (jī, chicken), 骆驼 (luòtuo, camel).", "Pets and farm animals", "宠物: 狗 gǒu, 猫 māo, 兔子 tùzi|家畜: 牛 niú, 羊 yáng|猪 zhū, 鸡 jī|骆驼 luòtuo, 驴子 lǘzi"),
    ("Wild animals are 野生动物 (yěshēng dòngwù): 狮子 (shīzi, lion), 斑马 (bānmǎ, zebra), 大象 (dàxiàng, elephant), 长颈鹿 (chángjǐnglù, giraffe), 犀牛 (xīniú, rhino), 河马 (hémǎ, hippo) and 豹子 (bàozi, leopard). Many live in Kenya.", "Wild animals", "狮子 shīzi: lion|大象 dàxiàng: elephant|长颈鹿 chángjǐnglù: giraffe|河马 hémǎ: hippo"),
    ("Animal", [("狗 gǒu", "Dog"), ("斑马 bānmǎ", "Zebra"), ("长颈鹿 chángjǐnglù", "Giraffe"), ("鸡 jī", "Chicken")]),
    ("Animal sort", "Sort the animals by group.", "Hear an animal name.|Say it back.|Decide pet, farm or wild.|Say the group name."),
    ("How can you make clear descriptions in oral communication?", "Say each animal's <b>name</b> clearly.|Group them as <b>pets</b>, farm or wild.|Use the right <b>tone</b> on every word."),
    ("Which group is 狮子 (shīzi) in? (1 mark)", "Wild animals (野生动物, yěshēng dòngwù)."),
    (("兔子 (tùzi) is a:", "rabbit", "lion|cow|camel"), ("Which one is a farm animal?", "牛 (niú)", "大象 (dàxiàng)|河马 (hémǎ)|斑马 (bānmǎ)"), ("猫 (māo) is a pet.", True))),
 tp("Size and Character of Animals",
    ("Describe size with 大 (dà, big), 小 (xiǎo, small), 高 (gāo, tall), 胖 (pàng, fat) and 快 (kuài, fast). Ask 水牛大不大? (shuǐniú dà bú dà, is the buffalo big?) and answer 水牛很大 (shuǐniú hěn dà, the buffalo is very big). Note 不 becomes bú before a fourth tone.", "Size words", "大 dà: big|小 xiǎo: small|高 gāo: tall|快 kuài: fast"),
    ("Describe character: 可爱 (kě'ài, adorable), 友好 (yǒuhǎo, friendly), 温柔 (wēnróu, gentle), 忠诚 (zhōngchéng, loyal), 顽皮 (wánpí, playful) and 凶猛 (xiōngměng, ferocious). Say 狗很忠诚 (gǒu hěn zhōngchéng, dogs are loyal).", "Character words", "可爱 kě'ài: adorable|友好 yǒuhǎo: friendly|忠诚 zhōngchéng: loyal|凶猛 xiōngměng: ferocious"),
    ("Description", [("大象很大 dàxiàng hěn dà", "The elephant is very big"), ("狗很忠诚 gǒu hěn zhōngchéng", "The dog is loyal"), ("兔子很可爱 tùzi hěn kě'ài", "The rabbit is adorable"), ("狮子很凶猛 shīzi hěn xiōngměng", "The lion is ferocious")]),
    ("Describe it", "Describe an animal to a partner.", "Choose an animal.|Say its name.|Say its size.|Say its character."),
    ("How can you make clear descriptions in oral communication?", "Use <b>很</b> before the word.|Give <b>size</b> and <b>character</b>.|Keep the <b>tones</b> clear."),
    ("Say \"The dog is loyal\" in Mandarin. (1 mark)", "狗很忠诚 (gǒu hěn zhōngchéng)."),
    (("温柔 (wēnróu) means:", "gentle", "fast|tall|ferocious"), ("In 水牛大不大?, the answer to say \"very big\" is:", "水牛很大", "水牛很小|水牛不吃|水牛在哪儿"), ("Animals deserve care and kind treatment.", True))),
]
GAME = [("A pet that barks, in English (狗 gǒu)", "dog"), ("Chinese 大象 (dàxiàng) in English", "elephant"), ("An animal kept at home for company", "pet"), ("A word that describes a noun", "adjective")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
