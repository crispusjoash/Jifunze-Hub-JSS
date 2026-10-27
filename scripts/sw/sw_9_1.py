"""Kiswahili Gredi ya 9: Mada 9 Matumizi ya Vifaa vya Kidijitali katika Biashara"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "9-1", "Matumizi ya Vifaa vya Kidijitali katika Biashara"
KIQ = ["Kutamka sauti /j/ na /nj/ kwa usahihi kuna umuhimu gani?", "Unazingatia nini unaposoma kifungu cha kushawishi?", "Unazingatia nini unapoandika insha ya masimulizi?", "Ngeli ya LI, KU na PA-KU-MU hupatana vipi?"]
OUT = [("a", "Kutamka kwa usahihi sauti /j/ na /nj/ katika maneno na sentensi"), ("b", "Kusoma kifungu cha kushawishi na kutambua mbinu za ushawishi"), ("c", "Kuandika insha ya masimulizi kuhusu biashara ya kidijitali"), ("d", "Kutumia ngeli za LI, KU na PA-KU-MU na kufanya upatanisho wa kisarufi")]
GLOSS = [("Kidijitali", "Kinachohusu teknolojia ya kompyuta na mtandao."), ("Biashara", "Shughuli ya kuuza na kununua bidhaa au huduma."), ("Pesa kwa simu", "Mfumo wa kutuma na kupokea pesa kwa simu, kama M-Pesa."), ("Matangazo", "Ujumbe unaotangaza bidhaa au huduma."), ("Mnunuzi", "Mtu anayenunua bidhaa."),
         ("Muuzaji", "Mtu anayeuza bidhaa."), ("Ngeli ya LI", "Ngeli ya nomino za umoja zenye li- na wingi ya-, kama jiwe-mawe."), ("Mtandao", "Mfumo wa kuunganisha kompyuta na simu duniani.")]

T = [
 dict(name="Kusikiliza kwa Kina: Sauti /j/ na /nj/",
  beats=[("Sauti /j/ hutamkwa kwa ulimi kugusa kaakaa, kama katika jino, jiko, jina, jasho na jicho. Sauti /nj/ huanza na sauti ya pua kisha /j/, kama katika njia, njaa, njiwa, njama na njoo. Zote mbili ni muhimu katika maneno mengi ya biashara.", "Sauti /j/ na /nj/", ["/j/: jino, jiko, jina, jicho", "/nj/: njia, njaa, njiwa, njoo", "/j/ ni sauti ya moja kwa moja", "/nj/ huanza na pua"]),
         ("Kutamka vibaya kunabadilisha maana: jiwe na njiwe hazihusiani; jaa na njaa ni maneno tofauti. Fanya mazoezi katika sentensi za biashara: Njoo uone bidhaa zetu. Jina la duka letu linajulikana. Njia ya kidijitali ni rahisi.", "Mazoezi ya matamshi", ["jaa na njaa", "njoo uone bidhaa", "jina la duka", "njia ya kidijitali"])],
  prac=[("sort", "Je, neno hili lina sauti /j/ au /nj/?", [("j", "/j/"), ("n", "/nj/")], [("Jina", "j"), ("Njia", "n"), ("Jicho", "j"), ("Njaa", "n"), ("Jiko", "j"), ("Njiwa", "n")]),
        ("act", "Tamka kwa usahihi", "Soma sentensi zenye /j/ na /nj/.", ["Soma: Njoo uone jina la duka.", "Rudia mara tatu.", "Tunga sentensi mbili.", "Msomee mwenzako."])],
  rev=("tb", "Kutamka sauti /j/ na /nj/ kwa usahihi kuna umuhimu gani?", ["Sauti", "Mifano"], [["/j/", "jina, jiko, jicho, jino"], ["/nj/", "njia, njaa, njiwa, njoo"]], True),
  ex=("Andika maneno mawili yenye sauti /nj/. (alama 2)", "Njia na njaa."),
  quiz=[("m", "Neno lenye /nj/ ni:", "njia", ["jina", "jiko", "jicho"]), ("m", "Neno lenye /j/ ni:", "jina", ["njaa", "njiwa", "njoo"]), ("t", "Kutamka vibaya kunaweza kubadilisha maana.", True)]),
 dict(name="Kusoma kwa Ufahamu: Kifungu cha Kushawishi",
  beats=[("Kifungu cha kushawishi kinataka msomaji akubali wazo au achukue hatua, kama kufanya biashara kwa simu. Mwandishi hutumia hoja, mifano, takwimu, maswali ya balagha na wito. Tambua jambo anayotaka kushawishi na mbinu anazotumia.", "Kutambua ushawishi", ["jambo analotaka kushawishi", "hoja na mifano", "takwimu na maswali ya balagha", "wito wa kuchukua hatua"]),
         ("Jiulize: Je, hoja zina ushahidi? Je, lugha ni ya heshima? Je, nakubaliana naye? Jibu maswali ya ufahamu kwa maneno yako, ukitaja mbinu za mwandishi, ujumbe mkuu na maana ya msamiati wa biashara kama mnunuzi na muuzaji.", "Kujibu maswali", ["je, hoja zina ushahidi?", "taja mbinu za mwandishi", "eleza ujumbe mkuu", "eleza msamiati wa biashara"])],
  prac=[("sort", "Je, ni mbinu ya kushawishi au la?", [("y", "Ni mbinu"), ("n", "Si mbinu")], [("Kutumia takwimu", "y"), ("Kutukana msomaji", "n"), ("Swali la balagha", "y"), ("Wito wa kuchukua hatua", "y"), ("Kunyamaza", "n")]),
        ("match", "Unganisha neno na maana yake", [("Mnunuzi", "Mtu anayenunua"), ("Muuzaji", "Mtu anayeuza"), ("Tangazo", "Ujumbe wa kutangaza bidhaa"), ("Mtandao", "Mfumo unaounganisha kompyuta duniani")])],
  rev=("ul", "Unazingatia nini unaposoma kifungu cha kushawishi?", ["Jambo ambalo mwandishi anataka <b>kushawishi</b>.", "<b>Mbinu</b> anazotumia: hoja, mifano, takwimu, maswali ya balagha.", "Kama hoja zina <b>ushahidi</b>.", "<b>Ujumbe mkuu</b> na wito."], True),
  ex=("Taja mbinu mbili za kushawishi katika kifungu. (alama 2)", "Hoja zenye mifano na maswali ya balagha."),
  quiz=[("m", "Kifungu cha kushawishi kina:", "hoja na wito", ["picha pekee", "ramani", "hesabu"]), ("m", "Muuzaji ni mtu anayeuza:", "bidhaa", ["pesa pekee", "kitabu pekee", "mwili"]), ("t", "Takwimu zinaweza kutumika kushawishi.", True)]),
 dict(name="Insha za Kubuni: Masimulizi",
  beats=[("Insha ya masimulizi kuhusu biashara ya kidijitali inaweza kusimulia kijana aliyeanza kuuza bidhaa kwa simu. Anza kwa kumtambulisha mhusika, kisha onyesha changamoto alizokabili, hatua alizochukua na mafanikio aliyopata.", "Kisa cha biashara", ["mtambulishe mhusika", "changamoto alizokabili", "hatua alizochukua", "mafanikio yake"]),
         ("Tumia wakati uliopita, mazungumzo mafupi na maneno ya kuonyesha mfuatano. Mwisho utoe funzo, kama Bidii na teknolojia huleta mafanikio. Tumia msamiati wa kidijitali: simu, programu, pesa kwa simu, mtandao, matangazo.", "Kupamba kisa", ["wakati uliopita", "mazungumzo mafupi", "msamiati wa kidijitali", "funzo mwishoni"])],
  prac=[("order", "Panga masimulizi ya biashara", ["Kijana anatambulishwa", "Anakumbana na changamoto", "Anatumia simu kutangaza", "Wateja wanaongezeka", "Anapata funzo"]),
        ("act", "Andika kisa", "Andika kisa cha kijana aliyeanza biashara kwa simu.", ["Mtambulishe mhusika.", "Eleza changamoto.", "Eleza hatua alizochukua.", "Maliza kwa funzo."])],
  rev=("ul", "Unazingatia nini unapoandika insha ya masimulizi?", ["<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Matukio kwa mfuatano, wakati uliopita.", "Msamiati wa kidijitali na mazungumzo mafupi.", "Funzo mwishoni."]),
  ex=("Taja hatua mbili katika kisa cha biashara. (alama 2)", "Kutambulisha mhusika na kueleza changamoto."),
  quiz=[("m", "Msamiati wa kidijitali ni kama:", "simu na mtandao", ["jembe na shoka", "kalamu na daftari pekee", "kikapu na mkeka"]), ("m", "Mwisho wa masimulizi una:", "funzo", ["tarehe", "bei", "anwani"]), ("t", "Insha ya masimulizi hutumia wakati uliopita.", True)]),
 dict(name="Ngeli ya LI, KU na PA-KU-MU",
  beats=[("Ngeli ya LI ina nomino za umoja zenye li- na wingi ya-: jiwe-mawe, jicho-macho, duka-maduka, tunda-matunda. Upatanisho: Duka letu limefunguliwa; maduka yetu yamefunguliwa. Kiambishi cha umoja ni li-, wingi ni ya-.", "Ngeli ya LI", ["jiwe-mawe, duka-maduka", "umoja: li-", "wingi: ya-", "duka limefunguliwa"]),
         ("Ngeli ya KU ina nomino za vitenzi vilivyofanywa nomino: kusoma, kulima, kuuza. Upatanisho: Kuuza kunaleta pesa. Ngeli ya PA-KU-MU ni ya mahali: pahali pazuri, kuna duka; mahali pale pamefungwa. PA ni mahali maalum, KU ni mahali pa jumla, MU ni ndani.", "Ngeli ya KU na PA-KU-MU", ["KU: kusoma, kuuza", "kuuza kunaleta pesa", "PA: mahali maalum", "KU: jumla, MU: ndani"])],
  prac=[("sort", "Je, nomino hii ni ya ngeli gani?", [("l", "LI-YA"), ("k", "KU")], [("Duka", "l"), ("Kuuza", "k"), ("Tunda", "l"), ("Kusoma", "k"), ("Jicho", "l"), ("Kulima", "k")]),
        ("match", "Kamilisha sentensi", [("Duka ___ limefunguliwa", "letu"), ("Maduka ___ yamefunguliwa", "yetu"), ("Kuuza ___ pesa", "kunaleta"), ("Pahali ___ pazuri", "hapa")])],
  rev=("tb", "Ngeli ya LI, KU na PA-KU-MU hupatana vipi?", ["Ngeli", "Mfano"], [["LI-YA", "duka letu limefunguliwa; maduka yetu yamefunguliwa"], ["KU", "kuuza kunaleta pesa"], ["PA-KU-MU", "mahali pale pamefungwa"]], True),
  ex=("Andika wingi wa jiwe. (alama 1)", "Mawe."),
  quiz=[("m", "Wingi wa duka ni:", "maduka", ["duka", "viduka", "miduka"]), ("m", "Ngeli ya kusoma ni:", "KU", ["LI-YA", "U-ZI", "A-WA"]), ("t", "PA-KU-MU ni ngeli ya mahali.", True)]),
]
GAME = [("Kinachohusu teknolojia ya kompyuta", "kidijitali"), ("Shughuli ya kuuza na kununua", "biashara"), ("Mtu anayeuza bidhaa", "muuzaji"), ("Ngeli ya mahali", "PA-KU-MU")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
