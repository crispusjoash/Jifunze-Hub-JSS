"""Kiswahili Gredi ya 8: Mada 11 Haki za Watoto"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "11-1", "Haki za Watoto"
KIQ = ["Vidokezo vya hoja husaidiaje katika kuzungumza?", "Unazingatia nini unaposoma matini kuhusu haki za watoto?", "Insha ya maelezo huandikwaje?", "Kauli za kutendeka, kutendewa na kutendatenda huundwaje?"]
OUT = [("a", "Kuzungumza kwa kutumia vidokezo vya hoja"), ("b", "Kusoma kwa mapana matini kuhusu haki za watoto"), ("c", "Kuandika insha ya maelezo kuhusu haki za watoto"), ("d", "Kunyambua vitenzi katika kauli za kutendeka, kutendewa na kutendatenda")]
GLOSS = [("Haki za watoto", "Stahili za mtoto, kama kuishi, kusoma, kuchezea na kulindwa."), ("Kidokezo", "Neno au kifungu kifupi kinachomkumbusha mzungumzaji hoja yake."), ("Hoja", "Wazo linalotolewa kuunga mkono jambo."), ("Kutendeka", "Kauli inayoonyesha kitendo kinachoweza kufanyika, kama soma-someka."), ("Kutendewa", "Kauli inayoonyesha kitendo kinachofanyiwa mtu, kama soma-somewa."),
         ("Kutendatenda", "Kauli inayoonyesha kitendo kinachorudiwa, kama piga-pigapiga."), ("Mnyambuliko", "Kubadilisha kitenzi kwa kuongeza viambishi."), ("Ulinzi wa mtoto", "Kumkinga mtoto na madhara na unyanyasaji.")]

T = [
 dict(name="Kuzungumza kwa Kutumia Vidokezo vya Hoja",
  beats=[("Kidokezo ni neno au kifungu kifupi kinachomkumbusha mzungumzaji hoja yake. Badala ya kusoma hotuba nzima, andika vidokezo vya hoja kwenye kadi, kama Haki ya kusoma, Haki ya kulindwa na Haki ya kucheza. Vidokezo hukusaidia kuzungumza kwa uhuru.", "Vidokezo vya hoja", ["maneno machache ya kukumbusha", "andika kwenye kadi", "Haki ya kusoma", "kuzungumza kwa uhuru"]),
         ("Tumia vidokezo kupanga mwanzo, hoja na mwisho. Kila kidokezo hukuongoza kutoa hoja kamili kwa mfano. Zungumza kwa sauti wazi, tazama wasikilizaji na uzingatie muda. Mfano: Haki ya kusoma: kila mtoto aende shule; shule hujenga maisha bora.", "Kutumia vidokezo", ["panga mwanzo, hoja, mwisho", "kidokezo huongoza hoja", "sauti wazi; tazama wasikilizaji", "zingatia muda"])],
  prac=[("order", "Panga hatua za kuzungumza kwa vidokezo", ["Chagua mada", "Andika vidokezo kwenye kadi", "Panga vidokezo kwa mpangilio", "Zungumza ukitazama kadi", "Hitimisha"]),
        ("act", "Zungumza", "Zungumza dakika mbili kuhusu haki za watoto ukitumia vidokezo.", ["Andika vidokezo vitatu.", "Zungumza.", "Zingatia muda.", "Pokea maoni."])],
  rev=("ul", "Vidokezo vya hoja husaidiaje katika kuzungumza?", ["Hukukumbusha <b>hoja</b> bila kusoma hotuba nzima.", "Huongoza <b>mpangilio</b> wa mwanzo, hoja na mwisho.", "Hukuwezesha kuzungumza kwa <b>uhuru</b> na kuzingatia muda."], True),
  ex=("Kidokezo ni nini? (alama 1)", "Neno au kifungu kifupi kinachokukumbusha hoja."),
  quiz=[("m", "Vidokezo huandikwa:", "kwa maneno machache", ["kwa hotuba nzima", "kwa picha tu", "kwa wimbo"]), ("m", "Haki ya mtoto ni:", "kusoma", ["kuajiriwa", "kunyanyaswa", "kutelekezwa"]), ("t", "Vidokezo hutusaidia kuzungumza kwa uhuru.", True)]),
 dict(name="Kusoma kwa Mapana: Matini ya Kujichagulia",
  beats=[("Chagua matini kuhusu haki za watoto, kama Mkataba wa Haki za Mtoto, hadithi ya mtoto aliyepigania haki ya kusoma au makala ya gazeti. Isome kwa makini, andika mambo muhimu na maneno mapya, na utafute ujumbe wa mwandishi.", "Kuchagua na kusoma", ["chagua matini kuhusu haki", "soma kwa makini", "andika maneno mapya", "tafuta ujumbe wa mwandishi"]),
         ("Baada ya kusoma, jadili: Ni haki gani zinatajwa? Nani anazikiuka? Jamii inawezaje kuzilinda? Orodha ya haki: kuishi, kusoma, afya, kulindwa, kucheza na kusikilizwa. Pendekeza matini hiyo kwa wenzako na ueleze ulichojifunza.", "Kuchambua", ["ni haki gani zinatajwa?", "nani anazikiuka?", "jamii inazilindaje?", "pendekeza kwa wenzako"])],
  prac=[("match", "Unganisha haki na maana yake", [("Haki ya kusoma", "Kupata elimu"), ("Haki ya kuishi", "Kulindwa maisha"), ("Haki ya afya", "Kupata matibabu"), ("Haki ya kucheza", "Kupata wakati wa kujifurahisha")]),
        ("act", "Ripoti ya kusoma", "Soma makala kuhusu haki za watoto na utoe ripoti.", ["Andika jina la makala.", "Taja haki mbili.", "Eleza ujumbe mkuu.", "Wasilisha darasani."])],
  rev=("ul", "Unazingatia nini unaposoma matini kuhusu haki za watoto?", ["<b>Haki</b> zinazotajwa.", "Nani anazikiuka na jamii inazilindaje.", "Maneno mapya na <b>ujumbe</b> wa mwandishi."], True),
  ex=("Taja haki mbili za watoto. (alama 2)", "Haki ya kusoma na haki ya kuishi."),
  quiz=[("m", "Haki ya kusoma ni haki ya:", "kupata elimu", ["kucheza tu", "kuimba tu", "kulala"]), ("m", "Haki za watoto ni za:", "kila mtoto", ["watoto wachache", "wazazi tu", "walimu tu"]), ("t", "Jamii inapaswa kulinda haki za watoto.", True)]),
 dict(name="Insha za Kubuni: Maelezo",
  beats=[("Insha ya maelezo kuhusu haki za watoto inaweza kueleza siku ya kuadhimisha haki za mtoto shuleni. Eleza mahali, watu waliokuwepo, shughuli zilizofanyika na hisia zako. Tumia vivumishi, vielezi na lugha inayochora picha akilini.", "Maelezo ya tukio", ["eleza mahali", "eleza watu waliokuwepo", "eleza shughuli", "eleza hisia zako"]),
         ("Panga kwa utangulizi unaotambulisha tukio, kiini chenye sehemu za tukio kwa utaratibu, na hitimisho lenye maoni. Sifa za insha bora: lugha fasaha, mpangilio, aya zinazoeleweka, msamiati sahihi na uakifishaji mzuri. Soma tena na usahihishe.", "Kupanga insha", ["utangulizi: tambulisha tukio", "kiini: sehemu kwa utaratibu", "hitimisho: maoni yako", "lugha fasaha, uakifishaji"])],
  prac=[("order", "Panga insha ya maelezo", ["Kichwa", "Utangulizi", "Maelezo ya mahali na watu", "Maelezo ya shughuli", "Hitimisho"]),
        ("act", "Eleza siku ya haki", "Eleza siku ya kuadhimisha haki za mtoto shuleni.", ["Eleza mahali.", "Eleza watu na shughuli.", "Eleza hisia zako.", "Maliza kwa maoni."])],
  rev=("ul", "Insha ya maelezo huandikwaje?", ["<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Maelezo ya <b>undani</b> kwa mpangilio.", "Lugha fasaha, <b>vivumishi</b> na uakifishaji sahihi."], True),
  ex=("Taja sehemu tatu za insha ya maelezo. (alama 3)", "Utangulizi, kiini na hitimisho."),
  quiz=[("m", "Insha ya maelezo:", "hueleza kwa undani", ["husimulia tu", "hutaja jina tu", "huuliza maswali"]), ("m", "Sehemu ya mwisho ni:", "hitimisho", ["kichwa", "utangulizi", "anwani"]), ("t", "Insha bora ina uakifishaji sahihi.", True)]),
 dict(name="Mnyambuliko wa Vitenzi: Kutendeka, Kutendewa na Kutendatenda",
  beats=[("Kauli ya kutendeka huonyesha kitendo kinachoweza kufanyika. Huundwa kwa -ika/-eka: soma → someka, ona → onekana, vunja → vunjika. Mfano: Kitabu hiki kinasomeka kwa urahisi. Haki za watoto zinaweza kulindika.", "Kutendeka", ["-ika / -eka", "soma → someka", "vunja → vunjika", "kinachoweza kufanyika"]),
         ("Kauli ya kutendewa huonyesha kitendo kinachofanyiwa mtu: -wa. Mfano: piga → pigwa; soma → somewa; linda → lindwa. Mtoto analindwa. Kauli ya kutendatenda huonyesha kitendo kinachorudiwa: -ataa/-atata. Mfano: piga → pigapiga; kimbia → kimbiakimbia; sema → semasema. Haki za watoto hazipaswi kupigwapigwa.", "Kutendewa na kutendatenda", ["-wa: pigwa, lindwa", "mtoto analindwa", "kitendo kinachorudiwa: pigapiga", "kimbiakimbia, semasema"])],
  prac=[("match", "Nyambua kitenzi", [("soma (kutendeka)", "someka"), ("piga (kutendewa)", "pigwa"), ("linda (kutendewa)", "lindwa"), ("vunja (kutendeka)", "vunjika")]),
        ("sort", "Je, ni kauli ya kutendeka au ya kutendewa?", [("k", "Kutendeka"), ("w", "Kutendewa")], [("someka", "k"), ("pigwa", "w"), ("vunjika", "k"), ("lindwa", "w"), ("onekana", "k"), ("somewa", "w")])],
  rev=("tb", "Kauli za kutendeka, kutendewa na kutendatenda huundwaje?", ["Kauli", "Mifano"], [["Kutendeka (-ika/-eka)", "soma → someka; vunja → vunjika"], ["Kutendewa (-wa)", "piga → pigwa; linda → lindwa"], ["Kutendatenda", "piga → pigapiga; kimbia → kimbiakimbia"]], True),
  ex=("Nyambua kitenzi linda katika kauli ya kutendewa. (alama 1)", "Lindwa."),
  quiz=[("m", "Kutendeka ni kauli ya:", "kinachoweza kufanyika", ["kinachorudiwa", "kinachopigwa", "kinachosahaulika"]), ("m", "Pigwa ni kauli ya:", "kutendewa", ["kutendeka", "kutendatenda", "kutendesha"]), ("t", "Kimbiakimbia ni kauli ya kutendatenda.", True)]),
]
GAME = [("Stahili za mtoto", "haki za watoto"), ("Neno la kukumbusha hoja", "kidokezo"), ("Kubadilisha kitenzi kwa viambishi", "mnyambuliko"), ("Wazo linalounga mkono jambo", "hoja")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
