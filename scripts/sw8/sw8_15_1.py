"""Kiswahili Gredi ya 8: Mada 15 Maadili ya Kijamii"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "15-1", "Maadili ya Kijamii"
KIQ = ["Usikilizaji husishi ni nini?", "Ufupisho huandikwaje?", "Baruapepe ya kiofisi huandikwaje?", "Usemi halisi hubadilishwaje kuwa usemi wa taarifa?"]
OUT = [("a", "Kusikiliza kwa kuhusisha taarifa na maadili ya kijamii"), ("b", "Kuandika ufupisho wa kifungu"), ("c", "Kuandika baruapepe ya kiofisi"), ("d", "Kubadilisha usemi halisi kuwa usemi wa taarifa")]
GLOSS = [("Maadili ya kijamii", "Tabia njema zinazokubalika katika jamii, kama uaminifu, heshima na ukarimu."), ("Usikilizaji husishi", "Kusikiliza huku ukihusisha ulichosikia na maisha yako na jamii."), ("Ufupisho", "Muhtasari wa kifungu unaobeba mawazo makuu kwa maneno machache."), ("Baruapepe", "Barua inayotumwa kwa njia ya mtandao."), ("Usemi halisi", "Maneno ya mtu yananukuliwa kama yalivyosemwa."),
         ("Usemi wa taarifa", "Maneno ya mtu yanasimuliwa na mtu mwingine bila kunukuu."), ("Uaminifu", "Tabia ya kusema ukweli na kutenda kwa haki."), ("Nidhamu", "Kufuata taratibu na kanuni.")]

T = [
 dict(name="Usikilizaji Husishi",
  beats=[("Usikilizaji husishi ni kusikiliza huku ukihusisha ulichosikia na maisha yako na jamii. Unaposikiliza hadithi au habari kuhusu maadili kama uaminifu, heshima, ukarimu na nidhamu, jiulize: Funzo hili linanihusu vipi? Nitalitumiaje?", "Kuhusisha", ["sikiliza kwa makini", "taja funzo", "lihusishe na maisha yako", "lihusishe na jamii"]),
         ("Hatua: sikiliza, andika mambo makuu, taja maadili yaliyotajwa, yahusishe na tukio la kweli, kisha toa maoni. Mfano: Hadithi ilionyesha uaminifu wa mvulana aliyerudisha pochi. Nami nitarudisha kitu nitakachookota. Maadili ya kijamii hujenga jamii yenye amani.", "Hatua za usikilizaji husishi", ["sikiliza na uandike", "taja maadili", "yahusishe na maisha", "toa maoni"])],
  prac=[("sort", "Je, ni maadili mema au mabaya?", [("m", "Maadili mema"), ("b", "Maadili mabaya")], [("Uaminifu", "m"), ("Wizi", "b"), ("Heshima", "m"), ("Ukarimu", "m"), ("Kudanganya", "b")]),
        ("act", "Husisha", "Sikiliza hadithi fupi kisha uhusishe funzo lake na maisha yako.", ["Sikiliza hadithi.", "Andika funzo.", "Lihusishe na maisha yako.", "Toa maoni."])],
  rev=("ul", "Usikilizaji husishi ni nini?", ["Kusikiliza huku <b>unahusisha</b> na maisha na jamii.", "Kutaja <b>maadili</b>: uaminifu, heshima, ukarimu, nidhamu.", "Kutoa <b>maoni</b> kuhusu funzo."], True),
  ex=("Taja maadili mawili ya kijamii. (alama 2)", "Uaminifu na heshima."),
  quiz=[("m", "Maadili mema ni:", "uaminifu", ["wizi", "uongo", "kiburi"]), ("m", "Usikilizaji husishi ni kusikiliza na:", "kuhusisha na maisha", ["kulala", "kuimba", "kuondoka"]), ("t", "Maadili hujenga jamii yenye amani.", True)]),
 dict(name="Ufupisho",
  beats=[("Ufupisho ni muhtasari wa kifungu unaobeba mawazo makuu kwa maneno machache, kwa kawaida theluthi ya kifungu. Hatua: soma kifungu mara mbili, pigia mstari mawazo makuu, andika mawazo hayo kwa maneno yako, unganisha kwa sentensi kamili, na uhesabu maneno.", "Hatua za ufupisho", ["soma mara mbili", "pigia mstari mawazo makuu", "andika kwa maneno yako", "hesabu maneno"]),
         ("Katika ufupisho, usinakili sentensi nzima, usitumie mifano wala nukuu, usitoe maoni yako, na uhifadhi mpangilio wa mawazo. Tumia wakati uleule wa kifungu na ufupishe sentensi ndefu. Soma tena ufupisho kuhakikisha una maana kamili.", "Kanuni za ufupisho", ["usinakili sentensi nzima", "usitumie mifano", "usitoe maoni yako", "hifadhi mpangilio"])],
  prac=[("order", "Panga hatua za kuandika ufupisho", ["Soma kifungu mara mbili", "Pigia mstari mawazo makuu", "Andika mawazo kwa maneno yako", "Unganisha kwa sentensi kamili", "Hesabu maneno na usahihishe"]),
        ("sort", "Je, ni sahihi kufanya hivi katika ufupisho?", [("s", "Sahihi"), ("h", "Si sahihi")], [("Kuandika mawazo makuu", "s"), ("Kunakili sentensi nzima", "h"), ("Kutoa maoni yako", "h"), ("Kutumia maneno yako", "s")])],
  rev=("ul", "Ufupisho huandikwaje?", ["Soma, pigia mstari <b>mawazo makuu</b>, andika kwa <b>maneno yako</b>.", "Usinakili, usitumie <b>mifano</b>, usitoe <b>maoni</b>.", "Hifadhi <b>mpangilio</b> na uhesabu maneno."], True),
  ex=("Taja kanuni mbili za ufupisho. (alama 2)", "Usinakili sentensi nzima na usitumie mifano."),
  quiz=[("m", "Ufupisho ni:", "muhtasari wa kifungu", ["hadithi mpya", "wimbo", "ramani"]), ("m", "Katika ufupisho:", "andika kwa maneno yako", ["nakili kila kitu", "toa maoni yako", "tumia mifano mingi"]), ("t", "Ufupisho hubeba mawazo makuu.", True)]),
 dict(name="Baruapepe ya Kiofisi",
  beats=[("Baruapepe ya kiofisi ni barua rasmi inayotumwa kwa njia ya mtandao. Ina anwani ya mpokeaji (Kwa), nakala (Nakala), kichwa cha habari (Mada), salamu, mwili wa ujumbe, kimalizio, jina la mwandishi na wadhifa wake. Anwani ya mtumaji huonekana moja kwa moja.", "Sehemu za baruapepe", ["Kwa: anwani ya mpokeaji", "Nakala", "Mada: kichwa cha habari", "salamu, mwili, kimalizio"]),
         ("Tumia lugha rasmi na sentensi fupi. Anza na Mpendwa Mkurugenzi au Bwana/Bi, eleza lengo mara moja, toa maelezo muhimu na umalize kwa Wako mwaminifu na jina lako. Angalia makosa kabla ya kutuma. Usitumie vifupisho vya mazungumzo na emoji.", "Kuandika vizuri", ["salamu rasmi", "eleza lengo mara moja", "Wako mwaminifu na jina", "angalia makosa kabla ya kutuma"])],
  prac=[("order", "Panga sehemu za baruapepe ya kiofisi", ["Kwa (anwani ya mpokeaji)", "Mada", "Salamu", "Mwili wa ujumbe", "Kimalizio na jina"]),
        ("act", "Andika baruapepe", "Andika baruapepe kwa mwalimu mkuu kuomba ruhusa ya kuhudhuria mashindano.", ["Weka anwani na mada.", "Andika salamu.", "Eleza ombi lako.", "Maliza na jina lako."])],
  rev=("ul", "Baruapepe ya kiofisi huandikwaje?", ["<b>Kwa</b>, <b>Nakala</b> na <b>Mada</b> kwanza.", "Salamu rasmi, <b>mwili</b> mfupi wenye lengo wazi.", "<b>Kimalizio</b>: Wako mwaminifu, jina na wadhifa."], True),
  ex=("Taja sehemu tatu za baruapepe ya kiofisi. (alama 3)", "Kwa, Mada na mwili wa ujumbe."),
  quiz=[("m", "Mada ya baruapepe ni:", "kichwa cha habari", ["jina la mtumaji", "tarehe ya kuzaliwa", "ramani"]), ("m", "Kimalizio rasmi ni:", "Wako mwaminifu", ["Tuonane", "Kwaheri rafiki", "Wako akupendaye"]), ("t", "Baruapepe ya kiofisi hutumia lugha rasmi.", True)]),
 dict(name="Usemi Halisi na Usemi wa Taarifa",
  beats=[("Usemi halisi ni maneno ya mtu yananukuliwa kama yalivyosemwa, ndani ya alama za kumbusho: Mama alisema, Nitaweka akiba kila mwezi. Usemi wa taarifa ni maneno hayo yanasimuliwa bila alama: Mama alisema kwamba angeweka akiba kila mwezi.", "Usemi halisi na wa taarifa", ["halisi: alama za kumbusho", "taarifa: kwamba, bila alama", "Nitaweka → angeweka", "usemi wa mtu mwingine"]),
         ("Katika kubadilisha, tumia kwamba, badilisha viwakilishi (mimi → yeye) na wakati: wakati uliopo → uliopita (ninaweka → alikuwa akiweka), ujao → -nge- (nitaweka → angeweka). Mfano: Baba alisema, Ninafurahi. → Baba alisema kwamba alifurahi.", "Kubadilisha", ["tumia kwamba", "mimi → yeye", "nitaweka → angeweka", "ninafurahi → alifurahi"])],
  prac=[("match", "Badilisha usemi halisi kuwa wa taarifa", [("Nitaweka akiba", "Alisema angeweka akiba"), ("Ninafurahi", "Alisema alifurahi"), ("Nimeokoa pesa", "Alisema alikuwa ameokoa pesa"), ("Nitakwenda benki", "Alisema angeenda benki")]),
        ("sort", "Je, ni usemi halisi au wa taarifa?", [("h", "Halisi"), ("t", "Taarifa")], [("Alisema, Nitakuja kesho", "h"), ("Alisema kwamba angekuja kesho", "t"), ("Mwalimu alisema, Someni vizuri", "h"), ("Mwalimu alisema kwamba tusome vizuri", "t")])],
  rev=("tb", "Usemi halisi hubadilishwaje kuwa usemi wa taarifa?", ["Usemi halisi", "Usemi wa taarifa"], [["Nitaweka akiba", "Alisema angeweka akiba"], ["Ninafurahi", "Alisema alifurahi"], ["Tutakuja kesho", "Walisema wangekuja kesho"]], True),
  ex=("Badilisha: Alisema, Nitakuja. (alama 2)", "Alisema kwamba angekuja."),
  quiz=[("m", "Usemi halisi hutumia:", "alama za kumbusho", ["kwamba tu", "mabano", "mstari mrefu"]), ("m", "Usemi wa taarifa hutumia:", "kwamba", ["alama za kumbusho", "swali tu", "mshangao tu"]), ("t", "Katika usemi wa taarifa viwakilishi hubadilika.", True)]),
]
GAME = [("Tabia njema za jamii", "maadili ya kijamii"), ("Muhtasari wa kifungu", "ufupisho"), ("Barua ya mtandaoni", "baruapepe"), ("Tabia ya kusema ukweli", "uaminifu")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
