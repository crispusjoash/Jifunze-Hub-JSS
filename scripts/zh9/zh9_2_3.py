"""Mandarin Grade 9: Theme 2 Family, Writing"""
from _h import *

ID, TITLE = "2-3", "Writing: Rules for Chinese Characters"
KIQ = ["Why is it important to follow the rules of writing Chinese characters?"]
OUT = [("a", "State the rules for writing Chinese characters and see why they matter"), ("b", "Apply the rules when describing paternal and maternal relatives in simple texts")]
GLOSS = [("Stroke order", "The fixed order in which the strokes of a character are written."), ("Paternal", "On the father's side of the family."), ("Maternal", "On the mother's side of the family."), ("Orthography", "The accepted rules for writing a language."), ("Cyber security", "Staying safe and protecting information online."), ("Crossword", "A word puzzle where answers fit in a grid.")]

T = [
 tp("Stroke Order Rules",
    ("Chinese characters follow set rules. Write from top to bottom and from left to right: 三 (sān, three) goes top line first, and 川 (chuān, river) goes left stroke first. Write horizontal before vertical in 十 (shí, ten).", "First rules", "top to bottom: 三 sān|left to right: 川 chuān|horizontal first: 十 shí|follow the same order always"),
    ("More rules: in 人 (rén, person) write the left-falling stroke before the right-falling one. Write the outside before the inside in 月 (yuè, moon), the middle before the sides in 小 (xiǎo, small), and close the box last in 国 (guó, country).", "More rules", "人 rén: left-falling first|月 yuè: outside before inside|小 xiǎo: middle before sides|国 guó: close the box last"),
    ("Rule", [("三 sān", "Top to bottom"), ("十 shí", "Horizontal before vertical"), ("小 xiǎo", "Middle before the sides"), ("国 guó", "Close the box last")]),
    ("Watch and write", "Practise writing characters with the rules.", "Watch the video.|Write 三 and 十.|Write 人 and 小.|Check each stroke order."),
    ("Why is it important to follow the rules of writing Chinese characters?", "The <b>order</b> keeps writing neat.|Everyone writes the same <b>shape</b>.|Text is <b>easy to read</b>."),
    ("State one rule of writing Chinese characters. (1 mark)", "Write from top to bottom and left to right."),
    (("In 十 (shí) you write first the:", "horizontal stroke", "vertical stroke|dot|circle"), ("In 国 (guó) you close the box:", "last", "first|in the middle|never"), ("Following the stroke order makes writing consistent.", True))),
 tp("Paternal and Maternal Relatives",
    ("Sort the relatives. Father's side (paternal): 爷爷 (yéye), 奶奶 (nǎinai), 叔叔 (shūshu, uncle), 姑姑 (gūgu, aunt) and 堂 cousins (táng). Mother's side (maternal): 外公 (wàigōng), 外婆 (wàipó), 舅舅 (jiùjiu, uncle) and 阿姨 (āyí, aunt).", "Two sides", "father's side: 爷爷 奶奶 叔叔 姑姑|mother's side: 外公 外婆 舅舅 阿姨|堂 táng: cousins on father's side|表 biǎo: other cousins"),
    ("Write about your family with names, ages, professions and workplaces: 我舅舅是医生，在医院工作 (wǒ jiùjiu shì yīshēng, zài yīyuàn gōngzuò, my uncle is a doctor and works at the hospital). Put it in a slide show and keep personal details safe online.", "Describe in writing", "name and age|profession|workplace|share online safely"),
    ("Relative", [("外婆 wàipó", "Mother's mother"), ("舅舅 jiùjiu", "Mother's brother"), ("姑姑 gūgu", "Father's sister"), ("爷爷 yéye", "Father's father")]),
    ("Family page", "Write about your family.", "Sort paternal and maternal.|Write each person.|Add job and place.|Make a slide to share."),
    ("Why is it important to follow the rules of writing Chinese characters?", "Correct writing makes your <b>family text</b> clear.|Sort relatives by <b>side</b>.|Share online <b>safely</b>."),
    ("Which side of the family is 外婆 (wàipó) on? (1 mark)", "Mother's side (maternal)."),
    (("外公 (wàigōng) is your:", "mother's father", "father's father|older brother|teacher"), ("Cyber security means:", "staying safe online", "writing fast|drawing maps|cooking"), ("Do not share private details when you present online.", True))),
]
GAME = [("The accepted rules for writing a language", "orthography"), ("The fixed order of strokes in a character", "stroke order"), ("On the mother's side of the family", "maternal"), ("On the father's side of the family", "paternal")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
