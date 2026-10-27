"""Kiswahili Gredi ya 9: Mada 6 Usalama Barabarani"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "6-1", "Usalama Barabarani"
KIQ = ["Ni misimamo gani tunayoweza kuchukua tunaposikiliza kwa kufasiri?", "Je, mashairi huwasilisha ujumbe kuhusu usalama barabarani vipi?", "Unahitaji kufanya nini ili kuandika insha ya methali?", "Ni vielezi vipi hutumika kueleza namna na wakati?"]
OUT = [("a", "Kusikiliza kwa kufasiri na kueleza maana iliyofichika katika matini"), ("b", "Kusoma shairi la usalama barabarani kwa kina na kueleza ujumbe wake"), ("c", "Kuandika insha inayoishia kwa methali ipasavyo"), ("d", "Kutumia vielezi vya namna na vya wakati ipasavyo")]
GLOSS = [("Kufasiri", "Kueleza maana ya jambo, ikiwemo maana iliyofichika."), ("Alama za barabarani", "Ishara zinazoongoza watumiaji wa barabara."), ("Kivuko cha pundamilia", "Mahali palipowekwa pa kuvuka barabara kwa usalama."), ("Methali", "Msemo mfupi wenye hekima na funzo."), ("Kielezi", "Neno linalotoa maelezo zaidi kuhusu kitenzi, kivumishi au kielezi kingine."),
         ("Kielezi cha namna", "Kinaeleza jinsi kitendo kilivyofanyika, kama polepole."), ("Kielezi cha wakati", "Kinaeleza wakati kitendo kilifanyika, kama jana na kesho."), ("Mtumiaji wa barabara", "Mtembea kwa miguu, dereva au abiria.")]

T = [
 dict(name="Kusikiliza kwa Kufasiri",
  beats=[("Kusikiliza kwa kufasiri ni kuelewa maana ya ndani ya kile kinachosemwa, si maneno peke yake. Sikiliza toni ya msemaji, maneno aliyoyasisitiza na hisia zake. Kwa mfano, Polepole ndio mwendo huonyesha onyo la usalama.", "Maana iliyofichika", ["sikiliza toni ya msemaji", "tambua maneno ya msisitizo", "elewa hisia zake", "tafuta maana ya ndani"]),
         ("Chukua msimamo: unakubali, unapinga au una swali? Toa sababu zako kwa heshima. Katika mazungumzo kuhusu usalama barabarani, fasiri maonyo kama Vaa mkanda, Usitumie simu unapoendesha na Vuka kwenye kivuko, kisha uchukue hatua.", "Kuchukua msimamo", ["unakubali au unapinga?", "toa sababu kwa heshima", "fasiri maonyo ya usalama", "chukua hatua"])],
  prac=[("match", "Unganisha onyo na ujumbe wake", [("Polepole ndio mwendo", "Endesha kwa uangalifu"), ("Vaa mkanda", "Linda maisha yako"), ("Vuka kwenye kivuko", "Tumia mahali salama"), ("Usitumie simu ukiendesha", "Zingatia barabara")]),
        ("act", "Fasiri ujumbe", "Sikiliza tangazo la usalama barabarani na ulifasiri.", ["Sikiliza tangazo kwa makini.", "Andika ujumbe mkuu.", "Eleza maana iliyofichika.", "Toa msimamo wako."])],
  rev=("ul", "Ni misimamo gani tunayoweza kuchukua tunaposikiliza kwa kufasiri?", ["Kukubali, kupinga au kuuliza swali, kwa sababu zinazoeleweka.", "Kutambua <b>toni</b>, msisitizo na hisia za msemaji.", "Kueleza <b>maana iliyofichika</b>.", "Kuchukua hatua kuhusu ujumbe."], True),
  ex=("Eleza maana ya kusikiliza kwa kufasiri. (alama 2)", "Kuelewa maana ya ndani ya kinachosemwa."),
  quiz=[("m", "Kufasiri ni:", "kueleza maana", ["kuimba", "kukimbia", "kuchora"]), ("m", "Kivuko cha pundamilia ni cha:", "kuvukia barabara", ["kupaki magari", "kuuza vitu", "kucheza mpira"]), ("t", "Toni ya msemaji husaidia kufasiri maana.", True)]),
 dict(name="Kusoma kwa Kina: Ushairi",
  beats=[("Shairi la usalama barabarani hutoa ujumbe kwa mpangilio wa ubeti na vina. Soma shairi kwa sauti, kisha utambue mada, ubeti, mizani na vina. Mshairi hutumia mfano kama Barabara si uwanja wa kucheza kuonya wasomaji.", "Soma shairi", ["soma kwa sauti", "tambua mada", "tambua ubeti na vina", "tazama onyo la mshairi"]),
         ("Eleza ujumbe wa shairi, mtindo wa mshairi (kama kurudiarudia), tamathali za semi na hisia. Jadili funzo: tuwe waangalifu barabarani, tuheshimu sheria, na tuwakumbushe wengine. Tunga mistari yako ya onyo kwa ubeti mmoja.", "Ujumbe na mtindo", ["ujumbe wa shairi", "mtindo: kurudiarudia", "tamathali za semi", "funzo: zingatia sheria"])],
  prac=[("sort", "Je, ni ujumbe wa shairi la usalama barabarani au la?", [("y", "Ni ujumbe"), ("n", "Si ujumbe")], [("Vuka kwenye kivuko", "y"), ("Endesha kwa kasi", "n"), ("Zingatia alama", "y"), ("Tumia simu ukiendesha", "n"), ("Vaa mkanda", "y")]),
        ("act", "Tunga ubeti", "Tunga ubeti wa mistari minne kuhusu usalama barabarani.", ["Chagua mada.", "Andika mistari minne yenye vina.", "Uisome kwa sauti.", "Wasilisha darasani."])],
  rev=("ul", "Je, mashairi huwasilisha ujumbe kuhusu usalama barabarani vipi?", ["Kwa <b>ubeti</b>, <b>vina</b> na <b>mizani</b>.", "Kwa <b>maonyo</b> na mifano.", "Kwa tamathali za semi na kurudiarudia.", "Hutufundisha kuzingatia sheria za barabarani."], True),
  ex=("Taja kipengele kimoja cha shairi. (alama 1)", "Ubeti."),
  quiz=[("m", "Ujumbe wa shairi la usalama barabarani ni:", "kuzingatia sheria", ["kuendesha haraka", "kutupa taka", "kucheza barabarani"]), ("m", "Mshairi hutumia:", "ubeti na vina", ["hesabu", "ramani", "picha pekee"]), ("t", "Shairi linaweza kutuonya kuhusu hatari za barabarani.", True)]),
 dict(name="Insha za Kubuni: Methali",
  beats=[("Insha ya methali hutolewa kwa methali kama kichwa au mwisho. Mfano: Haraka haraka haina baraka. Andika kisa kinachoonyesha maana ya methali, kama dereva aliyekimbia kwa kasi akapata ajali. Mwisho wa kisa urudie methali.", "Insha ya methali", ["methali ndio kichwa au mwisho", "andika kisa kinachoonyesha maana", "mwisho urudie methali", "funzo liwe wazi"]),
         ("Panga insha kwa utangulizi, kiini na hitimisho. Tumia wahusika, mahali na wakati wazi, na uonyeshe uhusiano wa kisa na methali. Mifano ya methali za usalama: Kuuliza si ujinga; Usipoziba ufa utajenga ukuta; Tahadhari kabla ya hatari.", "Kupanga insha", ["utangulizi, kiini, hitimisho", "wahusika, mahali, wakati", "kisa kiendane na methali", "Tahadhari kabla ya hatari"])],
  prac=[("match", "Unganisha methali na kisa", [("Haraka haraka haina baraka", "Dereva alikimbia akapata ajali"), ("Tahadhari kabla ya hatari", "Alikagua breki kabla ya safari"), ("Usipoziba ufa utajenga ukuta", "Aliacha gari bovu likaharibika zaidi"), ("Kuuliza si ujinga", "Aliuliza njia akafika salama")]),
        ("act", "Andika insha ya methali", "Andika insha inayoishia kwa methali Tahadhari kabla ya hatari.", ["Anza kwa utangulizi.", "Simulia kisa cha usalama barabarani.", "Maliza kwa methali.", "Eleza funzo."])],
  rev=("ul", "Unahitaji kufanya nini ili kuandika insha ya methali?", ["Kuelewa <b>maana ya methali</b>.", "Kuandika <b>kisa</b> kinachoiunga mkono.", "Kutumia <b>utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Kurudia methali mwishoni."]),
  ex=("Eleza maana ya methali Tahadhari kabla ya hatari. (alama 2)", "Kuchukua hatua za kujikinga kabla ya madhara."),
  quiz=[("m", "Insha ya methali huishia kwa:", "methali", ["ramani", "hesabu", "wimbo"]), ("m", "Tahadhari kabla ya hatari inamaanisha:", "jikinge mapema", ["kimbia", "subiri hatari", "puuza"]), ("t", "Kisa cha insha ya methali kinapaswa kuendana na maana ya methali.", True)]),
 dict(name="Vielezi vya Namna na vya Wakati",
  beats=[("Kielezi cha namna kinaeleza jinsi kitendo kilivyofanyika: polepole, haraka, kwa uangalifu, kwa makini, vizuri, kimya. Mfano: Dereva alikwenda polepole. Aliangalia barabara kwa makini.", "Vielezi vya namna", ["polepole, haraka", "kwa uangalifu", "kwa makini", "vizuri, kimya"]),
         ("Kielezi cha wakati kinaeleza wakati kitendo kilifanyika: jana, leo, kesho, asubuhi, jioni, usiku, mara moja, mara kwa mara, daima. Mfano: Tutavuka barabara kesho asubuhi. Hukagua gari mara kwa mara.", "Vielezi vya wakati", ["jana, leo, kesho", "asubuhi, jioni, usiku", "mara moja, mara kwa mara", "daima"])],
  prac=[("sort", "Je, kielezi hiki ni cha namna au cha wakati?", [("n", "Cha namna"), ("w", "Cha wakati")], [("Polepole", "n"), ("Jana", "w"), ("Kwa makini", "n"), ("Asubuhi", "w"), ("Haraka", "n"), ("Daima", "w")]),
        ("match", "Kamilisha sentensi kwa kielezi", [("Dereva alikwenda ___ (namna)", "polepole"), ("Tutasafiri ___ (wakati)", "kesho"), ("Vuka barabara ___ (namna)", "kwa makini"), ("Hukagua gari ___ (wakati)", "daima")])],
  rev=("tb", "Ni vielezi vipi hutumika kueleza namna na wakati?", ["Aina", "Mifano"], [["Vya namna", "polepole, haraka, kwa makini, vizuri"], ["Vya wakati", "jana, leo, kesho, asubuhi, daima"]], True),
  ex=("Taja kielezi kimoja cha wakati. (alama 1)", "Kesho."),
  quiz=[("m", "Kielezi cha namna ni:", "polepole", ["jana", "kesho", "leo"]), ("m", "Kielezi cha wakati ni:", "jana", ["haraka", "polepole", "vizuri"]), ("t", "Vielezi hutoa maelezo zaidi kuhusu kitenzi.", True)]),
]
GAME = [("Kueleza maana iliyofichika", "kufasiri"), ("Mahali pa kuvuka barabara salama", "kivuko"), ("Neno linaloeleza kitenzi zaidi", "kielezi"), ("Msemo mfupi wenye hekima", "methali")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
