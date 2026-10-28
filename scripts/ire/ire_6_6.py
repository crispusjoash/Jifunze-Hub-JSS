"""IRE Grade 9: 6.6 Contemporary Issues: Jihad, Terrorism and Extremism"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "6-6", "Contemporary Issues: Jihad, Terrorism and Extremism"
KIQ = ["What is the correct meaning of jihad?", "How can terrorism and extremism be prevented?"]
OUT = [("a", "Identify the rules of jihad in Islam for the correct interpretation"), ("b", "Explain the causes of terrorism and extremism in society"), ("c", "Explain the effects of terrorism and extremism and ways of preventing them")]
GLOSS = [("Jihad", "Striving and struggling for the sake of Allah, including struggle against one's own evil desires."), ("Terrorism", "The use of violence and fear against innocent people to achieve political or religious goals."), ("Extremism", "Holding extreme views and going beyond the limits of religion."), ("Radicalisation", "The process of being led to extreme beliefs."), ("Moderation (wasatiyyah)", "The middle way in Islam."),
         ("Innocent life", "A person who has done no harm and must be protected."), ("Dialogue", "Peaceful discussion to understand others."), ("Peace (salam)", "Freedom from violence.")]

T = [
 dict(name="The Correct Meaning and Rules of Jihad",
  beats=[("Jihad means striving or struggling for the sake of Allah. It does not mean terrorism. It has many forms: striving against one's own evil desires (the greater jihad), striving to learn and teach, to earn lawfully, to speak the truth to an unjust ruler, to care for parents, and, if necessary, defensive struggle with rules under lawful authority.", "Meaning of jihad"	, ["striving for Allah's sake", "against evil desires: the greater jihad", "learning, working, speaking the truth", "defence under rules"]),
         ("Rules of armed defence, when it is permitted: it is only against those who fight you (Q 2:190); it is declared by a lawful authority; no aggression; innocent life, women, children, the elderly, worshippers and farmers are not harmed; trees, crops and buildings are not destroyed; prisoners are treated kindly; and peace is accepted when offered (Q 8:61). Killing one innocent person is like killing all mankind (Q 5:32).", "Rules"	, ["only defence (Q 2:190)", "lawful authority", "do not harm innocent people", "accept peace (Q 8:61)"])],
  prac=[("sort", "Is it part of the correct meaning of jihad?", [("y", "Jihad"), ("n", "Not jihad")], [("Fighting your own bad habits", "y"), ("Killing innocent people", "n"), ("Seeking knowledge", "y"), ("Bombing a market", "n"), ("Speaking the truth to an unjust ruler", "y")]),
        ("act", "Resource person", "Listen to a resource person on the meaning of jihad.", ["Prepare questions.", "Listen and note.", "Share in class.", "Correct any wrong ideas."])],
  rev=("ul", "What is the correct meaning of jihad?", ["<b>Striving</b> for the sake of Allah.", "The <b>greater jihad</b> is against one's evil desires.", "Killing one <b>innocent</b> person is like killing all mankind (Q 5:32)."], True),
  ex=("What does jihad mean? (1 mark)", "Striving for the sake of Allah."),
  quiz=[("m", "Jihad means:", "striving for Allah's sake", ["terrorism", "revenge", "trade"]), ("m", "Innocent people:", "must not be harmed", ["can be harmed", "are targets", "have no rights"]), ("t", "Peace should be accepted when offered.", True)]),
 dict(name="Causes of Terrorism and Extremism",
  beats=[("Terrorism is the use of violence against innocent people to create fear and push a cause. Extremism is going beyond the limits of religion. Islam rejects both. The Prophet (S.A.W.) warned: Beware of extremism in religion, for those before you were destroyed because of it (Nasa'i and Ibn Majah).", "Terrorism and extremism"	, ["violence against the innocent", "going beyond the limits", "Islam rejects both", "beware of extremism"]),
         ("Causes include poverty and unemployment, lack of correct religious knowledge, wrong interpretation of texts, injustice and oppression, political and ethnic conflicts, recruitment by extremist groups through social media, peer pressure, corruption, poor leadership and revenge. Youths are targeted because of idleness and a search for identity and belonging.", "Causes"	, ["poverty and unemployment", "wrong interpretation of texts", "injustice and political conflict", "online recruitment of the youth"])],
  prac=[("sort", "Is it a cause of extremism?", [("y", "Cause"), ("n", "Not a cause")], [("Unemployment", "y"), ("Good religious knowledge", "n"), ("Recruitment on social media", "y"), ("Justice for all", "n"), ("Wrong interpretation of texts", "y")]),
        ("act", "Group presentation", "Discuss and present causes of extremism.", ["List five causes.", "Group them.", "Suggest remedies.", "Present."])],
  rev=("ul", "What are the causes of terrorism and extremism?", ["<b>Poverty</b> and unemployment.", "<b>Wrong interpretation</b> and lack of knowledge.", "<b>Injustice</b> and online recruitment of youths."], True),
  ex=("Give two causes of extremism. (2 marks)", "Unemployment and wrong interpretation of texts."),
  quiz=[("m", "The Prophet warned against:", "extremism in religion", ["knowledge", "prayer", "charity"]), ("m", "Youths are targeted because of:", "idleness and search for belonging", ["wisdom", "wealth", "age"]), ("t", "Islam rejects terrorism.", True)]),
 dict(name="Effects and Prevention",
  beats=[("Effects: loss of innocent lives, injuries and trauma, destruction of property, fear and insecurity, economic decline (tourism and investment fall), refugees and displacement, suspicion between communities, a bad name for Islam and Muslims, and broken families and futures for those recruited.", "Effects"	, ["loss of innocent lives", "fear and insecurity", "economic decline", "suspicion; a bad name for Islam"]),
         ("Prevention: teach the correct meaning of Islam and jihad, promote moderation (wasatiyyah) and dialogue, create jobs and opportunities for youth, ensure justice, report suspicious recruiters, use social media responsibly, strengthen families, schools and mosques, and work with security agencies and elders. Islam means peace, and Muslims are called to be peacemakers.", "Prevention"	, ["teach the correct meaning of Islam", "moderation and dialogue", "jobs and justice for youth", "report recruiters; use media responsibly"])],
  prac=[("match", "Match the problem to the measure", [("Wrong interpretation", "Teach correct Islam"), ("Unemployment", "Create jobs for youth"), ("Online recruitment", "Use social media responsibly and report"), ("Suspicion between communities", "Dialogue")]),
        ("act", "Peace campaign", "Plan a peace campaign at school.", ["Choose a message.", "Make posters.", "Hold a talk.", "Evaluate."])],
  rev=("ul", "How can terrorism and extremism be prevented?", ["Teach <b>correct Islam</b> and moderation.", "Create <b>jobs</b> and ensure justice.", "<b>Report</b> recruiters; promote <b>dialogue</b>."], True),
  ex=("Give two effects of terrorism. (2 marks)", "Loss of lives and economic decline."),
  quiz=[("m", "Islam means:", "peace and submission to Allah", ["war", "wealth", "trade"]), ("m", "A way to prevent extremism is:", "dialogue", ["silence", "hatred", "revenge"]), ("t", "Muslims are called to be peacemakers.", True)]),
]
GAME = [("Striving for Allah's sake", "jihad"), ("Violence against innocents to create fear", "terrorism"), ("Going beyond the limits of religion", "extremism"), ("The middle way", "moderation")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
