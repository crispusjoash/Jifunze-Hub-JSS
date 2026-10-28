"""Kiswahili Gredi ya 8: Mada 6 Usalama Nyumbani"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "6-1", "Usalama Nyumbani"
KIQ = ["Kusikiliza kwa kufasiri kunamaanisha nini?", "Maudhui na dhamira ya shairi hutambuliwaje?", "Insha ya mdokezo huandikwaje?", "Vivumishi vya sifa na viashiria hutumiwaje?"]
OUT = [("a", "Kusikiliza kwa kufasiri na kueleza maana iliyofichika"), ("b", "Kusoma kwa kina kueleza maudhui na dhamira"), ("c", "Kuandika insha ya mdokezo"), ("d", "Kutumia vivumishi vya sifa na viashiria ipasavyo")]
GLOSS = [("Usalama", "Hali ya kuwa salama bila hatari."), ("Kufasiri", "Kueleza maana ya jambo, ikiwemo maana iliyofichika."), ("Maudhui", "Yaliyomo katika kazi ya fasihi, yaani mambo yanayozungumzwa."), ("Dhamira", "Lengo kuu au ujumbe wa mwandishi."), ("Insha ya mdokezo", "Insha inayoandikwa kutokana na maneno au mdokezo uliotolewa."),
         ("Kivumishi cha sifa", "Kivumishi kinachoeleza sifa ya nomino, kama nzuri na refu."), ("Kivumishi cha kiashiria", "Kivumishi kinachoonyesha nomino, kama huyu na ile."), ("Kifaa cha usalama", "Kifaa kinachosaidia kuzuia hatari, kama kizima moto.")]

T = [
 dict(name="Kusikiliza kwa Kufasiri",
  beats=[("Kusikiliza kwa kufasiri ni kuelewa maana ya ndani ya kinachosemwa, si maneno peke yake. Sikiliza toni ya msemaji, maneno aliyoyasisitiza na hisia zake. Tangazo la usalama nyumbani linaweza kusema Usiache jiko likiwaka, likimaanisha kuwa moto ni hatari.", "Maana iliyofichika", ["sikiliza toni ya msemaji", "maneno ya msisitizo", "hisia za msemaji", "maana ya ndani"]),
         ("Chukua msimamo: unakubali, unapinga au una swali? Toa sababu kwa heshima. Fasiri maonyo kama Weka dawa mbali na watoto, Zima jiko kabla ya kulala na Usiguse waya wa umeme. Kisha chukua hatua ya kufanya nyumba yako iwe salama.", "Kuchukua msimamo", ["unakubali au unapinga?", "toa sababu kwa heshima", "fasiri maonyo", "chukua hatua"])],
  prac=[("match", "Unganisha onyo na ujumbe wake", [("Usiache jiko likiwaka", "Moto ni hatari"), ("Weka dawa mbali na watoto", "Dawa zinaweza kudhuru"), ("Usiguse waya wa umeme", "Umeme ni hatari"), ("Funga mlango usiku", "Linda nyumba")]),
        ("act", "Fasiri ujumbe", "Sikiliza tangazo la usalama nyumbani na ulifasiri.", ["Sikiliza kwa makini.", "Andika ujumbe mkuu.", "Eleza maana iliyofichika.", "Toa msimamo wako."])],
  rev=("ul", "Kusikiliza kwa kufasiri kunamaanisha nini?", ["Kuelewa <b>maana ya ndani</b> ya kinachosemwa.", "Kutambua <b>toni</b>, msisitizo na hisia za msemaji.", "Kuchukua <b>msimamo</b> na hatua."], True),
  ex=("Eleza maana ya kusikiliza kwa kufasiri. (alama 2)", "Kuelewa maana ya ndani ya kinachosemwa."),
  quiz=[("m", "Kufasiri ni:", "kueleza maana", ["kuimba", "kukimbia", "kuchora"]), ("m", "Toni ya msemaji husaidia kutambua:", "hisia na maana", ["jina la mtaa", "bei", "tarehe"]), ("t", "Tunapaswa kutoa sababu kwa heshima.", True)]),
 dict(name="Kusoma kwa Kina: Maudhui na Dhamira",
  beats=[("Maudhui ni yaliyomo katika kazi ya fasihi, yaani mambo yanayozungumzwa, kama hatari za moto nyumbani na jinsi ya kujikinga. Dhamira ni lengo kuu au ujumbe wa mwandishi, kama Tuchukue tahadhari ili tuwe salama.", "Maudhui na dhamira", ["maudhui: yaliyomo", "dhamira: lengo kuu", "mfano wa maudhui: hatari za moto", "mfano wa dhamira: tahadhari"]),
         ("Ili kutambua maudhui, orodhesha mambo yanayozungumziwa katika kila ubeti au sehemu. Ili kutambua dhamira, uliza Kwa nini mwandishi ameandika hili? na Anataka tufanye nini? Dhamira huweza kuwa nyingi: tahadhari, ushirikiano na uwajibikaji. Soma shairi la usalama kwa sauti na ujibu.", "Kutambua", ["orodhesha mambo katika kila ubeti", "uliza: kwa nini ameandika?", "dhamira nyingi", "soma kwa sauti"])],
  prac=[("sort", "Je, ni maudhui au dhamira?", [("m", "Maudhui"), ("d", "Dhamira")], [("Hatari ya moto jikoni", "m"), ("Tuchukue tahadhari", "d"), ("Umeme na watoto", "m"), ("Tuwe waangalifu kila wakati", "d")]),
        ("act", "Chambua shairi", "Soma shairi kuhusu usalama nyumbani.", ["Orodhesha maudhui.", "Tambua dhamira.", "Eleza ujumbe.", "Wasilisha darasani."])],
  rev=("ul", "Maudhui na dhamira ya shairi hutambuliwaje?", ["<b>Maudhui</b> ni yaliyomo; orodhesha mambo yanayozungumziwa.", "<b>Dhamira</b> ni lengo kuu la mwandishi.", "Uliza kwa nini mwandishi ameandika na anataka nini."], True),
  ex=("Tofautisha maudhui na dhamira. (alama 2)", "Maudhui ni yaliyomo; dhamira ni lengo kuu."),
  quiz=[("m", "Dhamira ni:", "lengo kuu la mwandishi", ["jina la kitabu", "ukurasa", "jalada"]), ("m", "Maudhui ni:", "yaliyomo", ["lengo", "mwandishi", "bei"]), ("t", "Shairi linaweza kuwa na dhamira zaidi ya moja.", True)]),
 dict(name="Insha ya Mdokezo",
  beats=[("Insha ya mdokezo huandikwa kutokana na maneno au sentensi ya mwanzo au mwisho iliyotolewa. Mfano: Nilipowasha jiko, ghafla... au ...kwa hivyo tangu siku hiyo sikuacha moto bila mtu. Insha yako lazima iendane na mdokezo huo.", "Mdokezo", ["maneno ya mwanzo au mwisho", "insha iendane nao", "andika masimulizi", "tumia mdokezo mahali pake"]),
         ("Panga insha: kama mdokezo ni wa mwanzo, uweke mwanzoni kisha uendeleze matukio; kama ni wa mwisho, tunga matukio yanayoelekea mwisho huo. Tumia wakati uliopita, mfuatano, mazungumzo na funzo. Soma tena ili mdokezo na insha viunganike.", "Kupanga insha", ["mdokezo wa mwanzo: uanze nao", "mdokezo wa mwisho: ufikie nao", "wakati uliopita na mfuatano", "funzo la usalama"])],
  prac=[("sort", "Je, mdokezo huu ni wa mwanzo au wa mwisho?", [("m", "Wa mwanzo"), ("w", "Wa mwisho")], [("Nilipowasha jiko, ghafla...", "m"), ("...hivyo tangu siku hiyo nilikuwa makini.", "w"), ("Usiku ule, nilisikia kelele...", "m"), ("...nikaahidi kutorudia kosa.", "w")]),
        ("act", "Andika insha", "Andika insha inayoanza kwa: Nilipowasha jiko, ghafla...", ["Weka mdokezo mwanzoni.", "Simulia matukio.", "Maliza kwa funzo.", "Soma tena."])],
  rev=("ul", "Insha ya mdokezo huandikwaje?", ["Tumia <b>mdokezo</b> kama ulivyotolewa.", "Insha iendane na mdokezo wa <b>mwanzo</b> au wa mwisho.", "Maliza kwa <b>funzo</b> na usome tena."], True),
  ex=("Insha ya mdokezo ni nini? (alama 1)", "Insha inayoandikwa kutokana na maneno yaliyotolewa."),
  quiz=[("m", "Mdokezo ni:", "maneno yaliyotolewa kuongoza insha", ["jina la mwandishi", "tarehe", "ukurasa"]), ("m", "Insha ya mdokezo lazima:", "iendane na mdokezo", ["isahau mdokezo", "iwe bila mwisho", "iwe wimbo"]), ("t", "Mdokezo unaweza kuwa wa mwanzo.", True)]),
 dict(name="Vivumishi vya Sifa na Viashiria",
  beats=[("Kivumishi cha sifa huonyesha sifa ya nomino: nzuri, refu, kubwa, dogo, hatari. Hubadilika kulingana na ngeli ya nomino. Mfano: kitabu kizuri, vitabu vizuri, mtoto mrefu, watoto warefu, jiko kubwa, majiko makubwa. Kifaa salama ni muhimu nyumbani.", "Vivumishi vya sifa", ["nzuri, refu, kubwa", "hubadilika kwa ngeli", "kitabu kizuri; vitabu vizuri", "mtoto mrefu; watoto warefu"]),
         ("Vivumishi vya kiashiria huonyesha nomino: huyu, huyo, yule (mtu); hiki, hicho, kile (kitu); huu, huo, ule; hili, hilo, lile; hizi, hizo, zile. Mfano: mtoto huyu, kisu hicho, jiko lile. Kimo cha karibu ni hu-; cha kati ni ho; cha mbali ni le.", "Vivumishi vya kiashiria", ["karibu: huyu, hiki, hili", "kati: huyo, hicho, hilo", "mbali: yule, kile, lile", "mtoto huyu, jiko lile"])],
  prac=[("match", "Kamilisha sentensi", [("Kisu ___ ni kikali (karibu)", "hiki"), ("Mtoto ___ yuko mbali", "yule"), ("Majiko ___ ni makubwa (kati)", "hayo"), ("Kitabu ___ ni kizuri (kati)", "hicho")]),
        ("sort", "Je, ni kivumishi cha sifa au cha kiashiria?", [("s", "Sifa"), ("k", "Kiashiria")], [("kizuri", "s"), ("huyu", "k"), ("mrefu", "s"), ("lile", "k"), ("hatari", "s"), ("zile", "k")])],
  rev=("tb", "Vivumishi vya sifa na viashiria hutumiwaje?", ["Aina", "Mifano"], [["Sifa", "kitabu kizuri, mtoto mrefu, jiko kubwa"], ["Kiashiria", "mtoto huyu, kisu hicho, jiko lile"]], True),
  ex=("Andika kivumishi kimoja cha kiashiria. (alama 1)", "Huyu."),
  quiz=[("m", "Kivumishi cha sifa ni:", "kizuri", ["huyu", "hicho", "lile"]), ("m", "Kivumishi cha kiashiria cha mbali ni:", "yule", ["huyu", "huyo", "hiki"]), ("t", "Vivumishi hubadilika kulingana na ngeli.", True)]),
]
GAME = [("Hali ya kuwa salama", "usalama"), ("Lengo kuu la mwandishi", "dhamira"), ("Yaliyomo katika kazi ya fasihi", "maudhui"), ("Kueleza maana iliyofichika", "kufasiri")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
