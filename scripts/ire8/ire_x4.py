"""Extra Grade 8 IRE content, strand 4 (Devotional acts); wording is our own.  Same layout as ire_x1.py.
Correction to the notes: scholars differ on extra takbirs in Swalatul Istisqaa, and the notes' 'five days' of Hajj are the 8th to 12th/13th of Dhul Hijjah."""
EXTRA = {
('4-1', 1): dict(
  beats=[("Swalatul Istisqaa is the prayer for rain, prayed when there is drought or a lack of water. We turn to Allah (S.W.T.), who sends down rain (Al-Furqan 25:48), and ask Him for His mercy. It is prayed by the community, led by the imam, usually in an open place.",
          "The prayer for rain", ["prayed in drought", "rain is from Allah's mercy", "led by the imam", "usually in the open, as a community"]),
         ("The prayer is two rak'ahs with the intention for Istisqaa. Scholars differ on extra takbirs: some pray it like the Eid prayer and others without extra takbirs. After it the imam gives a khutbah on repentance and humility and a dua for rain. Then the imam turns his cloak and faces the opposite direction.",
          "How it is performed", ["intention (niyyah) for rain", "two rak'ahs", "khutbah on repentance and humility", "dua for rain, then turn the direction"]),
         ("Repentance and charity go with this prayer, because charity puts out the anger of Allah. A common dua: “O Allah, send us rain, rain that helps us and does not harm us.” The prayer teaches dependence on Allah, unity, gratitude and care for the needy.",
          "Repentance, charity and dua", ["seek forgiveness before praying", "give charity", "dua: send us beneficial rain", "humility, unity and gratitude"])],
  quiz=[("m", "Swalatul Istisqaa is prayed to ask for:", "rain", ["guidance in a decision", "victory in war", "safe travel"]),
        ("m", "How many rak'ahs does Swalatul Istisqaa have?", "two", ["one", "three", "four"]),
        ("t", "Repentance and charity are encouraged with the prayer for rain.", True)]),
('4-1', 2): dict(
  beats=[("Swalatul Istikhara is the prayer for guidance when we must choose between options, such as a school, a career, a marriage or a business. Istikhara means to ask for what is best. We pray it when we are unsure, after we have thought and consulted.",
          "The prayer for guidance", ["asking Allah to guide our choice", "school, career, marriage, business", "when we feel unsure", "consult first, then pray"]),
         ("Pray two voluntary rak'ahs with the intention of Istikhara, then say the Istikhara dua. In it we say that Allah knows and we do not, and we ask Him to make the matter easy and blessed if it is good for our religion, livelihood and end, and to turn it away from us if it is not.",
          "How to pray Istikhara", ["intention for Istikhara", "two voluntary rak'ahs", "recite the Istikhara dua", "name the matter in the dua"]),
         ("Afterwards we go ahead and trust Allah. The answer may come as ease, peace or open doors, not necessarily a dream. Istikhara is not magic, it can be repeated, and the outcome is Allah's wisdom. It gives peace of mind and teaches reliance on Allah.",
          "After Istikhara", ["go ahead and trust Allah", "ease or peace, not magic", "may be repeated", "accept the outcome calmly"])],
  revs=[('tb', 'How do Swalatul Istisqaa and Swalatul Istikhara compare?', ['Point', 'Istisqaa', 'Istikhara'],
         [['Purpose', 'To ask for rain', 'To ask for guidance in a choice'], ['When', 'In a drought', 'When undecided'], ['Prayed by', 'The community with the imam', 'A person alone'], ['Rak’ahs', 'Two', 'Two voluntary'], ['After the prayer', 'Khutbah and dua for rain', 'Istikhara dua']])],
  quiz=[("m", "Swalatul Istikhara is prayed:", "when making a choice", ["only in Ramadan", "only on Fridays", "when it rains"]),
        ("t", "After Istikhara we should consult knowledgeable people.", True),
        ("t", "Istikhara guarantees the answer will come in a dream.", False)]),
('4-1', 3): dict(
  beats=[("These prayers show that we depend on Allah (S.W.T.). Istisqaa builds unity and gratitude for rain and sustenance, while Istikhara gives calm and trust in decisions. Both are acts of obedience and worship, and they remind us to ask Allah in every need.",
          "Why these prayers matter", ["dependence on Allah", "unity and gratitude", "calm in decisions", "obedience through du'a"])],
  quiz=[("t", "Both prayers remind us to depend on Allah (S.W.T.).", True)]),
('4-2', 1): dict(
  beats=[("Hajj is the pilgrimage to Makkah, a pillar of Islam for every Muslim who is able, once in a lifetime. Pilgrims from every land wear the same simple white ihram, showing equality. The Prophet (S.A.W.) said that whoever performs Hajj without sin returns like a newborn.",
          "Hajj: meaning and importance", ["pilgrimage to Makkah", "once in a lifetime if able", "ihram: all equal before Allah", "a time of forgiveness"]),
         ("The rites follow an order: ihram and niyyah, tawaf of the Ka'bah (7 rounds), sa'i between Safa and Marwah (7 trips), and the stay at Mina. On the 9th of Dhul Hijjah the pilgrims stand at Arafat, the most important rite, then spend the night at Muzdalifah collecting pebbles.",
          "Ihram to Arafat and Muzdalifah", ["ihram and niyyah", "tawaf 7 rounds, sa'i 7 trips", "9th: standing at Arafat", "night at Muzdalifah, pebbles"]),
         ("On the 10th they throw pebbles at the Jamrat in Mina, offer an animal sacrifice in memory of Ibrahim (A.S.), shave or trim the hair, and perform tawaf al-ifadah. They stay at Mina for the days of tashriq and make a farewell tawaf (tawaf al-wada') before leaving Makkah.",
          "Mina, sacrifice and farewell", ["stoning the Jamrat", "animal sacrifice", "shave or trim, tawaf al-ifadah", "tawaf al-wada' to leave"])],
  revs=[('ol', 'What is the sequence of the rites of Hajj?', ["<b>Ihram</b> and intention at the miqat.", "<b>Tawaf</b> of the Ka'bah, then <b>sa'i</b>.", "<b>Mina</b> on the 8th, then <b>Arafat</b> on the 9th.", "<b>Muzdalifah</b> at night; collect pebbles.", "<b>Stoning</b>, <b>sacrifice</b>, <b>shaving or trimming</b> on the 10th.", "<b>Tawaf al-ifadah</b>, days of tashriq, <b>farewell tawaf</b>."])],
  quiz=[("m", "The most important rite of Hajj is:", "standing at Arafat", ["shaving the hair", "the farewell tawaf", "sa'i"]),
        ("m", "How many rounds of tawaf are made around the Ka'bah?", "seven", ["three", "five", "ten"]),
        ("t", "All pilgrims wear the same simple white ihram.", True)]),
('4-2', 2): dict(
  beats=[("Rites of Hajj are of three kinds. Fardh (pillars) must be done or the Hajj is invalid: ihram with intention, standing at Arafat, tawaf al-ifadah and sa'i. Wajib (required) rites, such as staying at Muzdalifah, stoning, shaving or trimming and the farewell tawaf, need an animal sacrifice if missed. Sunnah rites are recommended.",
          "Fardh, wajib and sunnah", ["fardh: ihram, Arafat, tawaf al-ifadah, sa'i", "wajib: Muzdalifah, stoning, shaving, farewell tawaf", "missing a wajib: make up with a sacrifice", "sunnah: extra rewarded acts such as tawaf al-qudum"])],
  quiz=[("m", "A rite that makes the Hajj invalid if left out is:", "fardh", ["sunnah", "wajib", "mustahabb"]),
        ("t", "Standing at Arafat is a fardh rite of Hajj.", True)]),
('4-2', 3): dict(
  beats=[("Umrah is the lesser pilgrimage and can be done at any time of the year. Its rites are ihram, tawaf of the Ka'bah, sa'i between Safa and Marwah, and shaving or trimming the hair. “One Umrah to the next wipes out the sins between them” (Bukhari).",
          "Rites of Umrah", ["ihram and niyyah", "tawaf: 7 rounds", "sa'i: Safa and Marwah", "shave or trim the hair"]),
         ("Sa'i remembers Hajar searching for water for baby Isma'il, and the spring of Zamzam. Hajj and Umrah teach obedience, patience, equality and unity of the ummah, and give a chance for forgiveness.",
          "Meaning of the rites", ["sa'i: Hajar's search for water", "Zamzam is Allah's gift", "equality and unity", "forgiveness and a new start"])],
  revs=[('tb', 'How do Hajj and Umrah differ?', ['Point', 'Hajj', 'Umrah'],
         [['Ruling', 'Obligatory once for those able', 'Voluntary, highly recommended'], ['Time', 'Dhul Hijjah only', 'Any time of the year'], ['Rites', 'Many, over several days', 'Fewer: ihram, tawaf, sa’i, hair'], ['Arafat', 'Yes', 'No']])],
  quiz=[("m", "Which one is not a rite of Umrah?", "standing at Arafat", ["tawaf", "sa'i", "ihram"]),
        ("t", "Umrah can be performed at any time of the year.", True)]),
}
GLOSS = {
 '4-1': [("Istisqaa", "Asking Allah (S.W.T.) for rain."), ("Istikhara", "Asking Allah (S.W.T.) to guide us to what is best."), ("Khutbah", "A sermon."), ("Niyyah", "The intention in the heart before an act of worship.")],
 '4-2': [("Ihram", "The state of ritual purity for Hajj or Umrah, with simple white clothes for men."), ("Tawaf", "Walking seven times round the Ka'bah."), ("Sa'i", "Walking seven times between Safa and Marwah."), ("Arafat", "The plain where pilgrims stand on the 9th of Dhul Hijjah."), ("Zamzam", "The well of water in Makkah."), ("Wuquf", "Standing at Arafat.")],
}
