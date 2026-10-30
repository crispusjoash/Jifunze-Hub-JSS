"""Mandarin Grade 9: Theme 9 Getting Around, Writing"""
from _h import *

ID, TITLE = "9-3", "Writing: Giving Directions"
KIQ = ["How can writing fluency be enhanced?"]
OUT = [("a", "Write direction words and phrases and mark cardinal points on a map"), ("b", "Write a coherent passage on how to go from home to school, with safety in mind")]
GLOSS = [("Word card", "A card with a word or phrase used to practise vocabulary."), ("Map", "A drawing that shows places and the ways between them."), ("Coherent", "With ideas in a clear and sensible order."), ("过马路 guò mǎlù", "To cross the road."), ("坐出租车 zuò chūzūchē", "To take a taxi."), ("注意安全 zhùyì ānquán", "Take care and stay safe.")]

T = [
 tp("Direction Phrases and Maps",
    ("Fill the gaps on word cards with direction phrases: 一直往前走 (yìzhí wǎng qián zǒu, go straight ahead), 坐出租车 (zuò chūzūchē, take a taxi), 往右拐 (wǎng yòu guǎi, turn right) and 过马路 (guò mǎlù, cross the road).", "Direction phrases", "一直往前走 yìzhí wǎng qián zǒu|坐出租车 zuò chūzūchē|往右拐 wǎng yòu guǎi|过马路 guò mǎlù"),
    ("Mark the cardinal points on a map: 东 (dōng) on the right, 西 (xī) on the left, 北 (běi) at the top and 南 (nán) at the bottom. Then listen to a recording and mark where each place is, and write how to reach it from your school.", "Use a map", "北 běi at the top|南 nán at the bottom|东 dōng on the right|西 xī on the left"),
    ("Phrase", [("过马路 guò mǎlù", "Cross the road"), ("往右拐 wǎng yòu guǎi", "Turn right"), ("坐出租车 zuò chūzūchē", "Take a taxi"), ("一直走 yìzhí zǒu", "Go straight")]),
    ("Map practice", "Mark a map and write a phrase.", "Draw the four points.|Mark the places.|Write one direction.|Check with a partner."),
    ("How can writing fluency be enhanced?", "Learn the <b>phrases</b> well.|Practise with <b>maps</b>.|Write <b>often</b> with a partner."),
    ("Write \"cross the road\" in Chinese, with pinyin. (1 mark)", "过马路 (guò mǎlù)."),
    (("On a standard map, 北 (běi) is usually at the:", "top", "bottom|left|right"), ("坐出租车 (zuò chūzūchē) means:", "take a taxi", "walk home|cross the road|turn left"), ("A map helps you describe where places are.", True))),
 tp("Writing How to Go to School",
    ("Write a passage: 我家在学校的东边。我先往前走，然后往右拐，过马路，最后就到学校了。 (Wǒ jiā zài xuéxiào de dōngbian. Wǒ xiān wǎng qián zǒu, ránhòu wǎng yòu guǎi, guò mǎlù, zuìhòu jiù dào xuéxiào le.) Link the steps with 先, 然后 and 最后.", "A route passage", "start: 我家在…|先 xiān: first step|然后 ránhòu: next steps|最后 zuìhòu: arrival"),
    ("Write your own route from home to school with a partner. Order the steps so a stranger could follow them. Then discuss safety: look both ways, cross at a safe place, tell someone where you go and remember 注意安全 (zhùyì ānquán, take care).", "Plan and stay safe", "put the steps in order|name landmarks|note safety rules|注意安全 zhùyì ānquán"),
    ("Linking word", [("先 xiān", "First"), ("然后 ránhòu", "Then"), ("最后 zuìhòu", "Finally"), ("注意安全 zhùyì ānquán", "Take care")]),
    ("My way to school", "Write the route from home to school.", "Say where you live.|Write the first step.|Write the next steps.|End with arriving."),
    ("How can writing fluency be enhanced?", "Link steps with <b>先, 然后, 最后</b>.|Keep the steps in <b>order</b>.|Add a <b>safety</b> reminder."),
    ("What does 最后就到学校了 (zuìhòu jiù dào xuéxiào le) mean? (1 mark)", "Finally, I arrive at school."),
    (("最后 (zuìhòu) means:", "finally", "first|then|always"), ("Before crossing a road you should:", "look both ways", "run fast|close your eyes|play"), ("A clear route has steps in the right order.", True))),
]
GAME = [("A drawing that shows places and the ways between them", "map"), ("With ideas in a clear sensible order", "coherent"), ("Chinese 最后 (zuìhòu) in English", "finally"), ("Chinese 过马路 (guò mǎlù) in English", "cross the road")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
