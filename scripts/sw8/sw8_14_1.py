"""Kiswahili Gredi ya 8: Mada 14 Kuweka Akiba"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "14-1", "Kuweka Akiba"
KIQ = ["Matumizi ya lugha katika hadithi yana nafasi gani?", "Unazingatia nini unaposoma kwa ufahamu?", "Insha ya maelekezo huandikwaje?", "Udogo wa nomino huundwaje?"]
OUT = [("a", "Kutambua matumizi ya lugha katika hadithi"), ("b", "Kusoma kwa ufahamu kifungu kuhusu akiba"), ("c", "Kuandika insha ya maelekezo"), ("d", "Kuunda nomino katika hali ya udogo")]
GLOSS = [("Akiba", "Pesa au mali inayowekwa kando kwa matumizi ya baadaye."), ("Benki", "Taasisi ya kuhifadhi na kukopesha pesa."), ("Sacco", "Chama cha ushirika cha kuweka akiba na kukopa."), ("Riba", "Pesa za ziada zinazolipwa kwa akiba au mkopo."), ("Maelekezo", "Hatua za kufuata ili kufanya jambo."),
         ("Udogo wa nomino", "Hali ya kuonyesha kitu ni kidogo, kwa mfano kijitabu."), ("Bajeti", "Mpango wa matumizi ya pesa."), ("Matumizi ya lugha", "Namna lugha inavyotumiwa, kama methali, nahau na tamathali.")]

T = [
 dict(name="Hadithi: Matumizi ya Lugha",
  beats=[("Katika hadithi, mwandishi hutumia lugha kupamba na kufundisha. Methali, nahau, misemo na tamathali huongeza ladha. Methali kuhusu akiba ni Akiba haiozi na Haba na haba hujaza kibaba. Nahau ni kama kuvunja kibubu na kukaza mkanda.", "Methali na nahau", ["Akiba haiozi", "Haba na haba hujaza kibaba", "kuvunja kibubu", "kukaza mkanda"]),
         ("Eleza maana: Haba na haba hujaza kibaba ni vitu vidogo vikiongezwa hujaa. Kukaza mkanda ni kupunguza matumizi. Katika hadithi tafuta methali na nahau, eleza maana yake na jinsi zinavyofundisha. Zitumie katika sentensi zako mwenyewe.", "Maana na matumizi", ["haba na haba: vidogo huongezeka", "kukaza mkanda: kupunguza matumizi", "tafuta katika hadithi", "tumia katika sentensi"])],
  prac=[("match", "Unganisha methali au nahau na maana yake", [("Akiba haiozi", "Kuweka kando hakupotei"), ("Haba na haba hujaza kibaba", "Vidogo vikiongezwa hujaa"), ("Kukaza mkanda", "Kupunguza matumizi"), ("Kuvunja kibubu", "Kutumia akiba")]),
        ("act", "Tumia lugha", "Tunga sentensi tatu kwa kutumia methali na nahau kuhusu akiba.", ["Chagua methali.", "Chagua nahau.", "Andika sentensi.", "Msomee mwenzako."])],
  rev=("tb", "Matumizi ya lugha katika hadithi yana nafasi gani?", ["Methali au nahau", "Maana"], [["Akiba haiozi", "Kilichowekwa kando hakipotei"], ["Haba na haba hujaza kibaba", "Vitu vidogo vikiongezwa hujaa"], ["Kukaza mkanda", "Kupunguza matumizi"], ["Kuvunja kibubu", "Kutumia akiba iliyowekwa"]], True),
  ex=("Eleza maana ya nahau kukaza mkanda. (alama 1)", "Kupunguza matumizi."),
  quiz=[("m", "Akiba haiozi inamaanisha:", "kilichowekwa kando hakipotei", ["pesa huoza", "usiweke pesa", "tumia yote"]), ("m", "Kibubu hutumiwa kuweka:", "pesa", ["maji", "mchanga", "majani"]), ("t", "Methali hufundisha maadili.", True)]),
 dict(name="Kusoma kwa Ufahamu",
  beats=[("Kusoma kwa ufahamu ni kusoma na kuelewa kinachosemwa. Soma kifungu kuhusu akiba kwa makini mara mbili. Kwanza kielewe kwa ujumla, kisha soma maswali. Tafuta majibu ndani ya kifungu na uyaandike kwa maneno yako.", "Hatua za kusoma", ["soma mara mbili", "elewa kwa ujumla", "soma maswali", "tafuta majibu kifunguni"]),
         ("Aina za maswali ni ya moja kwa moja (jibu liko wazi kifunguni), ya kukisia (hitimisha kutokana na ushahidi) na ya maoni (toa mawazo yako). Taja ujumbe mkuu, funzo na maana za maneno kama akiba, riba na bajeti. Andika majibu kamili kwa sentensi.", "Aina za maswali", ["maswali ya moja kwa moja", "maswali ya kukisia", "maswali ya maoni", "andika sentensi kamili"])],
  prac=[("sort", "Je, ni swali la moja kwa moja au la maoni?", [("m", "Moja kwa moja"), ("o", "Maoni")], [("Mwandishi alisema akiba huwekwa wapi?", "m"), ("Unafikiri ni vizuri kuweka akiba?", "o"), ("Riba ni nini kulingana na kifungu?", "m"), ("Ungeshauri nini rafiki yako?", "o")]),
        ("match", "Unganisha neno na maana yake", [("Akiba", "Pesa iliyowekwa kando"), ("Riba", "Pesa za ziada za benki"), ("Bajeti", "Mpango wa matumizi"), ("Sacco", "Chama cha kuweka akiba")])],
  rev=("ul", "Unazingatia nini unaposoma kwa ufahamu?", ["Soma kifungu <b>mara mbili</b> kabla ya kujibu.", "Tofautisha maswali ya <b>moja kwa moja</b>, <b>kukisia</b> na <b>maoni</b>.", "Andika majibu kamili kwa <b>maneno yako</b>."], True),
  ex=("Taja aina mbili za maswali ya ufahamu. (alama 2)", "Maswali ya moja kwa moja na ya maoni."),
  quiz=[("m", "Kusoma kwa ufahamu ni:", "kusoma na kuelewa", ["kuimba", "kuchora", "kuruka"]), ("m", "Riba ni:", "pesa za ziada za akiba au mkopo", ["jina la benki", "aina ya chakula", "mchezo"]), ("t", "Majibu hupatikana kifunguni.", True)]),
 dict(name="Insha za Maelekezo",
  beats=[("Insha ya maelekezo inaeleza hatua za kufuata ili kufanya jambo, kama jinsi ya kuweka akiba benki. Ina kichwa, utangulizi mfupi, vifaa au mahitaji, hatua zilizohesabiwa na hitimisho. Tumia vitenzi vya amri: chagua, jaza, peleka, weka.", "Muundo wa maelekezo", ["kichwa: Jinsi ya kuweka akiba", "mahitaji", "hatua zilizohesabiwa", "vitenzi vya amri"]),
         ("Mfano: Jinsi ya kufungua akaunti ya akiba. Hatua ya kwanza: chagua benki. Ya pili: jaza fomu. Ya tatu: onyesha kitambulisho. Ya nne: weka pesa za kwanza. Hatimaye pokea kitabu cha akiba. Tumia maneno ya mfuatano kama kwanza, kisha, baadaye na mwishowe. Andika hatua kwa utaratibu sahihi.", "Hatua kwa utaratibu", ["chagua benki", "jaza fomu na onyesha kitambulisho", "weka pesa za kwanza", "pokea kitabu cha akiba"])],
  prac=[("order", "Panga hatua za kufungua akaunti ya akiba", ["Chagua benki", "Jaza fomu", "Onyesha kitambulisho", "Weka pesa za kwanza", "Pokea kitabu cha akiba"]),
        ("act", "Andika maelekezo", "Andika maelekezo ya kutengeneza kibubu cha kuweka akiba.", ["Andika vifaa.", "Andika hatua kwa utaratibu.", "Tumia vitenzi vya amri.", "Maliza kwa ushauri."])],
  rev=("ul", "Insha ya maelekezo huandikwaje?", ["<b>Kichwa</b> na utangulizi mfupi.", "<b>Mahitaji</b> kisha <b>hatua</b> zilizohesabiwa kwa mpangilio.", "Tumia <b>vitenzi vya amri</b> na maneno ya mfuatano."], True),
  ex=("Taja maneno mawili ya mfuatano. (alama 2)", "Kwanza na kisha."),
  quiz=[("m", "Insha ya maelekezo hueleza:", "hatua za kufuata", ["hadithi ya ajabu", "wimbo", "ndoto"]), ("m", "Kitenzi cha amri ni:", "jaza", ["alijaza", "atajaza", "kujaza"]), ("t", "Hatua zinapaswa kuwa kwa mpangilio.", True)]),
 dict(name="Udogo wa Nomino",
  beats=[("Udogo wa nomino huonyesha kitu ni kidogo. Huundwa kwa kutumia ngeli ya KI-VI na viambishi ki-/vi-, au ji-/ma-. Mifano: mtoto → kitoto; kitabu → kijitabu; nyumba → kijumba; mti → kijiti; mfuko → kifuko. Kibubu kidogo ni kijibubu.", "Udogo", ["mtoto → kitoto", "kitabu → kijitabu", "nyumba → kijumba", "mti → kijiti"]),
         ("Nomino ikianza kwa vokali hupata ki- au kij-: ndege → kijindege; mwiko → kijiko. Wingi wa udogo ni vi-/vij-: vitoto, vijitabu, vijumba. Upatanisho hufuata ngeli ya KI-VI: Kijitabu kidogo kimepotea. Vijitabu vidogo vimepotea.", "Wingi na upatanisho", ["wingi: vitoto, vijitabu", "kijitabu kidogo kimepotea", "vijitabu vidogo vimepotea", "upatanisho wa KI-VI"])],
  prac=[("match", "Unda udogo wa nomino", [("mtoto", "kitoto"), ("kitabu", "kijitabu"), ("nyumba", "kijumba"), ("mti", "kijiti")]),
        ("sort", "Je, nomino ni ya umoja au wingi wa udogo?", [("u", "Umoja"), ("w", "Wingi")], [("kijitabu", "u"), ("vijitabu", "w"), ("kitoto", "u"), ("vitoto", "w"), ("kijumba", "u")])],
  rev=("tb", "Udogo wa nomino huundwaje?", ["Nomino", "Udogo (umoja na wingi)"], [["mtoto", "kitoto; vitoto"], ["kitabu", "kijitabu; vijitabu"], ["nyumba", "kijumba; vijumba"], ["mti", "kijiti; vijiti"]], True),
  ex=("Andika udogo wa nyumba. (alama 1)", "Kijumba."),
  quiz=[("m", "Udogo wa kitabu ni:", "kijitabu", ["kitabu", "vitabu", "mtabu"]), ("m", "Wingi wa kijitabu ni:", "vijitabu", ["kijitabu", "majitabu", "kitabu"]), ("t", "Udogo hufuata ngeli ya KI-VI.", True)]),
]
GAME = [("Pesa iliyowekwa kando", "akiba"), ("Mpango wa matumizi ya pesa", "bajeti"), ("Pesa za ziada za benki", "riba"), ("Taasisi ya kuhifadhi pesa", "benki")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
