"""Kiswahili Gredi ya 9: Mada 3 Utunzaji wa Wanyama"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "3-1", "Utunzaji wa Wanyama"
KIQ = ["Tunatumia semi katika mazungumzo kwa nini?", "Je, shairi huwasilisha ujumbe vipi?", "Unazingatia nini unapoandika insha ya masimulizi?", "Vihusishi vya ulinganisho hutumiwaje?"]
OUT = [("a", "Kueleza maana na matumizi ya tashbihi, sitiari na methali"), ("b", "Kusoma shairi kwa kina na kueleza ujumbe, mtindo na maudhui"), ("c", "Kuandika insha ya masimulizi kwa kuzingatia sehemu zake"), ("d", "Kutumia vihusishi vilinganishi na kihusishi na ipasavyo")]
GLOSS = [("Semi", "Maneno ya kisanaa yenye maana ya ndani, kama methali na nahau."), ("Tashbihi", "Semi inayolinganisha vitu viwili kwa kutumia kama, mithili ya, ja au kuliko."), ("Sitiari", "Semi inayosema kitu ni kingine bila kutumia kama."), ("Methali", "Msemo mfupi wenye hekima na funzo."), ("Ushairi", "Utungo wenye mpangilio wa mistari, mizani na vina."),
         ("Ubeti", "Kipande cha shairi chenye mistari kadhaa."), ("Masimulizi", "Insha inayosimulia matukio kwa mfuatano."), ("Kihusishi cha ulinganisho", "Kihusishi kinacholinganisha vitu, kama kuliko na mithili ya.")]

T = [
 dict(name="Semi: Tashbihi, Sitiari na Methali",
  beats=[("Tashbihi hulinganisha vitu viwili kwa kutumia kama, mithili ya, ja, kuliko au sawa na. Mfano: Mbwa wetu ni mwerevu kama mbweha. Sitiari husema kitu ni kingine moja kwa moja. Mfano: Ng'ombe huyu ni hazina yetu.", "Tashbihi na sitiari", ["tashbihi: hutumia kama, mithili ya", "mfano: mwerevu kama mbweha", "sitiari: husema moja kwa moja", "mfano: ng'ombe ni hazina"]),
         ("Methali ni msemo mfupi wenye hekima. Mifano: Mchagua jembe si mkulima; Mgeni njoo mwenyeji apone; Usipoziba ufa utajenga ukuta. Methali hutupa mafunzo kuhusu maisha na kuhusu kutunza wanyama na viumbe vingine.", "Methali", ["msemo mfupi wenye hekima", "hutupa funzo la maisha", "Usipoziba ufa utajenga ukuta", "Haraka haraka haina baraka"])],
  prac=[("sort", "Je, semi hii ni tashbihi au sitiari?", [("t", "Tashbihi"), ("s", "Sitiari")], [("Ana kasi kama duma", "t"), ("Yeye ni simba wa vita", "s"), ("Mweupe mithili ya theluji", "t"), ("Mwalimu ni taa ya jamii", "s")]),
        ("match", "Unganisha methali na maana yake", [("Haraka haraka haina baraka", "Kufanya kitu kwa pupa huharibu"), ("Usipoziba ufa utajenga ukuta", "Tatua tatizo mapema"), ("Mgeni njoo mwenyeji apone", "Wageni huleta manufaa"), ("Subira huvuta heri", "Uvumilivu una baraka")])],
  rev=("tb", "Tunatumia semi katika mazungumzo kwa nini?", ["Semi", "Maana"], [["Tashbihi", "Hulinganisha vitu viwili kwa kutumia kama, mithili ya"], ["Sitiari", "Husema kitu ni kingine moja kwa moja"], ["Methali", "Msemo mfupi wenye hekima na funzo"]], True),
  ex=("Toa mfano mmoja wa tashbihi. (alama 1)", "Ana kasi kama duma."),
  quiz=[("m", "Tashbihi hutumia neno:", "kama", ["lakini", "ingawa", "hata"]), ("m", "Sitiari husema kitu:", "ni kingine moja kwa moja", ["hakipo", "ni kikubwa", "kimepotea"]), ("t", "Methali hutupa mafunzo ya maisha.", True)]),
 dict(name="Kusoma kwa Kina: Ushairi",
  beats=[("Ushairi ni utungo wenye mpangilio. Shairi lina ubeti, mistari, mizani (idadi ya silabi) na vina (miisho ya sauti). Soma shairi kwa sauti, kisha tambua ubeti, mistari na vina, na uone kama lina mpangilio wa kudumu.", "Muundo wa shairi", ["ubeti: kipande cha shairi", "mstari: safu moja", "mizani: idadi ya silabi", "vina: miisho ya sauti"]),
         ("Baada ya kusoma, eleza mada ya shairi, ujumbe wake, toni na hisia za mwandishi, na semi zilizotumika. Shairi kuhusu utunzaji wa wanyama hufundisha huruma, kuwalisha, kuwapa makazi na kuwatibu wanyama wetu.", "Ujumbe wa shairi", ["mada na ujumbe", "toni na hisia", "semi zilizotumika", "funzo la huruma kwa wanyama"])],
  prac=[("match", "Unganisha kipengele cha shairi na maana yake", [("Ubeti", "Kipande cha shairi"), ("Mizani", "Idadi ya silabi katika mstari"), ("Vina", "Miisho ya sauti inayofanana"), ("Mada", "Jambo kuu linalozungumziwa")]),
        ("act", "Soma shairi", "Soma shairi kuhusu wanyama kwa sauti.", ["Soma shairi mara mbili.", "Tambua ubeti na vina.", "Eleza ujumbe wake.", "Wasilisha kwa wenzako."])],
  rev=("ul", "Je, shairi huwasilisha ujumbe vipi?", ["Kupitia <b>ubeti</b>, <b>mistari</b>, <b>mizani</b> na <b>vina</b>.", "Kupitia semi na taswira.", "Mada ya shairi la wanyama: huruma na utunzaji."], True),
  ex=("Mizani ni nini katika shairi? (alama 1)", "Idadi ya silabi katika mstari."),
  quiz=[("m", "Kipande cha shairi huitwa:", "ubeti", ["sura", "ukurasa", "kichwa"]), ("m", "Vina ni:", "miisho ya sauti inayofanana", ["majina ya watu", "idadi ya ubeti", "jina la mshairi"]), ("t", "Shairi linaweza kuwa na ujumbe wa kutunza wanyama.", True)]),
 dict(name="Insha za Kubuni: Masimulizi",
  beats=[("Insha ya masimulizi husimulia tukio kwa mfuatano. Ina kichwa, utangulizi unaotambulisha wahusika na mahali, kiini chenye matukio yanayofuatana, na hitimisho lenye funzo. Mfano wa kichwa: Siku Niliyomwokoa Mbwa.", "Sehemu za masimulizi", ["kichwa", "utangulizi: wahusika na mahali", "kiini: matukio kwa mfuatano", "hitimisho: funzo"]),
         ("Tumia wakati uliopita, sentensi zenye mtiririko, maneno ya mfuatano kama kwanza, kisha, baadaye na mwishowe, pamoja na semi na methali. Mwanzo ukivutia na mwisho ukiwa na funzo, insha huwa nzuri.", "Kuandika vizuri", ["wakati uliopita", "kwanza, kisha, baadaye, mwishowe", "semi na methali", "mwanzo wa kuvutia"])],
  prac=[("order", "Panga sehemu za insha ya masimulizi", ["Kichwa", "Utangulizi", "Matukio ya kiini", "Hitimisho lenye funzo"]),
        ("act", "Andika masimulizi", "Andika insha kuhusu siku ulipomtunza mnyama.", ["Chagua kichwa.", "Tambulisha wahusika na mahali.", "Simulia matukio kwa mfuatano.", "Maliza kwa funzo."])],
  rev=("ul", "Unazingatia nini unapoandika insha ya masimulizi?", ["<b>Kichwa</b> kinachovutia.", "<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Matukio kwa mfuatano, wakati uliopita.", "Semi, methali na funzo."]),
  ex=("Taja sehemu tatu za insha ya masimulizi. (alama 3)", "Utangulizi, kiini na hitimisho."),
  quiz=[("m", "Insha ya masimulizi husimulia:", "tukio kwa mfuatano", ["orodha ya majina", "barua rasmi", "hotuba"]), ("m", "Hitimisho la masimulizi lina:", "funzo", ["orodha", "anwani", "tarehe"]), ("t", "Insha ya masimulizi hutumia maneno ya mfuatano kama kisha na baadaye.", True)]),
 dict(name="Vihusishi Vilinganishi na Kihusishi na",
  beats=[("Vihusishi vilinganishi hulinganisha vitu: kuliko, kama, mithili ya, sawa na, afadhali. Mfano: Ng'ombe ana nguvu kuliko mbuzi. Farasi anakimbia mithili ya upepo. Paka ni mdogo kuliko mbwa.", "Vilinganishi", ["kuliko: nguvu kuliko mbuzi", "kama: mwerevu kama mbweha", "mithili ya: mithili ya upepo", "sawa na"]),
         ("Kihusishi na hutumika kwa njia tatu. Kuonyesha pamoja: nilitembea na mbwa wangu. Kuonyesha mtendaji: ng'ombe aliumwa na nzi. Kuunganisha vitu viwili: mbuzi na kondoo. Hutofautiana na kihusishi kwa, kinachoonyesha kifaa.", "Kihusishi na", ["pamoja: na mbwa wangu", "mtendaji: aliumwa na nzi", "kuunganisha: mbuzi na kondoo", "kwa: kifaa"])],
  prac=[("sort", "Je, kihusishi hiki hulinganisha au huunganisha?", [("l", "Hulinganisha"), ("u", "Huunganisha")], [("Kuliko", "l"), ("Na", "u"), ("Mithili ya", "l"), ("Sawa na", "l"), ("Pamoja na", "u")]),
        ("match", "Kamilisha ulinganisho", [("Mbwa ni mkubwa ___ paka", "kuliko"), ("Ana kasi ___ duma", "kama"), ("Anaruka ___ ya swala", "mithili"), ("Nilikuja ___ mbwa wangu", "na")])],
  rev=("tb", "Vihusishi vya ulinganisho hutumiwaje?", ["Kihusishi", "Mfano"], [["Kuliko", "Ng'ombe ana nguvu kuliko mbuzi"], ["Kama", "Mwerevu kama mbweha"], ["Mithili ya", "Anakimbia mithili ya upepo"], ["Na", "Nilitembea na mbwa wangu"]], True),
  ex=("Andika sentensi moja yenye kihusishi kuliko. (alama 2)", "Farasi ni mkubwa kuliko punda."),
  quiz=[("m", "Kihusishi cha ulinganisho ni:", "kuliko", ["jana", "kesho", "kwa mfano"]), ("m", "Kamilisha: Simba ana nguvu ___ paka", "kuliko", ["jana", "ndani", "ya"]), ("t", "Kihusishi na kinaweza kuonyesha mtendaji.", True)]),
]
GAME = [("Semi inayolinganisha kwa kama", "tashbihi"), ("Msemo mfupi wenye hekima", "methali"), ("Kipande cha shairi", "ubeti"), ("Kihusishi cha ulinganisho", "kuliko")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
