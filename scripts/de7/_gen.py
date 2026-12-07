"""Builds the Grade 7 German modules (Listening and Speaking, Reading, Writing) from the theme data in _themes.py."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
from _themes import THEMES

SKILL = {
 'ls': ('Listening and Speaking', 3, [("Active listening", "Listening carefully so that you understand and can answer."), ("Dialogue", "A conversation between two or more people."), ("Intonation", "The rise and fall of the voice when we speak."), ("Role play", "Acting out a real-life situation with a partner.")]),
 'rd': ('Reading', 2, [("Skimming", "Reading quickly to get the main idea of a text."), ("Scanning", "Looking through a text to find one piece of information."), ("Fluency", "Reading smoothly, with clear pronunciation and without stopping."), ("Extensive reading", "Reading longer or several texts for information and enjoyment.")]),
 'wr': ('Writing', 1, [("Orthography", "The correct spelling of words, including capital letters."), ("Coherence", "Linking ideas so that a text flows and makes sense."), ("Cloze test", "A text with gaps that you fill in."), ("Steckbrief", "A short profile or fact sheet about a person.")]),
}
KIQ = {
 'ls': ["Why is it important to take turns when we talk?", "What can you do to show that you are listening actively?", "How can learning phrases help you speak German?"],
 'rd': ["What helps you to understand a reading text?", "How can you improve your reading fluency?", "Why is it important to know the meaning of the words you read?"],
 'wr': ["Why is writing important in communication?", "How do we make sure our writing flows and is coherent?", "Which is the hardest part of writing in a foreign language?"],
}
RULES = [("ei", "eye", "heiß, Zeit"), ("ie", "ee", "Bier, sieben"), ("w", "v", "Wasser, wir"), ("z", "ts", "Zeit, zehn"), ("sch", "sh", "Schule, Tasche"), ("v", "f", "Vater, viel"), ("ß", "ss", "heißen, Straße"), ("ü", "a rounded ee (lips round)", "Tschüss, Hütte"), ("eu", "oy", "heute, neun")]
LINKS = [[("und", "and"), ("aber", "but"), ("dann", "then"), ("oder", "or")], [("auch", "also"), ("zuerst", "first"), ("danach", "afterwards"), ("am Ende", "in the end")], [("denn", "because"), ("deshalb", "so, therefore"), ("zum Beispiel", "for example"), ("jedoch", "however")]]
TFACT = [("In German every noun starts with a capital letter.", True), ("In German only names of people start with a capital letter.", False), ("The letter ß is never used at the start of a word.", True), ("A German sentence always starts with a small letter.", False), ("Ä, Ö and Ü are special German letters called umlauts.", True), ("German nouns are written without capital letters in the middle of a sentence.", False), ("A sentence ends with a full stop, a question mark or an exclamation mark.", True), ("The letter ß is pronounced like the English letter b.", False), ("Writing a short plan before a text can help you to organise your ideas.", True)]
OTHERW = ["gehen", "schnell", "heute", "und", "aber", "schön"]


def _b(say, head, steps):
    assert len(say) <= 245, (len(say), say)
    for s in steps:
        assert len(s) <= 46, (len(s), s)
    return (say, head, list(steps))


def _opts(correct, pool, k=3, seed=0):
    out = []
    for x in pool:
        if x != correct and x not in out:
            out.append(x)
    assert len(out) >= k, (correct, pool)
    return [out[(seed + i) % len(out)] for i in range(k)]


def _tp(name, b1, b2, prac, rev, ex, quiz):
    return dict(name=name, beats=[b1, b2], prac=prac, rev=("ul", rev[0], rev[1], True), ex=ex, quiz=quiz)


def _article(de):
    return de.split(' ', 1)[0] in ('der', 'die', 'das')


def _specials(th):
    toks = []
    for de, _ in th['vocab'] + th['phr']:
        toks += [t.strip('.,?!') for t in de.split()]
    out = []
    for ch, dflt in (('ä', 'Mädchen'), ('ö', 'möchte'), ('ü', 'Tschüss'), ('ß', 'heiße')):
        w = next((t for t in toks if ch in t), dflt)
        out.append((ch, w))
    return out


def _gloss(th, sk):
    g = list(SKILL[sk][2])
    return g + [(de.split(' ', 1)[1] if _article(de) else de, en) for de, en in th['vocab'][:2]]


def module_for(sk, ti, sid, title, lessons=None):
    th = THEMES[ti]; v = th['vocab']; ph = th['phr']; tr = th['tr']; txt = th['txt']; q = th['q']
    skname = SKILL[sk][0]
    ven = [e for _, e in v]; pen = [e for _, e in ph]; pde = [d for d, _ in ph]
    if sk == 'ls':
        OUT = [("a", "Pick out the key words and phrases about %s in listening texts" % th['short'].lower()), ("b", "Use the words and sentence patterns in short dialogues with a partner"), ("c", "Show respect by listening carefully and taking turns")]
        t1 = _tp("Key Words and Phrases",
          _b("Learn the key words of this theme: %s (%s), %s (%s), %s (%s) and %s (%s). Say each word aloud, then listen to a partner and repeat what you hear." % (v[0][0], v[0][1], v[1][0], v[1][1], v[2][0], v[2][1], v[3][0], v[3][1]), "Key words (1)", ["%s = %s" % x for x in v[:4]]),
          _b("More words: %s (%s), %s (%s), %s (%s) and %s (%s). German nouns come with der, die or das, so learn the article together with the noun." % (v[4][0], v[4][1], v[5][0], v[5][1], v[6][0], v[6][1], v[7][0], v[7][1]), "Key words (2)", ["%s = %s" % x for x in v[4:]]),
          [("match", "Match the German word to its English meaning", [v[0], v[2], v[4], v[6]]), ("act", "Word echo", "Listen to your partner say a word, say it back and give the English meaning.", ["Take turns saying a word.", "Echo it with its article.", "Give the English meaning.", "Swap roles after five words."])],
          ("What are the key words of this theme?", ["<b>%s</b> = %s" % x for x in v[:4]]),
          ("Say in English: %s (1 mark)" % ph[0][0], ph[0][1]),
          [("m", "What does '%s' mean?" % v[1][0], v[1][1], _opts(v[1][1], ven, 3, 0)), ("m", "What does '%s' mean?" % v[5][0], v[5][1], _opts(v[5][1], ven, 3, 1)), ("t", ("'%s' means '%s'." % (v[3][0], v[3][1])) if ti % 2 == 0 else ("'%s' means '%s'." % (v[3][0], v[6][1])), ti % 2 == 0)])
        d = th['dlg']
        t2 = _tp("Speaking: A Short Dialogue",
          _b("Listen to this short dialogue and notice how the speakers take turns: %s %s Then repeat each line aloud." % (d[0], d[1]), "Listen first", sorted(pde, key=len)[:4]),
          _b(th['tip'][0], "Language tip", th['tip'][1]),
          [("order", "Put the dialogue in the right order", d), ("act", "Role play", "Act out the dialogue with a partner, then change the details.", ["Choose your roles.", "Read the dialogue aloud.", "Change names and places.", "Perform for the class."])],
          ("How do we use these phrases?", ["<b>%s</b>: %s" % (a, b) for a, b in ph[:4]]),
          ("Translate into English: %s (1 mark)" % ph[1][0], ph[1][1]),
          [("m", "What does '%s' mean?" % ph[2][0], ph[2][1], _opts(ph[2][1], pen, 3, 0)), ("m", "What does '%s' mean?" % ph[4][0], ph[4][1], _opts(ph[4][1], pen, 3, 1)), ("t", "We listen to our partner and take turns when we speak.", True)])
    elif sk == 'rd':
        OUT = [("a", "Find the main information in short German texts about %s" % th['short'].lower()), ("b", "Read the texts aloud with clear pronunciation and intonation"), ("c", "Value good pronunciation and fluency for understanding")]
        r1 = RULES[ti % 9]; r2 = RULES[(ti + 4) % 9]; r3 = RULES[(ti + 2) % 9]
        sounds = [x[1] for x in RULES]
        t1 = _tp("Pronunciation and Reading Aloud",
          _b("Read aloud with care. German letters can sound different from English ones: w sounds like v, z like ts, ie like ee, ei like eye and sch like sh. Try the sounds in these words from this theme.", "Sounds in this theme", ["%s: %s" % x for x in th['pron']]),
          _b("Now read the rest of the words: %s, %s, %s and %s. The stress usually falls on the first syllable. For ü and ö round your lips, and ß sounds like ss." % (v[4][0], v[5][0], v[6][0], v[7][0]), "Read these words", ["%s = %s" % x for x in v[4:]]),
          [("match", "Match the German word to its English meaning", [v[1], v[3], v[5], v[7]]), ("act", "Echo reading", "Read a word list aloud while your partner checks the sounds.", ["Read five words slowly.", "Partner repeats each word.", "Correct the sounds together.", "Swap and read again."])],
          ("How do we pronounce these German letters?", ["<b>%s</b> sounds like %s" % (r[0], r[1]) for r in (RULES[0], RULES[1], RULES[2], RULES[3])]),
          ("Say how the German letters w and z are pronounced. (2 marks)", "The letter w sounds like English v and z sounds like ts."),
          [("m", "How is '%s' pronounced in a word like %s?" % (r1[0], r1[2].split(',')[0]), r1[1], _opts(r1[1], sounds, 3, ti)), ("m", "How is '%s' pronounced in a word like %s?" % (r2[0], r2[2].split(',')[0]), r2[1], _opts(r2[1], sounds, 3, ti + 1)), ("t", "In German the letter %s sounds like %s." % (r3[0], r3[1]) if ti % 2 == 0 else "In German the letter %s sounds like %s." % (r3[0], RULES[(ti + 5) % 9][1]), ti % 2 == 0)])
        t2 = _tp("Reading a Short Text",
          _b("Read the text, first for the main idea, then for details: %s" % ' '.join(txt), "The German text", ["read once for the gist", "read again for details", "underline new words", "say the sentences aloud"]),
          _b("Now the meaning: %s Skim first to see what the text is about, then scan for facts such as names, times and places." % ' '.join(tr[:2]), "Meaning and strategy", ["skim: read quickly", "scan: hunt for one fact", "read aloud to a partner", "check new words in the glossary"]),
          [("match", "Match the German sentence to its English meaning", ph[:4]), ("act", "Read to a partner", "Read the text aloud to your partner, who answers a question about it.", ["Read the text twice.", "Partner asks one question.", "Find the answer in the text.", "Swap roles."])],
          ("What does the text say?", ["<b>%s</b>" % x for x in tr]),
          (q[0][0] + " (1 mark)", q[0][1]),
          [("m", q[0][0], q[0][1], q[0][2]), ("m", q[1][0], q[1][1], q[1][2]), ("t", th['qt'][0], th['qt'][1])])
    else:
        OUT = [("a", "Choose the right vocabulary and spelling for writing about %s" % th['short'].lower()), ("b", "Write short coherent texts using the sentence patterns learned"), ("c", "Value writing as a way of communicating")]
        sp = _specials(th)
        noun = next(de.split(' ', 1)[1] for de, _ in v if _article(de))
        tags = ["%s: %s" % (de, 'noun, capital' if _article(de) else 'small letter') for de, _ in v[:4]]
        nf = th['pron'][0][0]
        sch, sw = sp[ti % 4]
        ch_opts = [c for c in 'äöüß' if c != sch]
        t1 = _tp("Spelling and Capital Letters",
          _b("In German every noun starts with a capital letter, even in the middle of a sentence: der Vater, die Schule. Verbs and adjectives start with a small letter unless they begin the sentence.", "Capital letters", tags),
          _b("German has special letters: ä, ö, ü and ß. If you cannot type them, write ae, oe, ue and ss. Check the spelling of these words from this theme.", "Special letters", ["%s: %s" % (c, w) for c, w in sp]),
          [("match", "Match the English word to its German spelling", [(e, d) for d, e in (v[0], v[2], v[4], v[6])]), ("act", "Spell and check", "Write five words from the list with their articles, then check capitals and special letters.", ["Write the word with its article.", "Check the capital letter.", "Check ä, ö, ü and ß.", "Swap books and mark."])],
          ("What should we check when spelling German?", ["Every <b>noun</b> has a capital letter.", "Verbs are written with <b>small</b> letters.", "Use <b>ä, ö, ü, ß</b> correctly.", "End with a full stop or question mark."]),
          ("Write the German word for '%s' with its article. (1 mark)" % v[2][1], v[2][0]),
          [("m", "Which of these words is a noun and needs a capital letter?", noun, _opts('', OTHERW, 3, ti)), ("m", "Which special letter is in the word '%s'?" % sw, sch, ch_opts), ("t", TFACT[ti][0], TFACT[ti][1])])
        lk = LINKS[ti % 3]
        t2 = _tp("Writing a Short Text",
          _b("Study the model text: %s" % ' '.join(txt), "Model text", ["capital at the start", "verb in second place", "full stop at the end", "one idea per sentence"]),
          _b("Plan your own text about %s with four short sentences. Join your ideas with linking words and check capitals, verb position and endings before you share." % th['short'].lower(), "Linking words", ["%s = %s" % x for x in lk]),
          [("order", "Put the sentences of the text in the right order", txt), ("act", "Write your own", "Write four sentences about yourself on this theme and swap with a partner.", ["Plan four sentences.", "Use one linking word.", "Check capitals and spelling.", "Read your partner's text."])],
          ("How do we write a good short text?", ["Begin with a <b>capital</b> letter.", "Keep the <b>verb</b> in second place.", "Join ideas with <b>linking words</b>.", "Check <b>spelling</b> before sharing."]),
          ("Write in German: '%s' (2 marks)" % ph[0][1], ph[0][0]),
          [("m", "How do you say '%s' in German?" % ph[1][1], ph[1][0], _opts(ph[1][0], pde, 3, 0)), ("m", "How do you say '%s' in German?" % ph[3][1], ph[3][0], _opts(ph[3][0], pde, 3, 1)), ("t", TFACT[(ti + 4) % 9][0], TFACT[(ti + 4) % 9][1])])
    if sk == 'ls':
        t3 = _tp("Listening Actively and Responding",
          _b("Active listening means watching the speaker, catching key words and answering well. Listen for: %s (%s) and %s (%s)" % (ph[4][0], ph[4][1], ph[5][0], ph[5][1]), "Listen actively", ["look at the speaker", "listen for key words", "wait for your turn", "answer in a full sentence"]),
          _b("Practise with a partner. One person asks a question from the dialogue and the other answers. Say thank you and swap roles. Example: %s" % th['dlg'][0], "Ask and answer", ["ask a question", "answer politely", "thank your partner", "swap roles"]),
          [("match", "Match the German to the English", [ph[4], ph[5], v[5], v[7]]), ("act", "Listening quiz", "Your partner reads a line from the dialogue and you answer it from memory.", ["Partner reads one line.", "Listen for key words.", "Answer in German.", "Swap roles."])],
          ("What makes a good listener?", ["Look at the <b>speaker</b>.", "Listen for <b>key words</b>.", "Wait for your <b>turn</b>.", "Answer in a <b>full sentence</b>."]),
          ("Say in English: %s (1 mark)" % ph[5][0], ph[5][1]),
          [("m", "Which is a sign of active listening?", "Looking at the speaker and waiting for your turn", ["Talking while others speak", "Looking at your phone", "Ignoring the questions"]), ("m", "What does '%s' mean?" % ph[5][0], ph[5][1], _opts(ph[5][1], pen, 3, 2)), ("t", "Active listening helps us to answer correctly.", True)])
    elif sk == 'rd':
        t3 = _tp("Reading for Details",
          _b("To find details, read the question first and then look for its key words in the text. Example question: %s Find the sentence that gives the answer." % q[0][0], "Find the detail", ["read the question first", "find the key word", "find the sentence", "check your answer"]),
          _b("When you meet a new word, look at the words around it and guess the meaning, then check in the glossary or a dictionary. Example: %s means %s." % (v[6][0], v[6][1]), "New words", ["look at nearby words", "guess the meaning", "check the glossary", "use it in a sentence"]),
          [("match", "Match the German to the English", [v[0], v[2], v[4], v[6]]), ("act", "Find the fact", "Choose a question and find the answer in the text as fast as you can.", ["Read the question.", "Scan for the key word.", "Say the answer aloud.", "Swap roles."])],
          ("How do we read for details?", ["Read the <b>question</b> first.", "Look for the <b>key word</b>.", "Read the <b>whole sentence</b>.", "Check the <b>answer</b>."]),
          (q[1][0] + " (1 mark)", q[1][1]),
          [("m", q[1][0], q[1][1], q[1][2]), ("m", "What does '%s' mean?" % ph[5][0], ph[5][1], _opts(ph[5][1], pen, 3, 2)), ("t", "Reading the question first helps us to find answers faster.", True)])
    else:
        words = txt[2].replace('.', '').split()
        gw = max(words, key=len)
        gap = ' '.join('___' if w == gw else w for w in words) + '.'
        pool = [w.strip('.,?!') for d, _ in ph for w in d.split() if len(w) > 3 and w.strip('.,?!') != gw]
        t3 = _tp("Cloze Tests and Dictation",
          _b("In a cloze test you fill the gaps with the right words. Read the whole sentence first: %s The missing word is %s." % (gap, gw), "Cloze test", ["read the whole sentence", "think what word fits", "write the word", "check the spelling"]),
          _b("In a dictation you listen and write. Listen twice, write the sentence, then check capitals, umlauts and ß. Try this sentence: %s" % txt[0], "Dictation", ["listen to the sentence", "write what you hear", "check capital letters", "check ä, ö, ü and ß"]),
          [("match", "Match the English word to its German spelling", [(e, d) for d, e in (v[1], v[3], v[5], v[7])]), ("act", "Dictation in pairs", "Dictate three sentences from the model text to your partner and mark them.", ["Read a sentence twice.", "Partner writes it.", "Check capitals and letters.", "Swap roles."])],
          ("How do we do cloze tests and dictations?", ["Read the <b>whole</b> sentence first.", "Choose the word that <b>fits</b>.", "Listen <b>twice</b> in a dictation.", "Check <b>spelling</b> at the end."]),
          ("Fill the gap: %s (1 mark)" % gap, gw),
          [("m", "Which word fills the gap? %s" % gap, gw, _opts('', pool, 3, ti)), ("m", "How do you say '%s' in German?" % ph[5][1], ph[5][0], _opts(ph[5][0], pde, 3, 2)), ("t", TFACT[(ti + 7) % 9][0], TFACT[(ti + 7) % 9][1])])
    from language_alignment import align_specs
    T = align_specs(sk, t1, t2, t3)
    for t in T:
        t['prac'] = [p if p[0] != 'match' or not isinstance(p[2][0], tuple) else p for p in t['prac']]
    GLOSSM = _gloss(th, sk)
    return build(sid, title, KIQ[sk], OUT, GLOSSM, T, th['game'], hero='zuri'), OUT
