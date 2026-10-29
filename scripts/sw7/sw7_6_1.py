"""Kiswahili Gredi ya 7: Mada 6 Usalama Shuleni"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "6-1", "Usalama Shuleni"
KIQ = ["Unasikilizaje ili kufasiri habari?", "Maudhui na dhamira ni nini katika fasihi?", "Unaandikaje kisa kutokana na picha?", "Vitenzi vikuu na vitenzi visaidizi ni vipi?"]
OUT = [("a", "Kueleza, kufasiri na kutabiri habari katika matini ya kusikiliza"), ("b", "Kueleza maana ya maudhui na dhamira na kuyatambua katika novela"), ("c", "Kuandika kisa chenye anwani na maelezo dhahiri kutokana na picha"), ("d", "Kutambua na kutumia vitenzi vikuu na vitenzi visaidizi")]
GLOSS = [("Usalama", "Hali ya kuwa salama bila hatari."), ("Kufasiri", "Kueleza maana ya habari uliyosikia au kusoma."), ("Maudhui", "Mambo yanayozungumziwa katika kazi ya fasihi."), ("Dhamira", "Lengo au ujumbe mkuu wa mwandishi."), ("Kitenzi kikuu", "Kitenzi kinachobeba maana kuu ya sentensi."), ("Kitenzi kisaidizi", "Kitenzi kinachomsaidia kikuu kutoa maana kamili.")]

T = [
 dict(name="Kusikiliza kwa Kufasiri",
  beats=[("Kufasiri ni kueleza maana ya habari uliyosikiliza. Sikiliza matini kuhusu usalama shuleni, kama kuvuka barabara kwa uangalifu na kutoka darasani kwa utaratibu wakati wa moto. Eleza masuala yanayozungumziwa kwa usahihi.", "Kufasiri habari", ["sikiliza matini", "eleza masuala makuu", "kuwa sahihi", "fasiri ujumbe"]),
         ("Eleza maana ya msamiati kama ulivyotumika katika matini. Tabiri kitakachotokea kwa kutumia vidokezo kama picha, kichwa cha habari na toni ya mzungumzaji. Mfano: Mwalimu akipiga kengele ya hatari, tabiri kuwa wanafunzi watatoka darasani.", "Msamiati na utabiri", ["maana kimuktadha", "tumia vidokezo", "kichwa na toni", "tabiri kitakachotokea"])],
  prac=[("match", "Unganisha neno na maana yake", [("Hatari", "Kitu kinachoweza kuleta madhara"), ("Tahadhari", "Kuchukua hadhari mapema"), ("Kengele", "Kifaa cha kutoa ishara kwa sauti"), ("Kutabiri", "Kusema kitakachotokea")]),
        ("act", "Sikiliza na ufasiri", "Sikiliza habari fupi ya usalama kisha ueleze masuala yake matatu.", ["Sikiliza kwa makini.", "Andika masuala matatu.", "Eleza maana ya neno moja.", "Tabiri kitakachofuata."])],
  rev=("ul", "Unasikilizaje ili kufasiri habari?", ["Sikiliza <b>masuala makuu</b>.", "Eleza maana ya <b>msamiati</b>.", "<b>Tabiri</b> kwa kutumia vidokezo."], True),
  ex=("Kufasiri ni nini? (alama 1)", "Kueleza maana ya habari uliyosikia."),
  quiz=[("m", "Kufasiri ni kueleza:", "maana ya habari", ["jina la mtu", "umri wa mtu", "bei ya kitu"]), ("m", "Vidokezo vya kutabiri ni pamoja na:", "kichwa cha habari", ["rangi ya kalamu", "umbo la darasa", "kelele za nje"]), ("t", "Tunaweza kutabiri kitakachotokea kwa kutumia vidokezo.", True)]),
 dict(name="Kusoma kwa Kina: Maudhui na Dhamira",
  beats=[("Maudhui ni mambo yanayozungumziwa katika kazi ya fasihi, kama usalama, urafiki, uaminifu na ujasiri. Katika novela, maudhui hujitokeza kupitia matukio na mazungumzo ya wahusika. Tambua maudhui mbalimbali katika novela uliyoteuliwa na mwalimu.", "Maudhui", ["mambo yanayozungumziwa", "usalama, urafiki", "uaminifu, ujasiri", "kupitia matukio"]),
         ("Dhamira ni lengo kuu la mwandishi, yaani ujumbe anaotaka kuufikisha. Mfano: dhamira ya kisa cha moto shuleni ni kuwafunza watu kuchukua tahadhari. Jadili maudhui na dhamira, kisha uandike muhtasari wa uchambuzi wako.", "Dhamira", ["lengo kuu la mwandishi", "ujumbe anaotaka kufikisha", "mfano: kuchukua tahadhari", "andika muhtasari"])],
  prac=[("sort", "Je, hili ni maudhui au dhamira?", [("m", "Maudhui"), ("d", "Dhamira")], [("Usalama shuleni", "m"), ("Kuwafunza watu kuchukua tahadhari", "d"), ("Urafiki", "m"), ("Kuhimiza ujasiri na uaminifu", "d")]),
        ("act", "Jadili novela", "Jadili maudhui mawili na dhamira moja ya novela uliyosoma.", ["Taja maudhui mawili.", "Eleza dhamira.", "Andika muhtasari.", "Wasilisha darasani."])],
  rev=("tb", "Maudhui na dhamira ni nini katika fasihi?", ["Dhana", "Maana"], [["Maudhui", "Mambo yanayozungumziwa katika kazi ya fasihi"], ["Dhamira", "Lengo au ujumbe mkuu wa mwandishi"]], True),
  ex=("Taja tofauti kati ya maudhui na dhamira. (alama 2)", "Maudhui ni mambo yanayozungumziwa, dhamira ni lengo la mwandishi."),
  quiz=[("m", "Lengo kuu la mwandishi ni:", "dhamira", ["mandhari", "kichwa", "jalada"]), ("m", "Maudhui ni:", "mambo yanayozungumziwa", ["majina ya wahusika", "idadi ya kurasa", "bei ya kitabu"]), ("t", "Dhamira ni ujumbe anaotaka mwandishi kufikisha.", True)]),
 dict(name="Insha za Kubuni: Picha",
  beats=[("Insha ya picha hutungwa kutokana na picha uliyopewa. Tazama picha kwa makini, kama wanafunzi wakivuka barabara na polisi wa trafiki. Buni anwani inayooana na kisa utakachosimulia. Mfano wa anwani: Usalama Barabarani.", "Anwani kutoka kwa picha", ["tazama picha kwa makini", "taja yaliyo kwenye picha", "buni anwani inayooana", "Usalama Barabarani"]),
         ("Toa maelezo dhahiri kuhusu matukio yaliyo kwenye picha. Andika kisa chenye mwanzo, kati na mwisho, ukitumia maelezo hayo. Mfano: Wanafunzi walingoja polisi awape ishara ya kuvuka. Kila mmoja alivuka kwa utaratibu.", "Kuandika kisa", ["maelezo dhahiri", "mwanzo, kati, mwisho", "tumia vitu vilivyo picha", "malizia kwa fundisho"])],
  prac=[("order", "Panga hatua za kuandika insha ya picha", ["Tazama picha kwa makini", "Taja yaliyo kwenye picha", "Buni anwani", "Andika kisa chenye mwanzo, kati na mwisho", "Soma na urekebishe"]),
        ("act", "Andika kutoka kwa picha", "Chora au fikiria picha ya wanafunzi wakivuka barabara kisha uandike kisa kifupi.", ["Eleza picha.", "Buni anwani.", "Andika aya mbili.", "Msomee mwenzako."])],
  rev=("ol", "Unaandikaje kisa kutokana na picha?", ["Tazama picha kwa makini", "Buni anwani inayooana", "Toa maelezo dhahiri ya matukio", "Andika kisa kamili"]),
  ex=("Anwani ya insha ya picha huundwa vipi? (alama 1)", "Huundwa ikilingana na kisa kilicho kwenye picha."),
  quiz=[("m", "Insha ya picha huandikwa kutokana na:", "picha uliyopewa", ["wimbo", "kitendawili", "ramani ya dunia"]), ("m", "Anwani ya insha inapaswa:", "kuooana na kisa", ["kuwa ndefu mno", "kutokuwepo", "kutohusu kisa"]), ("t", "Kisa kinapaswa kuwa na mwanzo, kati na mwisho.", True)]),
 dict(name="Vitenzi Vikuu na Vitenzi Visaidizi",
  beats=[("Kitenzi kikuu hubeba maana kuu ya sentensi, kama anacheka, tulikimbia na wanasoma. Kitenzi kisaidizi hakitoshi peke yake, humsaidia kikuu kutoa maana kamili. Mifano ya visaidizi ni kuwa, bidi na wahi.", "Vikuu na visaidizi", ["kikuu hubeba maana", "kisaidizi humsaidia kikuu", "visaidizi: kuwa, bidi, wahi", "mfano: walikuwa wakicheza"]),
         ("Mifano: Wanafunzi walikuwa wakicheza uwanjani (walikuwa ni kisaidizi, wakicheza ni kikuu). Imebidi tutoke darasani. Tulikuwa tukisoma kuhusu usalama. Tambua kikuu na kisaidizi katika sentensi kisha utunge sentensi zako.", "Kutambua vitenzi", ["walikuwa - kisaidizi", "wakicheza - kikuu", "imebidi - kisaidizi", "tunga sentensi zako"])],
  prac=[("sort", "Je, kitenzi hiki ni kikuu au kisaidizi?", [("k", "Kikuu"), ("s", "Kisaidizi")], [("walikuwa", "s"), ("wakicheza", "k"), ("alikuwa", "s"), ("akisoma", "k"), ("imebidi", "s"), ("tutoke", "k")]),
        ("match", "Unganisha sentensi na kitenzi kikuu chake", [("Walikuwa wakicheza uwanjani", "wakicheza"), ("Tulikuwa tukisoma", "tukisoma"), ("Alikuwa akiimba", "akiimba"), ("Mwalimu alikuwa akifundisha", "akifundisha")])],
  rev=("tb", "Vitenzi vikuu na vitenzi visaidizi ni vipi?", ["Aina", "Maelezo na mfano"], [["Kitenzi kikuu", "Hubeba maana kuu: wakicheza"], ["Kitenzi kisaidizi", "Humsaidia kikuu: walikuwa"]], True),
  ex=("Taja kitenzi kikuu: Alikuwa akiimba. (alama 1)", "Akiimba."),
  quiz=[("m", "Kitenzi kisaidizi ni:", "walikuwa", ["wakicheza", "akiimba", "tukisoma"]), ("m", "Kitenzi kikuu hubeba:", "maana kuu", ["rangi", "jina la mtu", "alama ya kikomo"]), ("t", "Kitenzi kisaidizi humsaidia kikuu.", True)]),
]
GAME = [("Kueleza maana ya habari", "kufasiri"), ("Mambo yanayozungumziwa katika fasihi", "maudhui"), ("Lengo kuu la mwandishi", "dhamira"), ("Kitenzi kinachobeba maana kuu", "kikuu")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
