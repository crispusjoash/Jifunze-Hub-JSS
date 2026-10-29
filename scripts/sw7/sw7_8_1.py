"""Kiswahili Gredi ya 7: Mada 8 Ulaguzi wa Binadamu"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "8-1", "Ulaguzi wa Binadamu"
KIQ = ["Kuzungumza ili kupasha habari ni nini?", "Mandhari na ploti ni nini katika novela?", "Viakifishi kiulizi, koma, mabano na kistari kifupi hutumiwaje?", "Ngeli ya A-WA na U-I huonyeshwaje?"]
OUT = [("a", "Kueleza maana ya kuzungumza ili kupasha habari na kupasha habari kwa vipengele vifaavyo"), ("b", "Kueleza maana na umuhimu wa mandhari na ploti ya novela"), ("c", "Kutumia kiulizi, koma, mabano na kistari kifupi ipasavyo"), ("d", "Kutambua na kutumia nomino za ngeli ya A-WA na U-I kwa upatanisho wa kisarufi")]
GLOSS = [("Ulaguzi wa binadamu", "Kuwauza, kuwasafirisha au kuwatumikisha watu kinyume cha sheria."), ("Kupasha habari", "Kuwajulisha wengine habari kwa kuzungumza."), ("Mandhari", "Mahali na wakati ambapo kisa kinatendeka."), ("Ploti", "Mfuatano wa matukio katika kisa."), ("Ngeli", "Kundi la nomino zinazopatana kisarufi."), ("Upatanisho wa kisarufi", "Kuafikiana kwa viambishi vya nomino na maneno mengine katika sentensi.")]

T = [
 dict(name="Kuzungumza ili Kupasha Habari",
  beats=[("Kuzungumza ili kupasha habari ni kuwajulisha wengine jambo kwa kuzungumza. Hutofautiana na mazungumzo ya kawaida kwa sababu lengo lake ni kufikisha habari sahihi. Mfano ni kupasha wenzako habari za hatari ya ulaguzi wa binadamu.", "Maana", ["kuwajulisha wengine", "habari sahihi", "tofauti na maongezi ya kawaida", "mfano: hatari ya ulaguzi"]),
         ("Aina za kupasha habari ni matangazo, taarifa ya habari, maelezo na hotuba fupi. Zingatia ukweli, mpangilio, sauti inayosikika na lugha rahisi. Andaa vidokezo, kisha upashe wenzako habari darasani.", "Aina na vipengele", ["matangazo, taarifa", "maelezo, hotuba fupi", "ukweli na mpangilio", "sauti inayosikika"])],
  prac=[("sort", "Je, ni kipengele cha kupasha habari au la?", [("k", "Ni kipengele"), ("h", "Si kipengele")], [("Ukweli wa habari", "k"), ("Kuongeza uongo", "h"), ("Sauti inayosikika", "k"), ("Kuzungumza bila mpangilio", "h")]),
        ("act", "Pasha habari", "Pasha wenzako habari ya dakika moja kuhusu hatari za ulaguzi wa binadamu.", ["Andaa vidokezo.", "Panga mambo kwa mpangilio.", "Zungumza kwa sauti inayosikika.", "Jibu maswali."])],
  rev=("ul", "Kuzungumza ili kupasha habari ni nini?", ["Ni kuwajulisha wengine <b>habari</b> kwa kuzungumza.", "Huzingatia <b>ukweli</b> na mpangilio.", "Aina zake ni matangazo, taarifa na <b>hotuba</b>."], True),
  ex=("Taja aina mbili za kupasha habari. (alama 2)", "Matangazo na taarifa."),
  quiz=[("m", "Lengo la kupasha habari ni:", "kufikisha habari sahihi", ["kutania", "kuficha ukweli", "kutisha watu"]), ("m", "Aina ya kupasha habari ni:", "matangazo", ["kitendawili", "wimbo", "ngoma"]), ("t", "Habari tunayopasha inapaswa kuwa ya kweli.", True)]),
 dict(name="Kusoma kwa Kina: Mandhari na Ploti",
  beats=[("Mandhari ni mahali na wakati ambapo kisa kinatendeka. Katika novela mandhari yanaweza kuwa kijijini, mjini, shuleni au barabarani, usiku au mchana. Mandhari humsaidia msomaji kuelewa mazingira na hali ya wahusika.", "Mandhari", ["mahali na wakati", "kijijini, mjini", "mchana au usiku", "huonyesha hali ya wahusika"]),
         ("Ploti ni mfuatano wa matukio katika kisa: mwanzo, kati na mwisho. Matukio yana mpangilio unaokuza kisa hadi kilele na kisha kutatua tatizo. Andika maelezo mafupi kuhusu mandhari na ploti ya novela uliyosoma.", "Ploti", ["mfuatano wa matukio", "mwanzo, kati, mwisho", "kilele cha kisa", "tatizo hutatuliwa"])],
  prac=[("sort", "Je, hili ni la mandhari au la ploti?", [("m", "Mandhari"), ("p", "Ploti")], [("Kijiji cha pwani asubuhi", "m"), ("Tukio la kwanza hadi la mwisho", "p"), ("Barabara usiku", "m"), ("Kilele cha kisa", "p")]),
        ("act", "Eleza novela", "Andika sentensi nne kuhusu mandhari na ploti ya novela uliyosoma.", ["Taja mahali pa kisa.", "Taja wakati.", "Eleza matukio makuu.", "Soma kwa mwenzako."])],
  rev=("tb", "Mandhari na ploti ni nini katika novela?", ["Dhana", "Maana"], [["Mandhari", "Mahali na wakati wa kisa"], ["Ploti", "Mfuatano wa matukio ya kisa"]], True),
  ex=("Taja sehemu tatu za ploti. (alama 3)", "Mwanzo, kati na mwisho."),
  quiz=[("m", "Mfuatano wa matukio ni:", "ploti", ["mandhari", "wimbo", "kamusi"]), ("m", "Mandhari ya kisa ni:", "mahali na wakati", ["mfuatano wa matukio", "jina la mwandishi", "idadi ya wahusika"]), ("t", "Ploti ina mwanzo, kati na mwisho.", True)]),
 dict(name="Viakifishi: Mabano na Kistari Kifupi",
  beats=[("Kiulizi ( ? ) huwekwa mwishoni mwa sentensi ya swali: Ulaguzi wa binadamu ni nini? Koma ( , ) hutenganisha vitu katika orodha na hutumiwa baada ya kauli ya mtu. Mfano: Tulileta kalamu, vitabu na madaftari. Juma, njoo hapa.", "Kiulizi na koma", ["kiulizi mwisho wa swali", "koma kutenganisha orodha", "koma baada ya jina la anayeitwa", "Juma, njoo hapa"]),
         ("Mabano ( ) hufunga maelezo ya ziada: Mwalimu (Bi. Amina) alitufundisha. Kistari kifupi ( - ) huunganisha maneno au sehemu za neno, kama Kiswahili-Kiingereza, au hutenganisha silabi mwisho wa mstari. Tumia viakifishi hivi katika matini.", "Mabano na kistari kifupi", ["mabano hufunga maelezo", "Mwalimu (Bi. Amina)", "kistari huunganisha maneno", "mfano: Kiswahili-Kiingereza"])],
  prac=[("sort", "Je, ni kiakifishi gani kinafaa?", [("k", "Kiulizi ( ? )"), ("c", "Koma ( , )"), ("m", "Mabano ( )")], [("Unaitwa nani__", "k"), ("Nilinunua maembe__ ndizi na machungwa", "c"), ("Mwalimu __Bi. Amina__ alifika", "m"), ("Ulikwenda wapi__", "k")]),
        ("act", "Weka viakifishi", "Andika sentensi tatu zenye kiulizi, koma na mabano.", ["Andika swali.", "Andika orodha yenye koma.", "Weka maelezo kwenye mabano.", "Msomee mwenzako."])],
  rev=("tb", "Viakifishi kiulizi, koma, mabano na kistari kifupi hutumiwaje?", ["Kiakifishi", "Matumizi"], [["Kiulizi ( ? )", "Mwisho wa swali"], ["Koma ( , )", "Kutenganisha orodha na majina ya anayeitwa"], ["Mabano ( )", "Kufunga maelezo ya ziada"], ["Kistari kifupi ( - )", "Kuunganisha maneno au sehemu za neno"]], True),
  ex=("Andika sentensi moja yenye kiulizi. (alama 1)", "Una umri gani?"),
  quiz=[("m", "Alama ( ? ) huitwa:", "kiulizi", ["koma", "kikomo", "nukta"]), ("m", "Mabano hutumiwa kufunga:", "maelezo ya ziada", ["swali tu", "kikomo", "jina la mji"]), ("t", "Koma hutenganisha vitu katika orodha.", True)]),
 dict(name="Ngeli na Upatanisho wa Kisarufi: Ngeli ya A-WA na U-I",
  beats=[("Ngeli ya A-WA ina nomino za watu na wanyama. Umoja hutumia a-, wingi hutumia wa-. Mifano: Mtoto analia. Watoto wanalia. Mwalimu anafundisha. Walimu wanafundisha. Mnyama anakimbia. Wanyama wanakimbia.", "Ngeli ya A-WA", ["watu na wanyama", "umoja: a-", "wingi: wa-", "Mtoto analia - Watoto wanalia"]),
         ("Ngeli ya U-I ina nomino za miti, mimea na vitu vingine. Umoja hutumia u-, wingi hutumia i-. Mifano: Mti umeanguka. Miti imeanguka. Mto unatiririka. Mito inatiririka. Mlango umefungwa. Milango imefungwa.", "Ngeli ya U-I", ["miti na mimea", "umoja: u-", "wingi: i-", "Mti umeanguka - Miti imeanguka"])],
  prac=[("sort", "Je, nomino hii ni ya ngeli ya A-WA au U-I?", [("a", "A-WA"), ("u", "U-I")], [("mtoto", "a"), ("mti", "u"), ("mwalimu", "a"), ("mto", "u"), ("mnyama", "a"), ("mlango", "u")]),
        ("match", "Kamilisha kwa kiambishi sahihi", [("Mti ___meanguka", "u"), ("Miti ___meanguka", "i"), ("Watoto ___nacheza", "wa"), ("Mtoto ___nacheza", "a")])],
  rev=("tb", "Ngeli ya A-WA na U-I huonyeshwaje?", ["Ngeli", "Mfano wa umoja na wingi"], [["A-WA", "Mtoto analia - Watoto wanalia"], ["U-I", "Mti umeanguka - Miti imeanguka"]], True),
  ex=("Andika wingi: Mto unatiririka. (alama 1)", "Mito inatiririka."),
  quiz=[("m", "Nomino ya ngeli ya A-WA ni:", "mwalimu", ["mti", "mto", "mlango"]), ("m", "Kiambishi cha wingi cha ngeli ya U-I ni:", "i-", ["u-", "a-", "wa-"]), ("t", "Ngeli ya A-WA inajumuisha watu na wanyama.", True)]),
]
GAME = [("Mahali na wakati wa kisa", "mandhari"), ("Mfuatano wa matukio", "ploti"), ("Alama ya swali", "kiulizi"), ("Kundi la nomino zinazopatana", "ngeli")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
