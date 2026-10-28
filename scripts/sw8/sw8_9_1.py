"""Kiswahili Gredi ya 8: Mada 9 Majukumu ya Mnunuzi"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "9-1", "Majukumu ya Mnunuzi"
KIQ = ["Kutamka sauti /ch/ na /sh/ kwa usahihi kuna umuhimu gani?", "Unazingatia nini unaposoma kifungu cha kushawishi?", "Unazingatia nini unapoandika insha ya masimulizi?", "Ngeli ya U-U na U-YA hupatana vipi?"]
OUT = [("a", "Kutamka sauti /ch/ na /sh/ kwa usahihi"), ("b", "Kusoma kifungu cha kushawishi na kutambua mbinu za ushawishi"), ("c", "Kuandika insha ya masimulizi kuhusu mnunuzi"), ("d", "Kutumia ngeli ya U-U na U-YA na kufanya upatanisho wa kisarufi")]
GLOSS = [("Mnunuzi", "Mtu anayenunua bidhaa au huduma."), ("Muuzaji", "Mtu anayeuza bidhaa au huduma."), ("Haki za mnunuzi", "Stahili za mnunuzi, kama kupata bidhaa salama na bei sahihi."), ("Risiti", "Karatasi inayothibitisha kuwa umelipa."), ("Kushawishi", "Kumfanya mtu akubali wazo lako kwa hoja."),
         ("Ngeli ya U-U", "Ngeli ya nomino za umoja zenye u- ambazo kwa kawaida hazina wingi, kama uji na ugali."), ("Ngeli ya U-YA", "Ngeli ya nomino za umoja zenye u- na wingi wake ma-, kama ugonjwa na magonjwa."), ("Bei", "Kiasi cha pesa cha kununulia kitu.")]

T = [
 dict(name="Kusikiliza kwa Kina: Sauti /ch/ na /sh/",
  beats=[("Sauti /ch/ hutamkwa kwa ulimi kugusa kaakaa kisha kuachia kwa msuguano, kama katika chai, chakula, chupa na chungwa. Sauti /sh/ hutamkwa kwa msuguano bila kufunga ulimi, kama katika shilingi, shati, shamba na sheria.", "Sauti /ch/ na /sh/", ["/ch/: chai, chakula, chupa", "/sh/: shilingi, shati, shamba", "/ch/ huanza kwa kufunga", "/sh/ ni msuguano"]),
         ("Kutamka vibaya kunabadilisha maana: chati na shati si sawa, chuki na shuka ni maneno tofauti. Fanya mazoezi kwa sentensi za mnunuzi: Nilinunua shati kwa shilingi mia tatu. Muuzaji aliuza chupa na chungwa. Sheria inamlinda mnunuzi. Sikiliza, rudia na ulinganishe.", "Mazoezi ya matamshi", ["chati na shati", "nilinunua shati kwa shilingi", "sheria inamlinda mnunuzi", "sikiliza, rudia, linganisha"])],
  prac=[("sort", "Je, neno lina sauti /ch/ au /sh/?", [("c", "/ch/"), ("s", "/sh/")], [("chai", "c"), ("shilingi", "s"), ("chupa", "c"), ("shati", "s"), ("chungwa", "c"), ("sheria", "s")]),
        ("act", "Tamka kwa usahihi", "Soma sentensi zenye /ch/ na /sh/.", ["Soma: Nilinunua shati kwa shilingi.", "Rudia mara tatu.", "Tunga sentensi mbili.", "Msomee mwenzako."])],
  rev=("tb", "Kutamka sauti /ch/ na /sh/ kwa usahihi kuna umuhimu gani?", ["Sauti", "Mifano"], [["/ch/", "chai, chakula, chupa, chungwa"], ["/sh/", "shilingi, shati, shamba, sheria"]], True),
  ex=("Andika maneno mawili yenye sauti /sh/. (alama 2)", "Shilingi na shati."),
  quiz=[("m", "Neno lenye /sh/ ni:", "shati", ["chai", "chupa", "chungwa"]), ("m", "Neno lenye /ch/ ni:", "chai", ["shati", "shamba", "sheria"]), ("t", "Kutamka vibaya kunabadilisha maana.", True)]),
 dict(name="Kusoma kwa Ufahamu: Kifungu cha Kushawishi",
  beats=[("Kifungu cha kushawishi kinataka msomaji akubali wazo au achukue hatua, kama kudai risiti anaponunua. Mwandishi hutumia hoja, mifano, takwimu, maswali ya balagha na wito. Tambua jambo analotaka kushawishi na mbinu anazotumia.", "Kutambua ushawishi", ["jambo analotaka kushawishi", "hoja na mifano", "takwimu na maswali ya balagha", "wito wa kuchukua hatua"]),
         ("Jiulize: Je, hoja zina ushahidi? Je, lugha ni ya heshima? Je, nakubaliana naye? Jibu maswali ya ufahamu kwa maneno yako, ukitaja mbinu za mwandishi, ujumbe mkuu na maana ya msamiati kama mnunuzi, muuzaji na risiti.", "Kujibu maswali", ["je, hoja zina ushahidi?", "taja mbinu za mwandishi", "eleza ujumbe mkuu", "eleza msamiati"])],
  prac=[("sort", "Je, ni mbinu ya kushawishi au la?", [("y", "Mbinu"), ("n", "Si mbinu")], [("Kutumia takwimu", "y"), ("Kutukana msomaji", "n"), ("Swali la balagha", "y"), ("Wito wa kuchukua hatua", "y"), ("Kunyamaza", "n")]),
        ("match", "Unganisha neno na maana yake", [("Mnunuzi", "Mtu anayenunua"), ("Muuzaji", "Mtu anayeuza"), ("Risiti", "Uthibitisho wa malipo"), ("Bei", "Kiasi cha pesa cha kitu")])],
  rev=("ul", "Unazingatia nini unaposoma kifungu cha kushawishi?", ["Jambo ambalo mwandishi anataka <b>kushawishi</b>.", "<b>Mbinu</b>: hoja, mifano, takwimu, maswali ya balagha.", "Kama hoja zina <b>ushahidi</b> na ujumbe mkuu."], True),
  ex=("Taja mbinu mbili za kushawishi. (alama 2)", "Hoja zenye mifano na maswali ya balagha."),
  quiz=[("m", "Kifungu cha kushawishi kina:", "hoja na wito", ["picha pekee", "ramani", "hesabu"]), ("m", "Risiti ni:", "uthibitisho wa malipo", ["bei ya kitu", "jina la duka", "ramani"]), ("t", "Takwimu zinaweza kutumika kushawishi.", True)]),
 dict(name="Insha za Kubuni: Masimulizi",
  beats=[("Insha ya masimulizi kuhusu mnunuzi inaweza kusimulia mnunuzi aliyedanganywa kwa bidhaa bandia, akadai haki yake. Anza kwa kumtambulisha mhusika, kisha onyesha tatizo, hatua alizochukua na jinsi tatizo lilivyotatuliwa.", "Kisa cha mnunuzi", ["mtambulishe mhusika", "tatizo alilokabili", "hatua alizochukua", "ufumbuzi"]),
         ("Tumia wakati uliopita, maneno ya mfuatano kama kwanza, kisha na hatimaye, mazungumzo mafupi na maelezo. Mwisho utoe funzo, kama Mnunuzi mwerevu hudai risiti. Tumia msamiati: bei, risiti, dhamana, bidhaa na malalamiko. Soma tena na usahihishe.", "Kuandika vizuri", ["wakati uliopita", "kwanza, kisha, hatimaye", "msamiati: risiti, dhamana, bidhaa", "funzo mwishoni"])],
  prac=[("order", "Panga masimulizi ya mnunuzi", ["Mnunuzi anatambulishwa", "Anapata bidhaa bandia", "Anaenda kwa muuzaji kulalamika", "Anaripoti kwa mamlaka", "Anarudishiwa pesa"]),
        ("act", "Andika kisa", "Andika kisa cha mnunuzi aliyedai haki yake.", ["Mtambulishe mhusika.", "Eleza tatizo.", "Eleza hatua alizochukua.", "Maliza kwa funzo."])],
  rev=("ul", "Unazingatia nini unapoandika insha ya masimulizi?", ["<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Matukio kwa mfuatano, wakati uliopita.", "Msamiati wa mnunuzi na <b>funzo</b> mwishoni."], True),
  ex=("Taja hatua mbili katika kisa cha mnunuzi. (alama 2)", "Kutambulisha mhusika na kueleza tatizo."),
  quiz=[("m", "Mwisho wa masimulizi una:", "funzo", ["tarehe", "bei", "anwani"]), ("m", "Msamiati wa mnunuzi ni kama:", "risiti na bei", ["jembe na shoka", "mpira na wavu", "kalamu pekee"]), ("t", "Insha ya masimulizi hutumia wakati uliopita.", True)]),
 dict(name="Ngeli ya U-U na U-YA",
  beats=[("Ngeli ya U-U ina nomino za umoja zenye kiambishi u- ambazo kwa kawaida hazina wingi, kama uji, ugali, unga, upendo, uhuru, ujana na ulevi. Upatanisho hutumia u-: Uji wangu umepoa. Ugali huu ni mtamu. Upendo wetu ni mkubwa.", "Ngeli ya U-U", ["uji, ugali, unga", "upendo, uhuru, ujana", "kwa kawaida hazina wingi", "upatanisho: u-"]),
         ("Ngeli ya U-YA ina nomino za umoja zenye u- na wingi wake ma-, kama ugonjwa-magonjwa, uovu-maovu, ugomvi-magomvi. Upatanisho wa umoja ni u-: Ugonjwa huu umemtesa. Wa wingi ni ya-: Magonjwa haya yamemtesa.", "Ngeli ya U-YA", ["ugonjwa-magonjwa", "uovu-maovu", "umoja: u-", "wingi: ya-"])],
  prac=[("sort", "Je, nomino hii ni ya ngeli ya U-U au U-YA?", [("u", "U-U"), ("y", "U-YA")], [("uji", "u"), ("ugonjwa", "y"), ("ugali", "u"), ("uovu", "y"), ("upendo", "u"), ("ugomvi", "y")]),
        ("match", "Kamilisha sentensi", [("Uji ___ umepoa (wangu)", "wangu"), ("Ugonjwa ___ umemtesa (huu)", "huu"), ("Magonjwa ___ yamemtesa (haya)", "haya"), ("Upendo ___ ni mkubwa (wetu)", "wetu")])],
  rev=("tb", "Ngeli ya U-U na U-YA hupatana vipi?", ["Ngeli", "Mfano"], [["U-U", "Uji wangu umepoa. Ugali huu ni mtamu."], ["U-YA (umoja)", "Ugonjwa huu umemtesa."], ["U-YA (wingi)", "Magonjwa haya yamemtesa."]], True),
  ex=("Andika wingi wa: Ugonjwa huu umemtesa. (alama 2)", "Magonjwa haya yamemtesa."),
  quiz=[("m", "Nomino ya ngeli ya U-U ni:", "uji", ["mtoto", "kitabu", "simu"]), ("m", "Wingi wa ugonjwa ni:", "magonjwa", ["nyugonjwa", "ugonjwa", "vigonjwa"]), ("t", "Nomino za U-U kwa kawaida hazina wingi.", True)]),
]
GAME = [("Mtu anayenunua bidhaa", "mnunuzi"), ("Mtu anayeuza bidhaa", "muuzaji"), ("Uthibitisho wa malipo", "risiti"), ("Kumfanya mtu akubali wazo", "kushawishi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
