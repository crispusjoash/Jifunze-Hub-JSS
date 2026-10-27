"""Kiswahili Gredi ya 9: Mada 13 Mshikamano wa Kijamii"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "13-1", "Mshikamano wa Kijamii"
KIQ = ["Mawaidha yana umuhimu gani katika jamii?", "Matumizi ya lugha katika shairi yana nafasi gani?", "Ni mambo gani hufanya insha ya maelezo kuwa nzuri?", "Ukanushaji wa hali ya masharti hufanywaje?"]
OUT = [("a", "Kutoa na kupokea mawaidha kwa kuzingatia adabu"), ("b", "Kusoma shairi kuhusu mshikamano wa kijamii kwa kina"), ("c", "Kuandika insha ya maelezo kuhusu mshikamano wa kijamii"), ("d", "Kukanusha sentensi za hali ya masharti -nge-, -ngali- na -ki-")]
GLOSS = [("Mshikamano", "Hali ya watu kushirikiana na kuungana kwa pamoja."), ("Mawaidha", "Mawaidha ni maneno ya kushauri au kuonya yanayotolewa kwa heshima."), ("Harambee", "Kuchangiana pesa au nguvu kazi ili kutimiza lengo la pamoja."), ("Ushirikiano", "Kufanya kazi pamoja kwa manufaa ya wote."), ("Ukanushaji", "Kugeuza sentensi ya kauli kuwa ya kukataa."),
         ("Hali ya masharti", "Hali inayoonyesha sharti, kama -nge-, -ngali- na -ki-."), ("Jirani", "Mtu anayeishi karibu nawe."), ("Umoja", "Hali ya kuwa kitu kimoja.")]

T = [
 dict(name="Mazungumzo: Mawaidha",
  beats=[("Mawaidha ni maneno ya kushauri, kuonya au kufundisha tabia njema. Mara nyingi hutolewa na wazee, wazazi, walimu au viongozi wa dini. Mada ya mawaidha ya mshikamano: tuishi kwa upendo, tushirikiane, tusaidiane na tuheshimiane.", "Mawaidha", ["maneno ya kushauri", "hutolewa na wazee, walimu", "tuishi kwa upendo", "tushirikiane na tusaidiane"]),
         ("Mtoa mawaidha huzungumza kwa heshima, huwa na sauti ya utulivu, hutoa mifano na hutumia methali kama Umoja ni nguvu, utengano ni udhaifu. Mpokeaji husikiliza kwa makini, huuliza maswali kwa adabu na hutumia mawaidha maishani.", "Kutoa na kupokea", ["zungumza kwa heshima", "toa mifano na methali", "sikiliza kwa makini", "uliza kwa adabu"])],
  prac=[("match", "Unganisha methali na maana yake", [("Umoja ni nguvu", "Tukiungana tuna nguvu"), ("Kidole kimoja hakivunji chawa", "Kazi hufanywa kwa ushirikiano"), ("Mkono mmoja haulei mwana", "Wengi husaidia kulea"), ("Haba na haba hujaza kibaba", "Michango midogo huleta mengi")]),
        ("act", "Toa mawaidha", "Toa mawaidha ya mshikamano kwa wenzako.", ["Chagua mada ya mawaidha.", "Tumia methali moja.", "Toa mfano.", "Wenzako watoe maoni."])],
  rev=("ul", "Mawaidha yana umuhimu gani katika jamii?", ["Hushauri na kufundisha <b>tabia njema</b>.", "Hujenga <b>mshikamano</b> na amani.", "Hutumia <b>methali</b> na mifano.", "Hutolewa kwa heshima na utulivu."], True),
  ex=("Taja jambo moja la kuzingatia unapotoa mawaidha. (alama 1)", "Kuzungumza kwa heshima."),
  quiz=[("m", "Mawaidha ni maneno ya:", "kushauri", ["kutukana", "kuchekesha pekee", "kutisha"]), ("m", "Methali Umoja ni nguvu inahimiza:", "kuungana", ["kutengana", "kugombana", "kukimbia"]), ("t", "Mawaidha hutolewa kwa heshima.", True)]),
 dict(name="Kusoma kwa Kina: Ushairi",
  beats=[("Katika shairi la mshikamano, lugha hutumika kwa ustadi. Mshairi hutumia methali, tashbihi, sitiari, takriri, tashihisi na taswira. Lugha hiyo hutuliza msomaji, huonyesha hisia na kufikisha ujumbe kwa urahisi.", "Matumizi ya lugha", ["methali na tashbihi", "sitiari na takriri", "tashihisi na taswira", "hufikisha ujumbe kwa urahisi"]),
         ("Soma shairi kwa sauti, tambua mada, ujumbe, ubeti, vina na toni. Jadili funzo: tushikamane kama vidole vya mkono, tusaidiane wakati wa shida, na tuheshimu tofauti zetu. Tunga ubeti mmoja wa mshikamano.", "Kuchambua shairi", ["soma kwa sauti", "mada, ujumbe, toni", "funzo la shairi", "tunga ubeti wa mshikamano"])],
  prac=[("match", "Unganisha tamathali na maana yake", [("Takriri", "Kurudia neno au mstari"), ("Tashihisi", "Kupa kitu kisicho na uhai sifa za binadamu"), ("Taswira", "Picha ya akilini"), ("Sitiari", "Kusema kitu ni kingine moja kwa moja")]),
        ("act", "Tunga ubeti", "Tunga ubeti wa mistari minne kuhusu mshikamano.", ["Chagua mada.", "Andika mistari minne yenye vina.", "Tumia tamathali moja.", "Uusome darasani."])],
  rev=("ul", "Matumizi ya lugha katika shairi yana nafasi gani?", ["Hupamba shairi kwa <b>tamathali</b> za semi.", "Huonyesha <b>hisia</b> za mshairi.", "Hufikisha <b>ujumbe</b> kwa urahisi.", "Huvutia msomaji."], True),
  ex=("Tashihisi ni nini? (alama 2)", "Kupa kitu kisicho na uhai sifa za binadamu."),
  quiz=[("m", "Takriri ni:", "kurudia neno au mstari", ["kuimba", "kuhesabu", "kuruka"]), ("m", "Shairi la mshikamano hufundisha:", "kushirikiana", ["kugombana", "kutengana", "kukimbia"]), ("t", "Mshairi hutumia tamathali za semi kupamba shairi.", True)]),
 dict(name="Insha za Kubuni: Maelezo",
  beats=[("Insha ya maelezo kuhusu mshikamano inaweza kueleza harambee ya kuchangia ujenzi wa darasa. Eleza mahali, watu waliohudhuria, jinsi walivyochangia na matokeo yake. Tumia vivumishi, vielezi na mifano kuchora picha akilini.", "Maelezo ya harambee", ["mahali na watu", "jinsi walivyochangia", "matokeo yake", "vivumishi na vielezi"]),
         ("Insha nzuri ina kichwa kinachovutia, utangulizi, kiini chenye aya zinazopanga mambo kwa utaratibu, na hitimisho. Ina lugha fasaha, msamiati unaofaa, uakifishaji sahihi na aya zinazohusiana. Soma tena na usahihishe makosa.", "Sifa za insha nzuri", ["kichwa cha kuvutia", "aya zenye utaratibu", "lugha fasaha na msamiati", "uakifishaji sahihi"])],
  prac=[("order", "Panga hatua za kuandika insha", ["Chagua kichwa", "Panga mawazo", "Andika utangulizi", "Andika kiini", "Andika hitimisho", "Soma na usahihishe"]),
        ("act", "Eleza harambee", "Eleza harambee ya kijiji chenu.", ["Eleza mahali.", "Eleza watu na michango.", "Eleza matokeo.", "Maliza kwa maoni."])],
  rev=("ul", "Ni mambo gani hufanya insha ya maelezo kuwa nzuri?", ["<b>Utangulizi</b>, <b>kiini</b>, <b>hitimisho</b>.", "Maelezo ya undani kwa mpangilio.", "Lugha fasaha na uakifishaji sahihi.", "Kusoma tena na kusahihisha."]),
  ex=("Taja sifa mbili za insha nzuri. (alama 2)", "Lugha fasaha na uakifishaji sahihi."),
  quiz=[("m", "Harambee ni:", "kuchangiana", ["kugombana", "kutengana", "kukimbia"]), ("m", "Insha nzuri ina:", "mpangilio", ["makosa mengi", "aya moja tu", "bila kichwa"]), ("t", "Tunapaswa kusoma insha na kusahihisha kabla ya kuwasilisha.", True)]),
 dict(name="Ukanushaji: Hali ya Masharti -nge-, -ngali- na -ki-",
  beats=[("Ukanushaji wa -nge- hufanywa kwa kuongeza -si-: Angesoma, angefaulu → Asingesoma, asingefaulu. Ningejua → Nisingejua. Kiambishi cha ukanushaji -si- hukaa kabla ya -nge-: a-si-nge-soma.", "Ukanushaji wa -nge-", ["angesoma → asingesoma", "ningejua → nisingejua", "-si- kabla ya -nge-", "tungeenda → tusingeenda"]),
         ("Ukanushaji wa -ngali- ni -singali-: Angalikuwepo → Asingalikuwepo. Ukanushaji wa -ki- ni -sipo-, au -sipo- kwenye kitenzi: Ukisoma → Usiposoma; Tukipanda → Tusipopanda. Kumbuka: Usiposoma hutafaulu.", "Ukanushaji wa -ngali- na -ki-", ["angalikuwepo → asingalikuwepo", "ukisoma → usiposoma", "tukipanda → tusipopanda", "-sipo- kukanusha sharti"])],
  prac=[("match", "Kanusha sentensi", [("Angesoma, angefaulu", "Asingesoma, asingefaulu"), ("Ukisoma utafaulu", "Usiposoma hutafaulu"), ("Tungeenda", "Tusingeenda"), ("Angalikuwepo", "Asingalikuwepo")]),
        ("sort", "Je, kitenzi hiki kimekanushwa?", [("y", "Kimekanushwa"), ("n", "Hakijakanushwa")], [("Asingesoma", "y"), ("Angesoma", "n"), ("Usiposoma", "y"), ("Ukisoma", "n"), ("Tusingeenda", "y")])],
  rev=("tb", "Ukanushaji wa hali ya masharti hufanywaje?", ["Hali", "Ukanushaji"], [["-nge-", "angesoma → asingesoma"], ["-ngali-", "angalikuwepo → asingalikuwepo"], ["-ki-", "ukisoma → usiposoma"]], True),
  ex=("Kanusha: Ningejua. (alama 1)", "Nisingejua."),
  quiz=[("m", "Ukanushaji wa -nge- hutumia:", "-si-", ["-ta-", "-li-", "-me-"]), ("m", "Kanusha: Ukisoma", "Usiposoma", ["Ulisoma", "Utasoma", "Husomi"]), ("t", "Asingesoma ni ukanushaji wa angesoma.", True)]),
]
GAME = [("Hali ya kushirikiana pamoja", "mshikamano"), ("Maneno ya kushauri", "mawaidha"), ("Kuchangiana pesa au nguvu", "harambee"), ("Kugeuza sentensi iwe ya kukataa", "ukanushaji")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
