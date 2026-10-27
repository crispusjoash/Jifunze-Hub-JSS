"""Kiswahili Gredi ya 9: Mada 7 Huduma katika Asasi za Kijamii"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "7-1", "Huduma katika Asasi za Kijamii"
KIQ = ["Unazingatia nini ili kutathmini jambo unalosikiliza?", "Unazingatia nini unapoandika ufupisho?", "Je, ni nini hufanya insha ya maelezo kuwa nzuri?", "Ni mahali gani tunatumia vielezi vya mahali na idadi?"]
OUT = [("a", "Kutathmini kile kinachosikilizwa kwa kutoa hoja na maoni"), ("b", "Kuandika ufupisho wa kifungu kwa kuzingatia mambo muhimu"), ("c", "Kuandika insha ya maelezo kuhusu asasi ya kijamii"), ("d", "Kutumia vielezi vya mahali na vya idadi ipasavyo")]
GLOSS = [("Asasi", "Taasisi au shirika linalotoa huduma kwa jamii, kama hospitali, shule na kituo cha polisi."), ("Kutathmini", "Kupima ubora wa jambo kwa kutoa hoja na maoni."), ("Ufupisho", "Kufupisha kifungu kwa kuacha mambo yasiyo muhimu."), ("Insha ya maelezo", "Insha inayoeleza kitu, mahali au mtu kwa undani."), ("Kielezi cha mahali", "Kinaeleza mahali kitendo kinapofanyika, kama hapa na pale."),
         ("Kielezi cha idadi", "Kinaeleza kiasi cha kitendo, kama mara tatu na kidogo."), ("Huduma", "Msaada au kazi inayotolewa kwa wengine."), ("Mwananchi", "Mkaazi wa nchi au mji.")]

T = [
 dict(name="Kusikiliza kwa Kutathmini",
  beats=[("Kutathmini ni kupima ubora wa kitu unachosikiliza. Unapomsikiliza mtu akieleza huduma za zahanati, jiulize: Je, hoja zake zina ushahidi? Je, ni ukweli au maoni? Je, ujumbe una upendeleo? Je, unakubaliana naye?", "Kupima unachosikia", ["je, hoja zina ushahidi?", "ukweli au maoni?", "kuna upendeleo?", "unakubaliana naye?"]),
         ("Toa tathmini yako kwa heshima: eleza mazuri, mapungufu na pendekezo. Andika vidokezo wakati wa kusikiliza. Mfano: Mzungumzaji alieleza huduma za chanjo kwa uwazi, ila angetaja saa za kazi. Pendekezo: weka matangazo kwenye mbao za habari.", "Kutoa tathmini", ["eleza mazuri", "eleza mapungufu", "toa pendekezo", "tumia lugha ya heshima"])],
  prac=[("sort", "Je, ni ukweli au maoni?", [("u", "Ukweli"), ("m", "Maoni")], [("Zahanati hufunguliwa saa mbili asubuhi", "u"), ("Huduma za zahanati ndizo bora zaidi", "m"), ("Chanjo hutolewa bure", "u"), ("Muuguzi ana lugha mbaya", "m")]),
        ("act", "Tathmini hotuba", "Sikiliza mzungumzaji kuhusu huduma ya jamii na uitathmini.", ["Andika mambo matatu muhimu.", "Eleza mazuri na mapungufu.", "Toa pendekezo.", "Wasilisha tathmini yako."])],
  rev=("ul", "Unazingatia nini ili kutathmini jambo unalosikiliza?", ["Kutofautisha <b>ukweli</b> na <b>maoni</b>.", "Kuangalia <b>ushahidi</b> na upendeleo.", "Kueleza <b>mazuri</b>, mapungufu na pendekezo.", "Kutumia lugha ya heshima."], True),
  ex=("Eleza maana ya kutathmini. (alama 2)", "Kupima ubora wa jambo kwa kutoa hoja na maoni."),
  quiz=[("m", "Kutathmini ni:", "kupima ubora", ["kuimba", "kuiba", "kucheka"]), ("m", "Asasi ya kijamii ni kama:", "hospitali", ["wimbo", "ramani", "mpira"]), ("t", "Tunapaswa kutofautisha ukweli na maoni.", True)]),
 dict(name="Ufupisho",
  beats=[("Ufupisho ni kufupisha kifungu kwa kuacha mambo yasiyo muhimu. Hatua: soma kifungu mara mbili, kielewe, kipigie mstari mambo makuu, ondoa mifano na maelezo ya ziada, kisha uandike mambo hayo kwa maneno yako kwa mpangilio.", "Hatua za ufupisho", ["soma mara mbili", "pigia mstari mambo makuu", "ondoa mifano na marudio", "andika kwa maneno yako"]),
         ("Ufupisho uwe wa sentensi kamili, uwe katika wakati uleule wa kifungu, na usiwe na maoni yako. Hesabu maneno kwa makini kulingana na idadi inayotakiwa. Soma ufupisho wako na uone kama unaweza kueleweka bila kifungu.", "Sheria za ufupisho", ["sentensi kamili", "bila maoni yako", "idadi ya maneno inayotakiwa", "uweze kueleweka peke yake"])],
  prac=[("order", "Panga hatua za kuandika ufupisho", ["Soma kifungu mara mbili", "Pigia mstari mambo makuu", "Ondoa mifano na marudio", "Andika kwa maneno yako", "Hesabu maneno"]),
        ("sort", "Je, ni jambo la kuweka au kuacha katika ufupisho?", [("w", "Weka"), ("a", "Acha")], [("Wazo kuu", "w"), ("Mifano ya ziada", "a"), ("Marudio", "a"), ("Mambo muhimu", "w"), ("Maoni yako", "a")])],
  rev=("ul", "Unazingatia nini unapoandika ufupisho?", ["Soma, kielewe na upigie mstari <b>mambo makuu</b>.", "Ondoa <b>mifano</b> na marudio.", "Andika kwa <b>maneno yako</b>, sentensi kamili.", "Zingatia idadi ya maneno."], True),
  ex=("Taja hatua mbili za kuandika ufupisho. (alama 2)", "Kusoma kifungu na kupigia mstari mambo makuu."),
  quiz=[("m", "Ufupisho huacha:", "mifano ya ziada", ["wazo kuu", "mambo muhimu", "ujumbe mkuu"]), ("m", "Ufupisho huandikwa kwa:", "maneno yako mwenyewe", ["maneno ya mwingine", "picha", "nambari tu"]), ("t", "Ufupisho hauna maoni ya mwandishi wa ufupisho.", True)]),
 dict(name="Insha za Kubuni: Maelezo",
  beats=[("Insha ya maelezo hueleza kitu, mahali, mtu au tukio kwa undani. Kwa mfano, eleza hospitali ya kijijini: mahali ilipo, majengo, wafanyakazi, huduma zinazotolewa na umuhimu wake kwa wananchi. Tumia lugha inayochora picha akilini.", "Insha ya maelezo", ["eleza mahali ilipo", "eleza majengo na watu", "eleza huduma na umuhimu", "tumia lugha ya picha"]),
         ("Panga insha: utangulizi unaotambulisha asasi, kiini chenye sehemu zake kwa utaratibu (nje, ndani, huduma), na hitimisho lenye maoni yako. Tumia vivumishi na vielezi vya mahali kama upande wa kushoto, mbele ya na nyuma ya.", "Kupanga maelezo", ["utangulizi: tambulisha asasi", "kiini: nje, ndani, huduma", "hitimisho: maoni yako", "vivumishi na vielezi"])],
  prac=[("order", "Panga insha ya maelezo", ["Kichwa", "Utangulizi unaotambulisha asasi", "Maelezo ya nje na majengo", "Maelezo ya huduma", "Hitimisho"]),
        ("act", "Eleza asasi", "Eleza asasi ya kijamii unayoijua, kama zahanati ya kijiji.", ["Chagua asasi.", "Eleza mahali ilipo na majengo.", "Eleza huduma zinazotolewa.", "Maliza kwa maoni yako."])],
  rev=("ul", "Je, ni nini hufanya insha ya maelezo kuwa nzuri?", ["<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Maelezo ya <b>undani</b> kwa mpangilio.", "<b>Vivumishi</b> na vielezi vinavyochora picha.", "Maoni mwishoni."]),
  ex=("Taja sehemu tatu za insha ya maelezo. (alama 3)", "Utangulizi, kiini na hitimisho."),
  quiz=[("m", "Insha ya maelezo:", "hueleza kwa undani", ["husimulia hadithi pekee", "hutaja majina tu", "huuliza maswali"]), ("m", "Hitimisho hutoa:", "maoni ya mwandishi", ["anwani", "tarehe", "orodha ya majina"]), ("t", "Vivumishi hupamba insha ya maelezo.", True)]),
 dict(name="Vielezi vya Mahali na vya Idadi",
  beats=[("Vielezi vya mahali vinaeleza mahali kitendo kinapofanyika: hapa, pale, huku, kule, hapo, nyumbani, shuleni, mjini, juu, chini. Mfano: Wagonjwa wanasubiri hapa. Daktari anaishi pale kijijini. Tulikwenda zahanati.", "Vielezi vya mahali", ["hapa, pale, hapo", "huku, kule", "shuleni, mjini, nyumbani", "juu, chini"]),
         ("Vielezi vya idadi vinaeleza kiasi au mara ngapi: mara moja, mara mbili, mara nyingi, kidogo, sana, kabisa, hakika, kiasi. Mfano: Mgonjwa alikuja mara tatu. Alikula kidogo. Huduma ni nzuri sana.", "Vielezi vya idadi", ["mara moja, mara mbili", "mara nyingi, mara chache", "kidogo, sana", "kabisa, kiasi"])],
  prac=[("sort", "Je, kielezi hiki ni cha mahali au cha idadi?", [("m", "Cha mahali"), ("i", "Cha idadi")], [("Hapa", "m"), ("Mara tatu", "i"), ("Shuleni", "m"), ("Kidogo", "i"), ("Kule", "m"), ("Sana", "i")]),
        ("match", "Kamilisha sentensi", [("Mgonjwa alifika ___ (mahali)", "hapa"), ("Daktari alirudi ___ (idadi)", "mara mbili"), ("Walikwenda ___ (mahali)", "zahanati"), ("Alikula ___ (idadi)", "kidogo")])],
  rev=("tb", "Ni mahali gani tunatumia vielezi vya mahali na idadi?", ["Aina", "Mifano"], [["Vya mahali", "hapa, pale, huku, kule, shuleni, mjini"], ["Vya idadi", "mara moja, mara nyingi, kidogo, sana"]], True),
  ex=("Andika kielezi kimoja cha mahali na kimoja cha idadi. (alama 2)", "Hapa na kidogo."),
  quiz=[("m", "Kielezi cha mahali ni:", "pale", ["sana", "kidogo", "mara tatu"]), ("m", "Kielezi cha idadi ni:", "mara nyingi", ["hapa", "kule", "huku"]), ("t", "Vielezi vya idadi huonyesha kiasi.", True)]),
]
GAME = [("Taasisi inayotoa huduma kwa jamii", "asasi"), ("Kupima ubora wa jambo", "kutathmini"), ("Kufupisha kifungu", "ufupisho"), ("Kielezi cha kiasi", "idadi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
