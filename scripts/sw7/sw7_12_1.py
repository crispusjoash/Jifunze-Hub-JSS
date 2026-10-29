"""Kiswahili Gredi ya 7: Mada 12 Magonjwa Ambukizi"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "12-1", "Magonjwa Ambukizi"
KIQ = ["Unatambuaje hoja muhimu unaposikiliza habari?", "Unasomaje kwa ufasaha?", "Hotuba ya kupasha habari ina muundo gani?", "Sentensi sahili ni nini?"]
OUT = [("a", "Kutambua na kuwasilisha hoja muhimu katika habari aliyosikiliza"), ("b", "Kusoma kifungu kwa ufasaha kwa matamshi, kasi, sauti na ishara ifaayo"), ("c", "Kuandika hotuba ya kupasha habari kwa ujumbe, lugha na muundo ufaao"), ("d", "Kutambua na kutunga sentensi sahili")]
GLOSS = [("Ugonjwa ambukizi", "Ugonjwa unaoenea kutoka kwa mtu mmoja hadi mwingine, kama mafua."), ("Hoja", "Wazo muhimu linalotolewa katika habari."), ("Hotuba", "Maneno yanayosemwa mbele ya hadhara."), ("Sentensi sahili", "Sentensi yenye wazo moja, kiima na kiarifu."), ("Kiima", "Sehemu ya sentensi inayoonyesha mtendaji."), ("Kiarifu", "Sehemu ya sentensi inayoeleza kinachofanywa.")]

T = [
 dict(name="Kusikiliza kwa Makini",
  beats=[("Kusikiliza kwa makini ni kuelekeza akili yote kwa kinachosemwa. Tambua hoja muhimu katika habari, kama jinsi ugonjwa ambukizi unavyoenea na jinsi ya kujikinga. Andika vidokezo vifupi huku ukisikiliza.", "Hoja muhimu", ["elekeza akili yote", "tambua hoja muhimu", "andika vidokezo", "usikatize"]),
         ("Baada ya kusikiliza, wasilisha hoja muhimu kwa maneno yako: ugonjwa huenea kwa hewa, kwa mikono michafu au maji machafu; hujikinga kwa kunawa mikono, kuvaa barakoa na chanjo. Jenga mazoea ya kutambua hoja ili kusikiliza vizuri.", "Kuwasilisha hoja", ["huenea kwa hewa", "mikono michafu", "kunawa mikono", "chanjo"])],
  prac=[("sort", "Je, hii ni njia ya kuenea au ya kujikinga na ugonjwa ambukizi?", [("e", "Kuenea"), ("k", "Kujikinga")], [("Mikono michafu", "e"), ("Kunawa mikono", "k"), ("Maji machafu", "e"), ("Chanjo", "k")]),
        ("act", "Sikiliza na uwasilishe", "Sikiliza habari fupi kuhusu ugonjwa ambukizi kisha uwasilishe hoja tatu.", ["Sikiliza kwa makini.", "Andika vidokezo.", "Taja hoja tatu.", "Wasilisha darasani."])],
  rev=("ul", "Unatambuaje hoja muhimu unaposikiliza habari?", ["<b>Elekeza</b> akili yote.", "Andika <b>vidokezo</b> vifupi.", "<b>Wasilisha</b> hoja kwa maneno yako."], True),
  ex=("Taja njia mbili za kujikinga na magonjwa ambukizi. (alama 2)", "Kunawa mikono na chanjo."),
  quiz=[("m", "Hoja muhimu ni:", "wazo kuu la habari", ["jina la mzungumzaji", "kelele za nje", "rangi ya shati"]), ("m", "Njia ya kujikinga ni:", "kunawa mikono", ["maji machafu", "kula bila kunawa", "kutupa taka ovyo"]), ("t", "Tunaweza kuandika vidokezo tunaposikiliza.", True)]),
 dict(name="Kusoma kwa Ufasaha",
  beats=[("Kusoma kwa ufasaha ni kusoma kwa urahisi na kwa usahihi bila kusita-sita. Tamka maneno vizuri na usome kwa kasi ifaayo. Soma kifungu kuhusu jinsi ya kujikinga na magonjwa ambukizi mbele ya wenzako.", "Matamshi na kasi", ["tamka maneno vizuri", "kasi ifaayo", "bila kusita-sita", "zingatia viakifishi"]),
         ("Tumia sauti ipasavyo: inayosikika na yenye hisia zinazofaa ujumbe. Ambatanisha ishara zinazofaa, kama kuonyesha jinsi ya kunawa mikono. Fanya mazoezi mara kwa mara ili uboreshe usomaji wako.", "Sauti na ishara", ["sauti inayosikika", "hisia zinazofaa", "ishara zinazofaa", "fanya mazoezi"])],
  prac=[("sort", "Je, kitendo hiki kinasaidia au kinaharibu usomaji?", [("s", "Kinasaidia"), ("h", "Kinaharibu")], [("Kutamka maneno vizuri", "s"), ("Kusoma kwa haraka mno", "h"), ("Kuzingatia viakifishi", "s"), ("Kunong'ona isiyosikika", "h")]),
        ("act", "Soma kwa ufasaha", "Soma kifungu kifupi kuhusu kunawa mikono mbele ya darasa.", ["Soma kimya kwanza.", "Tamka vizuri.", "Tumia sauti na ishara.", "Pokea maoni."])],
  rev=("ul", "Unasomaje kwa ufasaha?", ["<b>Tamka</b> maneno vizuri.", "Soma kwa <b>kasi</b> ifaayo.", "Tumia <b>sauti</b> na ishara zifaazo."], True),
  ex=("Taja mambo mawili yanayosaidia kusoma kwa ufasaha. (alama 2)", "Matamshi bora na kasi ifaayo."),
  quiz=[("m", "Kusoma kwa ufasaha kunahitaji:", "matamshi bora", ["kunong'ona", "kusoma bila kujali", "kusoma kwa kasi mno"]), ("m", "Tunaboresha usomaji kwa:", "kufanya mazoezi", ["kuacha kusoma", "kulala", "kuchelewa"]), ("t", "Tunazingatia viakifishi tunaposoma.", True)]),
 dict(name="Hotuba ya Kupasha Habari",
  beats=[("Hotuba ni maneno yanayosemwa mbele ya hadhara. Hotuba ya kupasha habari hutoa ujumbe kwa wasikilizaji, kwa mfano hotuba ya kuwaeleza wanafunzi jinsi ya kujikinga na kipindupindu. Hutumia lugha ya heshima na wazi.", "Maana ya hotuba", ["maneno mbele ya hadhara", "hutoa ujumbe", "lugha ya heshima", "mfano: kujikinga na kipindupindu"]),
         ("Muundo wake: anza kwa kuwasalimu wageni (Mheshimiwa mgeni rasmi, walimu na wanafunzi), utangulizi wa mada, mwili wenye hoja zilizopangwa, hitimisho na shukrani. Andika hotuba fupi kwa muundo huu.", "Muundo wa hotuba", ["salamu kwa wageni", "utangulizi wa mada", "mwili wenye hoja", "hitimisho na shukrani"])],
  prac=[("order", "Panga sehemu za hotuba", ["Salamu kwa wageni", "Utangulizi wa mada", "Hoja za mwili", "Hitimisho", "Shukrani"]),
        ("act", "Andika hotuba", "Andika hotuba fupi ya kuwaeleza wanafunzi jinsi ya kujikinga na magonjwa ambukizi.", ["Anza kwa salamu.", "Eleza hoja tatu.", "Hitimisha.", "Toa shukrani."])],
  rev=("ol", "Hotuba ya kupasha habari ina muundo gani?", ["Salamu kwa wageni", "Utangulizi wa mada", "Mwili wenye hoja", "Hitimisho na shukrani"]),
  ex=("Hotuba huanza kwa nini? (alama 1)", "Kwa salamu kwa wageni."),
  quiz=[("m", "Hotuba husemwa mbele ya:", "hadhara", ["kioo", "kompyuta tu", "mnyama"]), ("m", "Hotuba humalizika kwa:", "hitimisho na shukrani", ["salamu", "swali", "wimbo tu"]), ("t", "Hotuba hutumia lugha ya heshima.", True)]),
 dict(name="Aina za Sentensi: Sentensi Sahili",
  beats=[("Sentensi sahili ni sentensi yenye wazo moja na kitenzi kimoja kikuu. Ina kiima na kiarifu. Kiima ni mtendaji, kiarifu ni kinachofanywa. Mifano: Wanafunzi wanaosha mikono. Daktari anatibu wagonjwa.", "Sentensi sahili", ["wazo moja", "kiima na kiarifu", "kiima: mtendaji", "kiarifu: kinachofanywa"]),
         ("Tambua kiima na kiarifu katika sentensi: Mama (kiima) anaosha mboga (kiarifu). Tunga sentensi sahili kuhusu afya. Mfano: Chanjo hulinda watoto. Sentensi sahili inaweza kuwa fupi au ndefu ikiwa ina wazo moja.", "Kiima na kiarifu", ["Mama - kiima", "anaosha mboga - kiarifu", "Chanjo hulinda watoto", "wazo moja tu"])],
  prac=[("sort", "Je, sehemu hii ni kiima au kiarifu?", [("k", "Kiima"), ("a", "Kiarifu")], [("Daktari", "k"), ("anatibu wagonjwa", "a"), ("Wanafunzi", "k"), ("wanaosha mikono", "a")]),
        ("act", "Tunga sentensi", "Tunga sentensi tatu sahili kuhusu kujikinga na magonjwa.", ["Andika kiima.", "Andika kiarifu.", "Unganisha.", "Msomee mwenzako."])],
  rev=("tb", "Sentensi sahili ni nini?", ["Sehemu", "Maelezo"], [["Kiima", "Mtendaji wa kitendo"], ["Kiarifu", "Kinachofanywa na mtendaji"]], True),
  ex=("Taja kiima: Daktari anatibu wagonjwa. (alama 1)", "Daktari."),
  quiz=[("m", "Sentensi sahili ina:", "wazo moja", ["mawazo mengi", "hakuna kitenzi", "maswali mawili"]), ("m", "Kiima cha: Mama anapika ni:", "Mama", ["anapika", "chakula", "jikoni"]), ("t", "Sentensi sahili ina kiima na kiarifu.", True)]),
]
GAME = [("Ugonjwa unaoenea kwa mtu mwingine", "ambukizi"), ("Maneno mbele ya hadhara", "hotuba"), ("Sehemu ya sentensi inayoonyesha mtendaji", "kiima"), ("Wazo muhimu katika habari", "hoja")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
