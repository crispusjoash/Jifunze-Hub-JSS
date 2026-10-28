"""IRE Grade 9: 1.2 Surah Al-Hujurat (Q 49)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "1-2", "Selected Chapter: Surah Al-Hujurat (Q 49)"
KIQ = ["How can Muslims learn from Surah Al-Hujurat?", "How does the surah guide good relations among people?"]
OUT = [("a", "Read Surah Al-Hujurat correctly for spiritual nourishment"), ("b", "Explain the meaning of the verses of Surah Al-Hujurat"), ("c", "Deduce lessons from Surah Al-Hujurat")]
GLOSS = [("Surah Al-Hujurat", "The 49th chapter of the Qur'an, meaning The Rooms, with 18 verses on good manners."), ("Taqwa", "God-consciousness; fear and love of Allah that leads to right action."), ("Ghibah", "Backbiting: speaking about someone behind their back in a way they would dislike."), ("Fasiq", "A wrongdoer who openly breaks Allah's law."), ("Brotherhood", "The bond of faith between believers."),
         ("Tajwid", "The rules of correct recitation of the Qur'an."), ("Suspicion", "Thinking badly of others without proof."), ("Islah", "Reconciliation between people in dispute.")]

T = [
 dict(name="Reading Surah Al-Hujurat",
  beats=[("Surah Al-Hujurat is the 49th chapter of the Qur'an. It was revealed in Madinah and has 18 verses. It is named after the private rooms (hujurat) of the wives of Prophet Muhammad (S.A.W.), mentioned in verse 4. The surah teaches good manners towards Allah, His Messenger and other people.", "About the surah"	, ["49th chapter, 18 verses", "revealed in Madinah", "named after the rooms (hujurat)", "good manners"]),
         ("Read the surah with tajwid, the rules of correct recitation, at a steady pace and with understanding. Seek a teacher to correct your pronunciation, begin with the words A'udhu billahi minash-shaytanir-rajim and Bismillah, and recite regularly. Reciting the Qur'an is an act of worship and nourishes the soul.", "How to recite"	, ["use tajwid", "steady pace", "begin with A'udhu and Bismillah", "recite regularly"])],
  prac=[("order", "Put the steps of reciting in order", ["Make wudu", "Say A'udhu billahi minash-shaytanir-rajim", "Say Bismillah", "Recite with tajwid", "Reflect on the meaning"]),
        ("act", "Practise reciting", "Practise reciting the first verses of Surah Al-Hujurat.", ["Listen to a reciter.", "Recite verse by verse.", "Correct each other.", "Recite to the class."])],
  rev=("ul", "How can Muslims learn from Surah Al-Hujurat?", ["It is the <b>49th chapter</b> with 18 verses, revealed in Madinah.", "Read it with <b>tajwid</b> and understanding.", "It teaches good <b>manners</b>."], True),
  ex=("How many verses does Surah Al-Hujurat have? (1 mark)", "Eighteen."),
  quiz=[("m", "Surah Al-Hujurat is chapter number:", "49", ["1", "12", "114"]), ("m", "Tajwid is the rules of:", "correct recitation", ["prayer times", "fasting", "zakat"]), ("t", "Reciting the Qur'an is an act of worship.", True)]),
 dict(name="Meaning of the Verses",
  beats=[("Verses 1-5 teach respect for Allah and His Messenger. Believers should not put themselves before Allah and His Messenger (49:1), should not raise their voices above the Prophet's voice (49:2), and should show respect when speaking to him. Verse 6 says that when a wrongdoer brings news, we should verify it, lest we harm others in ignorance.", "Respect and verifying news"	, ["do not put yourself before Allah", "do not raise your voice", "verify news (49:6)", "avoid harming others in ignorance"]),
         ("Verses 9-10 teach reconciliation: if two groups of believers fight, make peace between them; the believers are but brothers, so make peace. Verses 11-12 forbid mockery, insulting nicknames, suspicion, spying and backbiting; backbiting is compared to eating the flesh of a dead brother. Verse 13 says that people are made into nations and tribes to know each other, and the noblest in Allah's sight is the most righteous (taqwa).", "Peace, manners and equality"	, ["make peace (49:9-10)", "no mockery or backbiting (49:11-12)", "nations and tribes to know each other", "the noblest is the most righteous (49:13)"])],
  prac=[("match", "Match the verse to the teaching", [("49:6", "Verify news"), ("49:10", "Believers are brothers; make peace"), ("49:12", "Avoid suspicion and backbiting"), ("49:13", "The noblest is the most righteous")]),
        ("act", "Make a presentation", "Discuss the meaning of a verse in pairs and present it.", ["Choose a verse.", "Read its meaning.", "Give an example.", "Present to the class."])],
  rev=("tb", "What are the main teachings of Surah Al-Hujurat?", ["Verse", "Teaching"], [["49:6", "Verify news before acting"], ["49:9-10", "Make peace; believers are brothers"], ["49:11-12", "Avoid mockery, suspicion and backbiting"], ["49:13", "The noblest is the one with most taqwa"]], True),
  ex=("What does 49:6 tell believers to do with news from a wrongdoer? (1 mark)", "Verify it."),
  quiz=[("m", "Backbiting is compared to:", "eating the flesh of a dead brother", ["telling the truth", "giving charity", "fasting"]), ("m", "The noblest in Allah's sight is the most:", "righteous", ["wealthy", "famous", "tall"]), ("t", "Believers are brothers.", True)]),
 dict(name="Lessons from the Surah",
  beats=[("Lessons: respect Allah, His Messenger and elders; check the truth of news before sharing it, especially on social media; make peace in disputes; avoid insulting, mocking, giving bad nicknames, suspicion and backbiting; treat all people as equal, regardless of tribe, race or wealth; and aim for taqwa.", "Lessons"	, ["respect Allah and the Prophet", "verify before sharing news", "make peace in disputes", "avoid backbiting; treat all as equal"]),
         ("Verses 14-15 teach that faith is more than words: the true believers are those who believe in Allah and His Messenger without doubt and strive with their wealth and lives in Allah's way. Apply the surah: be kind to classmates, never spread rumours, be a peacemaker, welcome people of all backgrounds and show sincere faith by good deeds.", "Applying it"	, ["faith is more than words", "believe without doubt", "never spread rumours", "be a peacemaker"])],
  prac=[("sort", "Does it follow the lessons of Surah Al-Hujurat?", [("y", "Follows"), ("n", "Does not")], [("Checking news before sharing", "y"), ("Spreading rumours online", "n"), ("Making peace between friends", "y"), ("Mocking a classmate's name", "n"), ("Treating all people equally", "y")]),
        ("act", "Role play", "Role-play a dispute and solve it by islah.", ["Choose a dispute.", "Show mockery or rumour.", "Show the peacemaker.", "Discuss the verses involved."])],
  rev=("ul", "How does the surah guide good relations among people?", ["<b>Verify</b> news; make <b>peace</b>.", "Avoid <b>mockery</b>, suspicion and <b>backbiting</b>.", "All people are equal; the best are the <b>righteous</b>."], True),
  ex=("Give two lessons from Surah Al-Hujurat. (2 marks)", "Verify news and avoid backbiting."),
  quiz=[("m", "A lesson of the surah is to:", "make peace", ["spread rumours", "mock others", "boast"]), ("m", "Islah means:", "reconciliation", ["revenge", "trade", "travel"]), ("t", "Faith needs good deeds.", True)]),
]
GAME = [("God-consciousness", "taqwa"), ("Speaking behind someone's back", "backbiting"), ("Rules of correct recitation", "tajwid"), ("The 49th chapter of the Qur'an", "al-hujurat")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
