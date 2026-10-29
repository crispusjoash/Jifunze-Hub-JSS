"""Kiswahili Gredi ya 7: Mada 15 Maadili ya Mtu Binafsi"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "15-1", "Maadili ya Mtu Binafsi"
KIQ = ["Unasikilizaje habari na kuijibu?", "Unafupishaje kifungu?", "Baruapepe kwa rafiki ina sehemu zipi?", "Usemi halisi hubadilishwaje kuwa usemi wa taarifa?"]
OUT = [("a", "Kusikiliza habari na kujibu maswali kwa usahihi"), ("b", "Kufupisha kifungu kwa kuzingatia mpangilio wa habari"), ("c", "Kuandika baruapepe kwa rafiki kwa ujumbe, lugha na muundo ufaao"), ("d", "Kubadilisha usemi halisi kuwa usemi wa taarifa na kinyume chake")]
GLOSS = [("Maadili", "Tabia nzuri zinazokubalika katika jamii, kama uaminifu na heshima."), ("Baruapepe", "Barua inayotumwa kwa njia ya kielektroniki kupitia mtandao."), ("Usemi halisi", "Maneno ya mtu kama alivyoyasema, ndani ya alama za nukuu."), ("Usemi wa taarifa", "Maneno ya mtu yanayosimuliwa na mtu mwingine bila nukuu."), ("Ufupisho", "Kupunguza kifungu hadi mambo makuu."), ("Uaminifu", "Kusema ukweli na kutimiza ahadi.")]

T = [
 dict(name="Kusikiliza Habari na Kujibu",
  beats=[("Unaposikiliza habari, tulia na uelekeze akili kwa msemaji. Habari inaweza kuhusu maadili kama uaminifu, heshima na uwajibikaji. Andika vidokezo vya mambo muhimu: nani, nini, wapi, lini na kwa nini.", "Kusikiliza", ["tulia na sikiliza", "nani, nini, wapi", "lini na kwa nini", "andika vidokezo"]),
         ("Baada ya kusikiliza, jibu maswali kwa usahihi kwa kutumia vidokezo vyako. Jibu kwa sentensi kamili na kwa lugha ya adabu. Jadili majibu yako na wenzako ili kuthibitisha ulichosikia.", "Kujibu maswali", ["tumia vidokezo", "sentensi kamili", "lugha ya adabu", "jadili na wenzako"])],
  prac=[("order", "Panga hatua za kusikiliza habari na kujibu", ["Tulia na usikilize", "Andika vidokezo", "Soma maswali", "Jibu kwa sentensi kamili", "Linganisha na wenzako"]),
        ("act", "Sikiliza na ujibu", "Sikiliza habari fupi kuhusu uaminifu kisha ujibu maswali manne.", ["Sikiliza kwa makini.", "Andika vidokezo.", "Jibu maswali.", "Linganisha majibu."])],
  rev=("ul", "Unasikilizaje habari na kuijibu?", ["<b>Sikiliza</b> kwa makini.", "Andika <b>vidokezo</b>.", "Jibu kwa <b>sentensi kamili</b>."], True),
  ex=("Taja maswali manne ya kuuliza kuhusu habari. (alama 2)", "Nani, nini, wapi na lini."),
  quiz=[("m", "Vidokezo vya habari hukusaidia:", "kujibu maswali", ["kulala", "kuimba", "kuchora"]), ("m", "Maadili ni pamoja na:", "uaminifu", ["wizi", "uongo", "uvivu"]), ("t", "Tunajibu maswali kwa lugha ya adabu.", True)]),
 dict(name="Ufupisho",
  beats=[("Ufupisho ni kupunguza kifungu kuwa mambo makuu kwa maneno machache bila kupoteza ujumbe. Soma kifungu chote, tambua habari kuu ya kila aya na uiandike kwa sentensi moja. Kifungu kuhusu maadili ni mfano mzuri.", "Hatua za kufupisha", ["soma kifungu chote", "habari kuu ya kila aya", "sentensi moja kwa aya", "mambo makuu tu"]),
         ("Unganisha sentensi zako kwa mpangilio ule ule wa kifungu. Usinakili sentensi za kifungu na usiongeze mawazo yako. Hakikisha ufupisho unasomeka vizuri, una ujumbe kamili na ni mfupi kuliko kifungu asilia.", "Kuunganisha", ["mpangilio ule ule", "usinakili", "usiongeze mawazo", "ujumbe kamili"])],
  prac=[("sort", "Je, kitendo hiki kinafaa katika ufupisho?", [("f", "Kinafaa"), ("h", "Hakifai")], [("Kutaja habari kuu ya aya", "f"), ("Kunakili sentensi zote", "h"), ("Kutumia maneno yako", "f"), ("Kuongeza mawazo mapya", "h")]),
        ("act", "Fupisha kifungu", "Fupisha kifungu kifupi kuhusu uaminifu kwa sentensi tatu.", ["Soma kifungu chote.", "Tafuta habari kuu.", "Andika sentensi tatu.", "Linganisha na mwenzako."])],
  rev=("ul", "Unafupishaje kifungu?", ["Tambua <b>habari kuu</b> ya kila aya.", "Andika <b>sentensi moja</b> kwa aya.", "Tumia <b>maneno yako</b> bila kunakili."], True),
  ex=("Ufupisho ni nini? (alama 2)", "Kupunguza kifungu kuwa mambo makuu kwa maneno machache."),
  quiz=[("m", "Katika ufupisho tunaandika:", "mambo makuu", ["kila neno", "mawazo mapya", "majina tu"]), ("m", "Ufupisho ni mfupi kuliko:", "kifungu asilia", ["jina la mtu", "alama ya kikomo", "kamusi"]), ("t", "Hatuongezi mawazo yetu katika ufupisho.", True)]),
 dict(name="Kuandika Kidijitali: Baruapepe",
  beats=[("Baruapepe ni barua inayotumwa kwa njia ya kielektroniki kupitia mtandao. Baruapepe kwa rafiki huwa na ujumbe wa kirafiki, kama kumshukuru kwa tabia yake nzuri au kumwalika. Anwani ya baruapepe huwa na alama ya @, kama jina@mfano.com.", "Maana ya baruapepe", ["barua ya kielektroniki", "kwa rafiki", "ujumbe wa kirafiki", "jina@mfano.com"]),
         ("Sehemu zake ni: Kwa (anwani ya mpokeaji), Mada (kichwa kifupi), salamu, mwili wa ujumbe, kimalizio na jina lako. Tumia lugha ya kirafiki lakini yenye heshima na isiyo na makosa ya tahajia. Andika baruapepe fupi kwa rafiki ukimshukuru kwa uaminifu wake.", "Muundo", ["Kwa: anwani ya mpokeaji", "Mada: kichwa kifupi", "salamu na mwili", "kimalizio na jina"])],
  prac=[("order", "Panga sehemu za baruapepe", ["Kwa: anwani ya rafiki", "Mada: kichwa kifupi", "Salamu", "Mwili wa ujumbe", "Kimalizio na jina"]),
        ("act", "Andika baruapepe", "Andika baruapepe fupi kwa rafiki ukimshukuru kwa kuwa mwaminifu.", ["Andika Kwa na Mada.", "Msalimie.", "Andika ujumbe wa aya mbili.", "Malizia kwa jina lako."])],
  rev=("ol", "Baruapepe kwa rafiki ina sehemu zipi?", ["Kwa: anwani ya mpokeaji", "Mada: kichwa kifupi", "Salamu na mwili wa ujumbe", "Kimalizio na jina"]),
  ex=("Taja sehemu mbili za baruapepe. (alama 2)", "Kwa na Mada."),
  quiz=[("m", "Anwani ya baruapepe ina alama ya:", "@", ["#", "$", "%"]), ("m", "Mada ya baruapepe ni:", "kichwa kifupi", ["salamu", "jina la mtandao", "tarehe tu"]), ("t", "Baruapepe hutumwa kupitia mtandao.", True)]),
 dict(name="Usemi Halisi na Usemi wa Taarifa",
  beats=[("Usemi halisi ni maneno ya mtu kama alivyoyasema, ndani ya alama za nukuu. Mfano: Juma alisema, Nitakuwa mwaminifu. Usemi wa taarifa ni maneno hayohayo yanayosimuliwa bila nukuu. Mfano: Juma alisema kwamba atakuwa mwaminifu.", "Maana", ["halisi: kama alivyosema", "ndani ya nukuu", "taarifa: husimuliwa", "bila nukuu"]),
         ("Kanuni za kubadilisha halisi kuwa taarifa: ondoa alama za nukuu na koma, tumia kwamba au kuwa, badilisha nafsi (mimi kuwa yeye) na wakati (nitakuwa kuwa atakuwa). Mfano: Mama alisema, Nitakusaidia. Mama alisema kuwa atanisaidia.", "Kanuni", ["ondoa nukuu", "tumia kwamba au kuwa", "badilisha nafsi", "badilisha wakati"])],
  prac=[("match", "Unganisha usemi halisi na wa taarifa", [("Juma alisema, Nitasaidia", "Juma alisema kwamba atasaidia"), ("Amina alisema, Ninasoma", "Amina alisema kuwa anasoma"), ("Mwalimu alisema, Mtanyamaza", "Mwalimu alisema kuwa watanyamaza"), ("Baba alisema, Nilifika", "Baba alisema kuwa alifika")]),
        ("sort", "Je, usemi huu ni halisi au wa taarifa?", [("h", "Halisi"), ("t", "Wa taarifa")], [("Mama alisema, Njoo hapa", "h"), ("Mama alisema kwamba nije hapo", "t"), ("Baba alisema, Nitaondoka", "h"), ("Baba alisema kuwa ataondoka", "t")])],
  rev=("tb", "Usemi halisi hubadilishwaje kuwa usemi wa taarifa?", ["Hatua", "Maelezo"], [["Nukuu", "Ondoa alama za nukuu"], ["Kiunganishi", "Tumia kwamba au kuwa"], ["Nafsi na wakati", "Badilisha nafsi na wakati ipasavyo"]], True),
  ex=("Badilisha kuwa taarifa: Juma alisema, Nitasoma. (alama 2)", "Juma alisema kwamba atasoma."),
  quiz=[("m", "Usemi halisi huwekwa ndani ya:", "nukuu", ["mabano", "kikomo", "kistari"]), ("m", "Usemi wa taarifa hutumia:", "kwamba", ["nukuu", "mshangao", "kiulizi"]), ("t", "Usemi wa taarifa hausemi maneno ya mtu kwa nukuu.", True)]),
]
GAME = [("Tabia nzuri zinazokubalika", "maadili"), ("Barua ya kielektroniki", "baruapepe"), ("Maneno ya mtu ndani ya nukuu", "halisi"), ("Kusema ukweli na kutimiza ahadi", "uaminifu")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
