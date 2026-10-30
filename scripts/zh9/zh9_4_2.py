"""Mandarin Grade 9: Theme 4 Time, Reading"""
from _h import *

ID, TITLE = "4-2", "Reading: Daily Routines"
KIQ = ["How can you improve your reading comprehension skills?"]
OUT = [("a", "Explain the meaning of key words and phrases about daily routines"), ("b", "Answer questions about a text and suggest ways to improve reading")]
GLOSS = [("Word map", "A diagram that links a topic with related words."), ("Dictionary", "A book or app that gives the meaning and pinyin of words."), ("Comprehension", "Understanding what you read."), ("每天 měitiān", "Every day."), ("Routine", "Things you do regularly, in the same order."), ("Peer role model", "A classmate whose good habits others copy.")]

T = [
 tp("Words for Daily Routines",
    ("Make a word map for the day at home: 起床 (qǐchuáng, get up), 洗衣服 (xǐ yīfu, wash clothes), 打扫 (dǎsǎo, clean), 做饭 (zuòfàn, cook), 吃早饭 (chī zǎofàn, eat breakfast), 吃午饭 (chī wǔfàn), 吃晚饭 (chī wǎnfàn) and 洗澡 (xǐzǎo).", "A word map", "起床 qǐchuáng|吃早饭 chī zǎofàn|吃午饭 chī wǔfàn|吃晚饭 chī wǎnfàn"),
    ("Circle the routine words in a crossword. If a word is new, look it up in a dictionary and find its pinyin and meaning. Take turns to say the meaning of each word you find, for example 打水 (dǎ shuǐ) is to fetch water.", "Find and look up", "circle words in the puzzle|look up new words|read the pinyin|say the meaning"),
    ("Word", [("打扫 dǎsǎo", "Clean up"), ("打水 dǎ shuǐ", "Fetch water"), ("做作业 zuò zuòyè", "Do homework"), ("洗澡 xǐzǎo", "Take a bath")]),
    ("Crossword hunt", "Find routine words in a puzzle.", "Look at the puzzle.|Circle a routine word.|Look it up.|Say it to your partner."),
    ("How can you improve your reading comprehension skills?", "Build a <b>word map</b>.|Use a <b>dictionary</b> for new words.|Say the <b>meaning</b> aloud."),
    ("What does 吃午饭 (chī wǔfàn) mean? (1 mark)", "Eat lunch."),
    (("A dictionary helps you to find:", "meanings and pinyin", "only pictures|a friend|the weather"), ("打扫 (dǎsǎo) means:", "clean up", "cook|sleep|play"), ("A word map shows words linked to one topic.", True))),
 tp("Questions About Routines and Reading Strategies",
    ("Ask and answer about routines. 你每天洗衣服吗? (nǐ měitiān xǐ yīfu ma, do you wash clothes every day?) 我每个星期日洗衣服。 (Wǒ měi gè xīngqīrì xǐ yīfu, I wash clothes every Sunday.) Match question halves to answers.", "Ask and answer", "你每天…吗? nǐ měitiān … ma|每个星期日 měi gè xīngqīrì|我不每天…|match questions and answers"),
    ("Talk about reading problems and how to solve them: use pinyin to say new words, reread a sentence, guess from the context, and ask a friend. Give each other friendly tips on how to improve comprehension.", "Improve your reading", "say new words with pinyin|reread the sentence|guess from context|share tips"),
    ("Question and answer", [("你每天做饭吗? nǐ měitiān zuòfàn ma", "Do you cook every day?"), ("我每个星期日洗衣服。", "I wash clothes every Sunday."), ("你几点起床? nǐ jǐ diǎn qǐchuáng", "What time do you get up?"), ("我六点起床。", "I get up at six.")]),
    ("Pair talk", "Ask about weekly plans.", "Ask 你每天…吗?|Answer with a day.|Match the pairs.|Share tips for reading."),
    ("How can you improve your reading comprehension skills?", "Ask and answer <b>questions</b> about a text.|<b>Reread</b> and guess from context.|Give <b>tips</b> to your peers."),
    ("How do you say \"Do you cook every day?\" (1 mark)", "你每天做饭吗? (nǐ měitiān zuòfàn ma)"),
    (("每天 (měitiān) means:", "every day", "yesterday|tomorrow|never"), ("The question word 吗 (ma) at the end makes a:", "yes-or-no question", "greeting|command|number"), ("Rereading can help you understand a text.", True))),
]
GAME = [("A diagram that links a topic with related words", "word map"), ("Understanding what you read", "comprehension"), ("Chinese 每天 (měitiān) in English", "every day"), ("Things you do regularly in the same order", "routine")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
