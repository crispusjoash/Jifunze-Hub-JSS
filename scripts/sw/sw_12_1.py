"""Kiswahili Gredi ya 9: Mada 12 Magonjwa Yanayotokana na Mienendo ya Maisha"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "12-1", "Magonjwa Yanayotokana na Mienendo ya Maisha"
KIQ = ["Unazingatia nini unaposikiliza kifungu cha ufahamu?", "Unazingatia nini ili kusoma kwa ufasaha?", "Unazingatia nini unapoandika hotuba ya kushawishi?", "Ni nini hufanya sentensi kuwa tata?"]
OUT = [("a", "Kujibu maswali ya ufahamu wa kusikiliza kuhusu magonjwa ya mienendo ya maisha"), ("b", "Kusoma kwa ufasaha kifungu kuhusu afya"), ("c", "Kuandika hotuba ya kushawishi kuhusu mienendo bora ya maisha"), ("d", "Kutambua na kutunga sentensi tata")]
GLOSS = [("Mienendo ya maisha", "Tabia za kila siku za mtu, kama lishe, mazoezi na kulala."), ("Magonjwa ya mienendo", "Magonjwa yanayotokana na tabia za maisha, kama kisukari, shinikizo la damu na unene."), ("Lishe bora", "Chakula chenye virutubisho vyote katika kiasi kinachofaa."), ("Hotuba", "Mazungumzo rasmi ya mtu kwa hadhira."), ("Sentensi tata", "Sentensi yenye kishazi huru na kishazi tegemezi."),
         ("Kishazi huru", "Kishazi chenye maana kamili peke yake."), ("Kishazi tegemezi", "Kishazi kisichokuwa na maana kamili bila kishazi huru."), ("Kinga", "Hatua za kuzuia ugonjwa.")]

T = [
 dict(name="Ufahamu wa Kusikiliza",
  beats=[("Unaposikiliza kifungu cha ufahamu, tulia, sikiliza kwa makini na uandike mambo muhimu. Zingatia wazo kuu, habari mahususi na msamiati mpya. Katika kifungu kuhusu magonjwa ya mienendo, sikiliza visababishi, dalili na njia za kujikinga.", "Kusikiliza kifungu", ["tulia na usikilize", "andika mambo muhimu", "wazo kuu na habari mahususi", "visababishi na kinga"]),
         ("Baada ya kusikiliza, jibu maswali kwa kutumia habari ulizosikia. Magonjwa kama kisukari na shinikizo la damu hutokana na lishe mbaya, kukosa mazoezi na msongo wa mawazo. Kinga ni lishe bora, mazoezi, kulala vya kutosha na kuepuka sigara na pombe.", "Visababishi na kinga", ["lishe mbaya, kukosa mazoezi", "msongo wa mawazo", "lishe bora na mazoezi", "epuka sigara na pombe"])],
  prac=[("sort", "Je, ni kisababishi au kinga ya magonjwa ya mienendo?", [("s", "Kisababishi"), ("k", "Kinga")], [("Kula chakula kingi chenye mafuta", "s"), ("Kufanya mazoezi", "k"), ("Kuvuta sigara", "s"), ("Kula matunda na mboga", "k"), ("Kukosa usingizi", "s")]),
        ("act", "Sikiliza na ujibu", "Sikiliza kifungu kuhusu afya kisha ujibu maswali.", ["Sikiliza kwa makini.", "Andika mambo muhimu.", "Jibu maswali matatu.", "Linganisha majibu."])],
  rev=("ul", "Unazingatia nini unaposikiliza kifungu cha ufahamu?", ["Sikiliza kwa makini na uandike <b>mambo muhimu</b>.", "Tambua <b>wazo kuu</b> na habari mahususi.", "Zingatia msamiati mpya.", "Jibu maswali kwa habari ulizosikia."], True),
  ex=("Taja kinga mbili za magonjwa ya mienendo ya maisha. (alama 2)", "Lishe bora na mazoezi."),
  quiz=[("m", "Kisukari hutokana na:", "mienendo ya maisha", ["upepo", "mvua", "jua"]), ("m", "Kinga ya magonjwa ya mienendo ni:", "mazoezi", ["sigara", "pombe", "kukosa usingizi"]), ("t", "Lishe bora hulinda mwili dhidi ya magonjwa.", True)]),
 dict(name="Kusoma kwa Ufasaha",
  beats=[("Kusoma kwa ufasaha kunahitaji kasi ifaayo, matamshi sahihi, kiimbo na kuzingatia alama za uakifishaji. Unaposoma kifungu kuhusu afya, tamka maneno kama virutubisho, kisukari na shinikizo wazi na usome sentensi kwa mtiririko.", "Ufasaha", ["kasi ifaayo", "matamshi sahihi", "kiimbo na hisia", "alama za uakifishaji"]),
         ("Fanya mazoezi: soma kifungu mara tatu, kwanza kwa utulivu, kisha kwa kasi ifaayo, kisha mbele ya mwenzako. Pima ufasaha wako kwa kuhesabu maneno unayosoma kwa dakika moja bila makosa. Boresha kwa kusoma kila siku.", "Mazoezi ya ufasaha", ["soma mara tatu", "pima maneno kwa dakika", "boresha kila siku", "soma mbele ya mwenzako"])],
  prac=[("order", "Panga hatua za kuboresha ufasaha", ["Soma kifungu kwa utulivu", "Soma kwa kasi ifaayo", "Soma mbele ya mwenzako", "Pima maneno kwa dakika", "Rudia kila siku"]),
        ("act", "Soma kwa sauti", "Soma kifungu kuhusu afya kwa ufasaha.", ["Soma kifungu mara mbili.", "Zingatia kiimbo.", "Soma mbele ya wenzako.", "Pokea maoni."])],
  rev=("ul", "Unazingatia nini ili kusoma kwa ufasaha?", ["<b>Kasi</b> ifaayo na <b>matamshi</b> sahihi.", "<b>Kiimbo</b> na hisia.", "Alama za <b>uakifishaji</b>.", "Mazoezi kila siku."], True),
  ex=("Taja mambo mawili ya kusoma kwa ufasaha. (alama 2)", "Kasi ifaayo na matamshi sahihi."),
  quiz=[("m", "Ufasaha ni kusoma:", "kwa kasi na matamshi sahihi", ["kwa kunong'ona", "bila sauti", "kwa kukimbia"]), ("m", "Tunaboresha ufasaha kwa:", "mazoezi", ["kulala", "kuchora", "kuimba"]), ("t", "Kiimbo hutumiwa kuonyesha hisia.", True)]),
 dict(name="Hotuba ya Kushawishi",
  beats=[("Hotuba ya kushawishi huwasilishwa kwa hadhira ili ikubali wazo. Ina salamu, utangulizi, hoja, wito na shukrani. Anza kwa Waheshimiwa wageni, ... Hotuba ya mienendo bora ya maisha inaweza kuwashawishi wanafunzi kula vyema na kufanya mazoezi.", "Sehemu za hotuba", ["salamu na utambulisho", "utangulizi wa mada", "hoja zenye ushahidi", "wito na shukrani"]),
         ("Tumia hoja zenye ushahidi, mifano, maswali ya balagha na lugha ya heshima. Mfano wa hoja: Mazoezi huzuia unene na kisukari. Mfano wa wito: Tuanze leo kula mboga na kufanya mazoezi. Maliza kwa Asanteni kwa kunisikiliza.", "Kushawishi", ["hoja na mifano", "maswali ya balagha", "wito wa kuchukua hatua", "Asanteni kwa kunisikiliza"])],
  prac=[("order", "Panga sehemu za hotuba", ["Salamu na utambulisho", "Utangulizi wa mada", "Hoja zenye ushahidi", "Wito wa kuchukua hatua", "Shukrani"]),
        ("act", "Andika hotuba", "Andika hotuba ya kuwashawishi wanafunzi wale lishe bora.", ["Andika salamu.", "Toa hoja tatu.", "Toa wito.", "Maliza kwa shukrani."])],
  rev=("ul", "Unazingatia nini unapoandika hotuba ya kushawishi?", ["<b>Salamu</b> na utangulizi.", "<b>Hoja</b> zenye ushahidi na mifano.", "<b>Wito</b> wa kuchukua hatua.", "<b>Shukrani</b> mwishoni."]),
  ex=("Taja sehemu tatu za hotuba. (alama 3)", "Salamu, hoja na shukrani."),
  quiz=[("m", "Hotuba ya kushawishi ina:", "hoja na wito", ["picha pekee", "hesabu", "ramani"]), ("m", "Hotuba humalizika kwa:", "shukrani", ["matusi", "wimbo", "malipo"]), ("t", "Mifano husaidia kushawishi.", True)]),
 dict(name="Aina za Sentensi: Sentensi Tata",
  beats=[("Sentensi tata ina kishazi huru na kishazi tegemezi. Kishazi huru kina maana kamili: Mgonjwa alipona. Kishazi tegemezi hakina maana kamili peke yake: ambaye alikula vizuri. Pamoja: Mgonjwa ambaye alikula vizuri alipona.", "Sentensi tata", ["kishazi huru: maana kamili", "kishazi tegemezi: hakijitoshelezi", "viunganishi: ambaye, kwamba, ili", "kimoja cha kila aina"]),
         ("Viunganishi vya sentensi tata ni ambaye, ambao, ambacho, ili, kwamba, kwa sababu, ingawa na kama. Mifano: Alifanya mazoezi ili awe na afya. Anajua kwamba sigara ni hatari. Ingawa alikuwa amechoka, alikimbia.", "Viunganishi", ["ambaye, ambao, ambacho", "ili, kwamba", "kwa sababu, ingawa, kama", "huunganisha vishazi"])],
  prac=[("sort", "Je, kishazi hiki ni huru au tegemezi?", [("h", "Huru"), ("t", "Tegemezi")], [("Mgonjwa alipona", "h"), ("ambaye alikula vizuri", "t"), ("Tunafanya mazoezi", "h"), ("ili tuwe na afya", "t")]),
        ("act", "Tunga sentensi tata", "Tunga sentensi tata tatu kuhusu afya.", ["Chagua kishazi huru.", "Ongeza kishazi tegemezi.", "Tumia kiunganishi.", "Msomee mwenzako."])],
  rev=("ul", "Ni nini hufanya sentensi kuwa tata?", ["Ina <b>kishazi huru</b> na <b>kishazi tegemezi</b>.", "Hutumia viunganishi: ambaye, ili, kwamba, ingawa.", "Mfano: Mgonjwa ambaye alikula vizuri alipona."], True),
  ex=("Sentensi tata ina vishazi gani? (alama 2)", "Kishazi huru na kishazi tegemezi."),
  quiz=[("m", "Kishazi tegemezi:", "hakijitoshelezi", ["ni huru", "ni neno moja", "ni swali"]), ("m", "Kiunganishi cha sentensi tata ni:", "ingawa", ["mama", "baba", "hodi"]), ("t", "Sentensi tata ina kishazi huru.", True)]),
]
GAME = [("Tabia za kila siku za mtu", "mienendo ya maisha"), ("Chakula chenye virutubisho vyote", "lishe bora"), ("Hatua za kuzuia ugonjwa", "kinga"), ("Sentensi yenye kishazi huru na tegemezi", "sentensi tata")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
