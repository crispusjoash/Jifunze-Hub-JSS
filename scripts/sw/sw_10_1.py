"""Kiswahili Gredi ya 9: Mada 10 Kukabiliana na Msongo wa Mawazo"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "10-1", "Kukabiliana na Msongo wa Mawazo"
KIQ = ["Malumbano ya utani yana umuhimu gani katika jamii?", "Ni wahusika gani wanaojitokeza katika shairi la msongo wa mawazo?", "Unazingatia nini unapoandika barua ya kuomba kazi?", "Kwa nini tunatumia vinyume vya vihusishi?"]
OUT = [("a", "Kushiriki malumbano ya utani kwa kuzingatia adabu na ucheshi"), ("b", "Kusoma shairi kuhusu msongo wa mawazo kwa kina na kueleza ujumbe wake"), ("c", "Kuandika barua ya kuomba kazi kwa kuzingatia sehemu zake"), ("d", "Kutumia vinyume vya vihusishi ipasavyo")]
GLOSS = [("Msongo wa mawazo", "Hali ya mwili na akili kuchoka kutokana na matatizo au shinikizo."), ("Malumbano ya utani", "Mazungumzo ya kuchekesha kati ya watu wa jamii mbili, yasiyokusudiwa kuumiza."), ("Mshauri nasaha", "Mtu anayewasaidia wengine kutatua matatizo yao."), ("Barua ya kuomba kazi", "Barua rasmi ya kuomba nafasi ya kazi."), ("Wasifu", "Maelezo ya historia ya elimu, kazi na ujuzi wa mtu."),
         ("Kinyume", "Neno lenye maana kinyume cha neno jingine, kama juu na chini."), ("Kihusishi", "Neno linalohusisha nomino na neno jingine."), ("Utulivu", "Hali ya kuwa mtulivu bila wasiwasi.")]

T = [
 dict(name="Mazungumzo: Malumbano ya Utani",
  beats=[("Malumbano ya utani ni mazungumzo ya kuchekesha kati ya watu wa makabila, familia au kundi fulani, kama Waluo na Wakikuyu. Husaidia kupunguza msongo wa mawazo, kuleta urafiki na kudumisha amani katika jamii.", "Utani ni nini?", ["mazungumzo ya kuchekesha", "kati ya watu wa makundi mawili", "hupunguza msongo wa mawazo", "hujenga urafiki na amani"]),
         ("Katika utani, zingatia adabu: usimdhalilishe mtu, usitukane, usiguse masuala ya kuumiza kama ulemavu na kifo, na ucheke pamoja na mwenzako. Tumia ucheshi, methali na vitendawili, kisha kubali kicheko cha wote.", "Adabu za utani", ["usimdhalilishe mtu", "usitukane", "epuka mambo ya kuumiza", "cheka pamoja"])],
  prac=[("sort", "Je, ni utani wenye adabu au la?", [("a", "Wenye adabu"), ("h", "Haufai")], [("Kutania kwa ucheshi na methali", "a"), ("Kutukana mtu", "h"), ("Kucheka pamoja", "a"), ("Kudhalilisha mlemavu", "h"), ("Kutumia vitendawili", "a")]),
        ("act", "Igizo la utani", "Igizeni mazungumzo ya utani kati ya makundi mawili.", ["Chagueni makundi mawili.", "Tani kwa ucheshi na adabu.", "Tumia methali moja.", "Jadili mliyojifunza."])],
  rev=("ul", "Malumbano ya utani yana umuhimu gani katika jamii?", ["Hupunguza <b>msongo wa mawazo</b>.", "Hujenga <b>urafiki</b> na amani.", "Hudumisha utamaduni.", "Yazingatie <b>adabu</b>: usidhalilishe wala kutukana."], True),
  ex=("Taja umuhimu mmoja wa malumbano ya utani. (alama 1)", "Hupunguza msongo wa mawazo."),
  quiz=[("m", "Utani una lengo la:", "kuchekesha na kujenga urafiki", ["kutukana", "kupigana", "kuumiza"]), ("m", "Katika utani tunafaa:", "kuzingatia adabu", ["kutukana", "kudhalilisha", "kupigana"]), ("t", "Utani hupunguza msongo wa mawazo.", True)]),
 dict(name="Kusoma kwa Kina: Ushairi",
  beats=[("Shairi kuhusu msongo wa mawazo huonyesha mtu anayehangaika, familia, marafiki au mshauri. Wahusika wanaweza kuwa mzungumzaji (nafsi neni), mtu anayeshauriwa au jamii nzima. Tambua nani anazungumza na anamwambia nani.", "Wahusika katika shairi", ["mzungumzaji (nafsi neni)", "anayeshauriwa (nafsi nenewa)", "marafiki, familia, mshauri", "jamii nzima"]),
         ("Tambua ujumbe na funzo: msongo wa mawazo unaweza kushindwa kwa kuzungumza na wengine, kupumzika, kufanya mazoezi, kuomba na kutafuta ushauri. Eleza mtindo wa mshairi, hisia na semi zilizotumika. Soma shairi kwa sauti inayoonyesha hisia.", "Ujumbe na funzo", ["ongea na wengine", "pumzika na fanya mazoezi", "tafuta ushauri", "soma kwa hisia"])],
  prac=[("match", "Unganisha neno na maana yake", [("Nafsi neni", "Anayezungumza katika shairi"), ("Nafsi nenewa", "Anayeambiwa katika shairi"), ("Ushauri", "Mwongozo wa kutatua tatizo"), ("Hisia", "Hali ya moyo ya mshairi")]),
        ("act", "Chambua shairi", "Soma shairi kuhusu msongo wa mawazo.", ["Tambua anayezungumza.", "Tambua anayeambiwa.", "Eleza ujumbe.", "Eleza funzo."])],
  rev=("ul", "Ni wahusika gani wanaojitokeza katika shairi la msongo wa mawazo?", ["<b>Mzungumzaji</b> (nafsi neni).", "<b>Anayeshauriwa</b> (nafsi nenewa).", "Marafiki, familia na <b>mshauri</b>.", "Funzo: tafuta msaada na ongea na wengine."], True),
  ex=("Nafsi neni ni nini katika shairi? (alama 1)", "Anayezungumza katika shairi."),
  quiz=[("m", "Mshauri nasaha ni mtu anayewasaidia:", "wengine kutatua matatizo", ["kuiba", "kupigana", "kuuza"]), ("m", "Nafsi neni ni:", "anayezungumza", ["anayeambiwa", "mtazamaji", "mlezi"]), ("t", "Kuongea na wengine husaidia kupunguza msongo wa mawazo.", True)]),
 dict(name="Barua ya Kuomba Kazi",
  beats=[("Barua ya kuomba kazi ni barua rasmi. Sehemu zake: anwani ya mwandishi na tarehe, anwani ya mwandikiwa, salamu (Bwana au Bi), kichwa cha barua (KUHUSU: Ombi la kazi ya ...), utangulizi, kiini, hitimisho na kimalizio.", "Sehemu za barua", ["anwani yako na tarehe", "anwani ya mwandikiwa", "salamu: Bwana/Bi", "kichwa: KUHUSU: Ombi la kazi"]),
         ("Katika kiini, eleza elimu na ujuzi wako na kwa nini unafaa. Tumia lugha rasmi, sentensi fupi na wazi. Maliza kwa Wako mwaminifu na saini, jina na waraka wa wasifu. Epuka makosa ya tahajia na uakifishaji.", "Kuandika barua", ["elimu na ujuzi", "kwa nini unafaa", "lugha rasmi, sentensi wazi", "Wako mwaminifu, saini, jina"])],
  prac=[("order", "Panga sehemu za barua ya kuomba kazi", ["Anwani yako na tarehe", "Anwani ya mwandikiwa", "Salamu", "Kichwa cha barua", "Kiini cha barua", "Kimalizio, saini na jina"]),
        ("act", "Omba kazi", "Andika barua ya kuomba kazi ya mhudumu wa maktaba.", ["Andika anwani na tarehe.", "Weka kichwa cha barua.", "Eleza kwa nini unafaa.", "Maliza kwa kimalizio na saini."])],
  rev=("ul", "Unazingatia nini unapoandika barua ya kuomba kazi?", ["<b>Anwani</b> mbili na <b>tarehe</b>.", "<b>Salamu</b> rasmi na <b>kichwa</b> cha barua.", "<b>Kiini</b>: elimu na ujuzi.", "<b>Kimalizio</b>: Wako mwaminifu, saini na jina."]),
  ex=("Taja sehemu tatu za barua ya kuomba kazi. (alama 3)", "Anwani, salamu na kichwa cha barua."),
  quiz=[("m", "Barua ya kuomba kazi ni:", "rasmi", ["ya kirafiki", "ya kisanii", "ya kisiri"]), ("m", "Kimalizio cha barua rasmi ni:", "Wako mwaminifu", ["Wako akupendaye", "Mpendwa wangu", "Tuonane"]), ("t", "Barua ya kuomba kazi huwa na kichwa cha barua.", True)]),
 dict(name="Vinyume vya Vihusishi",
  beats=[("Vinyume vya vihusishi ni vihusishi vyenye maana kinyume. Mifano: juu ya na chini ya; mbele ya na nyuma ya; ndani ya na nje ya; kabla ya na baada ya; karibu na na mbali na. Mfano: Mshauri ameketi mbele ya mgonjwa, si nyuma ya mgonjwa.", "Vinyume", ["juu ya – chini ya", "mbele ya – nyuma ya", "ndani ya – nje ya", "kabla ya – baada ya"]),
         ("Tunatumia vinyume kuonyesha tofauti, kulinganisha na kufanya lugha iwe wazi. Mfano: Tulipumzika baada ya kazi, si kabla ya kazi. Kituo cha ushauri kiko karibu na shule, si mbali na shule. Zingatia kuchagua kinyume sahihi.", "Matumizi ya vinyume", ["kuonyesha tofauti", "kulinganisha", "kufanya lugha iwe wazi", "karibu na – mbali na"])],
  prac=[("match", "Unganisha kihusishi na kinyume chake", [("Juu ya", "Chini ya"), ("Mbele ya", "Nyuma ya"), ("Ndani ya", "Nje ya"), ("Kabla ya", "Baada ya")]),
        ("sort", "Je, ni vinyume sahihi?", [("y", "Vinyume sahihi"), ("n", "Si vinyume")], [("Karibu na – mbali na", "y"), ("Juu ya – nyuma ya", "n"), ("Ndani ya – nje ya", "y"), ("Kabla ya – chini ya", "n")])],
  rev=("tb", "Kwa nini tunatumia vinyume vya vihusishi?", ["Kihusishi", "Kinyume"], [["Juu ya", "Chini ya"], ["Mbele ya", "Nyuma ya"], ["Ndani ya", "Nje ya"], ["Kabla ya", "Baada ya"], ["Karibu na", "Mbali na"]], True),
  ex=("Andika kinyume cha kihusishi ndani ya. (alama 1)", "Nje ya."),
  quiz=[("m", "Kinyume cha juu ya ni:", "chini ya", ["mbele ya", "ndani ya", "baada ya"]), ("m", "Kinyume cha kabla ya ni:", "baada ya", ["juu ya", "karibu na", "ndani ya"]), ("t", "Karibu na na mbali na ni vinyume.", True)]),
]
GAME = [("Hali ya akili kuchoka kutokana na shinikizo", "msongo wa mawazo"), ("Mazungumzo ya kuchekesha kati ya makundi", "utani"), ("Maelezo ya elimu na kazi za mtu", "wasifu"), ("Neno lenye maana kinyume", "kinyume")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
