"""Extra Grade 8 IRE content, strand 1 (The Qur'an), from the rationalised Grade 8 IRE notes (wording is our own).
EXTRA[(module, topic number)] = dict(beats, revs, quiz, prac); GLOSS[module] = extra glossary terms."""
EXTRA = {
('1-1', 1): dict(
  beats=[("The Qur'an was revealed over 23 years in segments. The Prophet (S.A.W.) recited each part to his companions, who memorised it and recited it in prayer. Scribes wrote it on parchment, leaves and stones, and these writings were kept with the Prophet (S.A.W.).",
          "Revelation, memory and writing", ["revealed in segments over 23 years", "companions memorised and recited", "scribes wrote on parchment, leaves, stones", "not yet in one book, but safe in memory and writing"])],
  quiz=[("m", "For how many years was the Qur'an revealed?", "23 years", ["10 years", "40 years", "63 years"]),
        ("t", "The Qur'an was already bound as one book in the lifetime of the Prophet (S.A.W.).", False)]),
('1-1', 2): dict(
  beats=[("In 632 CE many huffadh were martyred at the Battle of Yamama. Abubakar (R.A.) formed a team under Zaid bin Thabit (R.A.) to collect the Qur'an. Every verse was checked against both writing and memory. The copy was kept by Abubakar, then Umar, then Hafsa (R.A.).",
          "Compilation under Abubakar (R.A.)", ["632 CE: Battle of Yamama", "Zaid bin Thabit leads the team", "each verse checked: writing and memory", "kept by Abubakar, Umar, then Hafsa"]),
         ("As Islam spread, people recited in different dialects. Uthman (R.A.) had standard copies written in the Quraishi dialect, the dialect of the Prophet (S.A.W.). Copies went to Makkah, Madinah, Basra, Kufa and Damascus, and other personal copies were withdrawn to avoid confusion.",
          "Standard copies under Uthman (R.A.)", ["different dialects caused differences", "copies in the Quraishi dialect", "sent to Makkah, Madinah, Basra, Kufa, Damascus", "one standard text for all"]),
         ("Today the Qur'an is preserved by memory (hifdh) in madrasas and by hand-written calligraphy. Since the printing press, millions of printed copies have spread in many languages. Digital versions, such as websites and mobile apps, now reach people everywhere.",
          "Preservation through the ages", ["hifdh in madrasas: the hafidh", "calligraphy by skilled scribes", "printing press: millions of copies", "e-books, websites, mobile apps"])],
  revs=[('tb', 'How was the Qur’an preserved after the Prophet (S.A.W.)?', ['Stage', 'Who / what', 'Why'],
         [['Collection', 'Abubakar (R.A.), Zaid bin Thabit (R.A.)', 'Many huffadh died at Yamama'], ['Standard copies', 'Uthman (R.A.)', 'Different dialects of recitation'], ['Printing', 'Printing press', 'Millions of copies in many languages'], ['Digital', 'Websites and apps', 'Reach people worldwide']])],
  quiz=[("m", "The Battle of Yamama took place in:", "632 CE", ["570 CE", "610 CE", "1450 CE"]),
        ("m", "The standard copies of Uthman (R.A.) were written in the dialect of:", "Quraish", ["Persia", "Egypt", "Yemen"]),
        ("t", "Uthman (R.A.) sent standard copies to major cities such as Kufa and Basra.", True)]),
('1-1', 3): dict(
  beats=[("The Qur'an is also preserved through different authentic recitations called qira'at, such as those of Warsh, Shu'bah and Ad-Duri. They are different ways of pronouncing the same text from one source. Tajweed is the science of reciting each letter correctly.",
          "Qira'at and tajweed", ["qira'at: authentic ways of reciting", "e.g. Warsh, Shu'bah, Ad-Duri", "all from the same source", "tajweed: correct pronunciation"]),
         ("Muslim children learn to memorise and recite from an early age. Institutions such as Al-Azhar in Egypt, Dar al-Ulum in India and the Islamic University of Madinah teach the Qur'an. Allah (S.W.T.) also promised to guard it: “It is We who sent down the Dhikr, and We will surely protect it” (15:9).",
          "Education and divine protection", ["children memorise and recite", "Al-Azhar, Dar al-Ulum, Madinah University", "tajweed schools", "Allah's promise to protect it (Surah Al-Hijr 15:9)"])],
  quiz=[("m", "The science of correct recitation is called:", "tajweed", ["tafsir", "fiqh", "tawhid"]),
        ("m", "Allah (S.W.T.) promised to protect the Qur'an in:", "Surah Al-Hijr 15:9", ["Surah Al-Kawthar", "Surah Yasin 1", "Surah Al-Ikhlas 1"]),
        ("t", "Qira'at are different books, not different ways of reciting the same text.", False)]),
('1-2', 1): dict(
  beats=[("The Qur'an has 114 surahs (chapters) made of ayahs (verses), about 6,236 in all. The longest surah is Al-Baqarah (2) with 286 verses and the shortest is Al-Kawthar (108) with 3 verses. In general the longer surahs come first and the shorter ones at the end.",
          "Surahs and ayahs", ["114 surahs, about 6,236 ayahs", "longest: Al-Baqarah, 286 verses", "shortest: Al-Kawthar, 3 verses", "long surahs first, short ones last"]),
         ("The Qur'an is divided into 30 equal parts called juz' (plural ajza'), so one juz' a day completes it in Ramadan. Each juz' has two hizb (60 in all), and each hizb has four quarters called rub' al-hizb (240 in all). A juz' may begin or end in the middle of a surah.",
          "Juz', hizb and rub'", ["30 juz' in the Qur'an", "1 juz' = 2 hizb, so 60 hizb", "1 hizb = 4 rub', so 240 rub'", "easier to recite and memorise"])],
  revs=[('tb', 'What are the divisions of the Qur’an?', ['Division', 'Number', 'Meaning'],
         [['Surah', '114', 'Chapter'], ['Ayah', 'about 6,236', 'Verse'], ['Juz’', '30', 'Part: one a day in Ramadan'], ['Hizb', '60', 'Half a juz’'], ['Rub’ al-hizb', '240', 'Quarter of a hizb']])],
  quiz=[("m", "How many hizb are there in the Qur'an?", "60", ["30", "114", "240"]),
        ("m", "The shortest surah is:", "Al-Kawthar", ["Al-Baqarah", "Luqman", "Al-Fatiha"]),
        ("t", "A juz' always begins at the start of a surah.", False)]),
('1-2', 2): dict(
  beats=[("Makkan surahs were revealed before the Hijrah. They stress belief, tawhid, the Hereafter and the opposition of the disbelievers. Madinan surahs came after the Hijrah and deal with laws and community life: family, inheritance, justice and dealings with non-Muslims.",
          "Makkan and Madinan surahs", ["Makkan: before Hijrah", "belief, tawhid, the Hereafter", "Madinan: after Hijrah", "laws, family, justice, community"]),
         ("Surahs also carry themes: stories of the prophets, faith and worship, and moral and social guidance. Some surahs begin with disjointed letters, the muqatta'at, such as Alif Lam Mim. Their exact meaning is known only to Allah (S.W.T.).",
          "Themes and muqatta'at", ["stories of the prophets", "faith and worship", "morals, family, justice", "muqatta'at: Alif Lam Mim, Ya Sin"])],
  quiz=[("m", "Surahs about law and community life were mostly revealed in:", "Madinah", ["Makkah", "Jerusalem", "Taif"]),
        ("t", "The exact meaning of the muqatta'at is known only to Allah (S.W.T.).", True)]),
('1-2', 3): dict(
  beats=[("There are 14 verses of prostration (sajdah) in the Qur'an. When reciting or hearing them we prostrate, as a sign of humility and submission to Allah (S.W.T.). Scholars differ whether this is obligatory or highly recommended. Surah Al-Fatiha, the Opening, is recited in every rak'ah of salah.",
          "Sajdah verses and Al-Fatiha", ["14 verses of sajdah (tilawah)", "prostrate in humility to Allah", "Al-Fatiha: first surah", "recited in every rak'ah"])],
  quiz=[("m", "The surah recited in every rak'ah of salah is:", "Al-Fatiha", ["Al-Kawthar", "Luqman", "Al-Baqarah"]),
        ("t", "A sajdah verse reminds us to be humble before Allah (S.W.T.).", True)]),
('1-3', 1): dict(
  beats=[("Surah Luqman (31) is a Makkan surah of 34 verses, named after Luqman, a wise man whom Allah (S.W.T.) gave wisdom. Luqman was told to be grateful to Allah, because whoever is grateful is grateful for his own good. True wisdom comes from Allah (S.W.T.).",
          "Surah Luqman and Luqman's wisdom", ["Surah 31, a Makkan surah, 34 verses", "named after wise Luqman", "wisdom comes from Allah", "be grateful: it benefits you"]),
         ("In verse 13 Luqman warns his son not to join anything with Allah (S.W.T.) in worship, because shirk is a great injustice. In verses 14 and 15 Allah commands kindness to parents, especially the mother who carried the child through hardship, but never to obey them in shirk.",
          "Tawhid and parents (31:13-15)", ["13: do not commit shirk", "shirk is a great injustice", "14: be kind to parents, thank Allah", "15: do not obey parents in shirk"])],
  quiz=[("m", "Luqman's first advice to his son was to:", "not associate partners with Allah", ["travel widely", "trade fairly", "build a house"]),
        ("t", "Muslims must obey parents even when they call to shirk.", False)]),
('1-3', 2): dict(
  beats=[("Verse 16: even an act as small as a mustard seed, hidden in a rock, the heavens or the earth, Allah (S.W.T.) will bring forth. Allah is Subtle and All-Aware. Verse 17: establish prayer, enjoin good, forbid evil and be patient with what befalls you, for that needs determination.",
          "Verses 16-17", ["16: Allah knows even a mustard seed", "nothing is hidden from Him", "17: establish salah", "enjoin good, forbid evil, be patient"])],
  quiz=[("m", "The mustard seed in verse 16 shows that:", "Allah knows even the smallest deeds", ["seeds grow quickly", "rocks are hard", "farming is easy"]),
        ("t", "Luqman advised his son to be patient.", True)]),
('1-3', 3): dict(
  beats=[("Verses 18 and 19 teach humility. Do not turn your cheek away from people in pride, and do not walk on the earth arrogantly. Walk in a moderate pace and lower your voice. Allah (S.W.T.) does not love the arrogant and boastful.",
          "Humility (31:18-19)", ["do not look down on people", "do not walk proudly", "moderate pace, low voice", "Allah dislikes the boastful"]),
         ("The surah ends by reminding us of Allah's creation of the heavens and the earth, of the Day of Judgment, and that only Allah (S.W.T.) knows the Hour, the rain, what is in the wombs, tomorrow's earnings and where each soul will die (31:34).",
          "Creation and the unseen", ["Allah created heavens and earth", "signs call for gratitude", "the Day of Judgment is certain", "only Allah knows the unseen (31:34)"])],
  revs=[('ul', 'What are the key themes of Surah Luqman?', ["<b>Tawhid</b>: worship Allah alone, avoid shirk.", "<b>Parents</b>: gratitude and kindness, especially to the mother.", "<b>Salah</b> and doing good while forbidding wrong.", "<b>Patience and humility</b>: no arrogance, moderate pace, low voice.", "<b>Knowledge of Allah</b>: He knows the seen and the unseen."])],
  quiz=[("m", "Who alone knows what each soul will earn tomorrow?", "Allah (S.W.T.)", ["The angels", "The scholars", "The parents"]),
        ("t", "Luqman told his son to speak in a loud voice to impress people.", False)]),
}
GLOSS = {
 '1-1': [("Qira'at", "Authentic ways of reciting the Qur'an, all from the same source."), ("Tajweed", "The science of reciting every letter of the Qur'an correctly."), ("Mus'haf", "The Qur'an written as a book.")],
 '1-2': [("Surah", "A chapter of the Qur'an."), ("Ayah", "A verse of the Qur'an."), ("Juz'", "One of the 30 equal parts of the Qur'an."), ("Hizb", "Half of a juz'."), ("Rub' al-hizb", "A quarter of a hizb."), ("Muqatta'at", "The disjointed letters that begin some surahs.")],
 '1-3': [("Shirk", "Associating partners with Allah (S.W.T.) in worship."), ("Hikmah", "Wisdom given by Allah (S.W.T.).")],
}
