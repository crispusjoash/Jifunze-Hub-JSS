"""Kiswahili Gredi ya 8: Mada 4 Matumizi Bora ya Maliasili"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-1", "Matumizi Bora ya Maliasili"
KIQ = ["Visasili ni nini na vina umuhimu gani?", "Unafanya nini ili kusoma kwa ufasaha?", "Unazingatia nini unapoandika insha ya masimulizi?", "Hali ya mazoea na hali timilifu huonyeshwaje?"]
OUT = [("a", "Kueleza sifa za visasili na kuvisimulia"), ("b", "Kusoma matini kwa ufasaha"), ("c", "Kuandika insha ya masimulizi kuhusu maliasili"), ("d", "Kutumia hali ya mazoea na hali timilifu ipasavyo")]
GLOSS = [("Maliasili", "Rasilimali za asili kama misitu, maji, udongo na madini."), ("Kisasili", "Hadithi inayoeleza asili ya vitu, kama mlima au mto."), ("Ufasaha", "Kusoma kwa kasi ifaayo, matamshi sahihi na kiimbo."), ("Hali ya mazoea", "Hali inayoonyesha jambo linalofanywa mara kwa mara, kwa kiambishi hu-."), ("Hali timilifu", "Hali inayoonyesha jambo lililokamilika, kwa kiambishi -me-."),
         ("Uhifadhi", "Kulinda na kutunza maliasili."), ("Kiimbo", "Kupanda na kushuka kwa sauti."), ("Mfuatano", "Mpangilio wa matukio kutoka mwanzo hadi mwisho.")]

T = [
 dict(name="Hadithi: Visasili",
  beats=[("Visasili ni hadithi zinazoeleza asili ya vitu, kama mlima, mto, mnyama au desturi. Mfano ni kisasili cha jinsi Mlima Kenya ulivyotokea, au kwa nini fisi ana miguu mifupi ya nyuma. Hubeba imani za jamii kuhusu maliasili.", "Visasili", ["huleta asili ya vitu", "mlima, mto, mnyama", "imani za jamii", "kuhusu maliasili"]),
         ("Simulia kisasili kwa kutaja kitu kinachoelezwa, mhusika mkuu, matukio yaliyosababisha, na maelezo ya mwisho. Tumia sauti na ishara. Mfano wa funzo ni kwamba maji na misitu ni zawadi ya Mungu na yanapaswa kutunzwa.", "Kusimulia kisasili", ["taja kitu kinachoelezwa", "mhusika na matukio", "maelezo ya mwisho", "funzo: tunza maliasili"])],
  prac=[("sort", "Je, hadithi hii ni kisasili au la?", [("y", "Kisasili"), ("n", "Si kisasili")], [("Jinsi mto ulivyotokea", "y"), ("Orodha ya bidhaa", "n"), ("Kwa nini kobe ana gamba", "y"), ("Barua rasmi", "n"), ("Asili ya ziwa", "y")]),
        ("act", "Simulia kisasili", "Simulia kisasili kuhusu mto au mlima.", ["Chagua kitu.", "Panga matukio.", "Simulia kwa ishara.", "Eleza funzo."])],
  rev=("ul", "Visasili ni nini na vina umuhimu gani?", ["Ni hadithi zinazoeleza <b>asili ya vitu</b>.", "Hubeba <b>imani</b> na maarifa ya jamii.", "Hufundisha kutunza <b>maliasili</b>."], True),
  ex=("Kisasili ni nini? (alama 1)", "Hadithi inayoeleza asili ya vitu."),
  quiz=[("m", "Kisasili hueleza:", "asili ya vitu", ["bei za vitu", "hali ya hewa", "namba"]), ("m", "Mfano wa kisasili ni kuhusu:", "jinsi mto ulivyotokea", ["orodha ya bei", "barua", "ramani"]), ("t", "Visasili hubeba imani za jamii.", True)]),
 dict(name="Kusoma kwa Ufasaha",
  beats=[("Kusoma kwa ufasaha ni kusoma kwa kasi ifaayo, matamshi sahihi, kiimbo na sauti inayosikika. Epuka kusoma haraka sana au polepole sana. Tamka kila neno wazi na usimame pale penye alama za uakifishaji kama nukta na koma.", "Ufasaha", ["kasi ifaayo", "matamshi sahihi", "kiimbo na sauti", "simama kwenye alama za uakifishaji"]),
         ("Tumia kiimbo kinachofaa: sauti hupanda kwenye swali na hushuka kwenye kauli. Soma kwa hisia zinazofaa. Fanya mazoezi: soma kifungu kuhusu uhifadhi wa misitu mara tatu, kwanza polepole, kisha kwa kasi ifaayo, kisha mbele ya mwenzako. Pima kwa kuhesabu maneno unayosoma kwa dakika moja bila makosa.", "Mazoezi", ["soma mara tatu", "kiimbo: swali na kauli", "soma mbele ya mwenzako", "pima maneno kwa dakika"])],
  prac=[("order", "Panga hatua za kuboresha ufasaha", ["Soma kifungu polepole", "Soma kwa kasi ifaayo", "Soma mbele ya mwenzako", "Pima maneno kwa dakika", "Rudia kila siku"]),
        ("act", "Soma kwa sauti", "Soma kifungu kuhusu uhifadhi wa misitu kwa ufasaha.", ["Fanya mazoezi mara mbili.", "Zingatia kiimbo.", "Soma mbele ya wenzako.", "Pokea maoni."])],
  rev=("ul", "Unafanya nini ili kusoma kwa ufasaha?", ["Soma kwa <b>kasi</b> ifaayo na <b>matamshi</b> sahihi.", "Tumia <b>kiimbo</b> na sauti inayosikika.", "Simama kwenye <b>alama za uakifishaji</b> na fanya mazoezi."], True),
  ex=("Taja mambo mawili ya kusoma kwa ufasaha. (alama 2)", "Kasi ifaayo na matamshi sahihi."),
  quiz=[("m", "Kiimbo ni:", "kupanda na kushuka kwa sauti", ["rangi ya wino", "ukubwa wa herufi", "jina la kitabu"]), ("m", "Msomaji fasaha husoma:", "kwa kasi ifaayo", ["kwa kunong'ona", "bila sauti", "kwa kukimbia"]), ("t", "Tunasimama kwenye alama za uakifishaji.", True)]),
 dict(name="Insha za Kubuni: Masimulizi",
  beats=[("Insha ya masimulizi kuhusu maliasili inaweza kusimulia siku ya kupanda miti, kulinda chemchemi au kuokoa msitu. Anza kwa utangulizi unaotambulisha wahusika na mahali, kisha toa matukio kwa mfuatano, na umalize kwa funzo kama Tukitunza maliasili, maliasili itatutunza.", "Mpangilio wa insha", ["utangulizi: wahusika na mahali", "matukio kwa mfuatano", "hitimisho lenye funzo", "kichwa cha kuvutia"]),
         ("Tumia wakati uliopita na maneno ya mfuatano kama kwanza, baadaye na hatimaye. Pamba insha kwa semi, methali na maelezo ya kuvutia, mazungumzo mafupi na hisia za wahusika. Soma tena na usahihishe tahajia na uakifishaji kabla ya kuwasilisha.", "Kupamba na kusahihisha", ["wakati uliopita", "kwanza, baadaye, hatimaye", "semi, methali, mazungumzo", "soma tena na usahihishe"])],
  prac=[("order", "Panga hatua za kuandika masimulizi", ["Chagua kichwa", "Panga mawazo", "Andika utangulizi", "Andika matukio ya kiini", "Andika hitimisho", "Soma na usahihishe"]),
        ("act", "Andika masimulizi", "Andika insha kuhusu siku ya kupanda miti.", ["Chagua kichwa.", "Tambulisha wahusika.", "Simulia matukio kwa mfuatano.", "Maliza kwa funzo."])],
  rev=("ul", "Unazingatia nini unapoandika insha ya masimulizi?", ["<b>Utangulizi</b>, kiini na <b>hitimisho</b>.", "Matukio kwa <b>mfuatano</b>, wakati uliopita.", "Semi, methali na <b>funzo</b>; soma tena na usahihishe."], True),
  ex=("Eleza umuhimu wa hitimisho katika masimulizi. (alama 2)", "Hutoa funzo na kumaliza hadithi."),
  quiz=[("m", "Insha ya masimulizi huanza kwa:", "utangulizi", ["hitimisho", "anwani ya posta", "tarehe"]), ("m", "Neno la mfuatano ni:", "hatimaye", ["lakini", "ingawa", "kwa sababu"]), ("t", "Tunasahihisha insha kabla ya kuwasilisha.", True)]),
 dict(name="Nyakati na Hali: Hali ya Mazoea na Hali Timilifu",
  beats=[("Hali ya mazoea huonyesha jambo linalofanywa mara kwa mara. Kiambishi chake ni hu-, na hakibadiliki kwa nafsi. Mfano: Mimi hupanda miti kila mwaka. Yeye hufagia uwanja. Wao hutunza msitu. Kitenzi cha mazoea hakina wakati maalum.", "Hali ya mazoea", ["kiambishi hu-", "mara kwa mara", "hakibadiliki kwa nafsi", "Yeye hufagia uwanja"]),
         ("Hali timilifu huonyesha jambo lililokamilika na matokeo yake yanaonekana sasa. Kiambishi chake ni -me-. Mfano: Nimepanda miti. Amesafisha mto. Wamekusanya taka. Tofautisha: Hupanda ni mazoea; amepanda ni jambo lililokamilika.", "Hali timilifu", ["kiambishi -me-", "jambo lililokamilika", "Nimepanda miti", "Hupanda ni mazoea; amepanda ni timilifu"])],
  prac=[("sort", "Je, sentensi iko katika hali ya mazoea au timilifu?", [("m", "Mazoea"), ("t", "Timilifu")], [("Hupanda miti kila mwaka", "m"), ("Amepanda miti", "t"), ("Wao hutunza msitu", "m"), ("Tumesafisha mto", "t"), ("Mimi hufagia", "m"), ("Wamekusanya taka", "t")]),
        ("match", "Kamilisha kwa kitenzi sahihi", [("Mimi ___ miti kila mwaka (mazoea)", "hupanda"), ("Yeye ___ mto (timilifu)", "amesafisha"), ("Wao ___ msitu (mazoea)", "hutunza"), ("Sisi ___ taka (timilifu)", "tumekusanya")])],
  rev=("tb", "Hali ya mazoea na hali timilifu huonyeshwaje?", ["Hali", "Mifano"], [["Mazoea (hu-)", "Mimi hupanda miti kila mwaka"], ["Timilifu (-me-)", "Nimepanda miti"]], True),
  ex=("Andika sentensi moja katika hali ya mazoea. (alama 2)", "Yeye hufagia uwanja kila siku."),
  quiz=[("m", "Kiambishi cha hali ya mazoea ni:", "hu-", ["-me-", "-li-", "-ta-"]), ("m", "Kiambishi cha hali timilifu ni:", "-me-", ["hu-", "-na-", "-ki-"]), ("t", "Hali timilifu huonyesha jambo lililokamilika.", True)]),
]
GAME = [("Rasilimali za asili", "maliasili"), ("Hadithi ya asili ya vitu", "kisasili"), ("Kupanda na kushuka kwa sauti", "kiimbo"), ("Kiambishi cha mazoea", "hu")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
