"""Kiswahili Gredi ya 8: Mada 3 Dhiki Zinazokumba Wanyama"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "3-1", "Dhiki Zinazokumba Wanyama"
KIQ = ["Mighani ni nini na ina umuhimu gani?", "Tamthilia huwasilisha ujumbe vipi?", "Unazingatia nini unapoandika insha ya masimulizi?", "Vimilikishi na visisitizi hutumiwaje?"]
OUT = [("a", "Kueleza sifa za mighani na kuisimulia"), ("b", "Kusoma tamthilia kwa kina na kueleza ujumbe wake"), ("c", "Kuandika insha ya masimulizi kuhusu wanyama"), ("d", "Kutumia vimilikishi na visisitizi ipasavyo")]
GLOSS = [("Dhiki", "Hali ya shida au mateso."), ("Mighani", "Hadithi za mashujaa, kama Fumo Liyongo."), ("Shujaa", "Mtu mwenye ujasiri aliyefanya mambo makubwa kwa ajili ya jamii."), ("Tamthilia", "Kazi ya sanaa iliyoandikwa ili itendwe jukwaani."), ("Kitendo", "Sehemu kuu ya tamthilia."),
         ("Kimilikishi", "Kiwakilishi kinachoonyesha umiliki, kama wangu na chake."), ("Kisisitizi", "Kiwakilishi kinachosisitiza, kama yeye mwenyewe."), ("Msimulizi", "Mtu anayesimulia hadithi.")]

T = [
 dict(name="Hadithi: Mighani",
  beats=[("Mighani ni hadithi za mashujaa, watu wenye ujasiri waliofanya mambo makubwa kwa jamii zao. Mifano ni Fumo Liyongo wa Pate, Mwindo na Lwanda Magere. Mighani husimuliwa kwa ujasiri na heshima, na husifu matendo ya shujaa.", "Mighani", ["hadithi za mashujaa", "Fumo Liyongo, Lwanda Magere", "husifu matendo ya shujaa", "ujasiri na heshima"]),
         ("Sifa za mighani ni shujaa mwenye nguvu au akili isiyo ya kawaida, matukio ya kustaajabisha, mapambano dhidi ya adui, na funzo kwa jamii. Simulia mighani kwa kuanza kwa utangulizi, kueleza matukio kwa mfuatano, kutumia sauti na ishara, na kutoa funzo. Pia fikiria shujaa anayewatetea wanyama.", "Sifa na usimulizi", ["shujaa mwenye uwezo wa kipekee", "matukio ya kustaajabisha", "pambano dhidi ya adui", "funzo kwa jamii"])],
  prac=[("sort", "Je, ni sifa ya mighani au la?", [("y", "Sifa ya mighani"), ("n", "Si sifa")], [("Shujaa mwenye nguvu za kipekee", "y"), ("Orodha ya bei", "n"), ("Pambano dhidi ya adui", "y"), ("Matukio ya kustaajabisha", "y"), ("Ramani ya mji", "n")]),
        ("act", "Simulia mighani", "Simulia mighani unayoijua.", ["Chagua shujaa.", "Panga matukio.", "Simulia kwa ishara.", "Eleza funzo."])],
  rev=("ul", "Mighani ni nini na ina umuhimu gani?", ["Ni <b>hadithi za mashujaa</b> na matendo yao.", "Sifa: shujaa, matukio ya kustaajabisha, <b>pambano</b> na funzo.", "Hufundisha ujasiri na kuthamini jamii."], True),
  ex=("Taja shujaa mmoja wa mighani. (alama 1)", "Fumo Liyongo."),
  quiz=[("m", "Mighani ni hadithi za:", "mashujaa", ["wanyama tu", "wafanyabiashara", "wavuvi"]), ("m", "Shujaa wa mighani ni:", "Fumo Liyongo", ["Abunuwasi", "Sungura", "Mwalimu"]), ("t", "Mighani hutoa funzo kwa jamii.", True)]),
 dict(name="Kusoma kwa Kina: Tamthilia",
  beats=[("Tamthilia ni kazi ya fasihi iliyoandikwa ili itendwe jukwaani. Ina wahusika, mazungumzo, kitendo, ploti, mandhari na ujumbe. Imegawanywa katika vitendo na maonyesho. Maelekezo ya jukwaani huwaongoza waigizaji jinsi ya kutenda.", "Tamthilia", ["wahusika na mazungumzo", "ploti na mandhari", "vitendo na maonyesho", "maelekezo ya jukwaani"]),
         ("Soma tamthilia kuhusu dhiki za wanyama kwa kina: tambua wahusika wakuu, mgogoro, jinsi unavyotatuliwa na ujumbe, kama vile kuwajali wanyama. Igizeni sehemu ya tamthilia kwa makundi, mkitumia sauti, ishara na mavazi. Jibu maswali kuhusu wahusika na ujumbe.", "Kuchambua tamthilia", ["wahusika wakuu", "mgogoro na ufumbuzi", "ujumbe wa tamthilia", "igiza sehemu ya tamthilia"])],
  prac=[("match", "Unganisha kipengele na maana yake", [("Mgogoro", "Mvutano unaoendesha tukio"), ("Ploti", "Msuko wa matukio"), ("Mandhari", "Mahali na wakati"), ("Maelekezo ya jukwaani", "Ushauri kwa waigizaji")]),
        ("act", "Igiza", "Igizeni sehemu ya tamthilia.", ["Chagua wahusika.", "Soma maelekezo ya jukwaani.", "Igiza kwa ishara.", "Eleza ujumbe."])],
  rev=("ul", "Tamthilia huwasilisha ujumbe vipi?", ["Kupitia <b>wahusika</b> na mazungumzo yao.", "Kupitia <b>mgogoro</b> na jinsi unavyotatuliwa.", "Kupitia <b>mandhari</b> na maelekezo ya jukwaani."], True),
  ex=("Taja vipengele viwili vya tamthilia. (alama 2)", "Wahusika na ploti."),
  quiz=[("m", "Tamthilia imeandikwa ili:", "itendwe jukwaani", ["ipigwe chapa tu", "iimbwe", "ichorwe"]), ("m", "Mgogoro ni:", "mvutano unaoendesha tukio", ["jina la mhusika", "ukurasa", "jalada"]), ("t", "Tamthilia ina wahusika na mazungumzo.", True)]),
 dict(name="Insha za Kubuni: Masimulizi",
  beats=[("Insha ya masimulizi husimulia tukio kwa mfuatano. Ina kichwa, utangulizi unaotambulisha wahusika na mahali, kiini chenye matukio yanayofuatana, na hitimisho lenye funzo. Mfano wa kichwa: Siku Niliyomwokoa Paka.", "Sehemu za masimulizi", ["kichwa", "utangulizi: wahusika na mahali", "kiini: matukio kwa mfuatano", "hitimisho: funzo"]),
         ("Tumia wakati uliopita, maneno ya mfuatano kama kwanza, kisha, baadaye na mwishowe, mazungumzo mafupi na maelezo. Mfano: Kwanza nilimwona paka akitetemeka kwa baridi. Kisha nilimchukua nyumbani. Mwishowe nilijifunza kuwajali wanyama. Soma tena na usahihishe.", "Kuandika vizuri", ["wakati uliopita", "kwanza, kisha, baadaye, mwishowe", "mazungumzo na maelezo", "soma tena na usahihishe"])],
  prac=[("order", "Panga sehemu za masimulizi", ["Kichwa", "Utangulizi", "Matukio ya kiini", "Hitimisho lenye funzo"]),
        ("act", "Andika masimulizi", "Andika insha kuhusu siku uliyemsaidia mnyama.", ["Chagua kichwa.", "Tambulisha wahusika.", "Simulia matukio kwa mfuatano.", "Maliza kwa funzo."])],
  rev=("ul", "Unazingatia nini unapoandika insha ya masimulizi?", ["<b>Kichwa</b>, utangulizi, kiini na hitimisho.", "Matukio kwa <b>mfuatano</b>, wakati uliopita.", "Mazungumzo, maelezo na <b>funzo</b>."], True),
  ex=("Taja sehemu tatu za insha ya masimulizi. (alama 3)", "Utangulizi, kiini na hitimisho."),
  quiz=[("m", "Insha ya masimulizi husimulia:", "tukio kwa mfuatano", ["orodha", "barua rasmi", "hotuba"]), ("m", "Neno la mfuatano ni:", "kisha", ["lakini", "ingawa", "kwa sababu"]), ("t", "Hitimisho la masimulizi lina funzo.", True)]),
 dict(name="Viwakilishi Vimilikishi na Visisitizi",
  beats=[("Vimilikishi huonyesha umiliki: wangu, wako, wake, wetu, wenu, wao (kwa ngeli ya A-WA na U-I); changu, chako, chake (KI-VI). Mfano: Ng'ombe wangu ni mnyonge. Kitabu chake ni kizuri. Vimilikishi hubadilika kulingana na ngeli.", "Vimilikishi", ["wangu, wako, wake", "wetu, wenu, wao", "changu, chako, chake", "hubadilika kwa ngeli"]),
         ("Visisitizi hutoa msisitizo: mimi mwenyewe, wewe mwenyewe, yeye mwenyewe, sisi wenyewe, nyinyi wenyewe, wao wenyewe. Mfano: Mimi mwenyewe nililisha mbwa. Wao wenyewe waliwasaidia wanyama. Hutumika kusisitiza kwamba mtu alitenda jambo bila msaada.", "Visisitizi", ["mimi mwenyewe, wewe mwenyewe", "yeye mwenyewe", "sisi wenyewe, wao wenyewe", "husisitiza"])],
  prac=[("match", "Kamilisha sentensi", [("Mbwa ___ ni mkubwa (wa kwangu)", "wangu"), ("Kitabu ___ ni kizuri (cha kwake)", "chake"), ("Mimi ___ nililisha mbwa", "mwenyewe"), ("Sisi ___ tulisaidia", "wenyewe")]),
        ("sort", "Je, ni kimilikishi au kisisitizi?", [("k", "Kimilikishi"), ("s", "Kisisitizi")], [("wangu", "k"), ("mwenyewe", "s"), ("chako", "k"), ("wenyewe", "s"), ("wetu", "k"), ("yeye mwenyewe", "s")])],
  rev=("tb", "Vimilikishi na visisitizi hutumiwaje?", ["Aina", "Mifano"], [["Vimilikishi", "wangu, wako, wake, wetu, wenu, wao; changu, chako, chake"], ["Visisitizi", "mimi mwenyewe, yeye mwenyewe, sisi wenyewe"]], True),
  ex=("Andika kimilikishi kimoja. (alama 1)", "Wangu."),
  quiz=[("m", "Kimilikishi ni:", "wetu", ["mwenyewe", "nani", "huyu"]), ("m", "Kisisitizi ni:", "mwenyewe", ["wangu", "chake", "yule"]), ("t", "Vimilikishi huonyesha umiliki.", True)]),
]
GAME = [("Hali ya shida au mateso", "dhiki"), ("Hadithi za mashujaa", "mighani"), ("Kazi ya kuigizwa jukwaani", "tamthilia"), ("Mtu mwenye ujasiri wa kipekee", "shujaa")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
