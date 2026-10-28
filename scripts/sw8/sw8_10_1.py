"""Kiswahili Gredi ya 8: Mada 10 Kukabiliana na Hisia"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "10-1", "Kukabiliana na Hisia"
KIQ = ["Hurafa na hekaya zina umuhimu gani?", "Wahusika katika tamthilia hutambuliwaje?", "Barua ya kuomba msaada huandikwaje?", "Vinyume vya vitenzi na vielezi hutumiwaje?"]
OUT = [("a", "Kueleza sifa za hurafa na hekaya na kuzisimulia"), ("b", "Kusoma kwa kina kutambua wahusika katika tamthilia"), ("c", "Kuandika barua ya kuomba msaada"), ("d", "Kutumia vinyume vya vitenzi na vielezi ipasavyo")]
GLOSS = [("Hisia", "Hali ya moyoni kama furaha, huzuni, hasira na hofu."), ("Hurafa", "Hadithi za wanyama wanaofanya na kusema kama binadamu ili kufundisha funzo."), ("Hekaya", "Hadithi za kubuni zenye matukio ya ajabu, kama za Abunuwasi."), ("Mhusika", "Mtu au kiumbe katika kazi ya fasihi."), ("Barua ya kuomba msaada", "Barua inayoandikwa kuomba usaidizi kutoka kwa mtu au shirika."),
         ("Kinyume", "Neno lenye maana kinyume cha neno jingine, kama furaha na huzuni."), ("Kudhibiti hisia", "Kujizuia na kuelekeza hisia kwa njia nzuri."), ("Mshauri", "Mtu anayetoa ushauri.")]

T = [
 dict(name="Hadithi: Hurafa na Hekaya",
  beats=[("Hurafa ni hadithi za wanyama wanaofanya na kusema kama binadamu, zinazofundisha funzo la maadili. Mfano ni hadithi ya sungura na fisi. Hekaya ni hadithi za kubuni zenye matukio ya ajabu na za kuchekesha, kama za Abunuwasi.", "Hurafa na hekaya", ["hurafa: wanyama wanaosema", "mfano: sungura na fisi", "hekaya: matukio ya ajabu", "Abunuwasi"]),
         ("Hadithi hizi hufundisha jinsi ya kukabiliana na hisia: sungura mjanja hutumia akili badala ya hasira, na fisi mwenye tamaa hupata hasara. Simulia hadithi kwa sauti, ishara na hisia tofauti za wahusika, kisha ueleze funzo, kama kudhibiti hasira na kutumia akili.", "Kusimulia na kupata funzo", ["sungura hutumia akili", "fisi mwenye tamaa hupata hasara", "sauti na ishara", "funzo: dhibiti hasira"])],
  prac=[("sort", "Je, ni hurafa au hekaya?", [("h", "Hurafa"), ("k", "Hekaya")], [("Sungura na fisi wanazungumza", "h"), ("Abunuwasi alimdanganya sultani", "k"), ("Kobe na chui wakishindana", "h"), ("Mtu alimwona jini mchana", "k")]),
        ("act", "Simulia", "Simulia hurafa na uonyeshe hisia za wahusika.", ["Chagua hadithi.", "Simulia kwa sauti tofauti.", "Eleza funzo.", "Pokea maoni."])],
  rev=("tb", "Hurafa na hekaya zina umuhimu gani?", ["Aina", "Sifa"], [["Hurafa", "Wanyama wanaosema; funzo la maadili"], ["Hekaya", "Hadithi za ajabu na za kuchekesha, kama za Abunuwasi"]], True),
  ex=("Hurafa ni nini? (alama 1)", "Hadithi za wanyama wanaosema kama binadamu zenye funzo."),
  quiz=[("m", "Hurafa ni hadithi za:", "wanyama wanaosema", ["mashujaa", "wafalme", "wanafunzi"]), ("m", "Abunuwasi ni mhusika wa:", "hekaya", ["hurafa", "ushairi", "barua"]), ("t", "Hurafa hufundisha funzo.", True)]),
 dict(name="Kusoma kwa Kina: Wahusika katika Tamthilia",
  beats=[("Wahusika ni watu au viumbe katika tamthilia. Mhusika mkuu huendesha hadithi; wengine humsaidia au humpinga. Tambua mhusika kwa jina, jukumu, anachosema, anachotenda na jinsi wengine wanavyomsema. Tamthilia kuhusu hisia ina wahusika wanaokabiliana na hasira, huzuni na hofu.", "Kutambua wahusika", ["mhusika mkuu na wasaidizi", "jina na jukumu", "anachosema na kutenda", "wengine wanavyomsema"]),
         ("Eleza sifa za mhusika, kama mvumilivu, mwenye hasira au jasiri, na utoe ushahidi kutoka tamthilia. Eleza jinsi anavyobadilika, kwa mfano kutoka hasira hadi utulivu. Tengeneza jedwali la wahusika lenye jina, jukumu, sifa na ushahidi, kisha uigize mhusika mmoja.", "Kueleza sifa", ["sifa: mvumilivu, jasiri", "ushahidi kutoka tamthilia", "jinsi anavyobadilika", "jedwali la wahusika"])],
  prac=[("match", "Unganisha sifa na ushahidi", [("Mvumilivu", "Alisubiri kimya bila kukasirika"), ("Mwenye hasira", "Alipiga meza na kupiga kelele"), ("Jasiri", "Alisema ukweli mbele ya wote"), ("Mkarimu", "Aligawa chakula kwa wenzake")]),
        ("act", "Jedwali la wahusika", "Tengeneza jedwali la wahusika wa tamthilia.", ["Orodhesha wahusika.", "Andika jukumu.", "Andika sifa mbili.", "Toa ushahidi."])],
  rev=("ul", "Wahusika katika tamthilia hutambuliwaje?", ["Kwa <b>jina</b> na jukumu lao.", "Kwa wanachosema na <b>wanachotenda</b>.", "Sifa hutolewa kwa <b>ushahidi</b> kutoka tamthilia."], True),
  ex=("Mhusika mkuu ni nani? (alama 1)", "Mhusika anayeendesha hadithi."),
  quiz=[("m", "Mhusika ni:", "mtu au kiumbe katika kazi ya fasihi", ["ukurasa", "kichwa", "mwandishi"]), ("m", "Sifa ya mhusika hutolewa kwa:", "ushahidi", ["kubahatisha", "ndoto", "wimbo"]), ("t", "Mhusika anaweza kubadilika.", True)]),
 dict(name="Barua ya Kuomba Msaada",
  beats=[("Barua ya kuomba msaada ni barua rasmi inayoandikiwa mtu au shirika ili kuomba usaidizi, kama ushauri wa kukabiliana na msongo au msaada wa karo. Sehemu zake ni anwani ya mwandishi, tarehe, anwani ya mwandikiwa, salamu, kichwa cha barua, utangulizi, kiini, hitimisho na kimalizio.", "Sehemu za barua", ["anwani yako na tarehe", "anwani ya mwandikiwa", "salamu na kichwa cha barua", "kiini, hitimisho, kimalizio"]),
         ("Katika kiini, eleza tatizo lako kwa ufupi na kwa heshima, taja msaada unaoomba na ueleze jinsi utakavyoutumia. Tumia lugha rasmi na sentensi fupi. Maliza kwa Wako mwaminifu, saini na jina. Mfano wa kichwa: OMBI LA MSAADA WA USHAURI.", "Kuandika kiini", ["eleza tatizo kwa ufupi", "taja msaada unaoomba", "lugha rasmi", "Wako mwaminifu"])],
  prac=[("order", "Panga sehemu za barua ya kuomba msaada", ["Anwani yako na tarehe", "Anwani ya mwandikiwa", "Salamu", "Kichwa cha barua", "Kiini cha barua", "Kimalizio, saini na jina"]),
        ("act", "Andika barua", "Andika barua ya kuomba ushauri kutoka kwa mshauri wa shule.", ["Andika anwani na tarehe.", "Weka kichwa cha barua.", "Eleza ombi lako.", "Maliza kwa kimalizio."])],
  rev=("ul", "Barua ya kuomba msaada huandikwaje?", ["<b>Anwani</b> mbili na <b>tarehe</b>.", "<b>Salamu</b> rasmi na <b>kichwa</b> cha barua.", "<b>Kiini</b> chenye ombi; <b>kimalizio</b>: Wako mwaminifu."], True),
  ex=("Taja sehemu tatu za barua ya kuomba msaada. (alama 3)", "Anwani, salamu na kichwa cha barua."),
  quiz=[("m", "Barua ya kuomba msaada ni:", "rasmi", ["ya kirafiki", "ya kisanii", "ya kisiri"]), ("m", "Kimalizio cha barua rasmi ni:", "Wako mwaminifu", ["Wako akupendaye", "Mpendwa wangu", "Tuonane"]), ("t", "Barua hii ina kichwa cha barua.", True)]),
 dict(name="Vinyume vya Vitenzi na Vielezi",
  beats=[("Vinyume ni maneno yenye maana kinyume. Vinyume vya vitenzi: fungua-funga, ingia-toka, penda-chukia, cheka-lia, anza-maliza, kubali-kataa, inua-shusha. Mfano: Nilicheka jana, lakini leo ninalia. Dhibiti hisia: usipende kupindukia wala kuchukia kupindukia.", "Vinyume vya vitenzi", ["fungua-funga", "ingia-toka", "cheka-lia", "kubali-kataa"]),
         ("Vinyume vya vielezi: polepole-haraka, mbali-karibu, juu-chini, mbele-nyuma, ndani-nje, mapema-kuchelewa, kwa furaha-kwa huzuni. Mfano: Alizungumza polepole, lakini alitembea haraka. Tumia vinyume kuonyesha tofauti za hisia na hali.", "Vinyume vya vielezi", ["polepole-haraka", "mbali-karibu", "juu-chini", "ndani-nje"])],
  prac=[("match", "Unganisha neno na kinyume chake", [("fungua", "funga"), ("cheka", "lia"), ("polepole", "haraka"), ("mbali", "karibu")]),
        ("sort", "Je, ni vinyume sahihi?", [("y", "Vinyume sahihi"), ("n", "Si vinyume")], [("ingia - toka", "y"), ("penda - chukia", "y"), ("cheka - kula", "n"), ("juu - chini", "y")])],
  rev=("tb", "Vinyume vya vitenzi na vielezi hutumiwaje?", ["Neno", "Kinyume"], [["fungua", "funga"], ["cheka", "lia"], ["polepole", "haraka"], ["mbali", "karibu"], ["juu", "chini"]], True),
  ex=("Andika kinyume cha: ingia. (alama 1)", "Toka."),
  quiz=[("m", "Kinyume cha cheka ni:", "lia", ["kula", "lala", "soma"]), ("m", "Kinyume cha polepole ni:", "haraka", ["mbali", "juu", "ndani"]), ("t", "Vinyume vina maana kinyume.", True)]),
]
GAME = [("Hali ya moyoni", "hisia"), ("Hadithi za wanyama wanaosema", "hurafa"), ("Mtu katika kazi ya fasihi", "mhusika"), ("Neno lenye maana kinyume", "kinyume")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
