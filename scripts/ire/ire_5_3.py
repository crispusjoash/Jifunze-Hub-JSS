"""IRE Grade 9: 5.3 Prohibitions in Islam: Zina"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *
import irex

ID, TITLE = "5-3", "Prohibitions in Islam: Zina"
KIQ = ["Why does Islam forbid zina?", "How can youths avoid zina?"]
OUT = [("a", "Describe the effects of zina on the community"), ("b", "Justify the reasons behind the prohibition of zina"), ("c", "Suggest ways of avoiding zina for a morally upright society")]
GLOSS = [("Zina", "Sexual relations outside marriage, including fornication and adultery."), ("Nikah", "Marriage in Islam."), ("Chastity", "Keeping oneself pure from unlawful sexual acts."), ("Haram", "Forbidden."), ("Lineage", "Family descent; knowing one's parents and ancestry."), ("STI", "A sexually transmitted infection."), ("Hijab (screen)", "Modesty and protection from temptation."), ("Fasting (saum)", "Abstaining from food and desire for Allah.")]

T = [
 dict(name="Effects of Zina on the Community",
  beats=[("Zina is any sexual relationship outside lawful marriage. It includes fornication, by unmarried persons, and adultery, by a married person. Allah says: Do not come near zina; it is an immorality and an evil way (Q 17:32). The Qur'an forbids even getting near it.", "What zina is"	, ["sex outside marriage", "fornication and adultery", "do not come near it (Q 17:32)", "an evil way"]),
         ("Effects on society: unwanted pregnancies, abortion, abandoned children, STIs including HIV/AIDS, broken marriages and families, loss of dignity and trust, school dropout, violence and crime, and loss of Allah's blessing. It harms the individual, the family and the community.", "Effects"	, ["unwanted pregnancy and abortion", "STIs and HIV/AIDS", "broken families", "loss of trust and dignity"])],
  prac=[("sort", "Is it an effect of zina?", [("y", "Effect"), ("n", "Not an effect")], [("Unwanted pregnancy", "y"), ("Stable family", "n"), ("STIs", "y"), ("Loss of trust", "y"), ("Peace in the home", "n")]),
        ("act", "Group presentation", "Discuss and present the effects of zina.", ["List five effects.", "Group by individual, family, community.", "Present on a chart.", "Discuss."])],
  rev=("ul", "Why does Islam forbid zina?", ["It is an <b>immorality</b> and an evil way (Q 17:32).", "Effects: unwanted <b>pregnancy</b>, STIs, broken families.", "It harms the individual, family and community."], True),
  ex=("Give two effects of zina. (2 marks)", "Unwanted pregnancy and STIs."),
  quiz=[("m", "Q 17:32 says do not:", "come near zina", ["pray", "fast", "give"]), ("m", "An effect of zina is:", "broken families", ["peace", "trust", "wealth"]), ("t", "Zina includes adultery.", True)]),
 dict(name="Reasons for the Prohibition",
  beats=[("Islam forbids zina to protect the five essentials. It protects lineage (knowing one's parents), the family (a stable home), honour and dignity, health, and the rights of children to a mother and father. Marriage (nikah) is the lawful way of fulfilling human needs, with rights and duties.", "Protecting society"	, ["protects lineage", "protects the family", "protects honour and health", "marriage is the lawful way"]),
         ("The prohibition shows Allah's mercy: it prevents harm and keeps relationships clear and secure. It also tests self-control and trains us in discipline and purity. The punishment for those who commit it is severe, but the conditions of proof are very strict, showing that Islam values privacy and wants repentance more than exposure.", "Mercy and discipline"	, ["prevents harm", "trains self-control", "strict proof, values privacy", "encourages repentance"])],
  prac=[("match", "Match the reason to what it protects", [("Prohibition of zina", "Lineage"), ("Marriage (nikah)", "Lawful union with rights"), ("Self-control", "Purity"), ("Strict proof", "Privacy")]),
        ("act", "Debate", "Debate: Islam's prohibition of zina protects society.", ["Prepare three points.", "Give examples.", "Respond to the other side.", "Summarise."])],
  rev=("ul", "What are the reasons for the prohibition of zina?", ["Protects <b>lineage</b>, the family and dignity.", "Prevents <b>harm</b> and disease.", "<b>Marriage</b> is the lawful way."], True),
  ex=("State two reasons zina is forbidden. (2 marks)", "To protect lineage and the family."),
  quiz=[("m", "Marriage in Islam is called:", "nikah", ["zina", "hajj", "zakat"]), ("m", "Zina is forbidden to protect:", "lineage and family", ["trade", "travel", "taxes"]), ("t", "Marriage is the lawful way of fulfilling needs.", True)]),
 dict(name="Avoiding Zina",
  beats=[("Ways of avoiding zina: lower your gaze, dress modestly, avoid being alone with the opposite sex who is not a close relative, keep away from immoral films, pornography and websites, choose good friends, and avoid places of temptation. Strengthen your faith by prayer, Qur'an and remembering that Allah sees you.", "Practical steps"	, ["lower the gaze", "dress modestly", "avoid immoral media", "good friends and prayer"]),
         ("The Prophet (S.A.W.) advised young people: Whoever can afford to marry, let him marry; and whoever cannot, let him fast, for it is a shield (Bukhari and Muslim). Keep busy with study, sport and service, talk to parents, teachers or counsellors, and repent if you fall. Remember: the best of you are those who fear Allah in private.", "The Prophet's advice"	, ["marry if able", "otherwise fast", "keep busy with study and sport", "seek help; repent"])],
  prac=[("sort", "Does it help to avoid zina?", [("y", "Helps"), ("n", "Does not help")], [("Lowering the gaze", "y"), ("Watching immoral content", "n"), ("Fasting", "y"), ("Being alone with a stranger", "n"), ("Keeping good friends", "y")]),
        ("act", "Role play", "Role-play saying no to temptation.", ["Choose a situation.", "Say no firmly.", "Seek help.", "Discuss."])],
  rev=("ul", "How can youths avoid zina?", ["<b>Lower the gaze</b>, dress modestly, avoid immoral media.", "<b>Fast</b>, pray and keep busy (Bukhari and Muslim).", "Choose good friends; <b>repent</b> if you fall."], True),
  ex=("What did the Prophet advise those who cannot marry? (1 mark)", "To fast."),
  quiz=[("m", "The Prophet said fasting is a:", "shield", ["sword", "debt", "burden"]), ("m", "To avoid zina we lower:", "the gaze", ["our voice", "our prayers", "our price"]), ("t", "Good friends help us avoid temptation.", True)]),
]
GAME = [("Sex outside marriage", "zina"), ("Marriage in Islam", "nikah"), ("Keeping pure from unlawful sex", "chastity"), ("Forbidden", "haram")]

def module():
    O2, T2 = irex.ext(ID, OUT, T)
    return build(ID, TITLE, KIQ, O2, GLOSS, T2, GAME, hero='baraka')
