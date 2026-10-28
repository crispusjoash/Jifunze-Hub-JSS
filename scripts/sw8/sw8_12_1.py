"""Kiswahili Gredi ya 8: Mada 12 Magonjwa Yasiyoambukizwa"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "12-1", "Magonjwa Yasiyoambukizwa"
KIQ = ["Unazingatia nini unaposikiliza kwa makini?", "Unazingatia nini ili kusoma kwa ufasaha?", "Hotuba ya kutoa ufafanuzi huandikwaje?", "Sentensi changamano huundwaje?"]
OUT = [("a", "Kusikiliza kwa makini habari kuhusu magonjwa yasiyoambukizwa"), ("b", "Kusoma kwa ufasaha kifungu kuhusu afya"), ("c", "Kuandika hotuba ya kutoa ufafanuzi"), ("d", "Kutambua na kutunga sentensi changamano")]
GLOSS = [("Magonjwa yasiyoambukizwa", "Magonjwa yasiyopitishwa kutoka mtu hadi mtu, kama kisukari, shinikizo la damu na saratani."), ("Kisukari", "Ugonjwa wa kuwa na sukari nyingi mwilini."), ("Shinikizo la damu", "Hali ya damu kusukumwa kwa nguvu kupita kiasi kwenye mishipa."), ("Lishe bora", "Chakula chenye virutubisho vyote kwa kiasi kinachofaa."), ("Hotuba", "Mazungumzo rasmi ya mtu kwa hadhira."),
         ("Ufafanuzi", "Kueleza jambo kwa undani ili lieleweke."), ("Sentensi changamano", "Sentensi yenye kishazi huru na kishazi tegemezi."), ("Kinga", "Hatua za kuzuia ugonjwa.")]

T = [
 dict(name="Kusikiliza kwa Makini",
  beats=[("Kusikiliza kwa makini ni kutulia na kuelewa kinachosemwa. Tega sikio, mtazame msemaji, usikatize, andika mambo muhimu na uulize ukiwa na swali. Ukisikiliza habari kuhusu magonjwa yasiyoambukizwa, zingatia visababishi, dalili na njia za kujikinga.", "Kusikiliza kwa makini", ["tega sikio", "mtazame msemaji", "andika mambo muhimu", "visababishi, dalili, kinga"]),
         ("Magonjwa kama kisukari na shinikizo la damu mara nyingi hutokana na lishe mbaya, kukosa mazoezi na msongo wa mawazo. Kinga ni lishe bora, mazoezi, kulala vya kutosha na kuepuka sigara na pombe. Baada ya kusikiliza, rudia mambo makuu kwa maneno yako na ujibu maswali.", "Visababishi na kinga", ["lishe mbaya, kukosa mazoezi", "msongo wa mawazo", "lishe bora na mazoezi", "epuka sigara na pombe"])],
  prac=[("sort", "Je, ni kisababishi au kinga ya magonjwa yasiyoambukizwa?", [("s", "Kisababishi"), ("k", "Kinga")], [("Kula vyakula vyenye mafuta mengi", "s"), ("Kufanya mazoezi", "k"), ("Kuvuta sigara", "s"), ("Kula matunda na mboga", "k"), ("Kukosa usingizi", "s")]),
        ("act", "Sikiliza na ujibu", "Sikiliza habari kuhusu afya kisha ujibu maswali.", ["Sikiliza kwa makini.", "Andika mambo muhimu.", "Jibu maswali matatu.", "Linganisha majibu."])],
  rev=("ul", "Unazingatia nini unaposikiliza kwa makini?", ["<b>Tega sikio</b>, usikatize na uandike mambo muhimu.", "Zingatia <b>visababishi</b>, dalili na kinga.", "Rudia mambo makuu kwa maneno yako."], True),
  ex=("Taja kinga mbili za magonjwa yasiyoambukizwa. (alama 2)", "Lishe bora na mazoezi."),
  quiz=[("m", "Kisukari ni ugonjwa:", "usioambukizwa", ["unaoambukizwa kwa hewa", "wa mnyama pekee", "wa kuchekesha"]), ("m", "Kinga ni:", "mazoezi", ["sigara", "pombe", "kukosa usingizi"]), ("t", "Lishe bora hulinda mwili.", True)]),
 dict(name="Kusoma kwa Ufasaha",
  beats=[("Kusoma kwa ufasaha kunahitaji kasi ifaayo, matamshi sahihi, kiimbo na kuzingatia alama za uakifishaji. Unaposoma kifungu kuhusu afya, tamka maneno kama virutubisho, kisukari na shinikizo wazi, na usome sentensi kwa mtiririko.", "Ufasaha", ["kasi ifaayo", "matamshi sahihi", "kiimbo na hisia", "alama za uakifishaji"]),
         ("Fanya mazoezi: soma kifungu mara tatu, kwanza kwa utulivu, kisha kwa kasi ifaayo, kisha mbele ya mwenzako. Pima ufasaha kwa kuhesabu maneno unayosoma kwa dakika moja bila makosa. Boresha kwa kusoma kila siku.", "Mazoezi ya ufasaha", ["soma mara tatu", "pima maneno kwa dakika", "boresha kila siku", "soma mbele ya mwenzako"])],
  prac=[("order", "Panga hatua za kuboresha ufasaha", ["Soma kifungu kwa utulivu", "Soma kwa kasi ifaayo", "Soma mbele ya mwenzako", "Pima maneno kwa dakika", "Rudia kila siku"]),
        ("act", "Soma kwa sauti", "Soma kifungu kuhusu afya kwa ufasaha.", ["Soma kifungu mara mbili.", "Zingatia kiimbo.", "Soma mbele ya wenzako.", "Pokea maoni."])],
  rev=("ul", "Unazingatia nini ili kusoma kwa ufasaha?", ["<b>Kasi</b> ifaayo na <b>matamshi</b> sahihi.", "<b>Kiimbo</b> na hisia.", "Alama za <b>uakifishaji</b> na mazoezi kila siku."], True),
  ex=("Taja mambo mawili ya kusoma kwa ufasaha. (alama 2)", "Kasi ifaayo na matamshi sahihi."),
  quiz=[("m", "Ufasaha ni kusoma:", "kwa kasi na matamshi sahihi", ["kwa kunong'ona", "bila sauti", "kwa kukimbia"]), ("m", "Tunaboresha ufasaha kwa:", "mazoezi", ["kulala", "kuchora", "kuimba"]), ("t", "Kiimbo hutumiwa kuonyesha hisia.", True)]),
 dict(name="Insha za Kiuamilifu: Hotuba ya Kutoa Ufafanuzi",
  beats=[("Hotuba ya kutoa ufafanuzi inaeleza jambo kwa undani kwa hadhira. Ina salamu, utangulizi, ufafanuzi wenye hoja na mifano, hitimisho na shukrani. Mfano: Waheshimiwa wageni, leo nitafafanua kuhusu magonjwa yasiyoambukizwa.", "Sehemu za hotuba", ["salamu na utambulisho", "utangulizi wa mada", "ufafanuzi wenye mifano", "hitimisho na shukrani"]),
         ("Katika ufafanuzi, eleza maana ya jambo, visababishi, dalili na kinga, ukitumia mifano. Mfano: Kisukari ni ugonjwa wa sukari nyingi mwilini. Husababishwa na lishe mbaya. Dalili ni kiu na kukojoa mara kwa mara. Kinga ni mazoezi na lishe bora. Maliza kwa Asanteni kwa kunisikiliza.", "Kufafanua", ["maana ya jambo", "visababishi na dalili", "kinga", "Asanteni kwa kunisikiliza"])],
  prac=[("order", "Panga sehemu za hotuba", ["Salamu na utambulisho", "Utangulizi wa mada", "Ufafanuzi wenye mifano", "Hitimisho", "Shukrani"]),
        ("act", "Andika hotuba", "Andika hotuba ya kueleza kuhusu kisukari.", ["Andika salamu.", "Eleza maana na visababishi.", "Eleza kinga.", "Maliza kwa shukrani."])],
  rev=("ul", "Hotuba ya kutoa ufafanuzi huandikwaje?", ["<b>Salamu</b> na utangulizi.", "<b>Ufafanuzi</b>: maana, visababishi, dalili, kinga, mifano.", "<b>Hitimisho</b> na shukrani."], True),
  ex=("Taja sehemu tatu za hotuba. (alama 3)", "Salamu, ufafanuzi na shukrani."),
  quiz=[("m", "Ufafanuzi ni:", "kueleza jambo kwa undani", ["kuimba", "kuchora", "kuruka"]), ("m", "Hotuba humalizika kwa:", "shukrani", ["matusi", "wimbo", "malipo"]), ("t", "Mifano husaidia kufafanua.", True)]),
 dict(name="Aina za Sentensi: Sentensi Changamano",
  beats=[("Sentensi changamano ina kishazi huru na kishazi tegemezi. Kishazi huru kina maana kamili: Mgonjwa alipona. Kishazi tegemezi hakina maana kamili peke yake: ambaye alikula vizuri. Pamoja: Mgonjwa ambaye alikula vizuri alipona.", "Sentensi changamano", ["kishazi huru: maana kamili", "kishazi tegemezi: hakijitoshelezi", "viunganishi: ambaye, ambao, kwamba, ili", "kimoja cha kila aina"]),
         ("Viunganishi vya sentensi changamano ni ambaye, ambao, ambacho, ili, kwamba, kwa sababu, ingawa na kama. Mifano: Alifanya mazoezi ili awe na afya. Anajua kwamba sigara ni hatari. Ingawa alikuwa amechoka, alikimbia. Tunga sentensi changamano kuhusu afya.", "Viunganishi", ["ambaye, ambao, ambacho", "ili, kwamba", "kwa sababu, ingawa, kama", "huunganisha vishazi"])],
  prac=[("sort", "Je, kishazi hiki ni huru au tegemezi?", [("h", "Huru"), ("t", "Tegemezi")], [("Mgonjwa alipona", "h"), ("ambaye alikula vizuri", "t"), ("Tunafanya mazoezi", "h"), ("ili tuwe na afya", "t")]),
        ("act", "Tunga sentensi changamano", "Tunga sentensi changamano tatu kuhusu afya.", ["Chagua kishazi huru.", "Ongeza kishazi tegemezi.", "Tumia kiunganishi.", "Msomee mwenzako."])],
  rev=("ul", "Sentensi changamano huundwaje?", ["Ina <b>kishazi huru</b> na <b>kishazi tegemezi</b>.", "Hutumia viunganishi: ambaye, ili, kwamba, ingawa.", "Mfano: Mgonjwa ambaye alikula vizuri alipona."], True),
  ex=("Sentensi changamano ina vishazi gani? (alama 2)", "Kishazi huru na kishazi tegemezi."),
  quiz=[("m", "Kishazi tegemezi:", "hakijitoshelezi", ["ni huru", "ni neno moja", "ni swali"]), ("m", "Kiunganishi cha sentensi changamano ni:", "ingawa", ["mama", "baba", "hodi"]), ("t", "Sentensi changamano ina kishazi huru.", True)]),
]
GAME = [("Magonjwa yasiyopitishwa mtu hadi mtu", "magonjwa yasiyoambukizwa"), ("Chakula chenye virutubisho vyote", "lishe bora"), ("Hatua za kuzuia ugonjwa", "kinga"), ("Sentensi yenye kishazi huru na tegemezi", "sentensi changamano")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
