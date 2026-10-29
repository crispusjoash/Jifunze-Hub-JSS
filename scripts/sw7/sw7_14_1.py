"""Kiswahili Gredi ya 7: Mada 14 Matumizi ya Pesa"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "14-1", "Matumizi ya Pesa"
KIQ = ["Lugha katika nyimbo ina sifa zipi?", "Kifungu cha mjadala kinasomwaje?", "Insha ya maelekezo hupangwaje?", "Ukubwa wa nomino huonyeshwaje?"]
OUT = [("a", "Kutambua na kueleza lugha inayotumiwa katika nyimbo"), ("b", "Kudondoa habari, kueleza msamiati na kuchambua mitazamo katika kifungu cha mjadala"), ("c", "Kuandika insha ya maelekezo kwa hatua zilizopangwa"), ("d", "Kutambua na kutumia ukubwa wa nomino katika matini")]
GLOSS = [("Akiba", "Pesa zilizowekwa kando kwa matumizi ya baadaye."), ("Bajeti", "Mpango wa jinsi pesa zitakavyotumika."), ("Mjadala", "Mazungumzo ya kutoa hoja za kuunga au kupinga jambo."), ("Mtazamo", "Msimamo au maoni kuhusu jambo."), ("Ukubwa wa nomino", "Kuonyesha nomino ndogo au kubwa, kama kisanduku na jisanduku."), ("Takriri", "Marudio ya maneno au sauti katika wimbo.")]

T = [
 dict(name="Lugha katika Nyimbo",
  beats=[("Nyimbo hutumia lugha ya kisanaa. Hutumia maneno machache, mdundo na mizani, na tamathali za usemi kama tashbihi na sitiari. Lugha huwa ya kuvutia na rahisi kukumbukwa. Mfano ni wimbo kuhusu kuweka akiba.", "Lugha ya kisanaa", ["maneno machache", "mdundo na mizani", "tashbihi na sitiari", "hukumbukwa kwa urahisi"]),
         ("Takriri ni marudio ya neno au mstari, kama Weka akiba, weka akiba. Marudio husisitiza ujumbe. Nyimbo pia hutumia vihisishi na methali. Soma au imba wimbo kisha utaje lugha iliyotumika: takriri, tamathali na methali.", "Takriri na methali", ["takriri ni marudio", "husisitiza ujumbe", "vihisishi", "methali na tamathali"])],
  prac=[("sort", "Je, kipengele hiki ni cha lugha ya nyimbo au la?", [("n", "Ni lugha ya nyimbo"), ("h", "Si ya nyimbo")], [("Takriri", "n"), ("Aya ndefu za maelezo", "h"), ("Tashbihi", "n"), ("Orodha ya majina bila mdundo", "h")]),
        ("act", "Chambua lugha", "Chukua wimbo wa akiba kisha utaje mfano mmoja wa takriri na mmoja wa tashbihi.", ["Imba wimbo.", "Tafuta takriri.", "Tafuta tamathali.", "Eleza kwa nini zinavutia."])],
  rev=("ul", "Lugha katika nyimbo ina sifa zipi?", ["Ina <b>mdundo</b> na maneno machache.", "Hutumia <b>tamathali</b> za usemi.", "Hutumia <b>takriri</b> kusisitiza ujumbe."], True),
  ex=("Takriri ni nini? (alama 1)", "Marudio ya neno au mstari."),
  quiz=[("m", "Marudio ya maneno katika wimbo huitwa:", "takriri", ["kikomo", "kiulizi", "mabano"]), ("m", "Lugha ya nyimbo huwa na:", "mdundo", ["jedwali", "ramani", "hesabu"]), ("t", "Takriri husisitiza ujumbe.", True)]),
 dict(name="Kusoma kwa Ufahamu: Kifungu cha Mjadala",
  beats=[("Kifungu cha mjadala hutoa pande mbili za jambo: hoja za kuunga na hoja za kupinga. Mfano ni mjadala kuhusu kutumia pesa kununua vitu vya anasa au kuweka akiba. Soma kifungu chote na utambue mitazamo ya pande zote.", "Kifungu cha mjadala", ["pande mbili za jambo", "hoja za kuunga", "hoja za kupinga", "tambua mitazamo"]),
         ("Dondoa habari mahususi, tambua msamiati mpya kuhusu pesa kama bajeti, faida na hasara, na uueleze kimuktadha au kwa kutumia kamusi. Andika habari za kifungu kwa ufupi, kisha ueleze mtazamo wako kwa sababu.", "Msamiati na mitazamo", ["dondoa habari", "bajeti, faida, hasara", "andika kwa ufupi", "eleza mtazamo wako"])],
  prac=[("sort", "Je, hoja hii inaunga au inapinga kuweka akiba?", [("u", "Inaunga"), ("p", "Inapinga")], [("Akiba hutusaidia wakati wa dharura", "u"), ("Pesa ni za kutumia zote mara moja", "p"), ("Akiba huleta mipango ya baadaye", "u"), ("Kuweka akiba ni kupoteza pesa", "p")]),
        ("match", "Unganisha neno na maana yake", [("Bajeti", "Mpango wa matumizi ya pesa"), ("Faida", "Kinachopatikana zaidi ya gharama"), ("Hasara", "Kupoteza pesa"), ("Anasa", "Matumizi ya kifahari yasiyo ya lazima")])],
  rev=("ul", "Kifungu cha mjadala kinasomwaje?", ["Soma <b>pande</b> zote mbili.", "Dondoa <b>hoja</b> za kuunga na kupinga.", "Eleza <b>mtazamo</b> wako kwa sababu."], True),
  ex=("Kifungu cha mjadala kina pande ngapi za hoja? (alama 1)", "Pande mbili."),
  quiz=[("m", "Kifungu cha mjadala kina hoja za:", "kuunga na kupinga", ["kuimba tu", "kuchora tu", "kuhesabu tu"]), ("m", "Bajeti ni:", "mpango wa matumizi ya pesa", ["wimbo", "kitabu", "mchezo"]), ("t", "Tunaweza kueleza mtazamo wetu kwa sababu.", True)]),
 dict(name="Insha ya Maelekezo",
  beats=[("Insha ya maelekezo hueleza jinsi ya kufanya jambo kwa hatua zilizopangwa. Mfano: Jinsi ya kutengeneza bajeti au jinsi ya kuweka akiba. Anza na anwani, utangulizi mfupi, orodha ya vitu vinavyohitajika, hatua na hitimisho.", "Muundo", ["anwani", "utangulizi mfupi", "vitu vinavyohitajika", "hatua na hitimisho"]),
         ("Hatua huandikwa kwa mpangilio kwa kutumia viunganishi: kwanza, kisha, halafu, baadaye, mwishowe. Tumia vitenzi vya amri: andika, weka, hesabu. Mfano: Kwanza, andika kiasi cha pesa ulichonacho. Kisha, orodhesha matumizi muhimu.", "Hatua", ["viunganishi vya mpangilio", "vitenzi vya amri", "kwanza, kisha, mwishowe", "hatua moja kwa wakati"])],
  prac=[("order", "Panga hatua za kutengeneza bajeti", ["Andika kiasi cha pesa ulichonacho", "Orodhesha matumizi muhimu", "Gawa pesa kwa kila matumizi", "Weka kiasi cha akiba", "Fuatilia matumizi yako"]),
        ("act", "Andika maelekezo", "Andika hatua tano za kuweka akiba katika kibubu.", ["Andika anwani.", "Andika hatua tano.", "Tumia viunganishi.", "Msomee mwenzako."])],
  rev=("ol", "Insha ya maelekezo hupangwaje?", ["Anwani na utangulizi", "Vitu vinavyohitajika", "Hatua kwa mpangilio", "Hitimisho"]),
  ex=("Taja viunganishi viwili vya hatua. (alama 2)", "Kwanza na kisha."),
  quiz=[("m", "Hatua huanza na kiunganishi:", "kwanza", ["mwishowe", "baadaye", "ingawa"]), ("m", "Vitenzi vya amri ni kama:", "andika, weka", ["alikuwa, atakuwa", "wangeandika", "nzuri sana"]), ("t", "Insha ya maelekezo ina hatua zilizopangwa.", True)]),
 dict(name="Ukubwa wa Nomino",
  beats=[("Ukubwa wa nomino huonyesha nomino ndogo au kubwa. Hali ya udogo hutumia ki- au kiji-: mtoto - kitoto, nyumba - kijumba, mti - kijiti, sanduku - kisanduku, kikapu - kijikapu. Mfano: Kisanduku cha akiba kimejaa.", "Udogo", ["mtoto - kitoto", "nyumba - kijumba", "mti - kijiti", "sanduku - kisanduku"]),
         ("Hali ya ukubwa hutumia ji- au ma-: nyumba - jumba, mti - jiti, sanduku - jisanduku, kikapu - jikapu. Mfano: Jumba kubwa lilijengwa kwa pesa nyingi. Badilisha nomino kuwa ndogo au kubwa, kisha ufanye upatanisho wa kisarufi.", "Ukubwa", ["nyumba - jumba", "mti - jiti", "sanduku - jisanduku", "kikapu - jikapu"])],
  prac=[("match", "Badilisha nomino iwe ndogo", [("Nyumba", "Kijumba"), ("Mti", "Kijiti"), ("Sanduku", "Kisanduku"), ("Mtoto", "Kitoto")]),
        ("sort", "Je, nomino hii ni ya udogo au ukubwa?", [("d", "Udogo"), ("k", "Ukubwa")], [("kijumba", "d"), ("jumba", "k"), ("kijiti", "d"), ("jiti", "k")])],
  rev=("tb", "Ukubwa wa nomino huonyeshwaje?", ["Hali", "Mfano"], [["Udogo (ki-, kiji-)", "nyumba - kijumba"], ["Ukubwa (ji-)", "nyumba - jumba"]], True),
  ex=("Andika udogo wa: mti. (alama 1)", "Kijiti."),
  quiz=[("m", "Udogo wa nyumba ni:", "kijumba", ["jumba", "nyumbani", "wanyumba"]), ("m", "Ukubwa wa sanduku ni:", "jisanduku", ["kisanduku", "visanduku", "msanduku"]), ("t", "Kiambishi ki- huonyesha udogo.", True)]),
]
GAME = [("Pesa zilizowekwa kando", "akiba"), ("Mpango wa matumizi ya pesa", "bajeti"), ("Marudio ya maneno katika wimbo", "takriri"), ("Udogo wa nyumba", "kijumba")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
