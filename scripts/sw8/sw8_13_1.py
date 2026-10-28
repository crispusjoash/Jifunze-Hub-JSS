"""Kiswahili Gredi ya 8: Mada 13 Heshima kwa Tamaduni za Wengine"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "13-1", "Heshima kwa Tamaduni za Wengine"
KIQ = ["Wahusika katika hadithi hutambuliwaje?", "Mbinu za lugha zina nafasi gani katika kazi ya fasihi?", "Insha ya maelezo huandikwaje?", "Ukanushaji wa hali ya mazoea hufanywaje?"]
OUT = [("a", "Kutambua wahusika katika hadithi na kueleza sifa zao"), ("b", "Kusoma kwa kina kutambua mbinu za lugha"), ("c", "Kuandika insha ya maelezo kuhusu utamaduni"), ("d", "Kukanusha sentensi katika hali ya mazoea")]
GLOSS = [("Utamaduni", "Mtindo wa maisha wa jamii, ikiwemo chakula, mavazi, lugha, desturi na imani."), ("Heshima", "Kuwathamini wengine na utamaduni wao."), ("Mbinu za lugha", "Njia za kupamba lugha, kama tashbihi, sitiari na takriri."), ("Tashbihi", "Ulinganisho kwa kutumia kama au mithili ya."), ("Sitiari", "Ulinganisho wa moja kwa moja bila kama."),
         ("Takriri", "Kurudia neno au kifungu kwa msisitizo."), ("Ukanushaji", "Kugeuza sentensi ya kauli kuwa ya kukataa."), ("Desturi", "Mila na mazoea ya jamii.")]

T = [
 dict(name="Hadithi: Wahusika",
  beats=[("Wahusika ni watu au viumbe katika hadithi. Mhusika mkuu huendesha hadithi; wahusika wasaidizi humsaidia; wapinzani humpinga. Tambua wahusika kwa majina, jukumu lao na kile wanachosema na kutenda. Hadithi kuhusu tamaduni mbalimbali huwa na wahusika kutoka jamii tofauti.", "Wahusika", ["mhusika mkuu", "wasaidizi na wapinzani", "jina na jukumu", "wanachosema na kutenda"]),
         ("Eleza sifa za mhusika kwa ushahidi, kama: Mama Amina ni mkarimu kwa kuwa aliwakaribisha wageni wa jamii nyingine nyumbani kwake. Eleza pia anachotufundisha: kuheshimu tamaduni za wengine. Simulia hadithi ukitumia sauti tofauti kwa kila mhusika.", "Sifa na ushahidi", ["sifa ya mhusika", "ushahidi kutoka hadithi", "anachotufundisha", "sauti tofauti kwa kila mhusika"])],
  prac=[("match", "Unganisha sifa na ushahidi", [("Mkarimu", "Aliwakaribisha wageni"), ("Mwenye heshima", "Alijifunza lugha ya wageni"), ("Mwenye kiburi", "Alidharau desturi za wengine"), ("Jasiri", "Alisema ukweli mbele ya wote")]),
        ("act", "Eleza wahusika", "Eleza wahusika wawili wa hadithi unayoijua.", ["Taja majina.", "Eleza sifa.", "Toa ushahidi.", "Eleza funzo."])],
  rev=("ul", "Wahusika katika hadithi hutambuliwaje?", ["Kwa <b>majina</b> na jukumu lao.", "Kwa wanachosema na <b>wanachotenda</b>.", "Sifa hutolewa kwa <b>ushahidi</b> kutoka hadithi."], True),
  ex=("Taja aina mbili za wahusika. (alama 2)", "Mhusika mkuu na mhusika msaidizi."),
  quiz=[("m", "Mhusika mkuu:", "huendesha hadithi", ["hajulikani", "ni mwandishi", "ni msomaji"]), ("m", "Sifa ya mhusika hutolewa kwa:", "ushahidi", ["kubahatisha", "ndoto", "wimbo"]), ("t", "Wahusika wanaweza kutoka jamii tofauti.", True)]),
 dict(name="Kusoma kwa Kina: Mbinu za Lugha",
  beats=[("Mbinu za lugha ni njia za kupamba lugha katika kazi ya fasihi. Tashbihi hulinganisha kwa kutumia kama au mithili ya: Ukarimu wake ni kama mto. Sitiari husema moja kwa moja: Yeye ni jua la jamii. Takriri hurudia neno: Heshima, heshima ni msingi wa amani.", "Tashbihi, sitiari na takriri", ["tashbihi: kama, mithili ya", "sitiari: moja kwa moja", "takriri: kurudia", "hupamba lugha"]),
         ("Mbinu nyingine ni methali, nahau, tashihisi (kupa kitu sifa za binadamu: Upepo ulinong'ona), taswira (picha akilini) na chuku (kutia chumvi). Katika kila mbinu, taja, nukuu na ueleze athari yake, kwa mfano kuonyesha ukubwa wa heshima. Tumia mbinu katika sentensi zako.", "Mbinu nyingine", ["methali na nahau", "tashihisi: upepo ulinong'ona", "taswira na chuku", "taja, nukuu, eleza athari"])],
  prac=[("sort", "Je, ni tashbihi au sitiari?", [("t", "Tashbihi"), ("s", "Sitiari")], [("Ana kasi kama duma", "t"), ("Yeye ni simba wa vita", "s"), ("Mweupe mithili ya theluji", "t"), ("Mwalimu ni taa ya jamii", "s")]),
        ("act", "Tumia mbinu", "Andika sentensi tatu zenye tashbihi, sitiari na takriri.", ["Andika tashbihi.", "Andika sitiari.", "Andika takriri.", "Msomee mwenzako."])],
  rev=("tb", "Mbinu za lugha zina nafasi gani katika kazi ya fasihi?", ["Mbinu", "Mfano"], [["Tashbihi", "ukarimu wake ni kama mto"], ["Sitiari", "yeye ni jua la jamii"], ["Takriri", "heshima, heshima ni msingi"], ["Tashihisi", "upepo ulinong'ona"]], True),
  ex=("Toa mfano mmoja wa tashbihi. (alama 1)", "Ana kasi kama duma."),
  quiz=[("m", "Tashbihi hutumia neno:", "kama", ["lakini", "ingawa", "hata"]), ("m", "Takriri ni:", "kurudia neno kwa msisitizo", ["kuimba", "kuhesabu", "kuruka"]), ("t", "Mbinu za lugha hupamba kazi ya fasihi.", True)]),
 dict(name="Insha za Kubuni: Maelezo",
  beats=[("Insha ya maelezo kuhusu utamaduni inaweza kueleza sherehe ya jamii nyingine, kama harusi ya kitamaduni. Eleza mahali, watu, mavazi, vyakula, ngoma na hisia zako. Tumia vivumishi, vielezi na mbinu za lugha zinazochora picha akilini.", "Maelezo ya sherehe", ["mahali na watu", "mavazi na vyakula", "ngoma na nyimbo", "hisia zako"]),
         ("Panga insha: kichwa cha kuvutia, utangulizi unaotambulisha sherehe, kiini chenye sehemu zake kwa utaratibu na hitimisho lenye maoni yako, kama umuhimu wa kuheshimu tamaduni za wengine. Tumia lugha fasaha, aya zinazoeleweka na uakifishaji sahihi. Soma tena na usahihishe.", "Kupanga insha", ["kichwa na utangulizi", "kiini: sehemu kwa utaratibu", "hitimisho: heshima kwa wengine", "soma tena na usahihishe"])],
  prac=[("order", "Panga insha ya maelezo", ["Kichwa", "Utangulizi", "Maelezo ya mavazi na vyakula", "Maelezo ya ngoma na nyimbo", "Hitimisho"]),
        ("act", "Eleza sherehe", "Eleza sherehe ya kitamaduni uliyoiona au kusikia.", ["Eleza mahali na watu.", "Eleza mavazi na vyakula.", "Eleza hisia zako.", "Maliza kwa maoni."])],
  rev=("ul", "Insha ya maelezo huandikwaje?", ["<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Maelezo ya <b>undani</b> kwa mpangilio.", "Lugha fasaha na <b>mbinu za lugha</b>."], True),
  ex=("Taja sehemu tatu za insha ya maelezo. (alama 3)", "Utangulizi, kiini na hitimisho."),
  quiz=[("m", "Insha ya maelezo:", "hueleza kwa undani", ["husimulia tu", "hutaja jina tu", "huuliza maswali"]), ("m", "Hitimisho hutoa:", "maoni ya mwandishi", ["anwani", "tarehe", "orodha"]), ("t", "Tunapaswa kuheshimu tamaduni za wengine.", True)]),
 dict(name="Ukanushaji kwa Kuzingatia Hali: Hali ya Mazoea",
  beats=[("Hali ya mazoea huonyesha jambo linalofanywa mara kwa mara kwa kiambishi hu-: Yeye hupika. Ukanushaji wake hufanywa kwa kutumia kitenzi cha kawaida cha kukanusha, ambapo hu- hubadilishwa. Mfano: Yeye hupika → Yeye hapiki. Wao huimba → Wao hawaimbi. Mimi hucheza → Mimi sichezi.", "Kukanusha mazoea", ["Yeye hupika → hapiki", "Wao huimba → hawaimbi", "Mimi hucheza → sichezi", "tumia viambishi vya kukanusha"]),
         ("Viambishi vya ukanushaji ni si- (mimi), hu- (wewe), ha- (yeye), hatu- (sisi), ham- (nyinyi) na hawa- (wao). Mifano: Mimi sipendi, wewe hupendi, yeye hapendi, sisi hatupendi, nyinyi hampendi, wao hawapendi. Tumia ukanushaji kusema mambo ambayo hatufanyi kwa heshima: Hatudharau desturi za wengine.", "Viambishi vya ukanushaji", ["si- (mimi)", "hu- (wewe)", "ha- (yeye)", "hatu-, ham-, hawa-"])],
  prac=[("match", "Kanusha sentensi", [("Yeye hupika", "Yeye hapiki"), ("Wao huimba", "Wao hawaimbi"), ("Mimi hucheza", "Mimi sichezi"), ("Sisi hupenda", "Sisi hatupendi")]),
        ("sort", "Je, kitenzi kimekanushwa?", [("y", "Kimekanushwa"), ("n", "Hakijakanushwa")], [("hapiki", "y"), ("hupika", "n"), ("hawaimbi", "y"), ("huimba", "n"), ("sichezi", "y")])],
  rev=("tb", "Ukanushaji wa hali ya mazoea hufanywaje?", ["Nafsi", "Mfano wa kukanusha"], [["Mimi", "sipendi"], ["Wewe", "hupendi"], ["Yeye", "hapendi"], ["Sisi", "hatupendi"], ["Nyinyi", "hampendi"], ["Wao", "hawapendi"]], True),
  ex=("Kanusha: Wao huimba. (alama 1)", "Wao hawaimbi."),
  quiz=[("m", "Ukanushaji wa mimi ni:", "si-", ["ha-", "hu-", "hatu-"]), ("m", "Kanusha: Yeye hupika", "Yeye hapiki", ["Yeye hupika", "Yeye alipika", "Yeye atapika"]), ("t", "Ukanushaji hugeuza sentensi iwe ya kukataa.", True)]),
]
GAME = [("Mtindo wa maisha wa jamii", "utamaduni"), ("Kuwathamini wengine", "heshima"), ("Kurudia neno kwa msisitizo", "takriri"), ("Kugeuza sentensi iwe ya kukataa", "ukanushaji")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
