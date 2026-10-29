"""Kiswahili Gredi ya 7: Mada 13 Utatuzi wa Mizozo"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "13-1", "Utatuzi wa Mizozo"
KIQ = ["Wahusika katika nyimbo huchambuliwaje?", "Mbinu za lugha ni zipi?", "Unaandikaje insha ya maelezo kuhusu sifa za mtu?", "Ukanushaji wa nyakati huundwaje?"]
OUT = [("a", "Kutambua na kuchambua wahusika katika wimbo na kueleza mafunzo yao"), ("b", "Kueleza maana na umuhimu wa mbinu za lugha na kuzitambua katika novela"), ("c", "Kuandika insha ya maelezo yanayodhihirisha sifa za mtu"), ("d", "Kutambua na kutumia ukanushaji wa wakati uliopita, uliopo na ujao")]
GLOSS = [("Mzozo", "Kutoelewana kati ya watu au makundi."), ("Mhusika wa wimbo", "Mtu au kiumbe anayetajwa au kuimbwa katika wimbo."), ("Tashbihi", "Ulinganisho unaotumia kama au mfano wa."), ("Sitiari", "Ulinganisho wa moja kwa moja bila kama."), ("Ukanushaji", "Kukataa au kukanusha kauli, kwa kutumia ha-, si- au -ku-."), ("Sifa", "Hali au tabia ya mtu au kitu.")]

T = [
 dict(name="Wahusika katika Nyimbo",
  beats=[("Wimbo una wahusika kama mwimbaji, anayeimbiwa na watu au viumbe wanaotajwa. Mfano: katika wimbo wa kutatua mzozo, mwimbaji anawaasa wanaogombana, na wanaogombana ndio wahusika wanaoimbiwa. Tambua wahusika katika wimbo.", "Kutambua wahusika", ["mwimbaji", "anayeimbiwa", "wanaotajwa", "wanaogombana"]),
         ("Chambua wahusika kwa kutazama matendo yao na maneno yanayowahusu. Eleza mafunzo kutokana nao: mwenye kusamehe ni mwema, mwenye kugombana huleta shida. Shiriki katika kuchanganua wahusika wa wimbo uliosikiliza.", "Kuchambua wahusika", ["tazama matendo yao", "sifa za wahusika", "eleza mafunzo", "mwenye kusamehe ni mwema"])],
  prac=[("sort", "Je, huyu ni mhusika mwema au mbaya katika wimbo wa amani?", [("m", "Mwema"), ("b", "Mbaya")], [("Anayesamehe", "m"), ("Anayeanzisha ugomvi", "b"), ("Anayepatanisha", "m"), ("Anayetukana", "b")]),
        ("act", "Chambua wimbo", "Sikiliza au imba wimbo wa amani kisha utaje wahusika wawili na mafunzo yao.", ["Imba au sikiliza wimbo.", "Taja wahusika wawili.", "Eleza sifa zao.", "Taja mafunzo."])],
  rev=("ul", "Wahusika katika nyimbo huchambuliwaje?", ["<b>Tambua</b> wahusika wa wimbo.", "Tazama <b>matendo</b> yao.", "Eleza <b>mafunzo</b> kutoka kwao."], True),
  ex=("Taja wahusika wawili katika wimbo. (alama 2)", "Mwimbaji na anayeimbiwa."),
  quiz=[("m", "Mhusika wa wimbo ni:", "mwimbaji", ["jalada", "kalamu", "daftari"]), ("m", "Mafunzo hutokana na:", "matendo ya wahusika", ["rangi ya karatasi", "idadi ya kurasa", "jina la shule"]), ("t", "Mwenye kupatanisha ni mhusika mwema.", True)]),
 dict(name="Kusoma kwa Kina: Mbinu za Lugha",
  beats=[("Mbinu za lugha ni njia za kisanaa za kutumia lugha ili ujumbe uvutie. Mifano ni tashbihi (mwepesi kama upepo), sitiari (yeye ni simba), takriri (marudio ya maneno) na methali. Hufanya kazi ya fasihi ipendeze.", "Maana na mifano", ["tashbihi: kama upepo", "sitiari: yeye ni simba", "takriri: marudio", "methali"]),
         ("Tambua mbinu za lugha katika novela, kisha ueleze umuhimu wake: husaidia kujenga picha, kusisitiza ujumbe na kuvutia msomaji. Mfano: Ugomvi ni moto, ukiuzima mapema, hautaleta madhara. Eleza mbinu iliyotumika.", "Umuhimu wake", ["jenga picha akilini", "husisitiza ujumbe", "huvutia msomaji", "Ugomvi ni moto"])],
  prac=[("sort", "Je, mbinu hii ni tashbihi au sitiari?", [("t", "Tashbihi"), ("s", "Sitiari")], [("Mwepesi kama upepo", "t"), ("Yeye ni simba", "s"), ("Ana nguvu kama ndovu", "t"), ("Ugomvi ni moto", "s")]),
        ("match", "Unganisha mbinu na mfano wake", [("Tashbihi", "Mwepesi kama upepo"), ("Sitiari", "Mtoto ni jua"), ("Takriri", "Kimbia, kimbia, kimbia"), ("Methali", "Haraka haraka haina baraka")])],
  rev=("tb", "Mbinu za lugha ni zipi?", ["Mbinu", "Mfano"], [["Tashbihi", "mwepesi kama upepo"], ["Sitiari", "yeye ni simba"], ["Takriri", "kimbia, kimbia, kimbia"]], True),
  ex=("Taja mbinu mbili za lugha. (alama 2)", "Tashbihi na sitiari."),
  quiz=[("m", "Mwepesi kama upepo ni:", "tashbihi", ["sitiari", "kitendawili", "nahau"]), ("m", "Yeye ni simba ni:", "sitiari", ["tashbihi", "takriri", "wimbo"]), ("t", "Mbinu za lugha hufanya fasihi ivutie.", True)]),
 dict(name="Insha ya Kubuni: Maelezo ya Sifa za Mtu",
  beats=[("Katika insha ya maelezo kuhusu mtu, eleza umbo lake, tabia yake, mavazi yake na matendo yake. Anza kwa kumtambulisha mtu. Mfano wa mada: Mtu ninayemheshimu kwa kutatua mizozo, kama mwalimu au mzee wa kijiji.", "Mambo ya msingi", ["tambulisha mtu", "umbo na mavazi", "tabia", "matendo"]),
         ("Eleza sifa za mtu kwa mifano, si kwa kusema tu. Mfano: Bi. Amina ni mpatanishi mwema; aliwapatanisha wanafunzi waliokuwa wakigombana. Tumia vivumishi, tashbihi na vielezi. Malizia kwa kueleza kwa nini unampenda au kumheshimu.", "Kueleza sifa", ["tumia mifano", "vivumishi na tashbihi", "matendo yanayoonyesha tabia", "eleza kwa nini unamheshimu"])],
  prac=[("order", "Panga sehemu za insha ya maelezo kuhusu mtu", ["Utangulizi: mtambulishe mtu", "Eleza umbo na mavazi", "Eleza tabia na matendo", "Toa mfano wa kitendo chake", "Hitimisho: kwa nini unamheshimu"]),
        ("act", "Eleza mtu", "Andika aya moja ukieleza sifa za mtu anayetatua mizozo.", ["Taja jina lake.", "Eleza sifa tatu.", "Toa mfano wa tendo.", "Msomee mwenzako."])],
  rev=("ul", "Unaandikaje insha ya maelezo kuhusu sifa za mtu?", ["<b>Mtambulishe</b> mtu kwanza.", "Eleza <b>umbo, tabia</b> na matendo.", "Toa <b>mifano</b> ya matendo yake."], True),
  ex=("Taja mambo mawili ya kueleza kuhusu mtu. (alama 2)", "Umbo na tabia."),
  quiz=[("m", "Katika maelezo ya mtu, tunaeleza:", "umbo na tabia", ["bei ya nguo", "gari lake", "namba ya simu"]), ("m", "Sifa huonekana kupitia:", "matendo", ["rangi ya karatasi", "kelele", "mvua"]), ("t", "Tunaweza kutumia tashbihi kueleza mtu.", True)]),
 dict(name="Ukanushaji kwa Kuzingatia Nyakati",
  beats=[("Ukanushaji ni kukataa kauli. Mimi hutumia si-, wewe hu-, yeye ha-. Wakati uliopita: kiambishi -ku-: sikusoma, hukusoma, hakusoma. Wakati uliopo: hatusomi, hamsomi, hawasomi. Wakati ujao: sitasoma, hutasoma, hatasoma.", "Viambishi vya kukanusha", ["mimi: si-", "wewe: hu-", "yeye: ha-", "uliopita: -ku-"]),
         ("Mifano ya wakati uliopita: Walipigana - Hawakupigana. Wakati uliopo: Wanapatana - Hawapatani. Wakati ujao: Watasamehe - Hawatasamehe. Kanusha sentensi: Tulitatua mzozo (Hatukutatua mzozo).", "Mifano", ["Walipigana - Hawakupigana", "Wanapatana - Hawapatani", "Watasamehe - Hawatasamehe", "Hatukutatua mzozo"])],
  prac=[("sort", "Je, kitenzi hiki cha kukanusha kiko katika wakati gani?", [("l", "Uliopita"), ("o", "Uliopo"), ("j", "Ujao")], [("hakusoma", "l"), ("hasomi", "o"), ("hatasoma", "j"), ("hawakupigana", "l"), ("hawapatani", "o"), ("hawatasamehe", "j")]),
        ("match", "Kanusha sentensi", [("Alicheza", "Hakucheza"), ("Anacheza", "Hachezi"), ("Atacheza", "Hatacheza"), ("Tulicheza", "Hatukucheza")])],
  rev=("tb", "Ukanushaji wa nyakati huundwaje?", ["Wakati", "Mfano wa yeye"], [["Uliopita", "alicheza - hakucheza"], ["Uliopo", "anacheza - hachezi"], ["Ujao", "atacheza - hatacheza"]], True),
  ex=("Kanusha: Walitatua mzozo. (alama 1)", "Hawakutatua mzozo."),
  quiz=[("m", "Ukanushaji wa alisoma ni:", "hakusoma", ["alisoma", "atasoma", "anasoma"]), ("m", "Ukanushaji wa atasoma ni:", "hatasoma", ["hakusoma", "hasomi", "asomi"]), ("t", "Ukanushaji ni kukataa kauli.", True)]),
]
GAME = [("Kutoelewana kati ya watu", "mzozo"), ("Ulinganisho unaotumia kama", "tashbihi"), ("Kukataa kauli", "ukanushaji"), ("Hali au tabia ya mtu", "sifa")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
