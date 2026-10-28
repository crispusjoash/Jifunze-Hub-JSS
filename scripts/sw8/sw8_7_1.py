"""Kiswahili Gredi ya 8: Mada 7 Kuhudumia Wenye Mahitaji Maalum"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "7-1", "Kuhudumia Wenye Mahitaji Maalum"
KIQ = ["Usikilizaji husishi ni nini?", "Unazingatia nini unapoandika ufupisho?", "Insha ya maelezo huandikwaje?", "Vivumishi vimilikishi na vya idadi hutumiwaje?"]
OUT = [("a", "Kusikiliza kifungu na kuhusisha habari na maisha halisi"), ("b", "Kuandika ufupisho wa kifungu"), ("c", "Kuandika insha ya maelezo kuhusu mtu mwenye mahitaji maalum"), ("d", "Kutumia vivumishi vimilikishi na vya idadi ipasavyo")]
GLOSS = [("Mahitaji maalum", "Hali ya mtu kuhitaji msaada wa ziada kwa sababu ya ulemavu au changamoto nyingine."), ("Ulemavu", "Hali ya mwili au akili kushindwa kufanya kazi kama ilivyo kawaida."), ("Ufupisho", "Kufupisha kifungu kwa kuacha mambo yasiyo muhimu."), ("Insha ya maelezo", "Insha inayoeleza mtu, kitu au mahali kwa undani."), ("Kivumishi kimilikishi", "Kivumishi kinachoonyesha umiliki, kama wangu na wake."),
         ("Kivumishi cha idadi", "Kivumishi kinachoonyesha kiasi, kama wawili na wengi."), ("Usikilizaji husishi", "Kusikiliza na kuunganisha habari na uzoefu au mambo mengine."), ("Utu", "Hali ya kumthamini kila mtu kama binadamu.")]

T = [
 dict(name="Usikilizaji Husishi",
  beats=[("Usikilizaji husishi ni kusikiliza kifungu au hadithi na kuunganisha habari na maisha yako au mambo mengine uliyojifunza. Unaposikiliza habari kuhusu mtu mwenye ulemavu wa macho, jiulize: Nimewahi kukutana na hali kama hii? Jamii yetu inamsaidiaje?", "Kuhusisha", ["unganisha na maisha yako", "nimewahi kuona hali kama hii?", "jamii inasaidiaje?", "andika mambo muhimu"]),
         ("Baada ya kusikiliza, jibu maswali na ueleze ulichojifunza. Mtu mwenye mahitaji maalum ana haki sawa ya kusoma, kucheza na kufanya kazi. Tunamhudumia kwa kumsaidia kuvuka barabara, kumsomea, kumjengea njia zinazofaa viti vya magurudumu na kumheshimu.", "Kuhudumia", ["haki sawa", "msaidie kuvuka barabara", "njia zinazofaa", "mheshimu"])],
  prac=[("sort", "Je, ni njia nzuri ya kumhudumia mtu mwenye mahitaji maalum?", [("y", "Njia nzuri"), ("n", "Si njia nzuri")], [("Kumsaidia kuvuka barabara", "y"), ("Kumcheka", "n"), ("Kumsomea kitabu", "y"), ("Kumwacha peke yake bila msaada", "n"), ("Kumheshimu", "y")]),
        ("act", "Sikiliza na uhusishe", "Sikiliza habari kuhusu mtu mwenye mahitaji maalum na uihusishe na maisha yako.", ["Sikiliza kwa makini.", "Andika mambo muhimu.", "Husisha na uzoefu wako.", "Wasilisha."])],
  rev=("ul", "Usikilizaji husishi ni nini?", ["Ni kusikiliza na <b>kuunganisha</b> habari na maisha yako.", "Jiulize kama umewahi kukutana na hali kama hiyo.", "Tunawahudumia wenye mahitaji maalum kwa <b>utu</b> na heshima."], True),
  ex=("Taja njia mbili za kumhudumia mtu mwenye mahitaji maalum. (alama 2)", "Kumsaidia kuvuka barabara na kumheshimu."),
  quiz=[("m", "Usikilizaji husishi ni kuunganisha habari na:", "maisha yako", ["ramani", "bei", "tarehe"]), ("m", "Watu wenye mahitaji maalum wana:", "haki sawa", ["haki chache", "hakuna haki", "haki za wengine"]), ("t", "Tunapaswa kuwaheshimu wenye mahitaji maalum.", True)]),
 dict(name="Ufupisho",
  beats=[("Ufupisho ni kufupisha kifungu kwa kuacha mambo yasiyo muhimu. Hatua: soma kifungu mara mbili, kielewe, pigia mstari mambo makuu, ondoa mifano na marudio, kisha andika mambo hayo kwa maneno yako kwa mpangilio.", "Hatua za ufupisho", ["soma mara mbili", "pigia mstari mambo makuu", "ondoa mifano na marudio", "andika kwa maneno yako"]),
         ("Ufupisho uwe wa sentensi kamili, katika wakati uleule wa kifungu, na usiwe na maoni yako. Hesabu maneno kulingana na idadi inayotakiwa, kwa kawaida theluthi ya kifungu. Soma ufupisho wako uone kama unaeleweka bila kifungu cha asili.", "Sheria za ufupisho", ["sentensi kamili", "bila maoni yako", "idadi ya maneno inayotakiwa", "uweze kueleweka peke yake"])],
  prac=[("order", "Panga hatua za kuandika ufupisho", ["Soma kifungu mara mbili", "Pigia mstari mambo makuu", "Ondoa mifano", "Andika kwa maneno yako", "Hesabu maneno"]),
        ("sort", "Je, unaweka au kuacha katika ufupisho?", [("w", "Weka"), ("a", "Acha")], [("Wazo kuu", "w"), ("Mfano wa ziada", "a"), ("Marudio", "a"), ("Mambo muhimu", "w")])],
  rev=("ul", "Unazingatia nini unapoandika ufupisho?", ["Soma na upigie mstari <b>mambo makuu</b>.", "Ondoa <b>mifano</b> na marudio.", "Andika kwa <b>maneno yako</b>, sentensi kamili, kwa idadi ya maneno inayotakiwa."], True),
  ex=("Taja hatua mbili za ufupisho. (alama 2)", "Kusoma mara mbili na kupigia mstari mambo makuu."),
  quiz=[("m", "Ufupisho huacha:", "marudio", ["wazo kuu", "mambo muhimu", "ujumbe"]), ("m", "Ufupisho huandikwa kwa:", "maneno yako", ["maneno ya mwingine tu", "picha", "namba"]), ("t", "Ufupisho hauna maoni yako.", True)]),
 dict(name="Insha za Kubuni: Maelezo",
  beats=[("Insha ya maelezo hueleza mtu, kitu au mahali kwa undani. Kwa mfano, eleza shule ya wanafunzi wenye mahitaji maalum: mahali ilipo, majengo, walimu na wanafunzi, vifaa na huduma. Tumia lugha inayochora picha akilini.", "Insha ya maelezo", ["eleza mahali ilipo", "eleza majengo na watu", "eleza vifaa na huduma", "lugha ya picha"]),
         ("Panga insha: utangulizi unaotambulisha shule, kiini chenye sehemu zake kwa utaratibu (nje, ndani, watu, huduma) na hitimisho lenye maoni yako. Tumia vivumishi, vielezi vya mahali na maelezo ya hisia tano. Soma tena na usahihishe.", "Kupanga maelezo", ["utangulizi: tambulisha", "kiini: nje, ndani, watu, huduma", "hitimisho: maoni yako", "vivumishi na vielezi"])],
  prac=[("order", "Panga insha ya maelezo", ["Kichwa", "Utangulizi unaotambulisha shule", "Maelezo ya nje na majengo", "Maelezo ya walimu na huduma", "Hitimisho"]),
        ("act", "Eleza shule", "Eleza shule au kituo cha huduma kwa wenye mahitaji maalum.", ["Eleza mahali na majengo.", "Eleza watu na huduma.", "Eleza hisia zako.", "Maliza kwa maoni."])],
  rev=("ul", "Insha ya maelezo huandikwaje?", ["<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Maelezo ya <b>undani</b> kwa mpangilio.", "<b>Vivumishi</b> na vielezi vinavyochora picha."], True),
  ex=("Taja sehemu tatu za insha ya maelezo. (alama 3)", "Utangulizi, kiini na hitimisho."),
  quiz=[("m", "Insha ya maelezo:", "hueleza kwa undani", ["husimulia tu", "hutaja jina tu", "huuliza maswali"]), ("m", "Hitimisho hutoa:", "maoni ya mwandishi", ["anwani", "tarehe", "orodha"]), ("t", "Vivumishi hupamba insha ya maelezo.", True)]),
 dict(name="Vivumishi Vimilikishi na vya Idadi",
  beats=[("Vivumishi vimilikishi huonyesha umiliki wa nomino: wangu, wako, wake, wetu, wenu, wao, na hubadilika kwa ngeli: kiti changu, viti vyangu, mtoto wangu, watoto wangu, kitabu chake, vitabu vyake. Mfano: Kiti chetu cha magurudumu ni kipya.", "Vimilikishi", ["wangu, wako, wake", "wetu, wenu, wao", "kiti changu; viti vyangu", "hubadilika kwa ngeli"]),
         ("Vivumishi vya idadi huonyesha kiasi: moja, mbili, tatu, nne, tano; -ingi (wengi), -chache, kadhaa, mbalimbali, kila, -ote. Mfano: watoto wawili, vitabu vingi, kila mwanafunzi, wanafunzi wote. Namba hubadilika kwa ngeli: kiti kimoja, viti viwili.", "Vivumishi vya idadi", ["moja, mbili, tatu", "-ingi, -chache, kadhaa", "kila, -ote", "kiti kimoja; viti viwili"])],
  prac=[("match", "Kamilisha sentensi", [("Kiti ___ ni kipya (cha kwetu)", "chetu"), ("Watoto ___ walicheza (idadi: 2)", "wawili"), ("Vitabu ___ vimeletwa (idadi kubwa)", "vingi"), ("___ mwanafunzi alisaidia", "Kila")]),
        ("sort", "Je, ni kivumishi kimilikishi au cha idadi?", [("m", "Kimilikishi"), ("i", "Idadi")], [("wangu", "m"), ("wawili", "i"), ("chetu", "m"), ("wengi", "i"), ("wake", "m"), ("kila", "i")])],
  rev=("tb", "Vivumishi vimilikishi na vya idadi hutumiwaje?", ["Aina", "Mifano"], [["Vimilikishi", "wangu, wako, wake, wetu, wenu, wao"], ["Vya idadi", "moja, mbili, tatu; wengi, wachache; kila, wote"]], True),
  ex=("Andika kivumishi kimoja cha idadi. (alama 1)", "Wawili."),
  quiz=[("m", "Kivumishi kimilikishi ni:", "wangu", ["wawili", "wengi", "kila"]), ("m", "Kivumishi cha idadi ni:", "wengi", ["wangu", "chake", "wetu"]), ("t", "Vivumishi vya idadi huonyesha kiasi.", True)]),
]
GAME = [("Hali ya kuhitaji msaada wa ziada", "mahitaji maalum"), ("Kufupisha kifungu", "ufupisho"), ("Insha inayoeleza kwa undani", "insha ya maelezo"), ("Hali ya kumthamini kila mtu", "utu")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
