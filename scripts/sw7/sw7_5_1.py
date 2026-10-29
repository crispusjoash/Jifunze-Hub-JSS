"""Kiswahili Gredi ya 7: Mada 5 Unyanyasaji wa Kijinsia"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "5-1", "Unyanyasaji wa Kijinsia"
KIQ = ["Maamkuzi na majibu yake ni yapi?", "Unaelezaje habari za kifungu cha ufahamu kwa ufupi?", "Insha ya maelekezo ina sifa zipi?", "Wakati uliopita hali ya kuendelea na ujao hali ya kuendelea huundwaje?"]
OUT = [("a", "Kutambua na kutumia maamkuzi, majibu yake na maagano katika mazungumzo"), ("b", "Kudondoa habari, kueleza msamiati na kufupisha habari za kifungu cha ufahamu"), ("c", "Kuandika insha ya maelekezo kwa kuzingatia hatua na sifa zake"), ("d", "Kutumia wakati uliopita hali ya kuendelea na ujao hali ya kuendelea")]
GLOSS = [("Unyanyasaji wa kijinsia", "Kumtendea mtu vibaya kwa sababu ya jinsia yake."), ("Maamkuzi", "Maneno ya kusalimia mtu."), ("Maagano", "Maneno ya kuagana, kama kwaheri."), ("Insha ya maelekezo", "Insha inayoeleza hatua za kufanya jambo."), ("Hali ya kuendelea", "Hali inayoonyesha kitendo kilichokuwa au kitakuwa kikiendelea."), ("Ufahamu", "Uelewa wa habari uliyosoma au kusikia.")]

T = [
 dict(name="Mazungumzo Mahususi: Maamkuzi na Majibu",
  beats=[("Maamkuzi hutumiwa kusalimia watu kwa heshima. Mifano: Hujambo? Majibu: Sijambo. Habari za asubuhi? Majibu: Nzuri. Shikamoo, ambayo mtoto humwambia mkubwa. Majibu: Marahaba. Hodi? Majibu: Karibu.", "Maamkuzi na majibu", ["Hujambo? - Sijambo", "Habari za asubuhi? - Nzuri", "Shikamoo - Marahaba", "Hodi? - Karibu"]),
         ("Maagano hutumiwa kuagana. Mifano: Kwaheri - Kwaheri ya kuonana. Usiku mwema - Nawe pia. Tutaonana kesho. Tumia maamkuzi kwa heshima kwa kila mtu, wavulana kwa wasichana, bila kudharau mtu.", "Maagano", ["Kwaheri ya kuonana", "Usiku mwema - Nawe pia", "Tutaonana kesho", "heshima kwa wote"])],
  prac=[("match", "Unganisha amkuzi na jibu lake", [("Hujambo?", "Sijambo"), ("Shikamoo", "Marahaba"), ("Hodi?", "Karibu"), ("Usiku mwema", "Nawe pia")]),
        ("act", "Igiza maamkuzi", "Igizeni mazungumzo ya kusalimiana asubuhi na kuagana jioni.", ["Salimianeni.", "Jibu kwa heshima.", "Agana.", "Badilishaneni nafasi."])],
  rev=("tb", "Maamkuzi na majibu yake ni yapi?", ["Amkuzi", "Jibu"], [["Hujambo?", "Sijambo"], ["Shikamoo", "Marahaba"], ["Hodi?", "Karibu"]], True),
  ex=("Mtoto humwamkiaje mtu mzima kwa heshima? (alama 1)", "Shikamoo."),
  quiz=[("m", "Jibu la Shikamoo ni:", "Marahaba", ["Karibu", "Kwaheri", "Hapana"]), ("m", "Jibu la Hodi ni:", "Karibu", ["Sijambo", "Marahaba", "Nawe pia"]), ("t", "Tunapaswa kusalimia watu wote kwa heshima.", True)]),
 dict(name="Kusoma kwa Ufahamu",
  beats=[("Katika kusoma kwa ufahamu, dondoa habari mahususi katika kifungu: nani, nini, wapi na lini. Soma kifungu kuhusu mtoto aliyeomba msaada baada ya kunyanyaswa na akasaidiwa na mwalimu. Jibu maswali kwa sentensi kamili.", "Kudondoa habari", ["nani, nini, wapi, lini", "soma kifungu chote", "tafuta majibu kifunguni", "sentensi kamili"]),
         ("Eleza habari za kifungu kwa ufupi kwa maneno yako. Eleza maana ya msamiati kulingana na muktadha wa kifungu. Mfano: Ushauri nasaha ni mwongozo wa kusaidia mtu mwenye shida.", "Ufupi na msamiati", ["eleza kwa ufupi", "maneno yako mwenyewe", "maana kulingana na muktadha", "tunga sentensi"])],
  prac=[("order", "Panga hatua za kujibu maswali ya ufahamu", ["Soma kifungu chote", "Soma maswali", "Tafuta majibu kifunguni", "Andika jibu kwa sentensi kamili", "Kagua majibu"]),
        ("match", "Unganisha neno na maana yake", [("Msaada", "Usaidizi kwa mtu mwenye shida"), ("Haki", "Kitu ambacho kila mtu anastahili"), ("Heshima", "Kuthamini wengine"), ("Ripoti", "Kutoa taarifa kwa mamlaka")])],
  rev=("ul", "Unaelezaje habari za kifungu cha ufahamu kwa ufupi?", ["<b>Dondoa</b> habari kuu.", "Tumia <b>maneno yako</b> mwenyewe.", "Eleza msamiati kulingana na <b>muktadha</b>."], True),
  ex=("Taja maswali manne ya kudondoa habari. (alama 2)", "Nani, nini, wapi na lini."),
  quiz=[("m", "Tunajibu maswali ya ufahamu kwa:", "sentensi kamili", ["neno moja tu", "michoro", "nyimbo"]), ("m", "Maana ya neno huamuliwa na:", "muktadha", ["rangi ya kitabu", "idadi ya kurasa", "jina la mwandishi"]), ("t", "Tunaweza kueleza habari za kifungu kwa maneno yetu.", True)]),
 dict(name="Insha ya Maelekezo",
  beats=[("Insha ya maelekezo huelekeza msomaji jinsi ya kufanya jambo hatua kwa hatua. Aina zake ni maelekezo ya kupika, kutengeneza kitu, kufika mahali na kutumia kifaa. Mfano: Jinsi ya kuomba msaada ukinyanyaswa.", "Maana na aina", ["hatua kwa hatua", "kupika, kutengeneza", "kufika mahali", "kutumia kifaa"]),
         ("Sifa zake ni anwani inayoeleza, utangulizi mfupi, hatua zilizopangwa, viunganishi kama kwanza, kisha, halafu na mwishowe, na vitenzi vya amri. Mfano: Kwanza, mwambie mtu mzima unayemwamini. Kisha, toa ripoti kwa mwalimu.", "Sifa", ["anwani yenye maelezo", "hatua zilizopangwa", "kwanza, kisha, mwishowe", "vitenzi vya amri"])],
  prac=[("order", "Panga hatua za kuomba msaada", ["Kwanza, tulia na usiogope", "Kisha, mwambie mtu mzima unayemwamini", "Halafu, toa ripoti kwa mwalimu", "Baadaye, fuatilia msaada", "Mwishowe, endelea na masomo"]),
        ("act", "Andika maelekezo", "Andika maelekezo ya hatua nne za kuomba msaada.", ["Andika anwani.", "Andika hatua nne.", "Tumia kwanza, kisha, mwishowe.", "Msomee mwenzako."])],
  rev=("ul", "Insha ya maelekezo ina sifa zipi?", ["Ina <b>hatua</b> zilizopangwa.", "Hutumia viunganishi kama <b>kwanza</b> na <b>kisha</b>.", "Hutumia vitenzi vya <b>amri</b>."], True),
  ex=("Taja viunganishi viwili vya hatua. (alama 2)", "Kwanza na kisha."),
  quiz=[("m", "Insha ya maelekezo huelekeza:", "jinsi ya kufanya jambo", ["kisa cha kubuni", "wimbo", "kitendawili"]), ("m", "Kiunganishi cha hatua ya kwanza ni:", "kwanza", ["mwishowe", "baadaye", "ingawa"]), ("t", "Hatua za maelekezo hupangwa kwa mpangilio.", True)]),
 dict(name="Nyakati na Hali: Uliopita na Ujao Hali ya Kuendelea",
  beats=[("Wakati uliopita hali ya kuendelea huonyesha kitendo kilichokuwa kikiendelea zamani. Hutumia alikuwa na -ki-: Alikuwa akisoma. Walikuwa wakicheza. Nilikuwa nikiimba. Mfano: Mwalimu alikuwa akiwafundisha kuhusu haki za watoto.", "Uliopita hali ya kuendelea", ["alikuwa akisoma", "walikuwa wakicheza", "nilikuwa nikiimba", "kitendo zamani kilichoendelea"]),
         ("Wakati ujao hali ya kuendelea huonyesha kitendo kitakachokuwa kikiendelea baadaye. Hutumia atakuwa na -ki-: Atakuwa akisoma. Watakuwa wakicheza. Nitakuwa nikiimba. Mfano: Kesho wanafunzi watakuwa wakijadili kuhusu usalama.", "Ujao hali ya kuendelea", ["atakuwa akisoma", "watakuwa wakicheza", "nitakuwa nikiimba", "kitendo cha baadaye"])],
  prac=[("sort", "Je, kitenzi hiki ni cha wakati uliopita au ujao hali ya kuendelea?", [("l", "Uliopita hali ya kuendelea"), ("j", "Ujao hali ya kuendelea")], [("alikuwa akisoma", "l"), ("atakuwa akisoma", "j"), ("walikuwa wakicheza", "l"), ("watakuwa wakicheza", "j")]),
        ("match", "Badilisha kitenzi", [("Alikuwa akisoma (ujao)", "Atakuwa akisoma"), ("Watakuwa wakicheza (uliopita)", "Walikuwa wakicheza"), ("Nilikuwa nikiimba (ujao)", "Nitakuwa nikiimba"), ("Tutakuwa tukiandika (uliopita)", "Tulikuwa tukiandika")])],
  rev=("tb", "Wakati uliopita hali ya kuendelea na ujao hali ya kuendelea huundwaje?", ["Wakati", "Mfano"], [["Uliopita hali ya kuendelea", "alikuwa akisoma"], ["Ujao hali ya kuendelea", "atakuwa akisoma"]], True),
  ex=("Andika wakati ujao hali ya kuendelea: Walikuwa wakicheza. (alama 1)", "Watakuwa wakicheza."),
  quiz=[("m", "Atakuwa akisoma ni wakati:", "ujao hali ya kuendelea", ["uliopo", "uliopita", "timilifu"]), ("m", "Kiambishi cha hali ya kuendelea ni:", "-ki-", ["-ta-", "-li-", "-me-"]), ("t", "Walikuwa wakicheza ni wakati uliopita hali ya kuendelea.", True)]),
]
GAME = [("Neno la kusalimia mtu", "amkuzi"), ("Jibu la shikamoo", "marahaba"), ("Insha inayoeleza hatua za kufanya jambo", "maelekezo"), ("Atakuwa akisoma", "ujao")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
