"""Kiswahili Gredi ya 9: Mada 1 Usafi wa Mazingira"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "1-1", "Usafi wa Mazingira"
KIQ = ["Je, unazingatia nini wakati wa kusikiliza na kuchangia mjadala?", "Unafanya nini ili kupata habari zilizo katika kifungu cha simulizi kwa usahihi?", "Je, alama ya koloni na semi koloni hutumiwa wapi katika maandishi?", "Je, ni wakati gani tunatumia vihusishi vya mahali na vya wakati?"]
OUT = [("a", "Kushiriki mjadala kwa kuzingatia vipengele vifaavyo vya kusikiliza na kuchangia"), ("b", "Kudondoa habari mahususi, kupanga matukio na kufasiri kifungu cha simulizi"), ("c", "Kutumia alama ya koloni na semi koloni ipasavyo katika matini"), ("d", "Kutumia vihusishi vya mahali na vya wakati ipasavyo katika matini")]
GLOSS = [("Mjadala", "Mazungumzo ya kupeana mawazo kuhusu suala fulani, ambapo kila mtu ana nafasi ya kuchangia."), ("Msikilizaji", "Mtu anayetega sikio ili kuelewa anachosemwa."), ("Simulizi", "Kifungu kinachosimulia matukio yaliyofuatana."), ("Msamiati", "Maneno yanayotumika katika lugha au katika suala fulani."), ("Koloni", "Alama ya uakifishaji ( : ) inayotumiwa kuonyesha orodha au maelezo yanayofuata."),
         ("Semi koloni", "Alama ya uakifishaji ( ; ) inayotenganisha sehemu mbili za sentensi zinazohusiana."), ("Kihusishi", "Neno linalohusisha nomino na neno jingine na kuonyesha mahali, wakati au uhusiano."), ("Usafi wa mazingira", "Kuweka mazingira safi kwa kutupa taka vizuri na kuondoa uchafu.")]

T = [
 dict(name="Kusikiliza na Kujibu Mjadala",
  beats=[("Mjadala ni mazungumzo ambapo watu hubadilishana mawazo kuhusu suala fulani, kwa mfano usafi wa mazingira. Msikilizaji mzuri hutega sikio, humtazama msemaji, hasikilizi kwa kukatiza na huandika mambo muhimu.", "Kusikiliza mjadala", ["tega sikio na utazame msemaji", "usikatize anayezungumza", "andika mambo muhimu", "heshimu zamu ya mwingine"]),
         ("Unapochangia mjadala, subiri zamu yako, tumia sauti inayosikika, toa hoja zako kwa utaratibu na uzitetee kwa mifano. Heshimu maoni ya wengine hata kama hukubaliani nao, na utumie lugha ya adabu.", "Kuchangia mjadala", ["subiri zamu yako", "toa hoja kwa utaratibu", "tetea hoja kwa mifano", "tumia lugha ya adabu"])],
  prac=[("sort", "Je, ni kitendo cha msikilizaji mzuri au kisichofaa katika mjadala?", [("f", "Kinafaa"), ("h", "Hakifai")], [("Kutega sikio", "f"), ("Kukatiza msemaji", "h"), ("Kuandika mambo muhimu", "f"), ("Kuongea wakati wa wengine", "h"), ("Kuheshimu maoni ya wengine", "f")]),
        ("act", "Mjadala wa darasani", "Jadilini suala la usafi wa mazingira shuleni.", ["Chagueni kiongozi wa mjadala.", "Kila mtu atoe hoja moja kwa zamu.", "Tetea hoja yako kwa mfano.", "Eleza mliyojifunza."])],
  rev=("ul", "Je, unazingatia nini wakati wa kusikiliza na kuchangia mjadala?", ["<b>Kusikiliza</b>: tega sikio, usikatize, andika mambo muhimu.", "<b>Kuchangia</b>: subiri zamu, toa hoja kwa utaratibu, tetea kwa mifano.", "Heshimu maoni ya wengine na utumie lugha ya adabu."], True),
  ex=("Taja vipengele viwili vya kuzingatia unaposikiliza mjadala. (alama 2)", "Kutega sikio na kuandika mambo muhimu."),
  quiz=[("m", "Mjadala ni:", "mazungumzo ya kupeana mawazo", ["wimbo", "mchezo wa mpira", "barua"]), ("m", "Msikilizaji mzuri:", "hutega sikio", ["hukatiza", "hulala", "hupiga kelele"]), ("t", "Tunapaswa kuheshimu zamu ya mwingine katika mjadala.", True)]),
 dict(name="Kusoma kwa Ufahamu: Simulizi",
  beats=[("Kifungu cha simulizi husimulia matukio yanayofuatana. Ili kupata habari kwa usahihi, soma kifungu kizima, kisha usome swali na urudie kifungu ukitafuta jibu. Dondoa habari mahususi kama nani, wapi, lini na nini kilitendeka.", "Kupata habari", ["soma kifungu kizima", "soma swali kwa makini", "dondoa nani, wapi, lini, nini", "jibu kwa sentensi kamili"]),
         ("Pia panga matukio yanavyofuatana, tabiri kitakachofuata kwa kutumia picha au vidokezo, na ueleze maana ya maneno kulingana na matumizi yake katika sentensi. Tunga sentensi kwa msamiati mpya wa usafi wa mazingira, kama taka, kuzoa na jalala.", "Matukio na msamiati", ["panga matukio kwa mfuatano", "tabiri kitakachofuata", "eleza maana kimuktadha", "tunga sentensi kwa msamiati mpya"])],
  prac=[("order", "Panga matukio ya kusafisha mazingira kwa mfuatano", ["Wanafunzi walikusanyika uwanjani", "Walipewa mifuko na glavu", "Walizoa taka zote", "Walitupa taka jalalani", "Walirudi darasani wakiwa wachangamfu"]),
        ("match", "Unganisha neno na maana yake", [("Taka", "Uchafu unaotupwa"), ("Kuzoa", "Kukusanya vitu pamoja"), ("Jalala", "Mahali pa kutupa taka"), ("Kutabiri", "Kusema kitakachotokea")])],
  rev=("ul", "Unafanya nini ili kupata habari zilizo katika kifungu cha simulizi kwa usahihi?", ["Soma kifungu kizima kisha usome swali kwa makini.", "<b>Dondoa</b> habari mahususi: nani, wapi, lini, nini.", "<b>Panga</b> matukio kwa mfuatano na <b>tabiri</b> yatakayofuata.", "Eleza maana ya maneno kulingana na matumizi yake."], True),
  ex=("Eleza hatua mbili za kupata habari katika kifungu cha simulizi. (alama 2)", "Kusoma kifungu kizima na kudondoa habari mahususi."),
  quiz=[("m", "Kifungu cha simulizi husimulia:", "matukio yanayofuatana", ["methali pekee", "orodha ya majina", "hesabu"]), ("m", "Jalala ni mahali pa:", "kutupa taka", ["kulala", "kupika", "kusoma"]), ("t", "Kutabiri ni kusema kitakachotokea baadaye.", True)]),
 dict(name="Viakifishi: Koloni na Semi Koloni",
  beats=[("Koloni ni alama ( : ). Hutumiwa kabla ya orodha, kabla ya maelezo yanayofuata, baada ya salamu katika barua rasmi na kati ya saa na dakika. Mfano: Tulibeba vifaa hivi: ufagio, reki na mfuko.", "Koloni", ["kabla ya orodha ya vitu", "kabla ya maelezo yanayofuata", "baada ya salamu ya barua rasmi", "kati ya saa na dakika, 9:30"]),
         ("Semi koloni ni alama ( ; ). Hutenganisha sehemu mbili za sentensi zinazohusiana kwa maana, na hutenganisha vipengee virefu katika orodha. Mfano: Tulisafisha darasa; tulipanga madawati; kisha tukaenda nyumbani.", "Semi koloni", ["hutenganisha sehemu zinazohusiana", "hutenganisha vipengee virefu", "ni kubwa kuliko koma", "ni ndogo kuliko kikomo"])],
  prac=[("sort", "Je, mfano huu unatumia koloni au semi koloni?", [("k", "Koloni"), ("s", "Semi koloni")], [("Vifaa vyetu: ufagio na reki", "k"), ("Nilifagia; ndugu yangu alizoa", "s"), ("Saa 9:30 alasiri", "k"), ("Tulifanya kazi; tukaridhika", "s")]),
        ("act", "Sahihisha kifungu", "Andika sentensi tatu kuhusu usafi wa mazingira ukitumia koloni na semi koloni.", ["Andika sentensi yenye orodha na koloni.", "Andika sentensi mbili zinazohusiana na semi koloni.", "Msomee mwenzako akusahihishe."])],
  rev=("tb", "Je, alama ya koloni na semi koloni hutumiwa wapi katika maandishi?", ["Alama", "Matumizi"], [["Koloni ( : )", "Kabla ya orodha, maelezo, baada ya salamu ya barua rasmi, kati ya saa na dakika"], ["Semi koloni ( ; )", "Kutenganisha sehemu zinazohusiana za sentensi na vipengee virefu"]]),
  ex=("Andika sentensi moja yenye koloni. (alama 2)", "Nilibeba vifaa hivi: ufagio, reki na mfuko."),
  quiz=[("m", "Alama ( ; ) huitwa:", "semi koloni", ["koloni", "mkato", "nukta"]), ("m", "Koloni hutumiwa kabla ya:", "orodha", ["jina la mtu", "kichwa cha habari", "alama ya kiulizo"]), ("t", "Semi koloni hutenganisha sehemu zinazohusiana za sentensi.", True)]),
 dict(name="Vihusishi vya Mahali na Wakati",
  beats=[("Kihusishi ni neno linalohusisha nomino na neno jingine. Vihusishi vya mahali huonyesha mahali: juu ya, chini ya, ndani ya, nje ya, karibu na, mbele ya, nyuma ya, kando ya, katikati ya. Mfano: Taka ziko ndani ya pipa.", "Vihusishi vya mahali", ["juu ya, chini ya", "ndani ya, nje ya", "mbele ya, nyuma ya", "karibu na, kando ya"]),
         ("Vihusishi vya wakati huonyesha wakati: kabla ya, baada ya, wakati wa, mpaka, tangu, hadi. Mfano: Tunasafisha darasa baada ya masomo. Kabla ya kula, osha mikono yako.", "Vihusishi vya wakati", ["kabla ya, baada ya", "wakati wa", "tangu, mpaka, hadi", "baada ya masomo"])],
  prac=[("sort", "Je, kihusishi hiki ni cha mahali au cha wakati?", [("m", "Cha mahali"), ("w", "Cha wakati")], [("Juu ya", "m"), ("Kabla ya", "w"), ("Ndani ya", "m"), ("Baada ya", "w"), ("Karibu na", "m"), ("Wakati wa", "w")]),
        ("match", "Kamilisha sentensi kwa kihusishi sahihi", [("Taka ziko ___ pipa.", "ndani ya"), ("Tuliosha mikono ___ kula.", "kabla ya"), ("Mti uko ___ ya nyumba.", "nyuma"), ("Tulirudi nyumbani ___ masomo.", "baada ya")])],
  rev=("ul", "Je, ni wakati gani tunatumia vihusishi vya mahali na vya wakati?", ["<b>Vya mahali</b>: juu ya, chini ya, ndani ya, nje ya, karibu na, mbele ya.", "<b>Vya wakati</b>: kabla ya, baada ya, wakati wa, tangu, hadi.", "Tunavitumia kuonyesha mahali au wakati wa jambo."], True),
  ex=("Taja vihusishi viwili vya mahali. (alama 2)", "Juu ya na ndani ya."),
  quiz=[("m", "Kihusishi cha mahali ni:", "ndani ya", ["kabla ya", "baada ya", "wakati wa"]), ("m", "Kihusishi cha wakati ni:", "baada ya", ["juu ya", "chini ya", "karibu na"]), ("t", "Kihusishi kinaonyesha mahali au wakati.", True)]),
]
GAME = [("Mazungumzo ya kupeana mawazo kuhusu suala", "mjadala"), ("Alama ( : )", "koloni"), ("Alama ( ; )", "semi koloni"), ("Neno linalohusisha nomino na neno jingine", "kihusishi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
