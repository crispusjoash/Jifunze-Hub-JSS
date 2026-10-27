"""Kiswahili Gredi ya 9: Mada 15 Maadili ya Kitaifa"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "15-1", "Maadili ya Kitaifa"
KIQ = ["Unazingatia nini ili kutathmini unachosikiliza?", "Unazingatia nini unapoandika ufupisho?", "Unazingatia nini unapojibu baruapepe?", "Usemi halisi na usemi wa taarifa hutofautianaje?"]
OUT = [("a", "Kutathmini kinachosikilizwa kuhusu maadili ya kitaifa"), ("b", "Kuandika ufupisho wa kifungu kuhusu maadili ya kitaifa"), ("c", "Kujibu baruapepe kwa kuzingatia sehemu zake na adabu"), ("d", "Kubadilisha usemi halisi kuwa usemi wa taarifa na kinyume chake")]
GLOSS = [("Maadili ya kitaifa", "Kanuni za msingi za taifa, kama uzalendo, umoja, heshima, uwajibikaji na amani."), ("Uzalendo", "Kuipenda na kuitumikia nchi yako."), ("Baruapepe", "Barua inayotumwa na kupokelewa kupitia mtandao."), ("Mpokeaji", "Mtu anayepokea barua au ujumbe."), ("Usemi halisi", "Maneno ya mtu yalivyosemwa, yakiwa ndani ya alama za mtajo."),
         ("Usemi wa taarifa", "Maneno ya mtu yaliyosimuliwa bila kunukuu moja kwa moja."), ("Alama za mtajo", "Alama ( \" \" ) zinazotumika kufungia maneno ya mtu halisi."), ("Uadilifu", "Kutenda mambo kwa ukweli na haki.")]

T = [
 dict(name="Kusikiliza kwa Kutathmini",
  beats=[("Maadili ya kitaifa ni kanuni zinazoongoza taifa, kama uzalendo, umoja, heshima, uadilifu na amani. Unaposikiliza hotuba kuhusu maadili haya, tathmini kama hoja ni za kweli, kama zina ushahidi na kama mzungumzaji anatenda anavyofundisha.", "Kutathmini hotuba", ["uzalendo na umoja", "heshima na uadilifu", "je, hoja ni za kweli?", "je, ana ushahidi?"]),
         ("Toa tathmini yako kwa heshima: eleza mazuri, mapungufu na mapendekezo. Tumia vigezo kama ujumbe, mpangilio, lugha na mvuto. Mfano: Hotuba ilieleza uzalendo kwa mifano mizuri, ila ingefaa kutaja jinsi ya kuutekeleza. Pendekezo: ongeza mifano ya vijana.", "Kutoa tathmini", ["ujumbe na mpangilio", "lugha na mvuto", "mazuri na mapungufu", "pendekezo"])],
  prac=[("sort", "Je, ni kigezo cha kutathmini hotuba au la?", [("y", "Ni kigezo"), ("n", "Si kigezo")], [("Ujumbe", "y"), ("Mpangilio", "y"), ("Rangi ya nguo ya mzungumzaji", "n"), ("Lugha", "y"), ("Jina la mwanafunzi", "n")]),
        ("act", "Tathmini hotuba", "Sikiliza hotuba kuhusu maadili ya kitaifa na uitathmini.", ["Andika vigezo vitatu.", "Eleza mazuri na mapungufu.", "Toa pendekezo.", "Wasilisha tathmini yako."])],
  rev=("ul", "Unazingatia nini ili kutathmini unachosikiliza?", ["<b>Ujumbe</b>, mpangilio, lugha na mvuto.", "Kama hoja zina <b>ushahidi</b>.", "Mazuri, <b>mapungufu</b> na mapendekezo.", "Lugha ya heshima."], True),
  ex=("Taja vigezo viwili vya kutathmini hotuba. (alama 2)", "Ujumbe na mpangilio."),
  quiz=[("m", "Uzalendo ni:", "kuipenda nchi yako", ["kuchukia nchi", "kutoroka", "kudharau"]), ("m", "Kutathmini ni:", "kupima ubora", ["kuruka", "kuimba", "kucheza"]), ("t", "Maadili ya kitaifa ni pamoja na umoja na amani.", True)]),
 dict(name="Ufupisho",
  beats=[("Ufupisho wa kifungu kuhusu maadili ya kitaifa hufanywa kwa kusoma kifungu mara mbili, kupigia mstari mambo makuu, kuondoa mifano na marudio, kisha kuandika mambo hayo kwa maneno yako kwa mpangilio.", "Kuandika ufupisho", ["soma mara mbili", "pigia mstari mambo makuu", "ondoa mifano na marudio", "andika kwa maneno yako"]),
         ("Ufupisho uwe sentensi kamili, katika wakati uleule wa kifungu, bila maoni yako. Zingatia idadi ya maneno, na usome ufupisho wako ili uone kama unaelewa bila kifungu cha asili. Hakikisha mambo makuu ya maadili yote yametajwa.", "Sheria za ufupisho", ["sentensi kamili", "bila maoni yako", "idadi ya maneno", "usomeke bila kifungu cha asili"])],
  prac=[("order", "Panga hatua za ufupisho", ["Soma kifungu mara mbili", "Pigia mstari mambo makuu", "Ondoa mifano", "Andika kwa maneno yako", "Hesabu maneno"]),
        ("sort", "Je, unaweka au kuacha katika ufupisho?", [("w", "Weka"), ("a", "Acha")], [("Wazo kuu", "w"), ("Mfano wa ziada", "a"), ("Marudio", "a"), ("Mambo muhimu", "w")])],
  rev=("ul", "Unazingatia nini unapoandika ufupisho?", ["Soma, pigia mstari <b>mambo makuu</b>.", "Ondoa <b>mifano</b> na marudio.", "Andika kwa <b>maneno yako</b>, sentensi kamili.", "Hesabu maneno."], True),
  ex=("Taja hatua mbili za ufupisho. (alama 2)", "Kusoma mara mbili na kupigia mstari mambo makuu."),
  quiz=[("m", "Ufupisho huacha:", "marudio", ["wazo kuu", "mambo muhimu", "ujumbe"]), ("m", "Ufupisho huandikwa kwa:", "maneno yako", ["maneno ya mwingine tu", "picha", "nambari"]), ("t", "Ufupisho hauna maoni yako.", True)]),
 dict(name="Kujibu Baruapepe",
  beats=[("Baruapepe ni barua inayotumwa kupitia mtandao. Ina anwani ya mpokeaji (Kwa), nakala (Nakala kwa), mada (Kuhusu), salamu, ujumbe, kimalizio na jina la mwandishi. Anwani ya mtumaji huwa na alama @.", "Sehemu za baruapepe", ["Kwa: anwani ya mpokeaji", "Kuhusu: mada", "salamu na ujumbe", "kimalizio na jina"]),
         ("Unapojibu baruapepe, soma ujumbe wote kisha ujibu maswali yaliyoulizwa. Tumia lugha ya adabu, sentensi fupi na wazi, uakifishaji sahihi na mada inayoeleweka. Soma tena kabla ya kutuma, na usitume ujumbe wa siri au wa matusi.", "Kujibu", ["soma ujumbe wote", "jibu maswali yaliyoulizwa", "lugha ya adabu na wazi", "soma tena kabla ya kutuma"])],
  prac=[("order", "Panga hatua za kujibu baruapepe", ["Soma ujumbe wote", "Andika anwani na mada", "Andika salamu", "Jibu maswali", "Maliza kwa kimalizio na jina", "Soma tena na utume"]),
        ("act", "Jibu baruapepe", "Jibu baruapepe ya rafiki kuhusu uzalendo.", ["Andika mada.", "Salimu.", "Jibu maswali yake.", "Maliza kwa kimalizio."])],
  rev=("ul", "Unazingatia nini unapojibu baruapepe?", ["Soma <b>ujumbe wote</b> na ujibu maswali.", "Mada, <b>salamu</b>, ujumbe na kimalizio.", "Lugha ya <b>adabu</b>, uakifishaji sahihi.", "Soma tena kabla ya kutuma."]),
  ex=("Taja sehemu mbili za baruapepe. (alama 2)", "Mada na salamu."),
  quiz=[("m", "Anwani ya baruapepe ina alama:", "@", ["#", "%", "&"]), ("m", "Kabla ya kutuma tunapaswa:", "kusoma tena", ["kufuta", "kulala", "kukimbia"]), ("t", "Baruapepe hutumwa kupitia mtandao.", True)]),
 dict(name="Usemi Halisi na Usemi wa Taarifa",
  beats=[("Usemi halisi ni maneno ya mtu yalivyosemwa, ndani ya alama za mtajo. Mfano: Mwalimu alisema, \"Ninawapenda wanafunzi wote.\" Usemi wa taarifa husimulia maneno bila kunukuu: Mwalimu alisema kwamba anawapenda wanafunzi wote.", "Aina mbili za usemi", ["usemi halisi: alama za mtajo", "usemi wa taarifa: bila mtajo", "kwamba huunganisha", "Mwalimu alisema kwamba..."]),
         ("Tunapobadilisha kutoka halisi kuwa taarifa, tunabadilisha nafsi na wakati: ninapenda → anapenda; nitaenda → angeenda; leo → siku hiyo. Mfano: Baba alisema, \"Nitalipa kodi kesho.\" → Baba alisema kwamba angelipa kodi kesho yake.", "Kubadilisha usemi", ["badilisha nafsi", "badilisha wakati", "leo → siku hiyo, kesho → kesho yake", "ondoa alama za mtajo"])],
  prac=[("sort", "Je, ni usemi halisi au wa taarifa?", [("h", "Halisi"), ("t", "Taarifa")], [("Alisema, \"Nitakuja kesho.\"", "h"), ("Alisema kwamba atakuja kesho.", "t"), ("Mwalimu aliuliza, \"Nani amemaliza?\"", "h"), ("Mwalimu aliuliza nani alikuwa amemaliza.", "t")]),
        ("act", "Badilisha usemi", "Badilisha usemi halisi kuwa wa taarifa.", ["Chagua sentensi tatu zenye mtajo.", "Badilisha nafsi na wakati.", "Ondoa alama za mtajo.", "Msomee mwenzako."])],
  rev=("tb", "Usemi halisi na usemi wa taarifa hutofautianaje?", ["Usemi", "Sifa"], [["Halisi", "Maneno kama yalivyosemwa, ndani ya alama za mtajo"], ["Wa taarifa", "Maneno yaliyosimuliwa, bila alama za mtajo, kwa kutumia kwamba"]], True),
  ex=("Badilisha kuwa usemi wa taarifa: Alisema, \"Ninasoma.\" (alama 2)", "Alisema kwamba anasoma."),
  quiz=[("m", "Usemi halisi huwekwa ndani ya:", "alama za mtajo", ["mabano", "kistari", "koloni"]), ("m", "Usemi wa taarifa hutumia:", "kwamba", ["alama za mtajo", "mabano", "alama ya kiulizo"]), ("t", "Tunabadilisha nafsi tunapobadilisha usemi.", True)]),
]
GAME = [("Kanuni za msingi za taifa", "maadili ya kitaifa"), ("Kuipenda nchi yako", "uzalendo"), ("Barua ya kwenye mtandao", "baruapepe"), ("Maneno ya mtu yalivyosemwa", "usemi halisi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
