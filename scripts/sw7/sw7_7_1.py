"""Kiswahili Gredi ya 7: Mada 7 Kuhudumia Jamii Shuleni"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "7-1", "Kuhudumia Jamii Shuleni"
KIQ = ["Unasikilizaje kwa ufahamu?", "Ufupisho ni nini na unafanywaje?", "Unaandikaje insha ya maelezo kwa msamiati ufaao?", "Vitenzi vishirikishi ni vipi?"]
OUT = [("a", "Kutambua ujumbe, kueleza msamiati na kufasiri katika ufahamu wa kusikiliza"), ("b", "Kueleza maana ya ufupisho na kufupisha kifungu kwa usahihi"), ("c", "Kutumia msamiati ufaao kuandika insha ya maelezo"), ("d", "Kutambua na kutumia vitenzi vishirikishi katika matini")]
GLOSS = [("Huduma kwa jamii", "Kusaidia wengine bila malipo."), ("Ufupisho", "Kupunguza kifungu hadi mambo makuu kwa maneno machache."), ("Habari kuu", "Wazo muhimu zaidi katika aya."), ("Kielezi", "Neno linaloeleza jinsi, wakati au mahali kitendo kilipofanyika."), ("Kitenzi kishirikishi", "Kitenzi kinachoonyesha uwepo au hali ya kitu, kama ni na si."), ("Insha ya maelezo", "Insha inayoeleza mtu, kitu, mahali au tukio.")]

T = [
 dict(name="Kusikiliza kwa Ufahamu",
  beats=[("Katika kusikiliza kwa ufahamu, sikiliza matini inayosomwa na mwalimu au inayochezwa kwenye kifaa cha kidijitali. Tambua ujumbe wake mkuu, kama umuhimu wa kuwahudumia wazee na wagonjwa shuleni na mtaani.", "Kutambua ujumbe", ["sikiliza kwa makini", "tambua ujumbe mkuu", "andika vidokezo", "mfano: kuhudumia wazee"]),
         ("Eleza maana ya msamiati ulioutambua katika matini. Fasiri ujumbe kwa maneno yako, ukieleza kauli au sentensi zilizotumiwa. Mfano: Kujitolea ni kutoa huduma kwa hiari. Jibu maswali ya ufahamu.", "Msamiati na ufasiri", ["eleza maana ya msamiati", "fasiri kauli", "tumia maneno yako", "jibu maswali"])],
  prac=[("match", "Unganisha neno na maana yake", [("Kujitolea", "Kutoa huduma kwa hiari"), ("Jamii", "Kundi la watu wanaoishi pamoja"), ("Huduma", "Msaada unaotolewa kwa wengine"), ("Mhitaji", "Mtu mwenye uhitaji wa msaada")]),
        ("act", "Sikiliza na ujibu", "Sikiliza habari fupi kuhusu huduma kwa jamii kisha ujibu maswali matatu.", ["Sikiliza kwa makini.", "Andika vidokezo.", "Jibu maswali.", "Linganisha majibu."])],
  rev=("ul", "Unasikilizaje kwa ufahamu?", ["<b>Tambua</b> ujumbe mkuu.", "Eleza <b>maana</b> ya msamiati.", "<b>Fasiri</b> kauli kwa maneno yako."], True),
  ex=("Taja jambo moja la kufanya unaposikiliza kwa ufahamu. (alama 1)", "Kuandika vidokezo."),
  quiz=[("m", "Kujitolea ni kutoa huduma kwa:", "hiari", ["lazima", "malipo makubwa", "hasira"]), ("m", "Kusikiliza kwa ufahamu hutuwezesha:", "kutambua ujumbe", ["kupoteza habari", "kusahau", "kuondoka"]), ("t", "Tunaweza kuandika vidokezo tunaposikiliza.", True)]),
 dict(name="Ufupisho",
  beats=[("Ufupisho ni kupunguza kifungu kuwa mambo makuu kwa maneno machache bila kupoteza ujumbe. Husaidia kuokoa muda. Kila aya ina habari kuu moja. Tambua habari kuu ya kila aya, kwa mfano kuhusu huduma za usafi shuleni.", "Maana na habari kuu", ["kupunguza kifungu", "mambo makuu tu", "habari kuu ya kila aya", "bila kupoteza ujumbe"]),
         ("Eleza habari kuu ya kila aya kwa sentensi moja. Panga sentensi hizo kwa mpangilio ule ule wa kifungu. Usinakili sentensi za kifungu, tumia maneno yako, na usiongeze mawazo yako.", "Hatua za kufupisha", ["soma kifungu chote", "sentensi moja kwa aya", "mpangilio ule ule", "usinakili wala kuongeza"])],
  prac=[("order", "Panga hatua za kufupisha kifungu", ["Soma kifungu chote", "Tambua habari kuu ya kila aya", "Andika sentensi moja kwa kila aya", "Panga sentensi kwa mpangilio", "Soma na uhakikishe ujumbe haujapotea"]),
        ("sort", "Je, kitendo hiki kinafaa katika ufupisho?", [("n", "Kinafaa"), ("h", "Hakifai")], [("Kutumia maneno yako", "n"), ("Kunakili aya nzima", "h"), ("Kuandika habari kuu", "n"), ("Kuongeza mawazo yako", "h")])],
  rev=("ul", "Ufupisho ni nini na unafanywaje?", ["Ni kupunguza kifungu kuwa <b>mambo makuu</b>.", "Andika <b>sentensi moja</b> kwa kila aya.", "Tumia <b>maneno yako</b> bila kuongeza mawazo."], True),
  ex=("Ufupisho ni nini? (alama 2)", "Kupunguza kifungu kuwa mambo makuu kwa maneno machache."),
  quiz=[("m", "Katika ufupisho tunaandika:", "mambo makuu", ["kila neno", "mawazo mapya", "majina tu"]), ("m", "Kila aya ina habari kuu:", "moja", ["kumi", "hamna", "mia"]), ("t", "Katika ufupisho hatunakili aya nzima.", True)]),
 dict(name="Insha za Kubuni: Maelezo",
  beats=[("Insha ya maelezo huelezea mtu, kitu, mahali au tukio kwa undani. Mfano: kueleza mwanafunzi hodari wa huduma kwa jamii. Msamiati ufaao, kama vivumishi na vielezi, humsaidia msomaji kupata picha kamili akilini.", "Maana ya insha ya maelezo", ["huelezea kwa undani", "mtu, kitu, mahali, tukio", "tumia vivumishi", "tumia vielezi"]),
         ("Tambua msamiati ufaao katika maelezo. Mifano ya vivumishi ni mkarimu, mchangamfu na mwenye bidii. Mifano ya vielezi ni kwa haraka, polepole na kwa makini. Mfano: Neema husaidia wagonjwa kwa upole na kwa moyo mkunjufu.", "Msamiati ufaao", ["mkarimu, mchangamfu", "mwenye bidii", "kwa haraka, polepole", "kwa makini"])],
  prac=[("sort", "Je, neno hili ni kivumishi au kielezi?", [("v", "Kivumishi"), ("k", "Kielezi")], [("mkarimu", "v"), ("polepole", "k"), ("mchangamfu", "v"), ("kwa makini", "k"), ("mwenye bidii", "v"), ("kwa haraka", "k")]),
        ("act", "Andika maelezo", "Andika aya moja ukieleza mwanafunzi anayehudumia jamii shuleni.", ["Taja jina na sifa tatu.", "Tumia vielezi viwili.", "Eleza kazi anayofanya.", "Msomee mwenzako."])],
  rev=("ul", "Unaandikaje insha ya maelezo kwa msamiati ufaao?", ["Tumia <b>vivumishi</b> kueleza sifa.", "Tumia <b>vielezi</b> kueleza jinsi.", "Eleza kwa <b>undani</b> kwa mpangilio."], True),
  ex=("Taja kivumishi kimoja na kielezi kimoja. (alama 2)", "Mkarimu; polepole."),
  quiz=[("m", "Kivumishi ni:", "mkarimu", ["polepole", "kwa haraka", "kwa makini"]), ("m", "Kielezi ni:", "kwa makini", ["mkarimu", "mchangamfu", "mwenye bidii"]), ("t", "Insha ya maelezo huelezea kwa undani.", True)]),
 dict(name="Vitenzi Vishirikishi",
  beats=[("Vitenzi vishirikishi huonyesha hali au uwepo wa kitu. Kishirikishi kikamilifu ni ni: Mimi ni mwanafunzi. Kishirikishi cha kukanusha ni si: Yeye si mgonjwa. Yu hutumika kwa mtu mmoja: Yu hapa. Hii inatumika katika sentensi za kuhudumia jamii.", "ni, si na yu", ["ni - kuthibitisha", "si - kukanusha", "yu - mtu mmoja", "Mimi ni mwanafunzi"]),
         ("Vishirikishi vya kusisitiza huanza na ndi-: ndiye (mtu), ndio (vitu), ndicho (kitu), ndipo (mahali). Mfano: Yeye ndiye kiongozi wetu. Hapa ndipo tunapofagia. Tambua na utunge sentensi zenye vishirikishi hivi.", "Vishirikishi vya ndi-", ["ndiye - mtu", "ndio - vitu", "ndicho - kitu", "ndipo - mahali"])],
  prac=[("sort", "Je, kishirikishi hiki hukanusha au huthibitisha?", [("t", "Huthibitisha"), ("k", "Hukanusha")], [("ni", "t"), ("si", "k"), ("ndiye", "t"), ("ndipo", "t")]),
        ("match", "Kamilisha sentensi kwa kishirikishi", [("Yeye ___ kiongozi wetu (kusisitiza mtu)", "ndiye"), ("Hapa ___ tunapofagia (mahali)", "ndipo"), ("Mimi ___ mwanafunzi", "ni"), ("Wao ___ wagonjwa (kukanusha)", "si")])],
  rev=("tb", "Vitenzi vishirikishi ni vipi?", ["Kishirikishi", "Mfano"], [["ni", "Mimi ni mwanafunzi"], ["si", "Yeye si mgonjwa"], ["ndiye", "Yeye ndiye kiongozi wetu"], ["ndipo", "Hapa ndipo tunapofagia"]], True),
  ex=("Andika sentensi moja yenye kishirikishi si. (alama 1)", "Yeye si mgonjwa."),
  quiz=[("m", "Kishirikishi cha kukanusha ni:", "si", ["ni", "ndiye", "ndipo"]), ("m", "Kishirikishi cha mahali ni:", "ndipo", ["ndiye", "si", "yu"]), ("t", "Ndiye hutumika kwa mtu.", True)]),
]
GAME = [("Kupunguza kifungu kuwa mambo makuu", "ufupisho"), ("Kutoa huduma kwa hiari", "kujitolea"), ("Neno linalosifu nomino", "kivumishi"), ("Kishirikishi cha kukanusha", "si")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
